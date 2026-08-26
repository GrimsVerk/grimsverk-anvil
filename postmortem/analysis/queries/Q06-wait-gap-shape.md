# Q06 — WAIT gap distribution shape, mobo local

**Query id:** Q06
**Serves:** H003 (AGENT-ROUND2 H3, `SOLO` `SHARP`). Its `> 600 s` output list is
the join list consumed by Q32 / H018.
**Harness:** `harness.py` `HARNESS_VERSION = 1.0.1-frozen-20260826` (frozen; not
patched).
**Plan section implemented:** consolidated-plan.md l.252–257 — *"lane = mobo
local, phase = WAIT, gap_seconds non-null. Sort descending; top-5 share of the
sum; median; check for unimodality."* All four aggregations are computed below,
plus the percentile ladder and the `> 600 s` list this worker was asked to emit
for Q32.

Numbers and provenance only. No verdict is offered on H003's CONFIRMS IF /
FALSIFIES IF; that ruling belongs to a different agent.

---

## 1. Query code (reproducible as-is)

Run with `python3 q06.py` from anywhere — the script inserts
`postmortem/analysis` on `sys.path` itself.

```python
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
```

---

## 2. Raw output, verbatim

```text
HARNESS_VERSION = 1.0.1-frozen-20260826
EVENTS_PATH     = /home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/reconciled/events_unified.jsonl

loaded records: 1650
provenance: in=1650 out=616 dropped=1034 (repo == 'mobo')
provenance: in=616 out=287 dropped=329 (lane == 'local' (the only mobo lane with recorded-tier gap_seconds))
provenance: in=287 out=200 dropped=87 (evidence_tier == 'recorded' (gap_seconds is recorded-tier-only))
provenance: in=200 out=101 dropped=99 (phase == 'WAIT')
provenance: in=101 out=83 dropped=18 (gap_seconds is not null)

=== DISTRIBUTION ===
n                 = 83
sum(gap_seconds)  = 1864.0 s  (31.07 min, 0.5178 h)
min               = 0.0 s
max               = 554.0 s
mean              = 22.46 s
median            = 0.0 s
stdev (sample)    = 97.39 s

=== SORTED DESCENDING (full list, all n) ===
  1     554.0 s   cum=    554.0  cum_share=29.72%
  2     502.0 s   cum=   1056.0  cum_share=56.65%
  3     405.0 s   cum=   1461.0  cum_share=78.38%
  4     309.0 s   cum=   1770.0  cum_share=94.96%
  5      33.0 s   cum=   1803.0  cum_share=96.73%
  6       3.0 s   cum=   1806.0  cum_share=96.89%
  7       3.0 s   cum=   1809.0  cum_share=97.05%
  8       3.0 s   cum=   1812.0  cum_share=97.21%
  9       3.0 s   cum=   1815.0  cum_share=97.37%
 10       3.0 s   cum=   1818.0  cum_share=97.53%
 11       3.0 s   cum=   1821.0  cum_share=97.69%
 12       3.0 s   cum=   1824.0  cum_share=97.85%
 13       3.0 s   cum=   1827.0  cum_share=98.02%
 14       3.0 s   cum=   1830.0  cum_share=98.18%
 15       2.0 s   cum=   1832.0  cum_share=98.28%
 16       2.0 s   cum=   1834.0  cum_share=98.39%
 17       2.0 s   cum=   1836.0  cum_share=98.50%
 18       2.0 s   cum=   1838.0  cum_share=98.61%
 19       2.0 s   cum=   1840.0  cum_share=98.71%
 20       2.0 s   cum=   1842.0  cum_share=98.82%
 21       2.0 s   cum=   1844.0  cum_share=98.93%
 22       1.0 s   cum=   1845.0  cum_share=98.98%
 23       1.0 s   cum=   1846.0  cum_share=99.03%
 24       1.0 s   cum=   1847.0  cum_share=99.09%
 25       1.0 s   cum=   1848.0  cum_share=99.14%
 26       1.0 s   cum=   1849.0  cum_share=99.20%
 27       1.0 s   cum=   1850.0  cum_share=99.25%
 28       1.0 s   cum=   1851.0  cum_share=99.30%
 29       1.0 s   cum=   1852.0  cum_share=99.36%
 30       1.0 s   cum=   1853.0  cum_share=99.41%
 31       1.0 s   cum=   1854.0  cum_share=99.46%
 32       1.0 s   cum=   1855.0  cum_share=99.52%
 33       1.0 s   cum=   1856.0  cum_share=99.57%
 34       1.0 s   cum=   1857.0  cum_share=99.62%
 35       1.0 s   cum=   1858.0  cum_share=99.68%
 36       1.0 s   cum=   1859.0  cum_share=99.73%
 37       1.0 s   cum=   1860.0  cum_share=99.79%
 38       1.0 s   cum=   1861.0  cum_share=99.84%
 39       1.0 s   cum=   1862.0  cum_share=99.89%
 40       1.0 s   cum=   1863.0  cum_share=99.95%
 41       1.0 s   cum=   1864.0  cum_share=100.00%
 42       0.0 s   cum=   1864.0  cum_share=100.00%
 43       0.0 s   cum=   1864.0  cum_share=100.00%
 44       0.0 s   cum=   1864.0  cum_share=100.00%
 45       0.0 s   cum=   1864.0  cum_share=100.00%
 46       0.0 s   cum=   1864.0  cum_share=100.00%
 47       0.0 s   cum=   1864.0  cum_share=100.00%
 48       0.0 s   cum=   1864.0  cum_share=100.00%
 49       0.0 s   cum=   1864.0  cum_share=100.00%
 50       0.0 s   cum=   1864.0  cum_share=100.00%
 51       0.0 s   cum=   1864.0  cum_share=100.00%
 52       0.0 s   cum=   1864.0  cum_share=100.00%
 53       0.0 s   cum=   1864.0  cum_share=100.00%
 54       0.0 s   cum=   1864.0  cum_share=100.00%
 55       0.0 s   cum=   1864.0  cum_share=100.00%
 56       0.0 s   cum=   1864.0  cum_share=100.00%
 57       0.0 s   cum=   1864.0  cum_share=100.00%
 58       0.0 s   cum=   1864.0  cum_share=100.00%
 59       0.0 s   cum=   1864.0  cum_share=100.00%
 60       0.0 s   cum=   1864.0  cum_share=100.00%
 61       0.0 s   cum=   1864.0  cum_share=100.00%
 62       0.0 s   cum=   1864.0  cum_share=100.00%
 63       0.0 s   cum=   1864.0  cum_share=100.00%
 64       0.0 s   cum=   1864.0  cum_share=100.00%
 65       0.0 s   cum=   1864.0  cum_share=100.00%
 66       0.0 s   cum=   1864.0  cum_share=100.00%
 67       0.0 s   cum=   1864.0  cum_share=100.00%
 68       0.0 s   cum=   1864.0  cum_share=100.00%
 69       0.0 s   cum=   1864.0  cum_share=100.00%
 70       0.0 s   cum=   1864.0  cum_share=100.00%
 71       0.0 s   cum=   1864.0  cum_share=100.00%
 72       0.0 s   cum=   1864.0  cum_share=100.00%
 73       0.0 s   cum=   1864.0  cum_share=100.00%
 74       0.0 s   cum=   1864.0  cum_share=100.00%
 75       0.0 s   cum=   1864.0  cum_share=100.00%
 76       0.0 s   cum=   1864.0  cum_share=100.00%
 77       0.0 s   cum=   1864.0  cum_share=100.00%
 78       0.0 s   cum=   1864.0  cum_share=100.00%
 79       0.0 s   cum=   1864.0  cum_share=100.00%
 80       0.0 s   cum=   1864.0  cum_share=100.00%
 81       0.0 s   cum=   1864.0  cum_share=100.00%
 82       0.0 s   cum=   1864.0  cum_share=100.00%
 83       0.0 s   cum=   1864.0  cum_share=100.00%

=== TOP-15 ROWS, identified (descending by gap_seconds) ===
  local-0272   2026-08-20T13:44:14Z  iter=None  pr=  133  gap=  554.0  run/local:docs/runs/20260820T112543Z/run.md:187-229
  local-0264   2026-08-20T13:34:57Z  iter=None  pr=  133  gap=  502.0  run/local:docs/runs/20260820T112543Z/run.md:159-179
  local-0257   2026-08-20T13:26:32Z  iter=None  pr=  133  gap=  405.0  run/local:docs/runs/20260820T112543Z/run.md:109-152
  local-0279   2026-08-20T13:49:26Z  iter=None  pr=  133  gap=  309.0  run/local:docs/runs/20260820T112543Z/run.md:236-277
  local-0255   2026-08-20T13:19:47Z  iter=  22  pr=  133  gap=   33.0  run/local:docs/runs/20260820T112543Z/run.md:107
  local-0069   2026-08-20T10:40:07Z  iter=   2  pr= None  gap=    3.0  run/local:docs/runs/20260820T102917Z/run.md:17
  local-0083   2026-08-20T10:48:04Z  iter=   4  pr= None  gap=    3.0  run/local:docs/runs/20260820T102917Z/run.md:27
  local-0095   2026-08-20T11:02:09Z  iter=   6  pr= None  gap=    3.0  run/local:docs/runs/20260820T102917Z/run.md:35
  local-0126   2026-08-20T11:39:15Z  iter=   2  pr= None  gap=    3.0  run/local:docs/runs/20260820T112543Z/run.md:17
  local-0140   2026-08-20T11:53:08Z  iter=   4  pr= None  gap=    3.0  run/local:docs/runs/20260820T112543Z/run.md:27
  local-0166   2026-08-20T12:11:44Z  iter=   8  pr= None  gap=    3.0  run/local:docs/runs/20260820T112543Z/run.md:45
  local-0190   2026-08-20T12:42:48Z  iter=  12  pr= None  gap=    3.0  run/local:docs/runs/20260820T112543Z/run.md:61
  local-0202   2026-08-20T12:50:09Z  iter=  14  pr= None  gap=    3.0  run/local:docs/runs/20260820T112543Z/run.md:69
  local-0216   2026-08-20T12:55:35Z  iter=  16  pr= None  gap=    3.0  run/local:docs/runs/20260820T112543Z/run.md:79
  local-0154   2026-08-20T12:07:29Z  iter=   6  pr= None  gap=    2.0  run/local:docs/runs/20260820T112543Z/run.md:37

=== TOP-5 SHARE ===
top-5 values      = ['554.0', '502.0', '405.0', '309.0', '33.0']
sum(top-5)        = 1803.0 s
top-5 share       = 0.9673  (96.73%)
  top-1  share    = 29.72%
  top-3  share    = 78.38%
  top-5  share    = 96.73%
  top-8  share    = 97.21%
  top-10 share    = 97.53%

=== PERCENTILES (linear interpolation on the ASCENDING order) ===
  p0   =      0.0 s
  p5   =      0.0 s
  p10  =      0.0 s
  p25  =      0.0 s
  p50  =      0.0 s
  p60  =      1.0 s
  p70  =      1.0 s
  p75  =      1.5 s
  p80  =      2.0 s
  p90  =      3.0 s
  p95  =     30.0 s
  p99  =    511.4 s
  p100 =    554.0 s

top-decile threshold (p90) = 3.0 s
gaps >= p90: n=14  values=['554.0', '502.0', '405.0', '309.0', '33.0', '3.0', '3.0', '3.0', '3.0', '3.0', '3.0', '3.0', '3.0', '3.0']
sum(top-decile) = 1830.0 s   share = 98.18%
sub-median gaps, STRICT (< median=0.0): n=0  sum=0.0 s  share=0.00%
sub-median gaps, INCLUSIVE (<= median=0.0): n=42  sum=0.0 s  share=0.00%
  (the median is 0.0 s, so the strict lower half is empty; the inclusive form is reported alongside it and is what Q32 uses)
lower-half by RANK (the 41 smallest values): n=41  sum=0.0 s  share=0.00%  max=0.0 s

=== THE >600 s CLASS (Q32 join list, H018's population) ===
provenance: in=83 out=0 dropped=83 (gap_seconds > 600 (H018 join list))
row count: 0
  (empty — no mobo-local WAIT record has gap_seconds > 600)
largest gap in the population = 554.0 s  (headroom to 600 s: 46.0 s)
  gaps >  600 s : n=  0  sum=     0.0 s  share= 0.00%
  gaps >  500 s : n=  2  sum=  1056.0 s  share=56.65%
  gaps >  400 s : n=  3  sum=  1461.0 s  share=78.38%
  gaps >  300 s : n=  4  sum=  1770.0 s  share=94.96%
  gaps >  240 s : n=  4  sum=  1770.0 s  share=94.96%
  gaps >  180 s : n=  4  sum=  1770.0 s  share=94.96%
  gaps >  120 s : n=  4  sum=  1770.0 s  share=94.96%
  gaps >   60 s : n=  4  sum=  1770.0 s  share=94.96%
  gaps >   30 s : n=  5  sum=  1803.0 s  share=96.73%

=== UNIMODALITY CHECK ===
bin width  30 s -> counts [78, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1]
    bin edges: [0,30), [30,60), [60,90), [90,120), [120,150), [150,180), [180,210), [210,240), [240,270), [270,300), [300,330), [330,360), [360,390), [390,420), [420,450), [450,480), [480,510), [510,540), [540,570)
    strict interior local maxima: 3 at bins ['[300,330)', '[390,420)', '[480,510)']
    non-decreasing-then-non-increasing mode candidates: 5
bin width  60 s -> counts [79, 0, 0, 0, 0, 1, 1, 0, 1, 1]
    bin edges: [0,60), [60,120), [120,180), [180,240), [240,300), [300,360), [360,420), [420,480), [480,540), [540,600)
    strict interior local maxima: 0 at bins []
    non-decreasing-then-non-increasing mode candidates: 3
bin width 100 s -> counts [79, 0, 0, 1, 1, 2]
    bin edges: [0,100), [100,200), [200,300), [300,400), [400,500), [500,600)
    strict interior local maxima: 0 at bins []
    non-decreasing-then-non-increasing mode candidates: 3

mean/median ratio  = undefined (median = 0.0 s)
sample skewness    = 4.424
excess kurtosis    = 18.545
coefficient of var = 4.337

largest consecutive ratios in the descending order (rank i -> i+1):
  additive drops, top of the order: 554 -> 502 -> 405 -> 309 -> 33 -> 3 -> 3 -> 3
    rank   5 (33.0 s) / rank   6 (3.0 s) = 11.000
    rank   4 (309.0 s) / rank   5 (33.0 s) = 9.364
    rank  21 (2.0 s) / rank  22 (1.0 s) = 2.000
    rank  14 (3.0 s) / rank  15 (2.0 s) = 1.500
    rank   3 (405.0 s) / rank   4 (309.0 s) = 1.311

=== CONTEXT: what the filters dropped ===
mobo-local WAIT records total        : 101
  with gap_seconds                   : 83
  gap_seconds null                   : 18
  with pr_number                     : 49
  with BOTH gap_seconds and pr_number: 32

=== PROVENANCE (harness.dump_provenance) ===
provenance: in=1650 out=616 dropped=1034 (repo == 'mobo')
provenance: in=616 out=287 dropped=329 (lane == 'local' (the only mobo lane with recorded-tier gap_seconds))
provenance: in=287 out=200 dropped=87 (evidence_tier == 'recorded' (gap_seconds is recorded-tier-only))
provenance: in=200 out=101 dropped=99 (phase == 'WAIT')
provenance: in=101 out=83 dropped=18 (gap_seconds is not null)
provenance: in=83 out=0 dropped=83 (gap_seconds > 600 (H018 join list))
```

