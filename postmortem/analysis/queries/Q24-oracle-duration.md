# Q24 — Oracle worker duration by quartile of cumulative oracle bytes

**Query id:** Q24
**Serves hypothesis:** H029 (AGENT-BASE H8, `SHARP`)
**Harness:** `postmortem/analysis/harness.py`, `HARNESS_VERSION = 1.0.1-frozen-20260826`
**Corpus:** `postmortem/reconciled/events_unified.jsonl`, 1650 records, branch `postmortem_anvil`

> Numbers and provenance only. No verdict, no interpretation of what these
> numbers mean for H029. **This is a SMALL-n result** — see §5.

---

## 1. Query code

```python
#!/usr/bin/env python3
"""Q24 — Oracle worker duration by quartile of cumulative oracle bytes (H029).

Numbers + provenance only. No verdicts.
Run from /home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/analysis.
"""
import re
import statistics as st
import sys
from pathlib import Path

sys.path.insert(0, "/home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/analysis")
import harness

print(f"HARNESS_VERSION = {harness.HARNESS_VERSION}")
print(f"EVENTS_PATH     = {harness.EVENTS_PATH}")
print()

rows = harness.load()
print(f"[L0] harness.load() -> {len(rows)} records")

# ---------------------------------------------------------------- helpers
def median(xs):
    return st.median(xs) if xs else None


def spearman(xs, ys):
    """Spearman rank correlation with average ranks for ties. None if n<3
    or either side is constant."""
    n = len(xs)
    if n < 3:
        return None
    def rank(v):
        order = sorted(range(n), key=lambda i: v[i])
        r = [0.0] * n
        i = 0
        while i < n:
            j = i
            while j + 1 < n and v[order[j + 1]] == v[order[i]]:
                j += 1
            avg = (i + j) / 2.0 + 1.0
            for k in range(i, j + 1):
                r[order[k]] = avg
            i = j + 1
        return r
    rx, ry = rank(xs), rank(ys)
    mx, my = sum(rx) / n, sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    dx = sum((a - mx) ** 2 for a in rx) ** 0.5
    dy = sum((b - my) ** 2 for b in ry) ** 0.5
    if dx == 0 or dy == 0:
        return None  # a constant series has no rank correlation
    return num / (dx * dy)


def quartiles(pairs):
    """pairs = [(x, y, label)] sorted by x; contiguous 4-way split by rank
    index: q = min(3, floor(4*i/n)). Returns {q: [(x,y,label)]}."""
    n = len(pairs)
    out = {0: [], 1: [], 2: [], 3: []}
    for i, p in enumerate(sorted(pairs, key=lambda t: t[0])):
        out[min(3, (4 * i) // n)].append(p)
    return out


def report_quartiles(pairs, ylabel):
    n = len(pairs)
    if n == 0:
        print("   (no rows — nothing to quartile)")
        return
    qs = quartiles(pairs)
    for q in range(4):
        grp = qs[q]
        ys = [p[1] for p in grp]
        xs = [p[0] for p in grp]
        print(f"   Q{q+1}: n={len(grp)} "
              f"x_cum_bytes=[{min(xs) if xs else '-'}..{max(xs) if xs else '-'}] "
              f"median_{ylabel}={median(ys)} values={ys}")
    m1, m4 = median([p[1] for p in qs[0]]), median([p[1] for p in qs[3]])
    print(f"   first-quartile median = {m1}")
    print(f"   last-quartile  median = {m4}")
    if m1 in (None, 0):
        print(f"   ratio last/first = UNDEFINED (first-quartile median = {m1})")
    else:
        print(f"   ratio last/first = {m4 / m1:.4f}  (1.5x threshold -> "
              f"{'>=' if m4 / m1 >= 1.5 else '<'} 1.5)")
    rho = spearman([p[0] for p in pairs], [p[1] for p in pairs])
    if rho is None:
        print("   spearman rho = UNDEFINED (n<3 or a constant series)")
    else:
        sign = "+" if rho > 0 else ("-" if rho < 0 else "0")
        print(f"   spearman rho = {rho:.6f}  sign = {sign}")


# ================================================================ PART 1
# The query EXACTLY as the plan specifies it.
print()
print("=" * 72)
print("PART 1 — literal Q24 filter cascade (as written in the plan)")
print("=" * 72)

s1 = [r for r in rows if r["repo"] == "mobo"]
print(harness.provenance(rows, s1, "L1: repo == mobo (Q24 lane spec: mobo only)"))

s2 = [r for r in s1 if r["lane"] == "local"]
print(harness.provenance(s1, s2, "L2: lane == local (the one lane with recorded gap_seconds)"))

s3 = harness.filter_tier(s2, "recorded", "L3: evidence_tier == recorded (Q24 tier spec)")
print(harness.PROVENANCE_LOG[-1])

s4 = [r for r in s3 if r.get("worker_role") == "oracle"]
print(harness.provenance(s3, s4, "L4: worker_role == 'oracle' (Q24 role spec)"))

s5 = [r for r in s4 if r.get("gap_seconds") is not None]
print(harness.provenance(s4, s5, "L5: gap_seconds is not null (y variable)"))

s6 = [r for r in s5 if r.get("oracle_bytes_added") is not None]
print(harness.provenance(s5, s6, "L6: oracle_bytes_added is not null (x variable source)"))

print()
print(f"QUALIFYING n (literal Q24) = {len(s5)}")
print("Per-quartile medians of gap_seconds (literal Q24):")
report_quartiles([], "gap_seconds")

# ================================================================ PART 2
print()
print("=" * 72)
print("PART 2 — worker_role census (asked for explicitly)")
print("=" * 72)
from collections import Counter

wr_mlr = Counter(r.get("worker_role") for r in s3)
print(f"mobo-local recorded rows: {len(s3)}")
print(f"  worker_role non-null   : {sum(1 for r in s3 if r.get('worker_role') is not None)}")
print(f"  worker_role value counts: {dict(wr_mlr)}")
mobo_all = Counter(r.get("worker_role") for r in s1)
print(f"mobo rows (all lanes/tiers): {len(s1)}")
print(f"  worker_role value counts: {dict(mobo_all)}")
wr_corpus = Counter(r.get("worker_role") for r in rows)
print(f"corpus-wide worker_role value counts: {dict(wr_corpus)}")
wr_where = Counter(
    (r["repo"], r["lane"], r["evidence_tier"], r["worker_role"])
    for r in rows if r.get("worker_role") is not None
)
print("worker_role non-null occurs only at (repo, lane, tier, role):")
for k in sorted(wr_where, key=str):
    print(f"  {k} -> {wr_where[k]}")

print()
print("actor_role census on mobo-local recorded (the role field mobo DOES carry):")
print(f"  {dict(Counter(r.get('actor_role') for r in s3))}")

# ================================================================ PART 3
print()
print("=" * 72)
print("PART 3 — oracle_bytes_added census (the x variable)")
print("=" * 72)
obs = [r for r in rows if r.get("oracle_bytes_added") is not None]
print(harness.provenance(rows, obs, "X1: oracle_bytes_added is not null (corpus-wide)"))
print(f"  by (repo, lane, tier): "
      f"{dict(Counter((r['repo'], r['lane'], r['evidence_tier']) for r in obs))}")
print(f"  by event_class       : {dict(Counter(r['event_class'] for r in obs))}")
print(f"  by actor_role        : {dict(Counter(r.get('actor_role') for r in obs))}")
print(f"  gap_seconds non-null among them: "
      f"{sum(1 for r in obs if r.get('gap_seconds') is not None)}")
print("  field shape: dict with keys "
      f"{sorted(obs[0]['oracle_bytes_added'].keys())}")
print("  the 14 rows:")
for r in obs:
    o = r["oracle_bytes_added"]
    print(f"    {r['event_id']:<12} {r['lane']:<6} {r['evidence_tier']:<9} "
          f"{r['timestamp_utc']}  bytes_added={o['bytes_added']:<6} "
          f"lines_added={o['lines_added']:<4} gap_seconds={r.get('gap_seconds')}")

mobo_local_bytes = sorted(
    [r for r in obs if r["repo"] == "mobo" and r["lane"] == "local"],
    key=lambda r: harness.ts(r),
)
print(harness.provenance(obs, mobo_local_bytes,
                         "X2: restrict x-source rows to mobo lane=local"))

# ================================================================ PART 4
print()
print("=" * 72)
print("PART 4 — substitute S1: role via actor_role, y = the literal")
print("         gap_seconds field, mobo-local recorded")
print("=" * 72)
a1 = [r for r in s3 if r.get("actor_role") == "oracle"]
print(harness.provenance(s3, a1, "S1a: actor_role == 'oracle' (mobo's role field)"))
a2 = [r for r in a1 if r.get("gap_seconds") is not None]
print(harness.provenance(a1, a2, "S1b: gap_seconds is not null"))
print(f"n (S1) = {len(a2)}")
print(f"gap_seconds value counts (S1): "
      f"{dict(Counter(r['gap_seconds'] for r in a2))}")
print(f"gap_seconds min={min(r['gap_seconds'] for r in a2)} "
      f"max={max(r['gap_seconds'] for r in a2)} "
      f"median={median([r['gap_seconds'] for r in a2])}")


def cum_bytes_before(t, key="bytes_added"):
    return sum(r["oracle_bytes_added"][key] for r in mobo_local_bytes
               if harness.ts(r) < t)


s1_pairs = [(cum_bytes_before(harness.ts(r)), r["gap_seconds"], r["event_id"])
            for r in sorted(a2, key=lambda r: harness.ts(r))]
print("per-event (cumulative bytes before event, gap_seconds):")
for x, y, lab in s1_pairs:
    print(f"   {lab:<12} x={x:<7} y={y}")
print("quartiles (S1):")
report_quartiles(s1_pairs, "gap_seconds")

# ================================================================ PART 5
print()
print("=" * 72)
print("PART 5 — substitute S2: dispatch->result duration reconstructed from")
print("         paired worker_dispatched / worker_result timestamps")
print("=" * 72)
DISP = re.compile(r"worker id=(oracle-\d+)")
RES = re.compile(r"WORKER_RESULT id=(oracle-\d+)")

disp, res = {}, {}
d_rows = [r for r in s3 if r.get("event_class") == "worker_dispatched"]
print(harness.provenance(s3, d_rows, "S2a: event_class == worker_dispatched"))
r_rows = [r for r in s3 if r.get("event_class") == "worker_result"]
print(harness.provenance(s3, r_rows, "S2b: event_class == worker_result"))

d_ok = [r for r in d_rows if DISP.search(r.get("notes") or "")]
print(harness.provenance(d_rows, d_ok, "S2c: dispatch notes carry 'worker id=oracle-<stamp>'"))
r_ok = [r for r in r_rows if RES.search(r.get("notes") or "")]
print(harness.provenance(r_rows, r_ok, "S2d: result notes carry 'WORKER_RESULT id=oracle-<stamp>'"))

for r in d_ok:
    disp.setdefault(DISP.search(r["notes"]).group(1), r)
for r in r_ok:
    res.setdefault(RES.search(r["notes"]).group(1), r)

matched = sorted(set(disp) & set(res))
print(harness.provenance(len(d_ok), len(matched),
                         "S2e: dispatch worker-id has a matching worker_result row"))
print(f"unmatched dispatch ids: {sorted(set(disp) - set(res))}")
print(f"unmatched result   ids: {sorted(set(res) - set(disp))}")

s2_pairs = []
print("per-pair (worker id, dispatch ts, result ts, duration_s, cumulative bytes before dispatch):")
for wid in sorted(matched, key=lambda w: harness.ts(disp[w])):
    td, tr = harness.ts(disp[wid]), harness.ts(res[wid])
    dur = (tr - td).total_seconds()
    x = cum_bytes_before(td)
    xl = cum_bytes_before(td, "lines_added")
    s2_pairs.append((x, dur, wid))
    print(f"   {wid}  {disp[wid]['event_id']}->{res[wid]['event_id']}  "
          f"{disp[wid]['timestamp_utc']} -> {res[wid]['timestamp_utc']}  "
          f"dur={dur:.0f}s  x_bytes={x}  x_lines={xl}")

print(f"n (S2) = {len(s2_pairs)}")
print("quartiles (S2):")
report_quartiles(s2_pairs, "duration_s")

# Same, with x = cumulative LINES added (the other key in the field).
s2_lines = [(cum_bytes_before(harness.ts(disp[w]), "lines_added"),
             (harness.ts(res[w]) - harness.ts(disp[w])).total_seconds(), w)
            for w in matched]
print("quartiles (S2, x = cumulative lines_added instead of bytes_added):")
report_quartiles(s2_lines, "duration_s")

# ================================================================ PART 6
print()
print("=" * 72)
print("PART 6 — gap_seconds field census on mobo-local recorded")
print("=" * 72)
gs = [r for r in s3 if r.get("gap_seconds") is not None]
print(harness.provenance(s3, gs, "G1: gap_seconds is not null (mobo-local recorded)"))
vals = [r["gap_seconds"] for r in gs]
print(f"n={len(vals)} min={min(vals)} max={max(vals)} median={median(vals)} "
      f"zeros={sum(1 for v in vals if v == 0)} nonzero={sum(1 for v in vals if v)}")
print(f"value counts: {dict(sorted(Counter(vals).items()))}")
print(f"by actor_role: {dict(Counter(r.get('actor_role') for r in gs))}")
print(f"by event_class: {dict(Counter(r.get('event_class') for r in gs))}")
print("the 7 nonzero-and-large (>30s) rows, for reference:")
for r in gs:
    if r["gap_seconds"] > 30:
        print(f"   {r['event_id']:<12} {r['timestamp_utc']} gap={r['gap_seconds']:<5} "
              f"actor={r.get('actor_role')} class={r.get('event_class')} "
              f"| {(r.get('notes') or '')[:70]}")
print("dispatch->result durations recomputed in PART 5 do NOT equal the "
      "gap_seconds field: every oracle dispatch/result row carries gap_seconds=0.")

# ================================================================ provenance
print()
print("=" * 72)
print("PROVENANCE LOG")
print("=" * 72)
print(harness.dump_provenance())
```

