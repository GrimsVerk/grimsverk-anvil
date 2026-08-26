# Q32 — Top-decile WAIT gaps joined to per-check start/completion times

**Query id:** Q32 (chained off Q06 — same filter chain, same 83-row population).
**Serves:** H018 (AGENT-0826 H7, `SOLO` `SHARP`, plan-tagged `BLOCKED`,
re-triaged **RUNNABLE** in `postmortem/analysis/triage.md` l.119–135).
**Harness:** `harness.py` `HARNESS_VERSION = 1.0.1-frozen-20260826` (frozen; not
patched). Check-run access exclusively through `harness.load_checks()` /
`harness.checks_by_pr()`, joined on `(repo, pr_number)`.
**Plan section implemented:** consolidated-plan.md l.744–749 — *"join top-decile
`gap_seconds` WAIT events to their `pr_number`, then to per-check
start/completion times; test whether every gap > 600 s contains at least one
required check with no completion record inside the gap window, and whether
sub-median gaps show full completion sets."*

Numbers and provenance only. No verdict on H018's CONFIRMS IF / FALSIFIES IF.

---

## 0. The result the caller asked to be stated plainly first

**The `> 600 s` class has ZERO rows.**

```text
provenance: in=83 out=0 dropped=83 (gap_seconds > 600 (H018's stated threshold, verbatim))
ROW COUNT: 0
max mobo-local WAIT gap_seconds in events_unified.jsonl = 554.0 s
600 - max = 46.0 s of headroom; the > 600 s class is EMPTY.
```

The threshold was applied verbatim at 600 s and **not** reinterpreted, lowered,
or replaced. H018's CLAIM, CONFIRMS IF and FALSIFIES IF all range over "every
mobo-local WAIT gap > 600 seconds"; that population is empty in
`events_unified.jsonl`.

The author's one named instance — the 2026-08-19 stall on mobo **#85** — is
also absent from this population: **0** of the 83 mobo-local WAIT gap rows carry
`pr_number` 85. `('mobo', 85)` *is* in `pr_checks.jsonl` (21 check runs), but no
mobo-local WAIT gap row joins to it. The `pr_number` set over all 83 gap rows is
`[101, 102, 103, 109, 111, 114, 116, 121, 122, 123, 124, 125, 126, 128, 129,
131, 132, 133, 135]`. `triage.md` l.133–135 records the same: that instance sits
in `postmortem/imported/docs/runs/manual-20260819/`, not in the mobo-local lane.

Per the caller's instruction the completion-set analysis is nonetheless run and
reported below for the **top-decile** and **sub-median** classes, which are
non-empty, so the ruling agent can see exactly what the data does support.

---

## 1. Query code (reproducible as-is)