---

## 3. Provenance lines (`harness.dump_provenance()`)

```text
provenance: in=1650 out=616 dropped=1034 (repo == 'mobo')
provenance: in=616 out=287 dropped=329 (lane == 'local' (the only mobo lane with recorded-tier gap_seconds))
provenance: in=287 out=200 dropped=87 (evidence_tier == 'recorded' (gap_seconds is recorded-tier-only))
provenance: in=200 out=101 dropped=99 (phase == 'WAIT')
provenance: in=101 out=83 dropped=18 (gap_seconds is not null)
provenance: in=83 out=0 dropped=83 (gap_seconds > 600 (H018 join list))
provenance: in=1650 out=616 dropped=1034 (repo == 'mobo')
provenance: in=616 out=287 dropped=329 (lane == 'local' (the only mobo lane with recorded-tier gap_seconds))
provenance: in=287 out=200 dropped=87 (evidence_tier == 'recorded' (gap_seconds is recorded-tier-only))
provenance: in=200 out=101 dropped=99 (phase == 'WAIT')
provenance: in=101 out=83 dropped=18 (gap_seconds is not null)
provenance: in=83 out=0 dropped=83 (gap_seconds > 600 (H018 join list))
```

Full chain, in order applied:

| step | in | out | dropped | reason |
| --- | ---: | ---: | ---: | --- |
| 1 | 1650 | 616 | 1034 | `repo == 'mobo'` |
| 2 | 616 | 287 | 329 | `lane == 'local'` (the only mobo lane with recorded-tier `gap_seconds`) |
| 3 | 287 | 200 | 87 | `evidence_tier == 'recorded'` (via `harness.filter_tier`) |
| 4 | 200 | 101 | 99 | `phase == 'WAIT'` |
| 5 | 101 | 83 | 18 | `gap_seconds is not null` |
| 6 | 83 | **0** | 83 | `gap_seconds > 600` (the Q32 join list) |

