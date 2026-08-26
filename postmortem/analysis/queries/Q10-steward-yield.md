# Q10 — mobo STEWARD `pr_number` yield by quartile of cumulative `oracle_bytes_added`

**Query id:** Q10
**Serves:** H008 (AGENT-ROUND2 H8, `SHARP`)
**Repo / lanes:** `find_best_mobo` (`repo == "mobo"`), all mobo lanes.
**Harness:** `postmortem/analysis/harness.py`, `HARNESS_VERSION = 1.0.1-frozen-20260826`.
**Script on disk:** `postmortem/analysis/q10.py` (run with `python3 q10.py` from `postmortem/analysis/`).

Numbers and provenance only. No verdict is offered here; the confirm/falsify
conditions of H008 are for the ruling agent.

## What the plan asked for, and the two definitional forks it left open

The plan line is: *"order mobo STEWARD dispatch events by `timestamp_utc`;
running sum of `oracle_bytes_added` for the lane; assign each dispatch to a
quartile of that running sum; compute the non-null `pr_number` rate per
quartile."* Two things are not pinned by that text, so both are reported
rather than silently chosen:

**Fork 1 — what counts as a "STEWARD dispatch event".** `phase == "STEWARD"`
selects 78 mobo rows, of which only 18 carry `event_class ==
"worker_dispatched"`. Three definitions are computed:

| def | rule | n |
| --- | --- | ---: |
| **D1 (primary)** | `phase == "STEWARD"` AND `event_class == "worker_dispatched"` — the literal dispatch row | 18 |
| D2 (sensitivity) | every `phase == "STEWARD"` row treated as a dispatch event | 78 |
| D3 (sensitivity) | *dispatch episode*: each D1 row plus every later `phase == "STEWARD"` row in the same lane up to that lane's next D1 row; the episode is pr-bearing if **any** member row carries a non-null `pr_number`. 1:1 with D1, same x, different y | 18 |

D1 is primary because it is the only definition that reads the field the plan
names (`pr_number`) on the row the plan names (a dispatch). D3 is included
because under D1 the `pr_number` field is **null on every single dispatch row**
(see below), so a strict reading makes the y-variable constant; D3 is the
nearest field-literal way to ask "did a PR come out of this dispatch" without
inventing a join. D3's episode construction is a **stated judgment of this
worker**, not something the corpus encodes.

**Fork 2 — how the quartile is cut.** "Quartile of that running sum" can mean
quartiles of the cumulative-bytes *value* (heavy ties: only 11–12 distinct
values) or an equal-count split of the time-ordered dispatch list. Both are
reported for every definition:

* **Binning A** — quartile boundaries are the 25/50/75th percentiles of the
  cumulative-bytes values across that definition's dispatch set
  (`statistics.quantiles(..., n=4, method="inclusive")`, i.e. linear
  interpolation); bin = `v<=q25 -> Q1`, `<=q50 -> Q2`, `<=q75 -> Q3`, else Q4.
  Bin sizes are unequal because of ties.
* **Binning B** — the time-ordered dispatch list split into four equal-count
  groups.

Cumulative bytes are summed **per lane** (`oracle_bytes_added.bytes_added` of
that lane's ruling commits at or before the dispatch's timestamp), as the claim
requires; the quartile boundaries are then cut over the **pooled** mobo set,
since the plan gives no lane split. The single `ledger-local` STEWARD row (D2
only) is charged the `local` lane's cumulative stream via the harness's own
`_MOBO_LANE_PAIR` mapping — flagged, not silent.

## Headline numbers

* `oracle_bytes_added` is present on **14** mobo rows only, all `event_class ==
  "ruling_issued"`, `evidence_tier == "derived"`: **8 in lane `local`**
  (cumulative total 49 706 bytes) and **6 in lane `web`** (cumulative total
  23 728 bytes). These 14 points are the entire x-axis.
* **STEWARD rows dropped for null `timestamp_utc`: 0** (78 of 78 survive).
  Bytes-bearing rows dropped for null timestamp: 0 (14 of 14 survive).
* **The binning does NOT degenerate on the x side:** 0 of 18 (D1) and 0 of 78
  (D2) STEWARD dispatches precede the first bytes-bearing ruling in their own
  lane. Every dispatch has a strictly positive cumulative sum (min 4 500, max
  35 907).
* **The y-variable degenerates under the primary definition:** `pr_number` is
  **null on all 18** D1 dispatch rows. Only **2 of the 78** `phase == "STEWARD"`
  mobo rows carry a non-null `pr_number` at all — `web-0067` (PR 85,
  `ruling_issued`, 10:39:00Z) and `web-0112` (PR 108, `check_failed`,
  11:34:46Z), both lane `web`, both `reconstructed` tier. For scale, 207 of 616
  mobo rows overall carry a non-null `pr_number`.

### D1 (primary) — quartile boundaries and rates

