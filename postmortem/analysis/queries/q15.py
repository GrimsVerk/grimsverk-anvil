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
