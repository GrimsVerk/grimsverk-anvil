# Q20 — Repeat vs first-time steward dispatch time share, lane-scoped, all ids

**Query id:** Q20  **Serves:** H025 (AGENT-BASE H4, CONVERGENT/SHARP)
**Harness:** `harness.py` `HARNESS_VERSION = 1.0.1-frozen-20260826`
**Population:** `repo == "mobo"`, `evidence_tier == "recorded"`, `lane == "local"`.

Numbers and provenance only. No verdict is offered here; the ruling agent reads
the plan's own CONFIRMS/FALSIFIES conditions against the tables below.

---

## 0. What the plan asked for, and what the corpus can supply

Four of the plan's named fields do not behave on this population the way the
plan's wording assumes. All four are measured, not assumed, in the script below.

| plan wording | corpus state (measured) | consequence |
| --- | --- | --- |
| `worker_role` = steward | `worker_role` is **null on all 616 mobo records** (it is an anvil-only field; 39 `steward` values exist, all `repo=="anvil"`). Selector A returns **n = 0**. | The steward population had to come from `phase`/`actor_role`. |
| `ids_referenced`, grouped to find repeats | **0 of 11** steward dispatch rows carry any id. The recorded tier is id-blind by construction (preflight: 4 of 200 mobo-local recorded rows carry an id, and none of them is a steward dispatch). | The plan-literal repeat test (variant **R1**) can mark **0 repeats**, by absence of input, not by absence of repetition. Two labelled proxies (**R2**, **R3**) are reported alongside it. |
| `gap_seconds` (dispatch→result) | `gap_seconds` is an **inter-event delta**, not a dispatch→result duration: on all **163 / 163** non-null mobo-local recorded values it equals `ts(row) − ts(previous recorded mobo-local row)` (0 mismatches). On dispatch rows it is therefore ≈ 0 (sum over the 11 dispatch rows = **0 s**). | The plan-literal time split (**W3**) is 0 s on both arms. Wall clock is carried by **W2** = `ts(result) − ts(dispatch)` instead. |
| `file_class` = plan | `file_class` on mobo takes only `{documents, mixed, null}`. **0 records in the entire 1650-record corpus** have `file_class == "plan"`. | The literal "added zero plan-class files" test (**P1**) is trivially true for every dispatch, repeat or first. Two substantive proxies are reported: **P2** `event_class == "plan_written"`, **P3** an outcome path under `docs/plans/`. |

### The `gap_seconds` accounting hole (why W2, not W1/W3)

`gap_seconds` cannot carry a wall-clock accounting on this lane at all:

- 37 of 200 mobo-local recorded rows have `gap_seconds` null (16/31 `range`-precision rows, 21/169 `second`-precision rows).
- 4 of the 10 STEWARD `worker_result` rows are among the nulls — i.e. the chain breaks precisely at the row that would have absorbed a dispatch's elapsed time.
- Sum of all non-null `gap_seconds` on the lane = **2423 s**, against a first-row→last-row span of **17639 s** (`local-0006` .. `local-0285`). The nulls swallow 86% of the lane's wall clock.
- Sum by phase: `WAIT` 1864 s, `null-phase` 481 s, `STEWARD` **52 s**, `ORACLE` 26 s.

So `W1` (sum of `gap_seconds` over all 53 `phase=="STEWARD"` rows) = **52 s**, while
the same 11 dispatches span **5043 s** of measured dispatch→result time. Both are
reported; they are not the same quantity.

### Selector counts (both reported, as instructed)

| selector | definition | n |
| --- | --- | ---: |
| A | `worker_role == "steward"` | **0** |
| B | `phase == "STEWARD"` (any event class) | **53** |
| **B\*** | `phase == "STEWARD"` **and** `event_class == "worker_dispatched"` | **11** ← **PRIMARY** |
| C | `actor_role == "steward"` and `event_class == "worker_dispatched"` | **11** |

B\* and C are the identical event-id set (verified in code). B\* is the primary
dispatch population.

### Ordering and ties

Dispatches are ordered by `harness.ts(record)` with `event_id` as tie-break
(`local-NNNN` is zero-padded, so `event_id` order is source-line order).
**0 of 11** dispatch records lack `timestamp_utc`, and **0** timestamps are
shared by more than one dispatch record — the tie-break never fired.

### The three repeat variants

- **R1 — plan-literal.** Scoped ids from `harness.ids_for(dispatch_row)`. Input is empty on all 11 rows.
- **R2 — worker-id proxy.** The dispatch row's `notes` carry `worker id=steward-od-N`; that `OD-N` is scoped through `harness._scope("mobo","local",None,"OD-N")` to the same `mobo:local:OD-N` key shape `ids_for` would produce. Populated on **11/11**.
- **R3 — attributable-outcome ids.** `harness.ids_for` over the derived-tier `actor_role=="steward"` mobo-local rows falling in `[dispatch_ts, next_dispatch_ts)`. This reaches **outside the recorded tier** the plan named, and each such commit references 5–18 ids, so R3 marks repeats very liberally. Reported for completeness of the plan's "ANY id family" wording, not as the primary.

Repeat rule in all three: a dispatch is a repeat if **any** of its scoped ids was
already referenced by an **earlier** steward dispatch in the same lane, across all
rounds and all id families (`round` is null on every mobo-local recorded row, so
"across rounds" is vacuous here — the three runs of 2026-08-20 are pooled, which is
what "within the lane, across rounds" asks for).

---

## 0b. Headline numbers

Steward dispatch population **n = 11** (mobo, `lane=local`, `evidence_tier=recorded`,
`phase=STEWARD`, `event_class=worker_dispatched`). Total measured steward
dispatch→result wall clock **5043 s** over the 10 measurable episodes.

