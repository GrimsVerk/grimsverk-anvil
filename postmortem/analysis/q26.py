#!/usr/bin/env python3
"""Q26 - Repeat-OD rate within (lane, round) for STEWARD dispatches (H033).

Numbers + provenance only. No verdicts.

"round" for the mobo local lane = RUN WINDOW (derived). mobo records carry no
`round` field (anvil-only; null on all 616 mobo rows), so the mobo local lane's
three runs stand in for rounds. Boundaries from
postmortem/analysis/preflight-calibration.md "Measurement (ii)" (start = the
lane=local recorded run-start marker whose timestamp equals the run stamp;
stop = the lane=local recorded "run stop" marker):

    20260820T085531Z  08:55:31Z .. 09:24:57Z   (local-0006 .. local-0046)
    20260820T102917Z  10:29:17Z .. 11:08:20Z   (local-0053 .. local-0104)
    20260820T112543Z  11:25:43Z .. 13:49:30Z   (local-0110 .. local-0285)
"""
import sys, os, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness

print(f"HARNESS_VERSION = {harness.HARNESS_VERSION}")
print(f"EVENTS_PATH     = {harness.EVENTS_PATH}")
print()

OD_RE = re.compile(r"^OD-\d+$")          # plan: `OD-\d+` only
WORKER_OD_RE = re.compile(r"steward-od-(\d+)\b")   # annex only, see below

RUNS = [
    ("20260820T085531Z", "2026-08-20T08:55:31Z", "2026-08-20T09:24:57Z"),
    ("20260820T102917Z", "2026-08-20T10:29:17Z", "2026-08-20T11:08:20Z"),
    ("20260820T112543Z", "2026-08-20T11:25:43Z", "2026-08-20T13:49:30Z"),
]
RUN_WINDOWS = [(n, harness.to_utc(a), harness.to_utc(b)) for n, a, b in RUNS]


def run_of(rec):
    t = harness.ts(rec)
    if t is None:
        return None
    for name, a, b in RUN_WINDOWS:
        if a <= t <= b:
            return name
    return None


def od_ids(rec):
    """Bare OD-\\d+ ids on this record, via harness.ids_for_detailed only.

    Dedup within the record (an id named twice by one dispatch is one naming).
    Order preserved.
    """
    out = []
    for scoped, bare, fam, src in harness.ids_for_detailed(rec):
        if OD_RE.match(bare) and bare not in out:
            out.append(bare)
    return out


# ---------------------------------------------------------------- load
rows = harness.load()
harness.provenance(rows, rows, "harness.load() - full corpus, no filter")

steward = [r for r in rows if r.get("phase") == "STEWARD"]
harness.provenance(rows, steward, "phase == 'STEWARD'")


def sort_key(r):
    t = harness.ts(r)
    # stable: timestamp first (None last), then file order via event_id
    return (t is None, t or harness.to_utc("2026-01-01T00:00:00Z"), r["event_id"])


# ------------------------------------------------- core repeat computation
def analyse(dispatches, label, group_name):
    """dispatches: list of records already restricted to ONE group, sorted.

    Returns a dict of counts. A 'repeat' dispatch is one naming >=1 OD id that
    an EARLIER dispatch in the same group already named.
    """
    seen = set()
    n = len(dispatches)
    n_with_od = 0
    n_repeat = 0          # repeat among ALL dispatches
    gap_repeat = 0
    gap_first = 0
    gap_no_od = 0
    null_gap_repeat = 0
    null_gap_first = 0
    null_gap_no_od = 0
    id_occurrences = 0
    id_repeat_occurrences = 0
    for r in dispatches:
        ids = od_ids(r)
        g = r.get("gap_seconds")
        if ids:
            n_with_od += 1
            id_occurrences += len(ids)
            rep = [i for i in ids if i in seen]
            id_repeat_occurrences += len(rep)
            is_repeat = bool(rep)
            seen.update(ids)
        else:
            is_repeat = False
        if not ids:
            if g is None:
                null_gap_no_od += 1
            else:
                gap_no_od += g
        elif is_repeat:
            n_repeat += 1
            if g is None:
                null_gap_repeat += 1
            else:
                gap_repeat += g
        else:
            if g is None:
                null_gap_first += 1
            else:
                gap_first += g
    gap_total = gap_repeat + gap_first + gap_no_od
    gap_od_total = gap_repeat + gap_first
    return dict(
        label=label, group=group_name, n=n, n_with_od=n_with_od,
        n_repeat=n_repeat,
        rate_all=(n_repeat / n if n else None),
        rate_od=(n_repeat / n_with_od if n_with_od else None),
        id_occurrences=id_occurrences, id_repeat_occurrences=id_repeat_occurrences,
        id_repeat_rate=(id_repeat_occurrences / id_occurrences if id_occurrences else None),
        gap_repeat=gap_repeat, gap_first=gap_first, gap_no_od=gap_no_od,
        gap_total=gap_total, gap_od_total=gap_od_total,
        share_all=(gap_repeat / gap_total if gap_total else None),
        share_od=(gap_repeat / gap_od_total if gap_od_total else None),
        null_gap_repeat=null_gap_repeat, null_gap_first=null_gap_first,
        null_gap_no_od=null_gap_no_od,
        null_gap_total=null_gap_repeat + null_gap_first + null_gap_no_od,
    )