---

## 4. Headline numbers

| quantity | value |
| --- | --- |
| surviving n | **83** WAIT gap values |
| sum of all WAIT gap_seconds | **1864.0 s** (31.07 min) |
| max | **554.0 s** |
| min | 0.0 s |
| mean | 22.46 s |
| **median** | **0.0 s** |
| stdev (sample) | 97.39 s |
| **top-5 share of the sum** | **96.73 %** (1803.0 / 1864.0 s) |
| top-1 / top-3 / top-10 share | 29.72 % / 78.38 % / 97.53 % |
| top-5 values | 554.0, 502.0, 405.0, 309.0, 33.0 s |
| skewness / excess kurtosis / CV | 4.424 / 18.545 / 4.337 |

### Percentile ladder

| p0 | p5 | p10 | p25 | **p50** | p60 | p70 | p75 | p80 | **p90** | p95 | p99 | p100 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.0 | 0.0 | 0.0 | 0.0 | **0.0** | 1.0 | 1.0 | 1.5 | 2.0 | **3.0** | 30.0 | 511.4 | 554.0 |

Linear interpolation on the ascending order. 41 of 83 values are exactly 0.0 s,
which is why every percentile up to and including p50 is 0.0 s.

### Tail thresholds

| threshold | n above | sum above | share of total |
| --- | ---: | ---: | ---: |
| > 600 s | **0** | 0.0 s | 0.00 % |
| > 500 s | 2 | 1056.0 s | 56.65 % |
| > 400 s | 3 | 1461.0 s | 78.38 % |
| > 300 s | 4 | 1770.0 s | 94.96 % |
| > 60 s | 4 | 1770.0 s | 94.96 % |
| > 30 s | 5 | 1803.0 s | 96.73 % |