| | R1 plan-literal `ids_referenced` | R2 worker-id proxy | R3 attributable-outcome ids |
| --- | ---: | ---: | ---: |
| repeat dispatches | **0** / 11 | **3** / 11 | **8** / 11 |
| first-time dispatches | 11 | 8 | 3 |
| repeat time W2 (s) | 0 | **475** | 4814 |
| first-time time W2 (s) | 5043 | **4568** | 229 |
| **repeat share of steward wall clock** | **0.0 %** | **9.4 %** | **95.5 %** |
| first-time share | 100.0 % | 90.6 % | 4.5 % |
| repeat time W3 (plan-literal `sum(gap_seconds)` on dispatch rows, s) | 0 | 0 | 0 |
| first-time time W3 (s) | 0 | 0 | 0 |
| repeats plan-file-free, **P1** `file_class=="plan"` | n/a (0 repeats) | **3/3 = 100.0 %** | 8/8 = 100.0 % |
| repeats plan-file-free, **P2** `event_class=="plan_written"` | n/a | **2/3 = 66.7 %** | 1/8 = 12.5 % |
| repeats plan-file-free, **P3** path under `docs/plans/` | n/a | **2/3 = 66.7 %** | 1/8 = 12.5 % |
| firsts plan-file-free, P1 | 11/11 = 100.0 % | 8/8 = 100.0 % | 3/3 = 100.0 % |
| firsts plan-file-free, P2 | 4/11 = 36.4 % | **2/8 = 25.0 %** | 3/3 = 100.0 % |
| firsts plan-file-free, P3 | 4/11 = 36.4 % | **2/8 = 25.0 %** | 3/3 = 100.0 % |

`W1` — the plan's other candidate reading, `sum(gap_seconds)` over **all 53**
`phase=="STEWARD"` rows, not split by repeat status — is **52 s**.

The 11 dispatches, in timestamp order, with their worker id and R2 repeat mark:

| # | event_id | timestamp_utc | it | worker | R2 | dur (s) | result | plan file? | PR |
| ---: | --- | --- | ---: | --- | :-: | ---: | --- | --- | ---: |
| 1 | `local-0019` | 2026-08-20T09:03:58Z | 3 | steward-od-6 | F | 229 | `local-0023` | no (docs/BACKLOG.md only) | 102 |
| 2 | `local-0039` | 2026-08-20T09:18:32Z | 7 | steward-od-6 | **R** | 0 | `local-0043` | no (spawn failed, branch already existed) | — |
| 3 | `local-0045` | 2026-08-20T09:18:35Z | 8 | steward-od-6 | **R** | **NONE** | — | no (run stopped) | — |
| 4 | `local-0057` | 2026-08-20T10:29:28Z | 1 | steward-od-6 | **R** | 475 | `local-0062` | **yes** `docs/plans/oracle/caption-split-aliases.md` | 109 |
| 5 | `local-0085` | 2026-08-20T10:48:05Z | 5 | steward-od-7 | F | 656 | `local-0089` | **yes** `docs/plans/oracle/itx-chipset-variant.md` | 114 |
| 6 | `local-0114` | 2026-08-20T11:25:53Z | 1 | steward-od-8 | F | 608 | `local-0119` | **yes** `docs/plans/oracle/description-signal.md` | 121 |
| 7 | `local-0128` | 2026-08-20T11:39:15Z | 3 | steward-od-9 | F | 670 | `local-0133` | **yes** `docs/plans/oracle/refuse-on-missing-artifact.md` | 122 |
| 8 | `local-0142` | 2026-08-20T11:53:09Z | 5 | steward-od-10 | F | 665 | `local-0147` | **yes** `docs/plans/oracle/subcommand-flag-forwarding.md` | 123 |
| 9 | `local-0168` | 2026-08-20T12:11:44Z | 9 | steward-od-11 | F | 544 | `local-0172` | **yes** `docs/plans/oracle/tracked-alias-table.md` | 125 |
| 10 | `local-0180` | 2026-08-20T12:23:26Z | 11 | steward-od-13 | F | 1005 | `local-0184` | **yes** `docs/plans/oracle/capped-whole-transcript-path.md` | 126 |
| 11 | `local-0204` | 2026-08-20T12:50:10Z | 15 | steward-od-5 | F | 191 | `local-0209` | no (docs/BACKLOG.md only) | 129 |

Distinct worker ids over 11 dispatches: **8** (`OD-5,6,7,8,9,10,11,13`); `steward-od-6`
accounts for 4 of the 11 dispatches (rows 1–4), spread across two of the three runs.
`file_class` on every attributed outcome that has one is `documents`; none is `plan`.

---

## 1. Query code