```python
#!/usr/bin/env python3
"""Q32 — top-decile WAIT gaps joined to pr_number and per-check start/completion (serves H018).

Chained off Q06: same filter chain reproduces the gap population, then joins to
harness.checks_by_pr(). Numbers + provenance only. No verdicts.
"""
import sys, statistics
sys.path.insert(0, "/home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/analysis")
import harness
from datetime import timedelta

print(f"HARNESS_VERSION = {harness.HARNESS_VERSION}")
print(f"EVENTS_PATH     = {harness.EVENTS_PATH}")
print(f"CHECKS_PATH     = {harness.CHECKS_PATH}")
print()

# ---------------------------------------------------------------- Q06 chain
rows = harness.load()
mobo = [r for r in rows if r["repo"] == "mobo"]
print(harness.provenance(rows, mobo, "repo == 'mobo'"))
local = [r for r in mobo if r["lane"] == "local"]
print(harness.provenance(mobo, local, "lane == 'local'"))
rec = harness.filter_tier(local, "recorded", "evidence_tier == 'recorded'")
print(harness.PROVENANCE_LOG[-1])
wait = [r for r in rec if r.get("phase") == "WAIT"]
print(harness.provenance(rec, wait, "phase == 'WAIT'"))
gaprows = [r for r in wait if r.get("gap_seconds") is not None]
print(harness.provenance(wait, gaprows, "gap_seconds is not null (Q06 population, n=83)"))
print()

gaps = sorted((float(r["gap_seconds"]) for r in gaprows), reverse=True)
n = len(gaps); asc = sorted(gaps); total = sum(gaps)
def pct(p):
    idx = (n - 1) * p / 100.0
    lo, hi = int(idx), min(int(idx) + 1, n - 1)
    return asc[lo] + (asc[hi] - asc[lo]) * (idx - lo)
P90 = pct(90); MED = statistics.median(gaps)
print(f"carried from Q06: n={n}  median={MED:.1f} s  p90={P90:.1f} s  max={max(gaps):.1f} s  sum={total:.1f} s")
print()

# ------------------------------------------- gap_seconds window semantics
print("=== GAP WINDOW SEMANTICS (verified, not assumed) ===")
print("gap_seconds is the elapsed interval ENDING at timestamp_utc; window = [ts - gap_seconds, ts].")
print("Verification against the lower bound the extractor wrote into `notes`:")
import re
ver_ok = ver_tot = 0
for r in gaprows:
    m = re.search(r"after (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z), at or before (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)", r.get("notes") or "")
    if not m:
        continue
    ver_tot += 1
    start = harness.to_utc(r["timestamp_utc"]) - timedelta(seconds=float(r["gap_seconds"]))
    ok = start == harness.to_utc(m.group(1)) and harness.to_utc(r["timestamp_utc"]) == harness.to_utc(m.group(2))
    ver_ok += ok
    print(f"  {r['event_id']}: computed start {start:%Y-%m-%dT%H:%M:%SZ} vs notes '{m.group(1)}'  match={ok}")
print(f"  records carrying an explicit bound in notes: {ver_tot}; matches: {ver_ok}")
print()

# ------------------------------------------------------- the >600 s class
print("=== THE > 600 s CLASS (the population H018's CONFIRMS IF and FALSIFIES IF both range over) ===")
over600 = [r for r in gaprows if float(r["gap_seconds"]) > 600]
print(harness.provenance(gaprows, over600, "gap_seconds > 600 (H018's stated threshold, verbatim)"))
print(f"ROW COUNT: {len(over600)}")
print(f"max mobo-local WAIT gap_seconds in events_unified.jsonl = {max(gaps):.1f} s")
print(f"600 - max = {600 - max(gaps):.1f} s of headroom; the > 600 s class is EMPTY.")
print("No reinterpretation of the threshold is applied. The join below is therefore")
print("reported for the top-decile and sub-median classes, which are non-empty.")
print()

# --------------------------------------------------------- class definitions
topdec_ge_p90 = [r for r in gaprows if float(r["gap_seconds"]) >= P90]
k_rank = -(-n // 10)  # ceil(n/10) = 9
topdec_rank = sorted(gaprows, key=lambda r: -float(r["gap_seconds"]))[:k_rank]
submed_strict = [r for r in gaprows if float(r["gap_seconds"]) < MED]
submed_incl = [r for r in gaprows if float(r["gap_seconds"]) <= MED]
print("=== CLASS DEFINITIONS (the median is 0.0 s and p90 is 3.0 s, so both classes are")
print("    reported under two defensible definitions; neither is chosen for the ruler) ===")
print(harness.provenance(gaprows, topdec_ge_p90, f"top decile, THRESHOLD form: gap_seconds >= p90 ({P90:.1f} s)"))
print(harness.provenance(gaprows, topdec_rank, f"top decile, RANK form: the {k_rank} largest gaps (ceil(83/10))"))
print(harness.provenance(gaprows, submed_strict, f"sub-median, STRICT form: gap_seconds < median ({MED:.1f} s)"))
print(harness.provenance(gaprows, submed_incl, f"sub-median, INCLUSIVE form: gap_seconds <= median ({MED:.1f} s)"))
print()

# ----------------------------------------------------------- the pr_number join
checks = harness.load_checks()
by_pr = harness.checks_by_pr(checks)
print(f"pr_checks.jsonl: {len(checks)} PR records, {sum(len(c['check_runs']) for c in checks)} check runs")
print(f"null started_at: {sum(1 for c in checks for cr in c['check_runs'] if cr.get('started_at') is None)}"
      f"  null completed_at: {sum(1 for c in checks for cr in c['check_runs'] if cr.get('completed_at') is None)}")
print()

def join_report(label, group):
    print(f"--- {label}: n={len(group)} ---")
    withpr = [r for r in group if r.get("pr_number") is not None]
    print(harness.provenance(group, withpr, f"{label}: pr_number is not null (join key)"))
    prs = sorted({r["pr_number"] for r in withpr})
    print(f"  distinct pr_number: {prs}")
    missing = [p for p in prs if ("mobo", p) not in by_pr]
    print(harness.provenance(withpr, [r for r in withpr if ('mobo', r['pr_number']) in by_pr],
                             f"{label}: (repo='mobo', pr_number) present in pr_checks.jsonl"))
    print(f"  PRs absent from pr_checks.jsonl: {missing or 'none'}")
    print(f"  rows with pr_number NULL (unjoinable): {len(group) - len(withpr)}")
    return withpr

print("=== JOIN 1: WAIT gap -> pr_number -> pr_checks.jsonl ===")
td_pr = join_report("top decile (>= p90 = 3.0 s)", topdec_ge_p90)
tdr_pr = join_report("top decile (rank, 9 largest)", topdec_rank)
sm_pr = join_report("sub-median (strict, < 0.0 s)", submed_strict)
smi_pr = join_report("sub-median (inclusive, <= 0.0 s)", submed_incl)
allpr = join_report("ALL 83 gap rows", gaprows)
print()

# ------------------------------------------------- per-window completion sets
# "required" is NOT a field in pr_checks.jsonl. Two explicit, stated sets are
# reported side by side; neither is asserted to be the repo's real gate list.
GATE6 = {"template-sync", "secrets", "acceptance-criteria", "plan", "checks", "test-the-tests"}
print("=== NOTE ON 'REQUIRED' ===")
print("pr_checks.jsonl carries no required/optional flag on a check run (fields:")
print("name, started_at, completed_at, conclusion). 'required check' is therefore")
print("not readable from the data. Two named sets are reported for every window:")
print("  ALL   = every check run attached to the PR")
print("  GATE6 = {template-sync, secrets, acceptance-criteria, plan, checks, test-the-tests}")
print("          (the six names carrying 183 runs each per postmortem/analysis/triage.md")
print("           l.37-40 — a stated definition, flagged, not a data field)")
print()

def window_report(r):
    ts_end = harness.ts(r)
    g = float(r["gap_seconds"])
    ts_start = ts_end - timedelta(seconds=g)
    pr = r["pr_number"]
    c = by_pr.get(("mobo", pr))
    print(f"\n  EVENT {r['event_id']}  gap={g:.1f}s  pr=#{pr}  "
          f"window [{ts_start:%Y-%m-%dT%H:%M:%SZ} .. {ts_end:%Y-%m-%dT%H:%M:%SZ}]")
    print(f"    subclass={r['event_subclass']}  source_ref={r['source_ref']}")
    if c is None:
        print("    NO pr_checks record for this PR")
        return
    runs = c["check_runs"]
    for setname, sel in (("ALL", runs), ("GATE6", [x for x in runs if x["name"] in GATE6])):
        started_in = [x for x in sel if ts_start <= harness.to_utc(x["started_at"]) <= ts_end]
        compl_in = [x for x in sel if ts_start <= harness.to_utc(x["completed_at"]) <= ts_end]
        overlap = [x for x in sel if harness.to_utc(x["started_at"]) <= ts_end
                   and harness.to_utc(x["completed_at"]) >= ts_start]
        started_no_compl = [x for x in started_in if x not in compl_in]
        names_all = sorted({x["name"] for x in sel})
        names_compl = sorted({x["name"] for x in compl_in})
        names_no_compl = [nm for nm in names_all if nm not in names_compl]
        print(f"    [{setname}] runs on PR={len(sel)} names={len(names_all)}")
        print(f"      started_at INSIDE window : {len(started_in)}")
        print(f"      completed_at INSIDE window: {len(compl_in)}")
        print(f"      run interval OVERLAPS window: {len(overlap)}")
        print(f"      started-in-window with NO completion in window: {len(started_no_compl)}")
        print(f"      check NAMES with no completion record inside the window: "
              f"{len(names_no_compl)}/{len(names_all)}"
              + (f" -> {names_no_compl}" if names_no_compl and len(names_no_compl) <= 12 else ""))
        print(f"      -> full completion set inside window? "
              f"{'YES' if names_all and not names_no_compl else 'NO'}")
    firsts = min(harness.to_utc(x["started_at"]) for x in runs)
    lastc = max(harness.to_utc(x["completed_at"]) for x in runs)
    print(f"    PR check-run activity envelope: first started_at {firsts:%Y-%m-%dT%H:%M:%SZ}, "
          f"last completed_at {lastc:%Y-%m-%dT%H:%M:%SZ}")
    d = (firsts - ts_end).total_seconds()
    print(f"    PR's first check start is {d:+.0f} s relative to the window END "
          f"({'first check starts AFTER the window closed' if d > 0 else 'first check starts before/at the window end'})")

print("=== JOIN 2: per-window check start/completion — TOP DECILE (threshold form, >= 3.0 s) ===")
for r in sorted(td_pr, key=lambda r: -float(r["gap_seconds"])):
    window_report(r)
print()

print("=== JOIN 2b: per-window check start/completion — SUB-MEDIAN (inclusive form, <= 0.0 s) ===")
sm_join = sorted(smi_pr, key=lambda r: harness.ts(r))
print(f"rows in this class with a pr_number: {len(sm_join)}")
print("Every gap here is 0.0 s, so the window is a single instant [ts, ts].")
for r in sm_join:
    window_report(r)
print()

print("=== SUMMARY TABLE — completion sets per joined window ===")
print(f"{'event_id':<12} {'gap_s':>7} {'pr':>5} {'class':<12} {'ALL_names':>9} {'ALL_compl_in':>12} {'GATE6_compl_in':>14} {'full_set?':>9}")
def cls(r):
    g = float(r["gap_seconds"])
    if g > 600: return ">600s"
    if g >= P90: return "top-decile"
    if g <= MED: return "sub-median"
    return "middle"
for r in sorted(allpr, key=lambda r: -float(r["gap_seconds"])):
    ts_end = harness.ts(r); g = float(r["gap_seconds"])
    ts_start = ts_end - timedelta(seconds=g)
    c = by_pr.get(("mobo", r["pr_number"]))
    runs = c["check_runs"]
    names_all = sorted({x["name"] for x in runs})
    compl_in = {x["name"] for x in runs if ts_start <= harness.to_utc(x["completed_at"]) <= ts_end}
    g6 = {x["name"] for x in runs if x["name"] in GATE6 and ts_start <= harness.to_utc(x["completed_at"]) <= ts_end}
    full = "YES" if names_all and len(compl_in) == len(names_all) else "NO"
    print(f"{r['event_id']:<12} {g:7.1f} {r['pr_number']:>5} {cls(r):<12} {len(names_all):>9} "
          f"{len(compl_in):>12} {len(g6):>14} {full:>9}")
print()

print("=== AGGREGATE OVER THE JOINED ROWS ===")
for label, grp in (("top decile (>= p90)", td_pr), ("top decile (rank 9)", tdr_pr),
                   ("sub-median (inclusive)", smi_pr), ("all joined rows", allpr)):
    nfull = nzero = 0
    for r in grp:
        ts_end = harness.ts(r); ts_start = ts_end - timedelta(seconds=float(r["gap_seconds"]))
        runs = by_pr[("mobo", r["pr_number"])]["check_runs"]
        names_all = {x["name"] for x in runs}
        compl_in = {x["name"] for x in runs if ts_start <= harness.to_utc(x["completed_at"]) <= ts_end}
        nfull += (bool(names_all) and compl_in == names_all)
        nzero += (len(compl_in) == 0)
    print(f"  {label:<24} joined n={len(grp):3d}  windows with FULL completion set={nfull}  "
          f"windows with ZERO completions inside={nzero}")
print()

print("=== UNJOINABLE ROWS (gap_seconds present, pr_number null) ===")
nopr_td = [r for r in topdec_ge_p90 if r.get("pr_number") is None]
print(f"top decile (>= p90) with null pr_number: {len(nopr_td)}")
for r in sorted(nopr_td, key=lambda r: -float(r["gap_seconds"])):
    print(f"  {r['event_id']}  gap={float(r['gap_seconds']):6.1f}s  ts={r['timestamp_utc']}  "
          f"iter={r.get('iteration')}  subclass={r['event_subclass']}  {r['source_ref']}")
print(f"all 83 gap rows with null pr_number: {sum(1 for r in gaprows if r.get('pr_number') is None)}")
print()

print("=== THE AUTHOR'S ONE NAMED INSTANCE (mobo #85, the 2026-08-19 stall) ===")
pr85_wait = [r for r in gaprows if r.get("pr_number") == 85]
print(harness.provenance(gaprows, pr85_wait, "gap rows on pr_number == 85"))
print(f"mobo-local WAIT gap rows on PR #85: {len(pr85_wait)}")
print(f"('mobo', 85) present in pr_checks.jsonl: {('mobo', 85) in by_pr}"
      f"  check runs: {len(by_pr[('mobo',85)]['check_runs']) if ('mobo',85) in by_pr else 0}")
print("distinct pr_number over ALL 83 mobo-local WAIT gap rows: "
      f"{sorted({r['pr_number'] for r in gaprows if r.get('pr_number') is not None})}")
print()

print("=== DATA ANOMALY OBSERVED IN pr_checks.jsonl (reported, not corrected) ===")
bad = [(c["repo"], c["number"], cr["name"], cr["started_at"], cr["completed_at"])
       for c in checks for cr in c["check_runs"]
       if harness.to_utc(cr["completed_at"]) < harness.to_utc(cr["started_at"])]
print(f"check runs with completed_at EARLIER than started_at: {len(bad)} of "
      f"{sum(len(c['check_runs']) for c in checks)}")
for b in bad[:10]:
    print(f"  {b}")
if len(bad) > 10:
    print(f"  ... {len(bad)-10} more")
mobo133 = [b for b in bad if b[0] == 'mobo' and b[1] == 133]
print(f"  of which on mobo #133 (the only PR in the top-decile join): {len(mobo133)}")
print()

print("=== PROVENANCE (harness.dump_provenance) ===")
print(harness.dump_provenance())
```