### The `> 600 s` list — the Q32 join list

**Row count: 0.** No mobo-local WAIT record in `events_unified.jsonl` carries
`gap_seconds > 600`. The largest value in the population is 554.0 s, 46.0 s
short of the threshold. The list is emitted here as empty, verbatim, with no
threshold substituted. `postmortem/analysis/triage.md` l.130–132 states the same
fact from the other direction.

The four values that dominate the sum, for the ruler's convenience (all on
`pr_number` 133, all inside the third mobo-local run
`docs/runs/20260820T112543Z/`):

| rank | event_id | timestamp_utc | pr | gap_seconds | source_ref |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | `local-0272` | 2026-08-20T13:44:14Z | 133 | 554.0 | `run/local:docs/runs/20260820T112543Z/run.md:187-229` |
| 2 | `local-0264` | 2026-08-20T13:34:57Z | 133 | 502.0 | `run/local:docs/runs/20260820T112543Z/run.md:159-179` |
| 3 | `local-0257` | 2026-08-20T13:26:32Z | 133 | 405.0 | `run/local:docs/runs/20260820T112543Z/run.md:109-152` |
| 4 | `local-0279` | 2026-08-20T13:49:26Z | 133 | 309.0 | `run/local:docs/runs/20260820T112543Z/run.md:236-277` |
| 5 | `local-0255` | 2026-08-20T13:19:47Z | 133 | 33.0 | `run/local:docs/runs/20260820T112543Z/run.md:107` |

