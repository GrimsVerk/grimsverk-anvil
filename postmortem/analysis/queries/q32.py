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