---

## 2. Raw output, verbatim

```text
HARNESS_VERSION = 1.0.1-frozen-20260826
EVENTS_PATH     = /home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/reconciled/events_unified.jsonl
CHECKS_PATH     = /home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/api/pr_checks.jsonl

provenance: in=1650 out=616 dropped=1034 (repo == 'mobo')
provenance: in=616 out=287 dropped=329 (lane == 'local')
provenance: in=287 out=200 dropped=87 (evidence_tier == 'recorded')
provenance: in=200 out=101 dropped=99 (phase == 'WAIT')
provenance: in=101 out=83 dropped=18 (gap_seconds is not null (Q06 population, n=83))

carried from Q06: n=83  median=0.0 s  p90=3.0 s  max=554.0 s  sum=1864.0 s

=== GAP WINDOW SEMANTICS (verified, not assumed) ===
gap_seconds is the elapsed interval ENDING at timestamp_utc; window = [ts - gap_seconds, ts].
Verification against the lower bound the extractor wrote into `notes`:
  local-0257: computed start 2026-08-20T13:19:47Z vs notes '2026-08-20T13:19:47Z'  match=True
  local-0264: computed start 2026-08-20T13:26:35Z vs notes '2026-08-20T13:26:35Z'  match=True
  local-0272: computed start 2026-08-20T13:35:00Z vs notes '2026-08-20T13:35:00Z'  match=True
  local-0279: computed start 2026-08-20T13:44:17Z vs notes '2026-08-20T13:44:17Z'  match=True
  records carrying an explicit bound in notes: 4; matches: 4

=== THE > 600 s CLASS (the population H018's CONFIRMS IF and FALSIFIES IF both range over) ===
provenance: in=83 out=0 dropped=83 (gap_seconds > 600 (H018's stated threshold, verbatim))
ROW COUNT: 0
max mobo-local WAIT gap_seconds in events_unified.jsonl = 554.0 s
600 - max = 46.0 s of headroom; the > 600 s class is EMPTY.
No reinterpretation of the threshold is applied. The join below is therefore
reported for the top-decile and sub-median classes, which are non-empty.

=== CLASS DEFINITIONS (the median is 0.0 s and p90 is 3.0 s, so both classes are
    reported under two defensible definitions; neither is chosen for the ruler) ===
provenance: in=83 out=14 dropped=69 (top decile, THRESHOLD form: gap_seconds >= p90 (3.0 s))
provenance: in=83 out=9 dropped=74 (top decile, RANK form: the 9 largest gaps (ceil(83/10)))
provenance: in=83 out=0 dropped=83 (sub-median, STRICT form: gap_seconds < median (0.0 s))
provenance: in=83 out=42 dropped=41 (sub-median, INCLUSIVE form: gap_seconds <= median (0.0 s))

pr_checks.jsonl: 91 PR records, 1994 check runs
null started_at: 0  null completed_at: 0

=== JOIN 1: WAIT gap -> pr_number -> pr_checks.jsonl ===
--- top decile (>= p90 = 3.0 s): n=14 ---
provenance: in=14 out=5 dropped=9 (top decile (>= p90 = 3.0 s): pr_number is not null (join key))
  distinct pr_number: [133]
provenance: in=5 out=5 dropped=0 (top decile (>= p90 = 3.0 s): (repo='mobo', pr_number) present in pr_checks.jsonl)
  PRs absent from pr_checks.jsonl: none
  rows with pr_number NULL (unjoinable): 9
--- top decile (rank, 9 largest): n=9 ---
provenance: in=9 out=5 dropped=4 (top decile (rank, 9 largest): pr_number is not null (join key))
  distinct pr_number: [133]
provenance: in=5 out=5 dropped=0 (top decile (rank, 9 largest): (repo='mobo', pr_number) present in pr_checks.jsonl)
  PRs absent from pr_checks.jsonl: none
  rows with pr_number NULL (unjoinable): 4
--- sub-median (strict, < 0.0 s): n=0 ---
provenance: in=0 out=0 dropped=0 (sub-median (strict, < 0.0 s): pr_number is not null (join key))
  distinct pr_number: []
provenance: in=0 out=0 dropped=0 (sub-median (strict, < 0.0 s): (repo='mobo', pr_number) present in pr_checks.jsonl)
  PRs absent from pr_checks.jsonl: none
  rows with pr_number NULL (unjoinable): 0
--- sub-median (inclusive, <= 0.0 s): n=42 ---
provenance: in=42 out=22 dropped=20 (sub-median (inclusive, <= 0.0 s): pr_number is not null (join key))
  distinct pr_number: [101, 102, 103, 109, 111, 114, 116, 121, 122, 123, 124, 125, 126, 128, 129, 131, 132, 133, 135]
provenance: in=22 out=22 dropped=0 (sub-median (inclusive, <= 0.0 s): (repo='mobo', pr_number) present in pr_checks.jsonl)
  PRs absent from pr_checks.jsonl: none
  rows with pr_number NULL (unjoinable): 20
--- ALL 83 gap rows: n=83 ---
provenance: in=83 out=32 dropped=51 (ALL 83 gap rows: pr_number is not null (join key))
  distinct pr_number: [101, 102, 103, 109, 111, 114, 116, 121, 122, 123, 124, 125, 126, 128, 129, 131, 132, 133, 135]
provenance: in=32 out=32 dropped=0 (ALL 83 gap rows: (repo='mobo', pr_number) present in pr_checks.jsonl)
  PRs absent from pr_checks.jsonl: none
  rows with pr_number NULL (unjoinable): 51

=== NOTE ON 'REQUIRED' ===
pr_checks.jsonl carries no required/optional flag on a check run (fields:
name, started_at, completed_at, conclusion). 'required check' is therefore
not readable from the data. Two named sets are reported for every window:
  ALL   = every check run attached to the PR
  GATE6 = {template-sync, secrets, acceptance-criteria, plan, checks, test-the-tests}
          (the six names carrying 183 runs each per postmortem/analysis/triage.md
           l.37-40 — a stated definition, flagged, not a data field)

=== JOIN 2: per-window check start/completion — TOP DECILE (threshold form, >= 3.0 s) ===

  EVENT local-0272  gap=554.0s  pr=#133  window [2026-08-20T13:35:00Z .. 2026-08-20T13:44:14Z]
    subclass=worker_result  source_ref=run/local:docs/runs/20260820T112543Z/run.md:187-229
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 0
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 12/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'delete-merged-branch', 'open-pr', 'plan', 'review', 'secrets', 'sweep-merged-branches', 'template-sync', 'test-the-tests', 'update-open-prs']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 0
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T13:51:21Z, last completed_at 2026-08-20T15:22:31Z
    PR's first check start is +427 s relative to the window END (first check starts AFTER the window closed)

  EVENT local-0264  gap=502.0s  pr=#133  window [2026-08-20T13:26:35Z .. 2026-08-20T13:34:57Z]
    subclass=worker_result  source_ref=run/local:docs/runs/20260820T112543Z/run.md:159-179
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 0
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 12/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'delete-merged-branch', 'open-pr', 'plan', 'review', 'secrets', 'sweep-merged-branches', 'template-sync', 'test-the-tests', 'update-open-prs']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 0
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T13:51:21Z, last completed_at 2026-08-20T15:22:31Z
    PR's first check start is +984 s relative to the window END (first check starts AFTER the window closed)

  EVENT local-0257  gap=405.0s  pr=#133  window [2026-08-20T13:19:47Z .. 2026-08-20T13:26:32Z]
    subclass=worker_result  source_ref=run/local:docs/runs/20260820T112543Z/run.md:109-152
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 0
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 12/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'delete-merged-branch', 'open-pr', 'plan', 'review', 'secrets', 'sweep-merged-branches', 'template-sync', 'test-the-tests', 'update-open-prs']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 0
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T13:51:21Z, last completed_at 2026-08-20T15:22:31Z
    PR's first check start is +1489 s relative to the window END (first check starts AFTER the window closed)

  EVENT local-0279  gap=309.0s  pr=#133  window [2026-08-20T13:44:17Z .. 2026-08-20T13:49:26Z]
    subclass=worker_result  source_ref=run/local:docs/runs/20260820T112543Z/run.md:236-277
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 0
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 12/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'delete-merged-branch', 'open-pr', 'plan', 'review', 'secrets', 'sweep-merged-branches', 'template-sync', 'test-the-tests', 'update-open-prs']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 0
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T13:51:21Z, last completed_at 2026-08-20T15:22:31Z
    PR's first check start is +115 s relative to the window END (first check starts AFTER the window closed)

  EVENT local-0255  gap=33.0s  pr=#133  window [2026-08-20T13:19:14Z .. 2026-08-20T13:19:47Z]
    subclass=check_failed  source_ref=run/local:docs/runs/20260820T112543Z/run.md:107
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 0
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 12/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'delete-merged-branch', 'open-pr', 'plan', 'review', 'secrets', 'sweep-merged-branches', 'template-sync', 'test-the-tests', 'update-open-prs']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 0
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T13:51:21Z, last completed_at 2026-08-20T15:22:31Z
    PR's first check start is +1894 s relative to the window END (first check starts AFTER the window closed)

=== JOIN 2b: per-window check start/completion — SUB-MEDIAN (inclusive form, <= 0.0 s) ===
rows in this class with a pr_number: 22
Every gap here is 0.0 s, so the window is a single instant [ts, ts].

  EVENT local-0014  gap=0.0s  pr=#101  window [2026-08-20T09:01:52Z .. 2026-08-20T09:01:52Z]
    subclass=other  source_ref=run/local:docs/runs/20260820T085531Z/run.md:11
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 2
      completed_at INSIDE window: 3
      run interval OVERLAPS window: 3
      started-in-window with NO completion in window: 2
      check NAMES with no completion record inside the window: 9/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'open-pr', 'plan', 'review', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 1
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 2
      started-in-window with NO completion in window: 1
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T09:01:49Z, last completed_at 2026-08-20T09:03:48Z
    PR's first check start is -3 s relative to the window END (first check starts before/at the window end)

  EVENT local-0025  gap=0.0s  pr=#102  window [2026-08-20T09:07:47Z .. 2026-08-20T09:07:47Z]
    subclass=other  source_ref=run/local:docs/runs/20260820T085531Z/run.md:17
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 3
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 3
      started-in-window with NO completion in window: 3
      check NAMES with no completion record inside the window: 12/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'delete-merged-branch', 'open-pr', 'plan', 'review', 'secrets', 'sweep-merged-branches', 'template-sync', 'test-the-tests', 'update-open-prs']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 2
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 2
      started-in-window with NO completion in window: 2
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T09:07:44Z, last completed_at 2026-08-20T09:09:07Z
    PR's first check start is -3 s relative to the window END (first check starts before/at the window end)

  EVENT local-0035  gap=0.0s  pr=#103  window [2026-08-20T09:16:22Z .. 2026-08-20T09:16:22Z]
    subclass=other  source_ref=run/local:docs/runs/20260820T085531Z/run.md:23
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 3
      completed_at INSIDE window: 3
      run interval OVERLAPS window: 3
      started-in-window with NO completion in window: 2
      check NAMES with no completion record inside the window: 9/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'open-pr', 'plan', 'review', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 1
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 1
      started-in-window with NO completion in window: 1
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T09:16:20Z, last completed_at 2026-08-20T09:18:16Z
    PR's first check start is -2 s relative to the window END (first check starts before/at the window end)

  EVENT local-0066  gap=0.0s  pr=#109  window [2026-08-20T10:37:31Z .. 2026-08-20T10:37:31Z]
    subclass=other  source_ref=run/local:docs/runs/20260820T102917Z/run.md:15
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 3
      completed_at INSIDE window: 3
      run interval OVERLAPS window: 5
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 9/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'open-pr', 'plan', 'review', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 1
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T10:37:27Z, last completed_at 2026-08-20T10:39:46Z
    PR's first check start is -4 s relative to the window END (first check starts before/at the window end)

  EVENT local-0080  gap=0.0s  pr=#111  window [2026-08-20T10:45:28Z .. 2026-08-20T10:45:28Z]
    subclass=other  source_ref=run/local:docs/runs/20260820T102917Z/run.md:25
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 2
      completed_at INSIDE window: 3
      run interval OVERLAPS window: 5
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 9/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'open-pr', 'plan', 'review', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 2
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T10:45:24Z, last completed_at 2026-08-20T10:47:34Z
    PR's first check start is -4 s relative to the window END (first check starts before/at the window end)

  EVENT local-0092  gap=0.0s  pr=#114  window [2026-08-20T10:59:01Z .. 2026-08-20T10:59:01Z]
    subclass=other  source_ref=run/local:docs/runs/20260820T102917Z/run.md:33
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 1
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 2
      started-in-window with NO completion in window: 1
      check NAMES with no completion record inside the window: 12/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'delete-merged-branch', 'open-pr', 'plan', 'review', 'secrets', 'sweep-merged-branches', 'template-sync', 'test-the-tests', 'update-open-prs']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 1
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 2
      started-in-window with NO completion in window: 1
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T10:58:58Z, last completed_at 2026-08-20T11:01:54Z
    PR's first check start is -3 s relative to the window END (first check starts before/at the window end)

  EVENT local-0103  gap=0.0s  pr=#116  window [2026-08-20T11:07:05Z .. 2026-08-20T11:07:05Z]
    subclass=other  source_ref=run/local:docs/runs/20260820T102917Z/run.md:41
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 3
      completed_at INSIDE window: 3
      run interval OVERLAPS window: 6
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 9/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'open-pr', 'plan', 'review', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 2
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T11:07:01Z, last completed_at 2026-08-20T11:08:36Z
    PR's first check start is -4 s relative to the window END (first check starts before/at the window end)

  EVENT local-0123  gap=0.0s  pr=#121  window [2026-08-20T11:36:08Z .. 2026-08-20T11:36:08Z]
    subclass=other  source_ref=run/local:docs/runs/20260820T112543Z/run.md:15
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 1
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 3
      started-in-window with NO completion in window: 1
      check NAMES with no completion record inside the window: 12/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'delete-merged-branch', 'open-pr', 'plan', 'review', 'secrets', 'sweep-merged-branches', 'template-sync', 'test-the-tests', 'update-open-prs']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 2
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T11:36:05Z, last completed_at 2026-08-20T11:39:04Z
    PR's first check start is -3 s relative to the window END (first check starts before/at the window end)

  EVENT local-0137  gap=0.0s  pr=#122  window [2026-08-20T11:50:32Z .. 2026-08-20T11:50:32Z]
    subclass=other  source_ref=run/local:docs/runs/20260820T112543Z/run.md:25
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 3
      completed_at INSIDE window: 3
      run interval OVERLAPS window: 6
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 9/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'open-pr', 'plan', 'review', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 2
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T11:50:29Z, last completed_at 2026-08-20T11:52:34Z
    PR's first check start is -3 s relative to the window END (first check starts before/at the window end)

  EVENT local-0151  gap=0.0s  pr=#123  window [2026-08-20T12:04:22Z .. 2026-08-20T12:04:22Z]
    subclass=other  source_ref=run/local:docs/runs/20260820T112543Z/run.md:35
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 4
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 3
      started-in-window with NO completion in window: 4
      check NAMES with no completion record inside the window: 12/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'delete-merged-branch', 'open-pr', 'plan', 'review', 'secrets', 'sweep-merged-branches', 'template-sync', 'test-the-tests', 'update-open-prs']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 1
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 2
      started-in-window with NO completion in window: 1
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T12:04:19Z, last completed_at 2026-08-20T12:07:15Z
    PR's first check start is -3 s relative to the window END (first check starts before/at the window end)

  EVENT local-0163  gap=0.0s  pr=#124  window [2026-08-20T12:10:09Z .. 2026-08-20T12:10:09Z]
    subclass=other  source_ref=run/local:docs/runs/20260820T112543Z/run.md:43
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 3
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 12/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'delete-merged-branch', 'open-pr', 'plan', 'review', 'secrets', 'sweep-merged-branches', 'template-sync', 'test-the-tests', 'update-open-prs']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 2
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T12:10:05Z, last completed_at 2026-08-20T12:11:34Z
    PR's first check start is -4 s relative to the window END (first check starts before/at the window end)

  EVENT local-0175  gap=0.0s  pr=#125  window [2026-08-20T12:20:49Z .. 2026-08-20T12:20:49Z]
    subclass=other  source_ref=run/local:docs/runs/20260820T112543Z/run.md:51
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 3
      completed_at INSIDE window: 3
      run interval OVERLAPS window: 3
      started-in-window with NO completion in window: 3
      check NAMES with no completion record inside the window: 9/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'open-pr', 'plan', 'review', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 2
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 2
      started-in-window with NO completion in window: 2
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T12:20:46Z, last completed_at 2026-08-20T12:23:07Z
    PR's first check start is -3 s relative to the window END (first check starts before/at the window end)

  EVENT local-0187  gap=0.0s  pr=#126  window [2026-08-20T12:40:11Z .. 2026-08-20T12:40:11Z]
    subclass=other  source_ref=run/local:docs/runs/20260820T112543Z/run.md:59
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 3
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 12/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'delete-merged-branch', 'open-pr', 'plan', 'review', 'secrets', 'sweep-merged-branches', 'template-sync', 'test-the-tests', 'update-open-prs']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 2
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T12:40:08Z, last completed_at 2026-08-20T12:42:31Z
    PR's first check start is -3 s relative to the window END (first check starts before/at the window end)

  EVENT local-0199  gap=0.0s  pr=#128  window [2026-08-20T12:48:34Z .. 2026-08-20T12:48:34Z]
    subclass=other  source_ref=run/local:docs/runs/20260820T112543Z/run.md:67
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 4
      completed_at INSIDE window: 3
      run interval OVERLAPS window: 6
      started-in-window with NO completion in window: 1
      check NAMES with no completion record inside the window: 9/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'open-pr', 'plan', 'review', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 2
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T12:48:31Z, last completed_at 2026-08-20T12:50:00Z
    PR's first check start is -3 s relative to the window END (first check starts before/at the window end)

  EVENT local-0213  gap=0.0s  pr=#129  window [2026-08-20T12:53:29Z .. 2026-08-20T12:53:29Z]
    subclass=other  source_ref=run/local:docs/runs/20260820T112543Z/run.md:77
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 3
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 3
      started-in-window with NO completion in window: 3
      check NAMES with no completion record inside the window: 12/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'delete-merged-branch', 'open-pr', 'plan', 'review', 'secrets', 'sweep-merged-branches', 'template-sync', 'test-the-tests', 'update-open-prs']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 2
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T12:53:25Z, last completed_at 2026-08-20T12:55:22Z
    PR's first check start is -4 s relative to the window END (first check starts before/at the window end)

  EVENT local-0226  gap=0.0s  pr=#132  window [2026-08-20T13:01:07Z .. 2026-08-20T13:01:07Z]
    subclass=other  source_ref=run/local:docs/runs/20260820T112543Z/run.md:85
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 0
      completed_at INSIDE window: 3
      run interval OVERLAPS window: 3
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 9/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'open-pr', 'plan', 'review', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 2
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T13:01:03Z, last completed_at 2026-08-20T13:02:48Z
    PR's first check start is -4 s relative to the window END (first check starts before/at the window end)

  EVENT local-0233  gap=0.0s  pr=#131  window [2026-08-20T13:03:14Z .. 2026-08-20T13:03:14Z]
    subclass=other  source_ref=run/local:docs/runs/20260820T112543Z/run.md:90
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 1
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 12/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'delete-merged-branch', 'open-pr', 'plan', 'review', 'secrets', 'sweep-merged-branches', 'template-sync', 'test-the-tests', 'update-open-prs']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 0
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T13:02:48Z, last completed_at 2026-08-20T13:05:33Z
    PR's first check start is -26 s relative to the window END (first check starts before/at the window end)

  EVENT local-0247  gap=0.0s  pr=#135  window [2026-08-20T13:17:07Z .. 2026-08-20T13:17:07Z]
    subclass=other  source_ref=run/local:docs/runs/20260820T112543Z/run.md:101
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 3
      completed_at INSIDE window: 3
      run interval OVERLAPS window: 3
      started-in-window with NO completion in window: 3
      check NAMES with no completion record inside the window: 9/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'open-pr', 'plan', 'review', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 2
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 2
      started-in-window with NO completion in window: 2
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T13:17:04Z, last completed_at 2026-08-20T13:19:07Z
    PR's first check start is -3 s relative to the window END (first check starts before/at the window end)

  EVENT local-0254  gap=0.0s  pr=#133  window [2026-08-20T13:19:14Z .. 2026-08-20T13:19:14Z]
    subclass=other  source_ref=run/local:docs/runs/20260820T112543Z/run.md:106
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 0
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 12/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'delete-merged-branch', 'open-pr', 'plan', 'review', 'secrets', 'sweep-merged-branches', 'template-sync', 'test-the-tests', 'update-open-prs']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 0
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T13:51:21Z, last completed_at 2026-08-20T15:22:31Z
    PR's first check start is +1927 s relative to the window END (first check starts AFTER the window closed)

  EVENT local-0269  gap=0.0s  pr=#133  window [2026-08-20T13:34:59Z .. 2026-08-20T13:34:59Z]
    subclass=other  source_ref=run/local:docs/runs/20260820T112543Z/run.md:184
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 0
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 12/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'delete-merged-branch', 'open-pr', 'plan', 'review', 'secrets', 'sweep-merged-branches', 'template-sync', 'test-the-tests', 'update-open-prs']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 0
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T13:51:21Z, last completed_at 2026-08-20T15:22:31Z
    PR's first check start is +982 s relative to the window END (first check starts AFTER the window closed)

  EVENT local-0276  gap=0.0s  pr=#133  window [2026-08-20T13:44:16Z .. 2026-08-20T13:44:16Z]
    subclass=other  source_ref=run/local:docs/runs/20260820T112543Z/run.md:233
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 0
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 12/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'delete-merged-branch', 'open-pr', 'plan', 'review', 'secrets', 'sweep-merged-branches', 'template-sync', 'test-the-tests', 'update-open-prs']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 0
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T13:51:21Z, last completed_at 2026-08-20T15:22:31Z
    PR's first check start is +425 s relative to the window END (first check starts AFTER the window closed)

  EVENT local-0283  gap=0.0s  pr=#133  window [2026-08-20T13:49:28Z .. 2026-08-20T13:49:28Z]
    subclass=other  source_ref=run/local:docs/runs/20260820T112543Z/run.md:281
    [ALL] runs on PR=22 names=12
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 0
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 12/12 -> ['acceptance-criteria', 'arm-auto-merge', 'checks', 'delete-merged-branch', 'open-pr', 'plan', 'review', 'secrets', 'sweep-merged-branches', 'template-sync', 'test-the-tests', 'update-open-prs']
      -> full completion set inside window? NO
    [GATE6] runs on PR=12 names=6
      started_at INSIDE window : 0
      completed_at INSIDE window: 0
      run interval OVERLAPS window: 0
      started-in-window with NO completion in window: 0
      check NAMES with no completion record inside the window: 6/6 -> ['acceptance-criteria', 'checks', 'plan', 'secrets', 'template-sync', 'test-the-tests']
      -> full completion set inside window? NO
    PR check-run activity envelope: first started_at 2026-08-20T13:51:21Z, last completed_at 2026-08-20T15:22:31Z
    PR's first check start is +113 s relative to the window END (first check starts AFTER the window closed)

=== SUMMARY TABLE — completion sets per joined window ===
event_id       gap_s    pr class        ALL_names ALL_compl_in GATE6_compl_in full_set?
local-0272     554.0   133 top-decile          12            0              0        NO
local-0264     502.0   133 top-decile          12            0              0        NO
local-0257     405.0   133 top-decile          12            0              0        NO
local-0279     309.0   133 top-decile          12            0              0        NO
local-0255      33.0   133 top-decile          12            0              0        NO
local-0284       2.0   133 middle              12            0              0        NO
local-0261       1.0   133 middle              12            0              0        NO
local-0262       1.0   133 middle              12            0              0        NO
local-0270       1.0   133 middle              12            0              0        NO
local-0277       1.0   133 middle              12            0              0        NO
local-0014       0.0   101 sub-median          12            3              0        NO
local-0025       0.0   102 sub-median          12            0              0        NO
local-0035       0.0   103 sub-median          12            3              0        NO
local-0066       0.0   109 sub-median          12            3              0        NO
local-0080       0.0   111 sub-median          12            3              0        NO
local-0092       0.0   114 sub-median          12            0              0        NO
local-0103       0.0   116 sub-median          12            3              0        NO
local-0123       0.0   121 sub-median          12            0              0        NO
local-0137       0.0   122 sub-median          12            3              0        NO
local-0151       0.0   123 sub-median          12            0              0        NO
local-0163       0.0   124 sub-median          12            0              0        NO
local-0175       0.0   125 sub-median          12            3              0        NO
local-0187       0.0   126 sub-median          12            0              0        NO
local-0199       0.0   128 sub-median          12            3              0        NO
local-0213       0.0   129 sub-median          12            0              0        NO
local-0226       0.0   132 sub-median          12            3              0        NO
local-0233       0.0   131 sub-median          12            0              0        NO
local-0247       0.0   135 sub-median          12            3              0        NO
local-0254       0.0   133 sub-median          12            0              0        NO
local-0269       0.0   133 sub-median          12            0              0        NO
local-0276       0.0   133 sub-median          12            0              0        NO
local-0283       0.0   133 sub-median          12            0              0        NO

=== AGGREGATE OVER THE JOINED ROWS ===
  top decile (>= p90)      joined n=  5  windows with FULL completion set=0  windows with ZERO completions inside=5
  top decile (rank 9)      joined n=  5  windows with FULL completion set=0  windows with ZERO completions inside=5
  sub-median (inclusive)   joined n= 22  windows with FULL completion set=0  windows with ZERO completions inside=12
  all joined rows          joined n= 32  windows with FULL completion set=0  windows with ZERO completions inside=22

=== UNJOINABLE ROWS (gap_seconds present, pr_number null) ===
top decile (>= p90) with null pr_number: 9
  local-0069  gap=   3.0s  ts=2026-08-20T10:40:07Z  iter=2  subclass=other  run/local:docs/runs/20260820T102917Z/run.md:17
  local-0083  gap=   3.0s  ts=2026-08-20T10:48:04Z  iter=4  subclass=other  run/local:docs/runs/20260820T102917Z/run.md:27
  local-0095  gap=   3.0s  ts=2026-08-20T11:02:09Z  iter=6  subclass=other  run/local:docs/runs/20260820T102917Z/run.md:35
  local-0126  gap=   3.0s  ts=2026-08-20T11:39:15Z  iter=2  subclass=other  run/local:docs/runs/20260820T112543Z/run.md:17
  local-0140  gap=   3.0s  ts=2026-08-20T11:53:08Z  iter=4  subclass=other  run/local:docs/runs/20260820T112543Z/run.md:27
  local-0166  gap=   3.0s  ts=2026-08-20T12:11:44Z  iter=8  subclass=other  run/local:docs/runs/20260820T112543Z/run.md:45
  local-0190  gap=   3.0s  ts=2026-08-20T12:42:48Z  iter=12  subclass=other  run/local:docs/runs/20260820T112543Z/run.md:61
  local-0202  gap=   3.0s  ts=2026-08-20T12:50:09Z  iter=14  subclass=other  run/local:docs/runs/20260820T112543Z/run.md:69
  local-0216  gap=   3.0s  ts=2026-08-20T12:55:35Z  iter=16  subclass=other  run/local:docs/runs/20260820T112543Z/run.md:79
all 83 gap rows with null pr_number: 51

=== THE AUTHOR'S ONE NAMED INSTANCE (mobo #85, the 2026-08-19 stall) ===
provenance: in=83 out=0 dropped=83 (gap rows on pr_number == 85)
mobo-local WAIT gap rows on PR #85: 0
('mobo', 85) present in pr_checks.jsonl: True  check runs: 21
distinct pr_number over ALL 83 mobo-local WAIT gap rows: [101, 102, 103, 109, 111, 114, 116, 121, 122, 123, 124, 125, 126, 128, 129, 131, 132, 133, 135]

=== DATA ANOMALY OBSERVED IN pr_checks.jsonl (reported, not corrected) ===
check runs with completed_at EARLIER than started_at: 475 of 1994
  ('mobo', 67, 'template-sync', '2026-08-18T21:35:37Z', '2026-08-18T21:35:28Z')
  ('mobo', 67, 'plan', '2026-08-18T21:35:29Z', '2026-08-18T21:35:28Z')
  ('mobo', 67, 'acceptance-criteria', '2026-08-18T21:35:29Z', '2026-08-18T21:35:28Z')
  ('mobo', 67, 'test-the-tests', '2026-08-18T21:35:29Z', '2026-08-18T21:35:28Z')
  ('mobo', 85, 'arm-auto-merge', '2026-08-19T05:07:07Z', '2026-08-19T05:06:59Z')
  ('mobo', 85, 'delete-merged-branch', '2026-08-19T00:24:44Z', '2026-08-19T00:24:43Z')
  ('mobo', 85, 'sweep-merged-branches', '2026-08-19T00:24:44Z', '2026-08-19T00:24:43Z')
  ('mobo', 85, 'update-open-prs', '2026-08-19T00:24:44Z', '2026-08-19T00:24:43Z')
  ('mobo', 85, 'template-sync', '2026-08-19T00:24:41Z', '2026-08-19T00:24:40Z')
  ('mobo', 85, 'acceptance-criteria', '2026-08-19T00:24:41Z', '2026-08-19T00:24:40Z')
  ... 465 more
  of which on mobo #133 (the only PR in the top-decile join): 8

=== PROVENANCE (harness.dump_provenance) ===
provenance: in=1650 out=616 dropped=1034 (repo == 'mobo')
provenance: in=616 out=287 dropped=329 (lane == 'local')
provenance: in=287 out=200 dropped=87 (evidence_tier == 'recorded')
provenance: in=200 out=101 dropped=99 (phase == 'WAIT')
provenance: in=101 out=83 dropped=18 (gap_seconds is not null (Q06 population, n=83))
provenance: in=83 out=0 dropped=83 (gap_seconds > 600 (H018's stated threshold, verbatim))
provenance: in=83 out=14 dropped=69 (top decile, THRESHOLD form: gap_seconds >= p90 (3.0 s))
provenance: in=83 out=9 dropped=74 (top decile, RANK form: the 9 largest gaps (ceil(83/10)))
provenance: in=83 out=0 dropped=83 (sub-median, STRICT form: gap_seconds < median (0.0 s))
provenance: in=83 out=42 dropped=41 (sub-median, INCLUSIVE form: gap_seconds <= median (0.0 s))
provenance: in=14 out=5 dropped=9 (top decile (>= p90 = 3.0 s): pr_number is not null (join key))
provenance: in=5 out=5 dropped=0 (top decile (>= p90 = 3.0 s): (repo='mobo', pr_number) present in pr_checks.jsonl)
provenance: in=9 out=5 dropped=4 (top decile (rank, 9 largest): pr_number is not null (join key))
provenance: in=5 out=5 dropped=0 (top decile (rank, 9 largest): (repo='mobo', pr_number) present in pr_checks.jsonl)
provenance: in=0 out=0 dropped=0 (sub-median (strict, < 0.0 s): pr_number is not null (join key))
provenance: in=0 out=0 dropped=0 (sub-median (strict, < 0.0 s): (repo='mobo', pr_number) present in pr_checks.jsonl)
provenance: in=42 out=22 dropped=20 (sub-median (inclusive, <= 0.0 s): pr_number is not null (join key))
provenance: in=22 out=22 dropped=0 (sub-median (inclusive, <= 0.0 s): (repo='mobo', pr_number) present in pr_checks.jsonl)
provenance: in=83 out=32 dropped=51 (ALL 83 gap rows: pr_number is not null (join key))
provenance: in=32 out=32 dropped=0 (ALL 83 gap rows: (repo='mobo', pr_number) present in pr_checks.jsonl)
provenance: in=83 out=0 dropped=83 (gap rows on pr_number == 85)
```