---

## 2. Raw output (verbatim)

```
HARNESS_VERSION = 1.0.1-frozen-20260826
EVENTS_PATH     = /home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/reconciled/events_unified.jsonl

[L0] harness.load() -> 1650 records

========================================================================
PART 1 — literal Q24 filter cascade (as written in the plan)
========================================================================
provenance: in=1650 out=616 dropped=1034 (L1: repo == mobo (Q24 lane spec: mobo only))
provenance: in=616 out=287 dropped=329 (L2: lane == local (the one lane with recorded gap_seconds))
provenance: in=287 out=200 dropped=87 (L3: evidence_tier == recorded (Q24 tier spec))
provenance: in=200 out=0 dropped=200 (L4: worker_role == 'oracle' (Q24 role spec))
provenance: in=0 out=0 dropped=0 (L5: gap_seconds is not null (y variable))
provenance: in=0 out=0 dropped=0 (L6: oracle_bytes_added is not null (x variable source))

QUALIFYING n (literal Q24) = 0
Per-quartile medians of gap_seconds (literal Q24):
   (no rows — nothing to quartile)

========================================================================
PART 2 — worker_role census (asked for explicitly)
========================================================================
mobo-local recorded rows: 200
  worker_role non-null   : 0
  worker_role value counts: {None: 200}
mobo rows (all lanes/tiers): 616
  worker_role value counts: {None: 616}
corpus-wide worker_role value counts: {None: 1524, 'oracle': 81, 'steward': 39, 'plan': 6}
worker_role non-null occurs only at (repo, lane, tier, role):
  ('anvil', 'local', 'derived', 'oracle') -> 13
  ('anvil', 'local', 'derived', 'steward') -> 6
  ('anvil', 'local', 'reconstructed', 'oracle') -> 9
  ('anvil', 'local', 'reconstructed', 'steward') -> 2
  ('anvil', 'local', 'recorded', 'oracle') -> 43
  ('anvil', 'local', 'recorded', 'steward') -> 25
  ('anvil', 'web', 'derived', 'oracle') -> 11
  ('anvil', 'web', 'derived', 'plan') -> 3
  ('anvil', 'web', 'derived', 'steward') -> 3
  ('anvil', 'web', 'reconstructed', 'oracle') -> 5
  ('anvil', 'web', 'reconstructed', 'plan') -> 3
  ('anvil', 'web', 'reconstructed', 'steward') -> 3

actor_role census on mobo-local recorded (the role field mobo DOES carry):
  {'driver': 110, 'oracle': 28, 'bot': 17, 'steward': 43, 'owner': 2}

========================================================================
PART 3 — oracle_bytes_added census (the x variable)
========================================================================
provenance: in=1650 out=14 dropped=1636 (X1: oracle_bytes_added is not null (corpus-wide))
  by (repo, lane, tier): {('mobo', 'local', 'derived'): 8, ('mobo', 'web', 'derived'): 6}
  by event_class       : {'ruling_issued': 14}
  by actor_role        : {'oracle': 14}
  gap_seconds non-null among them: 0
  field shape: dict with keys ['bytes_added', 'lines_added']
  the 14 rows:
    local-0011   local  derived   2026-08-20T09:01:17Z  bytes_added=8076   lines_added=56   gap_seconds=None
    local-0031   local  derived   2026-08-20T09:15:51Z  bytes_added=5349   lines_added=28   gap_seconds=None
    local-0073   local  derived   2026-08-20T10:44:30Z  bytes_added=5196   lines_added=40   gap_seconds=None
    local-0099   local  derived   2026-08-20T11:06:32Z  bytes_added=5513   lines_added=44   gap_seconds=None
    local-0158   local  derived   2026-08-20T12:09:51Z  bytes_added=3318   lines_added=21   gap_seconds=None
    local-0194   local  derived   2026-08-20T12:48:11Z  bytes_added=8455   lines_added=63   gap_seconds=None
    local-0221   local  derived   2026-08-20T13:00:46Z  bytes_added=7060   lines_added=43   gap_seconds=None
    local-0240   local  derived   2026-08-20T13:16:45Z  bytes_added=6739   lines_added=43   gap_seconds=None
    web-0054     web    derived   2026-08-20T10:30:28Z  bytes_added=4500   lines_added=36   gap_seconds=None
    web-0075     web    derived   2026-08-20T10:46:34Z  bytes_added=3307   lines_added=24   gap_seconds=None
    web-0095     web    derived   2026-08-20T11:03:12Z  bytes_added=4383   lines_added=28   gap_seconds=None
    web-0121     web    derived   2026-08-20T12:42:45Z  bytes_added=4048   lines_added=28   gap_seconds=None
    web-0145     web    derived   2026-08-20T13:17:18Z  bytes_added=3994   lines_added=29   gap_seconds=None
    web-0157     web    derived   2026-08-20T13:40:25Z  bytes_added=3496   lines_added=25   gap_seconds=None
provenance: in=14 out=8 dropped=6 (X2: restrict x-source rows to mobo lane=local)

========================================================================
PART 4 — substitute S1: role via actor_role, y = the literal
         gap_seconds field, mobo-local recorded
========================================================================
provenance: in=200 out=28 dropped=172 (S1a: actor_role == 'oracle' (mobo's role field))
provenance: in=28 out=21 dropped=7 (S1b: gap_seconds is not null)
n (S1) = 21
gap_seconds value counts (S1): {0: 21}
gap_seconds min=0 max=0 median=0
per-event (cumulative bytes before event, gap_seconds):
   local-0009   x=0       y=0
   local-0014   x=8076    y=0
   local-0015   x=8076    y=0
   local-0029   x=8076    y=0
   local-0035   x=13425   y=0
   local-0071   x=13425   y=0
   local-0076   x=18621   y=0
   local-0077   x=18621   y=0
   local-0080   x=18621   y=0
   local-0097   x=18621   y=0
   local-0103   x=24134   y=0
   local-0156   x=24134   y=0
   local-0163   x=27452   y=0
   local-0192   x=27452   y=0
   local-0199   x=35907   y=0
   local-0218   x=35907   y=0
   local-0226   x=42967   y=0
   local-0238   x=42967   y=0
   local-0243   x=49706   y=0
   local-0244   x=49706   y=0
   local-0247   x=49706   y=0
quartiles (S1):
   Q1: n=6 x_cum_bytes=[0..13425] median_gap_seconds=0.0 values=[0, 0, 0, 0, 0, 0]
   Q2: n=5 x_cum_bytes=[18621..24134] median_gap_seconds=0 values=[0, 0, 0, 0, 0]
   Q3: n=5 x_cum_bytes=[24134..35907] median_gap_seconds=0 values=[0, 0, 0, 0, 0]
   Q4: n=5 x_cum_bytes=[42967..49706] median_gap_seconds=0 values=[0, 0, 0, 0, 0]
   first-quartile median = 0.0
   last-quartile  median = 0
   ratio last/first = UNDEFINED (first-quartile median = 0.0)
   spearman rho = UNDEFINED (n<3 or a constant series)

========================================================================
PART 5 — substitute S2: dispatch->result duration reconstructed from
         paired worker_dispatched / worker_result timestamps
========================================================================
provenance: in=200 out=23 dropped=177 (S2a: event_class == worker_dispatched)
provenance: in=200 out=22 dropped=178 (S2b: event_class == worker_result)
provenance: in=23 out=8 dropped=15 (S2c: dispatch notes carry 'worker id=oracle-<stamp>')
provenance: in=22 out=8 dropped=14 (S2d: result notes carry 'WORKER_RESULT id=oracle-<stamp>')
provenance: in=8 out=8 dropped=0 (S2e: dispatch worker-id has a matching worker_result row)
unmatched dispatch ids: []
unmatched result   ids: []
per-pair (worker id, dispatch ts, result ts, duration_s, cumulative bytes before dispatch):
   oracle-20260820085541  local-0009->local-0015  2026-08-20T08:55:41Z -> 2026-08-20T09:01:52Z  dur=371s  x_bytes=0  x_lines=0
   oracle-20260820090923  local-0029->local-0033  2026-08-20T09:09:23Z -> 2026-08-20T09:16:22Z  dur=419s  x_bytes=8076  x_lines=56
   oracle-20260820104007  local-0071->local-0076  2026-08-20T10:40:07Z -> 2026-08-20T10:45:20Z  dur=313s  x_bytes=13425  x_lines=84
   oracle-20260820110210  local-0097->local-0100  2026-08-20T11:02:10Z -> 2026-08-20T11:07:05Z  dur=295s  x_bytes=18621  x_lines=124
   oracle-20260820120730  local-0156->local-0160  2026-08-20T12:07:30Z -> 2026-08-20T12:10:08Z  dur=158s  x_bytes=24134  x_lines=168
   oracle-20260820124249  local-0192->local-0196  2026-08-20T12:42:49Z -> 2026-08-20T12:48:33Z  dur=344s  x_bytes=27452  x_lines=189
   oracle-20260820125535  local-0218->local-0223  2026-08-20T12:55:35Z -> 2026-08-20T13:01:07Z  dur=332s  x_bytes=35907  x_lines=252
   oracle-20260820130552  local-0238->local-0243  2026-08-20T13:05:52Z -> 2026-08-20T13:17:00Z  dur=668s  x_bytes=42967  x_lines=295
n (S2) = 8
quartiles (S2):
   Q1: n=2 x_cum_bytes=[0..8076] median_duration_s=395.0 values=[371.0, 419.0]
   Q2: n=2 x_cum_bytes=[13425..18621] median_duration_s=304.0 values=[313.0, 295.0]
   Q3: n=2 x_cum_bytes=[24134..27452] median_duration_s=251.0 values=[158.0, 344.0]
   Q4: n=2 x_cum_bytes=[35907..42967] median_duration_s=500.0 values=[332.0, 668.0]
   first-quartile median = 395.0
   last-quartile  median = 500.0
   ratio last/first = 1.2658  (1.5x threshold -> < 1.5)
   spearman rho = 0.047619  sign = +
quartiles (S2, x = cumulative lines_added instead of bytes_added):
   Q1: n=2 x_cum_bytes=[0..56] median_duration_s=395.0 values=[371.0, 419.0]
   Q2: n=2 x_cum_bytes=[84..124] median_duration_s=304.0 values=[313.0, 295.0]
   Q3: n=2 x_cum_bytes=[168..189] median_duration_s=251.0 values=[158.0, 344.0]
   Q4: n=2 x_cum_bytes=[252..295] median_duration_s=500.0 values=[332.0, 668.0]
   first-quartile median = 395.0
   last-quartile  median = 500.0
   ratio last/first = 1.2658  (1.5x threshold -> < 1.5)
   spearman rho = 0.047619  sign = +

========================================================================
PART 6 — gap_seconds field census on mobo-local recorded
========================================================================
provenance: in=200 out=163 dropped=37 (G1: gap_seconds is not null (mobo-local recorded))
n=163 min=0 max=554 median=0 zeros=94 nonzero=69
value counts: {0: 94, 1: 29, 2: 7, 3: 12, 4: 3, 6: 5, 7: 6, 33: 1, 75: 1, 309: 1, 382: 1, 405: 1, 502: 1, 554: 1}
by actor_role: {'driver': 106, 'oracle': 21, 'steward': 34, 'owner': 2}
by event_class: {'other': 120, 'worker_dispatched': 23, 'worker_result': 13, 'operator_action': 2, 'check_failed': 5}
the 7 nonzero-and-large (>30s) rows, for reference:
   local-0046   2026-08-20T09:24:57Z gap=382   actor=driver class=other | run stop, exit code 0. | files_touched is empty and file_class is null
   local-0104   2026-08-20T11:08:20Z gap=75    actor=driver class=other | run stop, exit code 0. | files_touched is empty and file_class is null
   local-0255   2026-08-20T13:19:47Z gap=33    actor=driver class=check_failed | failing check names as logged: "plan"; check conclusions not fetched (
   local-0257   2026-08-20T13:26:32Z gap=405   actor=driver class=worker_result | fix-session report #1 for this run, 44 lines of prose appended verbati
   local-0264   2026-08-20T13:34:57Z gap=502   actor=driver class=worker_result | fix-session report #2 for this run, 21 lines of prose appended verbati
   local-0272   2026-08-20T13:44:14Z gap=554   actor=driver class=worker_result | fix-session report #3 for this run, 43 lines of prose appended verbati
   local-0279   2026-08-20T13:49:26Z gap=309   actor=driver class=worker_result | fix-session report #4 for this run, 42 lines of prose appended verbati
dispatch->result durations recomputed in PART 5 do NOT equal the gap_seconds field: every oracle dispatch/result row carries gap_seconds=0.

========================================================================
PROVENANCE LOG
========================================================================
provenance: in=1650 out=616 dropped=1034 (L1: repo == mobo (Q24 lane spec: mobo only))
provenance: in=616 out=287 dropped=329 (L2: lane == local (the one lane with recorded gap_seconds))
provenance: in=287 out=200 dropped=87 (L3: evidence_tier == recorded (Q24 tier spec))
provenance: in=200 out=0 dropped=200 (L4: worker_role == 'oracle' (Q24 role spec))
provenance: in=0 out=0 dropped=0 (L5: gap_seconds is not null (y variable))
provenance: in=0 out=0 dropped=0 (L6: oracle_bytes_added is not null (x variable source))
provenance: in=1650 out=14 dropped=1636 (X1: oracle_bytes_added is not null (corpus-wide))
provenance: in=14 out=8 dropped=6 (X2: restrict x-source rows to mobo lane=local)
provenance: in=200 out=28 dropped=172 (S1a: actor_role == 'oracle' (mobo's role field))
provenance: in=28 out=21 dropped=7 (S1b: gap_seconds is not null)
provenance: in=200 out=23 dropped=177 (S2a: event_class == worker_dispatched)
provenance: in=200 out=22 dropped=178 (S2b: event_class == worker_result)
provenance: in=23 out=8 dropped=15 (S2c: dispatch notes carry 'worker id=oracle-<stamp>')
provenance: in=22 out=8 dropped=14 (S2d: result notes carry 'WORKER_RESULT id=oracle-<stamp>')
provenance: in=8 out=8 dropped=0 (S2e: dispatch worker-id has a matching worker_result row)
provenance: in=200 out=163 dropped=37 (G1: gap_seconds is not null (mobo-local recorded))
```

