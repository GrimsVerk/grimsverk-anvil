# Q28 — Worker-interval coverage of run wall clock, mobo local

**Query:** Q28. **Serves:** H036 (AGENT-OPUS H5, `SOLO` `SHARP`).

Numbers and provenance only. No verdict is offered here.

Harness: `postmortem/analysis/harness.py`, `HARNESS_VERSION = 1.0.1-frozen-20260826`.

---

## 1. Headline numbers

Uncovered wall clock = seconds inside a run's start→stop span that lie in **no**
dispatch→result interval. Reported **per run**, never pooled (per H036).

| run stamp | start | machine stop | span | policy A uncovered | policy B uncovered |
| --- | --- | --- | ---: | ---: | ---: |
| `20260820T085531Z` | 08:55:31Z | 09:24:57Z | 1766 s | 747 s = **42.30 %** | 365 s = **20.67 %** |
| `20260820T102917Z` | 10:29:17Z | 11:08:20Z | 2343 s | 604 s = **25.78 %** | 604 s = **25.78 %** |
| `20260820T112543Z` | 11:25:43Z | 13:49:30Z | 8627 s | 1672 s = **19.38 %** | 1672 s = **19.38 %** |

The two policies differ only in how the single unpaired dispatch is treated
(§3); they are identical on runs 2 and 3, which have no unpaired dispatch.

- **Policy A** — an unpaired dispatch contributes **no** interval (conservative
  on coverage, so uncovered is an upper bound).
- **Policy B** — an unpaired dispatch covers `dispatch → run stop` (generous on
  coverage, so uncovered is a lower bound).

Both policies are reported because the choice moves run 1 across the plan's
25 % line and no evidence in the corpus decides it: `local-0045`
(`worker id=steward-od-6`, 09:18:35Z) has no result event of any tier, and the
run stops 382 s later.

Pooled figures were computed only as a cross-check and are **not** the reported
result: 23.74 % (A) / 20.74 % (B).

---

## 2. Field state that shaped the method — `worker_id` is null on all of mobo

The plan's "Reads" line names `worker_id` on dispatch and result events. The
**`worker_id` schema field is null on all 616 mobo records** (verified in the
script; provenance line `in=616 out=0`). Every non-null `worker_id` in the
corpus is on an anvil record. The recorded-tier mobo lane is therefore
`worker_id`-blind at the field level, consistent with the preflight note that
the recorded tier is nearly id-blind.

The worker identity survives in the `notes` **text** instead:

- dispatch: `worker id=<X>` — e.g. `worker id=oracle-20260820085541`
- result: `WORKER_RESULT id=<X> branch=... exit=... commits=...`

Ids were parsed out of `notes` with `\bworker id=(\S+)` and
`\bWORKER_RESULT id=(\S+)`. This is a documented departure from the plan's
literal field, made because the literal field is empty; it is computed
downstream of `harness.load()` and does not patch the harness.

---

## 3. How dispatches were paired to results

Over the recorded mobo-local stream in strict `(timestamp_utc, event_id)` order:

1. A `worker_dispatched` opens an outstanding slot.
2. The next `worker_result` closes the **most recent** still-open slot (LIFO).
   Where both sides carry a notes-id, the ids must **match** — they did in every
   such case, so the pairing is not adjacency-guessing where ids exist.
3. A dispatch never closed by a later result is **unpaired**.

Outcome: **22 pairs, 1 unpaired dispatch, 0 orphan results.**

- **17 of 22 pairs closed on a matching notes id.**
- **5 of 22 closed by adjacency alone**, because one or both sides carry no id:
  - `local-0039 → local-0043` — the result is `worker failed; see the
    spawn-worker lines above it` and carries no `WORKER_RESULT id=`. Zero-length
    interval (both at 09:18:32Z).
  - the 4 fix sessions of run 3 (`local-0256/0257`, `0263/0264`, `0271/0272`,
    `0278/0279`) — `fix session dispatched; no worker log lands for a fix
    session`; neither side carries an id.