```python
#!/usr/bin/env python3
"""Q20 — Repeat vs first-time steward dispatch time share, lane-scoped, all ids (H025).

Numbers + provenance only. No verdicts.
Run from postmortem/analysis/ (imports the frozen harness there).
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness  # noqa: E402

print(f"HARNESS_VERSION = {harness.HARNESS_VERSION}")
print(f"EVENTS_PATH     = {harness.EVENTS_PATH}")
print()

rows = harness.load()
print(f"loaded rows: {len(rows)}")

# ---------------------------------------------------------------- population
mobo = [r for r in rows if r["repo"] == "mobo"]
harness.provenance(rows, mobo, "repo == mobo")
rec = harness.filter_tier(mobo, "recorded", "mobo & evidence_tier == recorded")
local = [r for r in rec if r["lane"] == "local"]
harness.provenance(rec, local, "mobo recorded & lane == local (only mobo lane with recorded tier)")

# --- the plan's two candidate steward selectors, both counted -------------
by_worker_role = [r for r in local if r.get("worker_role") == "steward"]
harness.provenance(local, by_worker_role,
                   "selector A: worker_role == 'steward' (plan's stated Reads field)")
phase_steward = [r for r in local if r.get("phase") == "STEWARD"]
harness.provenance(local, phase_steward, "selector B: phase == 'STEWARD' (all event classes)")
dispatch = [r for r in phase_steward if r.get("event_class") == "worker_dispatched"]
harness.provenance(phase_steward, dispatch,
                   "selector B primary: phase == 'STEWARD' & event_class == 'worker_dispatched'")
by_actor_role = [r for r in local
                 if r.get("actor_role") == "steward" and r.get("event_class") == "worker_dispatched"]
harness.provenance(local, by_actor_role,
                   "selector C cross-check: actor_role == 'steward' & event_class == 'worker_dispatched'")

print(f"""
POPULATION
  mobo recorded lane=local                              n = {len(local)}
  selector A  worker_role == 'steward'                  n = {len(by_worker_role)}
  selector B  phase == 'STEWARD' (any class)            n = {len(phase_steward)}
  selector B* phase == 'STEWARD' & worker_dispatched    n = {len(dispatch)}   <-- PRIMARY
  selector C  actor_role == 'steward' & worker_dispatched n = {len(by_actor_role)}
  B* == C as event-id sets: {sorted(r['event_id'] for r in dispatch) == sorted(r['event_id'] for r in by_actor_role)}
  worker_role values present on ANY mobo record: {sorted({str(r.get('worker_role')) for r in mobo})}
""")

# ---------------------------------------------------------------- ordering
missing_ts = [r for r in dispatch if harness.ts(r) is None]
print(f"dispatch records lacking timestamp_utc: {len(missing_ts)}")
# tie-break: event_id (zero-padded 'local-NNNN' = source line order)
dispatch.sort(key=lambda r: (harness.ts(r), r["event_id"]))
ts_counts = {}
for r in dispatch:
    ts_counts[harness.ts(r)] = ts_counts.get(harness.ts(r), 0) + 1
print(f"dispatch timestamps shared by >1 dispatch record: "
      f"{sum(1 for v in ts_counts.values() if v > 1)}")

steward_all = sorted([r for r in phase_steward if harness.ts(r)],
                     key=lambda r: (harness.ts(r), r["event_id"]))

# ---------------------------------------------------------------- gap_seconds semantics probe
seq = sorted(local, key=lambda r: r["event_id"])
ok = bad = 0
for prev, cur in zip(seq, seq[1:]):
    g = cur.get("gap_seconds")
    if g is None:
        continue
    d = (harness.ts(cur) - harness.ts(prev)).total_seconds()
    ok, bad = (ok + 1, bad) if abs(d - g) < 0.5 else (ok, bad + 1)
print(f"\ngap_seconds SEMANTICS PROBE (mobo local recorded, event_id order):"
      f"\n  non-null gap_seconds equal to delta-from-previous-record: {ok} match, {bad} mismatch"
      f"\n  => gap_seconds is an INTER-EVENT delta, not the plan's stated 'dispatch->result'.")

# why the chain breaks: which rows carry a null gap_seconds?
prec_null = {}
prec_all = {}
for r in local:
    p = str(r.get("timestamp_precision"))
    prec_all[p] = prec_all.get(p, 0) + 1
    if r.get("gap_seconds") is None:
        prec_null[p] = prec_null.get(p, 0) + 1
print(f"  null gap_seconds by timestamp_precision (mobo local recorded): "
      f"{ {k: f'{prec_null.get(k,0)}/{v}' for k, v in sorted(prec_all.items())} }")
res_null = sum(1 for r in phase_steward
               if r.get("event_class") == "worker_result" and r.get("gap_seconds") is None)
res_tot = sum(1 for r in phase_steward if r.get("event_class") == "worker_result")
print(f"  STEWARD worker_result rows with null gap_seconds: {res_null}/{res_tot}")

# where the lane's gap_seconds mass actually lands, by phase
by_phase = {}
for r in local:
    g = r.get("gap_seconds")
    if g is not None:
        k = str(r.get("phase"))
        by_phase[k] = by_phase.get(k, 0) + g
print(f"  sum(gap_seconds) by phase over mobo local recorded: {dict(sorted(by_phase.items()))}")
print(f"  sum(gap_seconds) over ALL mobo local recorded rows: "
      f"{sum(r['gap_seconds'] for r in local if r.get('gap_seconds') is not None)} s")
first_ts, last_ts = harness.ts(seq[0]), harness.ts(seq[-1])
print(f"  lane span first->last recorded row: "
      f"{(last_ts - first_ts).total_seconds():.0f} s ({seq[0]['event_id']} .. {seq[-1]['event_id']})")

n_null_gap_local = sum(1 for r in local if r.get("gap_seconds") is None)
n_null_gap_steward = sum(1 for r in phase_steward if r.get("gap_seconds") is None)
n_null_gap_disp = sum(1 for r in dispatch if r.get("gap_seconds") is None)
print(f"  null gap_seconds: lane-local recorded {n_null_gap_local}/{len(local)}; "
      f"phase=STEWARD {n_null_gap_steward}/{len(phase_steward)}; "
      f"dispatch rows {n_null_gap_disp}/{len(dispatch)}")

W1 = sum(r["gap_seconds"] for r in phase_steward if r.get("gap_seconds") is not None)
W3 = sum(r["gap_seconds"] for r in dispatch if r.get("gap_seconds") is not None)
print(f"  W1 = sum(gap_seconds) over all phase==STEWARD rows          = {W1} s")
print(f"  W3 = sum(gap_seconds) over the dispatch rows themselves     = {W3} s")

# ---------------------------------------------------------------- id variants
WORKER_ID_RE = re.compile(r"id=(steward-od-(\d+))")


def worker_od(record):
    m = WORKER_ID_RE.search(record.get("notes") or "")
    return (m.group(1), f"OD-{m.group(2)}") if m else (None, None)


# variant R1 — plan-literal: harness.ids_for on the dispatch record
r1_ids = {r["event_id"]: harness.ids_for(r) for r in dispatch}
n_with_ids = sum(1 for v in r1_ids.values() if v)
print(f"\nR1 (plan-literal harness.ids_for on dispatch rows): "
      f"{n_with_ids}/{len(dispatch)} dispatches carry >=1 scoped id")

# variant R2 — worker-id proxy parsed from notes ('worker id=steward-od-N')
r2_ids = {}
for r in dispatch:
    wid, od = worker_od(r)
    r2_ids[r["event_id"]] = ([harness._scope("mobo", "local", None, od)] if od else [])
n_with_r2 = sum(1 for v in r2_ids.values() if v)
print(f"R2 (worker-id token 'id=steward-od-N' in notes -> scoped OD key): "
      f"{n_with_r2}/{len(dispatch)} dispatches carry >=1 scoped id")

# ---------------------------------------------------------------- dispatch -> result episodes
results = [r for r in phase_steward if r.get("event_class") == "worker_result"]
results.sort(key=lambda r: (harness.ts(r), r["event_id"]))
disp_ts = [harness.ts(r) for r in dispatch]

episodes = []
for i, d in enumerate(dispatch):
    t0 = harness.ts(d)
    t_next = disp_ts[i + 1] if i + 1 < len(dispatch) else None
    match = None
    for res in results:
        tr = harness.ts(res)
        if tr >= t0 and (t_next is None or tr < t_next):
            match = res
            break
    dur = (harness.ts(match) - t0).total_seconds() if match else None
    # attributed gap sum: gap_seconds of every recorded lane-local row strictly
    # after the dispatch and up to & including the result
    attr = None
    if match:
        attr = sum(r["gap_seconds"] for r in seq
                   if r["event_id"] > d["event_id"] and r["event_id"] <= match["event_id"]
                   and r.get("gap_seconds") is not None)
    episodes.append({"d": d, "result": match, "dur": dur, "attr_gap": attr,
                     "wid": worker_od(d)[0], "od": worker_od(d)[1]})

print(f"\nEPISODES: {len(episodes)} dispatches; "
      f"{sum(1 for e in episodes if e['result'] is None)} with NO matching worker_result "
      f"before the next dispatch")

# ---------------------------------------------------------------- attributable outcome
derived_local = [r for r in mobo
                 if r["lane"] == "local" and r["evidence_tier"] == "derived"
                 and r.get("actor_role") == "steward"]
harness.provenance(mobo, derived_local,
                   "attribution set: mobo lane=local, evidence_tier=derived, actor_role=steward")
derived_local.sort(key=lambda r: (harness.ts(r), r["event_id"]))
SLUG_RE = re.compile(r"docs[-/]oracle-plan-(od-\d+)--run-local")

for i, e in enumerate(episodes):
    t0 = harness.ts(e["d"])
    t_next = disp_ts[i + 1] if i + 1 < len(dispatch) else None
    out = [r for r in derived_local
           if harness.ts(r) >= t0 and (t_next is None or harness.ts(r) < t_next)]
    e["outcome"] = out
    e["fc"] = sorted({str(r.get("file_class")) for r in out})
    e["p1_file_class_plan"] = any(r.get("file_class") == "plan" for r in out)
    e["p2_plan_written"] = any(r.get("event_class") == "plan_written" for r in out)
    e["p3_docs_plans"] = any(p.startswith("docs/plans/")
                             for r in out for p in (r.get("files_touched") or []))
    slugs = set()
    for r in out:
        for txt in (r.get("notes") or "",) + tuple(r.get("files_touched") or []):
            for m in SLUG_RE.finditer(txt):
                slugs.add(m.group(1).upper())
    e["slugs"] = sorted(slugs)
    e["outcome_ids"] = sorted({k for r in out for k in harness.ids_for(r)})
    e["prs"] = sorted({r["pr_number"] for r in out if r.get("pr_number")})

print(f"file_class values seen across ALL mobo records: "
      f"{sorted({str(r.get('file_class')) for r in mobo})}")
print(f"records in the WHOLE corpus with file_class == 'plan': "
      f"{sum(1 for r in rows if r.get('file_class') == 'plan')}")

# ---------------------------------------------------------------- repeat marking
def mark_repeats(idmap):
    seen, flags = set(), {}
    for d in dispatch:
        ids = idmap[d["event_id"]]
        flags[d["event_id"]] = bool(ids) and any(i in seen for i in ids)
        seen.update(ids)
    return flags


r3_ids = {e["d"]["event_id"]: e["outcome_ids"] for e in episodes}
variants = {"R1 plan-literal ids_referenced": r1_ids,
            "R2 worker-id token proxy": r2_ids,
            "R3 attributable-outcome ids": r3_ids}

print("\n" + "=" * 78)
print("PER-DISPATCH TABLE (ordered by timestamp_utc, ties by event_id)")
print("=" * 78)
f1, f2, f3 = (mark_repeats(v) for v in variants.values())
hdr = ("#  event_id    timestamp_utc         it  worker      R1  R2  R3  "
       "dur_s  attr_gap  result       plan?  file_class    PRs")
print(hdr)
for n, e in enumerate(episodes, 1):
    d = e["d"]
    eid = d["event_id"]
    print(f"{n:<2} {eid:<11} {d['timestamp_utc']:<21} "
          f"{str(d.get('iteration')):<3} {str(e['wid'] or '-'):<11} "
          f"{'R' if f1[eid] else 'F':<3}{'R' if f2[eid] else 'F':<3}"
          f"{'R' if f3[eid] else 'F':<3} "
          f"{str(int(e['dur']) if e['dur'] is not None else 'NONE'):>6} "
          f"{str(e['attr_gap'] if e['attr_gap'] is not None else 'NONE'):>9} "
          f" {str(e['result']['event_id'] if e['result'] else '-'):<12} "
          f"{('P2' if e['p2_plan_written'] else '') + ('/P3' if e['p3_docs_plans'] else '') or 'no':<6} "
          f"{','.join(e['fc']) or '-':<13} {e['prs']}")
print("  R = repeat, F = first-time.  plan?: P2 = an attributed outcome event_class=='plan_written',")
print("  P3 = an attributed outcome files_touched path under docs/plans/.  P1 (file_class=='plan') is")
print("  False on every dispatch under every variant (see corpus count above).")

# ---------------------------------------------------------------- aggregates
def report(name, flags):
    reps = [e for e in episodes if flags[e["d"]["event_id"]]]
    firs = [e for e in episodes if not flags[e["d"]["event_id"]]]
    print("\n" + "-" * 78)
    print(f"VARIANT {name}")
    print("-" * 78)
    print(f"  dispatches: repeat = {len(reps)}, first-time = {len(firs)}, total = {len(episodes)}")

    for label, key in (("W2 dispatch->result duration (s)", "dur"),
                       ("W2g attributed sum(gap_seconds) (s)", "attr_gap")):
        rv = [e[key] for e in reps if e[key] is not None]
        fv = [e[key] for e in firs if e[key] is not None]
        rs, fs, tot = sum(rv), sum(fv), sum(rv) + sum(fv)
        print(f"  {label}:")
        print(f"    repeats    = {rs:>8} s over {len(rv)}/{len(reps)} measurable "
              f"({100*rs/tot if tot else 0:.1f}% of steward episode time)")
        print(f"    first-time = {fs:>8} s over {len(fv)}/{len(firs)} measurable "
              f"({100*fs/tot if tot else 0:.1f}%)")
        print(f"    total      = {tot:>8} s")
        print(f"    unmeasurable (no result event): "
              f"repeats {len(reps)-len(rv)}, firsts {len(firs)-len(fv)}")

    rg = sum(e["d"]["gap_seconds"] for e in reps if e["d"].get("gap_seconds") is not None)
    fg = sum(e["d"]["gap_seconds"] for e in firs if e["d"].get("gap_seconds") is not None)
    print(f"  W3 plan-literal sum(gap_seconds) ON the dispatch rows: "
          f"repeats {rg} s, firsts {fg} s, total {rg+fg} s")
    print(f"  W1 sum(gap_seconds) over ALL phase==STEWARD rows (not split): {W1} s")

    for pk, plabel in (("p1_file_class_plan", "P1 file_class=='plan'"),
                       ("p2_plan_written", "P2 event_class=='plan_written'"),
                       ("p3_docs_plans", "P3 path under docs/plans/")):
        rf = sum(1 for e in reps if not e[pk])
        ff = sum(1 for e in firs if not e[pk])
        print(f"  {plabel}: plan-file-FREE repeats {rf}/{len(reps)} "
              f"({100*rf/len(reps) if reps else float('nan'):.1f}%)"
              f" | plan-file-FREE firsts {ff}/{len(firs)} "
              f"({100*ff/len(firs) if firs else float('nan'):.1f}%)")


for name, idmap in variants.items():
    report(name, mark_repeats(idmap))

# ---------------------------------------------------------------- id inventory
print("\n" + "=" * 78)
print("ID INVENTORY PER VARIANT (scoped keys, in dispatch order)")
print("=" * 78)
for name, idmap in variants.items():
    print(f"\n{name}:")
    for e in episodes:
        v = idmap[e["d"]["event_id"]]
        print(f"  {e['d']['event_id']}: {v if v else '[] (no id)'}"
              + (f"   slugs={e['slugs']}" if name.startswith('R3') and e['slugs'] else ""))

print("\n" + "=" * 78)
print("PROVENANCE")
print("=" * 78)
print(harness.dump_provenance())
```