Boundaries in cumulative bytes: **q25 = 12 498.8, q50 (median) = 16 238.0,
q75 = 24 134.0**; range [4 500, 35 907], 11 distinct values.

| binning | Q1 | Q2 | Q3 | Q4 |
| --- | --- | --- | --- | --- |
| A — n / non-null / rate | 5 / 0 / **0.0000** | 5 / 0 / **0.0000** | 5 / 0 / **0.0000** | 3 / 0 / **0.0000** |
| A — cum-bytes range | [4 500, 12 190] | [13 425, 16 238] | [18 621, 24 134] | [27 452, 35 907] |
| A — lanes | local 1, web 4 | local 3, web 2 | local 4, web 1 | local 3 |
| B — n / non-null / rate | 5 / 0 / **0.0000** | 4 / 0 / **0.0000** | 5 / 0 / **0.0000** | 4 / 0 / **0.0000** |

**Rate sequence Q1..Q4 (D1, binning A): `[0.0000, 0.0000, 0.0000, 0.0000]`.**
Non-increasing: True. Strictly decreasing: False. Q1 rate is 0.0, so the
"Q4 < 0.5 x Q1" ratio is **undefined** (0.0 < 0.0 is false).
Binning B gives the identical sequence `[0.0000, 0.0000, 0.0000, 0.0000]`.

### D2 (sensitivity, all 78 STEWARD rows)

Boundaries: q25 = 13 425.0, q50 = 19 426.5, q75 = 24 134.0; 12 distinct values.

| binning | Q1 | Q2 | Q3 | Q4 | sequence | non-incr. | strict | Q4 < 0.5xQ1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 31 / 2 / 0.0645 | 8 / 0 / 0.0000 | 25 / 0 / 0.0000 | 14 / 0 / 0.0000 | `[0.0645, 0.0000, 0.0000, 0.0000]` | True | False | True (0.0000 < 0.0323) |
| B | 20 / 1 / 0.0500 | 19 / 1 / 0.0526 | 20 / 0 / 0.0000 | 19 / 0 / 0.0000 | `[0.0500, 0.0526, 0.0000, 0.0000]` | False | False | True (0.0000 < 0.0250) |

D2 binning A cum-bytes ranges: Q1 [4 500, 13 425], Q2 [16 238, 18 621],
Q3 [20 232, 24 134], Q4 [27 452, 35 907].

### D3 (sensitivity, dispatch episodes)

Same x and same boundaries as D1 (q25 = 12 498.8, q50 = 16 238.0, q75 = 24 134.0).

| binning | Q1 | Q2 | Q3 | Q4 | sequence | non-incr. | strict | Q4 < 0.5xQ1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 5 / 2 / 0.4000 | 5 / 0 / 0.0000 | 5 / 0 / 0.0000 | 3 / 0 / 0.0000 | `[0.4000, 0.0000, 0.0000, 0.0000]` | True | False | True (0.0000 < 0.2000) |
| B | 5 / 1 / 0.2000 | 4 / 0 / 0.0000 | 5 / 1 / 0.2000 | 4 / 0 / 0.0000 | `[0.2000, 0.0000, 0.2000, 0.0000]` | False | False | True (0.0000 < 0.1000) |

Both D3 non-null episodes are lane `web` and both sit in Q1 under binning A.

## Query code

