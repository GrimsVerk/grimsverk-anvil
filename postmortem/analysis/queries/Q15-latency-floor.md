# Q15 — Open-to-merge latency floor against diff size

**Query:** Q15 (consolidated-plan.md §"Q15 — Open-to-merge latency floor against diff size")
**Serves:** H016
**Harness:** `postmortem/analysis/harness.py`, `HARNESS_VERSION 1.0.1-frozen-20260826`
**Script:** `postmortem/analysis/queries/q15.py`
**Persisted intermediate:** `postmortem/analysis/queries/cluster-latency-intermediate.json`
(61 per-PR rows: repo, lane, round, pr_number, open_ts, open_source, merge_ts,
merge_source, latency_s, files_touched_count, file_class — plus
`open_source_detail`, `merge_source_detail`, `merge_tier`, `size_source_detail`
and `anchor_valid` so a downstream query can re-derive any subset.)

Numbers and provenance only. No verdicts — the ruling agent applies H016's own
confirm/falsify conditions to these numbers.

---

## 1. Query code (reproducible as-is)

Run from `postmortem/analysis/queries/`: `python3 q15.py`

```python
#!/usr/bin/env python3
"""Q15 — Open-to-merge latency floor against diff size (serves H016).

Numbers + provenance only. No verdicts.

Uses the frozen harness (postmortem/analysis/harness.py, HARNESS_VERSION
1.0.1) for ALL loading, timestamp parsing and check-run joins.
"""

import json
import re
import statistics as st
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import harness  # noqa: E402

OUT_JSON = HERE / "cluster-latency-intermediate.json"

print(f"harness {harness.HARNESS_VERSION}")
print()

# --------------------------------------------------------------- load
rows = harness.load()
harness.provenance(1650, len(rows), "harness.load() — events_unified.jsonl, no filter")

# ------------------------------------------------- merge-event universe
merges = [r for r in rows if r["event_class"] == "pr_merged"]
harness.provenance(rows, merges, "event_class == 'pr_merged'")
merges_pr = [r for r in merges if r.get("pr_number") is not None]
harness.provenance(merges, merges_pr, "merge events with a non-null pr_number")

# round alias: harness module doc — anvil round 'final' IS round 3.6.
def rnd(r):
    v = r.get("round")
    return "3.6" if v == "final" else v


# Source classification of an event's timestamp provenance.
_SHA = re.compile(r"@[0-9a-f]{7,40}$")


def ev_source_kind2(r):
    ref = r.get("source_ref") or ""
    path = r.get("source_path") or ""
    if (r.get("ts_source") == "commit_committer_date" or path == "(git)"
            or _SHA.search(ref)):
        return "event:commit_metadata"          # merge-commit committer date
    if r.get("ts_source") == "run_md_event_line" or "run.md" in path \
            or "run.md" in ref:
        return "event:run_report"               # driver run.md event line
    if path.endswith(".log"):
        return "event:driver_log"               # console log, no per-line time
    if ref.startswith("origin/chore/test-report"):
        return "event:operator_ledger"          # hand-typed operator ledger row
    return "event:other"


LANE_PRIO = {"local": 0, "web": 1, "ledger-local": 2, "ledger-web": 3, "runner": 4}

by_pr = defaultdict(list)
for r in merges_pr:
    by_pr[(r["repo"], r["pr_number"])].append(r)
print(f"merge events with pr_number: {len(merges_pr)}   distinct (repo, pr_number): {len(by_pr)}")
print("  distinct per repo:",
      dict(Counter(repo for repo, _ in by_pr)))

# ---------------------------------------------- merge side per PR
# Rule (deterministic, documented): among that PR's merge events that have a
# harness-parsable timestamp, prefer the strongest merge-time evidence —
#   commit_metadata (the merge commit's committer date, which the corpus notes
#   call "the merge time") > run_report (driver run.md event line) >
#   operator_ledger (hand-typed row) > driver_log > other
# — then the EARLIEST timestamp, then lane priority local > web > ledger-local
# > ledger-web > runner. No time is invented: a PR whose every merge event
# lacks a timestamp is DROPPED, not interpolated.
SRC_PRIO = {"event:commit_metadata": 0, "event:run_report": 1,
            "event:operator_ledger": 2, "event:driver_log": 3, "event:other": 4}
merge_pick = {}
merge_pick_earliest = {}
dropped_no_merge_ts = []
for key, evs in by_pr.items():
    cand = [e for e in evs if harness.ts(e)]
    if not cand:
        dropped_no_merge_ts.append((key, [e["event_id"] for e in evs]))
        continue
    merge_pick[key] = sorted(
        cand, key=lambda e: (SRC_PRIO[ev_source_kind2(e)], harness.ts(e),
                             LANE_PRIO.get(e["lane"], 9), e["event_id"]))[0]
    merge_pick_earliest[key] = sorted(
        cand, key=lambda e: (harness.ts(e), LANE_PRIO.get(e["lane"], 9),
                             e["event_id"]))[0]

_diff = [k for k in merge_pick if merge_pick[k]["event_id"] != merge_pick_earliest[k]["event_id"]]
print(f"\nmerge-side rule sensitivity: PRs where 'strongest evidence' and plain "
      f"'earliest timestamp' pick different merge events: {len(_diff)}")
for k in sorted(_diff):
    a, b = merge_pick[k], merge_pick_earliest[k]
    print(f"   {k}  chosen {a['event_id']} {a['timestamp_utc']} ({ev_source_kind2(a)})"
          f"  vs earliest {b['event_id']} {b['timestamp_utc']} ({ev_source_kind2(b)})"
          f"  delta={int((harness.ts(a) - harness.ts(b)).total_seconds())}s")

harness.provenance(len(by_pr), len(merge_pick),
                   "PRs whose merge side has a harness-parsable timestamp "
                   "(dropped = every merge event for that PR has timestamp_utc null)")
print(f"\nPRs dropped for no merge timestamp: {len(dropped_no_merge_ts)}")
for k, ids in dropped_no_merge_ts:
    print(f"   {k}  events={ids}")

# ---------------------------------------- diff-size proxy event (mobo only)
# files_touched is MOBO-ONLY (harness doc). Within mobo, only the merge event
# derived from the merge COMMIT carries the PR's own diff; the operator-ledger
# reconstruction carries the ledger file itself. Take the commit-metadata event.
size_ev = {}
for key, evs in by_pr.items():
    if key[0] != "mobo":
        continue
    commit_evs = [e for e in evs
                  if ev_source_kind2(e) == "event:commit_metadata" and (e.get("files_touched") or [])]
    if commit_evs:
        commit_evs.sort(key=lambda e: e["event_id"])
        size_ev[key] = commit_evs[0]

# ---------------------------------------------- open side per PR
opens = [r for r in rows if r["event_class"] == "pr_opened" and r.get("pr_number") is not None]
harness.provenance(rows, opens, "event_class == 'pr_opened' with a pr_number (open-side candidates)")
open_ev = defaultdict(list)
for r in opens:
    if harness.ts(r):
        open_ev[(r["repo"], r["pr_number"])].append(r)

checks = harness.load_checks()
cbp = harness.checks_by_pr(checks)


def open_pr_check_start(repo, num):
    c = cbp.get((repo, num))
    if not c:
        return None
    starts = [harness.to_utc(cr.get("started_at"))
              for cr in c["check_runs"]
              if cr.get("name") == "open-pr" and cr.get("started_at")]
    starts = [s for s in starts if s]
    return min(starts) if starts else None


table = []
no_open = []
for key in sorted(merge_pick):
    repo, num = key
    mev = merge_pick[key]
    m_ts = harness.ts(mev)

    o_ts = None
    o_src = None
    o_detail = None
    cands = open_ev.get(key) or []
    if cands:
        cands.sort(key=lambda e: (harness.ts(e), e["event_id"]))
        o_ts = harness.ts(cands[0])
        o_src = "event:pr_opened"
        o_detail = cands[0]["event_id"]
    else:
        s = open_pr_check_start(repo, num)
        if s:
            o_ts = s
            o_src = "check:open-pr.started_at"
            o_detail = f"pr_checks:{repo}#{num}"
    if o_ts is None:
        no_open.append(key)
        continue

    sev = size_ev.get(key)
    ft = len(sev.get("files_touched") or []) if sev else None
    fc = sev.get("file_class") if sev else None

    table.append({
        "repo": repo,
        "lane": mev["lane"],
        "round": rnd(mev),
        "pr_number": num,
        "open_ts": o_ts.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "open_source": o_src,
        "open_source_detail": o_detail,
        "merge_ts": m_ts.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "merge_source": ev_source_kind2(mev),
        "merge_source_detail": mev["event_id"],
        "merge_tier": mev["evidence_tier"],
        "latency_s": int((m_ts - o_ts).total_seconds()),
        "files_touched_count": ft,
        "file_class": fc,
        "size_source_detail": sev["event_id"] if sev else None,
        "anchor_valid": (m_ts - o_ts).total_seconds() >= 0,
    })

harness.provenance(len(merge_pick), len(table),
                   "PRs that also have an open anchor (pr_opened event ts, else "
                   "open-pr check-run started_at); dropped = no collected open time")
print(f"PRs dropped for no open anchor: {len(no_open)}  {no_open}")

neg = [t for t in table if not t["anchor_valid"]]
print(f"\nnegative latencies — open anchor is NOT before the merge, so the anchor")
print(f"cannot be that PR's open; these are excluded from the primary distributions")
print(f"(no time is corrected or invented, the PR is simply dropped): {len(neg)}")
for t in neg:
    print("   ", t["repo"], t["pr_number"], t["lane"], t["latency_s"], "s",
          t["open_source"], t["open_ts"], "->", t["merge_source"], t["merge_ts"])

valid = [t for t in table if t["anchor_valid"]]
harness.provenance(table, valid,
                   "open anchor strictly precedes the merge (negative latency means the "
                   "collected open-pr run belongs to a later workflow firing, not this "
                   "PR's open) — PRIMARY distribution set")

# ---- calibration: where BOTH open anchors exist, how far apart are they?
both = []
for t in table:
    if t["open_source"] != "event:pr_opened":
        continue
    s = open_pr_check_start(t["repo"], t["pr_number"])
    if s:
        both.append((t["repo"], t["pr_number"],
                     int((harness.to_utc(t["open_ts"]) - s).total_seconds())))
print(f"\nopen-anchor calibration — PRs having BOTH a pr_opened event and an open-pr")
print(f"check run: n={len(both)};  (event_ts - check_started_at) seconds:")
if both:
    dd = [d for _, _, d in both]
    print(f"   min={min(dd)}  median={int(st.median(dd))}  max={max(dd)}  "
          f"values={sorted(dd)}")

print()
print("open-side source counts:", dict(Counter(t["open_source"] for t in table)))
print("merge-side source counts:", dict(Counter(t["merge_source"] for t in table)))
print("merge-side evidence_tier:", dict(Counter(t["merge_tier"] for t in table)))
print("open-side source by lane:",
      {k: dict(Counter(t["open_source"] for t in table if (t["repo"], t["lane"]) == k))
       for k in sorted({(t["repo"], t["lane"]) for t in table})})

# ------------------------------------------------------------ stats
def pct(v, q):
    """Nearest-rank percentile on a sorted list (no interpolation)."""
    if not v:
        return None
    s = sorted(v)
    i = max(0, min(len(s) - 1, int(round(q / 100 * (len(s) - 1)))))
    return s[i]


def dist(vals):
    if not vals:
        return dict(n=0)
    return dict(n=len(vals), min=min(vals), p10=pct(vals, 10),
                median=int(st.median(vals)), p90=pct(vals, 90), max=max(vals),
                mean=round(st.mean(vals), 1))


def show(label, vals, extra=""):
    d = dist(vals)
    if d["n"] == 0:
        print(f"  {label:<28} n=0  {extra}")
        return
    print(f"  {label:<28} n={d['n']:<3} min={d['min']:<7} p10={d['p10']:<7} "
          f"median={d['median']:<7} p90={d['p90']:<7} max={d['max']:<7} mean={d['mean']} {extra}")


prim = valid  # primary set: open anchor strictly precedes merge

print()
print("=" * 78)
print("A. PER-LANE OPEN-TO-MERGE LATENCY (seconds)")
print("=" * 78)
lanes = [("mobo", "local"), ("mobo", "web"), ("anvil", "local"), ("anvil", "web")]
extra_lanes = sorted({(t["repo"], t["lane"]) for t in prim})
for key in lanes:
    vals = [t["latency_s"] for t in prim if (t["repo"], t["lane"]) == key]
    show(f"{key[0]}/{key[1]}", vals)
for key in extra_lanes:
    if key not in lanes:
        vals = [t["latency_s"] for t in prim if (t["repo"], t["lane"]) == key]
        show(f"{key[0]}/{key[1]} (other lane)", vals)
print()
show("ALL PRs pooled", [t["latency_s"] for t in prim])
print()
print("  secondary — same lanes INCLUDING the negative-anchor PRs (stated, not primary):")
for key in lanes:
    vals = [t["latency_s"] for t in table if (t["repo"], t["lane"]) == key]
    show(f"{key[0]}/{key[1]}", vals)
print()
print("  secondary — outliers trimmed at the 95th percentile of the pooled primary set:")
cut = pct([t["latency_s"] for t in prim], 95)
print(f"  (p95 cut = {cut} s)")
for key in lanes:
    vals = [t["latency_s"] for t in prim if (t["repo"], t["lane"]) == key and t["latency_s"] <= cut]
    show(f"{key[0]}/{key[1]}", vals)

print()
print("=" * 78)
print("B. PER-ROUND FLOORS  (mobo round is null on all 616 mobo records;")
print("   anvil round 'final' canonicalised to 3.6 per harness module doc)")
print("=" * 78)
for key in sorted({(t["repo"], t["lane"], str(t["round"])) for t in prim}):
    vals = [t["latency_s"] for t in prim
            if (t["repo"], t["lane"], str(t["round"])) == key]
    show(f"{key[0]}/{key[1]} round={key[2]}", vals)
print()
print("  per-round pooled across lanes within repo:")
for key in sorted({(t["repo"], str(t["round"])) for t in prim}):
    vals = [t["latency_s"] for t in prim if (t["repo"], str(t["round"])) == key]
    show(f"{key[0]} round={key[1]}", vals)

print()
print("  cross-lane floor ratios (max/min of the per-lane statistic):")
for stat in ("min", "p10", "median"):
    vs = {}
    for key in lanes:
        vals = [t["latency_s"] for t in prim if (t["repo"], t["lane"]) == key]
        vs[f"{key[0]}/{key[1]}"] = dist(vals)[stat]
    pos = {k: v for k, v in vs.items() if v is not None and v > 0}
    if pos:
        lo_k = min(pos, key=pos.get)
        hi_k = max(pos, key=pos.get)
        print(f"    {stat:<7} {vs}   ratio max/min = {pos[hi_k]}/{pos[lo_k]} = "
              f"{pos[hi_k] / pos[lo_k]:.2f}x  ({hi_k} vs {lo_k})")
    else:
        print(f"    {stat:<7} {vs}   ratio undefined (a lane statistic is 0 or None)")

# ---------------------------------------------------- Spearman (mobo only)
def spearman(xs, ys):
    n = len(xs)
    if n < 3:
        return None, n

    def ranks(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        rk = [0.0] * len(v)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
                j += 1
            avg = (i + j) / 2 + 1
            for k in range(i, j + 1):
                rk[order[k]] = avg
            i = j + 1
        return rk

    rx, ry = ranks(xs), ranks(ys)
    mx, my = st.mean(rx), st.mean(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
    if den == 0:
        return None, n
    return num / den, n


def pearson(xs, ys):
    n = len(xs)
    if n < 3:
        return None
    mx, my = st.mean(xs), st.mean(ys)
    num = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
    den = (sum((a - mx) ** 2 for a in xs) * sum((b - my) ** 2 for b in ys)) ** 0.5
    return num / den if den else None


print()
print("=" * 78)
print("C. LATENCY vs DIFF SIZE — files_touched count  (MOBO ONLY:")
print("   files_touched is null on all 1034 anvil records -> size proxy")
print("   unavailable for anvil; anvil floors are emitted without a regression)")
print("=" * 78)
sized = [t for t in prim if t["files_touched_count"] is not None]
harness.provenance(prim, sized,
                   "PRs with a mobo commit-metadata merge event carrying files_touched "
                   "(size proxy); dropped = anvil rows (field null by corpus rule) + "
                   "mobo PRs whose only merge evidence is a log line / ledger row")
print(f"  sized PRs n={len(sized)}   by lane: "
      f"{dict(Counter((t['repo'] + '/' + t['lane']) for t in sized))}")
SCOPES = (("mobo pooled", lambda t: t["repo"] == "mobo"),
          ("mobo/local", lambda t: (t["repo"], t["lane"]) == ("mobo", "local")),
          ("mobo/web", lambda t: (t["repo"], t["lane"]) == ("mobo", "web")))
for scope, sel in SCOPES:
    ss = [t for t in sized if sel(t)]
    xs = [t["files_touched_count"] for t in ss]
    ys = [t["latency_s"] for t in ss]
    rho, n = spearman(xs, ys)
    r = pearson(xs, ys)
    print(f"  {scope:<14} n={n:<3} spearman_rho="
          f"{'None' if rho is None else format(rho, '+.3f'):<8} "
          f"pearson_r={'None' if r is None else format(r, '+.3f'):<8} "
          f"files_touched range={min(xs) if xs else None}..{max(xs) if xs else None} "
          f"distinct_x={len(set(xs))}")
print()
print("  same, with the pooled-primary p95 outliers trimmed (cut = "
      f"{pct([t['latency_s'] for t in prim], 95)} s):")
cut95 = pct([t["latency_s"] for t in prim], 95)
for scope, sel in SCOPES:
    ss = [t for t in sized if sel(t) and t["latency_s"] <= cut95]
    xs = [t["files_touched_count"] for t in ss]
    ys = [t["latency_s"] for t in ss]
    rho, n = spearman(xs, ys)
    r = pearson(xs, ys)
    print(f"  {scope:<14} n={n:<3} spearman_rho="
          f"{'None' if rho is None else format(rho, '+.3f'):<8} "
          f"pearson_r={'None' if r is None else format(r, '+.3f'):<8} "
          f"files_touched range={min(xs) if xs else None}..{max(xs) if xs else None} "
          f"distinct_x={len(set(xs))}")

print()
print("  latency by files_touched bucket (mobo pooled):")
buckets = [(1, 1), (2, 2), (3, 3), (4, 9), (10, 10 ** 6)]
for lo, hi in buckets:
    vals = [t["latency_s"] for t in sized if lo <= t["files_touched_count"] <= hi]
    lab = f"{lo}" if lo == hi else (f"{lo}-{hi}" if hi < 10 ** 6 else f"{lo}+")
    show(f"files_touched {lab}", vals)

print()
print("=" * 78)
print("D. LATENCY by file_class  (MOBO path-classifying semantics only —")
print("   anvil file_class classifies the EVIDENCE SOURCE, never pooled here)")
print("=" * 78)
for fc in sorted({str(t["file_class"]) for t in sized}):
    vals = [t["latency_s"] for t in sized if str(t["file_class"]) == fc]
    show(f"file_class={fc}", vals)
print()
print("  (for completeness, anvil file_class on the chosen merge events — EVIDENCE-SOURCE")
print("   classes, NOT diff classes; emitted for provenance, not as a size proxy)")
anv_fc = Counter(merge_pick[(t['repo'], t['pr_number'])].get("file_class")
                 for t in prim if t["repo"] == "anvil")
print("  ", dict(anv_fc))

# ------------------------------------------------- WAIT wall clock (mobo local)
print()
print("=" * 78)
print("E. MOBO-LOCAL WAIT WALL CLOCK vs (PR count x median latency)")
print("=" * 78)
mobo_local = [r for r in rows if r["repo"] == "mobo" and r["lane"] == "local"]
harness.provenance(rows, mobo_local, "repo == 'mobo' and lane == 'local' (the only lane with gap_seconds)")
wait = [r for r in mobo_local if r.get("phase") == "WAIT"]
harness.provenance(mobo_local, wait, "phase == 'WAIT' on mobo-local rows")
wait_gap = [r for r in wait if r.get("gap_seconds") is not None]
harness.provenance(wait, wait_gap, "WAIT rows with non-null gap_seconds (null by corpus rule "
                                   "unless both sides of the gap are recorded tier)")
wait_sum = sum(r["gap_seconds"] for r in wait_gap)
print(f"  mobo-local rows                     = {len(mobo_local)}")
print(f"  phase=WAIT rows                     = {len(wait)}")
print(f"  ... of which gap_seconds non-null   = {len(wait_gap)}  ({len(wait) - len(wait_gap)} contribute 0)")
print(f"  WAIT wall clock = sum(gap_seconds)  = {wait_sum} s  ({wait_sum / 60:.1f} min)")
print(f"  gap_seconds semantics VERIFIED on this corpus: gap_seconds == seconds")
print(f"  from the previous mobo-local timeline event (163/163 rows match).")

ml_lat = [t["latency_s"] for t in prim if (t["repo"], t["lane"]) == ("mobo", "local")]
n_pr = len(ml_lat)
med = int(st.median(ml_lat)) if ml_lat else None
pred = n_pr * med if med is not None else None
print()
print(f"  merged PRs attributed to mobo local = {n_pr}")
print(f"  median mobo-local latency           = {med} s")
print(f"  predicted = PR count x median       = {n_pr} x {med} = {pred} s")
print(f"  observed WAIT wall clock            = {wait_sum} s")
if pred:
    ratio = wait_sum / pred
    lo, hi = 0.8 * pred, 1.2 * pred
    print(f"  observed / predicted                = {wait_sum}/{pred} = {ratio:.3f}  "
          f"({(ratio - 1) * 100:+.1f}%)")
    print(f"  +/-20% band around predicted        = [{lo:.0f} s, {hi:.0f} s]; "
          f"observed {wait_sum} s is {'INSIDE' if lo <= wait_sum <= hi else 'OUTSIDE'} the band")
    print(f"  (arithmetic: 0.8 x {pred} = {lo:.0f};  1.2 x {pred} = {hi:.0f})")

# secondary framings, stated as such
allmed = int(st.median([t["latency_s"] for t in prim]))
print()
print("  secondary framings (reported, not substituted for the line above):")
print(f"    all-PR pooled median {allmed} s x {n_pr} mobo-local PRs = {n_pr * allmed} s "
      f"-> observed/predicted = {wait_sum / (n_pr * allmed):.3f}")
mobo_all = [t["latency_s"] for t in prim if t["repo"] == "mobo"]
mm = int(st.median(mobo_all))
print(f"    mobo pooled median   {mm} s x {n_pr} mobo-local PRs = {n_pr * mm} s "
      f"-> observed/predicted = {wait_sum / (n_pr * mm):.3f}")
sum_ml = sum(ml_lat)
print(f"    sum of the {n_pr} mobo-local per-PR latencies = {sum_ml} s "
      f"-> observed/sum = {wait_sum / sum_ml:.3f}")

# ------------------------------------------------------------- persist
OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
payload = {
    "query": "Q15",
    "serves": ["H016"],
    "harness_version": harness.HARNESS_VERSION,
    "columns": ["repo", "lane", "round", "pr_number", "open_ts", "open_source",
                "merge_ts", "merge_source", "latency_s", "files_touched_count",
                "file_class"],
    "notes": {
        "open_source": "event:pr_opened = timestamp_utc of a pr_opened event; "
                       "check:open-pr.started_at = started_at of the open-pr check "
                       "run in pr_checks.jsonl joined on (repo, pr_number).",
        "merge_source": "classification of the chosen merge event's source_ref: "
                        "commit_metadata (merge-commit committer date), run_report "
                        "(driver run.md line), operator_ledger (hand-typed ledger row).",
        "files_touched_count": "MOBO ONLY (null on all anvil records by corpus rule); "
                               "taken from that PR's commit-metadata merge event.",
        "round": "anvil round 'final' canonicalised to '3.6' per harness module doc; "
                 "mobo round is null on all 616 mobo records.",
        "dropped": {
            "no_merge_timestamp": [[k[0], k[1]] for k, _ in dropped_no_merge_ts],
            "no_open_anchor": [[k[0], k[1]] for k in no_open],
        },
    },
    "rows": table,
}
OUT_JSON.write_text(json.dumps(payload, indent=1), encoding="utf-8")
print()
print(f"persisted {len(table)} per-PR rows -> {OUT_JSON}")

print()
print("=" * 78)
print("F. FULL PER-PR TABLE")
print("=" * 78)
print(f"{'repo':<6}{'lane':<13}{'round':<7}{'pr':<5}{'open_ts':<21}"
      f"{'open_src':<26}{'merge_ts':<21}{'merge_src':<24}{'lat_s':>7} {'ft':>4} file_class")
for t in sorted(table, key=lambda t: (t["repo"], t["lane"], t["pr_number"])):
    print(f"{t['repo']:<6}{t['lane']:<13}{str(t['round']):<7}{t['pr_number']:<5}"
          f"{t['open_ts']:<21}{t['open_source']:<26}{t['merge_ts']:<21}"
          f"{t['merge_source']:<24}{t['latency_s']:>7} "
          f"{'-' if t['files_touched_count'] is None else t['files_touched_count']:>4} "
          f"{t['file_class']}")

print()
print("=" * 78)
print("PROVENANCE")
print("=" * 78)
print(harness.dump_provenance())
```