---

## 3. Headline numbers

### 3a. The literal Q24 filter — n = 0

| step | in | out | dropped |
| --- | ---: | ---: | ---: |
| all records | — | 1650 | — |
| `repo == mobo` | 1650 | 616 | 1034 |
| `lane == local` | 616 | 287 | 329 |
| `evidence_tier == recorded` | 287 | 200 | 87 |
| **`worker_role == 'oracle'`** | 200 | **0** | **200** |
| `gap_seconds` non-null | 0 | 0 | 0 |

**Qualifying n (worker_role oracle, recorded tier, mobo local, non-null
`gap_seconds`) = 0.** Per-quartile medians of `gap_seconds`: none computable.
Rank correlation: none computable.

### 3b. `worker_role` census (explicitly requested)

- mobo-local recorded events carrying `worker_role` at all: **0 of 200**.
  Values occurring: `{None: 200}`.
- mobo events (all lanes, all tiers) carrying `worker_role`: **0 of 616**.
  Values occurring: `{None: 616}`.
- Corpus-wide: `{None: 1524, 'oracle': 81, 'steward': 39, 'plan': 6}` — every
  one of the 126 non-null `worker_role` values sits on an **anvil** record.
- `'oracle'` therefore appears on **0** mobo-local recorded events, i.e. fewer
  than the 4-event floor the brief names.