---

## 3. Provenance lines (`harness.dump_provenance()`)

```text
provenance: in=1650 out=616 dropped=1034 (repo == 'mobo')
provenance: in=616 out=287 dropped=329 (lane == 'local')
provenance: in=287 out=200 dropped=87 (evidence_tier == 'recorded')
provenance: in=200 out=101 dropped=99 (phase == 'WAIT')
provenance: in=101 out=83 dropped=18 (gap_seconds is not null (Q06 population, n=83))
provenance: in=83 out=0 dropped=83 (gap_seconds > 600 (H018's stated threshold, verbatim))
provenance: in=83 out=14 dropped=69 (top decile, THRESHOLD form: gap_seconds >= p90 (3.0 s))
provenance: in=83 out=9 dropped=74 (top decile, RANK form: the 9 largest gaps (ceil(83/10)))
provenance: in=83 out=0 dropped=83 (sub-median, STRICT form: gap_seconds < median (0.0 s))
provenance: in=83 out=42 dropped=41 (sub-median, INCLUSIVE form: gap_seconds <= median (0.0 s))
provenance: in=14 out=5 dropped=9 (top decile (>= p90 = 3.0 s): pr_number is not null (join key))
provenance: in=5 out=5 dropped=0 (top decile (>= p90 = 3.0 s): (repo='mobo', pr_number) present in pr_checks.jsonl)
provenance: in=9 out=5 dropped=4 (top decile (rank, 9 largest): pr_number is not null (join key))
provenance: in=5 out=5 dropped=0 (top decile (rank, 9 largest): (repo='mobo', pr_number) present in pr_checks.jsonl)
provenance: in=0 out=0 dropped=0 (sub-median (strict, < 0.0 s): pr_number is not null (join key))
provenance: in=0 out=0 dropped=0 (sub-median (strict, < 0.0 s): (repo='mobo', pr_number) present in pr_checks.jsonl)
provenance: in=42 out=22 dropped=20 (sub-median (inclusive, <= 0.0 s): pr_number is not null (join key))
provenance: in=22 out=22 dropped=0 (sub-median (inclusive, <= 0.0 s): (repo='mobo', pr_number) present in pr_checks.jsonl)
provenance: in=83 out=32 dropped=51 (ALL 83 gap rows: pr_number is not null (join key))
provenance: in=32 out=32 dropped=0 (ALL 83 gap rows: (repo='mobo', pr_number) present in pr_checks.jsonl)
provenance: in=83 out=0 dropped=83 (gap rows on pr_number == 85)
```