**Fraction of dispatches with no result event: 1 of 23 = 4.3 %**
(`local-0045`, 09:18:35Z, `worker id=steward-od-6`, run 1). Note this dispatch
re-uses the id `steward-od-6`, which `local-0039`/`local-0043` had just used and
closed 3 s earlier, so an id-only join would have been ambiguous here; the LIFO
ordering resolves it.

### `gap_seconds` cross-check

`gap_seconds` is *seconds since the previous recorded event*, not a
dispatch→result span in general. It coincides with the span exactly when the
dispatch is the immediately preceding recorded event. That is true of the four
fix-session pairs, and `gap_seconds` equals the span in all four:

| pair | dispatch immediately precedes result? | `gap_seconds` | timestamp span |
| --- | --- | ---: | ---: |
| `local-0256 → local-0257` | yes | 405 | 405 s |
| `local-0263 → local-0264` | yes | 502 | 502 s |
| `local-0271 → local-0272` | yes | 554 | 554 s |
| `local-0278 → local-0279` | yes | 309 | 309 s |
| `local-0039 → local-0043` | **no** (3 events between) | 0 | 0 s |

The script's counter reports **4 agreeing and 0 disagreeing**; no case was found
where adjacency held and `gap_seconds` differed from the span. The fifth row is
listed for completeness: `local-0039 → local-0043` has three recorded events
between it (`local-0040/0041/0042`), all at the same timestamp 09:18:32Z, so its
`gap_seconds = 0` matches the 0 s span only trivially and it is counted in the
"not adjacent" bucket, not the agreeing one.

**Only these four fix-session pairs took their span from `gap_seconds`
directly**, which is what the query brief anticipated. For the remaining 18 pairs the dispatch
is not the immediately preceding recorded event, or `gap_seconds` is null, so
the span was taken from `timestamp_utc` on both sides. **No interval anywhere
depends on `gap_seconds` alone** — every span is derivable from the two
timestamps, and where `gap_seconds` was available it agreed.

---

## 4. Run boundaries — verified from the events, not taken on trust

All six boundaries were re-derived by matching `notes` against
`run start marker for run <stamp>` (3 hits) and `^run stop` (3 hits) inside the
recorded mobo-local set, and they reproduce the caller's values exactly:

| run stamp | start event | start | stop event | machine stop | span |
| --- | --- | --- | --- | --- | ---: |
| `20260820T085531Z` | `local-0006` | 2026-08-20T08:55:31Z | `local-0046` | 2026-08-20T09:24:57Z | 1766 s |
| `20260820T102917Z` | `local-0053` | 2026-08-20T10:29:17Z | `local-0104` | 2026-08-20T11:08:20Z | 2343 s |
| `20260820T112543Z` | `local-0110` | 2026-08-20T11:25:43Z | `local-0285` | 2026-08-20T13:49:30Z | 8627 s |

These are the **machine-log** stop times (recorded tier), as instructed. The
ledger-tier stops drift +194 s / +228 s / +5841 s later
(`preflight-calibration.md` §ii); using them instead would enlarge every
denominator and, on run 3, enlarge it by 68 %.

The full recorded mobo-local timestamp range is
`2026-08-20T08:55:31Z … 2026-08-20T13:49:30Z` — exactly run 1's start to run
3's stop, so no recorded event falls outside the three run spans.

---

## 5. Per-run interval detail

Intervals per run, after union (no two intervals overlapped in any run —
`merged` equals `intervals` for every run, so the loop dispatched at most one
worker at a time in this lane):