- The role field mobo rows *do* carry is `actor_role`. On the 200 mobo-local
  recorded rows: `{'driver': 110, 'steward': 43, 'oracle': 28, 'bot': 17,
  'owner': 2}`.

### 3c. `oracle_bytes_added` census (the x variable)

- Non-null on **14 of 1650** records — matching the plan's "n ≈ 14 rulings".
- All 14 are `event_class = ruling_issued`, `actor_role = oracle`, and
  **`evidence_tier = derived`** — none is `recorded`.
- Split: 8 `mobo/local/derived`, 6 `mobo/web/derived`.
- `gap_seconds` is null on **all 14**.
- Field shape is a dict `{bytes_added, lines_added}`, not a scalar.

The x variable and the y variable never co-occur on any single record:
`oracle_bytes_added` lives only on derived-tier rows, `gap_seconds` only on
recorded-tier rows. The literal Q24 join is empty for that reason as well as
for the missing `worker_role`.

### 3d. Substitute S1 — role via `actor_role`, y = the literal `gap_seconds` field

Filter: mobo, lane local, tier recorded, `actor_role == 'oracle'`,
`gap_seconds` non-null. x = running sum of `bytes_added` over the 8
mobo-local derived oracle rulings strictly preceding each event.

**n (S1) = 21.** Every one of the 21 has `gap_seconds = 0`
(value counts `{0: 21}`; min 0, max 0, median 0).