---

## 4. Headline numbers

### 4a. Gap-window semantics — verified, not assumed

`gap_seconds` is the interval **ending** at `timestamp_utc`; the gap window is
`[ts - gap_seconds, ts]`. Verified against the explicit bounds the mobo
extractor wrote into `notes` on the four records that carry one: **4 of 4
match**, to the second.

### 4b. Class definitions

The median is 0.0 s and p90 is 3.0 s (Q06), so both classes are degenerate at
their boundary. Two defensible definitions of each are reported; **neither is
selected for the ruler.**

| class | definition | n | n with `pr_number` | joined to `pr_checks.jsonl` |
| --- | --- | ---: | ---: | ---: |
| `> 600 s` | `gap_seconds > 600` (H018 verbatim) | **0** | 0 | 0 |
| top decile, threshold form | `gap_seconds >= p90 = 3.0 s` | 14 | 5 | 5 |
| top decile, rank form | the 9 largest (ceil 83/10) | 9 | 5 | 5 |
| sub-median, strict form | `gap_seconds < median = 0.0 s` | **0** | 0 | 0 |
| sub-median, inclusive form | `gap_seconds <= median = 0.0 s` | 42 | 22 | 22 |
| all gap rows | `gap_seconds is not null` | 83 | 32 | 32 |

