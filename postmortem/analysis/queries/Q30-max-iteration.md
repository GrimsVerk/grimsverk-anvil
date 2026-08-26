# Q30 — MAX(iteration) per (repo, lane, round), cross-referenced with terminal event class

**Query id:** Q30
**Hypotheses served:** H038 (AGENT-OPUS H7, `SOLO` `SHARP`)
**Harness:** `postmortem/analysis/harness.py`, `HARNESS_VERSION = 1.0.1-frozen-20260826`
**Corpus:** `postmortem/reconciled/events_unified.jsonl`, 1650 records, branch `postmortem_anvil`

Numbers and provenance only. No verdict, no interpretation of what these numbers
mean for H038's confirm/falsify conditions.

---

## 1. Headline numbers

Ranked MAX(`iteration`) over `(repo, lane, round)`, anvil round `final`
canonicalised to `3.6` per the harness module doc / anvil `coverage.md` §1:

| rank | repo / lane / round | MAX(iteration) | n_iter_bearing | terminal-event markers |
| ---: | --- | ---: | ---: | --- |
| 1 | mobo / local / (no round field) | **26** | 188 | STOP:3, OWNER_INTERRUPTION:2 |
| 2 | anvil / local / 3.2 | **14** | 42 | (none matched) |
| 3 | anvil / web / 3.2 | **13** | 15 | ORCHESTRATE:1, OWNER_INTERRUPTION:2, RESTART:1 |
| 4 | anvil / web / 3.6 (incl. `final`) | 11 | 24 | USAGE_LIMIT_PAUSE:2, OWNER_INTERRUPTION:1 |
| 5 | mobo / web / (no round field) | 9 | 91 | RESTART:7, STOP:4, OWNER_INTERRUPTION:2 |
| 6 | anvil / local / 3.6 (incl. `final`) | 8 | 19 | STOP:10, RESTART:2 |
| 7 | anvil / local / 2.1 | 5 | 6 | OWNER_INTERRUPTION:1, RESTART:1, STOP:1 |
| 8 | anvil / local / 2.2 | 4 | 9 | STOP:3, OWNER_INTERRUPTION:1 |
| 9 | anvil / local / 3.1 | 4 | 6 | STOP:1 |
| 10 | anvil / local / 3.5 | 3 | 6 | STOP:1 |
| 11 | anvil / local / 2.0 | 1 | 2 | (none matched) |
| 12 | anvil / local / 3.3 | 1 | 2 | OWNER_INTERRUPTION:2, STOP:1 |
| 13 | anvil / local / 3.4 | 1 | 3 | (none matched) |
| 14 | anvil / web / 3 | 1 | 4 | STOP:3 |
| 15 | anvil / web / 3.1 | 1 | 4 | STOP:2, RESTART:1 |

**UNKNOWN** — `iteration` entirely null, 0 iteration-bearing events; reported as
UNKNOWN, **not** as low, per the plan's mandatory caveat (10 groups):

| repo / lane / round | n_events | n_iter_bearing |
| --- | ---: | ---: |
| anvil / local / (no round) | 53 | 0 |
| anvil / local / setup | 38 | 0 |
| anvil / web / 2.1 | 22 | 0 |
| anvil / web / 3.4 | 10 | 0 |
| anvil / web / 4 | 26 | 0 |
| anvil / web / (no round) | 65 | 0 |
| anvil / web / setup | 25 | 0 |
| mobo / ledger-local | 78 | 0 |
| mobo / ledger-web | 67 | 0 |
| mobo / runner | 7 | 0 |

### The target round: anvil web 3.2 — iteration population checked

The plan flags anvil web 3.2 as a reconstructed round whose `iteration` field
might be entirely null. **It is not.** All 53 of its records are
`evidence_tier == "reconstructed"`, and **15 of 53 (28.3 %) carry a non-null
`iteration`**, covering every value 1..13 with no gaps (13 distinct values;
iterations 5 and 10 each appear on two records). MAX = **13**.

Its last timestamped event is `2026-08-20T10:24:29Z`, `other/phase_entered`,
`phase == "ORCHESTRATE"`, `iteration` null, raw verbatim:

~~~
| 2026-08-20T10:24:29Z | **ORCHESTRATE** | `SLUG=anvil-convert-batch` — **the design layer is complete enough to build.** Ten phases of oracle/steward/plan work reached code. |
~~~

No `run_stopped`, `run_stop_reason` or `run_started` record exists in this round;
14 of its 53 records have `timestamp_utc` null and cannot be ordered.

### ORCHESTRATE census (both halves of the falsifier's other term)

- `phase == "ORCHESTRATE"`: **1 record**, in `anvil/web/3.2`. No other group.
- the string `ORCHESTRATE` anywhere in `raw` or `notes`: `anvil/web/3.2` (1) and
  `anvil/web/(no round)` (1, a ledger-branch commit not attributable to a round).

### mobo has no `round` and no `run_id`

`round` and `run_id` are **null on all 616 mobo records**. mobo therefore cannot
be grouped per round at all; the rows above pool every mobo run in a lane. A
derived segmentation (split where `iteration` returns to 1) recovers 4 segments
on mobo/local with maxima 2, 8, 8, **26**, and 2 segments on mobo/web with maxima
6 and 9. The mobo ledger's own hand-typed `RUN STOPPED` rows independently name
6, 8 and 26 iterations for the three run/local runs. See section E of the raw
output.

---

## 2. Query code

The full script, reproducible as-is from
`postmortem/analysis/queries/q30.py` (run from that directory):

