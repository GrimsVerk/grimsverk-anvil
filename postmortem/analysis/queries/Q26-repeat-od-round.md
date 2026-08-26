# Q26 — Repeat-OD rate within (lane, round) for STEWARD dispatches

**Query id:** Q26 · **Serves:** H033
**Harness:** `harness.py` `HARNESS_VERSION = 1.0.1-frozen-20260826`
**Corpus:** `postmortem/reconciled/events_unified.jsonl`, 1650 records, branch `postmortem_anvil`
**Script:** `postmortem/analysis/q26.py` (run with `python3 q26.py` from `postmortem/analysis/`)

Numbers and provenance only. No verdicts, no ruling.

---

## 0. Definitions actually used, and why there is more than one

### 0a. "round" for the mobo local lane = RUN WINDOW (derived)

mobo records carry **no `round` field** — `round` is an anvil-only field and is
`null` on all 616 mobo rows (verified: all 78 mobo STEWARD rows have
`round is None`). The mobo local lane's stand-in for a round is its **three
runs**. Boundaries are taken from
`postmortem/analysis/preflight-calibration.md` § "Measurement (ii)" — start =
the `lane=local`, tier `recorded` run-start marker whose `timestamp_utc` equals
the run stamp; stop = the `lane=local`, tier `recorded` "run stop" marker:

| run stamp | start | stop | start event | stop event |
| --- | --- | --- | --- | --- |
| `20260820T085531Z` | 2026-08-20T08:55:31Z | 2026-08-20T09:24:57Z | `local-0006` | `local-0046` |
| `20260820T102917Z` | 2026-08-20T10:29:17Z | 2026-08-20T11:08:20Z | `local-0053` | `local-0104` |
| `20260820T112543Z` | 2026-08-20T11:25:43Z | 2026-08-20T13:49:30Z | `local-0110` | `local-0285` |

Events are assigned to a run by `start <= timestamp_utc <= stop` (inclusive both
ends). **All 53 mobo-local STEWARD events fall inside one of the three windows;
0 fall outside**, so no events were dropped and no disposal rule for
out-of-window events was needed. This partition is a **derived** construct of
this query, not a field in the corpus.

The three run windows do **not** apply to any other lane. `mobo/web`,
`mobo/ledger-local` and both anvil lanes are reported on their own
`(repo, lane, round)` key (`round` being `None` for all mobo lanes).

### 0b. Three dispatch definitions are reported

The plan's **Reads** line names `phase`, `lane`, `round`, `ids_referenced`,
`gap_seconds` — it does not name `event_class`. Its **computation** line says
"dispatches". Those two readings differ, so both are computed:

* **Definition A (plan-literal)** — a dispatch is *every* record with
  `phase == "STEWARD"`.
* **Definition B (narrow)** — a dispatch is a `phase == "STEWARD"` record with
  `event_class == "worker_dispatched"`.