Every joined `pr_number` resolves: **0 PRs absent from `pr_checks.jsonl`**, and
**0 null `started_at` / 0 null `completed_at`** across all 1994 check runs.

### 4c. "Required check" is not a field in the data

`pr_checks.jsonl` check runs carry `name`, `started_at`, `completed_at`,
`conclusion` — **no required/optional flag**. So H018's "required check" cannot
be read off the data. Two explicitly named sets are reported side by side for
every window; both are stated definitions, flagged, not data fields:

- **ALL** — every check run attached to the PR (12 distinct names on each PR in
  the join, 21–22 runs per PR).
- **GATE6** — `{template-sync, secrets, acceptance-criteria, plan, checks,
  test-the-tests}`, the six names carrying 183 runs each per `triage.md`
  l.37–40.

### 4d. Completion sets per joined window

| event_id | gap_s | pr | class | ALL names | ALL completions in window | GATE6 completions in window | full set? |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- |
| `local-0272` | 554.0 | 133 | top-decile | 12 | 0 | 0 | NO |
| `local-0264` | 502.0 | 133 | top-decile | 12 | 0 | 0 | NO |
| `local-0257` | 405.0 | 133 | top-decile | 12 | 0 | 0 | NO |
| `local-0279` | 309.0 | 133 | top-decile | 12 | 0 | 0 | NO |
| `local-0255` | 33.0 | 133 | top-decile | 12 | 0 | 0 | NO |
| `local-0284` | 2.0 | 133 | middle | 12 | 0 | 0 | NO |
| `local-0261` | 1.0 | 133 | middle | 12 | 0 | 0 | NO |
| `local-0262` | 1.0 | 133 | middle | 12 | 0 | 0 | NO |
| `local-0270` | 1.0 | 133 | middle | 12 | 0 | 0 | NO |
| `local-0277` | 1.0 | 133 | middle | 12 | 0 | 0 | NO |
| `local-0014` | 0.0 | 101 | sub-median | 12 | 3 | 0 | NO |
| `local-0025` | 0.0 | 102 | sub-median | 12 | 0 | 0 | NO |
| `local-0035` | 0.0 | 103 | sub-median | 12 | 3 | 0 | NO |
| `local-0066` | 0.0 | 109 | sub-median | 12 | 3 | 0 | NO |
| `local-0080` | 0.0 | 111 | sub-median | 12 | 3 | 0 | NO |
| `local-0092` | 0.0 | 114 | sub-median | 12 | 0 | 0 | NO |
| `local-0103` | 0.0 | 116 | sub-median | 12 | 3 | 0 | NO |
| `local-0123` | 0.0 | 121 | sub-median | 12 | 0 | 0 | NO |
| `local-0137` | 0.0 | 122 | sub-median | 12 | 3 | 0 | NO |
| `local-0151` | 0.0 | 123 | sub-median | 12 | 0 | 0 | NO |
| `local-0163` | 0.0 | 124 | sub-median | 12 | 0 | 0 | NO |
| `local-0175` | 0.0 | 125 | sub-median | 12 | 3 | 0 | NO |
| `local-0187` | 0.0 | 126 | sub-median | 12 | 0 | 0 | NO |
| `local-0199` | 0.0 | 128 | sub-median | 12 | 3 | 0 | NO |
| `local-0213` | 0.0 | 129 | sub-median | 12 | 0 | 0 | NO |
| `local-0226` | 0.0 | 132 | sub-median | 12 | 3 | 0 | NO |
| `local-0233` | 0.0 | 131 | sub-median | 12 | 0 | 0 | NO |
| `local-0247` | 0.0 | 135 | sub-median | 12 | 3 | 0 | NO |
| `local-0254` | 0.0 | 133 | sub-median | 12 | 0 | 0 | NO |
| `local-0269` | 0.0 | 133 | sub-median | 12 | 0 | 0 | NO |
| `local-0276` | 0.0 | 133 | sub-median | 12 | 0 | 0 | NO |
| `local-0283` | 0.0 | 133 | sub-median | 12 | 0 | 0 | NO |