| quartile | n | x range (cum. bytes) | median `gap_seconds` |
| --- | ---: | --- | ---: |
| Q1 | 6 | 0 – 13425 | 0 |
| Q2 | 5 | 18621 – 24134 | 0 |
| Q3 | 5 | 24134 – 35907 | 0 |
| Q4 | 5 | 42967 – 49706 | 0 |

- last/first ratio: **UNDEFINED** (first-quartile median is 0).
- Spearman rho: **UNDEFINED** (y is constant, so it has no rank ordering).

### 3e. Substitute S2 — dispatch→result duration reconstructed from timestamps

`gap_seconds` on these rows is not the dispatch→result interval (§3f), so the
interval was recomputed from the two rows' own `timestamp_utc` values. Pairing
key: `worker id=oracle-<stamp>` in a `worker_dispatched` note against
`WORKER_RESULT id=oracle-<stamp>` in a `worker_result` note, both mobo-local
recorded. 8 dispatches, 8 results, **8 matched pairs, 0 unmatched on either
side.** x = running sum of `bytes_added` over mobo-local derived oracle
rulings strictly before the dispatch timestamp.

| worker id | rows | dispatch → result | duration (s) | cum. bytes before |
| --- | --- | --- | ---: | ---: |
| oracle-20260820085541 | local-0009→local-0015 | 08:55:41 → 09:01:52 | 371 | 0 |
| oracle-20260820090923 | local-0029→local-0033 | 09:09:23 → 09:16:22 | 419 | 8076 |
| oracle-20260820104007 | local-0071→local-0076 | 10:40:07 → 10:45:20 | 313 | 13425 |
| oracle-20260820110210 | local-0097→local-0100 | 11:02:10 → 11:07:05 | 295 | 18621 |
| oracle-20260820120730 | local-0156→local-0160 | 12:07:30 → 12:10:08 | 158 | 24134 |
| oracle-20260820124249 | local-0192→local-0196 | 12:42:49 → 12:48:33 | 344 | 27452 |
| oracle-20260820125535 | local-0218→local-0223 | 12:55:35 → 13:01:07 | 332 | 35907 |
| oracle-20260820130552 | local-0238→local-0243 | 13:05:52 → 13:17:00 | 668 | 42967 |