### Unimodality check

Three bin widths were run; the counts are reported rather than a single
statistic, because the answer is bin-width dependent and this worker does not
rule.

| bin width | histogram | strict interior local maxima |
| --- | --- | ---: |
| 30 s | `[78, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1]` | 3, at `[300,330)`, `[390,420)`, `[480,510)` |
| 60 s | `[79, 0, 0, 0, 0, 1, 1, 0, 1, 1]` | 0 |
| 100 s | `[79, 0, 0, 1, 1, 2]` | 0 |

Supporting shape numbers: skewness 4.424, excess kurtosis 18.545, coefficient of
variation 4.337. `mean / median` is **undefined** — the median is 0.0 s.
The largest multiplicative jumps in the descending order (zero-valued successors
excluded, ratio undefined there) are rank 5→6 (33.0 / 3.0 = 11.000) and rank
4→5 (309.0 / 33.0 = 9.364); the top of the order runs
554 → 502 → 405 → 309 → 33 → 3 → 3 → 3.

---

## 5. Data-limit notes

The plan's "Data limits" line for Q06 reads *"runnable in full: this is the
recorded tier, where `gap_seconds` is populated; the ~73 % null rate on mobo
records does not bite here."* How the limits actually bit:

- **`gap_seconds` is mobo-local-recorded-only** (harness module doc: 453 of 616
  mobo records null, all 1034 anvil records null). The population is therefore
  a single lane of a single repo; nothing here generalises to anvil or to the
  mobo web/ledger/runner lanes, which have no gap data at all.