### 4e. Aggregates

| class | joined n | windows with a FULL completion set | windows with ZERO completions inside |
| --- | ---: | ---: | ---: |
| top decile (`>= p90`) | 5 | **0** | **5** |
| top decile (rank 9) | 5 | **0** | **5** |
| sub-median (inclusive) | 22 | **0** | 12 |
| all joined rows | 32 | **0** | 22 |

### 4f. The dominant structural fact in the top-decile join

All five joined top-decile windows are on **PR #133** and all five **close
before that PR's first check run ever starts**:

| event_id | gap_s | window | first check start on #133 | first-check-start minus window end |
| --- | ---: | --- | --- | ---: |
| `local-0272` | 554.0 | 13:35:00 .. 13:44:14 | 2026-08-20T13:51:21Z | +427 s |
| `local-0264` | 502.0 | 13:26:35 .. 13:34:57 | 2026-08-20T13:51:21Z | +984 s |
| `local-0257` | 405.0 | 13:19:47 .. 13:26:32 | 2026-08-20T13:51:21Z | +1489 s |
| `local-0279` | 309.0 | 13:44:17 .. 13:49:26 | 2026-08-20T13:51:21Z | +115 s |
| `local-0255` | 33.0 | 13:19:14 .. 13:19:47 | 2026-08-20T13:51:21Z | +1894 s |