| run | intervals | covered | span | uncovered (A) | uncovered (B) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `20260820T085531Z` | 4 (A) / 5 (B) | 1019 s / 1401 s | 1766 s | 747 s (42.30 %) | 365 s (20.67 %) |
| `20260820T102917Z` | 4 | 1739 s | 2343 s | 604 s (25.78 %) | 604 s (25.78 %) |
| `20260820T112543Z` | 14 | 6955 s | 8627 s | 1672 s (19.38 %) | 1672 s (19.38 %) |

---

## 6. Query code

```python
#!/usr/bin/env python3
"""Q28 — worker-interval coverage of run wall clock, mobo local. Serves H036."""
import re
import sys
sys.path.insert(0, "/home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/analysis")
import harness

print(f"HARNESS_VERSION = {harness.HARNESS_VERSION}")

rows = harness.load()
print(f"loaded {len(rows)} records")

# --- filter to mobo / lane=local -------------------------------------------
mobo = [r for r in rows if r["repo"] == "mobo"]
harness.provenance(rows, mobo, "repo == mobo")
local = [r for r in mobo if r["lane"] == "local"]
harness.provenance(mobo, local, "lane == local (the only mobo lane with recorded tier)")
rec = harness.filter_tier(local, "recorded", "mobo local -> evidence_tier == recorded (Q28 scope)")
ts_ok = [r for r in rec if harness.ts(r) is not None]
harness.provenance(rec, ts_ok, "timestamp_utc parseable via harness.ts()")
ts_ok.sort(key=lambda r: (harness.ts(r), r["event_id"]))

# --- run boundaries, read off the events (not taken on trust) ---------------
starts = [r for r in ts_ok if re.search(r"run start marker for run (\S+)", r.get("notes") or "")]
stops = [r for r in ts_ok if re.match(r"run stop", (r.get("notes") or ""))]
harness.provenance(ts_ok, starts, "notes matches 'run start marker for run <stamp>'")
harness.provenance(ts_ok, stops, "notes matches '^run stop'")
print(f"\n=== RUN BOUNDARIES (verified from events) ===")
assert len(starts) == len(stops) == 3, (len(starts), len(stops))
RUNS = []
for s, e in zip(starts, stops):
    stamp = re.search(r"run start marker for run (\S+)", s["notes"]).group(1)
    t0, t1 = harness.ts(s), harness.ts(e)
    span = (t1 - t0).total_seconds()
    RUNS.append((stamp, t0, t1, span, s["event_id"], e["event_id"]))
    print(f"{stamp}  start={t0:%H:%M:%SZ}({s['event_id']})  stop={t1:%H:%M:%SZ}({e['event_id']})  span={span:.0f}s")

def run_of(t):
    for stamp, t0, t1, *_ in RUNS:
        if t0 <= t <= t1:
            return stamp
    return None

# --- worker id extraction ---------------------------------------------------
# The `worker_id` SCHEMA FIELD is null on all 616 mobo records (verified below).
# The id is carried in the notes text instead:
#   dispatch: "worker id=<X>"      result: "WORKER_RESULT id=<X>"
nonnull_wid = [r for r in mobo if r.get("worker_id") is not None]
print(f"\n=== worker_id SCHEMA FIELD on mobo: non-null on {len(nonnull_wid)} of {len(mobo)} records ===")
harness.provenance(mobo, nonnull_wid, "worker_id schema field non-null (mobo) -- EMPTY, id must come from notes")

D_RE = re.compile(r"\bworker id=(\S+)")
R_RE = re.compile(r"\bWORKER_RESULT id=(\S+)")

def wid(r):
    n = r.get("notes") or ""
    m = D_RE.search(n) if r["event_class"] == "worker_dispatched" else R_RE.search(n)
    return m.group(1) if m else None

disp = [r for r in ts_ok if r["event_class"] == "worker_dispatched"]
res = [r for r in ts_ok if r["event_class"] == "worker_result"]
harness.provenance(ts_ok, disp, "event_class == worker_dispatched")
harness.provenance(ts_ok, res, "event_class == worker_result")
print(f"\nrecorded dispatches={len(disp)}  recorded results={len(res)}")
d_wid = [r for r in disp if wid(r)]
r_wid = [r for r in res if wid(r)]
harness.provenance(disp, d_wid, "dispatch notes carries 'worker id=<X>'")
harness.provenance(res, r_wid, "result notes carries 'WORKER_RESULT id=<X>'")

# --- pairing ---------------------------------------------------------------
# Rule, applied in strict timestamp order over the recorded stream:
#  (1) a dispatch opens an OUTSTANDING slot;
#  (2) the next result at or after it closes the MOST RECENT still-open slot
#      (LIFO); if both sides carry a notes-id they must MATCH, otherwise the
#      pairing is by adjacency only and is flagged;
#  (3) a dispatch never closed by any later result inside the same run is
#      UNPAIRED.
# Rule (2)'s id check is what makes this more than adjacency: every id-bearing
# pair below matched on the id.
events = [r for r in ts_ok if r["event_class"] in ("worker_dispatched", "worker_result")]
open_slots, pairs, unpaired = [], [], []
for r in events:
    if r["event_class"] == "worker_dispatched":
        open_slots.append(r)
    else:
        if not open_slots:
            pairs.append((None, r, "ORPHAN_RESULT"))
            continue
        d = open_slots.pop()
        dw, rw = wid(d), wid(r)
        if dw and rw:
            how = "id-match" if dw == rw else f"ID-MISMATCH({dw}!={rw})"
        elif dw or rw:
            how = "adjacency (one side has no id)"
        else:
            how = "adjacency (neither side has an id; fix session)"
        pairs.append((d, r, how))
unpaired = list(open_slots)

print(f"\n=== PAIRING ({len(pairs)} pairs, {len(unpaired)} unpaired dispatches) ===")
for d, r, how in sorted(pairs, key=lambda p: harness.ts(p[1])):
    dt = (harness.ts(r) - harness.ts(d)).total_seconds() if d else None
    gs = r.get("gap_seconds")
    flag = "gap_seconds==span" if gs is not None and dt is not None and gs == dt else ""
    print(f"  {run_of(harness.ts(r))} {d['event_id'] if d else '----':<10} {harness.ts(d):%H:%M:%SZ} -> "
          f"{r['event_id']:<10} {harness.ts(r):%H:%M:%SZ}  dur={dt:>6.0f}s  gap_seconds={str(gs):<5} "
          f"[{how}] {flag}")
print("  UNPAIRED DISPATCHES:")
for d in unpaired:
    print(f"  {run_of(harness.ts(d))} {d['event_id']} {harness.ts(d):%H:%M:%SZ} id={wid(d)!r}")
n_disp = len(disp)
print(f"\ndispatches with NO result event: {len(unpaired)}/{n_disp} = {100*len(unpaired)/n_disp:.1f}%")
print(f"orphan results (result with no open dispatch): {sum(1 for p in pairs if p[0] is None)}")
id_matched = sum(1 for p in pairs if p[2] == "id-match")
print(f"pairs closed on a MATCHING notes id: {id_matched}/{len(pairs)}")
print(f"pairs closed by adjacency alone:    {len(pairs)-id_matched}/{len(pairs)}")

# gap_seconds cross-check: where the dispatch is the immediately preceding
# recorded event, gap_seconds should equal the dispatch->result span.
print("\n=== gap_seconds cross-check ===")
idx = {r["event_id"]: i for i, r in enumerate(ts_ok)}
agree = disagree = na = 0
for d, r, _ in pairs:
    if d is None:
        continue
    gs = r.get("gap_seconds")
    adjacent = idx[r["event_id"]] - idx[d["event_id"]] == 1
    span = (harness.ts(r) - harness.ts(d)).total_seconds()
    if not adjacent or gs is None:
        na += 1
    elif gs == span:
        agree += 1
    else:
        disagree += 1
        print(f"  DISAGREE {d['event_id']}->{r['event_id']} gap_seconds={gs} span={span:.0f}")
print(f"  dispatch immediately precedes result AND gap_seconds==span: {agree}")
print(f"  dispatch immediately precedes result BUT gap_seconds!=span: {disagree}")
print(f"  not adjacent or gap_seconds null (span taken from timestamps): {na}")

# --- interval union & uncovered clock, PER RUN ------------------------------
def uncovered(run, intervals):
    stamp, t0, t1, span, _, _ = run
    iv = sorted((max(a, t0), min(b, t1)) for a, b in intervals if b > t0 and a < t1)
    merged = []
    for a, b in iv:
        if merged and a <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], b))
        else:
            merged.append((a, b))
    covered = sum((b - a).total_seconds() for a, b in merged)
    return span, covered, span - covered, merged

def build(policy):
    per_run = {stamp: [] for stamp, *_ in RUNS}
    for d, r, _ in pairs:
        if d is None:
            continue
        s = run_of(harness.ts(d))
        if s:
            per_run[s].append((harness.ts(d), harness.ts(r)))
    if policy == "extend":
        for d in unpaired:
            s = run_of(harness.ts(d))
            if s:
                t1 = next(x[2] for x in RUNS if x[0] == s)
                per_run[s].append((harness.ts(d), t1))
    return per_run

for policy, label in [("drop", "A: unpaired dispatch contributes NO interval (conservative on coverage)"),
                      ("extend", "B: unpaired dispatch covers dispatch -> run stop (generous on coverage)")]:
    print(f"\n=== UNCOVERED CLOCK, PER RUN -- policy {label} ===")
    per_run = build(policy)
    for run in RUNS:
        stamp, t0, t1, span, _, _ = run
        n_iv = len(per_run[stamp])
        sp, cov, unc, merged = uncovered(run, per_run[stamp])
        print(f"  run {stamp}  span={sp:.0f}s  intervals={n_iv}  merged={len(merged)}  "
              f"covered={cov:.0f}s  UNCOVERED={unc:.0f}s  = {100*unc/sp:.2f}%")
    print("  (pooled, NOT the reported figure -- H036 requires per-run):")
    T = sum(r[3] for r in RUNS)
    U = sum(uncovered(r, per_run[r[0]])[2] for r in RUNS)
    print(f"    pooled span={T:.0f}s uncovered={U:.0f}s = {100*U/T:.2f}%")

# --- derived-tier dispatch check (what the recorded filter dropped) ---------
der = [r for r in local if r["evidence_tier"] == "derived" and r["event_class"] in ("worker_dispatched", "worker_result")]
print(f"\n=== derived-tier worker events dropped by the tier filter: {len(der)} ===")
rec_d_ts = {harness.ts(r) for r in disp}
novel = [r for r in der if not any(abs((harness.ts(r) - t).total_seconds()) <= 2 for t in rec_d_ts)]
print(f"  of those, NOT within 2s of a recorded dispatch (i.e. genuinely new): {len(novel)}")

print("\n=== PROVENANCE ===")
print(harness.dump_provenance())
```