def fmt(d):
    def pct(x):
        return "n/a" if x is None else f"{100*x:.1f}%"
    print(f"  [{d['label']}] {d['group']}")
    print(f"      dispatches n={d['n']}  naming>=1 OD={d['n_with_od']}  repeat dispatches={d['n_repeat']}")
    print(f"      repeat rate / all dispatches = {pct(d['rate_all'])}   "
          f"/ OD-naming dispatches = {pct(d['rate_od'])}")
    print(f"      OD id namings={d['id_occurrences']} of which repeat namings="
          f"{d['id_repeat_occurrences']} ({pct(d['id_repeat_rate'])})")
    print(f"      gap_seconds  repeat={d['gap_repeat']}  first={d['gap_first']}  "
          f"no-OD={d['gap_no_od']}  total={d['gap_total']}")
    print(f"      repeat wall-clock share / all-STEWARD gap = {pct(d['share_all'])}   "
          f"/ OD-naming gap only = {pct(d['share_od'])}")
    print(f"      null gap_seconds: repeat={d['null_gap_repeat']} first={d['null_gap_first']} "
          f"no-OD={d['null_gap_no_od']} total={d['null_gap_total']} of n={d['n']}")


def pooled(dicts, label, group_name):
    """Pool per-group results (repeat detection stays WITHIN each group)."""
    out = dict(label=label, group=group_name)
    for k in ("n", "n_with_od", "n_repeat", "id_occurrences", "id_repeat_occurrences",
              "gap_repeat", "gap_first", "gap_no_od", "gap_total", "gap_od_total",
              "null_gap_repeat", "null_gap_first", "null_gap_no_od", "null_gap_total"):
        out[k] = sum(d[k] for d in dicts)
    out["rate_all"] = out["n_repeat"] / out["n"] if out["n"] else None
    out["rate_od"] = out["n_repeat"] / out["n_with_od"] if out["n_with_od"] else None
    out["id_repeat_rate"] = (out["id_repeat_occurrences"] / out["id_occurrences"]
                             if out["id_occurrences"] else None)
    out["share_all"] = out["gap_repeat"] / out["gap_total"] if out["gap_total"] else None
    out["share_od"] = out["gap_repeat"] / out["gap_od_total"] if out["gap_od_total"] else None
    return out


# =========================================================== PART 1: mobo local
print("=" * 78)
print("PART 1 - mobo lane=local, 'round' = RUN WINDOW (derived; see docstring)")
print("=" * 78)

mobo_local = sorted([r for r in steward if r["repo"] == "mobo" and r["lane"] == "local"],
                    key=sort_key)
harness.provenance(steward, mobo_local, "repo=='mobo' and lane=='local' (of STEWARD rows)")

by_run = collections.OrderedDict((n, []) for n, _, _ in RUNS)
outside = []
for r in mobo_local:
    k = run_of(r)
    (by_run[k] if k else outside).append(r)
print(f"run-window partition of the {len(mobo_local)} mobo-local STEWARD events:")
for n in by_run:
    print(f"  {n}: {len(by_run[n])}")
print(f"  OUTSIDE all three windows: {len(outside)}  "
      f"-> {[r['event_id'] for r in outside]}")