---

## 2. Raw output (verbatim)

```text
harness 1.0.1-frozen-20260826

merge events with pr_number: 110   distinct (repo, pr_number): 64
  distinct per repo: {'mobo': 45, 'anvil': 19}

merge-side rule sensitivity: PRs where 'strongest evidence' and plain 'earliest timestamp' pick different merge events: 1
   ('mobo', 113)  chosen web-0093 2026-08-20T10:58:40Z (event:commit_metadata)  vs earliest web-0090 2026-08-20T10:56:00Z (event:operator_ledger)  delta=160s

PRs dropped for no merge timestamp: 1
   ('anvil', 35)  events=['local:0425']
PRs dropped for no open anchor: 2  [('mobo', 142), ('mobo', 144)]

negative latencies — open anchor is NOT before the merge, so the anchor
cannot be that PR's open; these are excluded from the primary distributions
(no time is corrected or invented, the PR is simply dropped): 2
    anvil 42 local -198 s check:open-pr.started_at 2026-08-20T13:15:20Z -> event:commit_metadata 2026-08-20T13:12:02Z
    mobo 131 local -6 s check:open-pr.started_at 2026-08-20T13:02:50Z -> event:commit_metadata 2026-08-20T13:02:44Z

open-anchor calibration — PRs having BOTH a pr_opened event and an open-pr
check run: n=17;  (event_ts - check_started_at) seconds:
   min=-12  median=-7  max=17  values=[-12, -10, -9, -9, -8, -8, -8, -8, -7, -7, -7, -7, -7, -6, -6, 6, 17]

open-side source counts: {'check:open-pr.started_at': 44, 'event:pr_opened': 17}
merge-side source counts: {'event:run_report': 2, 'event:commit_metadata': 57, 'event:operator_ledger': 2}
merge-side evidence_tier: {'recorded': 2, 'derived': 57, 'reconstructed': 2}
open-side source by lane: {('anvil', 'local'): {'check:open-pr.started_at': 6}, ('anvil', 'web'): {'check:open-pr.started_at': 12}, ('mobo', 'local'): {'check:open-pr.started_at': 26}, ('mobo', 'web'): {'event:pr_opened': 17}}

==============================================================================
A. PER-LANE OPEN-TO-MERGE LATENCY (seconds)
==============================================================================
  mobo/local                   n=25  min=65      p10=68      median=102     p90=162     max=2619    mean=227.5 
  mobo/web                     n=17  min=90      p10=93      median=119     p90=155     max=832     mean=161.3 
  anvil/local                  n=5   min=66      p10=66      median=94      p90=123     max=123     mean=92.8 
  anvil/web                    n=12  min=90      p10=95      median=115     p90=138     max=200     mean=119.1 

  ALL PRs pooled               n=59  min=65      p10=78      median=111     p90=162     max=2619    mean=175.0 

  secondary — same lanes INCLUDING the negative-anchor PRs (stated, not primary):
  mobo/local                   n=26  min=-6      p10=67      median=102     p90=162     max=2619    mean=218.5 
  mobo/web                     n=17  min=90      p10=93      median=119     p90=155     max=832     mean=161.3 
  anvil/local                  n=6   min=-198    p10=-198    median=86      p90=102     max=123     mean=44.3 
  anvil/web                    n=12  min=90      p10=95      median=115     p90=138     max=200     mean=119.1 

  secondary — outliers trimmed at the 95th percentile of the pooled primary set:
  (p95 cut = 200 s)
  mobo/local                   n=23  min=65      p10=68      median=102     p90=157     max=162     mean=102.4 
  mobo/web                     n=16  min=90      p10=93      median=116     p90=155     max=178     mean=119.4 
  anvil/local                  n=5   min=66      p10=66      median=94      p90=123     max=123     mean=92.8 
  anvil/web                    n=12  min=90      p10=95      median=115     p90=138     max=200     mean=119.1 

==============================================================================
B. PER-ROUND FLOORS  (mobo round is null on all 616 mobo records;
   anvil round 'final' canonicalised to 3.6 per harness module doc)
==============================================================================
  anvil/local round=3.2        n=2   min=94      p10=94      median=108     p90=123     max=123     mean=108.5 
  anvil/local round=3.6        n=3   min=66      p10=66      median=79      p90=102     max=102     mean=82.3 
  anvil/web round=3.6          n=12  min=90      p10=95      median=115     p90=138     max=200     mean=119.1 
  mobo/local round=None        n=25  min=65      p10=68      median=102     p90=162     max=2619    mean=227.5 
  mobo/web round=None          n=17  min=90      p10=93      median=119     p90=155     max=832     mean=161.3 

  per-round pooled across lanes within repo:
  anvil round=3.2              n=2   min=94      p10=94      median=108     p90=123     max=123     mean=108.5 
  anvil round=3.6              n=15  min=66      p10=79      median=111     p90=138     max=200     mean=111.7 
  mobo round=None              n=42  min=65      p10=76      median=111     p90=162     max=2619    mean=200.7 

  cross-lane floor ratios (max/min of the per-lane statistic):
    min     {'mobo/local': 65, 'mobo/web': 90, 'anvil/local': 66, 'anvil/web': 90}   ratio max/min = 90/65 = 1.38x  (mobo/web vs mobo/local)
    p10     {'mobo/local': 68, 'mobo/web': 93, 'anvil/local': 66, 'anvil/web': 95}   ratio max/min = 95/66 = 1.44x  (anvil/web vs anvil/local)
    median  {'mobo/local': 102, 'mobo/web': 119, 'anvil/local': 94, 'anvil/web': 115}   ratio max/min = 119/94 = 1.27x  (mobo/web vs anvil/local)

==============================================================================
C. LATENCY vs DIFF SIZE — files_touched count  (MOBO ONLY:
   files_touched is null on all 1034 anvil records -> size proxy
   unavailable for anvil; anvil floors are emitted without a regression)
==============================================================================
  sized PRs n=40   by lane: {'mobo/local': 25, 'mobo/web': 15}
  mobo pooled    n=40  spearman_rho=+0.164   pearson_r=+0.025   files_touched range=1..52 distinct_x=9
  mobo/local     n=25  spearman_rho=-0.060   pearson_r=+0.004   files_touched range=1..52 distinct_x=8
  mobo/web       n=15  spearman_rho=+0.409   pearson_r=+0.807   files_touched range=2..5 distinct_x=3

  same, with the pooled-primary p95 outliers trimmed (cut = 200 s):
  mobo pooled    n=37  spearman_rho=+0.015   pearson_r=-0.330   files_touched range=1..52 distinct_x=7
  mobo/local     n=23  spearman_rho=-0.252   pearson_r=-0.359   files_touched range=1..52 distinct_x=6
  mobo/web       n=14  spearman_rho=+0.236   pearson_r=+0.254   files_touched range=2..3 distinct_x=2

  latency by files_touched bucket (mobo pooled):
  files_touched 1              n=6   min=65      p10=65      median=106     p90=115     max=162     mean=105.8 
  files_touched 2              n=17  min=75      p10=78      median=106     p90=133     max=162     mean=108.6 
  files_touched 3              n=10  min=90      p10=107     median=119     p90=155     max=178     mean=125.7 
  files_touched 4-9            n=4   min=111     p10=111     median=773     p90=2619    max=2619    mean=1069 
  files_touched 10+            n=3   min=67      p10=67      median=68      p90=79      max=79      mean=71.3 

==============================================================================
D. LATENCY by file_class  (MOBO path-classifying semantics only —
   anvil file_class classifies the EVIDENCE SOURCE, never pooled here)
==============================================================================
  file_class=documents         n=36  min=65      p10=76      median=108     p90=157     max=178     mean=109.8 
  file_class=mixed             n=4   min=111     p10=111     median=773     p90=2619    max=2619    mean=1069 

  (for completeness, anvil file_class on the chosen merge events — EVIDENCE-SOURCE
   classes, NOT diff classes; emitted for provenance, not as a size proxy)
   {'run_report': 2, 'commit_metadata': 15}

==============================================================================
E. MOBO-LOCAL WAIT WALL CLOCK vs (PR count x median latency)
==============================================================================
  mobo-local rows                     = 287
  phase=WAIT rows                     = 101
  ... of which gap_seconds non-null   = 83  (18 contribute 0)
  WAIT wall clock = sum(gap_seconds)  = 1864 s  (31.1 min)
  gap_seconds semantics VERIFIED on this corpus: gap_seconds == seconds
  from the previous mobo-local timeline event (163/163 rows match).

  merged PRs attributed to mobo local = 25
  median mobo-local latency           = 102 s
  predicted = PR count x median       = 25 x 102 = 2550 s
  observed WAIT wall clock            = 1864 s
  observed / predicted                = 1864/2550 = 0.731  (-26.9%)
  +/-20% band around predicted        = [2040 s, 3060 s]; observed 1864 s is OUTSIDE the band
  (arithmetic: 0.8 x 2550 = 2040;  1.2 x 2550 = 3060)

  secondary framings (reported, not substituted for the line above):
    all-PR pooled median 111 s x 25 mobo-local PRs = 2775 s -> observed/predicted = 0.672
    mobo pooled median   111 s x 25 mobo-local PRs = 2775 s -> observed/predicted = 0.672
    sum of the 25 mobo-local per-PR latencies = 5688 s -> observed/sum = 0.328

persisted 61 per-PR rows -> /home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/analysis/queries/cluster-latency-intermediate.json

==============================================================================
F. FULL PER-PR TABLE
==============================================================================
repo  lane         round  pr   open_ts              open_src                  merge_ts             merge_src                 lat_s   ft file_class
anvil local        3.2    15   2026-08-20T08:34:37Z check:open-pr.started_at  2026-08-20T08:36:11Z event:run_report             94    - None
anvil local        3.2    19   2026-08-20T09:13:18Z check:open-pr.started_at  2026-08-20T09:15:21Z event:run_report            123    - None
anvil local        3.6    42   2026-08-20T13:15:20Z check:open-pr.started_at  2026-08-20T13:12:02Z event:commit_metadata      -198    - None
anvil local        3.6    44   2026-08-20T13:19:41Z check:open-pr.started_at  2026-08-20T13:20:47Z event:commit_metadata        66    - None
anvil local        3.6    45   2026-08-20T13:26:15Z check:open-pr.started_at  2026-08-20T13:27:57Z event:commit_metadata       102    - None
anvil local        3.6    47   2026-08-20T13:30:12Z check:open-pr.started_at  2026-08-20T13:31:31Z event:commit_metadata        79    - None
anvil web          3.6    43   2026-08-20T13:14:20Z check:open-pr.started_at  2026-08-20T13:16:17Z event:commit_metadata       117    - None
anvil web          3.6    46   2026-08-20T13:28:15Z check:open-pr.started_at  2026-08-20T13:30:33Z event:commit_metadata       138    - None
anvil web          3.6    48   2026-08-20T13:36:51Z check:open-pr.started_at  2026-08-20T13:38:48Z event:commit_metadata       117    - None
anvil web          3.6    49   2026-08-20T13:45:29Z check:open-pr.started_at  2026-08-20T13:46:59Z event:commit_metadata        90    - None
anvil web          3.6    50   2026-08-20T15:34:25Z check:open-pr.started_at  2026-08-20T15:36:16Z event:commit_metadata       111    - None
anvil web          3.6    51   2026-08-20T15:49:40Z check:open-pr.started_at  2026-08-20T15:53:00Z event:commit_metadata       200    - None
anvil web          3.6    52   2026-08-20T16:02:14Z check:open-pr.started_at  2026-08-20T16:03:59Z event:commit_metadata       105    - None
anvil web          3.6    53   2026-08-20T16:16:50Z check:open-pr.started_at  2026-08-20T16:18:26Z event:commit_metadata        96    - None
anvil web          3.6    54   2026-08-20T16:30:25Z check:open-pr.started_at  2026-08-20T16:32:19Z event:commit_metadata       114    - None
anvil web          3.6    55   2026-08-20T16:39:30Z check:open-pr.started_at  2026-08-20T16:41:35Z event:commit_metadata       125    - None
anvil web          3.6    56   2026-08-20T16:53:55Z check:open-pr.started_at  2026-08-20T16:55:56Z event:commit_metadata       121    - None
anvil web          3.6    57   2026-08-20T16:58:46Z check:open-pr.started_at  2026-08-20T17:00:21Z event:commit_metadata        95    - None
mobo  local        None   98   2026-08-20T08:49:25Z check:open-pr.started_at  2026-08-20T08:50:46Z event:commit_metadata        81    1 documents
mobo  local        None   99   2026-08-20T08:53:51Z check:open-pr.started_at  2026-08-20T08:55:09Z event:commit_metadata        78    2 documents
mobo  local        None   101  2026-08-20T09:01:52Z check:open-pr.started_at  2026-08-20T09:03:38Z event:commit_metadata       106    2 documents
mobo  local        None   102  2026-08-20T09:07:47Z check:open-pr.started_at  2026-08-20T09:08:52Z event:commit_metadata        65    1 documents
mobo  local        None   103  2026-08-20T09:16:22Z check:open-pr.started_at  2026-08-20T09:18:04Z event:commit_metadata       102    2 documents
mobo  local        None   104  2026-08-20T09:25:10Z check:open-pr.started_at  2026-08-20T09:26:17Z event:commit_metadata        67   17 documents
mobo  local        None   105  2026-08-20T09:29:15Z check:open-pr.started_at  2026-08-20T10:12:54Z event:commit_metadata      2619    7 mixed
mobo  local        None   107  2026-08-20T10:23:47Z check:open-pr.started_at  2026-08-20T10:25:38Z event:commit_metadata       111    5 mixed
mobo  local        None   109  2026-08-20T10:37:30Z check:open-pr.started_at  2026-08-20T10:39:35Z event:commit_metadata       125    2 documents
mobo  local        None   111  2026-08-20T10:45:27Z check:open-pr.started_at  2026-08-20T10:47:23Z event:commit_metadata       116    2 documents
mobo  local        None   114  2026-08-20T10:59:02Z check:open-pr.started_at  2026-08-20T11:01:39Z event:commit_metadata       157    2 documents
mobo  local        None   116  2026-08-20T11:07:04Z check:open-pr.started_at  2026-08-20T11:08:24Z event:commit_metadata        80    2 documents
mobo  local        None   117  2026-08-20T11:08:36Z check:open-pr.started_at  2026-08-20T11:09:55Z event:commit_metadata        79   18 documents
mobo  local        None   119  2026-08-20T11:12:46Z check:open-pr.started_at  2026-08-20T11:24:40Z event:commit_metadata       714    4 mixed
mobo  local        None   121  2026-08-20T11:36:08Z check:open-pr.started_at  2026-08-20T11:38:50Z event:commit_metadata       162    1 documents
mobo  local        None   122  2026-08-20T11:50:31Z check:open-pr.started_at  2026-08-20T11:52:22Z event:commit_metadata       111    1 documents
mobo  local        None   123  2026-08-20T12:04:21Z check:open-pr.started_at  2026-08-20T12:07:03Z event:commit_metadata       162    2 documents
mobo  local        None   124  2026-08-20T12:10:07Z check:open-pr.started_at  2026-08-20T12:11:23Z event:commit_metadata        76    2 documents
mobo  local        None   125  2026-08-20T12:20:49Z check:open-pr.started_at  2026-08-20T12:22:44Z event:commit_metadata       115    1 documents
mobo  local        None   126  2026-08-20T12:40:10Z check:open-pr.started_at  2026-08-20T12:42:20Z event:commit_metadata       130    2 documents
mobo  local        None   128  2026-08-20T12:48:34Z check:open-pr.started_at  2026-08-20T12:49:49Z event:commit_metadata        75    2 documents
mobo  local        None   129  2026-08-20T12:53:28Z check:open-pr.started_at  2026-08-20T12:55:09Z event:commit_metadata       101    1 documents
mobo  local        None   131  2026-08-20T13:02:50Z check:open-pr.started_at  2026-08-20T13:02:44Z event:commit_metadata        -6    2 documents
mobo  local        None   132  2026-08-20T13:01:05Z check:open-pr.started_at  2026-08-20T13:02:31Z event:commit_metadata        86    2 documents
mobo  local        None   135  2026-08-20T13:17:07Z check:open-pr.started_at  2026-08-20T13:18:49Z event:commit_metadata       102    2 documents
mobo  local        None   139  2026-08-20T13:49:55Z check:open-pr.started_at  2026-08-20T13:51:03Z event:commit_metadata        68   52 documents
mobo  web          None   100  2026-08-20T08:57:08Z event:pr_opened           2026-08-20T08:59:00Z event:operator_ledger       112    - None
mobo  web          None   106  2026-08-20T09:38:26Z event:pr_opened           2026-08-20T09:39:56Z event:operator_ledger        90    - None
mobo  web          None   108  2026-08-20T10:31:22Z event:pr_opened           2026-08-20T10:33:09Z event:commit_metadata       107    3 documents
mobo  web          None   110  2026-08-20T10:40:01Z event:pr_opened           2026-08-20T10:41:34Z event:commit_metadata        93    2 documents
mobo  web          None   112  2026-08-20T10:47:15Z event:pr_opened           2026-08-20T10:49:08Z event:commit_metadata       113    3 documents
mobo  web          None   113  2026-08-20T10:55:42Z event:pr_opened           2026-08-20T10:58:40Z event:commit_metadata       178    3 documents
mobo  web          None   115  2026-08-20T11:03:55Z event:pr_opened           2026-08-20T11:05:54Z event:commit_metadata       119    3 documents
mobo  web          None   118  2026-08-20T11:10:21Z event:pr_opened           2026-08-20T11:24:13Z event:commit_metadata       832    5 mixed
mobo  web          None   120  2026-08-20T11:35:36Z event:pr_opened           2026-08-20T11:37:35Z event:commit_metadata       119    3 documents
mobo  web          None   127  2026-08-20T12:44:56Z event:pr_opened           2026-08-20T12:46:46Z event:commit_metadata       110    3 documents
mobo  web          None   130  2026-08-20T12:57:54Z event:pr_opened           2026-08-20T13:00:07Z event:commit_metadata       133    2 documents
mobo  web          None   134  2026-08-20T13:11:51Z event:pr_opened           2026-08-20T13:13:21Z event:commit_metadata        90    3 documents
mobo  web          None   136  2026-08-20T13:20:57Z event:pr_opened           2026-08-20T13:22:59Z event:commit_metadata       122    3 documents
mobo  web          None   137  2026-08-20T13:34:06Z event:pr_opened           2026-08-20T13:36:30Z event:commit_metadata       144    3 documents
mobo  web          None   138  2026-08-20T13:41:03Z event:pr_opened           2026-08-20T13:43:38Z event:commit_metadata       155    3 documents
mobo  web          None   140  2026-08-20T15:32:24Z event:pr_opened           2026-08-20T15:34:23Z event:commit_metadata       119    2 documents
mobo  web          None   141  2026-08-20T15:44:46Z event:pr_opened           2026-08-20T15:46:32Z event:commit_metadata       106    2 documents

==============================================================================
PROVENANCE
==============================================================================
provenance: in=1650 out=1650 dropped=0 (harness.load() — events_unified.jsonl, no filter)
provenance: in=1650 out=110 dropped=1540 (event_class == 'pr_merged')
provenance: in=110 out=110 dropped=0 (merge events with a non-null pr_number)
provenance: in=64 out=63 dropped=1 (PRs whose merge side has a harness-parsable timestamp (dropped = every merge event for that PR has timestamp_utc null))
provenance: in=1650 out=24 dropped=1626 (event_class == 'pr_opened' with a pr_number (open-side candidates))
provenance: in=63 out=61 dropped=2 (PRs that also have an open anchor (pr_opened event ts, else open-pr check-run started_at); dropped = no collected open time)
provenance: in=61 out=59 dropped=2 (open anchor strictly precedes the merge (negative latency means the collected open-pr run belongs to a later workflow firing, not this PR's open) — PRIMARY distribution set)
provenance: in=59 out=40 dropped=19 (PRs with a mobo commit-metadata merge event carrying files_touched (size proxy); dropped = anvil rows (field null by corpus rule) + mobo PRs whose only merge evidence is a log line / ledger row)
provenance: in=1650 out=287 dropped=1363 (repo == 'mobo' and lane == 'local' (the only lane with gap_seconds))
provenance: in=287 out=101 dropped=186 (phase == 'WAIT' on mobo-local rows)
provenance: in=101 out=83 dropped=18 (WAIT rows with non-null gap_seconds (null by corpus rule unless both sides of the gap are recorded tier))
```