A **repeat** is a dispatch naming ≥1 `OD-\d+` id that an *earlier* dispatch in
the *same group* already named. Ids are read **only** through
`harness.ids_for_detailed()` and filtered to bare ids matching `^OD-\d+$`
(the plan's `OD-\d+` restriction); ids are de-duplicated within a record.
Ordering is by `timestamp_utc` (nulls last), tie-broken by `event_id`.

### 0c. The finding that forces an annex

**`ids_referenced` is empty on all 53 mobo-local STEWARD records.** Not just
"no OD ids" — *no ids of any family*. This is consistent with the preflight
(`mobo/local/recorded`: 196 of 200 rows empty). Under Definitions A and B the
mobo-local OD denominator is therefore **0**, and both the repeat-rate half and
the wall-clock half of H033's mobo-local claim are **undefined on the field the
plan names**.

The only OD signal on those rows is the worker id `steward-od-N` inside `notes`
(e.g. `worker id=steward-od-6`). `harness.ids_for*()` cannot reach it — it is
not in `ids_referenced`. Per the worker contract ("If the harness cannot express
something you need, do NOT patch it — note the gap in your output file, and
compute downstream of `harness.load()` in your own code"), this is computed in
worker code, flagged, and reported as **ANNEX C**, a *separate* measurement over
a *different field*. It is not the plan's measurement and is labelled as such
throughout.

### 0d. What `gap_seconds` actually is

Empirically verified in the script: on the mobo local lane `gap_seconds` equals
the elapsed seconds to the **previous** `mobo/local` record in file order —
**agree = 44, disagree = 0, null = 9** over the 53 STEWARD rows. It is null
exactly where the corpus rule bites (`extracted/mobo/README.md` line 112: null
unless both sides are `recorded`; in practice the nulls here sit on rows with
`timestamp_precision == "range"`, i.e. the rows that follow the long waits).

Consequence: summing `gap_seconds` over the 53 mobo-local STEWARD rows totals
**52 seconds** across a phase spanning hours, and **every** one of those 52
seconds sits on rows that name no OD id at all (loop-iteration markers and
budget-gauge readings). The `worker_dispatched` rows all carry
`gap_seconds == 0`. So the plan's weighting yields `repeat gap = 0 s`,
`first gap = 0 s`, `no-OD gap = 52 s` — a share of **0.0 %**, driven entirely by
the field's semantics rather than by dispatch behaviour.

**ANNEX D** supplies a supplementary wall-clock surrogate the plan does not
name: elapsed seconds from each STEWARD row to the **next** `mobo/local` record
(timestamps are non-null on 100 % of this lane). Its per-row dump is printed so
its concentration is visible.

---

## 1. Headline numbers

### Definition A / B on the field the plan names (`ids_referenced`, `OD-\d+`)

| group | n | naming ≥1 OD | repeats | repeat rate | gap repeat / total | null gaps |
| --- | ---: | ---: | ---: | ---: | --- | ---: |
| mobo/local run `…085531Z` (A) | 11 | 0 | 0 | 0.0 % | 0 / 13 s = 0.0 % | 1 |
| mobo/local run `…102917Z` (A) | 10 | 0 | 0 | 0.0 % | 0 / 9 s = 0.0 % | 2 |
| mobo/local run `…112543Z` (A) | 32 | 0 | 0 | 0.0 % | 0 / 30 s = 0.0 % | 6 |
| **mobo/local POOLED (A)** | **53** | **0** | **0** | **0.0 %** | **0 / 52 s = 0.0 %** | **9** |
| mobo/local POOLED (B) | 11 | 0 | 0 | 0.0 % | 0 / 0 s = n/a | 0 |

### ANNEX C — mobo local, OD ids parsed from `notes` (`steward-od-N`), NOT `ids_referenced`

| group | n | naming ≥1 OD | repeats | rate / all | rate / OD-naming |
| --- | ---: | ---: | ---: | ---: | ---: |
| C-A run `…085531Z` | 11 | 7 | 6 | 54.5 % | 85.7 % |
| C-A run `…102917Z` | 10 | 5 | 3 | 30.0 % | 60.0 % |
| C-A run `…112543Z` | 32 | 16 | 10 | 31.2 % | 62.5 % |
| **C-A POOLED** | **53** | **28** | **19** | **35.8 %** | **67.9 %** |
| C-B run `…085531Z` | 3 | 3 | 2 | 66.7 % | 66.7 % |
| C-B run `…102917Z` | 2 | 2 | 0 | 0.0 % | 0.0 % |
| C-B run `…112543Z` | 6 | 6 | 0 | 0.0 % | 0.0 % |
| **C-B POOLED** | **11** | **11** | **2** | **18.2 %** | **18.2 %** |

Annex C wall clock weighted by `gap_seconds`: repeat = **0 s**, first = **0 s**,
no-OD = **52 s**, total = **52 s** → repeat share **0.0 %**; 9 of the 19 repeat
rows have `gap_seconds` null.

### ANNEX D — mobo local, elapsed-to-next-record surrogate (not `gap_seconds`)

| group | repeat rows | first rows | no-OD rows | repeat s | first s | no-OD s | total s | repeat share (all) | repeat share (OD-naming) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| run `…085531Z` | 6 | 1 | 4 | 382 | 1 | 3 | 386 | 99.0 % | 99.7 % |
| run `…102917Z` | 3 | 2 | 5 | 0 | 0 | 8 | 8 | 0.0 % | n/a (0 s denom) |
| run `…112543Z` | 10 | 6 | 16 | 0 | 2 | 31 | 33 | 0.0 % | 0.0 % |
| **POOLED** | **19** | **9** | **25** | **382** | **3** | **42** | **427** | **89.5 %** | **99.2 %** |

**Concentration caveat, stated as a number:** of the 427 s total, **382 s (89.5 %)
is a single row** — `local-0045` (2026-08-20T09:18:35Z, a repeat of `OD-6`) to
`local-0046`, the run-stop marker at 09:24:57Z. The next-largest STEWARD row
contributes **7 s**; 41 of the 53 rows contribute ≤ 1 s. Annex D's pooled share
is therefore a one-observation figure.

### Other lanes / rounds — repeat rate only (`gap_seconds` null on every row)

Definition A (all STEWARD rows), grouped on the raw `(repo, lane, round)` key:

| group | n | naming ≥1 OD | repeats | rate / all | rate / OD-naming | OD namings | repeat namings |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| anvil/local/3.2 | 10 | 0 | 0 | 0.0 % | n/a | 0 | 0 |
| anvil/local/3.6 | 6 | 0 | 0 | 0.0 % | n/a | 0 | 0 |
| anvil/local/final | 5 | 0 | 0 | 0.0 % | n/a | 0 | 0 |
| anvil/web/3.2 | 5 | 5 | 1 | 20.0 % | 20.0 % | 6 | 1 |
| anvil/web/3.6 | 3 | 3 | 0 | 0.0 % | 0.0 % | 4 | 0 |
| anvil/web/final | 6 | 0 | 0 | 0.0 % | n/a | 0 | 0 |
| mobo/ledger-local/None | 1 | 0 | 0 | 0.0 % | n/a | 0 | 0 |
| **mobo/web/None** | **24** | **10** | **9** | **37.5 %** | **90.0 %** | **36** | **29** |

With the harness's `final → 3.6` alias applied to the *grouping* as well (it is
applied to id scoping by `_scope()` in any case):

| group | n | naming ≥1 OD | repeats | rate / all | rate / OD-naming |
| --- | ---: | ---: | ---: | ---: | ---: |
| anvil/local/3.2 | 10 | 0 | 0 | 0.0 % | n/a |
| anvil/local/3.6 (final merged) | 11 | 0 | 0 | 0.0 % | n/a |
| anvil/web/3.2 | 5 | 5 | 1 | 20.0 % | 20.0 % |
| anvil/web/3.6 (final merged) | 9 | 3 | 0 | 0.0 % | 0.0 % |

Definition B (`worker_dispatched` only) for the same lanes: `mobo/web` **7**
dispatches, all 7 naming ≥1 OD, **6 repeats = 85.7 %** (32 OD namings, 25
repeat namings = 78.1 %). All anvil `worker_dispatched` STEWARD rows carry
empty `ids_referenced`, so every anvil group is 0/n under Definition B.

---

## 2. Query code

Full, reproducible as-is. Saved at `postmortem/analysis/q26.py`.

```python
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
```

---

## 3. Raw output

Verbatim `python3 q26.py`.

```text
HARNESS_VERSION = 1.0.1-frozen-20260826
EVENTS_PATH     = /home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/reconciled/events_unified.jsonl

==============================================================================
PART 1 - mobo lane=local, 'round' = RUN WINDOW (derived; see docstring)
==============================================================================
run-window partition of the 53 mobo-local STEWARD events:
  20260820T085531Z: 11
  20260820T102917Z: 10
  20260820T112543Z: 32
  OUTSIDE all three windows: 0  -> []

-- Definition A (plan-literal): dispatch = every phase==STEWARD record --
  [A] mobo/local/run 20260820T085531Z
      dispatches n=11  naming>=1 OD=0  repeat dispatches=0
      repeat rate / all dispatches = 0.0%   / OD-naming dispatches = n/a
      OD id namings=0 of which repeat namings=0 (n/a)
      gap_seconds  repeat=0  first=0  no-OD=13  total=13
      repeat wall-clock share / all-STEWARD gap = 0.0%   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=0 no-OD=1 total=1 of n=11
  [A] mobo/local/run 20260820T102917Z
      dispatches n=10  naming>=1 OD=0  repeat dispatches=0
      repeat rate / all dispatches = 0.0%   / OD-naming dispatches = n/a
      OD id namings=0 of which repeat namings=0 (n/a)
      gap_seconds  repeat=0  first=0  no-OD=9  total=9
      repeat wall-clock share / all-STEWARD gap = 0.0%   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=0 no-OD=2 total=2 of n=10
  [A] mobo/local/run 20260820T112543Z
      dispatches n=32  naming>=1 OD=0  repeat dispatches=0
      repeat rate / all dispatches = 0.0%   / OD-naming dispatches = n/a
      OD id namings=0 of which repeat namings=0 (n/a)
      gap_seconds  repeat=0  first=0  no-OD=30  total=30
      repeat wall-clock share / all-STEWARD gap = 0.0%   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=0 no-OD=6 total=6 of n=32
  [A] mobo/local POOLED over 3 runs
      dispatches n=53  naming>=1 OD=0  repeat dispatches=0
      repeat rate / all dispatches = 0.0%   / OD-naming dispatches = n/a
      OD id namings=0 of which repeat namings=0 (n/a)
      gap_seconds  repeat=0  first=0  no-OD=52  total=52
      repeat wall-clock share / all-STEWARD gap = 0.0%   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=0 no-OD=9 total=9 of n=53

-- Definition B: dispatch = phase==STEWARD AND event_class=='worker_dispatched' --
  [B] mobo/local/run 20260820T085531Z
      dispatches n=3  naming>=1 OD=0  repeat dispatches=0
      repeat rate / all dispatches = 0.0%   / OD-naming dispatches = n/a
      OD id namings=0 of which repeat namings=0 (n/a)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=0 no-OD=0 total=0 of n=3
  [B] mobo/local/run 20260820T102917Z
      dispatches n=2  naming>=1 OD=0  repeat dispatches=0
      repeat rate / all dispatches = 0.0%   / OD-naming dispatches = n/a
      OD id namings=0 of which repeat namings=0 (n/a)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=0 no-OD=0 total=0 of n=2
  [B] mobo/local/run 20260820T112543Z
      dispatches n=6  naming>=1 OD=0  repeat dispatches=0
      repeat rate / all dispatches = 0.0%   / OD-naming dispatches = n/a
      OD id namings=0 of which repeat namings=0 (n/a)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=0 no-OD=0 total=0 of n=6
  [B] mobo/local POOLED over 3 runs
      dispatches n=11  naming>=1 OD=0  repeat dispatches=0
      repeat rate / all dispatches = 0.0%   / OD-naming dispatches = n/a
      OD id namings=0 of which repeat namings=0 (n/a)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=0 no-OD=0 total=0 of n=11

-- ANNEX C (HARNESS GAP - NOT ids_referenced) --
   ids_referenced is EMPTY on all 53 mobo-local STEWARD rows, so Definitions
   A and B have a zero OD denominator there. The only OD signal on those rows
   is the worker id 'steward-od-N' in `notes`, which harness.ids_for*() cannot
   reach (it is not in ids_referenced). Per the worker contract this is
   computed downstream of harness.load() in worker code and flagged, not
   patched into the harness. It is a SEPARATE measurement, not the plan's.

   ~~ Annex C-A (all STEWARD rows) ~~
  [C] mobo/local/run 20260820T085531Z
      dispatches n=11  naming>=1 OD=7  repeat dispatches=6
      repeat rate / all dispatches = 54.5%   / OD-naming dispatches = 85.7%
      OD id namings=7 of which repeat namings=6 (85.7%)
      gap_seconds  repeat=0  first=0  no-OD=13  total=13
      repeat wall-clock share / all-STEWARD gap = 0.0%   / OD-naming gap only = n/a
      null gap_seconds: repeat=1 first=0 no-OD=0 total=1 of n=11
  [C] mobo/local/run 20260820T102917Z
      dispatches n=10  naming>=1 OD=5  repeat dispatches=3
      repeat rate / all dispatches = 30.0%   / OD-naming dispatches = 60.0%
      OD id namings=5 of which repeat namings=3 (60.0%)
      gap_seconds  repeat=0  first=0  no-OD=9  total=9
      repeat wall-clock share / all-STEWARD gap = 0.0%   / OD-naming gap only = n/a
      null gap_seconds: repeat=2 first=0 no-OD=0 total=2 of n=10
  [C] mobo/local/run 20260820T112543Z
      dispatches n=32  naming>=1 OD=16  repeat dispatches=10
      repeat rate / all dispatches = 31.2%   / OD-naming dispatches = 62.5%
      OD id namings=16 of which repeat namings=10 (62.5%)
      gap_seconds  repeat=0  first=0  no-OD=30  total=30
      repeat wall-clock share / all-STEWARD gap = 0.0%   / OD-naming gap only = n/a
      null gap_seconds: repeat=6 first=0 no-OD=0 total=6 of n=32
  [C] mobo/local POOLED over 3 runs
      dispatches n=53  naming>=1 OD=28  repeat dispatches=19
      repeat rate / all dispatches = 35.8%   / OD-naming dispatches = 67.9%
      OD id namings=28 of which repeat namings=19 (67.9%)
      gap_seconds  repeat=0  first=0  no-OD=52  total=52
      repeat wall-clock share / all-STEWARD gap = 0.0%   / OD-naming gap only = n/a
      null gap_seconds: repeat=9 first=0 no-OD=0 total=9 of n=53

   ~~ Annex C-B (worker_dispatched only) ~~
  [C] mobo/local/run 20260820T085531Z
      dispatches n=3  naming>=1 OD=3  repeat dispatches=2
      repeat rate / all dispatches = 66.7%   / OD-naming dispatches = 66.7%
      OD id namings=3 of which repeat namings=2 (66.7%)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=0 no-OD=0 total=0 of n=3
  [C] mobo/local/run 20260820T102917Z
      dispatches n=2  naming>=1 OD=2  repeat dispatches=0
      repeat rate / all dispatches = 0.0%   / OD-naming dispatches = 0.0%
      OD id namings=2 of which repeat namings=0 (0.0%)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=0 no-OD=0 total=0 of n=2
  [C] mobo/local/run 20260820T112543Z
      dispatches n=6  naming>=1 OD=6  repeat dispatches=0
      repeat rate / all dispatches = 0.0%   / OD-naming dispatches = 0.0%
      OD id namings=6 of which repeat namings=0 (0.0%)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=0 no-OD=0 total=0 of n=6
  [C] mobo/local POOLED over 3 runs
      dispatches n=11  naming>=1 OD=11  repeat dispatches=2
      repeat rate / all dispatches = 18.2%   / OD-naming dispatches = 18.2%
      OD id namings=11 of which repeat namings=2 (18.2%)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=0 no-OD=0 total=0 of n=11

   annex OD ids named per run (order of first appearance):
    20260820T085531Z: [('local-0019', '2026-08-20T09:03:58Z', 'OD-6'), ('local-0023', '2026-08-20T09:07:47Z', 'OD-6'), ('local-0039', '2026-08-20T09:18:32Z', 'OD-6'), ('local-0040', '2026-08-20T09:18:32Z', 'OD-6'), ('local-0041', '2026-08-20T09:18:32Z', 'OD-6'), ('local-0042', '2026-08-20T09:18:32Z', 'OD-6'), ('local-0045', '2026-08-20T09:18:35Z', 'OD-6')]
    20260820T102917Z: [('local-0057', '2026-08-20T10:29:28Z', 'OD-6'), ('local-0061', '2026-08-20T10:37:23Z', 'OD-6'), ('local-0062', '2026-08-20T10:37:23Z', 'OD-6'), ('local-0085', '2026-08-20T10:48:05Z', 'OD-7'), ('local-0089', '2026-08-20T10:59:01Z', 'OD-7')]
    20260820T112543Z: [('local-0114', '2026-08-20T11:25:53Z', 'OD-8'), ('local-0118', '2026-08-20T11:36:01Z', 'OD-8'), ('local-0119', '2026-08-20T11:36:01Z', 'OD-8'), ('local-0128', '2026-08-20T11:39:15Z', 'OD-9'), ('local-0132', '2026-08-20T11:50:25Z', 'OD-9'), ('local-0133', '2026-08-20T11:50:25Z', 'OD-9'), ('local-0142', '2026-08-20T11:53:09Z', 'OD-10'), ('local-0146', '2026-08-20T12:04:14Z', 'OD-10'), ('local-0147', '2026-08-20T12:04:14Z', 'OD-10'), ('local-0168', '2026-08-20T12:11:44Z', 'OD-11'), ('local-0172', '2026-08-20T12:20:48Z', 'OD-11'), ('local-0180', '2026-08-20T12:23:26Z', 'OD-13'), ('local-0184', '2026-08-20T12:40:11Z', 'OD-13'), ('local-0204', '2026-08-20T12:50:10Z', 'OD-5'), ('local-0208', '2026-08-20T12:53:21Z', 'OD-5'), ('local-0209', '2026-08-20T12:53:21Z', 'OD-5')]

-- ANNEX D (SUPPLEMENT to the wall-clock half; NOT gap_seconds) --
   gap_seconds is the gap to the PREVIOUS mobo/local record, and it is null
   on exactly the rows that follow a long wait (timestamp_precision=='range').
   Verified below: gap==delta-to-previous agree=44 disagree=0 null=9. Summing
   it over STEWARD rows therefore totals only 52 s over a multi-hour phase.
   Annex D instead attributes to each STEWARD row the elapsed seconds to the
   NEXT mobo/local record in file order (recorded timestamps, all non-null on
   this lane) - a wall-clock surrogate the plan does not name. Repeat/first
   classification uses the ANNEX C notes-derived OD ids.
  [D] mobo/local/run 20260820T085531Z
      rows repeat=6 first=1 no-OD=4 unattributable=0
      elapsed-to-next seconds: repeat=382 first=1 no-OD=3 total=386
      repeat wall-clock share / all-STEWARD = 99.0%   / OD-naming rows only = 99.7%
  [D] mobo/local/run 20260820T102917Z
      rows repeat=3 first=2 no-OD=5 unattributable=0
      elapsed-to-next seconds: repeat=0 first=0 no-OD=8 total=8
      repeat wall-clock share / all-STEWARD = 0.0%   / OD-naming rows only = nan%
  [D] mobo/local/run 20260820T112543Z
      rows repeat=10 first=6 no-OD=16 unattributable=0
      elapsed-to-next seconds: repeat=0 first=2 no-OD=31 total=33
      repeat wall-clock share / all-STEWARD = 0.0%   / OD-naming rows only = 0.0%
  [D] mobo/local POOLED over 3 runs
      rows repeat=19 first=9 no-OD=25 unattributable=0
      elapsed-to-next seconds: repeat=382 first=3 no-OD=42 total=427
      repeat wall-clock share / all-STEWARD = 89.5%   / OD-naming rows only = 99.2%

   Annex D is concentration-sensitive. Every STEWARD row's elapsed-to-next,
   descending (event_id, ts, class[repeat/first/no-OD], seconds, next row):
     local-0045   2026-08-20T09:18:35Z run=20260820T085531Z repeat     382s -> local-0046
     local-0210   2026-08-20T12:53:21Z run=20260820T112543Z no-OD        7s -> local-0211
     local-0148   2026-08-20T12:04:14Z run=20260820T112543Z no-OD        7s -> local-0149
     local-0120   2026-08-20T11:36:01Z run=20260820T112543Z no-OD        7s -> local-0121
     local-0063   2026-08-20T10:37:23Z run=20260820T102917Z no-OD        7s -> local-0064
     local-0134   2026-08-20T11:50:25Z run=20260820T112543Z no-OD        6s -> local-0135
     local-0043   2026-08-20T09:18:32Z run=20260820T085531Z no-OD        3s -> local-0044
     local-0211   2026-08-20T12:53:28Z run=20260820T112543Z no-OD        1s -> local-0212
     local-0173   2026-08-20T12:20:48Z run=20260820T112543Z no-OD        1s -> local-0174
     local-0168   2026-08-20T12:11:44Z run=20260820T112543Z first        1s -> local-0169
     local-0149   2026-08-20T12:04:21Z run=20260820T112543Z no-OD        1s -> local-0150
     local-0135   2026-08-20T11:50:31Z run=20260820T112543Z no-OD        1s -> local-0136
     ... 41 further rows, all <= 1s

==============================================================================
PART 2 - all other (repo, lane, round) groups - REPEAT RATE ONLY
         (gap_seconds is null on every one of these rows by corpus rule)
==============================================================================

-- Definition A (all STEWARD rows) --
  [A] anvil/local/round=3.2
      dispatches n=10  naming>=1 OD=0  repeat dispatches=0
      repeat rate / all dispatches = 0.0%   / OD-naming dispatches = n/a
      OD id namings=0 of which repeat namings=0 (n/a)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=0 no-OD=10 total=10 of n=10
  [A] anvil/local/round=3.6
      dispatches n=6  naming>=1 OD=0  repeat dispatches=0
      repeat rate / all dispatches = 0.0%   / OD-naming dispatches = n/a
      OD id namings=0 of which repeat namings=0 (n/a)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=0 no-OD=6 total=6 of n=6
  [A] anvil/local/round=final
      dispatches n=5  naming>=1 OD=0  repeat dispatches=0
      repeat rate / all dispatches = 0.0%   / OD-naming dispatches = n/a
      OD id namings=0 of which repeat namings=0 (n/a)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=0 no-OD=5 total=5 of n=5
  [A] anvil/web/round=3.2
      dispatches n=5  naming>=1 OD=5  repeat dispatches=1
      repeat rate / all dispatches = 20.0%   / OD-naming dispatches = 20.0%
      OD id namings=6 of which repeat namings=1 (16.7%)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=1 first=4 no-OD=0 total=5 of n=5
  [A] anvil/web/round=3.6
      dispatches n=3  naming>=1 OD=3  repeat dispatches=0
      repeat rate / all dispatches = 0.0%   / OD-naming dispatches = 0.0%
      OD id namings=4 of which repeat namings=0 (0.0%)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=3 no-OD=0 total=3 of n=3
  [A] anvil/web/round=final
      dispatches n=6  naming>=1 OD=0  repeat dispatches=0
      repeat rate / all dispatches = 0.0%   / OD-naming dispatches = n/a
      OD id namings=0 of which repeat namings=0 (n/a)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=0 no-OD=6 total=6 of n=6
  [A] mobo/ledger-local/round=None
      dispatches n=1  naming>=1 OD=0  repeat dispatches=0
      repeat rate / all dispatches = 0.0%   / OD-naming dispatches = n/a
      OD id namings=0 of which repeat namings=0 (n/a)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=0 no-OD=1 total=1 of n=1
  [A] mobo/web/round=None
      dispatches n=24  naming>=1 OD=10  repeat dispatches=9
      repeat rate / all dispatches = 37.5%   / OD-naming dispatches = 90.0%
      OD id namings=36 of which repeat namings=29 (80.6%)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=9 first=1 no-OD=14 total=24 of n=24

-- Definition B (worker_dispatched only) --
  [B] anvil/local/round=3.2
      dispatches n=2  naming>=1 OD=0  repeat dispatches=0
      repeat rate / all dispatches = 0.0%   / OD-naming dispatches = n/a
      OD id namings=0 of which repeat namings=0 (n/a)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=0 no-OD=2 total=2 of n=2
  [B] anvil/local/round=3.6
      dispatches n=2  naming>=1 OD=0  repeat dispatches=0
      repeat rate / all dispatches = 0.0%   / OD-naming dispatches = n/a
      OD id namings=0 of which repeat namings=0 (n/a)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=0 no-OD=2 total=2 of n=2
  [B] anvil/local/round=final
      dispatches n=2  naming>=1 OD=0  repeat dispatches=0
      repeat rate / all dispatches = 0.0%   / OD-naming dispatches = n/a
      OD id namings=0 of which repeat namings=0 (n/a)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=0 no-OD=2 total=2 of n=2
  [B] anvil/web/round=3.2: 0 dispatches
  [B] anvil/web/round=3.6: 0 dispatches
  [B] anvil/web/round=final
      dispatches n=3  naming>=1 OD=0  repeat dispatches=0
      repeat rate / all dispatches = 0.0%   / OD-naming dispatches = n/a
      OD id namings=0 of which repeat namings=0 (n/a)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=0 no-OD=3 total=3 of n=3
  [B] mobo/ledger-local/round=None: 0 dispatches
  [B] mobo/web/round=None
      dispatches n=7  naming>=1 OD=7  repeat dispatches=6
      repeat rate / all dispatches = 85.7%   / OD-naming dispatches = 85.7%
      OD id namings=32 of which repeat namings=25 (78.1%)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=6 first=1 no-OD=0 total=7 of n=7

NOTE on anvil round aliasing: harness canonicalises round 'final' -> '3.6'
for ID SCOPING (key_for/_scope), per anvil coverage.md sec 1. The GROUPING
above uses the raw `round` field, so 'final' and '3.6' appear as separate
groups. Both variants are reported below for the anvil lanes.

-- Definition A, anvil with round 'final' MERGED into 3.6 (harness alias) --
  [A] anvil/local/round=3.2 (final merged)
      dispatches n=10  naming>=1 OD=0  repeat dispatches=0
      repeat rate / all dispatches = 0.0%   / OD-naming dispatches = n/a
      OD id namings=0 of which repeat namings=0 (n/a)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=0 no-OD=10 total=10 of n=10
  [A] anvil/local/round=3.6 (final merged)
      dispatches n=11  naming>=1 OD=0  repeat dispatches=0
      repeat rate / all dispatches = 0.0%   / OD-naming dispatches = n/a
      OD id namings=0 of which repeat namings=0 (n/a)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=0 no-OD=11 total=11 of n=11
  [A] anvil/web/round=3.2 (final merged)
      dispatches n=5  naming>=1 OD=5  repeat dispatches=1
      repeat rate / all dispatches = 20.0%   / OD-naming dispatches = 20.0%
      OD id namings=6 of which repeat namings=1 (16.7%)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=1 first=4 no-OD=0 total=5 of n=5
  [A] anvil/web/round=3.6 (final merged)
      dispatches n=9  naming>=1 OD=3  repeat dispatches=0
      repeat rate / all dispatches = 0.0%   / OD-naming dispatches = 0.0%
      OD id namings=4 of which repeat namings=0 (0.0%)
      gap_seconds  repeat=0  first=0  no-OD=0  total=0
      repeat wall-clock share / all-STEWARD gap = n/a   / OD-naming gap only = n/a
      null gap_seconds: repeat=0 first=3 no-OD=6 total=9 of n=9

==============================================================================
FIELD-STATE AUDIT over the 113 STEWARD rows
==============================================================================
repo/lane/round                           n  anyID   OD  gapNull  tsNull
anvil/local/3.2                          10      0    0       10       4
anvil/local/3.6                           6      0    0        6       3
anvil/local/final                         5      0    0        5       0
anvil/web/3.2                             5      5    5        5       0
anvil/web/3.6                             3      3    3        3       1
anvil/web/final                           6      1    0        6       0
mobo/ledger-local/None                    1      0    0        1       0
mobo/local/None                          53      0    0        9       0
mobo/web/None                            24     22   10       24       0

gap_seconds sanity on mobo/local STEWARD (value vs delta to previous mobo/local record in file order):
  gap==delta-to-previous-mobo-local-record: agree=44 disagree=0 null=9

==============================================================================
PROVENANCE
==============================================================================
provenance: in=1650 out=1650 dropped=0 (harness.load() - full corpus, no filter)
provenance: in=1650 out=113 dropped=1537 (phase == 'STEWARD')
provenance: in=113 out=53 dropped=60 (repo=='mobo' and lane=='local' (of STEWARD rows))
provenance: in=53 out=53 dropped=0 (mobo-local STEWARD partitioned into the 3 run windows; events outside all windows would be dropped)
provenance: in=53 out=11 dropped=42 (Definition B: event_class=='worker_dispatched' within mobo-local STEWARD run windows)
provenance: in=113 out=60 dropped=53 (complement: STEWARD rows outside mobo/local)
```

---

## 4. Provenance

Verbatim from `harness.dump_provenance()`:

```
provenance: in=1650 out=1650 dropped=0 (harness.load() - full corpus, no filter)
provenance: in=1650 out=113 dropped=1537 (phase == 'STEWARD')
provenance: in=113 out=53 dropped=60 (repo=='mobo' and lane=='local' (of STEWARD rows))
provenance: in=53 out=53 dropped=0 (mobo-local STEWARD partitioned into the 3 run windows; events outside all windows would be dropped)
provenance: in=53 out=11 dropped=42 (Definition B: event_class=='worker_dispatched' within mobo-local STEWARD run windows)
provenance: in=113 out=60 dropped=53 (complement: STEWARD rows outside mobo/local)
```

No `harness.filter_tier()` call was made: the query filters on `phase`, not on
`evidence_tier`, and every tier is retained. For the record, the tier mix of the
113 STEWARD rows is `mobo/local` 53 recorded; `mobo/web` 24 reconstructed;
`mobo/ledger-local` 1 reconstructed; `anvil/local` 13 recorded + 6 derived + 2
reconstructed; `anvil/web` 11 reconstructed + 3 derived.

---

## 5. Data-limit notes

### 5a. Field-state audit over all 113 STEWARD rows

`anyID` = rows where `harness.ids_for_detailed()` returns ≥1 id of any family;
`OD` = rows with ≥1 id matching `^OD-\d+$`.

| repo/lane/round | n | anyID | OD | gap_seconds null | timestamp_utc null |
| --- | ---: | ---: | ---: | ---: | ---: |
| anvil/local/3.2 | 10 | 0 | 0 | 10 | 4 |
| anvil/local/3.6 | 6 | 0 | 0 | 6 | 3 |
| anvil/local/final | 5 | 0 | 0 | 5 | 0 |
| anvil/web/3.2 | 5 | 5 | 5 | 5 | 0 |
| anvil/web/3.6 | 3 | 3 | 3 | 3 | 1 |
| anvil/web/final | 6 | 1 | 0 | 6 | 0 |
| mobo/ledger-local/None | 1 | 0 | 0 | 1 | 0 |
| mobo/local/None | 53 | **0** | **0** | 9 | 0 |
| mobo/web/None | 24 | 22 | 10 | 24 | 0 |

### 5b. How each declared limit bit these numbers

* **"`gap_seconds` is null on ~73 % of mobo records, which confines the
  wall-clock half to mobo local."** Confirmed and then some. On the 53
  mobo-local STEWARD rows, 9 (17.0 %) are null; on the other 60 STEWARD rows,
  **60 of 60 (100 %)** are null, by the corpus rule (only `mobo/lane=local` has
  recorded events). The wall-clock half is computable on **mobo local only**,
  exactly as the plan says. What the plan's limits line did **not** anticipate:
  the surviving 44 non-null values sum to **52 s**, all of it on rows naming no
  OD id, so the `gap_seconds` weighting returns a **0.0 %** repeat share
  regardless of dispatch behaviour. Annex D is offered as the supplement, with
  its one-row concentration stated.

* **"The repeat-rate half survives on event ordering alone and can be reported
  more widely."** Partly. Event ordering is intact — `timestamp_utc` is non-null
  on all 53 mobo-local rows, on all 24 mobo/web rows, and on 5 of 6 anvil/web
  `final` rows; it is null on 8 of the 113 STEWARD rows (4 in anvil/local/3.2,
  3 in anvil/local/3.6, 1 in anvil/web/3.6), which are sorted last within their
  group. But ordering is not the binding constraint: **id presence** is. 61 of
  the 113 STEWARD rows carry no id at all, including **all 53 mobo-local rows**
  and **all 21 anvil-local rows**. The repeat-rate half on the plan's own field
  therefore survives only on `mobo/web` (10 OD-naming rows of 24) and
  `anvil/web` rounds 3.2 and 3.6 (8 OD-naming rows of 14).

* **Preflight id-coverage limit (~34 % of events carry any id; the recorded tier
  is nearly id-blind).** This is the dominant limit here and it lands squarely
  on the target lane. `mobo/local` STEWARD is 53/53 `recorded` tier, and the
  preflight already reports `mobo/local/recorded` as 196/200 empty. H033 names
  the mobo local lane, which is the one lane where the recorded tier's
  id-blindness zeroes the denominator.

* **Tier drift (+194 s / +228 s / +5841 s).** Not load-bearing: the run windows
  were built from the **machine-log** (`recorded`) start and stop markers on both
  ends, and all 53 mobo-local STEWARD events are `recorded` tier with
  machine-log timestamps. No ledger timestamp enters the partition, so the
  ledger-vs-machine drift does not move any event between run windows. Had the
  ledger stops been used instead, run 3's window would have extended to
  15:26:51Z; the latest mobo-local STEWARD event is 12:53:28Z, so the partition
  is unchanged either way.

### 5c. Surviving n per group (plan-literal Definition A)

| group | rows | rows usable for the repeat-rate half (naming ≥1 OD) | rows usable for the wall-clock half (non-null `gap_seconds`) |
| --- | ---: | ---: | ---: |
| mobo/local run `…085531Z` | 11 | 0 | 10 |
| mobo/local run `…102917Z` | 10 | 0 | 8 |
| mobo/local run `…112543Z` | 32 | 0 | 26 |
| mobo/web/None | 24 | 10 | 0 |
| mobo/ledger-local/None | 1 | 0 | 0 |
| anvil/local/3.2 | 10 | 0 | 0 |
| anvil/local/3.6 | 6 | 0 | 0 |
| anvil/local/final | 5 | 0 | 0 |
| anvil/web/3.2 | 5 | 5 | 0 |
| anvil/web/3.6 | 3 | 3 | 0 |
| anvil/web/final | 6 | 0 | 0 |

### 5d. Harness gaps encountered (not patched)

1. `harness.ids_for*()` reads `ids_referenced` only. The mobo-local STEWARD
   rows' OD signal lives in `notes` as `worker id=steward-od-N`. Extracted in
   worker code by `re.compile(r"steward-od-(\d+)\b")` and reported as ANNEX C,
   separately from the plan's measurement. The harness was not modified.
2. `harness` exposes no run-window or run-stamp concept for mobo. The three
   windows are constructed in worker code from the timestamps documented in
   `preflight-calibration.md` § "Measurement (ii)".
3. `gap_seconds` has no documented definition in the corpus beyond its null
   rule. Its meaning (elapsed seconds to the previous `mobo/local` record) was
   established empirically inside the script and the check is printed with the
   output.

### 5e. Judgment calls, stated

* `round` for mobo local = run window. Derived by this query; source cited in
  § 0a. No mobo record carries a round.
* Window membership is inclusive at both ends. No mobo-local STEWARD event sits
  on a boundary timestamp, so the choice changes nothing (0 events affected).
* Ids are de-duplicated **within** a record before repeat detection, so a
  dispatch naming `OD-6` twice counts as one naming. The un-deduplicated
  occurrence counts are reported separately as "OD namings".
* Both a `rate / all dispatches` and a `rate / OD-naming dispatches` denominator
  are reported for every group. The plan does not say which it means; neither is
  chosen here.
* `anvil` round `final` is reported both as its own group and merged into 3.6
  (the harness's own `_scope()` alias). The merge changes only `anvil/*/3.6`.
* Repeat detection never crosses a group. Pooled figures sum per-group counts;
  they do not re-detect repeats across runs or lanes.