harness.provenance(mobo_local, sum(len(v) for v in by_run.values()),
                   "mobo-local STEWARD partitioned into the 3 run windows; "
                   "events outside all windows would be dropped")
print()

print("-- Definition A (plan-literal): dispatch = every phase==STEWARD record --")
A = []
for n in by_run:
    d = analyse(by_run[n], "A", f"mobo/local/run {n}")
    A.append(d); fmt(d)
fmt(pooled(A, "A", "mobo/local POOLED over 3 runs"))
print()

print("-- Definition B: dispatch = phase==STEWARD AND event_class=='worker_dispatched' --")
B = []
nb_in = sum(len(v) for v in by_run.values())
nb_out = 0
for n in by_run:
    sub = [r for r in by_run[n] if r.get("event_class") == "worker_dispatched"]
    nb_out += len(sub)
    d = analyse(sub, "B", f"mobo/local/run {n}")
    B.append(d); fmt(d)
harness.provenance(nb_in, nb_out, "Definition B: event_class=='worker_dispatched' "
                                  "within mobo-local STEWARD run windows")
fmt(pooled(B, "B", "mobo/local POOLED over 3 runs"))
print()

# ------------------------------------------------------- annex: notes-derived
print("-- ANNEX C (HARNESS GAP - NOT ids_referenced) --")
print("   ids_referenced is EMPTY on all 53 mobo-local STEWARD rows, so Definitions")
print("   A and B have a zero OD denominator there. The only OD signal on those rows")
print("   is the worker id 'steward-od-N' in `notes`, which harness.ids_for*() cannot")
print("   reach (it is not in ids_referenced). Per the worker contract this is")
print("   computed downstream of harness.load() in worker code and flagged, not")
print("   patched into the harness. It is a SEPARATE measurement, not the plan's.")


def annex_ids(rec):
    notes = rec.get("notes") or ""
    out = []
    for m in WORKER_OD_RE.finditer(notes):
        v = f"OD-{m.group(1)}"
        if v not in out:
            out.append(v)
    return out


def analyse_annex(dispatches, label, group_name):
    seen = set(); n = len(dispatches)
    n_with = n_rep = 0
    gr = gf = gn = 0; nr = nf = nn = 0
    occ = repocc = 0
    for r in dispatches:
        ids = annex_ids(r); g = r.get("gap_seconds")
        if ids:
            n_with += 1; occ += len(ids)
            rep = [i for i in ids if i in seen]; repocc += len(rep)
            is_rep = bool(rep); seen.update(ids)
        else:
            is_rep = False
        if not ids:
            (nn.__class__,)  # noop
            if g is None: nn += 1
            else: gn += g
        elif is_rep:
            n_rep += 1
            if g is None: nr += 1
            else: gr += g
        else:
            if g is None: nf += 1
            else: gf += g
    tot = gr + gf + gn; odtot = gr + gf
    return dict(label=label, group=group_name, n=n, n_with_od=n_with, n_repeat=n_rep,
                rate_all=(n_rep / n if n else None),
                rate_od=(n_rep / n_with if n_with else None),
                id_occurrences=occ, id_repeat_occurrences=repocc,
                id_repeat_rate=(repocc / occ if occ else None),
                gap_repeat=gr, gap_first=gf, gap_no_od=gn, gap_total=tot,
                gap_od_total=odtot,
                share_all=(gr / tot if tot else None),
                share_od=(gr / odtot if odtot else None),
                null_gap_repeat=nr, null_gap_first=nf, null_gap_no_od=nn,
                null_gap_total=nr + nf + nn)


for defname, pick in (("C-A (all STEWARD rows)", lambda r: True),
                      ("C-B (worker_dispatched only)",
                       lambda r: r.get("event_class") == "worker_dispatched")):
    print(f"\n   ~~ Annex {defname} ~~")
    acc = []
    for n in by_run:
        sub = [r for r in by_run[n] if pick(r)]
        d = analyse_annex(sub, "C", f"mobo/local/run {n}")
        acc.append(d); fmt(d)
    fmt(pooled(acc, "C", "mobo/local POOLED over 3 runs"))

print("\n   annex OD ids named per run (order of first appearance):")
for n in by_run:
    seq = []
    for r in by_run[n]:
        for i in annex_ids(r):
            seq.append((r["event_id"], r["timestamp_utc"], i))
    print(f"    {n}: {seq}")