```python
#!/usr/bin/env python3
"""Q10 — mobo STEWARD pr_number yield by quartile of cumulative oracle_bytes_added (H008)."""

import sys, statistics, collections
sys.path.insert(0, "/home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/analysis")
import harness

print(f"HARNESS_VERSION = {harness.HARNESS_VERSION}")

rows = harness.load()
print(f"loaded {len(rows)} records")

# ---- 1. mobo only -------------------------------------------------------
mobo = [r for r in rows if r["repo"] == "mobo"]
print(harness.provenance(rows, mobo, "repo == 'mobo' (find_best_mobo)"))

# ---- 2. the oracle-prose axis: mobo ruling commits carrying bytes -------
bytes_rows = [r for r in mobo if r.get("oracle_bytes_added") is not None]
print(harness.provenance(mobo, bytes_rows,
                         "oracle_bytes_added is not null (mobo ruling commits)"))
bytes_ts_ok = [r for r in bytes_rows if harness.ts(r) is not None]
print(harness.provenance(bytes_rows, bytes_ts_ok,
                         "bytes-bearing rows with non-null timestamp_utc"))

print("\n--- oracle_bytes_added carriers (the x-axis increments) ---")
by_lane_bytes = collections.defaultdict(list)
for r in sorted(bytes_ts_ok, key=harness.ts):
    b = r["oracle_bytes_added"]["bytes_added"]
    by_lane_bytes[r["lane"]].append((harness.ts(r), b, r["event_id"]))
for lane in sorted(by_lane_bytes):
    tot = 0
    for t, b, eid in by_lane_bytes[lane]:
        tot += b
        print(f"  {lane:6s} {t:%H:%M:%S} {eid:12s} bytes_added={b:6d} cum={tot:6d}")
    print(f"  {lane:6s} TOTAL n={len(by_lane_bytes[lane])} cum_bytes={tot}")

def cum_bytes(lane_key, t):
    """Running sum of bytes_added in that lane at (and including) time t."""
    return sum(b for (bt, b, _) in by_lane_bytes.get(lane_key, []) if bt <= t)

# mobo lane pairing (harness._MOBO_LANE_PAIR): ledger lanes read their run
# lane's stream; bytes exist only on lanes 'local' and 'web'.
PAIR = dict(harness._MOBO_LANE_PAIR)

# ---- 3. STEWARD rows ----------------------------------------------------
steward = [r for r in mobo if r.get("phase") == "STEWARD"]
print(harness.provenance(mobo, steward, "phase == 'STEWARD'"))
steward_ts = [r for r in steward if harness.ts(r) is not None]
print(harness.provenance(steward, steward_ts,
                         "STEWARD rows with non-null timestamp_utc"))
print(f"\nSTEWARD rows dropped for null timestamp_utc: "
      f"{len(steward) - len(steward_ts)}")
print("STEWARD rows by (lane, event_class):")
for k, n in sorted(collections.Counter(
        (r["lane"], r.get("event_class")) for r in steward_ts).items()):
    print(f"  {k}: {n}")

# ---- 4. three dispatch definitions --------------------------------------
# D1 (primary, literal): a STEWARD dispatch event = event_class 'worker_dispatched'.
D1 = [r for r in steward_ts if r.get("event_class") == "worker_dispatched"]
print(harness.provenance(steward_ts, D1,
                         "D1: event_class == 'worker_dispatched' (literal dispatch row)"))

# D2 (widest): every STEWARD-phase row treated as a dispatch event.
D2 = list(steward_ts)
print(harness.provenance(steward_ts, D2, "D2: all STEWARD rows kept (no event_class filter)"))

# D3 (episode): each D1 row plus every later STEWARD row in the same lane up to
# the next D1 row in that lane; the episode counts as pr-bearing if ANY of its
# rows carries a non-null pr_number. Same n as D1, different y.
D3 = []
for lane in sorted({r["lane"] for r in D1}):
    lane_disp = sorted([r for r in D1 if r["lane"] == lane], key=harness.ts)
    lane_all = sorted([r for r in steward_ts if r["lane"] == lane], key=harness.ts)
    for i, d in enumerate(lane_disp):
        t0 = harness.ts(d)
        t1 = harness.ts(lane_disp[i + 1]) if i + 1 < len(lane_disp) else None
        members = [r for r in lane_all
                   if harness.ts(r) >= t0 and (t1 is None or harness.ts(r) < t1)]
        prs = [r.get("pr_number") for r in members if r.get("pr_number") is not None]
        D3.append({"lane": lane, "ts": t0, "event_id": d["event_id"],
                   "n_members": len(members),
                   "pr_number": prs[0] if prs else None})
print(harness.provenance(D1, D3, "D3: dispatch episodes built from D1 rows (1:1)"))

# ---- 5. quartile binning ------------------------------------------------
def q_bounds(vals):
    return statistics.quantiles(sorted(vals), n=4, method="inclusive")

def bin_by_value(v, b):
    if v <= b[0]:
        return 1
    if v <= b[1]:
        return 2
    if v <= b[2]:
        return 3
    return 4

def report(name, items):
    """items: list of dicts with keys lane, ts, event_id, pr_number."""
    print(f"\n{'='*72}\n{name}  (n={len(items)})\n{'='*72}")
    for it in items:
        it["cum"] = cum_bytes(PAIR.get(it["lane"], it["lane"]), it["ts"])
    items = sorted(items, key=lambda x: x["ts"])
    print(" # lane   time     event_id     cum_bytes  pr_number")
    for i, it in enumerate(items, 1):
        print(f"{i:2d} {it['lane']:6s} {it['ts']:%H:%M:%S} {it['event_id']:18s} "
              f"{it['cum']:8d}  {it['pr_number']}")
    n_zero = sum(1 for it in items if it["cum"] == 0)
    print(f"dispatches preceding ANY bytes in their lane (cum==0): {n_zero} / {len(items)}")

    vals = [it["cum"] for it in items]
    b = q_bounds(vals)
    print(f"cum_bytes: min={min(vals)} max={max(vals)} "
          f"distinct={len(set(vals))}")
    print(f"quartile boundaries (inclusive/linear-interp percentiles) "
          f"q25={b[0]:.1f} q50(median)={b[1]:.1f} q75={b[2]:.1f}")

    for label, assign in (
        ("BINNING A — quartile of the cumulative-bytes VALUE",
         lambda items: [(it, bin_by_value(it["cum"], b)) for it in items]),
        ("BINNING B — equal-count split of the time-ordered dispatch list",
         lambda items: [(it, min(4, 1 + (i * 4) // len(items)))
                        for i, it in enumerate(items)]),
    ):
        print(f"\n{label}")
        assigned = assign(items)
        rates = []
        print("  quartile  n  non-null pr_number  rate   cum_bytes range")
        for q in (1, 2, 3, 4):
            grp = [it for it, qq in assigned if qq == q]
            k = sum(1 for it in grp if it["pr_number"] is not None)
            rate = (k / len(grp)) if grp else None
            rates.append(rate)
            rng = (f"[{min(it['cum'] for it in grp)}, "
                   f"{max(it['cum'] for it in grp)}]") if grp else "-"
            lanes = collections.Counter(it["lane"] for it in grp)
            print(f"  Q{q}  n={len(grp):2d}  non_null={k:2d}  "
                  f"rate={'None' if rate is None else f'{rate:.4f}'}  {rng}  "
                  f"lanes={dict(lanes)}")
        seq = ", ".join("None" if r is None else f"{r:.4f}" for r in rates)
        print(f"  rate sequence Q1..Q4: [{seq}]")
        rr = [r for r in rates if r is not None]
        mono = (len(rr) == 4 and all(rr[i] >= rr[i + 1] for i in range(3)))
        strict = (len(rr) == 4 and all(rr[i] > rr[i + 1] for i in range(3)))
        print(f"  non-increasing across Q1..Q4: {mono}   strictly decreasing: {strict}")
        if len(rr) == 4:
            if rr[0] == 0:
                print("  Q4 vs 0.5*Q1: Q1 rate is 0.0 — ratio undefined; "
                      f"Q4={rr[3]:.4f}, 0.5*Q1=0.0")
            else:
                print(f"  Q4={rr[3]:.4f}  0.5*Q1={0.5*rr[0]:.4f}  "
                      f"Q4 < 0.5*Q1: {rr[3] < 0.5*rr[0]}")

def as_items(rs):
    return [{"lane": r["lane"], "ts": harness.ts(r), "event_id": r["event_id"],
             "pr_number": r.get("pr_number")} for r in rs]

report("D1 (PRIMARY) — phase=STEWARD AND event_class=worker_dispatched", as_items(D1))
report("D2 (SENSITIVITY) — every phase=STEWARD row", as_items(D2))
report("D3 (SENSITIVITY) — dispatch episodes (D1 row + its trailing STEWARD rows)", D3)

# ---- 6. context: where non-null pr_number sits on mobo STEWARD rows -----
print(f"\n{'='*72}\ncontext\n{'='*72}")
pr_rows = [r for r in steward_ts if r.get("pr_number") is not None]
print(f"mobo STEWARD rows with non-null pr_number: {len(pr_rows)} of {len(steward_ts)}")
for r in sorted(pr_rows, key=harness.ts):
    print(f"  {r['event_id']:12s} {r['lane']:6s} {r['timestamp_utc']} "
          f"class={r.get('event_class')} actor={r.get('actor_role')} "
          f"pr={r['pr_number']} tier={r['evidence_tier']}")
print("mobo pr_number non-null over ALL mobo rows: "
      f"{sum(1 for r in mobo if r.get('pr_number') is not None)} of {len(mobo)}")
print("tier composition of D1: "
      f"{dict(collections.Counter(r['evidence_tier'] for r in D1))}")
print("tier composition of D2: "
      f"{dict(collections.Counter(r['evidence_tier'] for r in D2))}")

print(f"\n{'='*72}\nPROVENANCE\n{'='*72}")
print(harness.dump_provenance())
```

