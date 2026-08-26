#!/usr/bin/env python3
"""Q06 — WAIT gap distribution shape, mobo local (serves H003).

Numbers + provenance only. No verdicts.
"""
import sys, json, statistics
sys.path.insert(0, "/home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/analysis")
import harness

print(f"HARNESS_VERSION = {harness.HARNESS_VERSION}")
print(f"EVENTS_PATH     = {harness.EVENTS_PATH}")
print()

rows = harness.load()
print(f"loaded records: {len(rows)}")

# --- filter 1: repo == mobo -------------------------------------------------
mobo = [r for r in rows if r["repo"] == "mobo"]
print(harness.provenance(rows, mobo, "repo == 'mobo'"))

# --- filter 2: lane == local ------------------------------------------------
local = [r for r in mobo if r["lane"] == "local"]
print(harness.provenance(mobo, local, "lane == 'local' (the only mobo lane with recorded-tier gap_seconds)"))

# --- filter 3: evidence_tier == recorded (harness filter_tier) --------------
rec = harness.filter_tier(local, "recorded", "evidence_tier == 'recorded' (gap_seconds is recorded-tier-only)")
print(harness.PROVENANCE_LOG[-1])

# --- filter 4: phase == WAIT ------------------------------------------------
wait = [r for r in rec if r.get("phase") == "WAIT"]
print(harness.provenance(rec, wait, "phase == 'WAIT'"))

# --- filter 5: gap_seconds non-null ----------------------------------------
gaprows = [r for r in wait if r.get("gap_seconds") is not None]
print(harness.provenance(wait, gaprows, "gap_seconds is not null"))
print()

gaps = sorted((float(r["gap_seconds"]) for r in gaprows), reverse=True)
n = len(gaps)
total = sum(gaps)

print("=== DISTRIBUTION ===")
print(f"n                 = {n}")
print(f"sum(gap_seconds)  = {total:.1f} s  ({total/60:.2f} min, {total/3600:.4f} h)")
print(f"min               = {min(gaps):.1f} s")
print(f"max               = {max(gaps):.1f} s")
print(f"mean              = {statistics.mean(gaps):.2f} s")
print(f"median            = {statistics.median(gaps):.1f} s")
print(f"stdev (sample)    = {statistics.stdev(gaps):.2f} s")
print()

print("=== SORTED DESCENDING (full list, all n) ===")
for i, g in enumerate(gaps, 1):
    print(f"{i:3d}  {g:8.1f} s   cum={sum(gaps[:i]):9.1f}  cum_share={sum(gaps[:i])/total:6.2%}")
print()

print("=== TOP-15 ROWS, identified (descending by gap_seconds) ===")
for r in sorted(gaprows, key=lambda r: -float(r["gap_seconds"]))[:15]:
    print(f"  {r['event_id']:<12} {r['timestamp_utc']}  iter={str(r.get('iteration')):>4}  pr={str(r.get('pr_number')):>5}  gap={float(r['gap_seconds']):7.1f}  {r['source_ref']}")
print()

print("=== TOP-5 SHARE ===")
top5 = gaps[:5]
print(f"top-5 values      = {[f'{g:.1f}' for g in top5]}")
print(f"sum(top-5)        = {sum(top5):.1f} s")
print(f"top-5 share       = {sum(top5)/total:.4f}  ({sum(top5)/total:.2%})")
for k in (1, 3, 5, 8, 10):
    if k <= n:
        print(f"  top-{k:<2d} share    = {sum(gaps[:k])/total:.2%}")
print()

print("=== PERCENTILES (linear interpolation on the ASCENDING order) ===")
asc = sorted(gaps)
def pct(p):
    if n == 1:
        return asc[0]
    idx = (n - 1) * p / 100.0
    lo, hi = int(idx), min(int(idx) + 1, n - 1)
    return asc[lo] + (asc[hi] - asc[lo]) * (idx - lo)
for p in (0, 5, 10, 25, 50, 60, 70, 75, 80, 90, 95, 99, 100):
    print(f"  p{p:<3d} = {pct(p):8.1f} s")
print()
print(f"top-decile threshold (p90) = {pct(90):.1f} s")
topdec = [g for g in gaps if g >= pct(90)]
print(f"gaps >= p90: n={len(topdec)}  values={[f'{g:.1f}' for g in topdec]}")
print(f"sum(top-decile) = {sum(topdec):.1f} s   share = {sum(topdec)/total:.2%}")
_med = statistics.median(gaps)
sub_med_strict = [g for g in gaps if g < _med]
sub_med_incl = [g for g in gaps if g <= _med]
print(f"sub-median gaps, STRICT (< median={_med:.1f}): n={len(sub_med_strict)}  sum={sum(sub_med_strict):.1f} s  share={sum(sub_med_strict)/total:.2%}")
print(f"sub-median gaps, INCLUSIVE (<= median={_med:.1f}): n={len(sub_med_incl)}  sum={sum(sub_med_incl):.1f} s  share={sum(sub_med_incl)/total:.2%}")
print("  (the median is 0.0 s, so the strict lower half is empty; the inclusive form is reported alongside it and is what Q32 uses)")
print(f"lower-half by RANK (the {n//2} smallest values): n={n//2}  sum={sum(asc[:n//2]):.1f} s  share={sum(asc[:n//2])/total:.2%}  max={asc[n//2-1]:.1f} s")
print()