---

## 2. Raw output (verbatim)

```
HARNESS_VERSION = 1.0.1-frozen-20260826
EVENTS_PATH     = /home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/reconciled/events_unified.jsonl

loaded rows: 1650

POPULATION
  mobo recorded lane=local                              n = 200
  selector A  worker_role == 'steward'                  n = 0
  selector B  phase == 'STEWARD' (any class)            n = 53
  selector B* phase == 'STEWARD' & worker_dispatched    n = 11   <-- PRIMARY
  selector C  actor_role == 'steward' & worker_dispatched n = 11
  B* == C as event-id sets: True
  worker_role values present on ANY mobo record: ['None']

dispatch records lacking timestamp_utc: 0
dispatch timestamps shared by >1 dispatch record: 0

gap_seconds SEMANTICS PROBE (mobo local recorded, event_id order):
  non-null gap_seconds equal to delta-from-previous-record: 163 match, 0 mismatch
  => gap_seconds is an INTER-EVENT delta, not the plan's stated 'dispatch->result'.
  null gap_seconds by timestamp_precision (mobo local recorded): {'range': '16/31', 'second': '21/169'}
  STEWARD worker_result rows with null gap_seconds: 4/10
  sum(gap_seconds) by phase over mobo local recorded: {'None': 481, 'ORACLE': 26, 'STEWARD': 52, 'WAIT': 1864}
  sum(gap_seconds) over ALL mobo local recorded rows: 2423 s
  lane span first->last recorded row: 17639 s (local-0006 .. local-0285)
  null gap_seconds: lane-local recorded 37/200; phase=STEWARD 9/53; dispatch rows 0/11
  W1 = sum(gap_seconds) over all phase==STEWARD rows          = 52 s
  W3 = sum(gap_seconds) over the dispatch rows themselves     = 0 s

R1 (plan-literal harness.ids_for on dispatch rows): 0/11 dispatches carry >=1 scoped id
R2 (worker-id token 'id=steward-od-N' in notes -> scoped OD key): 11/11 dispatches carry >=1 scoped id

EPISODES: 11 dispatches; 1 with NO matching worker_result before the next dispatch
file_class values seen across ALL mobo records: ['None', 'documents', 'mixed']
records in the WHOLE corpus with file_class == 'plan': 0

==============================================================================
PER-DISPATCH TABLE (ordered by timestamp_utc, ties by event_id)
==============================================================================
#  event_id    timestamp_utc         it  worker      R1  R2  R3  dur_s  attr_gap  result       plan?  file_class    PRs
1  local-0019  2026-08-20T09:03:58Z  3   steward-od-6 F  F  F      229         0  local-0023   no     documents     [102]
2  local-0039  2026-08-20T09:18:32Z  7   steward-od-6 F  R  F        0         0  local-0043   no     -             []
3  local-0045  2026-08-20T09:18:35Z  8   steward-od-6 F  R  F     NONE      NONE  -            no     -             []
4  local-0057  2026-08-20T10:29:28Z  1   steward-od-6 F  R  R      475         0  local-0062   P2/P3  documents     [109]
5  local-0085  2026-08-20T10:48:05Z  5   steward-od-7 F  F  R      656         0  local-0089   P2/P3  documents     [114]
6  local-0114  2026-08-20T11:25:53Z  1   steward-od-8 F  F  R      608         0  local-0119   P2/P3  documents     [121]
7  local-0128  2026-08-20T11:39:15Z  3   steward-od-9 F  F  R      670         0  local-0133   P2/P3  documents     [122]
8  local-0142  2026-08-20T11:53:09Z  5   steward-od-10 F  F  R      665         0  local-0147   P2/P3  documents     [123]
9  local-0168  2026-08-20T12:11:44Z  9   steward-od-11 F  F  R      544         0  local-0172   P2/P3  documents     [125]
10 local-0180  2026-08-20T12:23:26Z  11  steward-od-13 F  F  R     1005         0  local-0184   P2/P3  documents     [126]
11 local-0204  2026-08-20T12:50:10Z  15  steward-od-5 F  F  R      191         0  local-0209   no     documents     [129]
  R = repeat, F = first-time.  plan?: P2 = an attributed outcome event_class=='plan_written',
  P3 = an attributed outcome files_touched path under docs/plans/.  P1 (file_class=='plan') is
  False on every dispatch under every variant (see corpus count above).

------------------------------------------------------------------------------
VARIANT R1 plan-literal ids_referenced
------------------------------------------------------------------------------
  dispatches: repeat = 0, first-time = 11, total = 11
  W2 dispatch->result duration (s):
    repeats    =        0 s over 0/0 measurable (0.0% of steward episode time)
    first-time =   5043.0 s over 10/11 measurable (100.0%)
    total      =   5043.0 s
    unmeasurable (no result event): repeats 0, firsts 1
  W2g attributed sum(gap_seconds) (s):
    repeats    =        0 s over 0/0 measurable (0.0% of steward episode time)
    first-time =        0 s over 10/11 measurable (0.0%)
    total      =        0 s
    unmeasurable (no result event): repeats 0, firsts 1
  W3 plan-literal sum(gap_seconds) ON the dispatch rows: repeats 0 s, firsts 0 s, total 0 s
  W1 sum(gap_seconds) over ALL phase==STEWARD rows (not split): 52 s
  P1 file_class=='plan': plan-file-FREE repeats 0/0 (nan%) | plan-file-FREE firsts 11/11 (100.0%)
  P2 event_class=='plan_written': plan-file-FREE repeats 0/0 (nan%) | plan-file-FREE firsts 4/11 (36.4%)
  P3 path under docs/plans/: plan-file-FREE repeats 0/0 (nan%) | plan-file-FREE firsts 4/11 (36.4%)

------------------------------------------------------------------------------
VARIANT R2 worker-id token proxy
------------------------------------------------------------------------------
  dispatches: repeat = 3, first-time = 8, total = 11
  W2 dispatch->result duration (s):
    repeats    =    475.0 s over 2/3 measurable (9.4% of steward episode time)
    first-time =   4568.0 s over 8/8 measurable (90.6%)
    total      =   5043.0 s
    unmeasurable (no result event): repeats 1, firsts 0
  W2g attributed sum(gap_seconds) (s):
    repeats    =        0 s over 2/3 measurable (0.0% of steward episode time)
    first-time =        0 s over 8/8 measurable (0.0%)
    total      =        0 s
    unmeasurable (no result event): repeats 1, firsts 0
  W3 plan-literal sum(gap_seconds) ON the dispatch rows: repeats 0 s, firsts 0 s, total 0 s
  W1 sum(gap_seconds) over ALL phase==STEWARD rows (not split): 52 s
  P1 file_class=='plan': plan-file-FREE repeats 3/3 (100.0%) | plan-file-FREE firsts 8/8 (100.0%)
  P2 event_class=='plan_written': plan-file-FREE repeats 2/3 (66.7%) | plan-file-FREE firsts 2/8 (25.0%)
  P3 path under docs/plans/: plan-file-FREE repeats 2/3 (66.7%) | plan-file-FREE firsts 2/8 (25.0%)

------------------------------------------------------------------------------
VARIANT R3 attributable-outcome ids
------------------------------------------------------------------------------
  dispatches: repeat = 8, first-time = 3, total = 11
  W2 dispatch->result duration (s):
    repeats    =   4814.0 s over 8/8 measurable (95.5% of steward episode time)
    first-time =    229.0 s over 2/3 measurable (4.5%)
    total      =   5043.0 s
    unmeasurable (no result event): repeats 0, firsts 1
  W2g attributed sum(gap_seconds) (s):
    repeats    =        0 s over 8/8 measurable (0.0% of steward episode time)
    first-time =        0 s over 2/3 measurable (0.0%)
    total      =        0 s
    unmeasurable (no result event): repeats 0, firsts 1
  W3 plan-literal sum(gap_seconds) ON the dispatch rows: repeats 0 s, firsts 0 s, total 0 s
  W1 sum(gap_seconds) over ALL phase==STEWARD rows (not split): 52 s
  P1 file_class=='plan': plan-file-FREE repeats 8/8 (100.0%) | plan-file-FREE firsts 3/3 (100.0%)
  P2 event_class=='plan_written': plan-file-FREE repeats 1/8 (12.5%) | plan-file-FREE firsts 3/3 (100.0%)
  P3 path under docs/plans/: plan-file-FREE repeats 1/8 (12.5%) | plan-file-FREE firsts 3/3 (100.0%)

==============================================================================
ID INVENTORY PER VARIANT (scoped keys, in dispatch order)
==============================================================================

R1 plan-literal ids_referenced:
  local-0019: [] (no id)
  local-0039: [] (no id)
  local-0045: [] (no id)
  local-0057: [] (no id)
  local-0085: [] (no id)
  local-0114: [] (no id)
  local-0128: [] (no id)
  local-0142: [] (no id)
  local-0168: [] (no id)
  local-0180: [] (no id)
  local-0204: [] (no id)

R2 worker-id token proxy:
  local-0019: ['mobo:local:OD-6']
  local-0039: ['mobo:local:OD-6']
  local-0045: ['mobo:local:OD-6']
  local-0057: ['mobo:local:OD-6']
  local-0085: ['mobo:local:OD-7']
  local-0114: ['mobo:local:OD-8']
  local-0128: ['mobo:local:OD-9']
  local-0142: ['mobo:local:OD-10']
  local-0168: ['mobo:local:OD-11']
  local-0180: ['mobo:local:OD-13']
  local-0204: ['mobo:local:OD-5']

R3 attributable-outcome ids:
  local-0019: ['mobo:local:BL-16', 'mobo:local:BL-8', 'mobo:local:OD-6', 'mobo:local:R1002', 'mobo:local:R5']   slugs=['OD-6']
  local-0039: [] (no id)
  local-0045: [] (no id)
  local-0057: ['mobo:local:BL-16', 'mobo:local:BL-17', 'mobo:local:BL-8', 'mobo:local:OD-11', 'mobo:local:OD-12', 'mobo:local:OD-15', 'mobo:local:OD-6', 'mobo:local:OD-7', 'mobo:local:OD-8', 'mobo:local:R1002', 'mobo:local:R1003', 'mobo:local:R1004', 'mobo:local:R1007', 'mobo:local:R1010', 'mobo:local:R22', 'mobo:local:R23', 'mobo:local:R3', 'mobo:local:R4']   slugs=['OD-6']
  local-0085: ['mobo:local:BL-18', 'mobo:local:BL-9', 'mobo:local:OD-11', 'mobo:local:OD-12', 'mobo:local:OD-16', 'mobo:local:OD-6', 'mobo:local:OD-7', 'mobo:local:OD-8', 'mobo:local:R1002', 'mobo:local:R1003', 'mobo:local:R1004', 'mobo:local:R1007', 'mobo:local:R17', 'mobo:local:R23', 'mobo:local:R4']   slugs=['OD-7']
  local-0114: ['mobo:local:BL-11', 'mobo:local:OD-10', 'mobo:local:OD-11', 'mobo:local:OD-12', 'mobo:local:OD-15', 'mobo:local:OD-8', 'mobo:local:R1', 'mobo:local:R1004', 'mobo:local:R1006', 'mobo:local:R1007', 'mobo:local:R14', 'mobo:local:R21', 'mobo:local:R23', 'mobo:local:R4', 'mobo:local:R5']   slugs=['OD-8']
  local-0128: ['mobo:local:BL-1', 'mobo:local:BL-7', 'mobo:local:OD-10', 'mobo:local:OD-11', 'mobo:local:OD-12', 'mobo:local:OD-9', 'mobo:local:R1005', 'mobo:local:R1006', 'mobo:local:R1007', 'mobo:local:R2', 'mobo:local:R24', 'mobo:local:R4', 'mobo:local:R7']   slugs=['OD-9']
  local-0142: ['mobo:local:BL-19', 'mobo:local:BL-5', 'mobo:local:OD-10', 'mobo:local:OD-11', 'mobo:local:OD-12', 'mobo:local:OD-9', 'mobo:local:R1005', 'mobo:local:R1006', 'mobo:local:R1007']   slugs=['OD-10']
  local-0168: ['mobo:local:BL-4', 'mobo:local:BL-5', 'mobo:local:BL-6', 'mobo:local:OD-10', 'mobo:local:OD-11', 'mobo:local:OD-12', 'mobo:local:R1006', 'mobo:local:R1007', 'mobo:local:R20', 'mobo:local:R21']   slugs=['OD-11']
  local-0180: ['mobo:local:BL-20', 'mobo:local:BL-21', 'mobo:local:OD-12', 'mobo:local:OD-13', 'mobo:local:OD-4', 'mobo:local:OD-5', 'mobo:local:OD-9', 'mobo:local:R1000', 'mobo:local:R1001', 'mobo:local:R1005', 'mobo:local:R1008', 'mobo:local:R17', 'mobo:local:R23', 'mobo:local:R28', 'mobo:local:R5', 'mobo:local:R6', 'mobo:local:V11']   slugs=['OD-13']
  local-0204: ['mobo:local:BL-20', 'mobo:local:BL-21', 'mobo:local:BL-22', 'mobo:local:OD-13', 'mobo:local:OD-19', 'mobo:local:OD-20', 'mobo:local:OD-5', 'mobo:local:R1001', 'mobo:local:R1008']   slugs=['OD-5']

==============================================================================
PROVENANCE
==============================================================================
provenance: in=1650 out=616 dropped=1034 (repo == mobo)
provenance: in=616 out=200 dropped=416 (mobo & evidence_tier == recorded)
provenance: in=200 out=200 dropped=0 (mobo recorded & lane == local (only mobo lane with recorded tier))
provenance: in=200 out=0 dropped=200 (selector A: worker_role == 'steward' (plan's stated Reads field))
provenance: in=200 out=53 dropped=147 (selector B: phase == 'STEWARD' (all event classes))
provenance: in=53 out=11 dropped=42 (selector B primary: phase == 'STEWARD' & event_class == 'worker_dispatched')
provenance: in=200 out=11 dropped=189 (selector C cross-check: actor_role == 'steward' & event_class == 'worker_dispatched')
provenance: in=616 out=27 dropped=589 (attribution set: mobo lane=local, evidence_tier=derived, actor_role=steward)
```