# ------------------------------------------------- annex D: timestamp wall clock
print()
print("-- ANNEX D (SUPPLEMENT to the wall-clock half; NOT gap_seconds) --")
print("   gap_seconds is the gap to the PREVIOUS mobo/local record, and it is null")
print("   on exactly the rows that follow a long wait (timestamp_precision=='range').")
print("   Verified below: gap==delta-to-previous agree=44 disagree=0 null=9. Summing")
print("   it over STEWARD rows therefore totals only 52 s over a multi-hour phase.")
print("   Annex D instead attributes to each STEWARD row the elapsed seconds to the")
print("   NEXT mobo/local record in file order (recorded timestamps, all non-null on")
print("   this lane) - a wall-clock surrogate the plan does not name. Repeat/first")
print("   classification uses the ANNEX C notes-derived OD ids.")

ml_all_seq = [r for r in rows if r["repo"] == "mobo" and r["lane"] == "local"]
ml_index = {r["event_id"]: i for i, r in enumerate(ml_all_seq)}


def elapsed_to_next(rec):
    i = ml_index[rec["event_id"]]
    if i + 1 >= len(ml_all_seq):
        return None
    a, b = harness.ts(rec), harness.ts(ml_all_seq[i + 1])
    return None if (a is None or b is None) else (b - a).total_seconds()


accD = []
for n in by_run:
    seen = set(); rep_s = first_s = nood_s = 0.0
    n_rep = n_first = n_nood = 0; unattrib = 0
    for r in by_run[n]:
        ids = annex_ids(r); e = elapsed_to_next(r)
        if e is None:
            unattrib += 1; continue
        if not ids:
            nood_s += e; n_nood += 1
        elif any(i in seen for i in ids):
            rep_s += e; n_rep += 1; seen.update(ids)
        else:
            first_s += e; n_first += 1; seen.update(ids)
    tot = rep_s + first_s + nood_s
    odtot = rep_s + first_s
    accD.append((n, n_rep, n_first, n_nood, rep_s, first_s, nood_s, tot, odtot, unattrib))
    print(f"  [D] mobo/local/run {n}")
    print(f"      rows repeat={n_rep} first={n_first} no-OD={n_nood} unattributable={unattrib}")
    print(f"      elapsed-to-next seconds: repeat={rep_s:.0f} first={first_s:.0f} "
          f"no-OD={nood_s:.0f} total={tot:.0f}")
    print(f"      repeat wall-clock share / all-STEWARD = "
          f"{(100*rep_s/tot if tot else float('nan')):.1f}%   / OD-naming rows only = "
          f"{(100*rep_s/odtot if odtot else float('nan')):.1f}%")
T = [sum(x[i] for x in accD) for i in range(1, 10)]
print("  [D] mobo/local POOLED over 3 runs")
print(f"      rows repeat={T[0]} first={T[1]} no-OD={T[2]} unattributable={T[8]}")
print(f"      elapsed-to-next seconds: repeat={T[3]:.0f} first={T[4]:.0f} "
      f"no-OD={T[5]:.0f} total={T[6]:.0f}")
print(f"      repeat wall-clock share / all-STEWARD = {100*T[3]/T[6]:.1f}%   "
      f"/ OD-naming rows only = {100*T[3]/T[7]:.1f}%")
print("\n   Annex D is concentration-sensitive. Every STEWARD row's elapsed-to-next,")
print("   descending (event_id, ts, class[repeat/first/no-OD], seconds, next row):")
_dump = []
for n in by_run:
    seen = set()
    for r in by_run[n]:
        ids = annex_ids(r); e = elapsed_to_next(r)
        if not ids:
            cls = "no-OD"
        elif any(i in seen for i in ids):
            cls = "repeat"; seen.update(ids)
        else:
            cls = "first"; seen.update(ids)
        nxt = ml_all_seq[ml_index[r["event_id"]] + 1]["event_id"]
        _dump.append((e if e is not None else -1, r["event_id"], r["timestamp_utc"],
                      n, cls, nxt))
for e, eid, t, n, cls, nxt in sorted(_dump, reverse=True)[:12]:
    print(f"     {eid:12} {t} run={n} {cls:6} {e:7.0f}s -> {nxt}")
print(f"     ... {len(_dump)-12} further rows, all <= "
      f"{sorted(_dump, reverse=True)[12][0]:.0f}s")