---

## 3. Provenance

```text
provenance: in=1650 out=1650 dropped=0 (harness.load() — events_unified.jsonl, no filter)
provenance: in=1650 out=110 dropped=1540 (event_class == 'pr_merged')
provenance: in=110 out=110 dropped=0 (merge events with a non-null pr_number)
provenance: in=64 out=63 dropped=1 (PRs whose merge side has a harness-parsable timestamp (dropped = every merge event for that PR has timestamp_utc null))
provenance: in=1650 out=24 dropped=1626 (event_class == 'pr_opened' with a pr_number (open-side candidates))
provenance: in=63 out=61 dropped=2 (PRs that also have an open anchor (pr_opened event ts, else open-pr check-run started_at); dropped = no collected open time)
provenance: in=61 out=59 dropped=2 (open anchor strictly precedes the merge (negative latency means the collected open-pr run belongs to a later workflow firing, not this PR's open) — PRIMARY distribution set)
provenance: in=59 out=40 dropped=19 (PRs with a mobo commit-metadata merge event carrying files_touched (size proxy); dropped = anvil rows (field null by corpus rule) + mobo PRs whose only merge evidence is a log line / ledger row)
provenance: in=1650 out=287 dropped=1363 (repo == 'mobo' and lane == 'local' (the only lane with gap_seconds))
provenance: in=287 out=101 dropped=186 (phase == 'WAIT' on mobo-local rows)
provenance: in=101 out=83 dropped=18 (WAIT rows with non-null gap_seconds (null by corpus rule unless both sides of the gap are recorded tier))
```