## Raw output (verbatim)

```
HARNESS_VERSION = 1.0.1-frozen-20260826
loaded 1650 records
provenance: in=1650 out=616 dropped=1034 (repo == 'mobo' (find_best_mobo))
provenance: in=616 out=14 dropped=602 (oracle_bytes_added is not null (mobo ruling commits))
provenance: in=14 out=14 dropped=0 (bytes-bearing rows with non-null timestamp_utc)

--- oracle_bytes_added carriers (the x-axis increments) ---
  local  09:01:17 local-0011   bytes_added=  8076 cum=  8076
  local  09:15:51 local-0031   bytes_added=  5349 cum= 13425
  local  10:44:30 local-0073   bytes_added=  5196 cum= 18621
  local  11:06:32 local-0099   bytes_added=  5513 cum= 24134
  local  12:09:51 local-0158   bytes_added=  3318 cum= 27452
  local  12:48:11 local-0194   bytes_added=  8455 cum= 35907
  local  13:00:46 local-0221   bytes_added=  7060 cum= 42967
  local  13:16:45 local-0240   bytes_added=  6739 cum= 49706
  local  TOTAL n=8 cum_bytes=49706
  web    10:30:28 web-0054     bytes_added=  4500 cum=  4500
  web    10:46:34 web-0075     bytes_added=  3307 cum=  7807
  web    11:03:12 web-0095     bytes_added=  4383 cum= 12190
  web    12:42:45 web-0121     bytes_added=  4048 cum= 16238
  web    13:17:18 web-0145     bytes_added=  3994 cum= 20232
  web    13:40:25 web-0157     bytes_added=  3496 cum= 23728
  web    TOTAL n=6 cum_bytes=23728
provenance: in=616 out=78 dropped=538 (phase == 'STEWARD')
provenance: in=78 out=78 dropped=0 (STEWARD rows with non-null timestamp_utc)

STEWARD rows dropped for null timestamp_utc: 0
STEWARD rows by (lane, event_class):
  ('ledger-local', 'operator_action'): 1
  ('local', 'other'): 32
  ('local', 'worker_dispatched'): 11
  ('local', 'worker_result'): 10
  ('web', 'check_failed'): 3
  ('web', 'operator_action'): 3
  ('web', 'plan_written'): 5
  ('web', 'ruling_issued'): 3
  ('web', 'uncertainty_opened'): 1
  ('web', 'worker_dispatched'): 7
  ('web', 'worker_result'): 2
provenance: in=78 out=18 dropped=60 (D1: event_class == 'worker_dispatched' (literal dispatch row))
provenance: in=78 out=78 dropped=0 (D2: all STEWARD rows kept (no event_class filter))
provenance: in=18 out=18 dropped=0 (D3: dispatch episodes built from D1 rows (1:1))

========================================================================
D1 (PRIMARY) — phase=STEWARD AND event_class=worker_dispatched  (n=18)
========================================================================
 # lane   time     event_id     cum_bytes  pr_number
 1 local  09:03:58 local-0019             8076  None
 2 local  09:18:32 local-0039            13425  None
 3 local  09:18:35 local-0045            13425  None
 4 local  10:29:28 local-0057            13425  None
 5 web    10:34:00 web-0064               4500  None
 6 local  10:48:05 local-0085            18621  None
 7 web    10:49:00 web-0080               7807  None
 8 web    11:06:00 web-0102              12190  None
 9 local  11:25:53 local-0114            24134  None
10 web    11:27:00 web-0109              12190  None
11 local  11:39:15 local-0128            24134  None
12 local  11:53:09 local-0142            24134  None
13 local  12:11:44 local-0168            27452  None
14 local  12:23:26 local-0180            27452  None
15 web    12:47:00 web-0128              16238  None
16 local  12:50:10 local-0204            35907  None
17 web    13:00:00 web-0134              16238  None
18 web    13:23:00 web-0150              20232  None
dispatches preceding ANY bytes in their lane (cum==0): 0 / 18
cum_bytes: min=4500 max=35907 distinct=11
quartile boundaries (inclusive/linear-interp percentiles) q25=12498.8 q50(median)=16238.0 q75=24134.0

BINNING A — quartile of the cumulative-bytes VALUE
  quartile  n  non-null pr_number  rate   cum_bytes range
  Q1  n= 5  non_null= 0  rate=0.0000  [4500, 12190]  lanes={'local': 1, 'web': 4}
  Q2  n= 5  non_null= 0  rate=0.0000  [13425, 16238]  lanes={'local': 3, 'web': 2}
  Q3  n= 5  non_null= 0  rate=0.0000  [18621, 24134]  lanes={'local': 4, 'web': 1}
  Q4  n= 3  non_null= 0  rate=0.0000  [27452, 35907]  lanes={'local': 3}
  rate sequence Q1..Q4: [0.0000, 0.0000, 0.0000, 0.0000]
  non-increasing across Q1..Q4: True   strictly decreasing: False
  Q4 vs 0.5*Q1: Q1 rate is 0.0 — ratio undefined; Q4=0.0000, 0.5*Q1=0.0

BINNING B — equal-count split of the time-ordered dispatch list
  quartile  n  non-null pr_number  rate   cum_bytes range
  Q1  n= 5  non_null= 0  rate=0.0000  [4500, 13425]  lanes={'local': 4, 'web': 1}
  Q2  n= 4  non_null= 0  rate=0.0000  [7807, 24134]  lanes={'local': 2, 'web': 2}
  Q3  n= 5  non_null= 0  rate=0.0000  [12190, 27452]  lanes={'web': 1, 'local': 4}
  Q4  n= 4  non_null= 0  rate=0.0000  [16238, 35907]  lanes={'web': 3, 'local': 1}
  rate sequence Q1..Q4: [0.0000, 0.0000, 0.0000, 0.0000]
  non-increasing across Q1..Q4: True   strictly decreasing: False
  Q4 vs 0.5*Q1: Q1 rate is 0.0 — ratio undefined; Q4=0.0000, 0.5*Q1=0.0

========================================================================
D2 (SENSITIVITY) — every phase=STEWARD row  (n=78)
========================================================================
 # lane   time     event_id     cum_bytes  pr_number
 1 local  09:03:58 local-0018             8076  None
 2 local  09:03:58 local-0019             8076  None
 3 local  09:07:47 local-0023             8076  None
 4 local  09:18:32 local-0038            13425  None
 5 local  09:18:32 local-0039            13425  None
 6 local  09:18:32 local-0040            13425  None
 7 local  09:18:32 local-0041            13425  None
 8 local  09:18:32 local-0042            13425  None
 9 local  09:18:32 local-0043            13425  None
10 local  09:18:35 local-0044            13425  None
11 local  09:18:35 local-0045            13425  None
12 local  10:29:28 local-0056            13425  None
13 local  10:29:28 local-0057            13425  None
14 web    10:34:00 web-0064               4500  None
15 local  10:37:23 local-0061            13425  None
16 local  10:37:23 local-0062            13425  None
17 local  10:37:23 local-0063            13425  None
18 local  10:37:30 local-0064            13425  None
19 web    10:39:00 web-0066               4500  None
20 web    10:39:00 web-0067               4500  85
21 web    10:40:03 web-0069               4500  None
22 local  10:48:05 local-0084            18621  None
23 local  10:48:05 local-0085            18621  None
24 web    10:49:00 web-0080               7807  None
25 web    10:55:00 web-0085               7807  None
26 web    10:55:00 web-0086               7807  None
27 web    10:55:43 web-0088               7807  None
28 web    10:55:43 web-0089               7807  None
29 local  10:59:01 local-0089            18621  None
30 local  10:59:01 local-0090            18621  None
31 web    11:06:00 web-0102              12190  None
32 local  11:25:53 local-0113            24134  None
33 local  11:25:53 local-0114            24134  None
34 ledger-local 11:26:39 ledger-local-0065     24134  None
35 web    11:27:00 web-0109              12190  None
36 web    11:34:46 web-0112              12190  108
37 web    11:35:00 web-0113              12190  None
38 web    11:35:38 web-0115              12190  None
39 local  11:36:01 local-0118            24134  None
40 local  11:36:01 local-0119            24134  None
41 local  11:36:01 local-0120            24134  None
42 local  11:36:08 local-0121            24134  None
43 local  11:39:15 local-0127            24134  None
44 local  11:39:15 local-0128            24134  None
45 local  11:50:25 local-0132            24134  None
46 local  11:50:25 local-0133            24134  None
47 local  11:50:25 local-0134            24134  None
48 local  11:50:31 local-0135            24134  None
49 local  11:53:09 local-0141            24134  None
50 local  11:53:09 local-0142            24134  None
51 local  12:04:14 local-0146            24134  None
52 local  12:04:14 local-0147            24134  None
53 local  12:04:14 local-0148            24134  None
54 local  12:04:21 local-0149            24134  None
55 local  12:11:44 local-0167            27452  None
56 local  12:11:44 local-0168            27452  None
57 local  12:20:48 local-0172            27452  None
58 local  12:20:48 local-0173            27452  None
59 local  12:23:26 local-0179            27452  None
60 local  12:23:26 local-0180            27452  None
61 local  12:40:11 local-0184            27452  None
62 local  12:40:11 local-0185            27452  None
63 web    12:47:00 web-0128              16238  None
64 local  12:50:10 local-0203            35907  None
65 local  12:50:10 local-0204            35907  None
66 local  12:53:21 local-0208            35907  None
67 local  12:53:21 local-0209            35907  None
68 local  12:53:21 local-0210            35907  None
69 local  12:53:28 local-0211            35907  None
70 web    12:57:56 web-0131              16238  None
71 web    13:00:00 web-0134              16238  None
72 web    13:11:54 web-0140              16238  None
73 web    13:23:00 web-0150              20232  None
74 web    13:34:08 web-0153              20232  None
75 web    13:44:00 web-0162              23728  None
76 web    13:44:15 web-0163              23728  None
77 web    15:23:23 web-0165              23728  None
78 web    15:32:27 web-0168              23728  None
dispatches preceding ANY bytes in their lane (cum==0): 0 / 78
cum_bytes: min=4500 max=35907 distinct=12
quartile boundaries (inclusive/linear-interp percentiles) q25=13425.0 q50(median)=19426.5 q75=24134.0

BINNING A — quartile of the cumulative-bytes VALUE
  quartile  n  non-null pr_number  rate   cum_bytes range
  Q1  n=31  non_null= 2  rate=0.0645  [4500, 13425]  lanes={'local': 17, 'web': 14}
  Q2  n= 8  non_null= 0  rate=0.0000  [16238, 18621]  lanes={'local': 4, 'web': 4}
  Q3  n=25  non_null= 0  rate=0.0000  [20232, 24134]  lanes={'local': 18, 'ledger-local': 1, 'web': 6}
  Q4  n=14  non_null= 0  rate=0.0000  [27452, 35907]  lanes={'local': 14}
  rate sequence Q1..Q4: [0.0645, 0.0000, 0.0000, 0.0000]
  non-increasing across Q1..Q4: True   strictly decreasing: False
  Q4=0.0000  0.5*Q1=0.0323  Q4 < 0.5*Q1: True

BINNING B — equal-count split of the time-ordered dispatch list
  quartile  n  non-null pr_number  rate   cum_bytes range
  Q1  n=20  non_null= 1  rate=0.0500  [4500, 13425]  lanes={'local': 17, 'web': 3}
  Q2  n=19  non_null= 1  rate=0.0526  [4500, 24134]  lanes={'web': 11, 'local': 7, 'ledger-local': 1}
  Q3  n=20  non_null= 0  rate=0.0000  [24134, 27452]  lanes={'local': 20}
  Q4  n=19  non_null= 0  rate=0.0000  [16238, 35907]  lanes={'local': 9, 'web': 10}
  rate sequence Q1..Q4: [0.0500, 0.0526, 0.0000, 0.0000]
  non-increasing across Q1..Q4: False   strictly decreasing: False
  Q4=0.0000  0.5*Q1=0.0250  Q4 < 0.5*Q1: True

========================================================================
D3 (SENSITIVITY) — dispatch episodes (D1 row + its trailing STEWARD rows)  (n=18)
========================================================================
 # lane   time     event_id     cum_bytes  pr_number
 1 local  09:03:58 local-0019             8076  None
 2 local  09:18:32 local-0039            13425  None
 3 local  09:18:35 local-0045            13425  None
 4 local  10:29:28 local-0057            13425  None
 5 web    10:34:00 web-0064               4500  85
 6 local  10:48:05 local-0085            18621  None
 7 web    10:49:00 web-0080               7807  None
 8 web    11:06:00 web-0102              12190  None
 9 local  11:25:53 local-0114            24134  None
10 web    11:27:00 web-0109              12190  108
11 local  11:39:15 local-0128            24134  None
12 local  11:53:09 local-0142            24134  None
13 local  12:11:44 local-0168            27452  None
14 local  12:23:26 local-0180            27452  None
15 web    12:47:00 web-0128              16238  None
16 local  12:50:10 local-0204            35907  None
17 web    13:00:00 web-0134              16238  None
18 web    13:23:00 web-0150              20232  None
dispatches preceding ANY bytes in their lane (cum==0): 0 / 18
cum_bytes: min=4500 max=35907 distinct=11
quartile boundaries (inclusive/linear-interp percentiles) q25=12498.8 q50(median)=16238.0 q75=24134.0

BINNING A — quartile of the cumulative-bytes VALUE
  quartile  n  non-null pr_number  rate   cum_bytes range
  Q1  n= 5  non_null= 2  rate=0.4000  [4500, 12190]  lanes={'local': 1, 'web': 4}
  Q2  n= 5  non_null= 0  rate=0.0000  [13425, 16238]  lanes={'local': 3, 'web': 2}
  Q3  n= 5  non_null= 0  rate=0.0000  [18621, 24134]  lanes={'local': 4, 'web': 1}
  Q4  n= 3  non_null= 0  rate=0.0000  [27452, 35907]  lanes={'local': 3}
  rate sequence Q1..Q4: [0.4000, 0.0000, 0.0000, 0.0000]
  non-increasing across Q1..Q4: True   strictly decreasing: False
  Q4=0.0000  0.5*Q1=0.2000  Q4 < 0.5*Q1: True

BINNING B — equal-count split of the time-ordered dispatch list
  quartile  n  non-null pr_number  rate   cum_bytes range
  Q1  n= 5  non_null= 1  rate=0.2000  [4500, 13425]  lanes={'local': 4, 'web': 1}
  Q2  n= 4  non_null= 0  rate=0.0000  [7807, 24134]  lanes={'local': 2, 'web': 2}
  Q3  n= 5  non_null= 1  rate=0.2000  [12190, 27452]  lanes={'web': 1, 'local': 4}
  Q4  n= 4  non_null= 0  rate=0.0000  [16238, 35907]  lanes={'web': 3, 'local': 1}
  rate sequence Q1..Q4: [0.2000, 0.0000, 0.2000, 0.0000]
  non-increasing across Q1..Q4: False   strictly decreasing: False
  Q4=0.0000  0.5*Q1=0.1000  Q4 < 0.5*Q1: True

========================================================================
context
========================================================================
mobo STEWARD rows with non-null pr_number: 2 of 78
  web-0067     web    2026-08-20T10:39:00Z class=ruling_issued actor=planner pr=85 tier=reconstructed
  web-0112     web    2026-08-20T11:34:46Z class=check_failed actor=steward pr=108 tier=reconstructed
mobo pr_number non-null over ALL mobo rows: 207 of 616
tier composition of D1: {'recorded': 11, 'reconstructed': 7}
tier composition of D2: {'recorded': 53, 'reconstructed': 25}

========================================================================
PROVENANCE
========================================================================
provenance: in=1650 out=616 dropped=1034 (repo == 'mobo' (find_best_mobo))
provenance: in=616 out=14 dropped=602 (oracle_bytes_added is not null (mobo ruling commits))
provenance: in=14 out=14 dropped=0 (bytes-bearing rows with non-null timestamp_utc)
provenance: in=616 out=78 dropped=538 (phase == 'STEWARD')
provenance: in=78 out=78 dropped=0 (STEWARD rows with non-null timestamp_utc)
provenance: in=78 out=18 dropped=60 (D1: event_class == 'worker_dispatched' (literal dispatch row))
provenance: in=78 out=78 dropped=0 (D2: all STEWARD rows kept (no event_class filter))
provenance: in=18 out=18 dropped=0 (D3: dispatch episodes built from D1 rows (1:1))
```

