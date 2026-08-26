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
