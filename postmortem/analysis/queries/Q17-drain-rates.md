# Q17 — Per-round open→merge latency series and plan-drain rates, round 3.2 split at 09:35Z

**Query:** Q17 (`postmortem/hypotheses/consolidated-plan.md` § "Q17 — Per-round
open→merge latency series and plan-drain rates, round 3.2 split at 09:35Z").
**Serves:** H021.
**Harness:** `postmortem/analysis/harness.py` `HARNESS_VERSION` 1.0.1-frozen-20260826.
**Reused intermediate:** `postmortem/analysis/queries/cluster-latency-intermediate.json`
(Q15) — reused for open/merge anchors where it has them, extended where it does not.
**Script:** `postmortem/analysis/queries/q17.py`.
**Raw output also stored verbatim at:** `postmortem/analysis/queries/q17-raw-output.txt`.

Numbers and provenance only. No verdicts, no interpretation.

---

## 1. What H021 names, and whether Q17 could compute it

| H021's named quantity | computed? | where |
| --- | --- | --- |
| round 3.2 post-09:35 median latency | **YES** — 18 s (n=3, api anchors); 189 s (n=1, corpus anchors) | §5 |
| median latency "in all gated rounds" | **YES** for the two rounds that have any merges at all — 3.5 (n=1, flagged) and 3.6 (n=16). Rounds 2.0/2.1/2.2/3/3.1/3.3/3.4/4/setup merged **zero** PRs, so no latency series exists for them at all | §4 |
| round 3.2 plan-drain rate | **PARTLY** — derivable on the **web** lane only (3 rules run; see §6). On the **local** lane no rule fires: `branch` is present but names no plan artifact under the text rule, and the driver log's prose never names a plan document | §6, §8 |
| anvil web 3.6 plan-drain rate | **YES** — 0.993/h (P-B and P-E), 1.489/h (P-A) | §8 |
| ratio 3.2 : anvil-web-3.6 drain rate | **YES**, but it is rule-dependent: 0.00× (P-A) / 1.31× (P-B) / **2.18×** (P-E) / 1.89× (all merges) on web-vs-web | §8 |
| 3.6's projected drain time vs its remaining duration "at every point" | **NOT DERIVABLE as stated.** The formula needs the *plan queue size at each point*, which is H012/Q12's reconstruction and is explicitly out of this worker's scope. The **inverse** is computed instead and is fully mechanical: Q\*(t) = ⌊remaining_lifetime(t) / observed cycle cost⌋ at every merge point of every round-lane (§10). Feeding Q12's queue count in makes the comparison immediate: the projection exceeds the remaining lifetime exactly when queue(t) > Q\*(t) | §10 |
| "anvil web 3.6 drained its plan queue to zero" (falsifier arm 1) | **OUT OF SCOPE** — needs another cluster's queue count; no queue reconstruction was computed, per instruction | — |
| 3.2's pre- vs post-09:35 **drain** rates (falsifier arm 2) | **YES** — §8 "ROUND 3.2 SPLIT INTO PRE-/POST-09:35 DRAIN WINDOWS" | §8 |
| `file_class = plan` on merge events | **NOT COMPUTABLE on anvil.** On anvil rows `file_class` classifies the EVIDENCE SOURCE (ledger / driver_log / commit_metadata / run_report), not the touched paths (harness module doc). Three substitute rules are used instead and all three are reported | §6 |

## 2. Sources and their tiers

| source | what it anchors | tier label used here |
| --- | --- | --- |
| `pr_checks.jsonl` `merged_at` and the `open-pr` check run's `started_at` | SOURCE A, all 32 merged anvil PRs | **api** (GitHub REST, `postmortem/api/README.md`) — outside the corpus `{recorded, derived, reconstructed}` vocabulary; never silently pooled with corpus times |
| `cluster-latency-intermediate.json` rows (Q15) | SOURCE B, 18 anvil PRs | as labelled per row: `recorded` (run.md event line), `derived` (merge-commit committer date) |
| anvil ledger rows (`ts_source == ledger_table_time_cell`) | SOURCE B extension, the round-3.2 web merges Q15 lacks | **reconstructed** |

Measured corpus-minus-api drift on the 24 PRs where both exist (§3): merge anchor
min −98 s, median −1 s, max +166 s; open anchor min −8 s, median 0 s, max 0 s.
The `reconstructed` ledger merge anchors carry the whole spread (−98 s … +166 s);
every `derived` commit anchor is within 1 s of the API. For comparison,
`preflight-calibration.md` measured reconstructed-vs-machine drift of +56 s …
+5841 s on mobo.

---

## 3. Query code (reproducible as-is)

Run from `postmortem/analysis/queries/` on branch `postmortem_anvil`:

```bash
cd /home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/analysis/queries
python3 q17.py
```

```python
#!/usr/bin/env python3
"""Q17 — Per-round open->merge latency series and plan-drain rates,
round 3.2 split at 09:35Z (serves H021).

Numbers + provenance only. No verdicts.

All loading / tier filtering / timestamp parsing / id reading / check joins go
through the frozen harness (postmortem/analysis/harness.py, 1.0.1). The shared
latency table cluster-latency-intermediate.json (Q15) is REUSED for open/merge
anchors where it has them and EXTENDED from the events file where it does not.
"""

import json
import re
import statistics as st
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import harness  # noqa: E402

LAT_TABLE = HERE / "cluster-latency-intermediate.json"
SPLIT = datetime(2026, 8, 20, 9, 35, 0, tzinfo=timezone.utc)

print(f"Q17 — harness {harness.HARNESS_VERSION}")
print(f"split instant (merge time) = {SPLIT.strftime('%Y-%m-%dT%H:%M:%SZ')}")
print()


def fmt(t):
    return t.strftime("%Y-%m-%dT%H:%M:%SZ") if t else "-"


def med(v):
    return int(st.median(v)) if v else None


def dist(v):
    if not v:
        return "n=0"
    s = sorted(v)
    return (f"n={len(s):<3} min={s[0]:<6} median={med(s):<6} max={s[-1]:<6} "
            f"mean={st.mean(s):.1f}  values={s}")


def text(r):
    return " ".join(str(r.get(k) or "") for k in ("raw", "notes"))


def keylab(k):
    return f"PR#{k[1]}" if k[0] == "pr" else (f"merge#{k[1]}" if k[0] == "idx" else k[1])


# =====================================================================
# 0. LOAD + TIMESTAMP SURVIVAL
# =====================================================================
rows = harness.load()
harness.provenance(1650, len(rows), "harness.load() — events_unified.jsonl, no filter")

anvil = [r for r in rows if r["repo"] == "anvil"]
harness.provenance(rows, anvil, "repo == 'anvil' (Q17 is anvil-only; mobo rows carry no "
                                "round and a different id / file_class space)")


def rc(r):
    """Canonical anvil round: harness module doc — round 'final' IS round 3.6."""
    v = r.get("round")
    return "3.6" if v == "final" else v


anv_ts = [r for r in anvil if harness.ts(r)]
harness.provenance(anvil, anv_ts, "anvil rows with a harness-parsable timestamp_utc "
                                  "(the documented 48%-null limit; no time is invented)")

print("=" * 78)
print("0. TIMESTAMP SURVIVAL ON ANVIL, PER CANONICAL ROUND AND LANE")
print("=" * 78)
tot = Counter((r["lane"], str(rc(r))) for r in anvil)
sur = Counter((r["lane"], str(rc(r))) for r in anv_ts)
print(f"{'lane':<7}{'round':<8}{'records':>8}{'with ts':>9}{'ts %':>8}")
for k in sorted(tot, key=lambda k: (k[0], k[1])):
    print(f"{k[0]:<7}{k[1]:<8}{tot[k]:>8}{sur[k]:>9}{100 * sur[k] / tot[k]:>7.1f}%")
print(f"{'ALL':<7}{'':<8}{sum(tot.values()):>8}{sum(sur.values()):>9}"
      f"{100 * sum(sur.values()) / sum(tot.values()):>7.1f}%")

# =====================================================================
# 1. ROUND / LANE ATTRIBUTION OF EVERY MERGED ANVIL PR
# =====================================================================
# RULE (mechanical): a PR is attributed to canonical round R iff EVERY
# events_unified record carrying that pr_number has canonical round R. PRs whose
# events span >1 round are reported AMBIGUOUS and excluded (none turn out to be).
checks = harness.load_checks()
anv_checks = [c for c in checks if c["repo"] == "anvil"]
harness.provenance(checks, anv_checks, "pr_checks.jsonl records with repo=='anvil' "
                                       "(join key (repo, pr_number), never the number alone)")
cbp = harness.checks_by_pr(checks)

merged = [c for c in anv_checks if c.get("merged_at")]
harness.provenance(anv_checks, merged, "anvil PRs with non-null merged_at in pr_checks.jsonl "
                                       "(GitHub REST API); dropped = never merged")

ev_by_pr = defaultdict(list)
for r in anvil:
    if r.get("pr_number") is not None:
        ev_by_pr[r["pr_number"]].append(r)

pr_round, pr_lane, ambiguous = {}, {}, []
lane_disagree = []
for c in merged:
    n = c["number"]
    evs = ev_by_pr.get(n, [])
    rs = {str(rc(e)) for e in evs}
    ls = {e["lane"] for e in evs}
    if len(rs) == 1:
        pr_round[n] = rs.pop()
    else:
        ambiguous.append((n, sorted(rs)))
    pr_lane[n] = (list(ls)[0] if len(ls) == 1 else "/".join(sorted(ls)))
    cl = c.get("lanes") or []
    if len(cl) == 1 and len(ls) == 1 and cl[0] != pr_lane[n]:
        lane_disagree.append((n, pr_lane[n], cl))

harness.provenance(merged, [c for c in merged if c["number"] in pr_round],
                   "merged anvil PRs with an UNAMBIGUOUS canonical round (every event "
                   "carrying that pr_number agrees)")
print()
print(f"merged anvil PRs: {len(merged)}   round-ambiguous: {len(ambiguous)} {ambiguous}")
print(f"lane disagreements events-vs-pr_checks: {len(lane_disagree)} {lane_disagree}")
print(f"{'PR':<5}{'round':<7}{'lane':<7}{'#events carrying pr':>21}   merged_at (api)")
for n in sorted(pr_round):
    print(f"{n:<5}{pr_round[n]:<7}{pr_lane[n]:<7}{len(ev_by_pr.get(n, [])):>21}   "
          f"{cbp[('anvil', n)]['merged_at']}")
print("  PR#37 is attributed by a SINGLE event (local:0495, a round-3.6 ledger row "
      "naming it); flagged, not corrected.")

# =====================================================================
# 2. LATENCY SERIES — SOURCE A (GitHub REST API, pr_checks.jsonl)
# =====================================================================
# open  = min started_at of the 'open-pr' check run (the same open anchor the Q15
#         intermediate table uses on every anvil row)
# merge = merged_at
# TIER: pr_checks.jsonl is the GitHub REST API pass (postmortem/api/README.md),
# OUTSIDE the corpus {recorded, derived, reconstructed} vocabulary. Labelled
# 'api' everywhere and never silently pooled with corpus timestamps.
def open_check(repo, n):
    c = cbp.get((repo, n))
    if not c:
        return None
    s = [harness.to_utc(cr.get("started_at")) for cr in c["check_runs"]
         if cr.get("name") == "open-pr" and cr.get("started_at")]
    s = [x for x in s if x]
    return min(s) if s else None


A = {}
for c in merged:
    n = c["number"]
    o, m = open_check("anvil", n), harness.to_utc(c["merged_at"])
    if o is None:
        continue
    A[n] = dict(pr=n, round=pr_round.get(n), lane=pr_lane.get(n), open=o, merge=m,
                lat=int((m - o).total_seconds()),
                rev_inc=c.get("review_incomplete_at_merge"),
                m_r_start=c.get("merge_minus_review_start"),
                m_r_end=c.get("merge_minus_review_end"))
harness.provenance(merged, A, "merged anvil PRs that also carry an 'open-pr' check-run "
                              "started_at (SOURCE A open anchor)")
A_valid = {n: d for n, d in A.items() if d["lat"] >= 0}
harness.provenance(A, A_valid, "SOURCE A rows whose open anchor strictly precedes the merge "
                               "(negative = the collected open-pr run belongs to a later "
                               "workflow firing, not this PR's open — Q15's own rule)")

print()
print("=" * 78)
print("2. SOURCE A — per-PR open->merge latency, GitHub REST API (tier: api)")
print("   open = open-pr check started_at ; merge = merged_at")
print("=" * 78)
print(f"{'pr':<5}{'round':<7}{'lane':<7}{'open (api)':<22}{'merge (api)':<22}"
      f"{'lat_s':>7}  {'rev_inc':<8}{'m-rev_end':>10}")
for n in sorted(A):
    d = A[n]
    flag = "" if d["lat"] >= 0 else "   <-- NEGATIVE, excluded"
    print(f"{n:<5}{str(d['round']):<7}{d['lane']:<7}{fmt(d['open']):<22}{fmt(d['merge']):<22}"
          f"{d['lat']:>7}  {str(d['rev_inc']):<8}{str(d['m_r_end']):>10}{flag}")

# =====================================================================
# 3. LATENCY SERIES — SOURCE B (corpus events; Q15 table reused + extended)
# =====================================================================
lat_tbl = json.loads(LAT_TABLE.read_text(encoding="utf-8"))
tbl_anvil = {r["pr_number"]: r for r in lat_tbl["rows"] if r["repo"] == "anvil"}
print()
print("=" * 78)
print("3. SOURCE B — corpus-event anchors (Q15 shared table reused + extended)")
print("=" * 78)
print(f"cluster-latency-intermediate.json (Q15, harness {lat_tbl['harness_version']}): "
      f"{len(lat_tbl['rows'])} rows, {len(tbl_anvil)} anvil (PRs {sorted(tbl_anvil)})")
print(f"Anvil merged PRs the shared table LACKS: {sorted(set(pr_round) - set(tbl_anvil))}")
print("  -> reason: Q15's merge side required event_class=='pr_merged'. On the anvil WEB")
print("     lane the round-3.2 merges are ledger rows with event_class=='other' whose")
print("     column-2 label is 'MERGED' / 'merge N', so they never entered that table.")
print()
print("EXTENSION RULES (stated; anvil file_class is NEVER used — it classifies the")
print("EVIDENCE SOURCE, not touched paths, per the harness module doc):")
print("  merge anchor candidate  iff  event_class=='pr_merged'")
print("      OR notes matches   column 2 = '<optional **>MERGE|MERGED|merge <n><**>'")
print("      OR raw matches     'PR #<this pr> ... merged'")
print("      (a bare /merge/ in raw is NOT enough: 'arm-auto-merge' is a check name)")
print("  open anchor candidate  iff  notes matches  column 2 = 'push + open'")
print("      else fall back to the Q15 table's own open anchor for that PR")
print("  tie-break: Q15's SRC_PRIO commit_metadata > run_report > operator_ledger >")
print("  driver_log > other, then earliest timestamp, then event_id.")

RE_LEDGER_MERGE = re.compile(
    r"column 2 = '(?:\*\*)?(?:MERGED|MERGE|merge \d+)(?:\*\*)?'", re.I)
RE_LEDGER_OPEN = re.compile(r"column 2 = 'push \+ open'", re.I)
RE_MERGE_MARK = re.compile(r"\bMerge \d+\b|PR ?#\d+\b[^.|]{0,25}\bmerged\b", re.I)
_SHA = re.compile(r"@[0-9a-f]{7,40}$")


def ev_source_kind(r):
    """Q15's ev_source_kind2 verbatim (plus the ledger_table_time_cell case, which
    Q15 never met because it only looked at event_class=='pr_merged' rows)."""
    ref = r.get("source_ref") or ""
    path = r.get("source_path") or ""
    if (r.get("ts_source") == "commit_committer_date" or path == "(git)"
            or _SHA.search(ref)):
        return "event:commit_metadata"
    if r.get("ts_source") == "run_md_event_line" or "run.md" in path or "run.md" in ref:
        return "event:run_report"
    if path.endswith(".log"):
        return "event:driver_log"
    if ref.startswith("origin/chore/test-report"):
        return "event:operator_ledger"
    if r.get("ts_source") == "ledger_table_time_cell":
        return "event:operator_ledger"
    return "event:other"


SRC_PRIO = {"event:commit_metadata": 0, "event:run_report": 1,
            "event:operator_ledger": 2, "event:driver_log": 3, "event:other": 4}


def is_merge_event(r, n=None):
    if r["event_class"] == "pr_merged":
        return True
    if RE_LEDGER_MERGE.search(r.get("notes") or ""):
        return True
    if n is not None and re.search(rf"PR ?#{n}\b[^.|]{{0,25}}\bmerged\b",
                                   r.get("raw") or "", re.I):
        return True
    return False


B, b_detail = {}, {}
for n in sorted(pr_round):
    evs = ev_by_pr.get(n, [])
    o_ts = m_ts = o_src = m_src = m_tier = o_tier = None
    if n in tbl_anvil and tbl_anvil[n].get("merge_ts"):
        t = tbl_anvil[n]
        m_ts, m_src, m_tier = (harness.to_utc(t["merge_ts"]),
                               t["merge_source"] + " [Q15 table]", t["merge_tier"])
    else:
        cand = [e for e in evs if harness.ts(e) and is_merge_event(e, n)]
        if cand:
            p = sorted(cand, key=lambda e: (SRC_PRIO[ev_source_kind(e)],
                                            harness.ts(e), e["event_id"]))[0]
            m_ts, m_src, m_tier = (harness.ts(p),
                                   ev_source_kind(p) + f" [{p['event_id']}]",
                                   p["evidence_tier"])
    ocand = [e for e in evs if harness.ts(e) and RE_LEDGER_OPEN.search(e.get("notes") or "")]
    if ocand:
        p = sorted(ocand, key=lambda e: (SRC_PRIO[ev_source_kind(e)],
                                         harness.ts(e), e["event_id"]))[0]
        o_ts, o_src, o_tier = (harness.ts(p), ev_source_kind(p) + f" [{p['event_id']}]",
                               p["evidence_tier"])
    elif n in tbl_anvil:
        o_ts, o_src, o_tier = (harness.to_utc(tbl_anvil[n]["open_ts"]),
                               tbl_anvil[n]["open_source"] + " [Q15 table]", "api")
    b_detail[n] = dict(pr=n, round=pr_round[n], lane=pr_lane[n], open=o_ts, open_src=o_src,
                       open_tier=o_tier, merge=m_ts, merge_src=m_src, merge_tier=m_tier)
    if o_ts and m_ts:
        B[n] = dict(b_detail[n], lat=int((m_ts - o_ts).total_seconds()))

harness.provenance(len(pr_round), len(B),
                   "merged anvil PRs with BOTH a corpus-event open anchor and a corpus-event "
                   "merge anchor (SOURCE B); dropped = one side has no parsable timestamp")
B_valid = {n: d for n, d in B.items() if d["lat"] >= 0}
harness.provenance(B, B_valid, "SOURCE B rows whose open anchor strictly precedes the merge")

print()
print(f"{'pr':<5}{'rnd':<6}{'lane':<7}{'open (corpus)':<21}{'open source':<40}"
      f"{'merge (corpus)':<21}{'merge source':<44}{'merge tier':<15}{'lat_s':>7}")
for n in sorted(b_detail):
    d = b_detail[n]
    print(f"{n:<5}{d['round']:<6}{d['lane']:<7}{fmt(d['open']):<21}{str(d['open_src'])[:39]:<40}"
          f"{fmt(d['merge']):<21}{str(d['merge_src'])[:43]:<44}{str(d['merge_tier']):<15}"
          f"{B[n]['lat'] if n in B else '-':>7}")

print()
print("  TIER DRIFT — corpus anchor minus API anchor, per PR (s; negative = corpus earlier).")
print("  preflight-calibration.md measured reconstructed-vs-machine drift +56 s .. +5841 s "
      "on mobo.")
dm, do = [], []
for n in sorted(B):
    if n in A:
        d1 = int((B[n]["merge"] - A[n]["merge"]).total_seconds())
        d2 = int((B[n]["open"] - A[n]["open"]).total_seconds())
        dm.append(d1)
        do.append(d2)
        print(f"    PR#{n:<3} round={B[n]['round']:<5} merge_drift={d1:>6}s  "
              f"open_drift={d2:>6}s   merge_tier={B[n]['merge_tier']:<14} "
              f"open_tier={B[n]['open_tier']}")
print(f"    merge-anchor drift n={len(dm)} min={min(dm)} median={med(dm)} max={max(dm)}")
print(f"    open-anchor  drift n={len(do)} min={min(do)} median={med(do)} max={max(do)}")

# =====================================================================
# 4. PER-ROUND LATENCY SERIES + GATE STATE
# =====================================================================
print()
print("=" * 78)
print("4. PER-ROUND OPEN->MERGE LATENCY SERIES  (n<3 flagged)")
print("=" * 78)


def series(store, rnd, lane=None):
    return sorted(d["lat"] for d in store.values()
                  if d["round"] == rnd and (lane is None or d["lane"] == lane))


rounds = sorted({d["round"] for d in A.values()})
print("Rounds with ZERO merged PRs (no latency series exists at all): "
      f"{sorted({str(rc(r)) for r in anvil} - set(rounds))}")
print()
print("SOURCE A (api anchors — the only source covering every merged PR):")
print(f"  {'round':<7}{'lane':<7}{'n':>4}{'min':>7}{'median':>8}{'max':>7}   values")
for rnd in rounds:
    for lane in [None] + sorted({d["lane"] for d in A_valid.values() if d["round"] == rnd}):
        v = series(A_valid, rnd, lane)
        if not v:
            continue
        print(f"  {rnd:<7}{(lane or 'BOTH'):<7}{len(v):>4}{v[0]:>7}{med(v):>8}{v[-1]:>7}   "
              f"{v}{'  <FLAG n<3>' if len(v) < 3 else ''}")
print()
print("SOURCE B (corpus-event anchors — thinner):")
for rnd in sorted({d["round"] for d in B_valid.values()}):
    for lane in [None] + sorted({d["lane"] for d in B_valid.values() if d["round"] == rnd}):
        v = series(B_valid, rnd, lane)
        if not v:
            continue
        print(f"  {rnd:<7}{(lane or 'BOTH'):<7}{len(v):>4}{v[0]:>7}{med(v):>8}{v[-1]:>7}   "
              f"{v}{'  <FLAG n<3>' if len(v) < 3 else ''}")

print()
print("GATE STATE per round (pr_checks.jsonl, tier api). review_incomplete_at_merge = a")
print("non-skipped 'review' run had no completed_at, or one later than merged_at.")
print(f"  {'round':<7}{'merged':>7}{'rev_incomplete':>15}{'gated':>7}   merge-minus-review_end")
for rnd in rounds:
    ds = [d for d in A.values() if d["round"] == rnd]
    inc = [d for d in ds if d["rev_inc"]]
    ends = sorted(d["m_r_end"] for d in ds if d["m_r_end"] is not None)
    print(f"  {rnd:<7}{len(ds):>7}{len(inc):>15}{len(ds) - len(inc):>7}   "
          f"min={ends[0]} median={med(ends)} max={ends[-1]}   incomplete "
          f"PRs {[d['pr'] for d in inc]}")
print("  Gated-round baseline (rounds where EVERY merge waited for review): "
      f"{[r for r in rounds if not any(d['rev_inc'] for d in A.values() if d['round'] == r)]}")

# =====================================================================
# 5. ROUND 3.2 SPLIT AT 09:35:00Z
# =====================================================================
print()
print("=" * 78)
print(f"5. ROUND 3.2 SPLIT AT {fmt(SPLIT)} (split on MERGE time)")
print("=" * 78)
for name, store in (("SOURCE A (api)", A_valid), ("SOURCE B (corpus)", B_valid)):
    print(f"\n{name}:")
    for lane in (None, "web", "local"):
        pre = sorted(d["lat"] for d in store.values()
                     if d["round"] == "3.2" and d["merge"] < SPLIT
                     and (lane is None or d["lane"] == lane))
        post = sorted(d["lat"] for d in store.values()
                      if d["round"] == "3.2" and d["merge"] >= SPLIT
                      and (lane is None or d["lane"] == lane))
        lbl = lane or "BOTH LANES"
        print(f"  {lbl:<11} pre-09:35  {dist(pre)}")
        print(f"  {lbl:<11} post-09:35 {dist(post)}")
        if pre and post:
            print(f"  {lbl:<11} median pre={med(pre)}s  post={med(post)}s  "
                  f"ratio pre/post = {med(pre) / med(post):.2f}x")
print()
print("  PRs on each side of the split (SOURCE A merge time):")
for side, sel in (("pre", lambda d: d["merge"] < SPLIT), ("post", lambda d: d["merge"] >= SPLIT)):
    print(f"    {side:<5} {sorted(d['pr'] for d in A_valid.values() if d['round'] == '3.2' and sel(d))}")
print()
print("  Post-09:35 round-3.2 medians against EVERY other round's median (SOURCE A):")
post32 = sorted(d["lat"] for d in A_valid.values() if d["round"] == "3.2" and d["merge"] >= SPLIT)
for rnd in rounds:
    v = series(A_valid, rnd)
    excl = sorted(d["lat"] for d in A_valid.values()
                  if d["round"] == rnd and not (rnd == "3.2" and d["merge"] >= SPLIT))
    print(f"    round {rnd:<5} median={med(v)}s (n={len(v)})   "
          f"excluding post-09:35 3.2: median={med(excl)}s (n={len(excl)})")
print(f"    round 3.2 post-09:35 median = {med(post32)}s (n={len(post32)})")

# =====================================================================
# 6. PLAN-LANDING MERGES — rules
# =====================================================================
print()
print("=" * 78)
print("6. PLAN-LANDING MERGES — identification rules")
print("=" * 78)
print("""CAUTION honoured (harness module doc): on ANVIL rows file_class classifies the
EVIDENCE SOURCE (ledger / driver_log / commit_metadata / run_report), NOT the
touched paths. The plan's literal 'merge events with file_class = plan' is
therefore NOT COMPUTABLE on anvil. Q08's cluster-queue intermediate reached the
same conclusion and parked every anvil merge under 'plan_merge_unknown_anvil'.
Three explicit substitutes are run; all three are reported, none is preferred
silently.

  RULE P-A (branch name). A merged PR counts iff some record carrying that
  pr_number has a non-null `branch` matching  ^docs/(oracle-)?plans?[-/] .
  MEASURED DEFECTS: (i) the driver names its PLAN-phase worker branch
  docs/plan-<runstamp>--run-<lane> whether or not a plan was written, so P-A
  counts PRs whose own text says none was; (ii) `branch` is null on EVERY
  web-lane round-3.2 PR, so P-A is structurally blind on exactly the lane H021
  is about.

  RULE P-B (artifact text, PR-joined). A merged PR counts iff some record
  carrying that pr_number matches the plan-ARTIFACT regex below AND no record
  carrying it matches the negation regex. This joins the web ledger's
  'push + open' row (which describes what the PR contains) to the merge via
  pr_number. Structurally blind where the lane's prose is terse (the local
  driver log names only the branch).

  RULE P-E (artifact text, EVENT-level). An EVENT counts iff it carries a merge
  marker AND matches the plan-artifact regex AND not the negation. P-E is the
  only rule that reaches round-3.2 web's merges 11-13, which the ledger records
  WITHOUT a PR number and which pr_checks.jsonl therefore does not contain.

  All judgment is confined to these three regexes, printed verbatim:""")
RE_PLAN_BRANCH = re.compile(r"^docs/(oracle-)?plans?[-/]")
RE_PLAN_TEXT = re.compile(
    r"docs/plans/|`covers:|covers:\s*\[|\bslug:\s|plan\s+`[a-z0-9][a-z0-9-]*`|"
    r"\bmilestone plan\b|amended the (existing )?[`a-z0-9-]*\s*plan|"
    r"\bplan\b[^.]{0,40}\b\d{2,4}\s+lines\b|\bplan has landed\b", re.I)
RE_PLAN_NEG = re.compile(
    r"no plan written|instead of planning|rather than writing a plan", re.I)
RE_PLAN_AMEND = re.compile(r"amend(?:ed|ing|s)? the [^.|]{0,40}plan", re.I)
print(f"    P-A branch   : {RE_PLAN_BRANCH.pattern}")
print(f"    plan artifact: {RE_PLAN_TEXT.pattern}")
print(f"    negation     : {RE_PLAN_NEG.pattern}")
print(f"    amendment    : {RE_PLAN_AMEND.pattern}   (sub-flag, not a separate rule)")

plan_A, plan_B, plan_neg, plan_amend = {}, {}, {}, {}
for n in sorted(pr_round):
    evs = ev_by_pr.get(n, [])
    br = [e.get("branch") for e in evs if e.get("branch")]
    plan_A[n] = any(RE_PLAN_BRANCH.match(b) for b in br)
    hits = [e["event_id"] for e in evs if RE_PLAN_TEXT.search(text(e))]
    negs = [e["event_id"] for e in evs if RE_PLAN_NEG.search(text(e))]
    plan_neg[n] = negs
    plan_B[n] = bool(hits) and not negs
    plan_amend[n] = plan_B[n] and any(RE_PLAN_AMEND.search(text(e)) for e in evs)

print()
print(f"{'pr':<5}{'round':<7}{'lane':<7}{'branch(es) on record':<42}{'P-A':<6}{'P-B':<6}"
      f"{'amend':<7}negation hits")
for n in sorted(pr_round):
    br = sorted({e["branch"] for e in ev_by_pr.get(n, []) if e.get("branch")})
    print(f"{n:<5}{pr_round[n]:<7}{pr_lane[n]:<7}"
          f"{(', '.join(br) or '(none on record)')[:41]:<42}"
          f"{str(plan_A[n]):<6}{str(plan_B[n]):<6}{str(plan_amend[n]):<7}{plan_neg[n] or ''}")
print()
print(f"P-A and P-B disagree on PRs: {[n for n in sorted(pr_round) if plan_A[n] != plan_B[n]]}")
print("PRs with NO `branch` on any record (P-A structurally blind): "
      f"{[n for n in sorted(pr_round) if not any(e.get('branch') for e in ev_by_pr.get(n, []))]}")
print("Rule coverage per (round, lane) — which rule has evidence to work with at all:")
print(f"  {'round':<7}{'lane':<7}{'merged PRs':>11}{'with branch':>13}{'with plan-text or neg':>23}")
for rnd in rounds:
    for lane in ("local", "web"):
        ms = [n for n in pr_round if pr_round[n] == rnd and pr_lane[n] == lane]
        if not ms:
            continue
        nb = sum(1 for n in ms if any(e.get("branch") for e in ev_by_pr[n]))
        nt = sum(1 for n in ms if any(RE_PLAN_TEXT.search(text(e)) or RE_PLAN_NEG.search(text(e))
                                      for e in ev_by_pr[n]))
        print(f"  {rnd:<7}{lane:<7}{len(ms):>11}{nb:>13}{nt:>23}")

# ---- P-E: event-level merge inventory ------------------------------------
print()
print("""EVENT-LEVEL MERGE INVENTORY (rule P-E). A record is a merge record iff
  event_class=='pr_merged'
  OR its notes carry a ledger column-2 label MERGE / MERGED / merge <n>
  OR it is a LEDGER row (notes start 'ledger table row') whose raw carries a
     'Merge <n>' merge index.
The generic phrase 'PR #<n> merged' alone is NOT enough at event level: it also
occurs in findings and in commit subjects that only DISCUSS a merge (e.g. F33's
'PR #30 merged into run/web while the review check was still running'). Records
are then collapsed to distinct merges by (round, lane, key), key = pr_number when
present, else the 'Merge <n>' index; an index-keyed merge whose time is within
90 s of a PR-keyed merge in the same round-lane is dropped as the same merge
recorded twice.
Merge TIME for a PR-keyed merge falls back to pr_checks merged_at (tier api) when
every corpus record of that merge has a null timestamp — otherwise merges 3, 4,
8 of round-3.2 web (ledger time cells redacted to '08:35:5xZ' etc.) could not be
placed on either side of the 09:35 split at all.""")


def is_merge_record(r):
    if r["event_class"] == "pr_merged":
        return True
    if RE_LEDGER_MERGE.search(r.get("notes") or ""):
        return True
    if (r.get("notes") or "").startswith("ledger table row") and \
            re.search(r"\bmerge \d+\b", r.get("raw") or "", re.I):
        return True
    return False


merge_events = [r for r in anvil if is_merge_record(r)]
harness.provenance(anvil, merge_events, "anvil records that are merge records "
                                        "(event_class pr_merged | ledger column-2 label "
                                        "MERGE/MERGED/merge <n> | ledger row carrying a "
                                        "'Merge <n>' index)")

groups = defaultdict(list)
for r in merge_events:
    n = r.get("pr_number")
    if n is not None:
        key = ("pr", n)
    else:
        m = re.search(r"\bmerge (\d+)\b", r.get("raw") or "", re.I)
        key = ("idx", m.group(1)) if m else ("ev", r["event_id"])
    groups[(str(rc(r)), r["lane"], key)].append(r)
harness.provenance(merge_events, groups, "merge records collapsed to distinct merges by "
                                         "(canonical round, lane, pr_number | 'Merge <n>' index)")

pe = {}
for k, evs in groups.items():
    ts = sorted([harness.ts(e) for e in evs if harness.ts(e)])
    t = ts[0] if ts else None
    tsrc = "corpus" if t else "-"
    hit = any(RE_PLAN_TEXT.search(text(e)) for e in evs)
    neg = any(RE_PLAN_NEG.search(text(e)) for e in evs)
    amd = any(RE_PLAN_AMEND.search(text(e)) for e in evs)
    if k[2][0] == "pr":  # a PR-keyed merge also sees that PR's 'push + open' row
        n = k[2][1]
        hit = hit or any(RE_PLAN_TEXT.search(text(e)) for e in ev_by_pr[n])
        neg = neg or any(RE_PLAN_NEG.search(text(e)) for e in ev_by_pr[n])
        amd = amd or any(RE_PLAN_AMEND.search(text(e)) for e in ev_by_pr[n])
        if t is None and n in A:
            t, tsrc = A[n]["merge"], "api merged_at"
    pe[k] = dict(ts=t, ts_src=tsrc, plan=hit and not neg,
                 amend=amd and hit and not neg, evs=[e["event_id"] for e in evs])

dupes = []
for k in list(pe):
    if k[2][0] != "idx" or pe[k]["ts"] is None:
        continue
    for k2 in pe:
        if k2[0] == k[0] and k2[1] == k[1] and k2[2][0] == "pr" and pe[k2]["ts"] \
                and abs((pe[k]["ts"] - pe[k2]["ts"]).total_seconds()) <= 90:
            dupes.append((k, k2))
            del pe[k]
            break
harness.provenance(len(groups), len(pe),
                   "index-keyed merges dropped as duplicates of a PR-keyed merge in the same "
                   f"round-lane within 90 s: {[(a[0], a[1], a[2], '==', b[2]) for a, b in dupes]}")

print()
print(f"  {'round':<7}{'lane':<7}{'key':<12}{'ts (earliest)':<22}{'ts src':<14}{'plan(P-E)':<11}"
      f"{'amend':<7}{'neg':<6}records")
for k in sorted(pe, key=lambda k: (k[0], k[1], pe[k]["ts"] or harness.to_utc("2000-01-01T00:00:00Z"))):
    neg = any(RE_PLAN_NEG.search(text(e)) for e in groups[k]) or \
        (k[2][0] == "pr" and any(RE_PLAN_NEG.search(text(e)) for e in ev_by_pr[k[2][1]]))
    print(f"  {k[0]:<7}{k[1]:<7}{keylab(k[2]):<12}{fmt(pe[k]['ts']):<22}{pe[k]['ts_src']:<14}"
          f"{str(pe[k]['plan']):<11}{str(pe[k]['amend']):<7}{str(neg):<6}{pe[k]['evs']}")

# =====================================================================
# 7. ROUND LIFETIMES
# =====================================================================
print()
print("=" * 78)
print("7. ROUND LIFETIMES from timestamped anvil events (canonical round)")
print("=" * 78)
CLOCKLESS = harness.to_utc("2026-08-20T00:00:00Z")
clocked = [r for r in anv_ts if harness.ts(r) != CLOCKLESS]
harness.provenance(anv_ts, clocked, "timestamped anvil rows EXCLUDING the date-only stamp "
                                    "2026-08-20T00:00:00Z (records with a parsable date but "
                                    "no clock time — e.g. the OD-n decision documents)")
print("Two lifetimes per (round, lane): over all timestamped records, and over")
print("clock-timed records only (the date-only 00:00:00Z stamps drag some rounds to")
print("midnight). The clock-timed span is the one used for the drain rates below.")
print(f"{'round':<7}{'lane':<7}{'recs':>6}{'w/ ts':>7}{'clocked':>9}  {'first (clocked)':<22}"
      f"{'last (clocked)':<22}{'span_s':>8}{'span_h':>8}")
life_c = {}
for rnd in sorted({str(rc(r)) for r in anvil}):
    for lane in ("local", "web", None):
        allr = [r for r in anvil if str(rc(r)) == rnd and (lane is None or r["lane"] == lane)]
        wts = [r for r in anv_ts if str(rc(r)) == rnd and (lane is None or r["lane"] == lane)]
        ck = [r for r in clocked if str(rc(r)) == rnd and (lane is None or r["lane"] == lane)]
        if not allr:
            continue
        if not ck:
            print(f"{rnd:<7}{(lane or 'BOTH'):<7}{len(allr):>6}{len(wts):>7}{0:>9}  "
                  f"NOT DERIVABLE — no clock-timed record")
            continue
        ts = sorted(harness.ts(r) for r in ck)
        span = int((ts[-1] - ts[0]).total_seconds())
        life_c[(rnd, lane or "BOTH")] = (ts[0], ts[-1], span, len(ck))
        print(f"{rnd:<7}{(lane or 'BOTH'):<7}{len(allr):>6}{len(wts):>7}{len(ck):>9}  "
              f"{fmt(ts[0]):<22}{fmt(ts[-1]):<22}{span:>8}{span / 3600:>8.3f}")

# =====================================================================
# 8. PLAN-DRAIN RATES
# =====================================================================
print()
print("=" * 78)
print("8. PLAN-LANDING MERGES PER HOUR, PER ROUND")
print("=" * 78)
print("Denominator = the (round, lane) clock-timed span from section 7.")
print("'merges(PR)' = merged PRs in pr_checks; 'merges(all)' = distinct merges from the")
print("P-E event inventory, which includes ledger merges recorded without a PR number.")
print()
print(f"  {'round':<7}{'lane':<7}{'merges(PR)':>11}{'merges(all)':>12}{'span_h':>8}"
      f"{'P-A':>5}{'P-B':>5}{'P-E':>5}{'P-E new':>8}{'P-A/h':>8}{'P-B/h':>8}{'P-E/h':>8}"
      f"{'P-E new/h':>10}{'all merges/h':>13}")
drain = {}
for rnd in rounds:
    for lane in ("local", "web", None):
        ms = [n for n in pr_round if pr_round[n] == rnd and (lane is None or pr_lane[n] == lane)]
        if not ms:
            continue
        key = (rnd, lane or "BOTH")
        gs = [k for k in pe if k[0] == rnd and (lane is None or k[1] == lane)]
        n_all = len(gs)
        pE = sum(1 for k in gs if pe[k]["plan"])
        pEnew = sum(1 for k in gs if pe[k]["plan"] and not pe[k]["amend"])
        a, b = sum(plan_A[n] for n in ms), sum(plan_B[n] for n in ms)
        if key not in life_c:
            print(f"  {rnd:<7}{(lane or 'BOTH'):<7}{len(ms):>11}{n_all:>12}"
                  f"   NOT DERIVABLE — no clock-timed events for this (round, lane)")
            continue
        h = life_c[key][2] / 3600.0
        drain[key] = dict(A=a / h, B=b / h, E=pE / h, Enew=pEnew / h, all=n_all / h,
                          nA=a, nB=b, nE=pE, nEnew=pEnew, nall=n_all, h=h)
        print(f"  {rnd:<7}{(lane or 'BOTH'):<7}{len(ms):>11}{n_all:>12}{h:>8.3f}"
              f"{a:>5}{b:>5}{pE:>5}{pEnew:>8}{a / h:>8.3f}{b / h:>8.3f}{pE / h:>8.3f}"
              f"{pEnew / h:>10.3f}{n_all / h:>13.3f}")

print()
print("ROUND 3.2 SPLIT INTO PRE-/POST-09:35 DRAIN WINDOWS")
print("windows: (round-lane clock-timed start -> 09:35:00Z) and (09:35:00Z -> round end)")
print(f"  {'round/lane':<13}{'window':<6}{'from':<22}{'to':<22}{'h':>7}{'merges':>8}"
      f"{'P-E plan':>10}{'P-E new':>9}{'merges/h':>10}{'P-E/h':>8}{'P-E new/h':>11}")
for lane in ("web", "local", None):
    key = ("3.2", lane or "BOTH")
    if key not in life_c:
        continue
    t0, t1 = life_c[key][0], life_c[key][1]
    for label, w0, w1 in (("pre", t0, min(SPLIT, t1)), ("post", SPLIT, t1)):
        if w1 <= w0:
            print(f"  {('3.2/' + (lane or 'BOTH')):<13}{label:<6}{fmt(w0):<22}{fmt(w1):<22}"
                  f"   EMPTY WINDOW — this round-lane's last clock-timed event "
                  f"({fmt(t1)}) is before the 09:35 split, so it has no post-split window")
            continue
        gs = [k for k in pe if k[0] == "3.2" and (lane is None or k[1] == lane)
              and pe[k]["ts"] and w0 <= pe[k]["ts"] < w1] if label == "pre" else \
             [k for k in pe if k[0] == "3.2" and (lane is None or k[1] == lane)
              and pe[k]["ts"] and w0 <= pe[k]["ts"] <= w1]
        h = (w1 - w0).total_seconds() / 3600.0
        pE = sum(1 for k in gs if pe[k]["plan"])
        pEnew = sum(1 for k in gs if pe[k]["plan"] and not pe[k]["amend"])
        print(f"  {('3.2/' + (lane or 'BOTH')):<13}{label:<6}{fmt(w0):<22}{fmt(w1):<22}"
              f"{h:>7.3f}{len(gs):>8}{pE:>10}{pEnew:>9}{len(gs) / h:>10.3f}{pE / h:>8.3f}"
              f"{pEnew / h:>11.3f}")
        print(f"    merges in window: {sorted(keylab(k[2]) for k in gs)}"
              f"   plan-landing: {sorted(keylab(k[2]) for k in gs if pe[k]['plan'])}")
print()
print("  NOTE: merges with a null timestamp cannot be placed in a window and are dropped")
print("  from the split (they still appear in the round totals above). Round-3.2 web")
print("  merges with null ts: "
      f"{sorted(keylab(k[2]) for k in pe if k[0] == '3.2' and k[1] == 'web' and not pe[k]['ts'])}")

print()
print("DRAIN-RATE RATIO, round 3.2 vs anvil web 3.6 (H021 names '>= 2x'):")
w36 = drain.get(("3.6", "web"))
for lane in ("web", "local", None):
    d = drain.get(("3.2", lane or "BOTH"))
    if not (d and w36):
        continue
    for k, nm in (("A", "P-A"), ("B", "P-B"), ("E", "P-E"), ("Enew", "P-E new-plans-only"),
                  ("all", "all merges")):
        r = (d[k] / w36[k]) if w36[k] else None
        lab = f"{r:.2f}x" if r is not None else "UNDEFINED (web-3.6 denominator is 0)"
        print(f"  3.2/{(lane or 'BOTH'):<5} {nm:<20} {d[k]:>7.3f}/h "
              f"({d['n' + k]} in {d['h']:.3f} h)  vs  web-3.6 {w36[k]:>7.3f}/h "
              f"({w36['n' + k]} in {w36['h']:.3f} h)   ratio = {lab}")

# =====================================================================
# 9. OBSERVED WORKER / CYCLE TIME
# =====================================================================
print()
print("=" * 78)
print("9. OBSERVED WORKER TIME AND FULL CYCLE TIME, per round-lane")
print("=" * 78)
print("""Two anchors, because the two lanes record dispatch differently:
  W1 = (PR open anchor) - (latest event_class=='worker_dispatched' on the same
       (canonical round, lane) before that open). Present on the local lane and
       on web round 3.6; ABSENT on web round 3.2, whose ledger records dispatch
       as a prose row, not a typed event.
  W2 = (PR open anchor) - (latest event with phase in {ORACLE, STEWARD, PLAN} on
       the same (round, lane) before that open). Present on both lanes.
cycle = worker time + open->merge latency (SOURCE A latency).""")
disp = [r for r in clocked if r["event_class"] == "worker_dispatched"]
harness.provenance(clocked, disp, "timestamped anvil rows with event_class=='worker_dispatched' "
                                 "(W1 anchor)")
phasem = [r for r in clocked if r.get("phase") in ("ORACLE", "STEWARD", "PLAN")]
harness.provenance(clocked, phasem, "timestamped anvil rows with phase in "
                                   "{ORACLE, STEWARD, PLAN} (W2 anchor); both anchor pools exclude the date-only 00:00:00Z stamps")


def anchor(pool, d):
    c = [r for r in pool if r["lane"] == d["lane"] and str(rc(r)) == d["round"]
         and harness.ts(r) < d["open"]]
    return max(c, key=lambda r: harness.ts(r)) if c else None


W1, W2, CY1, CY2 = (defaultdict(list) for _ in range(4))
print()
print(f"  {'pr':<5}{'round':<6}{'lane':<7}{'W1 anchor':<22}{'W1_s':>7}  {'W2 anchor':<22}"
      f"{'W2_s':>7}{'lat_s':>7}{'cycle1':>8}{'cycle2':>8}")
for n, d in sorted(A_valid.items()):
    a1, a2 = anchor(disp, d), anchor(phasem, d)
    w1 = int((d["open"] - harness.ts(a1)).total_seconds()) if a1 else None
    w2 = int((d["open"] - harness.ts(a2)).total_seconds()) if a2 else None
    if w1 is not None:
        W1[(d["round"], d["lane"])].append(w1)
        CY1[(d["round"], d["lane"])].append(w1 + d["lat"])
    if w2 is not None:
        W2[(d["round"], d["lane"])].append(w2)
        CY2[(d["round"], d["lane"])].append(w2 + d["lat"])
    print(f"  {n:<5}{d['round']:<6}{d['lane']:<7}"
          f"{(a1['event_id'] + ' ' + a1['timestamp_utc']) if a1 else '-':<22}"
          f"{(w1 if w1 is not None else '-'):>7}  "
          f"{(a2['event_id'] + ' ' + a2['timestamp_utc']) if a2 else '-':<22}"
          f"{(w2 if w2 is not None else '-'):>7}{d['lat']:>7}"
          f"{(w1 + d['lat'] if w1 is not None else '-'):>8}"
          f"{(w2 + d['lat'] if w2 is not None else '-'):>8}")
print()
print(f"  {'round':<7}{'lane':<7}{'n(W1)':>7}{'W1 med':>8}{'n(W2)':>7}{'W2 med':>8}"
      f"{'lat med':>9}{'cycle1 med':>12}{'cycle2 med':>12}")
for key in sorted(set(list(CY1) + list(CY2))):
    lat = series(A_valid, key[0], key[1])
    print(f"  {key[0]:<7}{key[1]:<7}{len(W1[key]):>7}{str(med(W1[key])):>8}"
          f"{len(W2[key]):>7}{str(med(W2[key])):>8}{str(med(lat)):>9}"
          f"{str(med(CY1[key])):>12}{str(med(CY2[key])):>12}")
print()
print("  ITERATION CADENCE (the plan's `iteration` read). Distinct non-null iteration")
print("  numbers per (round, lane) among clock-timed records, and the clock-timed span")
print("  divided by that count.")
print(f"    {'round':<7}{'lane':<7}{'iterations':>11}{'max it':>8}{'span_s':>9}"
      f"{'s / iteration':>15}{'merges':>8}{'merges / iteration':>20}")
for key in sorted(life_c):
    if key[1] == "BOTH":
        continue
    its = {r["iteration"] for r in clocked
           if str(rc(r)) == key[0] and r["lane"] == key[1] and r.get("iteration") is not None}
    if not its:
        continue
    sp = life_c[key][2]
    nm = len([k for k in pe if k[0] == key[0] and k[1] == key[1]])
    print(f"    {key[0]:<7}{key[1]:<7}{len(its):>11}{max(its):>8}{sp:>9}"
          f"{sp / len(its):>15.1f}{nm:>8}{nm / len(its):>20.3f}")
print()
print("  Directly-stated worker durations found in the corpus prose (regex "
      "'(worker|dispatch)...<n>m<n>s'):")
RE_DUR = re.compile(r"(?:worker|dispatch)[^.|]{0,40}?\b(\d+)m(\d+)s\b", re.I)
for r in anvil:
    m = RE_DUR.search(text(r))
    if m:
        print(f"    {r['event_id']:<10} lane={r['lane']:<6} round={str(rc(r)):<5} "
              f"ts={str(r.get('timestamp_utc')):<22} '{m.group(0)}' = "
              f"{int(m.group(1)) * 60 + int(m.group(2))} s")

# =====================================================================
# 10. HYPOTHETICAL TIME-TO-DRAIN
# =====================================================================
print()
print("=" * 78)
print("10. HYPOTHETICAL TIME-TO-DRAIN vs REMAINING LIFETIME")
print("=" * 78)
print("""The plan's formula is (plan queue size at each point x gated median latency +
observed worker time). The queue SIZE at each point is H012/Q12's reconstruction,
which this worker was instructed NOT to compute, so the absolute product is NOT
DERIVABLE here. What IS computed is the inverse, entirely from this query's own
numbers: at each merge point t, Q*(t) = floor(remaining_lifetime(t) / cycle_cost)
— the LARGEST plan queue that could still drain inside that round-lane's
remaining lifetime at its own observed cost per item. Feed Q12's queue count in
and the comparison follows: the projection exceeds the remaining lifetime exactly
when queue(t) > Q*(t). Both cycle-cost variants (W1- and W2-anchored) are shown.
remaining_lifetime(t) = (round-lane last clock-timed event) - t.""")
for rnd in rounds:
    for lane in ("local", "web"):
        key = (rnd, lane)
        if key not in life_c:
            continue
        lat = med(series(A_valid, rnd, lane))
        if lat is None:
            continue
        end = life_c[key][1]
        pts = sorted((d["merge"], d["pr"]) for d in A_valid.values()
                     if d["round"] == rnd and d["lane"] == lane)
        c1, c2 = med(CY1[key]), med(CY2[key])
        def sfx(v):
            return f"{v}s" if v is not None else "n/a"
        print(f"\n  round {rnd} lane {lane}:  median latency={lat}s  "
              f"W1 med={sfx(med(W1[key]))}  W2 med={sfx(med(W2[key]))}  "
              f"cycle1={sfx(c1)}  cycle2={sfx(c2)}")
        print(f"    round end (last clock-timed event) = {fmt(end)}  "
              f"(n merges plotted = {len(pts)})")
        print(f"    {'after PR':<10}{'t (merge)':<22}{'remaining_s':>12}{'Q*(cycle1)':>12}"
              f"{'Q*(cycle2)':>12}")
        for t, n in pts:
            rem = int((end - t).total_seconds())
            q1 = max(rem // c1, 0) if c1 else None
            q2 = max(rem // c2, 0) if c2 else None
            print(f"    {('#' + str(n)):<10}{fmt(t):<22}{rem:>12}"
                  f"{(q1 if q1 is not None else '-'):>12}{(q2 if q2 is not None else '-'):>12}")

print()
print("  Cross-round cost table (what one more gated item costs, per round-lane):")
print(f"    {'round':<7}{'lane':<7}{'lat med':>9}{'cycle1':>9}{'cycle2':>9}"
      f"{'span_s':>9}{'span/cycle1':>13}{'span/cycle2':>13}")
for key in sorted(life_c):
    if key[1] == "BOTH" or key[0] not in rounds:
        continue
    lat = med(series(A_valid, key[0], key[1]))
    if lat is None:
        continue
    c1, c2 = med(CY1[key]), med(CY2[key])
    sp = life_c[key][2]
    print(f"    {key[0]:<7}{key[1]:<7}{lat:>9}{str(c1):>9}{str(c2):>9}{sp:>9}"
          f"{(f'{sp / c1:.1f}' if c1 else '-'):>13}{(f'{sp / c2:.1f}' if c2 else '-'):>13}")

# =====================================================================
print()
print("=" * 78)
print("PROVENANCE")
print("=" * 78)
print(harness.dump_provenance())
```

---

## 4. Raw output (verbatim)

```text
Q17 — harness 1.0.1-frozen-20260826
split instant (merge time) = 2026-08-20T09:35:00Z

==============================================================================
0. TIMESTAMP SURVIVAL ON ANVIL, PER CANONICAL ROUND AND LANE
==============================================================================
lane   round    records  with ts    ts %
local  2.0           12        2   16.7%
local  2.1           37       12   32.4%
local  2.2           63       20   31.7%
local  3.1           33        3    9.1%
local  3.2          174       66   37.9%
local  3.3           26        5   19.2%
local  3.4           20        6   30.0%
local  3.5           36       11   30.6%
local  3.6          141       65   46.1%
local  None          53       53  100.0%
local  setup         38       23   60.5%
web    2.1           22        9   40.9%
web    3             41       22   53.7%
web    3.1           30       16   53.3%
web    3.2           53       39   73.6%
web    3.4           10        3   30.0%
web    3.6          129       97   75.2%
web    4             26       17   65.4%
web    None          65       65  100.0%
web    setup         25        7   28.0%
ALL                1034      541   52.3%

merged anvil PRs: 32   round-ambiguous: 0 []
lane disagreements events-vs-pr_checks: 0 []
PR   round  lane     #events carrying pr   merged_at (api)
11   3.2    web                        2   2026-08-20T08:19:05Z
12   3.2    local                     10   2026-08-20T08:29:39Z
13   3.2    web                        2   2026-08-20T08:27:02Z
14   3.2    web                        2   2026-08-20T08:34:26Z
15   3.2    local                      8   2026-08-20T08:36:08Z
16   3.2    web                        2   2026-08-20T08:50:06Z
17   3.2    web                        2   2026-08-20T08:59:17Z
18   3.2    web                        2   2026-08-20T09:08:20Z
19   3.2    local                      4   2026-08-20T09:14:45Z
20   3.2    web                        2   2026-08-20T09:24:00Z
21   3.2    local                      2   2026-08-20T09:23:50Z
23   3.2    web                        1   2026-08-20T09:35:21Z
24   3.2    web                        2   2026-08-20T09:44:14Z
25   3.2    web                        1   2026-08-20T09:53:28Z
35   3.5    local                      4   2026-08-20T11:47:34Z
37   3.6    local                      1   2026-08-20T11:49:38Z
42   3.6    local                      7   2026-08-20T13:12:03Z
43   3.6    web                        3   2026-08-20T13:16:17Z
44   3.6    local                      5   2026-08-20T13:20:47Z
45   3.6    local                      5   2026-08-20T13:27:58Z
46   3.6    web                        3   2026-08-20T13:30:34Z
47   3.6    local                      1   2026-08-20T13:31:32Z
48   3.6    web                        3   2026-08-20T13:38:48Z
49   3.6    web                        3   2026-08-20T13:47:00Z
50   3.6    web                        3   2026-08-20T15:36:17Z
51   3.6    web                        3   2026-08-20T15:53:01Z
52   3.6    web                        3   2026-08-20T16:04:00Z
53   3.6    web                        3   2026-08-20T16:18:27Z
54   3.6    web                        3   2026-08-20T16:32:20Z
55   3.6    web                        3   2026-08-20T16:41:36Z
56   3.6    web                        3   2026-08-20T16:55:57Z
57   3.6    web                        2   2026-08-20T17:00:22Z
  PR#37 is attributed by a SINGLE event (local:0495, a round-3.6 ledger row naming it); flagged, not corrected.

==============================================================================
2. SOURCE A — per-PR open->merge latency, GitHub REST API (tier: api)
   open = open-pr check started_at ; merge = merged_at
==============================================================================
pr   round  lane   open (api)            merge (api)             lat_s  rev_inc  m-rev_end
11   3.2    web    2026-08-20T08:17:06Z  2026-08-20T08:19:05Z      119  False            3
12   3.2    local  2026-08-20T08:27:29Z  2026-08-20T08:29:39Z      130  False            3
13   3.2    web    2026-08-20T08:25:30Z  2026-08-20T08:27:02Z       92  False            3
14   3.2    web    2026-08-20T08:32:50Z  2026-08-20T08:34:26Z       96  False            3
15   3.2    local  2026-08-20T08:34:37Z  2026-08-20T08:36:08Z       91  False            2
16   3.2    web    2026-08-20T08:46:51Z  2026-08-20T08:50:06Z      195  False            3
17   3.2    web    2026-08-20T08:57:36Z  2026-08-20T08:59:17Z      101  False            3
18   3.2    web    2026-08-20T09:06:18Z  2026-08-20T09:08:20Z      122  False            2
19   3.2    local  2026-08-20T09:13:18Z  2026-08-20T09:14:45Z       87  False            3
20   3.2    web    2026-08-20T09:21:27Z  2026-08-20T09:24:00Z      153  False            3
21   3.2    local  2026-08-20T09:22:16Z  2026-08-20T09:23:50Z       94  False            3
23   3.2    web    2026-08-20T09:35:00Z  2026-08-20T09:35:21Z       21  True           -58
24   3.2    web    2026-08-20T09:43:57Z  2026-08-20T09:44:14Z       17  True           -76
25   3.2    web    2026-08-20T09:53:10Z  2026-08-20T09:53:28Z       18  True           -80
35   3.5    local  2026-08-20T11:44:21Z  2026-08-20T11:47:34Z      193  False            3
37   3.6    local  2026-08-20T11:48:13Z  2026-08-20T11:49:38Z       85  False            2
42   3.6    local  2026-08-20T13:15:20Z  2026-08-20T13:12:03Z     -197  False            3   <-- NEGATIVE, excluded
43   3.6    web    2026-08-20T13:14:20Z  2026-08-20T13:16:17Z      117  False            2
44   3.6    local  2026-08-20T13:19:41Z  2026-08-20T13:20:47Z       66  False            3
45   3.6    local  2026-08-20T13:26:15Z  2026-08-20T13:27:58Z      103  False            3
46   3.6    web    2026-08-20T13:28:15Z  2026-08-20T13:30:34Z      139  False            3
47   3.6    local  2026-08-20T13:30:12Z  2026-08-20T13:31:32Z       80  False            3
48   3.6    web    2026-08-20T13:36:51Z  2026-08-20T13:38:48Z      117  False            2
49   3.6    web    2026-08-20T13:45:29Z  2026-08-20T13:47:00Z       91  False            3
50   3.6    web    2026-08-20T15:34:25Z  2026-08-20T15:36:17Z      112  False            3
51   3.6    web    2026-08-20T15:49:40Z  2026-08-20T15:53:01Z      201  False            3
52   3.6    web    2026-08-20T16:02:14Z  2026-08-20T16:04:00Z      106  False            3
53   3.6    web    2026-08-20T16:16:50Z  2026-08-20T16:18:27Z       97  False            4
54   3.6    web    2026-08-20T16:30:25Z  2026-08-20T16:32:20Z      115  False            3
55   3.6    web    2026-08-20T16:39:30Z  2026-08-20T16:41:36Z      126  False            3
56   3.6    web    2026-08-20T16:53:55Z  2026-08-20T16:55:57Z      122  False            3
57   3.6    web    2026-08-20T16:58:46Z  2026-08-20T17:00:22Z       96  False            4

==============================================================================
3. SOURCE B — corpus-event anchors (Q15 shared table reused + extended)
==============================================================================
cluster-latency-intermediate.json (Q15, harness 1.0.1-frozen-20260826): 61 rows, 18 anvil (PRs [15, 19, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57])
Anvil merged PRs the shared table LACKS: [11, 12, 13, 14, 16, 17, 18, 20, 21, 23, 24, 25, 35, 37]
  -> reason: Q15's merge side required event_class=='pr_merged'. On the anvil WEB
     lane the round-3.2 merges are ledger rows with event_class=='other' whose
     column-2 label is 'MERGED' / 'merge N', so they never entered that table.

EXTENSION RULES (stated; anvil file_class is NEVER used — it classifies the
EVIDENCE SOURCE, not touched paths, per the harness module doc):
  merge anchor candidate  iff  event_class=='pr_merged'
      OR notes matches   column 2 = '<optional **>MERGE|MERGED|merge <n><**>'
      OR raw matches     'PR #<this pr> ... merged'
      (a bare /merge/ in raw is NOT enough: 'arm-auto-merge' is a check name)
  open anchor candidate  iff  notes matches  column 2 = 'push + open'
      else fall back to the Q15 table's own open anchor for that PR
  tie-break: Q15's SRC_PRIO commit_metadata > run_report > operator_ledger >
  driver_log > other, then earliest timestamp, then event_id.

pr   rnd   lane   open (corpus)        open source                             merge (corpus)       merge source                                merge tier       lat_s
11   3.2   web    2026-08-20T08:16:59Z event:operator_ledger [web:0784]        2026-08-20T08:19:05Z event:operator_ledger [web:0786]            reconstructed      126
12   3.2   local  -                    None                                    2026-08-20T08:29:39Z event:operator_ledger [local:0205]          reconstructed        -
13   3.2   web    2026-08-20T08:25:24Z event:operator_ledger [web:0789]        2026-08-20T08:27:02Z event:operator_ledger [web:0790]            reconstructed       98
14   3.2   web    2026-08-20T08:32:44Z event:operator_ledger [web:0792]        -                    None                                        None                 -
15   3.2   local  2026-08-20T08:34:37Z check:open-pr.started_at [Q15 table]    2026-08-20T08:36:11Z event:run_report [Q15 table]                recorded            94
16   3.2   web    2026-08-20T08:46:44Z event:operator_ledger [web:0795]        -                    None                                        None                 -
17   3.2   web    2026-08-20T08:57:31Z event:operator_ledger [web:0798]        2026-08-20T09:00:00Z event:operator_ledger [web:0799]            reconstructed      149
18   3.2   web    2026-08-20T09:06:12Z event:operator_ledger [web:0801]        2026-08-20T09:09:00Z event:operator_ledger [web:0802]            reconstructed      168
19   3.2   local  2026-08-20T09:13:18Z check:open-pr.started_at [Q15 table]    2026-08-20T09:15:21Z event:run_report [Q15 table]                recorded           123
20   3.2   web    2026-08-20T09:21:19Z event:operator_ledger [web:0804]        2026-08-20T09:25:00Z event:operator_ledger [web:0805]            reconstructed      221
21   3.2   local  -                    None                                    -                    None                                        None                 -
23   3.2   web    -                    None                                    -                    None                                        None                 -
24   3.2   web    2026-08-20T09:43:51Z event:operator_ledger [web:0808]        2026-08-20T09:47:00Z event:operator_ledger [web:0809]            reconstructed      189
25   3.2   web    -                    None                                    2026-08-20T09:47:55Z event:operator_ledger [web:0811]            reconstructed        -
35   3.5   local  -                    None                                    2026-08-20T11:47:56Z event:operator_ledger [local:0412]          reconstructed        -
37   3.6   local  -                    None                                    -                    None                                        None                 -
42   3.6   local  2026-08-20T13:15:20Z check:open-pr.started_at [Q15 table]    2026-08-20T13:12:02Z event:commit_metadata [Q15 table]           derived           -198
43   3.6   web    2026-08-20T13:14:15Z event:operator_ledger [web:0849]        2026-08-20T13:16:17Z event:commit_metadata [Q15 table]           derived            122
44   3.6   local  2026-08-20T13:19:41Z check:open-pr.started_at [Q15 table]    2026-08-20T13:20:47Z event:commit_metadata [Q15 table]           derived             66
45   3.6   local  2026-08-20T13:26:15Z check:open-pr.started_at [Q15 table]    2026-08-20T13:27:57Z event:commit_metadata [Q15 table]           derived            102
46   3.6   web    2026-08-20T13:28:10Z event:operator_ledger [web:0853]        2026-08-20T13:30:33Z event:commit_metadata [Q15 table]           derived            143
47   3.6   local  2026-08-20T13:30:12Z check:open-pr.started_at [Q15 table]    2026-08-20T13:31:31Z event:commit_metadata [Q15 table]           derived             79
48   3.6   web    2026-08-20T13:36:51Z check:open-pr.started_at [Q15 table]    2026-08-20T13:38:48Z event:commit_metadata [Q15 table]           derived            117
49   3.6   web    2026-08-20T13:45:29Z check:open-pr.started_at [Q15 table]    2026-08-20T13:46:59Z event:commit_metadata [Q15 table]           derived             90
50   3.6   web    2026-08-20T15:34:25Z check:open-pr.started_at [Q15 table]    2026-08-20T15:36:16Z event:commit_metadata [Q15 table]           derived            111
51   3.6   web    2026-08-20T15:49:40Z check:open-pr.started_at [Q15 table]    2026-08-20T15:53:00Z event:commit_metadata [Q15 table]           derived            200
52   3.6   web    2026-08-20T16:02:14Z check:open-pr.started_at [Q15 table]    2026-08-20T16:03:59Z event:commit_metadata [Q15 table]           derived            105
53   3.6   web    2026-08-20T16:16:50Z check:open-pr.started_at [Q15 table]    2026-08-20T16:18:26Z event:commit_metadata [Q15 table]           derived             96
54   3.6   web    2026-08-20T16:30:25Z check:open-pr.started_at [Q15 table]    2026-08-20T16:32:19Z event:commit_metadata [Q15 table]           derived            114
55   3.6   web    2026-08-20T16:39:30Z check:open-pr.started_at [Q15 table]    2026-08-20T16:41:35Z event:commit_metadata [Q15 table]           derived            125
56   3.6   web    2026-08-20T16:53:55Z check:open-pr.started_at [Q15 table]    2026-08-20T16:55:56Z event:commit_metadata [Q15 table]           derived            121
57   3.6   web    2026-08-20T16:58:46Z check:open-pr.started_at [Q15 table]    2026-08-20T17:00:21Z event:commit_metadata [Q15 table]           derived             95

  TIER DRIFT — corpus anchor minus API anchor, per PR (s; negative = corpus earlier).
  preflight-calibration.md measured reconstructed-vs-machine drift +56 s .. +5841 s on mobo.
    PR#11  round=3.2   merge_drift=     0s  open_drift=    -7s   merge_tier=reconstructed  open_tier=reconstructed
    PR#13  round=3.2   merge_drift=     0s  open_drift=    -6s   merge_tier=reconstructed  open_tier=reconstructed
    PR#15  round=3.2   merge_drift=     3s  open_drift=     0s   merge_tier=recorded       open_tier=api
    PR#17  round=3.2   merge_drift=    43s  open_drift=    -5s   merge_tier=reconstructed  open_tier=reconstructed
    PR#18  round=3.2   merge_drift=    40s  open_drift=    -6s   merge_tier=reconstructed  open_tier=reconstructed
    PR#19  round=3.2   merge_drift=    36s  open_drift=     0s   merge_tier=recorded       open_tier=api
    PR#20  round=3.2   merge_drift=    60s  open_drift=    -8s   merge_tier=reconstructed  open_tier=reconstructed
    PR#24  round=3.2   merge_drift=   166s  open_drift=    -6s   merge_tier=reconstructed  open_tier=reconstructed
    PR#42  round=3.6   merge_drift=    -1s  open_drift=     0s   merge_tier=derived        open_tier=api
    PR#43  round=3.6   merge_drift=     0s  open_drift=    -5s   merge_tier=derived        open_tier=reconstructed
    PR#44  round=3.6   merge_drift=     0s  open_drift=     0s   merge_tier=derived        open_tier=api
    PR#45  round=3.6   merge_drift=    -1s  open_drift=     0s   merge_tier=derived        open_tier=api
    PR#46  round=3.6   merge_drift=    -1s  open_drift=    -5s   merge_tier=derived        open_tier=reconstructed
    PR#47  round=3.6   merge_drift=    -1s  open_drift=     0s   merge_tier=derived        open_tier=api
    PR#48  round=3.6   merge_drift=     0s  open_drift=     0s   merge_tier=derived        open_tier=api
    PR#49  round=3.6   merge_drift=    -1s  open_drift=     0s   merge_tier=derived        open_tier=api
    PR#50  round=3.6   merge_drift=    -1s  open_drift=     0s   merge_tier=derived        open_tier=api
    PR#51  round=3.6   merge_drift=    -1s  open_drift=     0s   merge_tier=derived        open_tier=api
    PR#52  round=3.6   merge_drift=    -1s  open_drift=     0s   merge_tier=derived        open_tier=api
    PR#53  round=3.6   merge_drift=    -1s  open_drift=     0s   merge_tier=derived        open_tier=api
    PR#54  round=3.6   merge_drift=    -1s  open_drift=     0s   merge_tier=derived        open_tier=api
    PR#55  round=3.6   merge_drift=    -1s  open_drift=     0s   merge_tier=derived        open_tier=api
    PR#56  round=3.6   merge_drift=    -1s  open_drift=     0s   merge_tier=derived        open_tier=api
    PR#57  round=3.6   merge_drift=    -1s  open_drift=     0s   merge_tier=derived        open_tier=api
    merge-anchor drift n=24 min=-1 median=-1 max=166
    open-anchor  drift n=24 min=-8 median=0 max=0

==============================================================================
4. PER-ROUND OPEN->MERGE LATENCY SERIES  (n<3 flagged)
==============================================================================
Rounds with ZERO merged PRs (no latency series exists at all): ['2.0', '2.1', '2.2', '3', '3.1', '3.3', '3.4', '4', 'None', 'setup']

SOURCE A (api anchors — the only source covering every merged PR):
  round  lane      n    min  median    max   values
  3.2    BOTH     14     17      95    195   [17, 18, 21, 87, 91, 92, 94, 96, 101, 119, 122, 130, 153, 195]
  3.2    local     4     87      92    130   [87, 91, 94, 130]
  3.2    web      10     17      98    195   [17, 18, 21, 92, 96, 101, 119, 122, 153, 195]
  3.5    BOTH      1    193     193    193   [193]  <FLAG n<3>
  3.5    local     1    193     193    193   [193]  <FLAG n<3>
  3.6    BOTH     16     66     109    201   [66, 80, 85, 91, 96, 97, 103, 106, 112, 115, 117, 117, 122, 126, 139, 201]
  3.6    local     4     66      82    103   [66, 80, 85, 103]
  3.6    web      12     91     116    201   [91, 96, 97, 106, 112, 115, 117, 117, 122, 126, 139, 201]

SOURCE B (corpus-event anchors — thinner):
  3.2    BOTH      8     94     137    221   [94, 98, 123, 126, 149, 168, 189, 221]
  3.2    local     2     94     108    123   [94, 123]  <FLAG n<3>
  3.2    web       6     98     158    221   [98, 126, 149, 168, 189, 221]
  3.6    BOTH     15     66     111    200   [66, 79, 90, 95, 96, 102, 105, 111, 114, 117, 121, 122, 125, 143, 200]
  3.6    local     3     66      79    102   [66, 79, 102]
  3.6    web      12     90     115    200   [90, 95, 96, 105, 111, 114, 117, 121, 122, 125, 143, 200]

GATE STATE per round (pr_checks.jsonl, tier api). review_incomplete_at_merge = a
non-skipped 'review' run had no completed_at, or one later than merged_at.
  round   merged rev_incomplete  gated   merge-minus-review_end
  3.2         14              3     11   min=-80 median=3 max=3   incomplete PRs [23, 24, 25]
  3.5          1              0      1   min=3 median=3 max=3   incomplete PRs []
  3.6         17              0     17   min=2 median=3 max=4   incomplete PRs []
  Gated-round baseline (rounds where EVERY merge waited for review): ['3.5', '3.6']

==============================================================================
5. ROUND 3.2 SPLIT AT 2026-08-20T09:35:00Z (split on MERGE time)
==============================================================================

SOURCE A (api):
  BOTH LANES  pre-09:35  n=11  min=87     median=101    max=195    mean=116.4  values=[87, 91, 92, 94, 96, 101, 119, 122, 130, 153, 195]
  BOTH LANES  post-09:35 n=3   min=17     median=18     max=21     mean=18.7  values=[17, 18, 21]
  BOTH LANES  median pre=101s  post=18s  ratio pre/post = 5.61x
  web         pre-09:35  n=7   min=92     median=119    max=195    mean=125.4  values=[92, 96, 101, 119, 122, 153, 195]
  web         post-09:35 n=3   min=17     median=18     max=21     mean=18.7  values=[17, 18, 21]
  web         median pre=119s  post=18s  ratio pre/post = 6.61x
  local       pre-09:35  n=4   min=87     median=92     max=130    mean=100.5  values=[87, 91, 94, 130]
  local       post-09:35 n=0

SOURCE B (corpus):
  BOTH LANES  pre-09:35  n=7   min=94     median=126    max=221    mean=139.9  values=[94, 98, 123, 126, 149, 168, 221]
  BOTH LANES  post-09:35 n=1   min=189    median=189    max=189    mean=189.0  values=[189]
  BOTH LANES  median pre=126s  post=189s  ratio pre/post = 0.67x
  web         pre-09:35  n=5   min=98     median=149    max=221    mean=152.4  values=[98, 126, 149, 168, 221]
  web         post-09:35 n=1   min=189    median=189    max=189    mean=189.0  values=[189]
  web         median pre=149s  post=189s  ratio pre/post = 0.79x
  local       pre-09:35  n=2   min=94     median=108    max=123    mean=108.5  values=[94, 123]
  local       post-09:35 n=0

  PRs on each side of the split (SOURCE A merge time):
    pre   [11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21]
    post  [23, 24, 25]

  Post-09:35 round-3.2 medians against EVERY other round's median (SOURCE A):
    round 3.2   median=95s (n=14)   excluding post-09:35 3.2: median=101s (n=11)
    round 3.5   median=193s (n=1)   excluding post-09:35 3.2: median=193s (n=1)
    round 3.6   median=109s (n=16)   excluding post-09:35 3.2: median=109s (n=16)
    round 3.2 post-09:35 median = 18s (n=3)

==============================================================================
6. PLAN-LANDING MERGES — identification rules
==============================================================================
CAUTION honoured (harness module doc): on ANVIL rows file_class classifies the
EVIDENCE SOURCE (ledger / driver_log / commit_metadata / run_report), NOT the
touched paths. The plan's literal 'merge events with file_class = plan' is
therefore NOT COMPUTABLE on anvil. Q08's cluster-queue intermediate reached the
same conclusion and parked every anvil merge under 'plan_merge_unknown_anvil'.
Three explicit substitutes are run; all three are reported, none is preferred
silently.

  RULE P-A (branch name). A merged PR counts iff some record carrying that
  pr_number has a non-null `branch` matching  ^docs/(oracle-)?plans?[-/] .
  MEASURED DEFECTS: (i) the driver names its PLAN-phase worker branch
  docs/plan-<runstamp>--run-<lane> whether or not a plan was written, so P-A
  counts PRs whose own text says none was; (ii) `branch` is null on EVERY
  web-lane round-3.2 PR, so P-A is structurally blind on exactly the lane H021
  is about.

  RULE P-B (artifact text, PR-joined). A merged PR counts iff some record
  carrying that pr_number matches the plan-ARTIFACT regex below AND no record
  carrying it matches the negation regex. This joins the web ledger's
  'push + open' row (which describes what the PR contains) to the merge via
  pr_number. Structurally blind where the lane's prose is terse (the local
  driver log names only the branch).

  RULE P-E (artifact text, EVENT-level). An EVENT counts iff it carries a merge
  marker AND matches the plan-artifact regex AND not the negation. P-E is the
  only rule that reaches round-3.2 web's merges 11-13, which the ledger records
  WITHOUT a PR number and which pr_checks.jsonl therefore does not contain.

  All judgment is confined to these three regexes, printed verbatim:
    P-A branch   : ^docs/(oracle-)?plans?[-/]
    plan artifact: docs/plans/|`covers:|covers:\s*\[|\bslug:\s|plan\s+`[a-z0-9][a-z0-9-]*`|\bmilestone plan\b|amended the (existing )?[`a-z0-9-]*\s*plan|\bplan\b[^.]{0,40}\b\d{2,4}\s+lines\b|\bplan has landed\b
    negation     : no plan written|instead of planning|rather than writing a plan
    amendment    : amend(?:ed|ing|s)? the [^.|]{0,40}plan   (sub-flag, not a separate rule)

pr   round  lane   branch(es) on record                      P-A   P-B   amend  negation hits
11   3.2    web    (none on record)                          False False False  
12   3.2    local  docs/oracle-20260820080937--run-local     False False False  
13   3.2    web    (none on record)                          False False False  
14   3.2    web    (none on record)                          False False False  
15   3.2    local  docs/oracle-plan-od-1--run-local          True  False False  
16   3.2    web    (none on record)                          False True  False  
17   3.2    web    (none on record)                          False False False  
18   3.2    web    (none on record)                          False True  True   
19   3.2    local  docs/oracle-20260820090807--run-local     False False False  
20   3.2    web    (none on record)                          False True  False  
21   3.2    local  docs/oracle-plan-od-1--run-local          True  False False  
23   3.2    web    (none on record)                          False False False  
24   3.2    web    (none on record)                          False False False  ['web:0808']
25   3.2    web    (none on record)                          False False False  
35   3.5    local  docs/oracle-20260820113705--run-local     False False False  
37   3.6    local  (none on record)                          False False False  
42   3.6    local  docs/oracle-20260820130342--run-local     False False False  
43   3.6    web    docs/oracle-20260820130522--run-web       False False False  
44   3.6    local  docs/oracle-plan-od-1--run-local          True  False False  
45   3.6    local  docs/oracle-20260820132118--run-local     False False False  
46   3.6    web    docs/oracle-plan-od-1--run-web            True  True  False  
47   3.6    local  docs/run-20260820T130332Z--run-local      False False False  
48   3.6    web    docs/oracle-20260820133132--run-web       False False False  
49   3.6    web    docs/plan-20260820134009--run-web         True  False False  ['web:0855', 'web:0902']
50   3.6    web    docs/oracle-20260820152400--run-web       False False False  
51   3.6    web    docs/oracle-plan-od-5--run-web            True  True  False  
52   3.6    web    docs/oracle-20260820155617--run-web       False False False  
53   3.6    web    docs/oracle-plan-od-8--run-web            True  True  False  
54   3.6    web    docs/plan-20260820162018--run-web         True  True  False  
55   3.6    web    docs/plan-20260820163359--run-web         True  False False  ['web:0863', 'web:0935']
56   3.6    web    docs/oracle-20260820164325--run-web       False False False  
57   3.6    web    docs/run-20260820T130509Z--run-web        False False False  

P-A and P-B disagree on PRs: [15, 16, 18, 20, 21, 44, 49, 55]
PRs with NO `branch` on any record (P-A structurally blind): [11, 13, 14, 16, 17, 18, 20, 23, 24, 25, 37]
Rule coverage per (round, lane) — which rule has evidence to work with at all:
  round  lane    merged PRs  with branch  with plan-text or neg
  3.2    local            4            4                      0
  3.2    web             10            0                      4
  3.5    local            1            1                      0
  3.6    local            5            4                      0
  3.6    web             12           12                      6

EVENT-LEVEL MERGE INVENTORY (rule P-E). A record is a merge record iff
  event_class=='pr_merged'
  OR its notes carry a ledger column-2 label MERGE / MERGED / merge <n>
  OR it is a LEDGER row (notes start 'ledger table row') whose raw carries a
     'Merge <n>' merge index.
The generic phrase 'PR #<n> merged' alone is NOT enough at event level: it also
occurs in findings and in commit subjects that only DISCUSS a merge (e.g. F33's
'PR #30 merged into run/web while the review check was still running'). Records
are then collapsed to distinct merges by (round, lane, key), key = pr_number when
present, else the 'Merge <n>' index; an index-keyed merge whose time is within
90 s of a PR-keyed merge in the same round-lane is dropped as the same merge
recorded twice.
Merge TIME for a PR-keyed merge falls back to pr_checks merged_at (tier api) when
every corpus record of that merge has a null timestamp — otherwise merges 3, 4,
8 of round-3.2 web (ledger time cells redacted to '08:35:5xZ' etc.) could not be
placed on either side of the 09:35 split at all.

  round  lane   key         ts (earliest)         ts src        plan(P-E)  amend  neg   records
  3.2    local  PR#12       2026-08-20T08:29:39Z  corpus        False      False  False ['local:0205']
  3.2    local  PR#15       2026-08-20T08:36:11Z  corpus        False      False  False ['local:0213', 'local:0214', 'local:0263', 'local:0295']
  3.2    local  PR#19       2026-08-20T09:15:21Z  corpus        False      False  False ['local:0241', 'local:0320']
  3.2    web    PR#11       2026-08-20T08:19:05Z  corpus        False      False  False ['web:0786']
  3.2    web    PR#13       2026-08-20T08:27:02Z  corpus        False      False  False ['web:0790']
  3.2    web    PR#14       2026-08-20T08:34:26Z  api merged_at False      False  False ['web:0822']
  3.2    web    PR#16       2026-08-20T08:50:06Z  api merged_at True       False  False ['web:0823']
  3.2    web    PR#17       2026-08-20T09:00:00Z  corpus        False      False  False ['web:0799']
  3.2    web    PR#18       2026-08-20T09:09:00Z  corpus        True       True   False ['web:0802']
  3.2    web    PR#20       2026-08-20T09:25:00Z  corpus        True       False  False ['web:0805']
  3.2    web    PR#23       2026-08-20T09:35:21Z  api merged_at False      False  False ['web:0827']
  3.2    web    PR#24       2026-08-20T09:47:00Z  corpus        False      False  True  ['web:0809']
  3.2    web    PR#25       2026-08-20T09:47:55Z  corpus        False      False  False ['web:0811']
  3.2    web    merge#11    2026-08-20T10:06:39Z  corpus        True       False  False ['web:0813']
  3.2    web    merge#12    2026-08-20T10:10:37Z  corpus        False      False  False ['web:0814']
  3.2    web    merge#13    2026-08-20T10:19:00Z  corpus        True       True   False ['web:0815']
  3.5    local  PR#35       2026-08-20T11:47:56Z  corpus        False      False  False ['local:0412', 'local:0425']
  3.6    local  PR#42       2026-08-20T13:12:02Z  corpus        False      False  False ['local:0443', 'local:0458', 'local:0519', 'local:0520']
  3.6    local  PR#44       2026-08-20T13:20:47Z  corpus        False      False  False ['local:0466', 'local:0530', 'local:0531']
  3.6    local  PR#45       2026-08-20T13:27:57Z  corpus        False      False  False ['local:0474', 'local:0541', 'local:0542']
  3.6    local  PR#47       2026-08-20T13:31:31Z  corpus        False      False  False ['local:0559']
  3.6    web    PR#43       2026-08-20T13:16:17Z  corpus        False      False  False ['web:0891']
  3.6    web    PR#46       2026-08-20T13:28:10Z  corpus        True       False  False ['web:0853', 'web:0896']
  3.6    web    PR#48       2026-08-20T13:31:32Z  corpus        False      False  False ['web:0854', 'web:0901']
  3.6    web    PR#49       2026-08-20T13:40:09Z  corpus        False      False  True  ['web:0855', 'web:0906']
  3.6    web    PR#50       2026-08-20T15:24:00Z  corpus        False      False  False ['web:0857', 'web:0914']
  3.6    web    PR#51       2026-08-20T15:38:00Z  corpus        True       False  False ['web:0858', 'web:0919']
  3.6    web    PR#52       2026-08-20T15:56:17Z  corpus        False      False  False ['web:0860', 'web:0924']
  3.6    web    PR#53       2026-08-20T16:05:00Z  corpus        True       False  False ['web:0861', 'web:0929']
  3.6    web    PR#54       2026-08-20T16:20:18Z  corpus        True       False  False ['web:0862', 'web:0934']
  3.6    web    PR#55       2026-08-20T16:33:59Z  corpus        False      False  True  ['web:0863', 'web:0939']
  3.6    web    PR#56       2026-08-20T16:43:25Z  corpus        False      False  False ['web:0864', 'web:0944']
  3.6    web    PR#57       2026-08-20T17:00:21Z  corpus        False      False  False ['web:0946']

==============================================================================
7. ROUND LIFETIMES from timestamped anvil events (canonical round)
==============================================================================
Two lifetimes per (round, lane): over all timestamped records, and over
clock-timed records only (the date-only 00:00:00Z stamps drag some rounds to
midnight). The clock-timed span is the one used for the drain rates below.
round  lane     recs  w/ ts  clocked  first (clocked)       last (clocked)          span_s  span_h
2.0    local      12      2        2  2026-08-19T23:27:25Z  2026-08-19T23:27:25Z         0   0.000
2.0    BOTH       12      2        2  2026-08-19T23:27:25Z  2026-08-19T23:27:25Z         0   0.000
2.1    local      37     12       12  2026-08-19T23:39:00Z  2026-08-19T23:45:00Z       360   0.100
2.1    web        22      9        9  2026-08-19T23:39:20Z  2026-08-19T23:45:00Z       340   0.094
2.1    BOTH       59     21       21  2026-08-19T23:39:00Z  2026-08-19T23:45:00Z       360   0.100
2.2    local      63     20       20  2026-08-20T01:28:00Z  2026-08-20T02:00:23Z      1943   0.540
2.2    BOTH       63     20       20  2026-08-20T01:28:00Z  2026-08-20T02:00:23Z      1943   0.540
3      web        41     22       19  2026-08-20T01:24:19Z  2026-08-20T01:51:00Z      1601   0.445
3      BOTH       41     22       19  2026-08-20T01:24:19Z  2026-08-20T01:51:00Z      1601   0.445
3.1    local      33      3        3  2026-08-20T02:26:52Z  2026-08-20T02:37:25Z       633   0.176
3.1    web        30     16       13  2026-08-20T02:24:35Z  2026-08-20T02:40:00Z       925   0.257
3.1    BOTH       63     19       16  2026-08-20T02:24:35Z  2026-08-20T02:40:00Z       925   0.257
3.2    local     174     66       66  2026-08-20T08:04:00Z  2026-08-20T09:22:17Z      4697   1.305
3.2    web        53     39       39  2026-08-20T08:05:36Z  2026-08-20T10:24:29Z      8333   2.315
3.2    BOTH      227    105      105  2026-08-20T08:04:00Z  2026-08-20T10:24:29Z      8429   2.341
3.3    local      26      5        5  2026-08-20T09:29:00Z  2026-08-20T10:23:17Z      3257   0.905
3.3    BOTH       26      5        5  2026-08-20T09:29:00Z  2026-08-20T10:23:17Z      3257   0.905
3.4    local      20      6        6  2026-08-20T11:07:00Z  2026-08-20T11:10:19Z       199   0.055
3.4    web        10      3        3  2026-08-20T02:29:24Z  2026-08-20T12:06:08Z     34604   9.612
3.4    BOTH       30      9        9  2026-08-20T02:29:24Z  2026-08-20T12:06:08Z     34604   9.612
3.5    local      36     11       11  2026-08-20T11:36:00Z  2026-08-20T11:47:59Z       719   0.200
3.5    BOTH       36     11       11  2026-08-20T11:36:00Z  2026-08-20T11:47:59Z       719   0.200
3.6    local     141     65       60  2026-08-20T12:56:37Z  2026-08-20T13:31:31Z      2094   0.582
3.6    web       129     97       87  2026-08-20T12:58:38Z  2026-08-20T17:00:22Z     14504   4.029
3.6    BOTH      270    162      147  2026-08-20T12:56:37Z  2026-08-20T17:00:22Z     14625   4.062
4      web        26     17       17  2026-08-19T23:15:59Z  2026-08-19T23:29:00Z       781   0.217
4      BOTH       26     17       17  2026-08-19T23:15:59Z  2026-08-19T23:29:00Z       781   0.217
None   local      53     53       53  2026-08-19T20:45:17Z  2026-08-20T13:32:14Z     60417  16.782
None   web        65     65       65  2026-08-19T21:35:21Z  2026-08-20T17:02:38Z     70037  19.455
None   BOTH      118    118      118  2026-08-19T20:45:17Z  2026-08-20T17:02:38Z     73041  20.289
setup  local      38     23       23  2026-08-19T21:25:00Z  2026-08-19T23:43:15Z      8295   2.304
setup  web        25      7        7  2026-08-19T21:33:20Z  2026-08-19T22:33:00Z      3580   0.994
setup  BOTH       63     30       30  2026-08-19T21:25:00Z  2026-08-19T23:43:15Z      8295   2.304

==============================================================================
8. PLAN-LANDING MERGES PER HOUR, PER ROUND
==============================================================================
Denominator = the (round, lane) clock-timed span from section 7.
'merges(PR)' = merged PRs in pr_checks; 'merges(all)' = distinct merges from the
P-E event inventory, which includes ledger merges recorded without a PR number.

  round  lane    merges(PR) merges(all)  span_h  P-A  P-B  P-E P-E new   P-A/h   P-B/h   P-E/h P-E new/h all merges/h
  3.2    local            4           3   1.305    2    0    0       0   1.533   0.000   0.000     0.000        2.299
  3.2    web             10          13   2.315    0    3    5       3   0.000   1.296   2.160     1.296        5.616
  3.2    BOTH            14          16   2.341    2    3    5       3   0.854   1.281   2.135     1.281        6.834
  3.5    local            1           1   0.200    0    0    0       0   0.000   0.000   0.000     0.000        5.007
  3.5    BOTH             1           1   0.200    0    0    0       0   0.000   0.000   0.000     0.000        5.007
  3.6    local            5           4   0.582    1    0    0       0   1.719   0.000   0.000     0.000        6.877
  3.6    web             12          12   4.029    6    4    4       4   1.489   0.993   0.993     0.993        2.978
  3.6    BOTH            17          16   4.062    7    4    4       4   1.723   0.985   0.985     0.985        3.938

ROUND 3.2 SPLIT INTO PRE-/POST-09:35 DRAIN WINDOWS
windows: (round-lane clock-timed start -> 09:35:00Z) and (09:35:00Z -> round end)
  round/lane   windowfrom                  to                          h  merges  P-E plan  P-E new  merges/h   P-E/h  P-E new/h
  3.2/web      pre   2026-08-20T08:05:36Z  2026-08-20T09:35:00Z    1.490       7         3        2     4.698   2.013      1.342
    merges in window: ['PR#11', 'PR#13', 'PR#14', 'PR#16', 'PR#17', 'PR#18', 'PR#20']   plan-landing: ['PR#16', 'PR#18', 'PR#20']
  3.2/web      post  2026-08-20T09:35:00Z  2026-08-20T10:24:29Z    0.825       6         2        1     7.275   2.425      1.213
    merges in window: ['PR#23', 'PR#24', 'PR#25', 'merge#11', 'merge#12', 'merge#13']   plan-landing: ['merge#11', 'merge#13']
  3.2/local    pre   2026-08-20T08:04:00Z  2026-08-20T09:22:17Z    1.305       3         0        0     2.299   0.000      0.000
    merges in window: ['PR#12', 'PR#15', 'PR#19']   plan-landing: []
  3.2/local    post  2026-08-20T09:35:00Z  2026-08-20T09:22:17Z     EMPTY WINDOW — this round-lane's last clock-timed event (2026-08-20T09:22:17Z) is before the 09:35 split, so it has no post-split window
  3.2/BOTH     pre   2026-08-20T08:04:00Z  2026-08-20T09:35:00Z    1.517      10         3        2     6.593   1.978      1.319
    merges in window: ['PR#11', 'PR#12', 'PR#13', 'PR#14', 'PR#15', 'PR#16', 'PR#17', 'PR#18', 'PR#19', 'PR#20']   plan-landing: ['PR#16', 'PR#18', 'PR#20']
  3.2/BOTH     post  2026-08-20T09:35:00Z  2026-08-20T10:24:29Z    0.825       6         2        1     7.275   2.425      1.213
    merges in window: ['PR#23', 'PR#24', 'PR#25', 'merge#11', 'merge#12', 'merge#13']   plan-landing: ['merge#11', 'merge#13']

  NOTE: merges with a null timestamp cannot be placed in a window and are dropped
  from the split (they still appear in the round totals above). Round-3.2 web
  merges with null ts: []

DRAIN-RATE RATIO, round 3.2 vs anvil web 3.6 (H021 names '>= 2x'):
  3.2/web   P-A                    0.000/h (0 in 2.315 h)  vs  web-3.6   1.489/h (6 in 4.029 h)   ratio = 0.00x
  3.2/web   P-B                    1.296/h (3 in 2.315 h)  vs  web-3.6   0.993/h (4 in 4.029 h)   ratio = 1.31x
  3.2/web   P-E                    2.160/h (5 in 2.315 h)  vs  web-3.6   0.993/h (4 in 4.029 h)   ratio = 2.18x
  3.2/web   P-E new-plans-only     1.296/h (3 in 2.315 h)  vs  web-3.6   0.993/h (4 in 4.029 h)   ratio = 1.31x
  3.2/web   all merges             5.616/h (13 in 2.315 h)  vs  web-3.6   2.978/h (12 in 4.029 h)   ratio = 1.89x
  3.2/local P-A                    1.533/h (2 in 1.305 h)  vs  web-3.6   1.489/h (6 in 4.029 h)   ratio = 1.03x
  3.2/local P-B                    0.000/h (0 in 1.305 h)  vs  web-3.6   0.993/h (4 in 4.029 h)   ratio = 0.00x
  3.2/local P-E                    0.000/h (0 in 1.305 h)  vs  web-3.6   0.993/h (4 in 4.029 h)   ratio = 0.00x
  3.2/local P-E new-plans-only     0.000/h (0 in 1.305 h)  vs  web-3.6   0.993/h (4 in 4.029 h)   ratio = 0.00x
  3.2/local all merges             2.299/h (3 in 1.305 h)  vs  web-3.6   2.978/h (12 in 4.029 h)   ratio = 0.77x
  3.2/BOTH  P-A                    0.854/h (2 in 2.341 h)  vs  web-3.6   1.489/h (6 in 4.029 h)   ratio = 0.57x
  3.2/BOTH  P-B                    1.281/h (3 in 2.341 h)  vs  web-3.6   0.993/h (4 in 4.029 h)   ratio = 1.29x
  3.2/BOTH  P-E                    2.135/h (5 in 2.341 h)  vs  web-3.6   0.993/h (4 in 4.029 h)   ratio = 2.15x
  3.2/BOTH  P-E new-plans-only     1.281/h (3 in 2.341 h)  vs  web-3.6   0.993/h (4 in 4.029 h)   ratio = 1.29x
  3.2/BOTH  all merges             6.834/h (16 in 2.341 h)  vs  web-3.6   2.978/h (12 in 4.029 h)   ratio = 2.29x

==============================================================================
9. OBSERVED WORKER TIME AND FULL CYCLE TIME, per round-lane
==============================================================================
Two anchors, because the two lanes record dispatch differently:
  W1 = (PR open anchor) - (latest event_class=='worker_dispatched' on the same
       (canonical round, lane) before that open). Present on the local lane and
       on web round 3.6; ABSENT on web round 3.2, whose ledger records dispatch
       as a prose row, not a typed event.
  W2 = (PR open anchor) - (latest event with phase in {ORACLE, STEWARD, PLAN} on
       the same (round, lane) before that open). Present on both lanes.
cycle = worker time + open->merge latency (SOURCE A latency).

  pr   round lane   W1 anchor                W1_s  W2 anchor                W2_s  lat_s  cycle1  cycle2
  11   3.2   web    -                           -  web:0782 2026-08-20T08:10:13Z    413    119       -     532
  12   3.2   local  local:0204 2026-08-20T08:22:29Z    300  local:0194 2026-08-20T08:09:37Z   1072    130     430    1202
  13   3.2   web    -                           -  web:0787 2026-08-20T08:21:52Z    218     92       -     310
  14   3.2   web    -                           -  web:0791 2026-08-20T08:29:09Z    221     96       -     317
  15   3.2   local  local:0209 2026-08-20T08:30:23Z    254  local:0209 2026-08-20T08:30:23Z    254     91     345     345
  16   3.2   web    -                           -  web:0793 2026-08-20T08:35:55Z    656    195       -     851
  17   3.2   web    -                           -  web:0797 2026-08-20T08:52:12Z    324    101       -     425
  18   3.2   web    -                           -  web:0800 2026-08-20T09:01:07Z    311    122       -     433
  19   3.2   local  local:0237 2026-08-20T09:08:07Z    311  local:0236 2026-08-20T09:08:07Z    311     87     398     398
  20   3.2   web    -                           -  web:0803 2026-08-20T09:10:02Z    685    153       -     838
  21   3.2   local  local:0246 2026-08-20T09:15:28Z    408  local:0245 2026-08-20T09:15:28Z    408     94     502     502
  23   3.2   web    -                           -  web:0806 2026-08-20T09:25:46Z    554     21       -     575
  24   3.2   web    -                           -  web:0807 2026-08-20T09:38:34Z    323     17       -     340
  25   3.2   web    -                           -  web:0811 2026-08-20T09:47:55Z    315     18       -     333
  35   3.5   local  local:0409 2026-08-20T11:37:06Z    435  local:0409 2026-08-20T11:37:06Z    435    193     628     628
  37   3.6   local  -                           -  -                           -     85       -       -
  43   3.6   web    web:0888 2026-08-20T13:05:23Z    537  web:0887 2026-08-20T13:05:23Z    537    117     654     654
  44   3.6   local  local:0445 2026-08-20T13:15:31Z    250  local:0444 2026-08-20T13:15:31Z    250     66     316     316
  45   3.6   local  local:0534 2026-08-20T13:21:18Z    297  local:0533 2026-08-20T13:21:18Z    297    103     400     400
  46   3.6   web    web:0893 2026-08-20T13:18:27Z    588  web:0892 2026-08-20T13:18:27Z    588    139     727     727
  47   3.6   local  local:0446 2026-08-20T13:28:25Z    107  local:0446 2026-08-20T13:28:25Z    107     80     187     187
  48   3.6   web    web:0898 2026-08-20T13:31:33Z    318  web:0897 2026-08-20T13:31:33Z    318    117     435     435
  49   3.6   web    web:0903 2026-08-20T13:40:10Z    319  web:0902 2026-08-20T13:40:10Z    319     91     410     410
  50   3.6   web    web:0911 2026-08-20T15:24:02Z    623  web:0910 2026-08-20T15:24:02Z    623    112     735     735
  51   3.6   web    web:0916 2026-08-20T15:39:17Z    623  web:0915 2026-08-20T15:39:17Z    623    201     824     824
  52   3.6   web    web:0921 2026-08-20T15:56:18Z    356  web:0920 2026-08-20T15:56:18Z    356    106     462     462
  53   3.6   web    web:0926 2026-08-20T16:05:51Z    659  web:0925 2026-08-20T16:05:51Z    659     97     756     756
  54   3.6   web    web:0931 2026-08-20T16:20:19Z    606  web:0930 2026-08-20T16:20:19Z    606    115     721     721
  55   3.6   web    web:0936 2026-08-20T16:34:00Z    330  web:0935 2026-08-20T16:34:00Z    330    126     456     456
  56   3.6   web    web:0941 2026-08-20T16:43:26Z    629  web:0940 2026-08-20T16:43:26Z    629    122     751     751
  57   3.6   web    web:0941 2026-08-20T16:43:26Z    920  web:0940 2026-08-20T16:43:26Z    920     96    1016    1016

  round  lane     n(W1)  W1 med  n(W2)  W2 med  lat med  cycle1 med  cycle2 med
  3.2    local        4     305      4     359       92         414         450
  3.2    web          0    None     10     323       98        None         429
  3.5    local        1     435      1     435      193         628         628
  3.6    local        3     250      3     250       82         316         316
  3.6    web         12     597     12     597      116         724         724

  ITERATION CADENCE (the plan's `iteration` read). Distinct non-null iteration
  numbers per (round, lane) among clock-timed records, and the clock-timed span
  divided by that count.
    round  lane    iterations  max it   span_s  s / iteration  merges  merges / iteration
    2.0    local            1       1        0            0.0       0               0.000
    2.1    local            1       1      360          360.0       0               0.000
    2.2    local            4       4     1943          485.8       0               0.000
    3      web              1       1     1601         1601.0       0               0.000
    3.1    local            2       2      633          316.5       0               0.000
    3.1    web              1       1      925          925.0       0               0.000
    3.2    local           14      14     4697          335.5       3               0.214
    3.2    web             13      13     8333          641.0      13               1.000
    3.3    local            1       1     3257         3257.0       0               0.000
    3.4    local            1       1      199          199.0       0               0.000
    3.5    local            3       3      719          239.7       1               0.333
    3.6    local            8       8     2094          261.8       4               0.500
    3.6    web             11      11    14504         1318.5      12               1.091

  Directly-stated worker durations found in the corpus prose (regex '(worker|dispatch)...<n>m<n>s'):
    web:0757   lane=web    round=3.1   ts=2026-08-20T02:29:22Z   'worker, 6m43s' = 403 s
    web:0767   lane=web    round=3.1   ts=None                   'worker, 6m43s' = 403 s
    web:0783   lane=web    round=3.2   ts=2026-08-20T08:10:23Z   'worker, 6m25s' = 385 s
    web:0788   lane=web    round=3.2   ts=2026-08-20T08:22:08Z   'worker, 2m47s' = 167 s
    web:0848   lane=web    round=3.6   ts=2026-08-20T13:05:22Z   'worker, 8m18s' = 498 s

==============================================================================
10. HYPOTHETICAL TIME-TO-DRAIN vs REMAINING LIFETIME
==============================================================================
The plan's formula is (plan queue size at each point x gated median latency +
observed worker time). The queue SIZE at each point is H012/Q12's reconstruction,
which this worker was instructed NOT to compute, so the absolute product is NOT
DERIVABLE here. What IS computed is the inverse, entirely from this query's own
numbers: at each merge point t, Q*(t) = floor(remaining_lifetime(t) / cycle_cost)
— the LARGEST plan queue that could still drain inside that round-lane's
remaining lifetime at its own observed cost per item. Feed Q12's queue count in
and the comparison follows: the projection exceeds the remaining lifetime exactly
when queue(t) > Q*(t). Both cycle-cost variants (W1- and W2-anchored) are shown.
remaining_lifetime(t) = (round-lane last clock-timed event) - t.

  round 3.2 lane local:  median latency=92s  W1 med=305s  W2 med=359s  cycle1=414s  cycle2=450s
    round end (last clock-timed event) = 2026-08-20T09:22:17Z  (n merges plotted = 4)
    after PR  t (merge)              remaining_s  Q*(cycle1)  Q*(cycle2)
    #12       2026-08-20T08:29:39Z          3158           7           7
    #15       2026-08-20T08:36:08Z          2769           6           6
    #19       2026-08-20T09:14:45Z           452           1           1
    #21       2026-08-20T09:23:50Z           -93           0           0

  round 3.2 lane web:  median latency=98s  W1 med=n/a  W2 med=323s  cycle1=n/a  cycle2=429s
    round end (last clock-timed event) = 2026-08-20T10:24:29Z  (n merges plotted = 10)
    after PR  t (merge)              remaining_s  Q*(cycle1)  Q*(cycle2)
    #11       2026-08-20T08:19:05Z          7524           -          17
    #13       2026-08-20T08:27:02Z          7047           -          16
    #14       2026-08-20T08:34:26Z          6603           -          15
    #16       2026-08-20T08:50:06Z          5663           -          13
    #17       2026-08-20T08:59:17Z          5112           -          11
    #18       2026-08-20T09:08:20Z          4569           -          10
    #20       2026-08-20T09:24:00Z          3629           -           8
    #23       2026-08-20T09:35:21Z          2948           -           6
    #24       2026-08-20T09:44:14Z          2415           -           5
    #25       2026-08-20T09:53:28Z          1861           -           4

  round 3.5 lane local:  median latency=193s  W1 med=435s  W2 med=435s  cycle1=628s  cycle2=628s
    round end (last clock-timed event) = 2026-08-20T11:47:59Z  (n merges plotted = 1)
    after PR  t (merge)              remaining_s  Q*(cycle1)  Q*(cycle2)
    #35       2026-08-20T11:47:34Z            25           0           0

  round 3.6 lane local:  median latency=82s  W1 med=250s  W2 med=250s  cycle1=316s  cycle2=316s
    round end (last clock-timed event) = 2026-08-20T13:31:31Z  (n merges plotted = 4)
    after PR  t (merge)              remaining_s  Q*(cycle1)  Q*(cycle2)
    #37       2026-08-20T11:49:38Z          6113          19          19
    #44       2026-08-20T13:20:47Z           644           2           2
    #45       2026-08-20T13:27:58Z           213           0           0
    #47       2026-08-20T13:31:32Z            -1           0           0

  round 3.6 lane web:  median latency=116s  W1 med=597s  W2 med=597s  cycle1=724s  cycle2=724s
    round end (last clock-timed event) = 2026-08-20T17:00:22Z  (n merges plotted = 12)
    after PR  t (merge)              remaining_s  Q*(cycle1)  Q*(cycle2)
    #43       2026-08-20T13:16:17Z         13445          18          18
    #46       2026-08-20T13:30:34Z         12588          17          17
    #48       2026-08-20T13:38:48Z         12094          16          16
    #49       2026-08-20T13:47:00Z         11602          16          16
    #50       2026-08-20T15:36:17Z          5045           6           6
    #51       2026-08-20T15:53:01Z          4041           5           5
    #52       2026-08-20T16:04:00Z          3382           4           4
    #53       2026-08-20T16:18:27Z          2515           3           3
    #54       2026-08-20T16:32:20Z          1682           2           2
    #55       2026-08-20T16:41:36Z          1126           1           1
    #56       2026-08-20T16:55:57Z           265           0           0
    #57       2026-08-20T17:00:22Z             0           0           0

  Cross-round cost table (what one more gated item costs, per round-lane):
    round  lane     lat med   cycle1   cycle2   span_s  span/cycle1  span/cycle2
    3.2    local         92      414      450     4697         11.3         10.4
    3.2    web           98     None      429     8333            -         19.4
    3.5    local        193      628      628      719          1.1          1.1
    3.6    local         82      316      316     2094          6.6          6.6
    3.6    web          116      724      724    14504         20.0         20.0

==============================================================================
PROVENANCE
==============================================================================
provenance: in=1650 out=1650 dropped=0 (harness.load() — events_unified.jsonl, no filter)
provenance: in=1650 out=1034 dropped=616 (repo == 'anvil' (Q17 is anvil-only; mobo rows carry no round and a different id / file_class space))
provenance: in=1034 out=541 dropped=493 (anvil rows with a harness-parsable timestamp_utc (the documented 48%-null limit; no time is invented))
provenance: in=91 out=43 dropped=48 (pr_checks.jsonl records with repo=='anvil' (join key (repo, pr_number), never the number alone))
provenance: in=43 out=32 dropped=11 (anvil PRs with non-null merged_at in pr_checks.jsonl (GitHub REST API); dropped = never merged)
provenance: in=32 out=32 dropped=0 (merged anvil PRs with an UNAMBIGUOUS canonical round (every event carrying that pr_number agrees))
provenance: in=32 out=32 dropped=0 (merged anvil PRs that also carry an 'open-pr' check-run started_at (SOURCE A open anchor))
provenance: in=32 out=31 dropped=1 (SOURCE A rows whose open anchor strictly precedes the merge (negative = the collected open-pr run belongs to a later workflow firing, not this PR's open — Q15's own rule))
provenance: in=32 out=24 dropped=8 (merged anvil PRs with BOTH a corpus-event open anchor and a corpus-event merge anchor (SOURCE B); dropped = one side has no parsable timestamp)
provenance: in=24 out=23 dropped=1 (SOURCE B rows whose open anchor strictly precedes the merge)
provenance: in=1034 out=56 dropped=978 (anvil records that are merge records (event_class pr_merged | ledger column-2 label MERGE/MERGED/merge <n> | ledger row carrying a 'Merge <n>' index))
provenance: in=56 out=34 dropped=22 (merge records collapsed to distinct merges by (canonical round, lane, pr_number | 'Merge <n>' index))
provenance: in=34 out=33 dropped=1 (index-keyed merges dropped as duplicates of a PR-keyed merge in the same round-lane within 90 s: [('3.6', 'web', ('idx', '1'), '==', ('pr', 43))])
provenance: in=541 out=520 dropped=21 (timestamped anvil rows EXCLUDING the date-only stamp 2026-08-20T00:00:00Z (records with a parsable date but no clock time — e.g. the OD-n decision documents))
provenance: in=520 out=54 dropped=466 (timestamped anvil rows with event_class=='worker_dispatched' (W1 anchor))
provenance: in=520 out=101 dropped=419 (timestamped anvil rows with phase in {ORACLE, STEWARD, PLAN} (W2 anchor); both anchor pools exclude the date-only 00:00:00Z stamps)
```

---

## 5. Provenance (`harness.dump_provenance()`)

```text
provenance: in=1650 out=1650 dropped=0 (harness.load() — events_unified.jsonl, no filter)
provenance: in=1650 out=1034 dropped=616 (repo == 'anvil' (Q17 is anvil-only; mobo rows carry no round and a different id / file_class space))
provenance: in=1034 out=541 dropped=493 (anvil rows with a harness-parsable timestamp_utc (the documented 48%-null limit; no time is invented))
provenance: in=91 out=43 dropped=48 (pr_checks.jsonl records with repo=='anvil' (join key (repo, pr_number), never the number alone))
provenance: in=43 out=32 dropped=11 (anvil PRs with non-null merged_at in pr_checks.jsonl (GitHub REST API); dropped = never merged)
provenance: in=32 out=32 dropped=0 (merged anvil PRs with an UNAMBIGUOUS canonical round (every event carrying that pr_number agrees))
provenance: in=32 out=32 dropped=0 (merged anvil PRs that also carry an 'open-pr' check-run started_at (SOURCE A open anchor))
provenance: in=32 out=31 dropped=1 (SOURCE A rows whose open anchor strictly precedes the merge (negative = the collected open-pr run belongs to a later workflow firing, not this PR's open — Q15's own rule))
provenance: in=32 out=24 dropped=8 (merged anvil PRs with BOTH a corpus-event open anchor and a corpus-event merge anchor (SOURCE B); dropped = one side has no parsable timestamp)
provenance: in=24 out=23 dropped=1 (SOURCE B rows whose open anchor strictly precedes the merge)
provenance: in=1034 out=56 dropped=978 (anvil records that are merge records (event_class pr_merged | ledger column-2 label MERGE/MERGED/merge <n> | ledger row carrying a 'Merge <n>' index))
provenance: in=56 out=34 dropped=22 (merge records collapsed to distinct merges by (canonical round, lane, pr_number | 'Merge <n>' index))
provenance: in=34 out=33 dropped=1 (index-keyed merges dropped as duplicates of a PR-keyed merge in the same round-lane within 90 s: [('3.6', 'web', ('idx', '1'), '==', ('pr', 43))])
provenance: in=541 out=520 dropped=21 (timestamped anvil rows EXCLUDING the date-only stamp 2026-08-20T00:00:00Z (records with a parsable date but no clock time — e.g. the OD-n decision documents))
provenance: in=520 out=54 dropped=466 (timestamped anvil rows with event_class=='worker_dispatched' (W1 anchor))
provenance: in=520 out=101 dropped=419 (timestamped anvil rows with phase in {ORACLE, STEWARD, PLAN} (W2 anchor); both anchor pools exclude the date-only 00:00:00Z stamps)
```

---

## 6. Data limits — what dropped out, and where it bit

### 6.1 The 48 % null-timestamp limit

Anvil records with a parsable `timestamp_utc`: **541 / 1034 (52.3 %)**. Per
(lane, round) survival is in §0 of the raw output. The rounds this query turns on:

| round | lane | records | with ts | ts % |
| --- | --- | ---: | ---: | ---: |
| 3.2 | local | 174 | 66 | 37.9 % |
| 3.2 | web | 53 | 39 | 73.6 % |
| 3.6 | local | 141 | 65 | 46.1 % |
| 3.6 | web | 129 | 97 | 75.2 % |

A further 21 timestamped anvil records carry the **date-only** stamp
`2026-08-20T00:00:00Z` (the OD-n decision documents and similar). They parse, but
they have no clock time and they drag round 3.6's "first event" to midnight
(48 691 s / 61 222 s spans). Every lifetime, drain rate and worker-time anchor in
this query uses the **clock-timed** subset, which gives round 3.6 local
2 094 s and round 3.6 web 14 504 s. Both spans are printed side by side in §7 of
the raw output so the choice is auditable.

### 6.2 Surviving PR counts per round (the plan asks for these explicitly)

| round | lane | merged PRs | SOURCE A latency n | SOURCE B latency n | flag |
| --- | --- | ---: | ---: | ---: | --- |
| 3.2 | local | 4 | 4 | 2 | SOURCE B n<3 |
| 3.2 | web | 10 | 10 | 6 | |
| 3.2 | **both** | **14** | **14** | **8** | |
| 3.5 | local | 1 | 1 | 0 | **n<3 on every source** |
| 3.6 | local | 5 | 4 | 3 | PR #42 dropped, negative anchor |
| 3.6 | web | 12 | 12 | 12 | |
| 3.6 | **both** | **17** | **16** | **15** | |
| 2.0, 2.1, 2.2, 3, 3.1, 3.3, 3.4, 4, setup | — | **0** | 0 | 0 | no series exists |

PR **#42** (round 3.6 local) is excluded from every primary distribution: its
`open-pr` check run started 197 s **after** its merge, so that check run cannot be
this PR's open. Q15 applied the same rule; the row is printed, not corrected.

PR **#37** is attributed to round 3.6 by a **single** ledger record
(`local:0495`). Flagged, not corrected. Its merge (11:49:38Z) sits 1 h 7 m before
that lane's first clock-timed round-3.6 event, which is why its Q\*(t) row in §10
is much larger than its neighbours'.

### 6.3 The shared latency table had to be extended

`cluster-latency-intermediate.json` holds 18 anvil rows. It **lacks 14** of the
32 merged anvil PRs — [11, 12, 13, 14, 16, 17, 18, 20, 21, 23, 24, 25, 35, 37] —
because Q15's merge side required `event_class == 'pr_merged'`, and the anvil web
lane's round-3.2 merges are ledger rows with `event_class == 'other'` whose
column-2 label is `MERGED` / `merge <n>`. The extension rule is stated verbatim in
§3 of the raw output. (The brief's note that "latencies for these exist in the
intermediate table" is not what the table contains; the table's two round-3.2 rows
are #15 and #19.)

Even after extension, SOURCE B leaves 8 merged PRs with no corpus latency:
#12, #14, #16, #21, #23, #25, #35, #37 — in every case one side's ledger time cell
is redacted (`'08:35:5xZ'`, `'09:34:5xZ'`, `'12:2xZ'` …) or the lane's log carries
no per-line time at all. No time is interpolated for them.

### 6.4 "observed worker time" is reconstructed where there is no driver log

The plan flags this. Measured here:

- **W1** (`event_class == 'worker_dispatched'` anchor) exists on the local lane
  and on web round 3.6 — and **not at all on web round 3.2** (n=0), whose ledger
  records dispatch as a prose row rather than a typed event.
- **W2** (latest `phase ∈ {ORACLE, STEWARD, PLAN}` anchor) exists on both lanes,
  and is what makes a round-3.2-web cycle cost computable at all (429 s).
- Where both exist they agree exactly on 18 of 20 PRs; they differ on PR #12
  (300 s vs 1072 s) and PR #11/13/14/16/17/18/20/23/24/25 have W2 only.
- Only **5** worker durations are stated directly in corpus prose
  (`6m43s`, `6m43s`, `6m25s`, `2m47s`, `8m18s`) — too few to use as a series;
  they are printed for cross-reference.

### 6.5 The plan-landing rule is the weakest link, and the three rules disagree

`file_class` cannot be used (see §1). The three substitutes and their **measured**
blind spots:

| rule | round 3.2 local | round 3.2 web | round 3.6 local | round 3.6 web |
| --- | ---: | ---: | ---: | ---: |
| PRs with a `branch` on record (P-A can see them) | 4/4 | **0/10** | 4/5 | 12/12 |
| PRs with plan-text or a negation on record (P-B can see them) | **0/4** | 4/10 | **0/5** | 6/12 |
| P-A count | 2 | 0 | 1 | 6 |
| P-B count | 0 | 3 | 0 | 4 |
| P-E count (event level, incl. un-numbered merges) | 0 | 5 | 0 | 4 |

P-A and P-B disagree on 8 of the 32 PRs: [15, 16, 18, 20, 21, 44, 49, 55].
P-A over-counts by construction — the driver names its PLAN-phase worker branch
`docs/plan-<runstamp>--run-<lane>` regardless of whether a plan was written, so it
counts #49 and #55, whose own text reads *"filed BL-6, BL-7, BL-8 instead of
planning"* and *"No plan written — BL-10 filed instead"*. P-A is **structurally
blind on anvil web round 3.2**: not one of its ten merged PRs carries a `branch`.
P-B is structurally blind on both local lanes, whose driver log names only branches.

Because of that, the only rule available on **both** sides of H021's named
comparison (round 3.2 vs anvil web 3.6) is the text rule, and the web-vs-web ratio
is reported under P-B (PR-joined, 1.31×) and P-E (event-level, 2.18×). The two
differ because round-3.2 web's **merges 11, 12 and 13** (10:06:39Z, 10:10:37Z,
10:19:00Z) are recorded by the ledger **without a PR number** and are absent from
`pr_checks.jsonl` entirely; only P-E reaches them, and two of the three are plan
landings. Anything that counts merged PRs alone under-counts round-3.2 web's
merges by 3 (10 PRs vs 13 distinct merges).

`round 3.5` has a single merge and no plan-landing evidence of any kind; its rate
is reported as 0 with n=1, and the round is flagged n<3 throughout.

### 6.6 Rounds where a drain rate is NOT derivable

Every round with zero merges (2.0, 2.1, 2.2, 3, 3.1, 3.3, 3.4, 4, setup) has no
drain rate — reported as such, not approximated. Round 3.2 **local** and round 3.6
**local** have merges but no rule that fires under the text rule; their P-B / P-E
rates are 0/h with the rule-coverage table above showing the count is a blind
spot, not a measurement of zero.

---

## 7. Headline numbers

Open→merge latency, SOURCE A (api anchors), seconds:

```text
round 3.2 both lanes  n=14  median  95   [17, 18, 21, 87, 91, 92, 94, 96, 101, 119, 122, 130, 153, 195]
round 3.2 pre-09:35   n=11  median 101   [87, 91, 92, 94, 96, 101, 119, 122, 130, 153, 195]
round 3.2 post-09:35  n= 3  median  18   [17, 18, 21]                       ratio pre/post = 5.61x
round 3.2 web pre     n= 7  median 119   ; web post n=3 median 18           ratio pre/post = 6.61x
round 3.5             n= 1  median 193   [193]                              <FLAG n<3>
round 3.6 both lanes  n=16  median 109   ; 3.6 local n=4 median 82 ; 3.6 web n=12 median 116
```

Gate state (api): round 3.2 — 14 merged, **3** with `review_incomplete_at_merge`
(#23, #24, #25; merge-minus-review-end −58 s, −76 s, −80 s); round 3.5 — 1 merged,
0 incomplete; round 3.6 — 17 merged, **0** incomplete. Gated rounds (every merge
waited for review): **3.5 and 3.6**.

Plan-drain rates per hour (denominator = clock-timed round-lane span):

```text
                       P-A/h   P-B/h   P-E/h  P-E new/h  all merges/h   span_h   merges(PR)/merges(all)
round 3.2 local        1.533   0.000   0.000     0.000         2.299    1.305    4 / 3
round 3.2 web          0.000   1.296   2.160     1.296         5.616    2.315   10 / 13
round 3.5 local        0.000   0.000   0.000     0.000         5.007    0.200    1 / 1
round 3.6 local        1.719   0.000   0.000     0.000         6.877    0.582    5 / 4
round 3.6 web          1.489   0.993   0.993     0.993         2.978    4.029   12 / 12

ratio 3.2/web : 3.6/web  —  P-A 0.00x | P-B 1.31x | P-E 2.18x | all merges 1.89x
```

Round 3.2 split into drain windows (P-E, the only event-level rule):

```text
3.2/web  pre  08:05:36Z -> 09:35:00Z  1.490 h   7 merges  3 plan  ->  4.698 merges/h  2.013 plan/h
3.2/web  post 09:35:00Z -> 10:24:29Z  0.825 h   6 merges  2 plan  ->  7.275 merges/h  2.425 plan/h
3.2/local pre 08:04:00Z -> 09:22:17Z  1.305 h   3 merges  0 plan  ->  2.299 merges/h  0.000 plan/h
3.2/local post — EMPTY WINDOW (this lane's last clock-timed event is 09:22:17Z, before the split)
```

Observed worker time and cycle cost (medians, seconds):

```text
round  lane   n(W1) W1med  n(W2) W2med  latmed  cycle1  cycle2
3.2    local      4   305      4   359      92     414     450
3.2    web        0   n/a     10   323      98     n/a     429
3.5    local      1   435      1   435     193     628     628
3.6    local      3   250      3   250      82     316     316
3.6    web       12   597     12   597     116     724     724
```

Largest queue that could still drain in the remaining lifetime, Q\*(t), at the
LAST merge of each gated round-lane (full series at every merge point in §10 of
the raw output):

```text
round 3.6 web   after #57 (17:00:22Z)  remaining     0 s  ->  Q* = 0   (after #43, 13:16:17Z: Q* = 18)
round 3.6 local after #47 (13:31:32Z)  remaining    -1 s  ->  Q* = 0   (after #37, 11:49:38Z: Q* = 19)
round 3.5 local after #35 (11:47:34Z)  remaining    25 s  ->  Q* = 0
round 3.2 web   after #25 (09:53:28Z)  remaining  1861 s  ->  Q* = 4   (after #11, 08:19:05Z: Q* = 17)
round 3.2 local after #21 (09:23:50Z)  remaining   -93 s  ->  Q* = 0
```

Whole-round capacity (clock-timed span ÷ cycle cost — how many gated items a round
could have processed end to end): 3.2 local 11.3 / 10.4, 3.2 web — / 19.4,
3.5 local 1.1, 3.6 local 6.6, 3.6 web 20.0.