## Provenance

```
provenance: in=1650 out=616 dropped=1034 (repo == 'mobo' (find_best_mobo))
provenance: in=616 out=14 dropped=602 (oracle_bytes_added is not null (mobo ruling commits))
provenance: in=14 out=14 dropped=0 (bytes-bearing rows with non-null timestamp_utc)
provenance: in=616 out=78 dropped=538 (phase == 'STEWARD')
provenance: in=78 out=78 dropped=0 (STEWARD rows with non-null timestamp_utc)
provenance: in=78 out=18 dropped=60 (D1: event_class == 'worker_dispatched' (literal dispatch row))
provenance: in=78 out=78 dropped=0 (D2: all STEWARD rows kept (no event_class filter))
provenance: in=18 out=18 dropped=0 (D3: dispatch episodes built from D1 rows (1:1))
```

## Data-limit notes

**n dropped for null `timestamp_utc`: 0.** Neither the 78 STEWARD rows nor the
14 bytes-bearing rows have a null timestamp, so the 48% anvil-timestamp hole
noted in the harness docstring does not touch this query (anvil is out of scope
anyway). Nothing was dropped for time.

**The x-axis is 14 points, not 78.** `oracle_bytes_added` exists only on mobo
`ruling_issued` commits: 8 on lane `local`, 6 on lane `web`. The per-lane
running sum therefore steps at 8 (local) / 6 (web) moments and is flat between
them, which is why the 18 D1 dispatches take only **11 distinct** cumulative
values and the 78 D2 rows only **12**. Binning A's quartiles are cut through
those ties, so bin sizes are unequal by construction (D1: 5/5/5/3; D2:
31/8/25/14). Binning B is supplied for exactly this reason.