Consequently, for all five: `started_at` inside window = 0, `completed_at`
inside window = 0, run-interval **overlapping** the window = 0. The PR's whole
check-run envelope is 2026-08-20T13:51:21Z … 2026-08-20T15:22:31Z. Under both
the ALL and GATE6 sets, 12/12 and 6/6 check names respectively have no
completion record inside any of these windows — but the count of checks that
*started* inside and failed to complete is also 0, because no check was running
at all. Reported as measured; the distinction between "never reported" and "not
yet started" is not adjudicated here.

For the sub-median (0.0 s, single-instant) windows, the 3 completions recorded
"inside" 10 of the 22 windows are check runs whose `completed_at` equals the
event second exactly; those windows end 2–4 s **before** their PR's first check
start (see the raw output's per-window envelope lines).

### 4g. Unjoinable rows

`gap_seconds` present but `pr_number` null: **51 of 83** overall, and **9 of 14**
in the threshold-form top decile (all nine are 3.0 s iteration markers,
`event_subclass == "other"`, listed in the raw output). They cannot be joined to
any check run and are excluded from every completion-set figure above.

### 4h. Data anomaly in `pr_checks.jsonl` — reported, not corrected

**475 of 1994** check runs have `completed_at` strictly earlier than
`started_at` (e.g. `('mobo', 67, 'template-sync', started 2026-08-18T21:35:37Z,
completed 2026-08-18T21:35:28Z)`). **8** of them are on mobo #133, the only PR
in the top-decile join. No correction was applied; window membership above is
computed on the fields as stored. This does not change the top-decile result —
every #133 run, on either timestamp, lies wholly after every top-decile window.

---

## 5. Data-limit notes

The plan's Data-limits line called Q32 *blocked* — *"the events file has no
per-check completion field."* `triage.md` l.119–135 cleared that blocker via
`postmortem/api/pr_checks.jsonl`. What still bit:

- **The `> 600 s` population is empty (0 rows).** This is the binding limit.
  The class over which H018's CLAIM, CONFIRMS IF and FALSIFIES IF are all
  written has no members in `events_unified.jsonl`; max = 554.0 s.
- **`pr_number` coverage is the join bottleneck.** 83 gap rows → **32** joinable
  (51 dropped for a null `pr_number`). In the threshold-form top decile the
  loss is proportionally worst: 14 → **5**, and all five are the same PR.
- **The top-decile join has n = 1 distinct PR (#133).** Whatever the completion
  numbers show, they describe one pull request in one run, not a distribution.
- **"Required check" is not in the data** (§4c). Two stated sets are reported;
  neither is the repository's actual required-check list, which is not present
  in any collected file.
- **Cross-clock join.** Gap windows come from the mobo machine log; check-run
  times come from the GitHub API. `preflight-calibration.md` l.100/140 records
  the run holding all four long gaps (`20260820T112543Z`) with a **+5841 s**
  ledger-vs-machine drift, 67.71 % of its own duration, and its machine log ends
  at 13:49:30Z while #133's first check run starts at 13:51:21Z (+111 s). No
  offset was applied to either side; the two clocks are joined as stored. The
  +427 s … +1894 s separations in §4f are larger than the +56/+82 s
  recorded-vs-reconstructed start drifts in that same calibration file, but the
  ruler should weigh them against the drift set (56, 82, 194, 228, 5841 s;
  median 194 s) rather than treat them as clock-exact.
- **475 of 1994 check runs have inverted timestamps** (§4h) — an integrity
  defect in the collected API data, reported rather than repaired.
- **Both boundary classes are degenerate:** `< median` is empty because the
  median is 0.0 s, and `>= p90` admits nine 3.0 s rows because p90 is 3.0 s.
  Both forms of each class are therefore reported; picking one is a ruling.
- **Anvil is out of scope by construction** — `gap_seconds` is null on all 1034
  anvil records (harness module doc), so no anvil PR enters this query.

### Harness gaps encountered

None requiring a patch. `harness.load()`, `filter_tier()`, `to_utc()`, `ts()`,
`load_checks()`, `checks_by_pr()` and `provenance()` covered every data access.
Window arithmetic, class partitioning and the completion-set intersections are
computed downstream in this worker's own code, as the contract directs — the
harness exposes no interval or set-membership surface.