---

## 7. Raw output, verbatim

```
HARNESS_VERSION = 1.0.1-frozen-20260826
loaded 1650 records

=== RUN BOUNDARIES (verified from events) ===
20260820T085531Z  start=08:55:31Z(local-0006)  stop=09:24:57Z(local-0046)  span=1766s
20260820T102917Z  start=10:29:17Z(local-0053)  stop=11:08:20Z(local-0104)  span=2343s
20260820T112543Z  start=11:25:43Z(local-0110)  stop=13:49:30Z(local-0285)  span=8627s

=== worker_id SCHEMA FIELD on mobo: non-null on 0 of 616 records ===

recorded dispatches=23  recorded results=22

=== PAIRING (22 pairs, 1 unpaired dispatches) ===
  20260820T085531Z local-0009 08:55:41Z -> local-0015 09:01:52Z  dur=   371s  gap_seconds=0     [id-match] 
  20260820T085531Z local-0019 09:03:58Z -> local-0023 09:07:47Z  dur=   229s  gap_seconds=None  [id-match] 
  20260820T085531Z local-0029 09:09:23Z -> local-0033 09:16:22Z  dur=   419s  gap_seconds=None  [id-match] 
  20260820T085531Z local-0039 09:18:32Z -> local-0043 09:18:32Z  dur=     0s  gap_seconds=0     [adjacency (one side has no id)] gap_seconds==span
  20260820T102917Z local-0057 10:29:28Z -> local-0062 10:37:23Z  dur=   475s  gap_seconds=0     [id-match] 
  20260820T102917Z local-0071 10:40:07Z -> local-0076 10:45:20Z  dur=   313s  gap_seconds=0     [id-match] 
  20260820T102917Z local-0085 10:48:05Z -> local-0089 10:59:01Z  dur=   656s  gap_seconds=None  [id-match] 
  20260820T102917Z local-0097 11:02:10Z -> local-0100 11:07:05Z  dur=   295s  gap_seconds=None  [id-match] 
  20260820T112543Z local-0114 11:25:53Z -> local-0119 11:36:01Z  dur=   608s  gap_seconds=0     [id-match] 
  20260820T112543Z local-0128 11:39:15Z -> local-0133 11:50:25Z  dur=   670s  gap_seconds=0     [id-match] 
  20260820T112543Z local-0142 11:53:09Z -> local-0147 12:04:14Z  dur=   665s  gap_seconds=0     [id-match] 
  20260820T112543Z local-0156 12:07:30Z -> local-0160 12:10:08Z  dur=   158s  gap_seconds=None  [id-match] 
  20260820T112543Z local-0168 12:11:44Z -> local-0172 12:20:48Z  dur=   544s  gap_seconds=None  [id-match] 
  20260820T112543Z local-0180 12:23:26Z -> local-0184 12:40:11Z  dur=  1005s  gap_seconds=None  [id-match] 
  20260820T112543Z local-0192 12:42:49Z -> local-0196 12:48:33Z  dur=   344s  gap_seconds=None  [id-match] 
  20260820T112543Z local-0204 12:50:10Z -> local-0209 12:53:21Z  dur=   191s  gap_seconds=0     [id-match] 
  20260820T112543Z local-0218 12:55:35Z -> local-0223 13:01:07Z  dur=   332s  gap_seconds=None  [id-match] 
  20260820T112543Z local-0238 13:05:52Z -> local-0243 13:17:00Z  dur=   668s  gap_seconds=0     [id-match] 
  20260820T112543Z local-0256 13:19:47Z -> local-0257 13:26:32Z  dur=   405s  gap_seconds=405   [adjacency (neither side has an id; fix session)] gap_seconds==span
  20260820T112543Z local-0263 13:26:35Z -> local-0264 13:34:57Z  dur=   502s  gap_seconds=502   [adjacency (neither side has an id; fix session)] gap_seconds==span
  20260820T112543Z local-0271 13:35:00Z -> local-0272 13:44:14Z  dur=   554s  gap_seconds=554   [adjacency (neither side has an id; fix session)] gap_seconds==span
  20260820T112543Z local-0278 13:44:17Z -> local-0279 13:49:26Z  dur=   309s  gap_seconds=309   [adjacency (neither side has an id; fix session)] gap_seconds==span
  UNPAIRED DISPATCHES:
  20260820T085531Z local-0045 09:18:35Z id='steward-od-6'

dispatches with NO result event: 1/23 = 4.3%
orphan results (result with no open dispatch): 0
pairs closed on a MATCHING notes id: 17/22
pairs closed by adjacency alone:    5/22

=== gap_seconds cross-check ===
  dispatch immediately precedes result AND gap_seconds==span: 4
  dispatch immediately precedes result BUT gap_seconds!=span: 0
  not adjacent or gap_seconds null (span taken from timestamps): 18

=== UNCOVERED CLOCK, PER RUN -- policy A: unpaired dispatch contributes NO interval (conservative on coverage) ===
  run 20260820T085531Z  span=1766s  intervals=4  merged=4  covered=1019s  UNCOVERED=747s  = 42.30%
  run 20260820T102917Z  span=2343s  intervals=4  merged=4  covered=1739s  UNCOVERED=604s  = 25.78%
  run 20260820T112543Z  span=8627s  intervals=14  merged=14  covered=6955s  UNCOVERED=1672s  = 19.38%
  (pooled, NOT the reported figure -- H036 requires per-run):
    pooled span=12736s uncovered=3023s = 23.74%

=== UNCOVERED CLOCK, PER RUN -- policy B: unpaired dispatch covers dispatch -> run stop (generous on coverage) ===
  run 20260820T085531Z  span=1766s  intervals=5  merged=5  covered=1401s  UNCOVERED=365s  = 20.67%
  run 20260820T102917Z  span=2343s  intervals=4  merged=4  covered=1739s  UNCOVERED=604s  = 25.78%
  run 20260820T112543Z  span=8627s  intervals=14  merged=14  covered=6955s  UNCOVERED=1672s  = 19.38%
  (pooled, NOT the reported figure -- H036 requires per-run):
    pooled span=12736s uncovered=2641s = 20.74%

=== derived-tier worker events dropped by the tier filter: 17 ===
  of those, NOT within 2s of a recorded dispatch (i.e. genuinely new): 0

=== PROVENANCE ===
provenance: in=1650 out=616 dropped=1034 (repo == mobo)
provenance: in=616 out=287 dropped=329 (lane == local (the only mobo lane with recorded tier))
provenance: in=287 out=200 dropped=87 (mobo local -> evidence_tier == recorded (Q28 scope))
provenance: in=200 out=200 dropped=0 (timestamp_utc parseable via harness.ts())
provenance: in=200 out=3 dropped=197 (notes matches 'run start marker for run <stamp>')
provenance: in=200 out=3 dropped=197 (notes matches '^run stop')
provenance: in=616 out=0 dropped=616 (worker_id schema field non-null (mobo) -- EMPTY, id must come from notes)
provenance: in=200 out=23 dropped=177 (event_class == worker_dispatched)
provenance: in=200 out=22 dropped=178 (event_class == worker_result)
provenance: in=23 out=19 dropped=4 (dispatch notes carries 'worker id=<X>')
provenance: in=22 out=17 dropped=5 (result notes carries 'WORKER_RESULT id=<X>')
```