---

## 3. Provenance

```
provenance: in=1650 out=616 dropped=1034 (repo == mobo)
provenance: in=616 out=200 dropped=416 (mobo & evidence_tier == recorded)
provenance: in=200 out=200 dropped=0 (mobo recorded & lane == local (only mobo lane with recorded tier))
provenance: in=200 out=0 dropped=200 (selector A: worker_role == 'steward' (plan's stated Reads field))
provenance: in=200 out=53 dropped=147 (selector B: phase == 'STEWARD' (all event classes))
provenance: in=53 out=11 dropped=42 (selector B primary: phase == 'STEWARD' & event_class == 'worker_dispatched')
provenance: in=200 out=11 dropped=189 (selector C cross-check: actor_role == 'steward' & event_class == 'worker_dispatched')
provenance: in=616 out=27 dropped=589 (attribution set: mobo lane=local, evidence_tier=derived, actor_role=steward)
```

---

## 4. Data-limit notes — what dropped out, and surviving n

**Tier / lane filtering.** 1650 → 616 (`repo=="mobo"`, 1034 anvil dropped) → 200
(`evidence_tier=="recorded"`, 416 dropped) → 200 (`lane=="local"`; 0 dropped,
confirming the harness docstring that mobo-local is the only mobo lane with a
recorded tier). Steward dispatch population: **n = 11**.