print("=== THE >600 s CLASS (Q32 join list, H018's population) ===")
over600 = [r for r in gaprows if float(r["gap_seconds"]) > 600]
print(harness.provenance(gaprows, over600, "gap_seconds > 600 (H018 join list)"))
print(f"row count: {len(over600)}")
if over600:
    for r in sorted(over600, key=lambda r: -float(r["gap_seconds"])):
        print(f"  {r['event_id']}  {r['timestamp_utc']}  pr={r.get('pr_number')}  gap={r['gap_seconds']}  src={r['source_ref']}")
else:
    print("  (empty — no mobo-local WAIT record has gap_seconds > 600)")
print(f"largest gap in the population = {max(gaps):.1f} s  (headroom to 600 s: {600-max(gaps):.1f} s)")
for thr in (600, 500, 400, 300, 240, 180, 120, 60, 30):
    c = [g for g in gaps if g > thr]
    print(f"  gaps > {thr:4d} s : n={len(c):3d}  sum={sum(c):8.1f} s  share={sum(c)/total:6.2%}")
print()

print("=== UNIMODALITY CHECK ===")
# (a) fixed-width histogram, several bin widths; count interior local maxima
for width in (30, 60, 100):
    hi = max(gaps)
    nb = int(hi // width) + 1
    hist = [0] * nb
    for g in gaps:
        hist[min(int(g // width), nb - 1)] += 1
    modes = [i for i in range(nb)
             if hist[i] > 0
             and (i == 0 or hist[i] >= hist[i-1])
             and (i == nb-1 or hist[i] >= hist[i+1])
             and not (i > 0 and hist[i] == hist[i-1])]
    strict = [i for i in range(1, nb-1) if hist[i] > hist[i-1] and hist[i] > hist[i+1]]
    print(f"bin width {width:3d} s -> counts {hist}")
    print(f"    bin edges: " + ", ".join(f"[{i*width},{(i+1)*width})" for i in range(nb)))
    print(f"    strict interior local maxima: {len(strict)} at bins {[f'[{i*width},{(i+1)*width})' for i in strict]}")
    print(f"    non-decreasing-then-non-increasing mode candidates: {len(modes)}")

# (b) shape statistics
m = statistics.mean(gaps); sd = statistics.stdev(gaps); med = statistics.median(gaps)
skew = sum(((g - m)/sd)**3 for g in gaps) / n
kurt = sum(((g - m)/sd)**4 for g in gaps) / n - 3.0
print(f"\nmean/median ratio  = " + ("undefined (median = 0.0 s)" if med == 0 else f"{m/med:.3f}"))
print(f"sample skewness    = {skew:.3f}")
print(f"excess kurtosis    = {kurt:.3f}")
print(f"coefficient of var = {sd/m:.3f}")
# (c) largest multiplicative jump in the descending order -> tail separation
jumps = [(gaps[i] / gaps[i+1], i) for i in range(n-1) if gaps[i+1] > 0]  # zero-valued successors excluded (ratio undefined)
jumps.sort(reverse=True)
print("\nlargest consecutive ratios in the descending order (rank i -> i+1):")
print(f"  additive drops, top of the order: " + " -> ".join(f"{g:.0f}" for g in gaps[:8]))
for ratio, i in jumps[:5]:
    rs = "inf (next value is 0.0 s)" if ratio == float('inf') else f"{ratio:.3f}"
    print(f"    rank {i+1:3d} ({gaps[i]:.1f} s) / rank {i+2:3d} ({gaps[i+1]:.1f} s) = {rs}")
print()

print("=== CONTEXT: what the filters dropped ===")
print(f"mobo-local WAIT records total        : {len(wait)}")
print(f"  with gap_seconds                   : {len(gaprows)}")
print(f"  gap_seconds null                   : {len(wait)-len(gaprows)}")
print(f"  with pr_number                     : {sum(1 for r in wait if r.get('pr_number') is not None)}")
print(f"  with BOTH gap_seconds and pr_number: {sum(1 for r in gaprows if r.get('pr_number') is not None)}")
print()

print("=== PROVENANCE (harness.dump_provenance) ===")
print(harness.dump_provenance())

# hand the join list to Q32 as a file (row-level, not just values)
out = [{"event_id": r["event_id"], "timestamp_utc": r["timestamp_utc"],
        "pr_number": r.get("pr_number"), "gap_seconds": r["gap_seconds"],
        "iteration": r.get("iteration"), "source_ref": r["source_ref"]}
       for r in gaprows]
with open("/tmp/claude-1000/-home-loke-code-GrimsVerk/397d458d-a587-4f85-819b-09ed4ac332ef/scratchpad/q06_gaprows.json", "w") as fh:
    json.dump({"p90": pct(90), "median": med, "rows": out}, fh, indent=1)