**n (S2) = 8** — two events per quartile, so each "median" is the mean of two
values.

| quartile | n | x range (cum. bytes) | durations (s) | median (s) |
| --- | ---: | --- | --- | ---: |
| Q1 | 2 | 0 – 8076 | 371, 419 | **395.0** |
| Q2 | 2 | 13425 – 18621 | 313, 295 | 304.0 |
| Q3 | 2 | 24134 – 27452 | 158, 344 | 251.0 |
| Q4 | 2 | 35907 – 42967 | 332, 668 | **500.0** |

- **last-quartile median / first-quartile median = 500.0 / 395.0 = 1.2658**
  (the 1.5× threshold: 1.2658 **< 1.5**).
- **Spearman rho = +0.047619, sign = POSITIVE** (n = 8; Σd² = 80,
  rho = 1 − 6·80/(8·63)).
- Repeating with x = cumulative `lines_added` instead of `bytes_added` gives
  the identical partition and the identical numbers (ratio 1.2658,
  rho = +0.047619), because both keys rank the 8 dispatches in the same order.

Note of fact: because the 8 oracle rulings and the 8 dispatches interleave
strictly in time, cumulative bytes is monotone increasing in dispatch time
here — ranking by x is identical to ranking by wall-clock order.

### 3f. `gap_seconds` field census on mobo-local recorded