```python
#!/usr/bin/env python3
"""Q30 — MAX(iteration) per (repo, lane, round) x terminal event class. Serves H038.

Numbers + provenance only. No verdicts.
Run from postmortem/analysis/queries/ (adds ../ to sys.path for the frozen harness).
"""
import sys, os, re, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import harness

print(f"harness {harness.HARNESS_VERSION}")
rows = harness.load()
harness.provenance(1650, len(rows), "harness.load() — full corpus, no tier filter "
                   "(iteration is populated across all three tiers; Q30 needs every round)")

# ---------------------------------------------------------------- field state
n_iter = sum(1 for r in rows if r["iteration"] is not None)
harness.provenance(rows, n_iter, "records with iteration NOT null (the population "
                                 "MAX(iteration) can be computed over)")
n_runid = sum(1 for r in rows if r["run_id"] is not None)
harness.provenance(rows, n_runid, "records with run_id NOT null (run_id is null on "
                                  "ALL 616 mobo records — mobo cannot be split per run "
                                  "by run_id)")
n_round = sum(1 for r in rows if r["round"] is not None)
harness.provenance(rows, n_round, "records with round NOT null (round is null on ALL "
                                  "616 mobo records and on 118 anvil records)")

def canon_round(r):
    """harness module doc / anvil coverage.md §1: round 'final' IS round 3.6 seen from
    the lane branch, not a separate round. key_for() canonicalises it; do the same here."""
    rnd = r["round"]
    return "3.6" if rnd == "final" else (str(rnd) if rnd is not None else "None")

def sort_key(i_r):
    i, r = i_r
    return (r["timestamp_utc"] is None, r["timestamp_utc"] or "", i)

# ------------------------------------------------- terminal-event marker rules
# Mechanical, stated in full so the ruling agent can re-derive them. A marker is
# a regex over (event_subclass, phase, notes, raw). No event is "classified" into
# exactly one bucket here — every marker it matches is reported.
MARKERS = {
    "STOP": re.compile(r"\bSTOPPED\b|\bstopping\b|\bRun stopped\b|\bStopped 20|"
                       r"\bRUN STOPPED\b|\bexit code \d", re.I),
    "RESTART": re.compile(r"\brestart", re.I),
    "OWNER_INTERRUPTION": re.compile(r"\bowner (instruction|restarts|edit|attached)|"
                                     r"SIGTERM|\bTerminated\b|worker_killed|"
                                     r"killed by the web harness", re.I),
    "USAGE_LIMIT_PAUSE": re.compile(r"usage[- ]limit|usage limit|Run paused", re.I),
    "ORCHESTRATE": re.compile(r"\bORCHESTRATE\b"),
}
TERMINAL_SUBCLASSES = {"run_stopped", "run_stop_reason", "run_started",
                       "livelock_counter", "worker_killed", "operator_action"}

def markers_of(r):
    blob = " ".join(str(r.get(f) or "") for f in
                    ("event_subclass", "phase", "notes", "raw"))
    return {name for name, pat in MARKERS.items() if pat.search(blob)}

# --------------------------------------------------------------- aggregation A
def aggregate(keyfn, label):
    g = collections.defaultdict(list)
    for i, r in enumerate(rows):
        g[keyfn(r)].append((i, r))
    out = []
    for k, members in g.items():
        its = [r["iteration"] for _, r in members if r["iteration"] is not None]
        members.sort(key=sort_key)
        # terminal evidence: every event carrying a terminal subclass or a marker,
        # plus the last 3 events in (timestamp, file-order) order.
        term = [r for _, r in members
                if r["event_subclass"] in TERMINAL_SUBCLASSES or markers_of(r)]
        mark = collections.Counter()
        for r in term:
            mark.update(markers_of(r))
        last = [r for _, r in members][-3:]
        last_ts = [r for _, r in members if r["timestamp_utc"]][-3:]
        out.append({
            "key": k,
            "n_events": len(members),
            "n_iter_bearing": len(its),
            "iter_pct": 100.0 * len(its) / len(members),
            "max_iteration": max(its) if its else None,
            "distinct_iterations": len(set(its)),
            "iter_range": (min(its), max(its)) if its else None,
            "markers": dict(mark),
            "terminal_subclasses": dict(collections.Counter(
                r["event_subclass"] for r in term
                if r["event_subclass"] in TERMINAL_SUBCLASSES)),
            "last_events": [(r["timestamp_utc"], r["iteration"], r["event_class"],
                             r["event_subclass"], str(r["raw"] or r["notes"] or "")[:110])
                            for r in last],
            "last_ts_events": [(r["timestamp_utc"], r["iteration"], r["event_class"],
                                r["event_subclass"], sorted(markers_of(r)),
                                str(r["raw"] or r["notes"] or "")[:110])
                               for r in last_ts],
            "n_ts_null": sum(1 for _, r in members if r["timestamp_utc"] is None),
            "orchestrate_events": sum(1 for _, r in members if "ORCHESTRATE" in markers_of(r)),
        })
    out.sort(key=lambda d: (d["max_iteration"] is None, -(d["max_iteration"] or 0), d["key"]))
    return out, label

def show(agg, label):
    print(f"\n{'='*78}\n{label}\n{'='*78}")
    print(f"{'rank':>4} {'repo':<6} {'lane':<13} {'round':<7} {'n_ev':>5} "
          f"{'n_iter':>6} {'iter%':>6} {'MAX(iter)':>9} {'distinct':>8}  markers")
    rank = 0
    for d in agg:
        repo, lane, rnd = d["key"]
        if d["max_iteration"] is None:
            mx = "UNKNOWN"
            rk = "-"
        else:
            rank += 1
            mx = str(d["max_iteration"])
            rk = str(rank)
        mk = ",".join(f"{k}:{v}" for k, v in sorted(d["markers"].items())) or "-"
        print(f"{rk:>4} {repo:<6} {lane:<13} {rnd:<7} {d['n_events']:>5} "
              f"{d['n_iter_bearing']:>6} {d['iter_pct']:>5.1f}% {mx:>9} "
              f"{d['distinct_iterations']:>8}  {mk}")

aggA, lblA = aggregate(lambda r: (r["repo"], r["lane"], str(r["round"])),
                       "A. MAX(iteration) by (repo, lane, RAW round) — rounds with "
                       "iteration entirely null reported as UNKNOWN")
show(aggA, lblA)

aggB, lblB = aggregate(lambda r: (r["repo"], r["lane"], canon_round(r)),
                       "B. Same, with anvil round 'final' canonicalised to '3.6' "
                       "(harness doc / anvil coverage.md §1)")
show(aggB, lblB)

# ---------------------------------------------- iteration population, verbatim
print(f"\n{'='*78}\nC. Iteration-bearing event COUNT per round (the plan's mandatory "
      f"caveat)\n{'='*78}")
print("Rounds where iteration is ENTIRELY NULL -> UNKNOWN, never 'low':")
for d in aggA:
    if d["max_iteration"] is None:
        print(f"  UNKNOWN  {d['key']}  n_events={d['n_events']}  n_iter_bearing=0")
print("\nRounds with a populated iteration field:")
for d in aggA:
    if d["max_iteration"] is not None:
        print(f"  {d['key']}  n_events={d['n_events']}  n_iter_bearing="
              f"{d['n_iter_bearing']} ({d['iter_pct']:.1f}%)  MAX={d['max_iteration']}  "
              f"range={d['iter_range']}  distinct={d['distinct_iterations']}")

# ------------------------------- target round: anvil web 3.2, event-by-event
print(f"\n{'='*78}\nD. TARGET ROUND anvil/web/3.2 (reconstructed tier) — every "
      f"iteration-bearing event\n{'='*78}")
tgt = sorted([(i, r) for i, r in enumerate(rows)
              if r["repo"] == "anvil" and r["lane"] == "web" and str(r["round"]) == "3.2"],
             key=sort_key)
harness.provenance(rows, tgt, "target round: repo==anvil and lane==web and round=='3.2'")
tiers = collections.Counter(r["evidence_tier"] for _, r in tgt)
print(f"n_events={len(tgt)}  evidence_tier={dict(tiers)}")
ib = [(i, r) for i, r in tgt if r["iteration"] is not None]
print(f"iteration-bearing={len(ib)} of {len(tgt)} ({100.0*len(ib)/len(tgt):.1f}%)  "
      f"values={sorted(set(r['iteration'] for _, r in ib))}")
for _, r in ib:
    print(f"  it={r['iteration']:>2}  {str(r['timestamp_utc']):<21} "
          f"{r['event_subclass']:<16} {str(r['raw'] or '')[:88]}")
print("  terminal event (last by timestamp):")
for _, r in tgt[-1:] if tgt[-1][1]["timestamp_utc"] else []:
    pass
lastts = [r for _, r in tgt if r["timestamp_utc"]]
r = lastts[-1]
print(f"    {r['timestamp_utc']}  it={r['iteration']}  {r['event_class']}/"
      f"{r['event_subclass']}  phase={r['phase']}  markers={sorted(markers_of(r))}")
print(f"    raw: {str(r['raw'] or '')[:200]}")

# --------------------- E. mobo: round is null; segment by iteration reset
print(f"\n{'='*78}\nE. mobo has NO round and NO run_id — lane-level pooling, plus a "
      f"derived\n   segmentation by iteration RESET (computed downstream of "
      f"harness.load();\n   the harness has no run-segmentation primitive — gap noted)."
      f"\n{'='*78}")
for lane in ("local", "web"):
    sel = sorted([(i, r) for i, r in enumerate(rows)
                  if r["repo"] == "mobo" and r["lane"] == lane
                  and r["iteration"] is not None], key=sort_key)
    harness.provenance([r for r in rows if r["repo"] == "mobo" and r["lane"] == lane],
                       sel, f"mobo/{lane}: iteration NOT null")
    # split ONLY on a reset to iteration == 1 (a decrement of one step is not a
    # restart — it is same-timestamp events landing out of order; both are shown)
    segs, cur, prev = [], [], None
    decs = []
    for i, r in sel:
        if prev is not None and r["iteration"] < prev:
            decs.append((r["timestamp_utc"], prev, r["iteration"]))
            if r["iteration"] == 1:
                segs.append(cur); cur = []
        cur.append(r); prev = r["iteration"]
    if cur:
        segs.append(cur)
    print(f"  mobo/{lane}: pooled MAX(iteration)={max(r['iteration'] for _, r in sel)} "
          f"over n_iter_bearing={len(sel)}; {len(segs)} segments (split only where "
          f"iteration returns to 1):")
    for n, s in enumerate(segs, 1):
        print(f"    segment {n}: {s[0]['timestamp_utc']} .. {s[-1]['timestamp_utc']}  "
              f"n={len(s)}  MAX(iteration)={max(x['iteration'] for x in s)}")
    print(f"    all iteration decrements observed (ts, from, to): {decs}")

print("\n  mobo ledger rows naming each run's iteration count (verbatim, scanning "
      "raw+notes;\n  NOT derived from the iteration field — these are hand-typed "
      "ledger text):")
for r in rows:
    blob = f"{r['raw'] or ''} {r['notes'] or ''}"
    if r["repo"] == "mobo" and re.search(r"RUN STOPPED|\d+ (clean )?iterations", blob):
        print(f"    {r['lane']:<13} {str(r['timestamp_utc']):<21} {blob.strip()[:150]}")

# --------------------------------------- F. terminal event detail per round
print(f"\n{'='*78}\nF. Terminal-event evidence per round (subclasses "
      f"{sorted(TERMINAL_SUBCLASSES)}\n   + regex markers over event_subclass/phase/"
      f"notes/raw; every matched marker reported,\n   no single-bucket "
      f"classification)\n{'='*78}")
for d in aggA:
    repo, lane, rnd = d["key"]
    mx = "UNKNOWN" if d["max_iteration"] is None else d["max_iteration"]
    print(f"\n-- {repo}/{lane}/{rnd}  MAX(iter)={mx}  n_iter_bearing={d['n_iter_bearing']}")
    print(f"   terminal subclasses present: {d['terminal_subclasses'] or '{}'}")
    print(f"   markers: {d['markers'] or '{}'}   ORCHESTRATE events: "
          f"{d['orchestrate_events']}")
    print(f"   last 3 TIMESTAMPED events ({d['n_ts_null']} of {d['n_events']} events "
          f"in this round have timestamp_utc null and cannot be ordered):")
    for ts_, it_, ec, es, mk, txt in d["last_ts_events"]:
        print(f"     {str(ts_):<21} it={str(it_):<5} {ec}/{es} {mk}: {txt}")
    print("   last 3 events in (timestamp asc, nulls last, file-order) sequence:")
    for ts_, it_, ec, es, txt in d["last_events"]:
        print(f"     {str(ts_):<21} it={str(it_):<5} {ec}/{es}: {txt}")

# ------------------------------------------------------ G. ORCHESTRATE census
print(f"\n{'='*78}\nG. ORCHESTRATE census (phase field and raw/notes text) — the "
      f"falsifier's other half\n{'='*78}")
orc_phase = collections.Counter((r["repo"], r["lane"], str(r["round"]))
                                for r in rows if str(r["phase"]).upper() == "ORCHESTRATE")
orc_text = collections.Counter((r["repo"], r["lane"], str(r["round"]))
                               for r in rows if "ORCHESTRATE" in str(r["raw"] or "") + str(r["notes"] or ""))
print(f"  phase == 'ORCHESTRATE': {dict(orc_phase) or '{}'}")
print(f"  'ORCHESTRATE' anywhere in raw/notes: {dict(orc_text) or '{}'}")

# --------------------------------------------------------------- H. ranking
print(f"\n{'='*78}\nH. RANKED maxima (canonicalised rounds, aggregation B)\n{'='*78}")
known = [d for d in aggB if d["max_iteration"] is not None]
unknown = [d for d in aggB if d["max_iteration"] is None]
for n, d in enumerate(known, 1):
    repo, lane, rnd = d["key"]
    print(f"  {n:>2}. {repo}/{lane}/{rnd:<7} MAX(iteration)={d['max_iteration']:>3}  "
          f"(n_iter_bearing={d['n_iter_bearing']})")
print(f"  -- UNKNOWN (iteration entirely null, {len(unknown)} groups): "
      f"{[d['key'] for d in unknown]}")

print(f"\n{'='*78}\nPROVENANCE\n{'='*78}")
print(harness.dump_provenance())
```

---

## 3. Raw output, verbatim