---

## 8. Provenance

```
provenance: in=1650 out=616 dropped=1034 (repo == mobo)
provenance: in=616 out=287 dropped=329 (lane == local (the only mobo lane with recorded tier))
provenance: in=287 out=200 dropped=87 (mobo local -> evidence_tier == recorded (Q28 scope))
provenance: in=200 out=200 dropped=0 (timestamp_utc parseable via harness.ts())
provenance: in=200 out=3 dropped=197 (notes matches 'run start marker for run <stamp>')
provenance: in=200 out=3 dropped=197 (notes matches '^run stop')
provenance: in=616 out=0 dropped=616 (worker_id schema field non-null (mobo) -- EMPTY, id must come from notes)
provenance: in=200 out=23 dropped=177 (event_class == worker_dispatched)
provenance: in=200 out=22 dropped=178 (event_class == worker_result)
provenance: in=23 out=19 dropped=4 (dispatch notes carries 'worker id=<X>')
provenance: in=22 out=17 dropped=5 (result notes carries 'WORKER_RESULT id=<X>')
```

---

## 9. Data-limit notes — what dropped out, and surviving n

**Surviving n per run** (recorded mobo-local dispatch/result events):

| run | dispatches | results | pairs | unpaired dispatches |
| --- | ---: | ---: | ---: | ---: |
| `20260820T085531Z` | 5 | 4 | 4 | 1 |
| `20260820T102917Z` | 4 | 4 | 4 | 0 |
| `20260820T112543Z` | 14 | 14 | 14 | 0 |
| **total** | **23** | **22** | **22** | **1** |