n = 163 non-null of 200. min 0, max 554, median 0; 94 zeros, 69 non-zero.
Value counts: `{0: 94, 1: 29, 2: 7, 3: 12, 4: 3, 6: 5, 7: 6, 33: 1, 75: 1,
309: 1, 382: 1, 405: 1, 502: 1, 554: 1}`. By actor_role:
`{driver: 106, steward: 34, oracle: 21, owner: 2}`. All 7 values above 30 s sit
on `actor_role = driver` rows (run stops, a check failure, four fix-session
reports). All 21 `actor_role = oracle` rows carry `gap_seconds = 0`, while the
same rows' own timestamps give dispatch→result intervals of 158–668 s — so the
field is not the dispatch→result duration the plan's "Reads" line describes.

---

## 4. Provenance

```
provenance: in=1650 out=616 dropped=1034 (L1: repo == mobo (Q24 lane spec: mobo only))
provenance: in=616 out=287 dropped=329 (L2: lane == local (the one lane with recorded gap_seconds))
provenance: in=287 out=200 dropped=87 (L3: evidence_tier == recorded (Q24 tier spec))
provenance: in=200 out=0 dropped=200 (L4: worker_role == 'oracle' (Q24 role spec))
provenance: in=0 out=0 dropped=0 (L5: gap_seconds is not null (y variable))
provenance: in=0 out=0 dropped=0 (L6: oracle_bytes_added is not null (x variable source))
provenance: in=1650 out=14 dropped=1636 (X1: oracle_bytes_added is not null (corpus-wide))
provenance: in=14 out=8 dropped=6 (X2: restrict x-source rows to mobo lane=local)
provenance: in=200 out=28 dropped=172 (S1a: actor_role == 'oracle' (mobo's role field))
provenance: in=28 out=21 dropped=7 (S1b: gap_seconds is not null)
provenance: in=200 out=23 dropped=177 (S2a: event_class == worker_dispatched)
provenance: in=200 out=22 dropped=178 (S2b: event_class == worker_result)
provenance: in=23 out=8 dropped=15 (S2c: dispatch notes carry 'worker id=oracle-<stamp>')
provenance: in=22 out=8 dropped=14 (S2d: result notes carry 'WORKER_RESULT id=oracle-<stamp>')
provenance: in=8 out=8 dropped=0 (S2e: dispatch worker-id has a matching worker_result row)
provenance: in=200 out=163 dropped=37 (G1: gap_seconds is not null (mobo-local recorded))
```