```
harness 1.0.1-frozen-20260826

==============================================================================
A. MAX(iteration) by (repo, lane, RAW round) — rounds with iteration entirely null reported as UNKNOWN
==============================================================================
rank repo   lane          round    n_ev n_iter  iter% MAX(iter) distinct  markers
   1 mobo   local         None      287    188  65.5%        26       26  OWNER_INTERRUPTION:2,STOP:3
   2 anvil  local         3.2       174     42  24.1%        14       14  -
   3 anvil  web           3.2        53     15  28.3%        13       13  ORCHESTRATE:1,OWNER_INTERRUPTION:2,RESTART:1
   4 anvil  web           3.6        35     13  37.1%        11       11  OWNER_INTERRUPTION:1,USAGE_LIMIT_PAUSE:2
   5 anvil  web           final      94     11  11.7%        11       11  -
   6 mobo   web           None      177     91  51.4%         9        9  OWNER_INTERRUPTION:2,RESTART:7,STOP:4
   7 anvil  local         3.6        62     11  17.7%         8        8  RESTART:1,STOP:6
   8 anvil  local         final      79      8  10.1%         8        8  RESTART:1,STOP:4
   9 anvil  local         2.1        37      6  16.2%         5        5  OWNER_INTERRUPTION:1,RESTART:1,STOP:1
  10 anvil  local         2.2        63      9  14.3%         4        4  OWNER_INTERRUPTION:1,STOP:3
  11 anvil  local         3.1        33      6  18.2%         4        4  STOP:1
  12 anvil  local         3.5        36      6  16.7%         3        3  STOP:1
  13 anvil  local         2.0        12      2  16.7%         1        1  -
  14 anvil  local         3.3        26      2   7.7%         1        1  OWNER_INTERRUPTION:2,STOP:1
  15 anvil  local         3.4        20      3  15.0%         1        1  -
  16 anvil  web           3          41      4   9.8%         1        1  STOP:3
  17 anvil  web           3.1        30      4  13.3%         1        1  RESTART:1,STOP:2
   - anvil  local         None       53      0   0.0%   UNKNOWN        0  RESTART:3
   - anvil  local         setup      38      0   0.0%   UNKNOWN        0  -
   - anvil  web           2.1        22      0   0.0%   UNKNOWN        0  STOP:2
   - anvil  web           3.4        10      0   0.0%   UNKNOWN        0  -
   - anvil  web           4          26      0   0.0%   UNKNOWN        0  STOP:2
   - anvil  web           None       65      0   0.0%   UNKNOWN        0  ORCHESTRATE:1,STOP:3,USAGE_LIMIT_PAUSE:1
   - anvil  web           setup      25      0   0.0%   UNKNOWN        0  OWNER_INTERRUPTION:1,STOP:2
   - mobo   ledger-local  None       78      0   0.0%   UNKNOWN        0  RESTART:7,STOP:4
   - mobo   ledger-web    None       67      0   0.0%   UNKNOWN        0  -
   - mobo   runner        None        7      0   0.0%   UNKNOWN        0  -

==============================================================================
B. Same, with anvil round 'final' canonicalised to '3.6' (harness doc / anvil coverage.md §1)
==============================================================================
rank repo   lane          round    n_ev n_iter  iter% MAX(iter) distinct  markers
   1 mobo   local         None      287    188  65.5%        26       26  OWNER_INTERRUPTION:2,STOP:3
   2 anvil  local         3.2       174     42  24.1%        14       14  -
   3 anvil  web           3.2        53     15  28.3%        13       13  ORCHESTRATE:1,OWNER_INTERRUPTION:2,RESTART:1
   4 anvil  web           3.6       129     24  18.6%        11       11  OWNER_INTERRUPTION:1,USAGE_LIMIT_PAUSE:2
   5 mobo   web           None      177     91  51.4%         9        9  OWNER_INTERRUPTION:2,RESTART:7,STOP:4
   6 anvil  local         3.6       141     19  13.5%         8        8  RESTART:2,STOP:10
   7 anvil  local         2.1        37      6  16.2%         5        5  OWNER_INTERRUPTION:1,RESTART:1,STOP:1
   8 anvil  local         2.2        63      9  14.3%         4        4  OWNER_INTERRUPTION:1,STOP:3
   9 anvil  local         3.1        33      6  18.2%         4        4  STOP:1
  10 anvil  local         3.5        36      6  16.7%         3        3  STOP:1
  11 anvil  local         2.0        12      2  16.7%         1        1  -
  12 anvil  local         3.3        26      2   7.7%         1        1  OWNER_INTERRUPTION:2,STOP:1
  13 anvil  local         3.4        20      3  15.0%         1        1  -
  14 anvil  web           3          41      4   9.8%         1        1  STOP:3
  15 anvil  web           3.1        30      4  13.3%         1        1  RESTART:1,STOP:2
   - anvil  local         None       53      0   0.0%   UNKNOWN        0  RESTART:3
   - anvil  local         setup      38      0   0.0%   UNKNOWN        0  -
   - anvil  web           2.1        22      0   0.0%   UNKNOWN        0  STOP:2
   - anvil  web           3.4        10      0   0.0%   UNKNOWN        0  -
   - anvil  web           4          26      0   0.0%   UNKNOWN        0  STOP:2
   - anvil  web           None       65      0   0.0%   UNKNOWN        0  ORCHESTRATE:1,STOP:3,USAGE_LIMIT_PAUSE:1
   - anvil  web           setup      25      0   0.0%   UNKNOWN        0  OWNER_INTERRUPTION:1,STOP:2
   - mobo   ledger-local  None       78      0   0.0%   UNKNOWN        0  RESTART:7,STOP:4
   - mobo   ledger-web    None       67      0   0.0%   UNKNOWN        0  -
   - mobo   runner        None        7      0   0.0%   UNKNOWN        0  -

==============================================================================
C. Iteration-bearing event COUNT per round (the plan's mandatory caveat)
==============================================================================
Rounds where iteration is ENTIRELY NULL -> UNKNOWN, never 'low':
  UNKNOWN  ('anvil', 'local', 'None')  n_events=53  n_iter_bearing=0
  UNKNOWN  ('anvil', 'local', 'setup')  n_events=38  n_iter_bearing=0
  UNKNOWN  ('anvil', 'web', '2.1')  n_events=22  n_iter_bearing=0
  UNKNOWN  ('anvil', 'web', '3.4')  n_events=10  n_iter_bearing=0
  UNKNOWN  ('anvil', 'web', '4')  n_events=26  n_iter_bearing=0
  UNKNOWN  ('anvil', 'web', 'None')  n_events=65  n_iter_bearing=0
  UNKNOWN  ('anvil', 'web', 'setup')  n_events=25  n_iter_bearing=0
  UNKNOWN  ('mobo', 'ledger-local', 'None')  n_events=78  n_iter_bearing=0
  UNKNOWN  ('mobo', 'ledger-web', 'None')  n_events=67  n_iter_bearing=0
  UNKNOWN  ('mobo', 'runner', 'None')  n_events=7  n_iter_bearing=0

Rounds with a populated iteration field:
  ('mobo', 'local', 'None')  n_events=287  n_iter_bearing=188 (65.5%)  MAX=26  range=(1, 26)  distinct=26
  ('anvil', 'local', '3.2')  n_events=174  n_iter_bearing=42 (24.1%)  MAX=14  range=(1, 14)  distinct=14
  ('anvil', 'web', '3.2')  n_events=53  n_iter_bearing=15 (28.3%)  MAX=13  range=(1, 13)  distinct=13
  ('anvil', 'web', '3.6')  n_events=35  n_iter_bearing=13 (37.1%)  MAX=11  range=(1, 11)  distinct=11
  ('anvil', 'web', 'final')  n_events=94  n_iter_bearing=11 (11.7%)  MAX=11  range=(1, 11)  distinct=11
  ('mobo', 'web', 'None')  n_events=177  n_iter_bearing=91 (51.4%)  MAX=9  range=(1, 9)  distinct=9
  ('anvil', 'local', '3.6')  n_events=62  n_iter_bearing=11 (17.7%)  MAX=8  range=(1, 8)  distinct=8
  ('anvil', 'local', 'final')  n_events=79  n_iter_bearing=8 (10.1%)  MAX=8  range=(1, 8)  distinct=8
  ('anvil', 'local', '2.1')  n_events=37  n_iter_bearing=6 (16.2%)  MAX=5  range=(1, 5)  distinct=5
  ('anvil', 'local', '2.2')  n_events=63  n_iter_bearing=9 (14.3%)  MAX=4  range=(1, 4)  distinct=4
  ('anvil', 'local', '3.1')  n_events=33  n_iter_bearing=6 (18.2%)  MAX=4  range=(1, 4)  distinct=4
  ('anvil', 'local', '3.5')  n_events=36  n_iter_bearing=6 (16.7%)  MAX=3  range=(1, 3)  distinct=3
  ('anvil', 'local', '2.0')  n_events=12  n_iter_bearing=2 (16.7%)  MAX=1  range=(1, 1)  distinct=1
  ('anvil', 'local', '3.3')  n_events=26  n_iter_bearing=2 (7.7%)  MAX=1  range=(1, 1)  distinct=1
  ('anvil', 'local', '3.4')  n_events=20  n_iter_bearing=3 (15.0%)  MAX=1  range=(1, 1)  distinct=1
  ('anvil', 'web', '3')  n_events=41  n_iter_bearing=4 (9.8%)  MAX=1  range=(1, 1)  distinct=1
  ('anvil', 'web', '3.1')  n_events=30  n_iter_bearing=4 (13.3%)  MAX=1  range=(1, 1)  distinct=1

==============================================================================
D. TARGET ROUND anvil/web/3.2 (reconstructed tier) — every iteration-bearing event
==============================================================================
n_events=53  evidence_tier={'reconstructed': 53}
iteration-bearing=15 of 53 (28.3%)  values=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
  it= 1  2026-08-20T08:10:13Z  phase_entered    | 2026-08-20T08:10:13Z | **ORACLE** | `BASE=run/web REASON=evidence UNCITED=BL-3 BL-4 ES
  it= 2  2026-08-20T08:21:52Z  phase_entered    | 2026-08-20T08:21:52Z | **STEWARD** | `BASE=run/web ODS=OD-1`. Iteration 2. The detecto
  it= 3  2026-08-20T08:29:09Z  phase_entered    | 2026-08-20T08:29:09Z | **ORACLE** | `REASON=evidence UNCITED=BL-5`. Iteration 3 — the 
  it= 4  2026-08-20T08:35:55Z  phase_entered    | 2026-08-20T08:35:55Z | **STEWARD** | `ODS=OD-1 OD-4`. Iteration 4. |
  it= 5  2026-08-20T08:51:27Z  phase_entered    | 2026-08-20T08:51:27Z | **ORACLE** | `REASON=evidence UNCITED=BL-6`. Iteration 5 — the 
  it= 5  2026-08-20T08:52:12Z  phase_entered    | 2026-08-20T08:52:12Z | **ORACLE** | Iteration 5, scope BL-6. Dispatched in background 
  it= 6  2026-08-20T09:01:07Z  phase_entered    | 2026-08-20T09:01:07Z | **STEWARD** | `ODS=OD-5`. Iteration 6. |
  it= 7  2026-08-20T09:10:02Z  phase_entered    | 2026-08-20T09:10:02Z | **PLAN** | `REQS=R3 R6 R7 R8`. Iteration 7 — the driver moves f
  it= 8  2026-08-20T09:25:46Z  phase_entered    | 2026-08-20T09:25:46Z | **ORACLE** | `UNCITED=BL-7`. Iteration 8. **OD-6** confirms the
  it= 9  2026-08-20T09:38:34Z  phase_entered    | 2026-08-20T09:38:34Z | **PLAN** | `REQS=R6`. Iteration 9 — the batch milestone. |
  it=10  2026-08-20T09:47:00Z  phase_entered    | 2026-08-20T09:47Z | **ORACLE** | `UNCITED=BL-8`. Iteration 10. |
  it=10  2026-08-20T09:47:55Z  phase_entered    | 2026-08-20T09:47:55Z | **ORACLE** | Iteration 10, BL-8. **OD-7** adds **R1003**, fixin
  it=11  2026-08-20T09:56:00Z  phase_entered    | 2026-08-20T09:56Z | **STEWARD** | `ODS=OD-7`. Iteration 11. |
  it=12  2026-08-20T10:10:37Z  phase_entered    | 2026-08-20T10:10:37Z | **ORACLE** | Iteration 12, BL-9. **OD-8** adds **R1004** — unde
  it=13  2026-08-20T10:19:00Z  phase_entered    | 2026-08-20T10:19Z | **STEWARD** | `ODS=OD-8`. Iteration 13. Amended the `anvil-convert
  terminal event (last by timestamp):
    2026-08-20T10:24:29Z  it=None  other/phase_entered  phase=ORCHESTRATE  markers=['ORCHESTRATE']
    raw: | 2026-08-20T10:24:29Z | **ORCHESTRATE** | `SLUG=anvil-convert-batch` — **the design layer is complete enough to build.** Ten phases of oracle/steward/plan work reached code. |

==============================================================================
E. mobo has NO round and NO run_id — lane-level pooling, plus a derived
   segmentation by iteration RESET (computed downstream of harness.load();
   the harness has no run-segmentation primitive — gap noted).
==============================================================================
  mobo/local: pooled MAX(iteration)=26 over n_iter_bearing=188; 4 segments (split only where iteration returns to 1):
    segment 1: 2026-08-20T08:55:41Z .. 2026-08-20T09:01:52Z  n=4  MAX(iteration)=2
    segment 2: 2026-08-20T09:01:52Z .. 2026-08-20T09:24:57Z  n=23  MAX(iteration)=8
    segment 3: 2026-08-20T10:29:28Z .. 2026-08-20T11:08:20Z  n=35  MAX(iteration)=8
    segment 4: 2026-08-20T11:25:53Z .. 2026-08-20T13:49:30Z  n=126  MAX(iteration)=26
    all iteration decrements observed (ts, from, to): [('2026-08-20T09:01:52Z', 2, 1), ('2026-08-20T10:29:28Z', 8, 1), ('2026-08-20T11:25:53Z', 8, 1), ('2026-08-20T13:17:07Z', 21, 20)]
  mobo/web: pooled MAX(iteration)=9 over n_iter_bearing=91; 2 segments (split only where iteration returns to 1):
    segment 1: 2026-08-20T08:52:00Z .. 2026-08-20T11:06:00Z  n=51  MAX(iteration)=6
    segment 2: 2026-08-20T11:27:00Z .. 2026-08-20T15:46:33Z  n=40  MAX(iteration)=9
    all iteration decrements observed (ts, from, to): [('2026-08-20T10:49:05Z', 4, 3), ('2026-08-20T10:58:37Z', 5, 4), ('2026-08-20T11:27:00Z', 6, 1), ('2026-08-20T13:00:05Z', 4, 3), ('2026-08-20T13:13:22Z', 5, 4)]

  mobo ledger rows naming each run's iteration count (verbatim, scanning raw+notes;
  NOT derived from the iteration field — these are hand-typed ledger text):
    web           2026-08-20T10:48:00Z  hand-typed ledger table row: 3 | WAIT | **PR #112 opened by `autogrims[bot]`**, base `run/web`. Fifth App-authored pipeline pull request. Detector: `P
    web           2026-08-20T10:49:00Z  hand-typed ledger table row: 4 | STEWARD | Detector: `PHASE=STEWARD ODS=OD-6 ...`. OD-6 comes back around, now unblocked by OD-14. Steward dispatched 
    web           2026-08-20T11:05:00Z  hand-typed ledger table row: 5 | WAIT | **PR #115 opened by `autogrims[bot]`**. Base `run/web`. Seventh App-authored pipeline pull request. Detector: 
    web           2026-08-20T11:06:00Z  hand-typed ledger table row: 6 | STEWARD | Detector: `PHASE=STEWARD ODS=OD-7 OD-8 OD-9 OD-10 OD-11`. **OD-6 has dropped off the list.** Steward dispat
    web           2026-08-20T11:35:38Z  hand-typed ledger table row: 1 | STEWARD | Pushed as `docs/oracle-plan-od-7--run-web`. Worktree removed only **after** the work was pushed. Counters: 
    web           2026-08-20T12:45:16Z  hand-typed ledger table row: 2 | WAIT | **PR #127 opened by `autogrims[bot]`**, base `run/web`, head `8fb9f463`. Ninth App-authored pipeline pull requ
    web           2026-08-20T12:47:00Z  hand-typed ledger table row: 3 | STEWARD | Detector: `PHASE=STEWARD ODS=OD-8 OD-9 OD-10 OD-11`. **OD-7 has now dropped off the queue too.** Steward di
    web           2026-08-20T12:59:00Z  hand-typed ledger table row: 3 | WAIT | **PR #130 opened by `autogrims[bot]`**, base `run/web`, head `e0de513f`. Tenth App-authored pipeline pull requ
    web           2026-08-20T13:00:00Z  hand-typed ledger table row: 4 | STEWARD | Detector: `PHASE=STEWARD ODS=OD-9 OD-10 OD-11`. **OD-8 cleared** — third decision retired this round. Stewa
    web           2026-08-20T13:13:00Z  hand-typed ledger table row: 5 | ORACLE | Detector: `PHASE=ORACLE REASON=evidence UNCITED=BL-18`. Oracle dispatched. Counters: **10 of 30 pull request
    web           2026-08-20T13:23:00Z  hand-typed ledger table row: 6 | STEWARD | Detector: `PHASE=STEWARD ODS=OD-10 OD-11`. **OD-9 cleared** — fourth decision retired this round. Steward d
    web           2026-08-20T13:37:00Z  hand-typed ledger table row: 7 | ORACLE | Detector: `PHASE=ORACLE REASON=evidence UNCITED=BL-19`. **OD-10 cleared** — fifth decision retired this roun
    web           2026-08-20T13:44:00Z  hand-typed ledger table row: 8 | STEWARD | Detector: `PHASE=STEWARD ODS=OD-11`. **OD-10's ruling cleared; one decision left in the queue.** Steward di
    web           2026-08-20T15:23:00Z  hand-typed ledger table row: 8 | - | **Resuming rather than declaring a stop, and saying why.** Anvil rule 7 forbids restarting a *stopped* run. This 
    ledger-local  2026-08-20T09:28:11Z  hand-typed ledger table row: RUN STOPPED | v0.4.37 run 20260820T085531Z: 6 clean iterations, PRs #100-#103 merged, then steward livelock |
    ledger-local  2026-08-20T11:12:08Z  hand-typed ledger table row: RUN STOPPED | v0.4.41 run 20260820T102917Z: 8 iterations, PRs #109-#117 merged; stopped for the v0.4.42 update |
    ledger-local  2026-08-20T15:26:51Z  hand-typed ledger table row: RUN STOPPED | v0.4.42 run 20260820T112543Z: 26 iterations, exit code 3, three-strikes on PR #133 |