**Surviving n per group.**

| variant | repeat dispatches | first-time dispatches | repeat episodes with a measurable duration | first-time episodes with a measurable duration |
| --- | ---: | ---: | ---: | ---: |
| R1 (plan-literal) | 0 | 11 | 0 / 0 | 10 / 11 |
| R2 (worker-id proxy) | 3 | 8 | 2 / 3 | 8 / 8 |
| R3 (outcome ids) | 8 | 3 | 8 / 8 | 2 / 3 |

**One episode is unmeasurable in every variant.** `local-0045` (dispatch of
`steward-od-6`, run `20260820T085531Z`, iteration 8, 09:18:35Z) has **no
`worker_result` row** before the next dispatch: the run stopped at 09:24:57Z
(`local-0046`, "run stop, exit code 0", the ledger's "then steward livelock").
Its duration is therefore excluded from every sum. Under R2 it is a **repeat**,
so R2's repeat time is a **lower bound**: the one dispatch the run died inside is
the one whose duration cannot be summed. Its unbounded upper bound to the run
stop is 382 s; that number is **not** added to any total above.

**`gap_seconds` null counts (provenance).** lane-local recorded 37/200 null;
`phase=="STEWARD"` 9/53 null; the 11 dispatch rows 0/11 null (but all 11 values
are 0 s, since a dispatch row is stamped at the same second as the loop-iteration
marker that precedes it). STEWARD `worker_result` rows: 4/10 null.

**Tier drift does not bite.** All quantities here come from `recorded`-tier rows
only; the +194 s / +228 s / +5841 s ledger-vs-machine drift documented in
`preflight-calibration.md` is a `ledger-local` (reconstructed) artefact and no
reconstructed row enters this query.

**The plan's "runnable in full" note is not borne out.** The plan states
"`gap_seconds` is populated exactly here". It is populated here and nowhere else,
but it does not measure what the plan says it measures (dispatch→result), and 86%
of the lane's wall clock falls in its nulls. The wall-clock arm of H025 is
answerable only through `ts(result) − ts(dispatch)` (W2), computed above.

**Where the harness could not express the question.** `harness.ids_for` returns
`[]` for every steward dispatch, so the repeat grouping the plan specifies has no
input on the named population. Per the contract, the gap is noted rather than
patched, and the two proxies (R2, R3) are computed downstream of `harness.load()`
in this file's own code, reusing `harness._scope` so the key shape stays identical
to `ids_for`'s.