Three runs is the entire population; there is no larger n available.

**What the filters dropped.**

1. `repo == mobo` dropped 1034 anvil records. anvil is the only repo with a
   populated `worker_id` field, but it has no recorded-tier `gap_seconds` and is
   outside Q28's lane scope.
2. `lane == local` dropped 329 mobo records (web, ledger-local, ledger-web,
   runner). Per the harness module doc, `local` is the only mobo lane with
   recorded events, so no other lane could contribute to a recorded-tier
   measurement.
3. `evidence_tier == recorded` dropped 87 derived mobo-local records. **17 of
   those were `worker_dispatched` rows** ("worker log, enumerated independently
   of the event walk"). The script checked whether excluding them lost any
   interval: **0 of the 17 lie more than 2 s from a recorded dispatch** — every
   one is a shadow of a dispatch already in the recorded set. The recorded-tier
   restriction therefore costs no interval here. The 6 recorded dispatches with
   no derived twin are `local-0039`, `local-0045` and the 4 fix sessions.
4. `timestamp_utc` dropped nothing: all 200 recorded mobo-local records parse.
   (The 48 % null-timestamp problem is an anvil problem and does not touch this
   query.)

**Limits the plan flagged, and how they bit.**

- *"Check-run timing would sharpen this."* Not available to this query. CI time
  is invisible here: a stretch of clock where the driver is waiting on a check
  run has no dispatch/result pair around it and is counted as **uncovered**.
  Every uncovered figure above therefore includes any CI wait. `pr_checks.jsonl`
  was not joined — Q28's computation line does not ask for it, and the plan
  states the estimate is coarse without it.
- *"Some WAIT intervals overlap CI, which the query cannot see today."* Stands
  as stated. Run 3's four fix sessions are `phase=WAIT` and **are** covered
  (1770 s of the 6955 s covered in run 3 comes from them); other WAIT stretches
  in run 3 are not.

**Limits found in the data by this query, beyond the plan's list.**

- **The named field is empty.** `worker_id` is null on 100 % of mobo records;
  the whole measurement rests on regex extraction from `notes`. If the `notes`
  text were re-worded the query would silently lose intervals. It currently
  parses ids on 19 of 23 dispatches and 17 of 22 results; the 4 + 5 without an
  id are the fix sessions and the one failed worker, and those were paired by
  adjacency instead.
- **One unpaired dispatch drives run 1 across the plan's threshold.**
  `local-0045` is 4.3 % of dispatches but 382 s of run 1's 1766 s span, i.e.
  21.6 percentage points of run 1's uncovered fraction. Runs 2 and 3 are
  policy-independent.
- **Interval endpoints are dispatch/result *log lines*, not worker process
  start/exit.** The `WORKER_RESULT` records carry the caveat "the line carries
  no timestamp of its own, so timestamp_utc is taken from the [surrounding log
  line]". Result timestamps are therefore log-write times; any lag between a
  worker exiting and its result line being written is counted as **covered**,
  which biases uncovered downward.
- **No overlap anywhere.** In all three runs the merged interval count equals
  the raw interval count, so no two workers were concurrently outstanding in
  this lane. Union vs. naive summation give identical numbers here.
- **Harness gap.** The harness has no interval/union or run-segmentation
  helper, and no accessor for `worker_id` / `notes`-embedded ids. Run
  segmentation, id extraction, pairing and the union were computed downstream of
  `harness.load()` in this script, per the contract's instruction not to patch
  the harness.