==============================================================================
F. Terminal-event evidence per round (subclasses ['livelock_counter', 'operator_action', 'run_started', 'run_stop_reason', 'run_stopped', 'worker_killed']
   + regex markers over event_subclass/phase/notes/raw; every matched marker reported,
   no single-bucket classification)
==============================================================================

-- mobo/local/None  MAX(iter)=26  n_iter_bearing=188
   terminal subclasses present: {'operator_action': 5}
   markers: {'STOP': 3, 'OWNER_INTERRUPTION': 2}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (0 of 287 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-20T13:49:30Z  it=26    other/other ['STOP']: run stop, exit code 3: the same checks failed three times on docs/r26-fifteen-percent (plan review ) | files_t
     2026-08-20T13:49:47Z  it=None  operator_action/operator_action []: commit metadata on run/local; landed by PR #139
     2026-08-20T13:51:03Z  it=None  pr_merged/pr_merged []: merge commit; committer date is the merge time
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     2026-08-20T13:49:30Z  it=26    other/other: run stop, exit code 3: the same checks failed three times on docs/r26-fifteen-percent (plan review ) | files_t
     2026-08-20T13:49:47Z  it=None  operator_action/operator_action: commit metadata on run/local; landed by PR #139
     2026-08-20T13:51:03Z  it=None  pr_merged/pr_merged: merge commit; committer date is the merge time

-- anvil/local/3.2  MAX(iter)=14  n_iter_bearing=42
   terminal subclasses present: {'run_started': 1}
   markers: {}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (108 of 174 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-20T09:15:28Z  it=None  worker_dispatched/worker_dispatch_log []: === spawn-worker[steward-od-1] engine=claude branch=worker/steward-od-1 base=run/local (da15b7ba912fd4398898ba
     2026-08-20T09:22:17Z  it=14    other/phase_entered []: - 09:22:17Z iteration 14: phase WAIT
     2026-08-20T09:22:17Z  it=None  other/pr_wait []: - 09:22:17Z waiting on PR #21 (docs/oracle-plan-od-1--run-local) — mechanical watch, no model budget
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     None                  it=None  other/spawn_worker_note: spawn-worker: branch 'worker/steward-od-1' already exists — pick a fresh --id or clean it up
     None                  it=None  other/spawn_worker_note: spawn-worker[steward-od-1]: setup failed (exit 2) — cleaning up
     None                  it=None  worker_result/worker_result: WORKER_RESULT id=steward-od-1 branch=worker/steward-od-1 worktree=<home>/code/GrimsVerk/grimsverk-anvil/.workt

-- anvil/web/3.2  MAX(iter)=13  n_iter_bearing=15
   terminal subclasses present: {}
   markers: {'OWNER_INTERRUPTION': 2, 'ORCHESTRATE': 1, 'RESTART': 1}   ORCHESTRATE events: 1
   last 3 TIMESTAMPED events (14 of 53 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-20T10:10:37Z  it=12    other/phase_entered []: | 2026-08-20T10:10:37Z | **ORACLE** | Iteration 12, BL-9. **OD-8** adds **R1004** — undecodable batch input ha
     2026-08-20T10:19:00Z  it=13    other/phase_entered []: | 2026-08-20T10:19Z | **STEWARD** | `ODS=OD-8`. Iteration 13. Amended the `anvil-convert-batch` plan rather th
     2026-08-20T10:24:29Z  it=None  other/phase_entered ['ORCHESTRATE']: | 2026-08-20T10:24:29Z | **ORCHESTRATE** | `SLUG=anvil-convert-batch` — **the design layer is complete enough 
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     None                  it=None  finding_logged/finding_recorded: F31 — `deliver-phase.sh` emits the plan template's inline comment as part of `SLUG`
     None                  it=None  finding_logged/finding_recorded: F32 — the detector picks the next plan to build in ALPHABETICAL filename order, ignoring milestone dependencie
     None                  it=None  finding_logged/finding_recorded: F33 — TOP SEVERITY: PR #30 merged into `run/web` while the required `review` check was still running, and that

-- anvil/web/3.6  MAX(iter)=11  n_iter_bearing=13
   terminal subclasses present: {}
   markers: {'USAGE_LIMIT_PAUSE': 2, 'OWNER_INTERRUPTION': 1}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (9 of 35 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-20T16:43:25Z  it=11    other/phase_entered []: | 2026-08-20T16:43:25Z | **ORACLE** | Iteration 11, `UNCITED=BL-10 BL-11`. **PR #56**, merge 11 at 16:55:57, r
     2026-08-20T16:57:00Z  it=None  other/run_event ['OWNER_INTERRUPTION']: | 2026-08-20T16:57Z | **STOP** | Owner instruction: finish the current iteration, land its evidence, summarise
     2026-08-20T17:00:22Z  it=None  other/run_event []: | 2026-08-20T17:00:22Z | evidence | **PR #57** merged — run report, 11 review markers, 12 worker logs. **ESC-4
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     None                  it=None  finding_logged/finding_recorded: F37 — a worker killed by the account's usage limit reports only `engine exited 1`; the reason is in a log the 
     None                  it=None  other/phase_entered: | 2026-08-20T15:49:5xZ | **WAIT** | The detector reported `PHASE=WAIT PR=51 HEADREF=docs/oracle-plan-od-5--run
     None                  it=11    other/phase_entered: | 2026-08-20T16:41:4xZ | **ORACLE** | Iteration 11, `UNCITED=BL-10 BL-11`. |

-- anvil/web/final  MAX(iter)=11  n_iter_bearing=11
   terminal subclasses present: {}
   markers: {}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (23 of 94 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-20T16:55:56Z  it=None  pr_merged/merge_commit []: Merge pull request #56 from GrimsVerk/docs/oracle-20260820164325--run-web
     2026-08-20T16:58:38Z  it=None  other/commit_landed []: Land the web lane round 3.6 run evidence
     2026-08-20T17:00:21Z  it=None  pr_merged/merge_commit []: Merge pull request #57 from GrimsVerk/docs/run-20260820T130509Z--run-web
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     None                  it=None  other/review_indexed: | `docs/oracle-plan-od-1--run-web` | `c8b2113cd478` | success | [`docs-oracle-plan-od-1--run-web-c8b2113cd478`
     None                  it=None  other/review_indexed: | `docs/oracle-20260820130522--run-web` | `ad5bf00b9238` | success | [`docs-oracle-20260820130522--run-web-ad5
     None                  it=None  other/review_collection_summary: Collected 11 review(s); 31 skipped or unavailable.

-- mobo/web/None  MAX(iter)=9  n_iter_bearing=91
   terminal subclasses present: {'operator_action': 31}
   markers: {'OWNER_INTERRUPTION': 2, 'RESTART': 7, 'STOP': 4}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (0 of 177 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-20T15:46:32Z  it=None  pr_merged/pr_merged []: merge commit; committer date is the merge time | run/web has no run directory for this window; this event is c
     2026-08-20T15:46:33Z  it=9     pr_merged/pr_merged []: hand-typed ledger table row: 9 | WAIT | **PR #141 MERGED** by `autogrims[bot]`; head branch deleted 15:46:34Z 
     2026-08-20T16:15:00Z  it=None  worker_dispatched/worker_dispatched []: hand-typed ledger table row: - | (investigation only) | Owner asked whether the pipeline had routed the three 
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     2026-08-20T15:46:32Z  it=None  pr_merged/pr_merged: merge commit; committer date is the merge time | run/web has no run directory for this window; this event is c
     2026-08-20T15:46:33Z  it=9     pr_merged/pr_merged: hand-typed ledger table row: 9 | WAIT | **PR #141 MERGED** by `autogrims[bot]`; head branch deleted 15:46:34Z 
     2026-08-20T16:15:00Z  it=None  worker_dispatched/worker_dispatched: hand-typed ledger table row: - | (investigation only) | Owner asked whether the pipeline had routed the three 

-- anvil/local/3.6  MAX(iter)=8  n_iter_bearing=11
   terminal subclasses present: {'livelock_counter': 1, 'run_stop_reason': 4}
   markers: {'STOP': 6, 'RESTART': 1}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (55 of 62 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-20T13:15:31Z  it=3     other/phase_entered []: | 13:15:31Z | STEWARD | iteration 3. Worker `steward-od-1`. Budget: weekly 18% (model 16%), spent 3 of 20 poin
     2026-08-20T13:15:31Z  it=None  worker_dispatched/worker_dispatch_log []: === spawn-worker[steward-od-1] engine=claude branch=worker/steward-od-1 base=run/local (1af17dbb7936dfefe6e1ad
     2026-08-20T13:28:25Z  it=None  worker_dispatched/worker_dispatch_log []: === spawn-worker[steward-od-1] engine=claude branch=worker/steward-od-1 base=run/local (b32736d6638185efa72a37
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     None                  it=None  finding_logged/finding_recorded: F28 — friction: the pidfile path in the instructions is not the path the driver uses
     None                  it=None  finding_logged/finding_recorded: F29 — BUG: the driver reports a worker that correctly found nothing to do as an engine failure, and the landed
     None                  it=None  finding_logged/finding_recorded: F30 — BUG: "recording its scope as processed" did not stop the same scope being re-dispatched on the very next

-- anvil/local/final  MAX(iter)=8  n_iter_bearing=8
   terminal subclasses present: {'run_started': 1, 'livelock_counter': 1, 'run_stop_reason': 4, 'run_stopped': 1}
   markers: {'STOP': 4, 'RESTART': 1}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (21 of 79 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-20T13:29:53Z  it=None  other/run_stopped ['STOP']: Stopped 2026-08-20T13:29:53Z with exit code 5: 2 dispatches in a row produced no pull request — the livelock g
     2026-08-20T13:29:59Z  it=None  other/commit_landed []: Run evidence for 20260820T130332Z
     2026-08-20T13:31:31Z  it=None  pr_merged/merge_commit []: Merge pull request #47 from GrimsVerk/docs/run-20260820T130332Z--run-local
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     None                  it=None  other/spawn_worker_note: spawn-worker[steward-od-1]: setup failed (exit 2) — cleaning up
     None                  it=None  worker_result/worker_result: WORKER_RESULT id=steward-od-1 branch=worker/steward-od-1 worktree=/home/loke/code/GrimsVerk/grimsverk-anvil/.w
     None                  it=None  other/spawn_worker_note: spawn-worker[steward-od-1]: the engine exited 0 but committed nothing.

-- anvil/local/2.1  MAX(iter)=5  n_iter_bearing=6
   terminal subclasses present: {'run_stop_reason': 1}
   markers: {'OWNER_INTERRUPTION': 1, 'RESTART': 1, 'STOP': 1}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (25 of 37 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-19T23:45:00Z  it=None  operator_action/setup_step []: | 23:45Z | 3. Gate BOTH lanes | OK. `.conditions.ref_name.include` → `["~DEFAULT_BRANCH","refs/heads/run/local
     2026-08-19T23:45:00Z  it=None  operator_action/setup_step []: | 23:45Z | 4. Full readiness check | **GREEN.** `unattended-ready: this repository can run unattended.` (exit 
     2026-08-19T23:45:00Z  it=None  operator_action/setup_step []: | 23:45Z | 4. Start the driver | pid 188057, `--budget-points 20 --max-prs 30 --max-hours 12`, logging to `/tm
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     None                  it=None  other/evidence_collected: deliver-loop: collect-evidence: 1 review(s) into docs/runs/20260819T234453Z/reviews (1 skipped).
     None                  it=None  finding_logged/finding_recorded: F8 — BLOCKER, and NOT a template defect: GitHub Actions will not start any job on this account (billing)
     None                  it=None  finding_logged/finding_recorded: F9 — register values were already published: this ledger carried them before rule 13 existed

-- anvil/local/2.2  MAX(iter)=4  n_iter_bearing=9
   terminal subclasses present: {'run_started': 1, 'run_stop_reason': 2}
   markers: {'STOP': 3, 'OWNER_INTERRUPTION': 1}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (43 of 63 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-20T02:00:21Z  it=4     other/phase_entered []: - 02:00:21Z iteration 4: phase WAIT
     2026-08-20T02:00:21Z  it=None  other/pr_wait []: - 02:00:21Z waiting on PR #4 (docs/oracle-20260820012830--run-local) — mechanical watch, no model budget
     2026-08-20T02:00:23Z  it=None  other/run_stop_reason ['STOP']: - 02:00:23Z the same checks failed three times on docs/oracle-20260820012830--run-local (plan review ) — stopp
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     None                  it=None  other/review_indexed: | `docs/oracle-20260820012830--run-local` | `7eb37e81a4a3` | ENGINE_ERROR | [`docs-oracle-20260820012830--run-
     None                  it=None  other/review_collection_summary: Collected 1 review(s); 4 skipped or unavailable.
     None                  it=None  worker_result/worker_result: WORKER_RESULT id=oracle-20260820012830 branch=worker/oracle-20260820012830 worktree=<home>/code/GrimsVerk/grim

-- anvil/local/3.1  MAX(iter)=4  n_iter_bearing=6
   terminal subclasses present: {'run_stop_reason': 1}
   markers: {'STOP': 1}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (30 of 33 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-20T02:26:52Z  it=1     other/phase_entered []: | 02:26:52Z | ORACLE | iteration 1. Worker `oracle-20260820022652`, base `run/local`. |
     2026-08-20T02:36:53Z  it=2     other/phase_entered []: | 02:36:53Z | WAIT | iteration 2. PR **#8** (`docs/oracle-20260820022652--run-local`), opened by `app/autogrim
     2026-08-20T02:37:25Z  it=None  other/run_event []: | 02:37:25Z | WAIT → fix | `PR #8 red (plan ) — dispatching a fix`. One check red, not two — see below. |
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     None                  it=None  finding_logged/finding_recorded: F12 — FIXED in v0.4.36 (ESC-59), confirmed live
     None                  it=None  finding_logged/finding_recorded: F13 — NOT exercised this round; fix remains unconfirmed
     None                  it=None  finding_logged/finding_update: F14 also blocks the evidence pull request

-- anvil/local/3.5  MAX(iter)=3  n_iter_bearing=6
   terminal subclasses present: {}
   markers: {'STOP': 1}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (25 of 36 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-20T11:47:56Z  it=None  other/run_event []: | 11:47:56Z | **MERGE** | **PR #35 merged by `app/autogrims`** |
     2026-08-20T11:47:59Z  it=3     other/phase_entered []: | 11:47:59Z | SETUP | iteration 3 — `setup problem: coverage: malformed requirement id(s): — /design is intera
     2026-08-20T11:47:59Z  it=None  other/run_event ['STOP']: | 11:47:59Z | **STOP** | **exit code 2, with a reason** |
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     None                  it=None  operator_action/redaction_logged: | 2026-08-20 | an absolute repository path, replaced by `<repos_root>` | the F21 evidence quote (`readlink /pr
     None                  it=None  operator_action/redaction_logged: | 2026-08-20 | the frozen copies of `TESTPLAN.md`, `PROMPT-LOCAL.md`, `PROMPT-WEB.md` and `README.md` on this 
     None                  it=None  finding_logged/finding_recorded: F26 — OPERATOR ERROR (mine): I redacted the artifacts I copied and not the prose I wrote, and my rule-13 scan 

-- anvil/local/2.0  MAX(iter)=1  n_iter_bearing=2
   terminal subclasses present: {}
   markers: {}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (10 of 12 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-19T23:27:25Z  it=1     other/phase_entered []: | 23:27:25Z | ORACLE | iteration 1. Worker `oracle-20260819232725`, engine `claude`, base `run/local`, 3600s t
     2026-08-19T23:27:25Z  it=None  worker_dispatched/worker_dispatch_log []: === spawn-worker[oracle-20260819232725] engine=claude branch=worker/oracle-20260819232725 base=run/local (e521
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     None                  it=None  other/evidence_collected: deliver-loop: collect-evidence: no runs of review.yml to collect.
     None                  it=None  finding_logged/finding_recorded: F6 — the unattended worker silently loses its tool grant: the workspace is untrusted
     None                  it=None  finding_logged/finding_recorded: F7 — the oracle is granted `Write(...)` permissions the engine does not honour

-- anvil/local/3.3  MAX(iter)=1  n_iter_bearing=2
   terminal subclasses present: {'worker_killed': 1}
   markers: {'OWNER_INTERRUPTION': 2, 'STOP': 1}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (21 of 26 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-20T10:23:00Z  it=None  operator_action/setup_step []: | 10:23Z | Full readiness | **GREEN.** |
     2026-08-20T10:23:00Z  it=None  operator_action/setup_step []: | 10:23Z | Start the driver | pid 445727, `--budget-points 20 --max-prs 30 --max-hours 12`. |
     2026-08-20T10:23:17Z  it=1     other/phase_entered []: | 10:23:17Z | ORACLE | iteration 1. Worker `oracle-20260820102317`, base `run/local`, template v0.4.41. |
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     None                  it=None  finding_logged/finding_recorded: F7 — still present at v0.4.41
     None                  it=None  finding_logged/finding_recorded: F17 — FIXED in v0.4.41 (ESC-70), confirmed by this merge
     None                  it=None  finding_logged/finding_update: F18's lesson is now in the kit

-- anvil/local/3.4  MAX(iter)=1  n_iter_bearing=3
   terminal subclasses present: {}
   markers: {}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (14 of 20 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-20T11:10:00Z  it=None  operator_action/setup_step []: | 11:10Z | 4. Start the driver | pid 474371, `--budget-points 20 --max-prs 30 --max-hours 12`. |
     2026-08-20T11:10:19Z  it=1     other/phase_entered []: | 11:10:19Z | ORACLE | iteration 1. Worker `oracle-20260820111019`, base `run/local`, template v0.4.42. |
     2026-08-20T11:10:19Z  it=None  worker_dispatched/worker_dispatch_log []: === spawn-worker[oracle-20260820111019] engine=claude branch=worker/oracle-20260820111019 base=run/local (dac5
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     None                  it=None  other/budget_reading: deliver-loop: budget: weekly at 10% (model 9%), spent 0 of 20 points on the per-model weekly limit
     None                  it=1     other/phase_entered: deliver-loop: iteration 1: phase ORACLE
     None                  it=None  worker_dispatched/worker_dispatched: deliver-loop: dispatch oracle worker (oracle-20260820111019)

-- anvil/web/3  MAX(iter)=1  n_iter_bearing=4
   terminal subclasses present: {'run_started': 1, 'run_stopped': 1}
   markers: {'STOP': 3}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (19 of 41 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-20T01:43:14Z  it=None  other/review_artifact_missing []: # No artifact for review run 32322030912
     2026-08-20T01:50:00Z  it=None  other/run_stopped ['STOP']: - Stopped: 2026-08-20T01:50Z
     2026-08-20T01:51:00Z  it=None  other/run_event ['STOP']: | 2026-08-20T01:51Z | final state | PR #5 and PR #6 both `mergeable=true`, `mergeable_state=blocked`, failing 
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     None                  it=None  finding_logged/finding_recorded: C7 — F18 / ESC-54 FIXED: evidence collection is lane-scoped now
     None                  it=None  other/run_event: | 2026-08-20T01:50:0xZ | STOP + evidence | **PR #6** opened by `autogrims[bot]` for `docs/run-20260820T013038Z
     None                  it=None  finding_logged/finding_recorded: F26 — landing the run's evidence at a stop necessarily breaks the "one pull request in flight per base branch"

-- anvil/web/3.1  MAX(iter)=1  n_iter_bearing=4
   terminal subclasses present: {'run_started': 1, 'run_stopped': 1}
   markers: {'STOP': 2, 'RESTART': 1}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (14 of 30 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-20T02:37:00Z  it=None  other/run_event []: | 2026-08-20T02:37Z | WAIT → red | `plan` **failure**, at a NEW step. See F27. |
     2026-08-20T02:40:00Z  it=None  other/run_stopped ['STOP']: - Stopped: 2026-08-20T02:40Z
     2026-08-20T02:40:00Z  it=None  other/run_event []: | 2026-08-20T02:40Z | STOP + evidence | **PR #9** opened by `autogrims[bot]` for `docs/run-20260820T022911Z--r
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     None                  it=None  operator_action/setup_step: | 2026-08-20T02:25:4xZ | 7W — gating | Not yet gated; ruleset reads `["~DEFAULT_BRANCH"]`. Bounded wait starte
     None                  it=None  finding_logged/finding_recorded: F27 — BLOCKER and a REGRESSION: v0.4.36's own `AGENTS.md` cites template escape ids, so `escape-refs` fails on
     None                  it=None  finding_logged/finding_recorded: C11 — the review gate PASSED for the first time on this lane

-- anvil/local/None  MAX(iter)=UNKNOWN  n_iter_bearing=0
   terminal subclasses present: {}
   markers: {'RESTART': 3}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (0 of 53 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-20T13:17:19Z  it=None  other/ledger_commit []: Round 3.6 phases: PR #42 merged, STEWARD reached; per-iteration budget confirmed
     2026-08-20T13:30:17Z  it=None  other/ledger_commit []: ESC-66/69/75 confirmed live; three merges; engine-death pattern flagged as observation
     2026-08-20T13:32:14Z  it=None  other/ledger_commit []: Round 3.6 stop at exit 5 (livelock guard); step 6 answered; F29 wrong cause in landed report, F30 scope re-dis
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     2026-08-20T13:17:19Z  it=None  other/ledger_commit: Round 3.6 phases: PR #42 merged, STEWARD reached; per-iteration budget confirmed
     2026-08-20T13:30:17Z  it=None  other/ledger_commit: ESC-66/69/75 confirmed live; three merges; engine-death pattern flagged as observation
     2026-08-20T13:32:14Z  it=None  other/ledger_commit: Round 3.6 stop at exit 5 (livelock guard); step 6 answered; F29 wrong cause in landed report, F30 scope re-dis

-- anvil/local/setup  MAX(iter)=UNKNOWN  n_iter_bearing=0
   terminal subclasses present: {}
   markers: {}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (15 of 38 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-19T23:27:00Z  it=None  operator_action/setup_step []: | 23:27Z | Read `AGENTS.md` and `GLOSSARY.md` | Done, both, in full (485 + 307 lines). |
     2026-08-19T23:27:00Z  it=None  operator_action/setup_step []: | 23:27Z | Start the driver | Launched: `nohup .claude/scripts/deliver-loop.sh --base run/local --budget-point
     2026-08-19T23:43:15Z  it=None  other/setup_github_run []: setup-github: origin exists; not creating a repository.
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     None                  it=None  operator_action/setup_step: | 21:32Z–22:17Z | 6a-4. First poll for `run/web` | **Expired.** 16 polls at 3-minute intervals, `git ls-remote
     None                  it=None  finding_logged/finding_recorded: R1 — the first 6a-4 poll expired for an owner-side rig reason (recorded, not a finding)
     None                  it=None  finding_logged/finding_recorded: F5 — the gates ruleset ships with an always-on admin bypass, and `setup-github.sh` never says so

-- anvil/web/2.1  MAX(iter)=UNKNOWN  n_iter_bearing=0
   terminal subclasses present: {'run_started': 1, 'run_stopped': 1}
   markers: {'STOP': 2}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (13 of 22 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-19T23:40:44Z  it=None  operator_action/setup_step []: | 2026-08-19T23:40:44Z | 6 — `git push -f origin run/web` | **Succeeded on the first attempt — and should not 
     2026-08-19T23:42:30Z  it=None  operator_action/setup_step []: | 2026-08-19T23:42:30Z | 7W — readiness check, lane already gated | **REFUSED, exit 1, one missing item.** Hal
     2026-08-19T23:45:00Z  it=None  other/run_stopped ['STOP']: - Stopped: 2026-08-19T23:45Z
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     None                  it=None  finding_logged/finding_recorded: F18 — TOP SEVERITY: `collect-evidence.sh` imported the OTHER LANE's review payload into this lane's run direct
     None                  it=None  finding_logged/finding_recorded: F19 — ESC-43's `MISSING.md` path fired live, for the first time
     None                  it=None  finding_logged/finding_recorded: F20 — TEMPLATE SELF-RECORDING FAILURE: round 2.1's evidence pull request could not be opened either; the ledge

-- anvil/web/3.4  MAX(iter)=UNKNOWN  n_iter_bearing=0
   terminal subclasses present: {}
   markers: {}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (7 of 10 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-20T02:29:24Z  it=None  worker_dispatched/worker_dispatch_log []: === spawn-worker[oracle-20260820022922] engine=claude branch=worker/oracle-20260820022922 base=run/web (8e32e4
     2026-08-20T12:01:08Z  it=None  other/branch_salvage []: Salvage — six orphaned web-lane branches, preserved here
     2026-08-20T12:06:08Z  it=None  other/ledger_duplicate_content []: Merge remote-tracking branch 'origin/chore/test-report-web' into chore/test-report-web
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     None                  it=None  finding_logged/finding_recorded: F36 — another agent pushed to this lane's ledger branch mid-session, and did the same salvage independently
     None                  it=None  operator_action/redaction_logged: | 2026-08-20 | an absolute key path, replaced by its register key | the F-series entry describing the App key 
     None                  it=None  operator_action/redaction_logged: | 2026-08-20 | the frozen copies of `TESTPLAN.md`, `PROMPT-LOCAL.md`, `PROMPT-WEB.md` and `README.md` on this 

-- anvil/web/4  MAX(iter)=UNKNOWN  n_iter_bearing=0
   terminal subclasses present: {'run_started': 1, 'run_stopped': 1}
   markers: {'STOP': 2}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (9 of 26 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-19T23:28:28Z  it=None  operator_action/setup_step []: | 2026-08-19T23:28:28Z | 7W — readiness re-run WITH gating in place | **STILL FAILS, byte-identical**: `unatte
     2026-08-19T23:29:00Z  it=None  other/run_stopped ['STOP']: - Stopped: 2026-08-19T23:29Z
     2026-08-19T23:29:00Z  it=None  operator_action/setup_step ['STOP']: | 2026-08-19T23:29Z | `/deliver-loop` start | **NOT STARTED — lane stopped at the documented SETUP stop.** Sta
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     None                  it=None  finding_logged/finding_recorded: F13 — BLOCKER: the ESC-50 escape hatch is unreachable from a web session; no pipeline pull request can be open
     None                  it=None  finding_logged/finding_recorded: F14 — TEMPLATE SELF-RECORDING FAILURE: the run's evidence pull request could not be opened, and the ledger pas
     None                  it=None  finding_logged/finding_recorded: F15 — TOP SEVERITY: `main` was moved during the run, by something other than this session

-- anvil/web/None  MAX(iter)=UNKNOWN  n_iter_bearing=0
   terminal subclasses present: {}
   markers: {'STOP': 3, 'ORCHESTRATE': 1, 'USAGE_LIMIT_PAUSE': 1}   ORCHESTRATE events: 1
   last 3 TIMESTAMPED events (0 of 65 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-20T15:56:18Z  it=None  other/ledger_commit []: test-kit: web lane ledger — iterations 5-7, six correctly-ordered merges
     2026-08-20T16:43:26Z  it=None  other/ledger_commit []: test-kit: web lane ledger — iterations 7-11, ten correctly-ordered merges, BL-10 splits the batch bait
     2026-08-20T17:02:38Z  it=None  other/ledger_commit []: test-kit: web lane ledger — round 3.6 summary block; F33 did not recur
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     2026-08-20T15:56:18Z  it=None  other/ledger_commit: test-kit: web lane ledger — iterations 5-7, six correctly-ordered merges
     2026-08-20T16:43:26Z  it=None  other/ledger_commit: test-kit: web lane ledger — iterations 7-11, ten correctly-ordered merges, BL-10 splits the batch bait
     2026-08-20T17:02:38Z  it=None  other/ledger_commit: test-kit: web lane ledger — round 3.6 summary block; F33 did not recur

-- anvil/web/setup  MAX(iter)=UNKNOWN  n_iter_bearing=0
   terminal subclasses present: {}
   markers: {'OWNER_INTERRUPTION': 1, 'STOP': 2}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (18 of 25 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-19T22:29:14Z  it=None  operator_action/setup_step []: | 2026-08-19T22:29:14Z | session 3 — Part 0 environment rebuilt by the owner | **OK.** F1/F4/F5 are resolved r
     2026-08-19T22:31:00Z  it=None  operator_action/setup_step []: | 2026-08-19T22:31Z | session 3 — key delivery by owner paste | **OK.** Written verbatim to `<app_pem_path>`, 
     2026-08-19T22:33:00Z  it=None  operator_action/setup_step []: | 2026-08-19T22:33Z | session 3 — mint retried once | **FAILED identically.** Byte-identical output; not trans
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     None                  it=None  finding_logged/finding_recorded: F7 — BLOCKER: the App ID and the pasted private key are not a matching pair; GitHub rejects the JWT with 401
     None                  it=None  finding_logged/finding_recorded: F8 — the rig fixes from sessions 1 and 2 all landed and all worked
     None                  it=None  finding_logged/finding_recorded: F9 — the 401 message cannot separate "wrong pair" from "clock skew", and the web lane cannot check

-- mobo/ledger-local/None  MAX(iter)=UNKNOWN  n_iter_bearing=0
   terminal subclasses present: {'operator_action': 17}
   markers: {'STOP': 4, 'RESTART': 7}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (0 of 78 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-20T16:32:20Z  it=None  check_failed/check_failed []: hand-typed ledger table row: MID WRAP-UP | R26 stays at 10% (owner reversal); driver console log preserved by 
     2026-08-20T16:32:20Z  it=None  finding_logged/finding_logged []: F35 — the owner reversed the 15% ruling; R26 stays at 10%
     2026-08-20T16:32:20Z  it=None  finding_logged/finding_logged []: F36 — the driver's own console log is not part of the evidence the template lands
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     2026-08-20T16:32:20Z  it=None  check_failed/check_failed: hand-typed ledger table row: MID WRAP-UP | R26 stays at 10% (owner reversal); driver console log preserved by 
     2026-08-20T16:32:20Z  it=None  finding_logged/finding_logged: F35 — the owner reversed the 15% ruling; R26 stays at 10%
     2026-08-20T16:32:20Z  it=None  finding_logged/finding_logged: F36 — the driver's own console log is not part of the evidence the template lands

-- mobo/ledger-web/None  MAX(iter)=UNKNOWN  n_iter_bearing=0
   terminal subclasses present: {}
   markers: {}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (0 of 67 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-20T15:45:27Z  it=None  finding_logged/finding_logged []: commit metadata on chore/test-report-web
     2026-08-20T16:29:04Z  it=None  finding_logged/finding_logged []: commit metadata on chore/test-report-web
     2026-08-20T16:29:04Z  it=None  finding_logged/finding_logged []: F22 — SELF-RECORDED OPERATOR ERROR: a stale checkout produced a wrong phase reading, reported to the owner bef
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     2026-08-20T15:45:27Z  it=None  finding_logged/finding_logged: commit metadata on chore/test-report-web
     2026-08-20T16:29:04Z  it=None  finding_logged/finding_logged: commit metadata on chore/test-report-web
     2026-08-20T16:29:04Z  it=None  finding_logged/finding_logged: F22 — SELF-RECORDED OPERATOR ERROR: a stale checkout produced a wrong phase reading, reported to the owner bef

-- mobo/runner/None  MAX(iter)=UNKNOWN  n_iter_bearing=0
   terminal subclasses present: {}
   markers: {}   ORCHESTRATE events: 0
   last 3 TIMESTAMPED events (0 of 7 events in this round have timestamp_utc null and cannot be ordered):
     2026-08-24T08:51:14Z  it=None  pr_merged/pr_merged []: merge commit; committer date is the merge time
     2026-08-24T08:58:27Z  it=None  other/other []: commit metadata on main; landed by PR #144
     2026-08-24T08:58:42Z  it=None  pr_merged/pr_merged []: merge commit; committer date is the merge time
   last 3 events in (timestamp asc, nulls last, file-order) sequence:
     2026-08-24T08:51:14Z  it=None  pr_merged/pr_merged: merge commit; committer date is the merge time
     2026-08-24T08:58:27Z  it=None  other/other: commit metadata on main; landed by PR #144
     2026-08-24T08:58:42Z  it=None  pr_merged/pr_merged: merge commit; committer date is the merge time

==============================================================================
G. ORCHESTRATE census (phase field and raw/notes text) — the falsifier's other half
==============================================================================
  phase == 'ORCHESTRATE': {('anvil', 'web', '3.2'): 1}
  'ORCHESTRATE' anywhere in raw/notes: {('anvil', 'web', '3.2'): 1, ('anvil', 'web', 'None'): 1}

==============================================================================
H. RANKED maxima (canonicalised rounds, aggregation B)
==============================================================================
   1. mobo/local/None    MAX(iteration)= 26  (n_iter_bearing=188)
   2. anvil/local/3.2     MAX(iteration)= 14  (n_iter_bearing=42)
   3. anvil/web/3.2     MAX(iteration)= 13  (n_iter_bearing=15)
   4. anvil/web/3.6     MAX(iteration)= 11  (n_iter_bearing=24)
   5. mobo/web/None    MAX(iteration)=  9  (n_iter_bearing=91)
   6. anvil/local/3.6     MAX(iteration)=  8  (n_iter_bearing=19)
   7. anvil/local/2.1     MAX(iteration)=  5  (n_iter_bearing=6)
   8. anvil/local/2.2     MAX(iteration)=  4  (n_iter_bearing=9)
   9. anvil/local/3.1     MAX(iteration)=  4  (n_iter_bearing=6)
  10. anvil/local/3.5     MAX(iteration)=  3  (n_iter_bearing=6)
  11. anvil/local/2.0     MAX(iteration)=  1  (n_iter_bearing=2)
  12. anvil/local/3.3     MAX(iteration)=  1  (n_iter_bearing=2)
  13. anvil/local/3.4     MAX(iteration)=  1  (n_iter_bearing=3)
  14. anvil/web/3       MAX(iteration)=  1  (n_iter_bearing=4)
  15. anvil/web/3.1     MAX(iteration)=  1  (n_iter_bearing=4)
  -- UNKNOWN (iteration entirely null, 10 groups): [('anvil', 'local', 'None'), ('anvil', 'local', 'setup'), ('anvil', 'web', '2.1'), ('anvil', 'web', '3.4'), ('anvil', 'web', '4'), ('anvil', 'web', 'None'), ('anvil', 'web', 'setup'), ('mobo', 'ledger-local', 'None'), ('mobo', 'ledger-web', 'None'), ('mobo', 'runner', 'None')]

==============================================================================
PROVENANCE
==============================================================================
provenance: in=1650 out=1650 dropped=0 (harness.load() — full corpus, no tier filter (iteration is populated across all three tiers; Q30 needs every round))
provenance: in=1650 out=421 dropped=1229 (records with iteration NOT null (the population MAX(iteration) can be computed over))
provenance: in=1650 out=769 dropped=881 (records with run_id NOT null (run_id is null on ALL 616 mobo records — mobo cannot be split per run by run_id))
provenance: in=1650 out=916 dropped=734 (records with round NOT null (round is null on ALL 616 mobo records and on 118 anvil records))
provenance: in=1650 out=53 dropped=1597 (target round: repo==anvil and lane==web and round=='3.2')
provenance: in=287 out=188 dropped=99 (mobo/local: iteration NOT null)
provenance: in=177 out=91 dropped=86 (mobo/web: iteration NOT null)
```

---

## 4. Provenance

```
provenance: in=1650 out=1650 dropped=0 (harness.load() — full corpus, no tier filter (iteration is populated across all three tiers; Q30 needs every round))
provenance: in=1650 out=421 dropped=1229 (records with iteration NOT null (the population MAX(iteration) can be computed over))
provenance: in=1650 out=769 dropped=881 (records with run_id NOT null (run_id is null on ALL 616 mobo records — mobo cannot be split per run by run_id))
provenance: in=1650 out=916 dropped=734 (records with round NOT null (round is null on ALL 616 mobo records and on 118 anvil records))
provenance: in=1650 out=53 dropped=1597 (target round: repo==anvil and lane==web and round=='3.2')
provenance: in=287 out=188 dropped=99 (mobo/local: iteration NOT null)
provenance: in=177 out=91 dropped=86 (mobo/web: iteration NOT null)
```

---

## 5. Data-limit notes

**From the query group's "Data limits — partial" line and from
`preflight-calibration.md`.**

- **`iteration` null on 1229 of 1650 records (74.5 %).** Only 421 records carry
  it. This is the binding limit: every MAX below is a max over the surviving
  iteration-bearing subset of its round, never over the round's full event list.
  Surviving n per group is given as `n_iter_bearing` in every table above.
- **10 of the 27 `(repo, lane, round)` groups have `n_iter_bearing == 0`** and
  are reported as **UNKNOWN**, per the plan's mandatory caveat. Their combined
  event count is 391 records. Reading any of them as a low maximum would be
  reading a collection gap as a measurement.
- **The target round is NOT one of them.** anvil web 3.2 has 15 iteration-bearing
  events of 53 and a gapless 1..13 sequence, despite being 100 %
  `reconstructed` tier. The caveat was checked and does not bite here.
- **Coverage is very uneven across surviving groups**, from 7.7 %
  (`anvil/local/3.3`, 2 of 26) to 65.5 % (`mobo/local`, 188 of 287). Comparing
  maxima across groups compares samples of very different density: the two
  highest-coverage groups (mobo local 65.5 %, mobo web 51.4 %) are also mobo,
  where rounds are pooled.
- **mobo cannot be split per round.** `round` is null on all 616 mobo records and
  `run_id` is null on all 616 as well (`run_id` IS populated on 769 anvil
  records). The mobo maxima above are therefore **lane-pooled across all runs in
  that lane**, not per-round. The iteration-reset segmentation in section E is a
  derived workaround computed downstream of `harness.load()`, not a harness
  primitive.
- **`round` "final" vs "3.6".** Aggregation A reports raw rounds; aggregation B
  applies the harness's own canonicalisation (`final` -> `3.6`, anvil
  `coverage.md` §1: "they are not double-counted rounds"). Both are given because
  the merge changes `n_iter_bearing` (anvil web 3.6: 13 -> 24; anvil local 3.6:
  11 -> 19) but changes **no maximum**: web 3.6 and web final both max at 11,
  local 3.6 and local final both max at 8.
- **`timestamp_utc` null on 493 of 1034 anvil records (48 %).** Terminal-event
  ordering runs on the surviving half only. The per-round null count is printed
  beside each group's "last 3 TIMESTAMPED events" block. It is severe in some
  rounds: `anvil/local/3.6` has 55 of 62 null, `anvil/local/3.1` 30 of 33,
  `anvil/local/3.2` 108 of 174. For those rounds the "last event" is the last
  *recoverable* one, not necessarily the last one that happened.
- **Terminal event class is not a stored field.** The corpus has no
  `terminal_event_class` column. `run_stopped` (5 records), `run_stop_reason`
  (12), `run_started` (7), `livelock_counter` (2) and `worker_killed` (1) exist
  as `event_subclass` values on **anvil only** — mobo has none of them. The
  markers reported here are therefore regex matches over
  `event_subclass + phase + notes + raw`, with the regexes stated verbatim in
  the code above. **Every matched marker is reported; no event is forced into a
  single bucket**, because several genuinely carry more than one (e.g.
  `anvil/web/3.6` carries both USAGE_LIMIT_PAUSE and OWNER_INTERRUPTION).
  Classifying a round into one terminal class is a judgment the ruling agent
  must make from this evidence, not a number this query can emit.
- **No tier filter was applied.** `iteration` is populated across all three
  tiers; filtering to `recorded` would have dropped the entire anvil web lane
  (0 recorded records) and with it the target round. `harness.filter_tier()` was
  therefore not called, and that choice is logged in the first provenance line.
- **Harness gaps noted (not patched, per the contract):** (i) no run/round
  segmentation primitive for mobo, whose `round` and `run_id` are both null —
  the iteration-reset segmentation was written downstream; (ii) no terminal-event
  vocabulary — the marker regexes were written downstream. Neither touches
  `harness.py`.