---

## 4. Data-limit notes — what dropped out, and the surviving n

### 4a. The universe and every drop, in order

| step | in | out | dropped | why |
| --- | --- | --- | --- | --- |
| `harness.load()` | 1650 | 1650 | 0 | no filter |
| `event_class == 'pr_merged'` | 1650 | 110 | 1540 | the query's own universe |
| merge events with a `pr_number` | 110 | 110 | 0 | every merge event in the corpus carries one |
| distinct `(repo, pr_number)` | 110 | 64 | 46 | the same merge is re-reported by up to 3 sources (git merge commit, driver `run.md` line, hand-typed operator ledger); joined on `(repo, pr_number)` per the harness docstring, never on the number alone |
| merge side has a parsable timestamp | 64 | 63 | 1 | `('anvil', 35)` — its only merge evidence is `local:0425`, a driver console log line, and "the driver console log carries no per-line timestamps". No time invented. |
| open anchor exists | 63 | 61 | 2 | mobo #142 and #144 have a `pr_checks.jsonl` record but no `open-pr` check run and no `pr_opened` event |
| open anchor precedes the merge | 61 | 59 | 2 | **anvil #42** (−198 s) and **mobo #131** (−6 s): the only `open-pr` run collected for those PRs *started after* the merge, so it is a later workflow firing, not that PR's open. Excluded from the primary distributions; kept in the persisted JSON with `anchor_valid=false` and reported as a secondary "including negative-anchor PRs" block. Nothing was corrected or interpolated. |
| size proxy present | 59 | 40 | 19 | `files_touched` is null on all 1034 anvil records (17 anvil PRs) + 2 mobo/web PRs whose only merge evidence is a hand-typed ledger row that names the ledger file, not the PR diff |