- **18 of 101 mobo-local WAIT records still have `gap_seconds` null** even
  inside the recorded tier (step 5 above). The 73 % figure did not bite, but a
  17.8 % within-lane null rate did. Surviving n = **83**.
- **Step 3 dropped 87 non-recorded mobo-local rows.** It is redundant with the
  `gap_seconds` non-null condition in this corpus (all 101 WAIT rows reaching
  step 4 were already `recorded`), but the contract requires the tier filter to
  go through `harness.filter_tier`, so it is applied and logged.
- **The median is 0.0 s and 41/83 values are exactly 0.0 s.** Second-precision
  timestamps (`timestamp_precision == "second"` on these rows) mean a gap below
  one second is recorded as 0. Statistics that divide by the median are
  undefined; where the plan asks for a median-relative quantity, the raw median
  is reported instead of a ratio.
- **Concentration by run.** All five gaps above 3 s sit in the third mobo-local
  run (`20260820T112543Z`), the run that `preflight-calibration.md` l.100/140
  records with the **+5841 s** ledger-vs-machine drift (67.71 % of its own
  duration). The gap values themselves are machine-log-internal, so the drift
  does not alter them, but any comparison of these timestamps against a
  ledger-derived or externally-clocked time is subject to it.
- **Id coverage (~34 %) does not bite** — Q06 reads no `ids_referenced`.
- **`pr_number` coverage does bite downstream, not here:** of the 83 gap rows,
  49 of the 101 WAIT rows carry a `pr_number` and only **32** carry both a
  `pr_number` and a `gap_seconds`. That is the constraint Q32 inherits.

### Harness gaps encountered

None. Every filter, timestamp parse and load went through `harness.load()`,
`harness.filter_tier()`, `harness.ts()` and `harness.provenance()`. The
distribution statistics (percentiles, histogram, moments) are computed
downstream of `harness.load()` in this worker's own code, as the contract
directs, because the harness exposes no aggregation surface.