# =========================================================== PART 2: other lanes
print()
print("=" * 78)
print("PART 2 - all other (repo, lane, round) groups - REPEAT RATE ONLY")
print("         (gap_seconds is null on every one of these rows by corpus rule)")
print("=" * 78)

others = [r for r in steward if not (r["repo"] == "mobo" and r["lane"] == "local")]
harness.provenance(steward, others, "complement: STEWARD rows outside mobo/local")

groups = collections.OrderedDict()
for r in others:
    key = (r["repo"], r["lane"], str(r.get("round")))
    groups.setdefault(key, []).append(r)

for defname, pick in (("A (all STEWARD rows)", lambda r: True),
                      ("B (worker_dispatched only)",
                       lambda r: r.get("event_class") == "worker_dispatched")):
    print(f"\n-- Definition {defname} --")
    for key in sorted(groups, key=lambda k: (k[0], k[1], k[2])):
        sub = sorted([r for r in groups[key] if pick(r)], key=sort_key)
        if not sub:
            print(f"  [{defname[0]}] {key[0]}/{key[1]}/round={key[2]}: 0 dispatches")
            continue
        d = analyse(sub, defname[0], f"{key[0]}/{key[1]}/round={key[2]}")
        fmt(d)

print()
print("NOTE on anvil round aliasing: harness canonicalises round 'final' -> '3.6'")
print("for ID SCOPING (key_for/_scope), per anvil coverage.md sec 1. The GROUPING")
print("above uses the raw `round` field, so 'final' and '3.6' appear as separate")
print("groups. Both variants are reported below for the anvil lanes.")

print()
print("-- Definition A, anvil with round 'final' MERGED into 3.6 (harness alias) --")
merged = collections.OrderedDict()
for r in others:
    if r["repo"] != "anvil":
        continue
    rnd = "3.6" if r.get("round") == "final" else str(r.get("round"))
    merged.setdefault((r["repo"], r["lane"], rnd), []).append(r)
for key in sorted(merged):
    d = analyse(sorted(merged[key], key=sort_key), "A",
                f"{key[0]}/{key[1]}/round={key[2]} (final merged)")
    fmt(d)

# =========================================================== field-state audit
print()
print("=" * 78)
print("FIELD-STATE AUDIT over the 113 STEWARD rows")
print("=" * 78)
c = collections.Counter()
for r in steward:
    k = (r["repo"], r["lane"], str(r.get("round")))
    c[(k, "n")] += 1
    if od_ids(r):
        c[(k, "has_OD_in_ids_referenced")] += 1
    if harness.ids_for_detailed(r):
        c[(k, "has_any_id")] += 1
    if r.get("gap_seconds") is None:
        c[(k, "gap_null")] += 1
    if harness.ts(r) is None:
        c[(k, "ts_null")] += 1
keys = sorted({k for k, _ in c})
print(f"{'repo/lane/round':38} {'n':>4} {'anyID':>6} {'OD':>4} {'gapNull':>8} {'tsNull':>7}")
for k in keys:
    print(f"{k[0]+'/'+k[1]+'/'+k[2]:38} {c[(k,'n')]:>4} {c[(k,'has_any_id')]:>6} "
          f"{c[(k,'has_OD_in_ids_referenced')]:>4} {c[(k,'gap_null')]:>8} {c[(k,'ts_null')]:>7}")

print()
print("gap_seconds sanity on mobo/local STEWARD (value vs delta to previous"
      " mobo/local record in file order):")
ml_all = [r for r in rows if r["repo"] == "mobo" and r["lane"] == "local"]
prev = None
agree = disagree = nulls = 0
for r in ml_all:
    if r.get("phase") == "STEWARD":
        g = r.get("gap_seconds")
        if g is None:
            nulls += 1
        elif prev is not None and harness.ts(prev) and harness.ts(r):
            delta = (harness.ts(r) - harness.ts(prev)).total_seconds()
            if abs(delta - g) < 0.5:
                agree += 1
            else:
                disagree += 1
    prev = r
print(f"  gap==delta-to-previous-mobo-local-record: agree={agree} disagree={disagree} null={nulls}")

print()
print("=" * 78)
print("PROVENANCE")
print("=" * 78)
print(harness.dump_provenance())