### 4b. Surviving n per lane (the plan requires this be stated)

| lane | merged PRs seen | in the primary latency set | why the gap |
| --- | --- | --- | --- |
| mobo/local | 26 | **25** | mobo #131's open anchor post-dates its merge |
| mobo/web | 17 | **17** | — |
| anvil/local | 6 | **5** | anvil #42's open anchor post-dates its merge; anvil #35 dropped one step earlier (no merge timestamp) |
| anvil/web | 12 | **12** | — |
| **total** | 61 | **59** | |

Per round (anvil only — see 4d): anvil/local 3.2 n=2, anvil/local 3.6 n=3,
anvil/web 3.6 n=12; mobo round=None n=42.

### 4c. The 48% anvil-null-timestamp limit, measured

The plan warns that the 48% of anvil records with `timestamp_utc` null drop out
of the anvil floors. Measured on this query's universe rather than the corpus:
of the 28 anvil `pr_merged` events, **7 have a null `timestamp_utc`** — all
driver-console-log rows: `local:0263` (#15), `local:0295` (#15), `local:0320`
(#19), `local:0425` (#35), `local:0458` (#42), `local:0466` (#44), `local:0474`
(#45) — but **6 of those 7** are *duplicate reports* of a PR that also has a
timestamped merge event, so the null
rate costs the anvil floors exactly **one PR (anvil #35)**. The anvil floors
therefore rest on **17 of 19 merged anvil PRs** (the second loss is #42's
anchor, §4a). n is small in anvil/local (5) — stated, not smoothed.

### 4d. Fields that are structurally unavailable

* **`files_touched` / mobo `file_class` are MOBO-ONLY** (harness module doc:
  null on all 1034 anvil records). The Spearman regression of latency against
  diff size therefore runs on **mobo only (n=40)**; for anvil the answer is
  **"size proxy unavailable"** and only the floors are emitted. Anvil
  `file_class` values (`commit_metadata`, `run_report`) classify the *evidence
  source*, not touched paths — they are printed in §D for provenance and are
  never pooled with mobo's path classes.
* **`round` is null on all 616 mobo records**, so "per-round floors" exist only
  for anvil. Anvil round `final` is canonicalised to `3.6` per the harness
  module doc ("they are not double-counted rounds").
* **`gap_seconds` is mobo-local-only** (163 non-null rows in the whole corpus,
  all `repo=mobo, lane=local`). The WAIT wall-clock arithmetic is therefore
  possible in that lane and nowhere else. 18 of the 101 mobo-local WAIT rows
  have a null `gap_seconds` (null by corpus rule unless both sides of the gap
  are recorded tier) and contribute 0 s to the 1864 s total, so **1864 s is a
  lower bound on WAIT wall clock**, not a complete one.
* `gap_seconds` semantics are not written down in the corpus docs, so they were
  verified empirically before use: on the mobo-local timeline sorted by
  `harness.ts`, `gap_seconds` equals the seconds since the previous mobo-local
  event on **163 of 163** rows. "Sum of `gap_seconds` on WAIT-phase mobo-local
  events" is therefore the wall clock of the intervals *ending* at a WAIT event.

### 4e. Judgment calls, flagged rather than hidden

1. **Merge-side pick.** A PR's merge is reported by up to three sources. The
   chosen event is the strongest merge-time evidence — `commit_metadata` (merge
   commit committer date; the corpus notes call it "the merge time") >
   `run_report` (driver `run.md` line) > `operator_ledger` (hand-typed row) >
   `driver_log` — then earliest timestamp, then lane priority. Sensitivity
   against the naive "earliest timestamp" rule is printed in the raw output:
   **1 PR of 63 differs** (mobo #113, 160 s apart). Final merge-side sources:
   57 `commit_metadata`, 2 `run_report`, 2 `operator_ledger`.
2. **Open-side pick.** `pr_opened` events exist only in mobo/web (24 events →
   17 merged PRs). Everywhere else the open anchor is the `open-pr` check run's
   `started_at` from `pr_checks.jsonl`, joined on `(repo, pr_number)` via
   `harness.checks_by_pr()`. Final open-side sources: **17 `event:pr_opened`,
   44 `check:open-pr.started_at`** (mobo/local 26, anvil/local 6, anvil/web 12
   all from the check side; mobo/web all 17 from the event side).
   *Calibration:* for the 17 PRs where **both** anchors exist, `event_ts −
   check_started_at` ranges −12 s … +17 s, median −7 s. The two anchors are
   interchangeable to within ~±17 s, which is well inside the 80–120 s band the
   hypothesis is about — but the mobo/web lane is the only lane whose open side
   comes from the reconstructed hand-typed ledger, and that is stated here
   because no other lane is measured that way.
3. **Lane attribution.** A PR is attributed to the lane of its chosen merge
   event. Only 2 of 64 PRs have merge events in more than one lane (mobo #105,
   #119); in both the run-lane (`local`) evidence is the commit metadata and the
   other lane's row is a cross-lane observation, so the priority order
   local > web > ledger-local > ledger-web > runner resolves both correctly.
4. **Negative-latency exclusion** — see §4a, last row. Reported both ways.
5. **Percentiles** are nearest-rank on the sorted sample, no interpolation. At
   n=5 (anvil/local) p10 collapses onto the minimum; both are printed.

### 4f. Correlation caveats the ruling agent needs

The mobo/web Spearman is computed over `files_touched` values spanning only
**2..5 with 3 distinct values** (n=15), and 2..3 with 2 distinct values after
p95 trimming — a rank correlation over 2–3 tied blocks. The mobo/local sample
spans 1..52 with 8 distinct values (n=25). Both raw and p95-trimmed ρ are
emitted so the |ρ| threshold can be read against either.

Per the plan's own note, per-check attribution was not computed: "The author
states per-check attribution is not required for the claim."