---

## 5. Data limits — what dropped and why

**Marked SMALL-n.** The plan flags Q24 as "partial by sample size, n ≈ 14
rulings, the author requires it be reported as a small-n result either way".
The realised samples are smaller still: **0** on the literal filter, **21** on
substitute S1 (all y identical), **8** on substitute S2.

1. **`worker_role` is anvil-only.** It is null on all 616 mobo records, so the
   plan's role predicate empties the mobo-local recorded set (200 → 0). This is
   the binding drop. mobo's role information lives in `actor_role`, which is a
   different field with a different vocabulary (`driver`, `bot`, `owner` appear
   there and never in `worker_role`); the substitution is stated here, not made
   silently.
2. **`oracle_bytes_added` is derived-tier only.** All 14 non-null rows are
   `evidence_tier = derived`; the recorded tier carries none. The plan's
   "recorded-tier … restricted to worker_role = oracle" set therefore cannot
   contain the x variable under any role field. Mixing tiers to build x was
   done explicitly in S1/S2 (x from derived rows, y from recorded rows) and is
   noted as a tier crossing.
3. **Lane restriction cost 6 of the 14 x rows.** 8 of the 14 rulings are
   `mobo/local`, 6 are `mobo/web`. Per the plan's "mobo local only" line the
   6 web rulings were excluded from the running sum (provenance line X2).
   Including them would change x, and the web lane has no `gap_seconds` at all.
4. **`gap_seconds` is not the dispatch→result interval.** §3f: all 21
   oracle-role rows carry 0, and 94 of 163 values corpus-wide are 0, while the
   dispatch and result rows' own timestamps are 158–668 s apart. S1 therefore
   yields a constant y — no quartile ratio and no rank correlation exist for
   it. S2 recomputes the interval from `timestamp_utc` via `harness.ts()`.
5. **Quartiles of n = 8 hold 2 events each.** Each S2 quartile "median" is the
   mean of two observations. Q3 spans 158 s and 344 s; a single re-pairing
   would move its median by ~90 s. With n = 8, Spearman rho = +0.047619 is one
   d²-unit from several neighbouring values.
6. **Tier drift is not in play.** All S2 rows are recorded-tier machine-log
   rows in the same lane; the +194 s / +228 s / +5841 s ledger-vs-machine drift
   from `preflight-calibration.md` affects ledger lanes only and no ledger row
   entered this query.
7. **Id coverage is not in play.** Q24 joins on worker-id strings inside
   `notes` and on timestamps, not on `ids_referenced`; the recorded tier's
   ~0.7 % id coverage did not bite. `harness.ids_for()` / `key_for()` were not
   needed and were not used.
8. **Harness gap (noted per the contract, not patched):** the harness has no
   helper for pairing `worker_dispatched` to `worker_result`, and none for
   reading the dict-shaped `oracle_bytes_added`. Both were computed downstream
   of `harness.load()` in the query code above; all timestamp parsing still
   goes through `harness.ts()` and all filters through `harness.provenance()`.

### Surviving n per group

| group | n |
| --- | ---: |
| literal Q24 (worker_role=oracle, recorded, mobo local, gap_seconds non-null) | **0** |
| mobo-local recorded rows carrying any `worker_role` | **0** (of 200) |
| S1: actor_role=oracle, recorded, mobo local, gap_seconds non-null | **21** |
| S2: matched oracle dispatch→result pairs, recorded, mobo local | **8** |
| x-source: `oracle_bytes_added` non-null, mobo local | **8** (of 14 corpus-wide) |