**The binning does not degenerate at the low end.** The concern named in the
brief — "most dispatches precede any bytes" — does not occur: the first
bytes-bearing ruling in each lane (`local-0011` 09:01:17Z, `web-0054`
10:30:28Z) precedes that lane's first STEWARD dispatch (`local-0019` 09:03:58Z,
`web-0064` 10:34:00Z). **0 of 18 and 0 of 78 dispatches sit at cum == 0.**

**The degeneracy is on the y-axis instead.** Under the primary definition
`pr_number` is null on all 18 dispatch rows, so all four quartile rates are
0.0000 and no ratio between Q1 and Q4 exists. Across all 78 `phase ==
"STEWARD"` mobo rows there are only 2 non-null `pr_number` values, both in lane
`web`, both `reconstructed` tier, and neither on a `worker_dispatched` row.
Any non-zero rate reported here therefore rests on **two events**.

**Tier composition.** D1 = 11 `recorded` (all lane `local`) + 7
`reconstructed` (all lane `web`). D2 = 53 `recorded` + 25 `reconstructed`. Both
non-null `pr_number` rows are `reconstructed`, i.e. prose-derived: the mobo web
lane has no machine driver log, so its event times and its PR attributions are
reconstruction products. The tier drift measured in
`preflight-calibration.md` (+194 s / +228 s / +5841 s ledger-vs-machine) is not
applied as a correction here; no dispatch's quartile assignment under binning A
sits within 194 s of a boundary crossing except by way of the flat-between-
rulings structure already described.

**Lane pooling.** Cumulative bytes are per lane (as the claim requires) but the
quartile boundaries are cut over the pooled mobo dispatch set. Because lane
`local` accumulates roughly twice the total bytes of lane `web` (49 706 vs
23 728), the pooled top quartile under binning A is **all `local`** (D1 Q4:
local 3, web 0; D2 Q4: local 14, web 0) and the bottom quartile is web-heavy
(D1 Q1: web 4, local 1). Quartile membership is therefore partly a lane label.

**Confound carried over from the plan.** The plan's own "Data limits — partial"
line states that cumulative bytes and elapsed time are near-collinear in this
data, so nothing here separates "prose grew" from "the run got later". That is
recorded, not resolved.

**Harness gaps.** None needed patching. `oracle_bytes_added` is a nested object
`{lines_added, bytes_added}`; `bytes_added` was read downstream of
`harness.load()` in this worker's own code, as the contract allows. The one
`ledger-local` STEWARD row (D2 only) was charged to the `local` byte stream via
the harness's `_MOBO_LANE_PAIR` table — a stated judgment.
