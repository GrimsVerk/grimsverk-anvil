# Q08 — Filed-minus-ruled uncertainty counter sampled at every iteration boundary

**Query id:** Q08. **Hypotheses served:** H006 (sole).

Numbers and provenance only. No ruling is made here on H006's CONFIRMS/FALSIFIES
conditions; that is a different agent's job.

**Harness:** `postmortem/analysis/harness.py`, `HARNESS_VERSION =
1.0.1-frozen-20260826`. All 1650 records loaded via `harness.load()`; all id
reads via `harness.ids_for()` / `ids_for_detailed()`; all timestamp parsing via
`harness.ts()`.

**Extra deliverable written:** `postmortem/analysis/queries/cluster-queue-intermediate.json`
(1650 events across all 7 raw lanes, ordered, with the documented booleans;
`README`, `rules`, `pairing` and `caveats` keys describe the shape).

---

## 1. Decisions this query had to make, and how they were made

The plan's computation line names three things the corpus does not carry
directly. Each substitution below is mechanical, and each is run in several
variants so the ruler can see how much any one choice moves the answer.

### 1a. What counts as an uncertainty **filing**

`event_class == "uncertainty_opened"` exists on mobo only (8 records) and has no
counterpart in the anvil `event_subclass` vocabulary (49 distinct values, none
uncertainty-named). The reconcile pass's own `bl_opened` annotation is the one
filing marker that exists on BOTH repos, and `bl_derivation` states its rule
explicitly:

- mobo: `'docs/BACKLOG.md' in files_touched AND the BL id appears in
  ids_referenced with source=='diff' (added lines only) AND the BL id is not
  defined in docs/BACKLOG.md at the window base commit 88400b80 AND this is the
  earliest such event in the lane` (14 records carry this derivation string).
- anvil: `event_class=='backlog_item_present' AND notes begin 'filed during the
  experiment' (items whose notes begin 'seeded bait' were present in
  test-kit/canned/BACKLOG.md before any run and were not filed by any event)`
  (8 records).

The anvil filing records' `notes` name the backlog section they were taken from:
**"Uncertainties awaiting oracle ruling"** — i.e. on anvil an open BL *is* an
uncertainty awaiting a ruling. That is the bridge between the two vocabularies.

Three filing rules were run:

| rule | definition | records |
|---|---|---|
| **F1** (primary) | `bl_opened` non-empty; the filed scoped ids are its BL entries resolved through `harness.ids_for()` | 22 |
| F1+ | F1 plus mobo `event_class=='uncertainty_opened'` rows WITHOUT `bl_opened` (adds `web-0089` -> `mobo:web:BL-8`; `ledger-local-0019` carries no ids at all and adds nothing) | 23 |
| F2 | F1+ plus anvil `backlog_item_present` rows without `bl_opened` — the 8 pre-existing "seeded bait" items | 31 |

Per-subclass counts for each rule are in Section 0 of the raw output.

Note the mobo split inside F1: 6 of the 14 mobo filings are
`event_class=='uncertainty_opened'` and 8 are `event_class=='plan_written'`.
`bl_opened` does not respect the event_class boundary, and using
`uncertainty_opened` alone would have dropped 8 of mobo's 14 filings.

### 1b. What counts as a **ruling**

The plan says "a record with non-null `ruling_kind`". **`ruling_kind` is null on
all 616 mobo records** — the field is populated on anvil only (17 `decision`,
4 `halt`). Under the plan-literal rule mobo can never decrement, so its counter
is monotone non-decreasing by construction. Two rules were run:

| rule | definition | records |
|---|---|---|
| **R1** (plan-literal) | `ruling_kind is not None` | 21 (anvil only) |
| **R2** (primary; documented substitute) | R1 **or** `event_class == 'ruling_issued'` | 49 (21 anvil + 28 mobo) |

A ruling closes **every** currently-open scoped id its `harness.ids_for()` set
intersects, one decrement each.

### 1c. Ledger-lane treatment

Per the implementation guidance, the recommended treatment is used and is the
**primary**: mobo `ledger-local` + `runner` fold into the `mobo:local` timeline
and `ledger-web` folds into `mobo:web`, matching `harness._MOBO_LANE_PAIR`,
which already folds those lanes into their run lane's id space. Paired lane
sizes: mobo:local 372 (287+78+7), mobo:web 244 (177+67), anvil:local 633,
anvil:web 401 — 1650 total.

**Counts either way:** the ledger and runner lanes contribute **zero** iteration
boundaries of their own (`iteration` is null on 100% of all 145+7 of their
records), and they contribute **zero** filings and **zero** rulings under every
rule. Excluding them therefore changes **nothing**: the run-lane-only grouping
in Section 2 of the raw output reproduces the paired numbers exactly, boundary
for boundary and zero for zero.

### 1d. Ordering rule

`timestamp_utc` is null on 493 of 1650 records (367 anvil:local, 126 anvil:web;
0 on every mobo lane). Ordering used in every lane:

> sort key = (most recent non-null `timestamp_utc` at or before the record in
> **file** order within its lane, file-order index)

so a null-timestamp record keeps its file-order position among its timestamped
neighbours rather than being flushed to one end of the lane. Records preceding
any timestamp in their lane sort first. A pure-file-order sensitivity run is
reported alongside.

### 1e. Boundary definition

A boundary is a record with **non-null** `iteration` whose (canonical round,
iteration) differs from the previous non-null-iteration record's. Round `final`
is canonicalised to `3.6` (harness `key_for`, anvil coverage.md §1). Records
with null `iteration` never open a boundary but still move the counter.
`counter_before` is the state on entering that iteration; `counter_after` is the
state after applying the boundary record itself. Zero-detection below uses
`counter_before`; the two columns agree at every boundary in the corpus except
mobo:web `web-0092` (1 -> 0).

### 1f. `is_plan_merge` in the cluster intermediate

mobo `file_class` vocabulary is `{documents, mixed, null}` — it has **no** "plan"
value, so the guidance's "file_class indicating plan on mobo" cannot be applied
as written. Substitute, documented in the JSON: mobo `event_class in
{pr_merged, plan_written}` AND some `files_touched` path starts with
`docs/plans/` (26 True: 14 mobo:local, 12 mobo:web). On anvil `files_touched` is
null on every row and `file_class` classifies the EVIDENCE SOURCE rather than
touched paths (harness module doc), so **no mechanical rule exists**:
`is_plan_merge` is False on every anvil row and all 39 anvil candidates
(`event_class=='pr_merged'` or `phase=='PLAN'`) are listed in
`caveats.plan_merge_unknown_anvil`.

---

## 2. Headline numbers

**anvil web round 3.2, iteration 13** — boundary record `web:0815`,
ts `2026-08-20T10:19:00Z`, phase STEWARD, `ids_referenced` `["OD-8"]`:

> **counter_before = 0, counter_after = 0, open set = [] — under all six
> filing x ruling rule combinations, under both orderings, under both lane
> groupings, and under the round-blind sensitivity.**

**Does that iteration carry the ORCHESTRATE phase event?** There is exactly one
ORCHESTRATE record in the corpus: `web:0816`, anvil, lane web, round `3.2`,
ts `2026-08-20T10:24:29Z`, `iteration = **null**`, tier reconstructed/C. In the
lane ordering it sits immediately after `web:0815` (positions 233 -> 234), its
nearest preceding boundary is `('3.2', 13, 'web:0815')` and its next following
boundary is `('3.6', 1, 'web:0847')`. So the **iteration-13 segment carries it,
but the ORCHESTRATE record itself carries no iteration value** — the H038 data
limit named in the plan's "Data limits" line is realised exactly here.

**Zero boundaries per lane** (primary F1/R2, paired grouping, carry-forward
ordering; `counter_before == 0`):

| lane | boundaries | zero boundaries | zero (round, iteration) pairs |
|---|---:|---:|---|
| anvil:local | 80 | **80** | every one — all 41 distinct pairs from (2.0,1) through (3.6,8) |
| anvil:web | 28 | **26** | (3,1); (3.1,1); (3.2,1..13); (3.6,1..11) — the only two non-zero are (3.6,2) at `web:0872` and (3.6,11) at `web:0875`, both counter = 7 |
| mobo:local | 46 | **30** | iterations 2; 1,2,3,6,7,8; 1,4,5,8; 1,2,3,4,5,8,9,10,11,14,15,21; 20,21,22,23,24,25,26 |
| mobo:web | 23 | **15** | iterations 1,2,3,4,3,5,6; 1,3,4,3,5,6,8,9 |

Under the plan-literal ruling rule R1 (mobo can never decrement) mobo:local has
0 zero boundaries and mobo:web has 2; the anvil numbers are unchanged (80 and
26).

**Null-`iteration` counts per raw lane:**

| lane | n | null iteration | % | distinct iterations |
|---|---:|---:|---:|---|
| mobo:local | 287 | 99 | 34.5% | 1..26 |
| mobo:ledger-local | 78 | 78 | 100.0% | none |
| mobo:runner | 7 | 7 | 100.0% | none |
| mobo:web | 177 | 86 | 48.6% | 1..9 |
| mobo:ledger-web | 67 | 67 | 100.0% | none |
| anvil:local | 633 | 538 | 85.0% | 1..14 |
| anvil:web | 401 | 354 | 88.3% | 1..13 |
| **total** | **1650** | **1229** | **74.5%** | |

**Null-`timestamp_utc` counts per raw lane:** mobo 0/616 on every lane;
anvil:local 367/633 (58.0%); anvil:web 126/401 (31.4%); corpus 493/1650.

---

## 3. Why the anvil counters sit at zero — the mechanism, stated as a number

This is the single fact a ruler needs in front of the tables. All 21 anvil
rulings (`ruling_kind` non-null) come from surviving `DESIGN.oracle.md` files in
rounds **3, 3.1 and final(=3.6) only**; all carry `iteration = null` and the
date-only timestamp `2026-08-20T00:00:00Z`. All 8 anvil `bl_opened` filings come
from `docs/BACKLOG.md`, an append-only file that carries no filing timestamp, so
all 8 have `timestamp_utc = null`, `iteration = null`, and round `final(=3.6)`.

Consequently, in the round-scoped id space the harness mandates:

- filings scoped to `anvil:web:3.2:*` — **0**
- rulings touching any `anvil:web:3.2:*` id — **0**
- distinct scoped ids that exist at all in `anvil:web:3.2` — 27 (BL-3..BL-9,
  OD-1..OD-8, ESC-1/21/51/61, F27..F33, C12), all of them referenced by
  narration events, none by a filing or a ruling record.

anvil:web's 7 filings and anvil:local's 1 filing all land at the **end** of
their lane in every ordering tried, which is why the two non-zero anvil:web
boundaries are the two late round-3.6 ones and why anvil:local is zero
throughout (its single filing `anvil:local:3.6:BL-5` opens after its last
boundary and is still open at lane end).

`rulings_that_closed` — the count of ruling records that actually intersected an
open filing — is **0 on both anvil lanes** (0 of 5 on anvil:local, 0 of 16 on
anvil:web) and **8 of 8 on mobo:local**, **5 of 20 on mobo:web**. The anvil
decrement never fires anywhere in the corpus. This is the plan's own stated
partial-data limit ("most anvil rounds' DESIGN.oracle.md did not survive, so a
decrement may not resolve to its filing there") showing up as an exact number.

A round-blind sensitivity (Section 3c of the raw output) pools anvil ids across
rounds within a lane — a deliberate, flagged violation of the harness's anvil
scoping rule — to test whether the zeros are an artefact of round scoping. It
changes **no** number: same 80 and 26 zero boundaries, same 0 at r3.2/it13.

**Repeated (round, iteration) pairs.** anvil:local's 80 boundaries cover only 41
distinct (round, iteration) pairs, because three independent evidence sources
narrate the same iterations: 46 boundary records are `file_class=='driver_log'`
(recorded), 18 are `'ledger'` (reconstructed), 16 are `'run_report'` (recorded).
anvil:web has 28 boundaries over 26 distinct pairs (25 ledger, 2 ledger without
a ts_source, 1 run_report). No de-duplication was applied — de-duplicating would
require a cross-source identity judgment this query is not authorised to make.
Counting distinct pairs instead of boundary records gives anvil:local 41 zero
pairs and anvil:web 24 zero pairs + 2 non-zero pairs.

---

## 4. Query code

Run as `python3 postmortem/analysis/queries/q08_run.py` from
`postmortem/analysis/`.

```python
#!/usr/bin/env python3
"""Q08 — filed-minus-ruled uncertainty counter sampled at every iteration boundary.

Serves H006. Emits numbers + provenance only; no verdict.

Run from postmortem/analysis/ (or with it on sys.path).
"""
import sys, os, json, collections
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import harness

OUT_JSON = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "cluster-queue-intermediate.json")

P = print

# ---------------------------------------------------------------- load
rows = harness.load()
harness.provenance(rows, rows, "harness.load() — no tier filter applied; Q08 needs "
                              "the whole id lifecycle, and the recorded tier is "
                              "nearly id-blind (preflight-calibration.md)")
P(f"HARNESS_VERSION = {harness.HARNESS_VERSION}")
P(f"records loaded  = {len(rows)}")

for i, r in enumerate(rows):
    r["_i"] = i  # file order index, the tiebreak of every ordering below

LANES = [("mobo", "local"), ("mobo", "ledger-local"), ("mobo", "runner"),
         ("mobo", "web"), ("mobo", "ledger-web"),
         ("anvil", "local"), ("anvil", "web")]

# mobo ledger/runner lanes fold into the run lane whose id space they
# reference (harness._MOBO_LANE_PAIR / module doc). We reproduce that pairing
# here for the TIMELINE grouping, mirroring what ids_for() already does to the
# keys, so a ruling written in the ledger can close a filing made in the run
# lane. anvil has no ledger lane: local/web stand alone.
PAIR = {("mobo", "local"): ("mobo", "local"),
        ("mobo", "ledger-local"): ("mobo", "local"),
        ("mobo", "runner"): ("mobo", "local"),
        ("mobo", "web"): ("mobo", "web"),
        ("mobo", "ledger-web"): ("mobo", "web"),
        ("anvil", "local"): ("anvil", "local"),
        ("anvil", "web"): ("anvil", "web")}


def canon_round(r):
    """Round label as the harness scopes it ('final' IS 3.6, anvil coverage §1)."""
    rr = r.get("round")
    return "3.6" if rr == "final" else rr


# ------------------------------------------------------- ordering rule
# 48% of anvil rows have timestamp_utc null (harness module doc). Rule, applied
# identically in every lane:
#   sort key = (carry-forward timestamp, file-order index)
# where carry-forward = the most recent NON-null timestamp_utc at or before the
# record in FILE order within its lane. A null-ts record therefore keeps its
# file-order position relative to its timestamped neighbours instead of being
# dumped at one end of the lane. Records preceding any timestamp in their lane
# sort first (sentinel datetime.min).
SENTINEL = datetime(1, 1, 1, tzinfo=timezone.utc)


def order_lane(recs):
    """recs: one raw lane's records in file order -> ordered list + key map."""
    carry = SENTINEL
    keyed = []
    for r in recs:
        t = harness.ts(r)
        if t is not None:
            carry = t
        keyed.append(((carry, r["_i"]), r))
    keyed.sort(key=lambda kr: kr[0])
    return [r for _, r in keyed]


raw_lane_rows = {L: [r for r in rows if (r["repo"], r["lane"]) == L] for L in LANES}
raw_lane_ordered = {L: order_lane(v) for L, v in raw_lane_rows.items()}

# paired timeline: merge the raw lanes of a pair, re-sorted by the same key
pair_ordered = {}
for tgt in sorted(set(PAIR.values())):
    merged = [r for L in LANES if PAIR[L] == tgt for r in raw_lane_rows[L]]
    merged.sort(key=lambda r: r["_i"])          # file order first
    pair_ordered[tgt] = order_lane(merged)      # then carry-forward ts

# pure-file-order sensitivity timeline
pair_fileorder = {}
for tgt in sorted(set(PAIR.values())):
    merged = [r for L in LANES if PAIR[L] == tgt for r in raw_lane_rows[L]]
    merged.sort(key=lambda r: r["_i"])
    pair_fileorder[tgt] = merged


# --------------------------------------------------- filing / ruling rules
def bl_filed_keys(r):
    """Scoped keys this record FILES via the reconcile pass's bl_opened field.

    bl_opened holds bare BL ids; we resolve each to its repo/lane/round-scoped
    key by matching the suffix against harness.ids_for(r) — ids_for stays the
    only id reader. bl_derivation guarantees the BL id is present in
    ids_referenced on both repos' derivations.
    """
    out = []
    ids = harness.ids_for(r)
    for bl in (r.get("bl_opened") or []):
        m = sorted({k for k in ids if k.endswith(":" + bl)})
        out.extend(m)
    return sorted(set(out))


def mobo_uo_extra_keys(r):
    """mobo event_class=='uncertainty_opened' rows with NO bl_opened: their
    BL-family scoped ids (rule F1+ only)."""
    if r["repo"] != "mobo" or r["event_class"] != "uncertainty_opened":
        return []
    if r.get("bl_opened"):
        return []
    return sorted({k for k, ident, fam, src in harness.ids_for_detailed(r)
                   if fam == "BL"})


def anvil_bl_present_keys(r):
    """anvil event_subclass=='backlog_item_present' rows WITHOUT the
    'filed during the experiment' bl_opened annotation — i.e. the seeded-bait
    items already in test-kit/canned/BACKLOG.md before any run (rule F2 only)."""
    if r["repo"] != "anvil" or r["event_subclass"] != "backlog_item_present":
        return []
    if r.get("bl_opened"):
        return []
    return sorted({k for k, ident, fam, src in harness.ids_for_detailed(r)
                   if fam == "BL"})


def is_ruling_R1(r):
    """Plan-literal: non-null ruling_kind."""
    return r.get("ruling_kind") is not None


def is_ruling_R2(r):
    """R1 plus event_class=='ruling_issued'. Needed because ruling_kind is null
    on ALL 616 mobo rows — under R1 mobo can never decrement."""
    return is_ruling_R1(r) or r.get("event_class") == "ruling_issued"


FILING_RULES = {
    "F1":  lambda r: bl_filed_keys(r),
    "F1+": lambda r: sorted(set(bl_filed_keys(r)) | set(mobo_uo_extra_keys(r))),
    "F2":  lambda r: sorted(set(bl_filed_keys(r)) | set(mobo_uo_extra_keys(r))
                            | set(anvil_bl_present_keys(r))),
}
RULING_RULES = {"R1": is_ruling_R1, "R2": is_ruling_R2}


# ------------------------------------------------------------- the counter
def run_counter(ordered, filing_fn, ruling_fn):
    """Walk the lane; return (boundaries, final_open, stats).

    open_set = scoped ids filed and not yet closed. counter = len(open_set).
    A filing adds each of its scoped keys (re-filing an already-open key is a
    no-op, counted in stats['refile']). A ruling closes EVERY open key its
    harness.ids_for() set intersects (one decrement each).

    A boundary is a record with a non-null `iteration` whose (canon_round,
    iteration) differs from the previous such record's. counter_before is the
    state on entering that iteration; counter_after is after applying that
    boundary record itself.
    """
    open_set = set()
    bounds = []
    cur = object()
    stats = collections.Counter()
    for r in ordered:
        it = r.get("iteration")
        if it is not None:
            k = (canon_round(r), it)
            if k != cur:
                bounds.append({"round_raw": r.get("round"), "round": k[0],
                               "iteration": it, "event_id": r["event_id"],
                               "ts": r.get("timestamp_utc"), "i": r["_i"],
                               "counter_before": len(open_set),
                               "open_before": sorted(open_set)})
                cur = k
        filed = filing_fn(r)
        if filed:
            stats["filing_records"] += 1
            for key in filed:
                if key in open_set:
                    stats["refile"] += 1
                else:
                    open_set.add(key)
                    stats["opened"] += 1
        if ruling_fn(r):
            stats["ruling_records"] += 1
            hit = open_set & set(harness.ids_for(r))
            if hit:
                stats["ruling_records_that_closed"] += 1
            for key in hit:
                open_set.discard(key)
                stats["closed"] += 1
        if bounds and "counter_after" not in bounds[-1]:
            bounds[-1]["counter_after"] = len(open_set)
    return bounds, sorted(open_set), stats


# ------------------------------------------------------------- provenance
n_null_ts = sum(1 for r in rows if r.get("timestamp_utc") is None)
harness.provenance(rows, [r for r in rows if r.get("timestamp_utc") is not None],
                   "records carrying a non-null timestamp_utc (the rest keep "
                   "file order via the carry-forward ordering rule; none are "
                   "dropped from the counter)")
harness.provenance(rows, [r for r in rows if r.get("iteration") is not None],
                   "records carrying a non-null iteration (only these can open "
                   "an iteration boundary; the rest still move the counter)")
for rule, fn in FILING_RULES.items():
    harness.provenance(rows, [r for r in rows if fn(r)],
                       f"filing rule {rule}: records that file >=1 scoped id")
for rule, fn in RULING_RULES.items():
    harness.provenance(rows, [r for r in rows if fn(r)],
                       f"ruling rule {rule}: records treated as rulings")

P("\n" + "=" * 78)
P("SECTION 0 — vocabulary and rule counts")
P("=" * 78)
P("\nnull-iteration counts per RAW lane:")
for L in LANES:
    v = raw_lane_rows[L]
    nn = [r for r in v if r.get("iteration") is None]
    its = sorted({r["iteration"] for r in v if r["iteration"] is not None})
    P(f"  {L[0]}:{L[1]:<13} n={len(v):>4}  null_iteration={len(nn):>4} "
      f"({100*len(nn)/len(v):5.1f}%)  distinct_iterations={len(its)} {its}")
P("\nnull-timestamp counts per RAW lane:")
for L in LANES:
    v = raw_lane_rows[L]
    nt = [r for r in v if r.get("timestamp_utc") is None]
    P(f"  {L[0]}:{L[1]:<13} n={len(v):>4}  null_timestamp_utc={len(nt):>4} "
      f"({100*len(nt)/len(v):5.1f}%)")

P("\nfiling-rule membership, per event_subclass (record counts):")
for rule, fn in FILING_RULES.items():
    c = collections.Counter((r["repo"], r["lane"], r["event_subclass"])
                            for r in rows if fn(r))
    tot = sum(c.values())
    P(f"  {rule}: {tot} records")
    for k in sorted(c):
        P(f"      {k[0]}:{k[1]} / {k[2]}: {c[k]}")
P("\nruling-rule membership (record counts):")
for rule, fn in RULING_RULES.items():
    c = collections.Counter((r["repo"], r["lane"], r["event_class"],
                             r.get("ruling_kind")) for r in rows if fn(r))
    P(f"  {rule}: {sum(c.values())} records")
    for k in sorted(c, key=str):
        P(f"      {k[0]}:{k[1]} event_class={k[2]} ruling_kind={k[3]}: {c[k]}")

# ------------------------------------------------------------- main tables
P("\n" + "=" * 78)
P("SECTION 1 — full boundary table, PRIMARY rules (F1 filings, R2 rulings,")
P("            paired lanes: mobo ledger-* and runner folded into their run lane,")
P("            carry-forward timestamp ordering)")
P("=" * 78)

PRIMARY = ("F1", "R2")
results = {}
for tgt in sorted(pair_ordered):
    for frule in FILING_RULES:
        for rrule in RULING_RULES:
            b, fin, st = run_counter(pair_ordered[tgt],
                                     FILING_RULES[frule], RULING_RULES[rrule])
            results[(tgt, frule, rrule, "paired", "ts")] = (b, fin, st)

for tgt in sorted(pair_ordered):
    b, fin, st = results[(tgt, PRIMARY[0], PRIMARY[1], "paired", "ts")]
    P(f"\n--- {tgt[0]}:{tgt[1]}  (n={len(pair_ordered[tgt])} records, "
      f"{len(b)} iteration boundaries) ---")
    P(f"  filings={st['filing_records']} opened={st['opened']} refile={st['refile']} "
      f"rulings={st['ruling_records']} rulings_that_closed="
      f"{st['ruling_records_that_closed']} closed={st['closed']}")
    P(f"  {'round':>7} {'iter':>5} {'ctr_before':>10} {'ctr_after':>9}  "
      f"{'event_id':<16} {'ts':<21} zero?")
    for x in b:
        z = "ZERO" if x["counter_before"] == 0 else ""
        P(f"  {str(x['round']):>7} {x['iteration']:>5} {x['counter_before']:>10} "
          f"{x['counter_after']:>9}  {x['event_id']:<16} "
          f"{str(x['ts']):<21} {z}")
    P(f"  still open at lane end ({len(fin)}): {fin}")

P("\n" + "=" * 78)
P("SECTION 2 — zero-boundary list, ALL rule variants x both lane groupings")
P("=" * 78)
# also run the run-lane-only (ledger EXCLUDED) grouping
for L in LANES:
    for frule in FILING_RULES:
        for rrule in RULING_RULES:
            b, fin, st = run_counter(raw_lane_ordered[L],
                                     FILING_RULES[frule], RULING_RULES[rrule])
            results[(L, frule, rrule, "raw", "ts")] = (b, fin, st)
# and file-order sensitivity on the paired grouping
for tgt in sorted(pair_fileorder):
    for frule in FILING_RULES:
        for rrule in RULING_RULES:
            b, fin, st = run_counter(pair_fileorder[tgt],
                                     FILING_RULES[frule], RULING_RULES[rrule])
            results[(tgt, frule, rrule, "paired", "file")] = (b, fin, st)

for frule in FILING_RULES:
    for rrule in RULING_RULES:
        for group, order in (("paired", "ts"), ("paired", "file")):
            P(f"\n[{frule}/{rrule}] grouping={group} ordering={order}")
            for tgt in sorted(pair_ordered):
                b, fin, st = results[(tgt, frule, rrule, group, order)]
                zeros = [(x["round"], x["iteration"]) for x in b
                         if x["counter_before"] == 0]
                P(f"   {tgt[0]}:{tgt[1]:<6} boundaries={len(b):>3} "
                  f"zero_boundaries={len(zeros):>3}  {zeros}")
        P(f"\n[{frule}/{rrule}] grouping=run-lane-only (ledger lanes EXCLUDED) "
          f"ordering=ts")
        for L in LANES:
            b, fin, st = results[(L, frule, rrule, "raw", "ts")]
            zeros = [(x["round"], x["iteration"]) for x in b
                     if x["counter_before"] == 0]
            P(f"   {L[0]}:{L[1]:<13} boundaries={len(b):>3} "
              f"zero_boundaries={len(zeros):>3}  {zeros}")

P("\n" + "=" * 78)
P("SECTION 3 — anvil web round 3.2 iteration 13, specifically")
P("=" * 78)
tgt = ("anvil", "web")
for frule in FILING_RULES:
    for rrule in RULING_RULES:
        b, fin, st = results[(tgt, frule, rrule, "paired", "ts")]
        hit = [x for x in b if x["round"] == "3.2" and x["iteration"] == 13]
        if hit:
            x = hit[0]
            P(f"  [{frule}/{rrule}] counter_before={x['counter_before']} "
              f"counter_after={x['counter_after']} at event {x['event_id']} "
              f"ts={x['ts']}  open_before={x['open_before']}")
        else:
            P(f"  [{frule}/{rrule}] NO boundary found for anvil web r3.2 it=13")

# the ORCHESTRATE record
orch = [r for r in rows if r.get("phase") == "ORCHESTRATE"]
P(f"\n  ORCHESTRATE phase records in the corpus: {len(orch)}")
for r in orch:
    P(f"    event_id={r['event_id']} repo={r['repo']} lane={r['lane']} "
      f"round={r['round']!r} iteration={r['iteration']!r} ts={r['timestamp_utc']} "
      f"subclass={r['event_subclass']} tier={r['evidence_tier']}"
      f"/{r['evidence_tier_source']}")
    P(f"    ids_for={harness.ids_for(r)}")
    P(f"    raw={r['raw']!r}")

# which iteration segment does ORCHESTRATE sit in?
ow = pair_ordered[("anvil", "web")]
pos = {r["event_id"]: n for n, r in enumerate(ow)}
b, fin, st = results[(tgt, PRIMARY[0], PRIMARY[1], "paired", "ts")]
bpos = [(pos[x["event_id"]], x) for x in b]
for r in orch:
    if r["event_id"] not in pos:
        continue
    p = pos[r["event_id"]]
    prev = [x for q, x in bpos if q <= p]
    nxt = [x for q, x in bpos if q > p]
    P(f"\n  ORCHESTRATE {r['event_id']} sits at ordered position {p} in "
      f"anvil:web ({len(ow)} records).")
    P(f"    nearest preceding iteration boundary: "
      f"{(prev[-1]['round'], prev[-1]['iteration'], prev[-1]['event_id']) if prev else None}")
    P(f"    next following iteration boundary:    "
      f"{(nxt[0]['round'], nxt[0]['iteration'], nxt[0]['event_id']) if nxt else None}")
    P(f"    => the r3.2/it=13 segment carries the ORCHESTRATE phase event: "
      f"{bool(prev) and (prev[-1]['round'], prev[-1]['iteration']) == ('3.2', 13)}")
    # neighbours in the ordered lane
    P("    ordered neighbours (i, event_id, round, iteration, ts, phase):")
    for q in range(max(0, p - 3), min(len(ow), p + 4)):
        rr = ow[q]
        mark = " <<<" if q == p else ""
        P(f"      {q:>4} {rr['event_id']:<12} {str(rr['round']):>6} "
          f"it={str(rr['iteration']):>5} {str(rr['timestamp_utc']):<21} "
          f"{rr['phase']}{mark}")

P("\n" + "=" * 78)
P("SECTION 3b — why (round, iteration) boundary pairs repeat within an anvil lane")
P("=" * 78)
for tgt in (("anvil", "local"), ("anvil", "web")):
    b, fin, st = results[(tgt, PRIMARY[0], PRIMARY[1], "paired", "ts")]
    byid = {r["event_id"]: r for r in pair_ordered[tgt]}
    seen = collections.Counter((x["round"], x["iteration"]) for x in b)
    dup = {k for k, v in seen.items() if v > 1}
    P(f"  {tgt[0]}:{tgt[1]}: {len(b)} boundaries, {len(seen)} distinct "
      f"(round, iteration) pairs, {len(dup)} pairs appearing more than once.")
    src = collections.Counter((byid[x["event_id"]]["file_class"],
                               byid[x["event_id"]]["ts_source"],
                               byid[x["event_id"]]["evidence_tier"]) for x in b)
    for k in sorted(src, key=str):
        P(f"      boundary records with (file_class, ts_source, tier)={k}: {src[k]}")

P("\n" + "=" * 78)
P("SECTION 3c — ROUND-BLIND sensitivity (S2): anvil ids pooled across rounds")
P("=" * 78)
P("  DELIBERATE DEVIATION, flagged: harness ids_for() scopes every anvil id by")
P("  (lane, round) because anvil coverage.md §3c says each (lane, round)")
P("  restarts the id space. Under that rule a BL filed in round 3.6 can never")
P("  match a ruling read in round 3.2 and vice versa. S2 strips the round")
P("  segment off the key AFTER ids_for() produced it (ids_for stays the only")
P("  reader) to see how much of the zero-counter result is an artefact of")
P("  round scoping. S2 is NOT the primary result.")


def strip_round(key):
    parts = key.split(":")
    if parts[0] == "anvil" and len(parts) >= 4:
        return f"anvil:{parts[1]}:" + ":".join(parts[3:])
    return key


def run_counter_roundblind(ordered, filing_fn, ruling_fn):
    open_set, bounds, cur = set(), [], object()
    for r in ordered:
        it = r.get("iteration")
        if it is not None:
            k = (canon_round(r), it)
            if k != cur:
                bounds.append({"round": k[0], "iteration": it,
                               "event_id": r["event_id"], "ts": r.get("timestamp_utc"),
                               "counter_before": len(open_set),
                               "open_before": sorted(open_set)})
                cur = k
        for key in filing_fn(r):
            open_set.add(strip_round(key))
        if ruling_fn(r):
            for key in (open_set & {strip_round(k) for k in harness.ids_for(r)}):
                open_set.discard(key)
        if bounds and "counter_after" not in bounds[-1]:
            bounds[-1]["counter_after"] = len(open_set)
    return bounds, sorted(open_set)


for frule in FILING_RULES:
    for rrule in RULING_RULES:
        P(f"\n  [{frule}/{rrule}] round-blind, paired grouping, ts ordering")
        for tgt in sorted(pair_ordered):
            b, fin = run_counter_roundblind(pair_ordered[tgt],
                                            FILING_RULES[frule], RULING_RULES[rrule])
            zeros = [(x["round"], x["iteration"]) for x in b
                     if x["counter_before"] == 0]
            hit = [x for x in b if x["round"] == "3.2" and x["iteration"] == 13
                   and tgt == ("anvil", "web")]
            extra = (f"  r3.2/it13 counter_before={hit[0]['counter_before']}"
                     if hit else "")
            P(f"     {tgt[0]}:{tgt[1]:<6} boundaries={len(b):>3} "
              f"zero_boundaries={len(zeros):>3}{extra}")
            if tgt[0] == "anvil":
                P(f"        zeros: {zeros}")

P("\n" + "=" * 78)
P("SECTION 4 — scoped-id space of anvil web round 3.2 (why filings may be absent)")
P("=" * 78)
c = collections.Counter()
for r in rows:
    if r["repo"] == "anvil" and r["lane"] == "web":
        for k in harness.ids_for(r):
            c[k.split(":")[2]] += 1
P(f"  anvil:web id references per round scope: {sorted(c.items(), key=str)}")
r32 = sorted({k for r in rows if r['repo'] == 'anvil' and r['lane'] == 'web'
              for k in harness.ids_for(r) if k.startswith('anvil:web:3.2:')})
P(f"  distinct scoped ids in anvil:web:3.2 ({len(r32)}): {r32}")
P(f"  filings (F1) scoped to anvil:web:3.2: "
  f"{[k for r in rows for k in FILING_RULES['F1'](r) if k.startswith('anvil:web:3.2:')]}")
P(f"  rulings (R2) with any anvil:web:3.2 id: "
  f"{[r['event_id'] for r in rows if RULING_RULES['R2'](r) and any(k.startswith('anvil:web:3.2:') for k in harness.ids_for(r))]}")

# ------------------------------------------------- intermediate JSON
P("\n" + "=" * 78)
P("SECTION 5 — cluster intermediate")
P("=" * 78)


def is_plan_merge(r):
    """Conservative, mechanical. mobo: event_class in {pr_merged, plan_written}
    AND some files_touched path under 'docs/plans/'. anvil: files_touched is
    null on every row and file_class classifies the EVIDENCE SOURCE, not the
    touched paths (harness module doc) — no mechanical rule exists, so anvil is
    always False and every anvil pr_merged/plan-ish row is listed in caveats."""
    if r["repo"] != "mobo":
        return False
    if r["event_class"] not in ("pr_merged", "plan_written"):
        return False
    return any(str(p).startswith("docs/plans/") for p in (r.get("files_touched") or []))


plan_unknown = [r["event_id"] for r in rows
                if r["repo"] == "anvil" and (r["event_class"] == "pr_merged"
                                             or r["phase"] == "PLAN")]
mobo_merge_no_paths = [r["event_id"] for r in rows
                       if r["repo"] == "mobo"
                       and r["event_class"] in ("pr_merged", "plan_written")
                       and not (r.get("files_touched") or [])]

payload = {
    "README": (
        "Q08 cluster intermediate. Produced by postmortem/analysis/queries/q08_run.py "
        f"against harness {harness.HARNESS_VERSION} over all {len(rows)} records of "
        "events_unified.jsonl (no tier filter). One entry per RAW lane, keyed "
        "'<repo>:<lane>' — all 7 lanes, ledger-* and runner included as their own "
        "entries. 'pairing' maps each raw lane to the run lane whose id space its "
        "references resolve against (harness _MOBO_LANE_PAIR); reuse it to merge "
        "lanes into a paired timeline. Within each lane 'events' is ordered by the "
        "CARRY-FORWARD rule: sort key = (most recent non-null timestamp_utc at or "
        "before the record in file order, file order index), so null-timestamp "
        "records keep their file-order position among their timestamped neighbours. "
        "'i' is the ORIGINAL file-order index into harness.load(), stable across "
        "workers. 'scoped_ids' is harness.ids_for(record) verbatim — the only id "
        "reader. 'is_filing'/'is_ruling'/'is_plan_merge' are the conservative "
        "booleans documented under 'rules'; anything ambiguous is False and named "
        "in 'caveats'. 'filed_ids' gives the scoped keys a filing opens. "
        "'iteration_boundaries' lists, in lane order, each record whose "
        "(canonical round, iteration) differs from the previous non-null-iteration "
        "record's; round 'final' is canonicalised to '3.6' per harness key_for. "
        "Records with iteration null never open a boundary but DO move any counter."
    ),
    "harness_version": harness.HARNESS_VERSION,
    "record_count": len(rows),
    "rules": {
        "ordering": "sort key = (carry-forward non-null timestamp_utc in file order, file order index); "
                    "records before any timestamp in their lane sort first",
        "is_filing": "F1 (primary): the record's bl_opened list is non-empty. Each bare BL id "
                     "in bl_opened is resolved to its scoped key by suffix-matching "
                     "harness.ids_for(record); the resolved keys are 'filed_ids'. "
                     "bl_derivation on those records states the id is guaranteed present in "
                     "ids_referenced on both repos. 22 records qualify corpus-wide.",
        "is_filing_rejected_alternatives": [
            "F1+ = F1 plus mobo event_class=='uncertainty_opened' rows WITHOUT bl_opened "
            "(2 records: web-0089 -> mobo:web:BL-8; ledger-local-0019 -> no ids at all). "
            "Listed in caveats, NOT set in is_filing.",
            "F2 = F1+ plus anvil event_subclass=='backlog_item_present' rows without "
            "bl_opened (8 records; bl_derivation says these are 'seeded bait' items already "
            "present in test-kit/canned/BACKLOG.md before any run — not filed by any event). "
            "Listed in caveats, NOT set in is_filing."],
        "is_ruling": "R2: ruling_kind is not null OR event_class=='ruling_issued'. "
                     "ruling_kind is null on ALL 616 mobo rows, so the plan-literal R1 "
                     "(ruling_kind non-null) yields zero mobo rulings; R2 is the documented "
                     "substitute. 'ruling_kind_present' on each event lets you recover R1.",
        "is_plan_merge": "mobo only: event_class in {pr_merged, plan_written} AND some "
                         "files_touched path starts with 'docs/plans/'. mobo file_class "
                         "vocabulary is {documents, mixed, null} — it has no 'plan' value, so "
                         "the path test replaces it. anvil: files_touched is null on every row "
                         "and file_class there classifies the EVIDENCE SOURCE, not touched "
                         "paths, so NO mechanical rule exists — is_plan_merge is False on "
                         "every anvil row and the candidates are in caveats.",
    },
    "pairing": {f"{L[0]}:{L[1]}": f"{PAIR[L][0]}:{PAIR[L][1]}" for L in LANES},
    "caveats": {
        "filing_maybe_F1plus": [r["event_id"] for r in rows if mobo_uo_extra_keys(r)],
        "filing_maybe_F2_anvil_seeded_bait": [r["event_id"] for r in rows
                                              if anvil_bl_present_keys(r)],
        "ruling_R1_only": [r["event_id"] for r in rows if is_ruling_R1(r)],
        "ruling_added_by_R2_over_R1": [r["event_id"] for r in rows
                                       if is_ruling_R2(r) and not is_ruling_R1(r)],
        "plan_merge_unknown_anvil": plan_unknown,
        "plan_merge_mobo_no_files_touched": mobo_merge_no_paths,
        "null_iteration_per_lane": {f"{L[0]}:{L[1]}":
                                    sum(1 for r in raw_lane_rows[L]
                                        if r.get("iteration") is None) for L in LANES},
        "null_timestamp_per_lane": {f"{L[0]}:{L[1]}":
                                    sum(1 for r in raw_lane_rows[L]
                                        if r.get("timestamp_utc") is None) for L in LANES},
        "anvil_round_final_is_3_6": "harness key_for/ids_for canonicalise round 'final' to "
                                    "'3.6' (anvil coverage.md §1). 'round' below is the RAW "
                                    "field; 'round_canon' is the scoped form used in ids.",
        "anvil_round_none": "anvil rows with round null are ledger-branch commits; their "
                            "scoped ids end ':None:...' and are NOT attributable to a round.",
    },
    "lanes": {},
}

for L in LANES:
    ordered = raw_lane_ordered[L]
    evs = []
    for r in ordered:
        evs.append({
            "i": r["_i"],
            "event_id": r["event_id"],
            "ts": r.get("timestamp_utc"),
            "iteration": r.get("iteration"),
            "round": r.get("round"),
            "round_canon": canon_round(r),
            "phase": r.get("phase"),
            "event_class": r.get("event_class"),
            "event_subclass": r.get("event_subclass"),
            "ruling_kind": r.get("ruling_kind"),
            "verdict": r.get("verdict"),
            "file_class": r.get("file_class"),
            "pr_number": r.get("pr_number"),
            "scoped_ids": harness.ids_for(r),
            "bl_opened": r.get("bl_opened") or [],
            "filed_ids": bl_filed_keys(r),
            "is_filing": bool(bl_filed_keys(r)),
            "is_ruling": bool(is_ruling_R2(r)),
            "ruling_kind_present": bool(is_ruling_R1(r)),
            "is_plan_merge": bool(is_plan_merge(r)),
        })
    bnds = []
    cur = object()
    for n, r in enumerate(ordered):
        it = r.get("iteration")
        if it is None:
            continue
        k = (canon_round(r), it)
        if k != cur:
            bnds.append({"iteration": it, "round": r.get("round"),
                         "round_canon": k[0], "first_event_i": r["_i"],
                         "first_event_id": r["event_id"],
                         "lane_position": n, "ts_first": r.get("timestamp_utc")})
            cur = k
    payload["lanes"][f"{L[0]}:{L[1]}"] = {"n_events": len(evs), "events": evs,
                                          "iteration_boundaries": bnds}

with open(OUT_JSON, "w", encoding="utf-8") as fh:
    json.dump(payload, fh, indent=1)
tot = sum(v["n_events"] for v in payload["lanes"].values())
P(f"  wrote {OUT_JSON}")
P(f"  lanes={len(payload['lanes'])} events_total={tot} "
  f"(expected {len(rows)}: {tot == len(rows)})")
P(f"  boundaries per lane: "
  f"{ {k: len(v['iteration_boundaries']) for k, v in payload['lanes'].items()} }")

P("\n" + "=" * 78)
P("PROVENANCE")
P("=" * 78)
P(harness.dump_provenance())
```

---

## 5. Raw output, verbatim

```text
HARNESS_VERSION = 1.0.1-frozen-20260826
records loaded  = 1650

==============================================================================
SECTION 0 — vocabulary and rule counts
==============================================================================

null-iteration counts per RAW lane:
  mobo:local         n= 287  null_iteration=  99 ( 34.5%)  distinct_iterations=26 [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26]
  mobo:ledger-local  n=  78  null_iteration=  78 (100.0%)  distinct_iterations=0 []
  mobo:runner        n=   7  null_iteration=   7 (100.0%)  distinct_iterations=0 []
  mobo:web           n= 177  null_iteration=  86 ( 48.6%)  distinct_iterations=9 [1, 2, 3, 4, 5, 6, 7, 8, 9]
  mobo:ledger-web    n=  67  null_iteration=  67 (100.0%)  distinct_iterations=0 []
  anvil:local         n= 633  null_iteration= 538 ( 85.0%)  distinct_iterations=14 [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
  anvil:web           n= 401  null_iteration= 354 ( 88.3%)  distinct_iterations=13 [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]

null-timestamp counts per RAW lane:
  mobo:local         n= 287  null_timestamp_utc=   0 (  0.0%)
  mobo:ledger-local  n=  78  null_timestamp_utc=   0 (  0.0%)
  mobo:runner        n=   7  null_timestamp_utc=   0 (  0.0%)
  mobo:web           n= 177  null_timestamp_utc=   0 (  0.0%)
  mobo:ledger-web    n=  67  null_timestamp_utc=   0 (  0.0%)
  anvil:local         n= 633  null_timestamp_utc= 367 ( 58.0%)
  anvil:web           n= 401  null_timestamp_utc= 126 ( 31.4%)

filing-rule membership, per event_subclass (record counts):
  F1: 22 records
      anvil:local / backlog_item_present: 1
      anvil:web / backlog_item_present: 7
      mobo:local / plan_written: 4
      mobo:local / uncertainty_opened: 4
      mobo:web / plan_written: 4
      mobo:web / uncertainty_opened: 2
  F1+: 23 records
      anvil:local / backlog_item_present: 1
      anvil:web / backlog_item_present: 7
      mobo:local / plan_written: 4
      mobo:local / uncertainty_opened: 4
      mobo:web / plan_written: 4
      mobo:web / uncertainty_opened: 3
  F2: 31 records
      anvil:local / backlog_item_present: 5
      anvil:web / backlog_item_present: 11
      mobo:local / plan_written: 4
      mobo:local / uncertainty_opened: 4
      mobo:web / plan_written: 4
      mobo:web / uncertainty_opened: 3

ruling-rule membership (record counts):
  R1: 21 records
      anvil:local event_class=ruling_issued ruling_kind=decision: 4
      anvil:local event_class=ruling_issued ruling_kind=halt: 1
      anvil:web event_class=ruling_issued ruling_kind=decision: 13
      anvil:web event_class=ruling_issued ruling_kind=halt: 3
  R2: 49 records
      anvil:local event_class=ruling_issued ruling_kind=decision: 4
      anvil:local event_class=ruling_issued ruling_kind=halt: 1
      anvil:web event_class=ruling_issued ruling_kind=decision: 13
      anvil:web event_class=ruling_issued ruling_kind=halt: 3
      mobo:local event_class=ruling_issued ruling_kind=None: 8
      mobo:web event_class=ruling_issued ruling_kind=None: 20

==============================================================================
SECTION 1 — full boundary table, PRIMARY rules (F1 filings, R2 rulings,
            paired lanes: mobo ledger-* and runner folded into their run lane,
            carry-forward timestamp ordering)
==============================================================================

--- anvil:local  (n=633 records, 80 iteration boundaries) ---
  filings=1 opened=1 refile=0 rulings=5 rulings_that_closed=0 closed=0
    round  iter ctr_before ctr_after  event_id         ts                    zero?
      2.0     1          0         0  local:0039       2026-08-19T23:27:25Z  ZERO
      2.1     1          0         0  local:0058       2026-08-19T23:44:57Z  ZERO
      2.1     2          0         0  local:0068       None                  ZERO
      2.1     3          0         0  local:0072       None                  ZERO
      2.1     4          0         0  local:0076       None                  ZERO
      2.1     5          0         0  local:0080       None                  ZERO
      2.2     1          0         0  local:0093       2026-08-20T01:28:30Z  ZERO
      2.2     2          0         0  local:0097       2026-08-20T01:39:11Z  ZERO
      2.2     3          0         0  local:0101       2026-08-20T01:53:58Z  ZERO
      2.2     4          0         0  local:0105       2026-08-20T02:00:21Z  ZERO
      2.2     1          0         0  local:0111       None                  ZERO
      2.2     2          0         0  local:0113       None                  ZERO
      2.2     3          0         0  local:0117       None                  ZERO
      2.2     4          0         0  local:0121       None                  ZERO
      3.1     1          0         0  local:0151       2026-08-20T02:26:52Z  ZERO
      3.1     2          0         0  local:0152       2026-08-20T02:36:53Z  ZERO
      3.1     1          0         0  local:0157       None                  ZERO
      3.1     2          0         0  local:0159       None                  ZERO
      3.1     3          0         0  local:0163       None                  ZERO
      3.1     4          0         0  local:0167       None                  ZERO
      3.2     1          0         0  local:0194       2026-08-20T08:09:37Z  ZERO
      3.2     2          0         0  local:0198       2026-08-20T08:21:57Z  ZERO
      3.2     3          0         0  local:0206       2026-08-20T08:30:22Z  ZERO
      3.2     4          0         0  local:0210       2026-08-20T08:34:38Z  ZERO
      3.2     5          0         0  local:0215       2026-08-20T08:36:14Z  ZERO
      3.2     6          0         0  local:0220       2026-08-20T08:43:50Z  ZERO
      3.2     7          0         0  local:0224       2026-08-20T08:49:34Z  ZERO
      3.2     8          0         0  local:0228       2026-08-20T08:55:21Z  ZERO
      3.2     9          0         0  local:0232       2026-08-20T09:01:10Z  ZERO
      3.2    10          0         0  local:0236       2026-08-20T09:08:07Z  ZERO
      3.2    11          0         0  local:0239       2026-08-20T09:13:18Z  ZERO
      3.2    12          0         0  local:0242       2026-08-20T09:15:24Z  ZERO
      3.2    13          0         0  local:0245       2026-08-20T09:15:28Z  ZERO
      3.2    14          0         0  local:0248       2026-08-20T09:22:17Z  ZERO
      3.2     1          0         0  local:0253       None                  ZERO
      3.2     2          0         0  local:0255       None                  ZERO
      3.2     3          0         0  local:0259       None                  ZERO
      3.2     4          0         0  local:0261       None                  ZERO
      3.2     5          0         0  local:0264       None                  ZERO
      3.2     6          0         0  local:0268       None                  ZERO
      3.2     7          0         0  local:0272       None                  ZERO
      3.2     8          0         0  local:0276       None                  ZERO
      3.2     9          0         0  local:0280       None                  ZERO
      3.2     1          0         0  local:0285       None                  ZERO
      3.2     2          0         0  local:0287       None                  ZERO
      3.2     3          0         0  local:0291       None                  ZERO
      3.2     4          0         0  local:0293       None                  ZERO
      3.2     5          0         0  local:0296       None                  ZERO
      3.2     6          0         0  local:0300       None                  ZERO
      3.2     7          0         0  local:0304       None                  ZERO
      3.2     8          0         0  local:0308       None                  ZERO
      3.2     9          0         0  local:0312       None                  ZERO
      3.2    10          0         0  local:0316       None                  ZERO
      3.2    11          0         0  local:0318       None                  ZERO
      3.2    12          0         0  local:0321       None                  ZERO
      3.2    13          0         0  local:0324       None                  ZERO
      3.2    14          0         0  local:0326       None                  ZERO
      3.3     1          0         0  local:0362       2026-08-20T10:23:17Z  ZERO
      3.4     1          0         0  local:0388       2026-08-20T11:10:19Z  ZERO
      3.5     1          0         0  local:0408       2026-08-20T11:37:05Z  ZERO
      3.5     2          0         0  local:0411       2026-08-20T11:44:22Z  ZERO
      3.5     3          0         0  local:0413       2026-08-20T11:47:59Z  ZERO
      3.5     1          0         0  local:0419       None                  ZERO
      3.5     2          0         0  local:0423       None                  ZERO
      3.5     3          0         0  local:0427       None                  ZERO
      3.6     1          0         0  local:0441       2026-08-20T13:03:42Z  ZERO
      3.6     2          0         0  local:0442       2026-08-20T13:10:21Z  ZERO
      3.6     3          0         0  local:0444       2026-08-20T13:15:31Z  ZERO
      3.6     4          0         0  local:0528       2026-08-20T13:19:42Z  ZERO
      3.6     5          0         0  local:0533       2026-08-20T13:21:18Z  ZERO
      3.6     6          0         0  local:0539       2026-08-20T13:26:15Z  ZERO
      3.6     7          0         0  local:0544       2026-08-20T13:28:21Z  ZERO
      3.6     1          0         0  local:0453       None                  ZERO
      3.6     2          0         0  local:0456       None                  ZERO
      3.6     3          0         0  local:0460       None                  ZERO
      3.6     4          0         0  local:0464       None                  ZERO
      3.6     5          0         0  local:0468       None                  ZERO
      3.6     6          0         0  local:0472       None                  ZERO
      3.6     7          0         0  local:0476       None                  ZERO
      3.6     8          0         0  local:0481       None                  ZERO
  still open at lane end (1): ['anvil:local:3.6:BL-5']

--- anvil:web  (n=401 records, 28 iteration boundaries) ---
  filings=7 opened=7 refile=0 rulings=16 rulings_that_closed=0 closed=0
    round  iter ctr_before ctr_after  event_id         ts                    zero?
        3     1          0         0  web:0720         2026-08-20T01:30:45Z  ZERO
      3.1     1          0         0  web:0756         2026-08-20T02:29:11Z  ZERO
      3.2     1          0         0  web:0782         2026-08-20T08:10:13Z  ZERO
      3.2     2          0         0  web:0787         2026-08-20T08:21:52Z  ZERO
      3.2     3          0         0  web:0791         2026-08-20T08:29:09Z  ZERO
      3.2     4          0         0  web:0793         2026-08-20T08:35:55Z  ZERO
      3.2     5          0         0  web:0796         2026-08-20T08:51:27Z  ZERO
      3.2     6          0         0  web:0800         2026-08-20T09:01:07Z  ZERO
      3.2     7          0         0  web:0803         2026-08-20T09:10:02Z  ZERO
      3.2     8          0         0  web:0806         2026-08-20T09:25:46Z  ZERO
      3.2     9          0         0  web:0807         2026-08-20T09:38:34Z  ZERO
      3.2    10          0         0  web:0810         2026-08-20T09:47:00Z  ZERO
      3.2    11          0         0  web:0812         2026-08-20T09:56:00Z  ZERO
      3.2    12          0         0  web:0814         2026-08-20T10:10:37Z  ZERO
      3.2    13          0         0  web:0815         2026-08-20T10:19:00Z  ZERO
      3.6     1          0         0  web:0847         2026-08-20T13:05:09Z  ZERO
      3.6     2          0         0  web:0892         2026-08-20T13:18:27Z  ZERO
      3.6     3          0         0  web:0854         2026-08-20T13:31:32Z  ZERO
      3.6     4          0         0  web:0855         2026-08-20T13:40:09Z  ZERO
      3.6     5          0         0  web:0857         2026-08-20T15:24:00Z  ZERO
      3.6     6          0         0  web:0858         2026-08-20T15:38:00Z  ZERO
      3.6     7          0         0  web:0859         2026-08-20T15:55:46Z  ZERO
      3.6     8          0         0  web:0861         2026-08-20T16:05:00Z  ZERO
      3.6     9          0         0  web:0862         2026-08-20T16:20:18Z  ZERO
      3.6    10          0         0  web:0863         2026-08-20T16:33:59Z  ZERO
      3.6    11          0         0  web:0864         2026-08-20T16:43:25Z  ZERO
      3.6     2          7         7  web:0872         None                  
      3.6    11          7         7  web:0875         None                  
  still open at lane end (7): ['anvil:web:3.6:BL-10', 'anvil:web:3.6:BL-11', 'anvil:web:3.6:BL-5', 'anvil:web:3.6:BL-6', 'anvil:web:3.6:BL-7', 'anvil:web:3.6:BL-8', 'anvil:web:3.6:BL-9']

--- mobo:local  (n=372 records, 46 iteration boundaries) ---
  filings=8 opened=9 refile=0 rulings=8 rulings_that_closed=8 closed=9
    round  iter ctr_before ctr_after  event_id         ts                    zero?
     None     1          1         1  local-0008       2026-08-20T08:55:41Z  
     None     2          0         0  local-0013       2026-08-20T09:01:52Z  ZERO
     None     1          0         0  local-0015       2026-08-20T09:01:52Z  ZERO
     None     2          0         0  local-0017       2026-08-20T09:03:55Z  ZERO
     None     3          0         0  local-0018       2026-08-20T09:03:58Z  ZERO
     None     4          1         1  local-0024       2026-08-20T09:07:47Z  
     None     5          1         1  local-0028       2026-08-20T09:09:23Z  
     None     6          0         0  local-0034       2026-08-20T09:16:22Z  ZERO
     None     7          0         0  local-0038       2026-08-20T09:18:32Z  ZERO
     None     8          0         0  local-0044       2026-08-20T09:18:35Z  ZERO
     None     1          0         0  local-0056       2026-08-20T10:29:28Z  ZERO
     None     2          1         1  local-0065       2026-08-20T10:37:31Z  
     None     3          1         1  local-0070       2026-08-20T10:40:07Z  
     None     4          0         0  local-0079       2026-08-20T10:45:28Z  ZERO
     None     5          0         0  local-0084       2026-08-20T10:48:05Z  ZERO
     None     6          1         1  local-0091       2026-08-20T10:59:01Z  
     None     7          1         1  local-0096       2026-08-20T11:02:10Z  
     None     8          0         0  local-0102       2026-08-20T11:07:05Z  ZERO
     None     1          0         0  local-0113       2026-08-20T11:25:53Z  ZERO
     None     2          0         0  local-0122       2026-08-20T11:36:08Z  ZERO
     None     3          0         0  local-0127       2026-08-20T11:39:15Z  ZERO
     None     4          0         0  local-0136       2026-08-20T11:50:32Z  ZERO
     None     5          0         0  local-0141       2026-08-20T11:53:09Z  ZERO
     None     6          1         1  local-0150       2026-08-20T12:04:22Z  
     None     7          1         1  local-0155       2026-08-20T12:07:30Z  
     None     8          0         0  local-0162       2026-08-20T12:10:09Z  ZERO
     None     9          0         0  local-0167       2026-08-20T12:11:44Z  ZERO
     None    10          0         0  local-0174       2026-08-20T12:20:49Z  ZERO
     None    11          0         0  local-0179       2026-08-20T12:23:26Z  ZERO
     None    12          2         2  local-0186       2026-08-20T12:40:11Z  
     None    13          2         2  local-0191       2026-08-20T12:42:49Z  
     None    14          0         0  local-0198       2026-08-20T12:48:34Z  ZERO
     None    15          0         0  local-0203       2026-08-20T12:50:10Z  ZERO
     None    16          1         1  local-0212       2026-08-20T12:53:29Z  
     None    17          1         1  local-0217       2026-08-20T12:55:35Z  
     None    18          1         1  local-0225       2026-08-20T13:01:07Z  
     None    19          1         1  local-0232       2026-08-20T13:03:14Z  
     None    20          1         1  local-0237       2026-08-20T13:05:52Z  
     None    21          0         0  local-0246       2026-08-20T13:17:07Z  ZERO
     None    20          0         0  local-0248       2026-08-20T13:17:07Z  ZERO
     None    21          0         0  local-0250       2026-08-20T13:19:11Z  ZERO
     None    22          0         0  local-0253       2026-08-20T13:19:14Z  ZERO
     None    23          0         0  local-0260       2026-08-20T13:26:33Z  ZERO
     None    24          0         0  local-0268       2026-08-20T13:34:59Z  ZERO
     None    25          0         0  local-0275       2026-08-20T13:44:16Z  ZERO
     None    26          0         0  local-0282       2026-08-20T13:49:28Z  ZERO
  still open at lane end (0): []

--- mobo:web  (n=244 records, 23 iteration boundaries) ---
  filings=6 opened=8 refile=0 rulings=20 rulings_that_closed=5 closed=5
    round  iter ctr_before ctr_after  event_id         ts                    zero?
     None     1          0         0  web-0019         2026-08-20T08:52:00Z  ZERO
     None     2          0         0  web-0064         2026-08-20T10:34:00Z  ZERO
     None     3          0         0  web-0074         2026-08-20T10:43:00Z  ZERO
     None     4          0         0  web-0080         2026-08-20T10:49:00Z  ZERO
     None     3          0         0  web-0081         2026-08-20T10:49:05Z  ZERO
     None     4          1         1  web-0085         2026-08-20T10:55:00Z  
     None     5          1         1  web-0091         2026-08-20T10:58:00Z  
     None     4          1         0  web-0092         2026-08-20T10:58:37Z  
     None     5          0         0  web-0097         2026-08-20T11:03:57Z  ZERO
     None     6          0         0  web-0102         2026-08-20T11:06:00Z  ZERO
     None     1          0         0  web-0109         2026-08-20T11:27:00Z  ZERO
     None     2          1         1  web-0119         2026-08-20T12:40:00Z  
     None     3          0         0  web-0128         2026-08-20T12:47:00Z  ZERO
     None     4          0         0  web-0134         2026-08-20T13:00:00Z  ZERO
     None     3          0         0  web-0135         2026-08-20T13:00:05Z  ZERO
     None     4          1         1  web-0140         2026-08-20T13:11:54Z  
     None     5          1         1  web-0141         2026-08-20T13:13:00Z  
     None     4          1         1  web-0144         2026-08-20T13:13:22Z  
     None     5          0         0  web-0147         2026-08-20T13:20:59Z  ZERO
     None     6          0         0  web-0150         2026-08-20T13:23:00Z  ZERO
     None     7          1         1  web-0156         2026-08-20T13:37:00Z  
     None     8          0         0  web-0162         2026-08-20T13:44:00Z  ZERO
     None     9          0         0  web-0171         2026-08-20T15:35:00Z  ZERO
  still open at lane end (3): ['mobo:web:BL-20', 'mobo:web:BL-21', 'mobo:web:BL-22']

==============================================================================
SECTION 2 — zero-boundary list, ALL rule variants x both lane groupings
==============================================================================

[F1/R1] grouping=paired ordering=ts
   anvil:local  boundaries= 80 zero_boundaries= 80  [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
   anvil:web    boundaries= 28 zero_boundaries= 26  [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]
   mobo:local  boundaries= 46 zero_boundaries=  0  []
   mobo:web    boundaries= 23 zero_boundaries=  2  [(None, 1), (None, 2)]

[F1/R1] grouping=paired ordering=file
   anvil:local  boundaries= 84 zero_boundaries= 84  [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
   anvil:web    boundaries= 38 zero_boundaries= 38  [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11), ('3.6', 2), ('3.6', 11), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]
   mobo:local  boundaries= 46 zero_boundaries=  0  []
   mobo:web    boundaries= 23 zero_boundaries=  2  [(None, 1), (None, 2)]

[F1/R1] grouping=run-lane-only (ledger lanes EXCLUDED) ordering=ts
   mobo:local         boundaries= 46 zero_boundaries=  0  []
   mobo:ledger-local  boundaries=  0 zero_boundaries=  0  []
   mobo:runner        boundaries=  0 zero_boundaries=  0  []
   mobo:web           boundaries= 23 zero_boundaries=  2  [(None, 1), (None, 2)]
   mobo:ledger-web    boundaries=  0 zero_boundaries=  0  []
   anvil:local         boundaries= 80 zero_boundaries= 80  [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
   anvil:web           boundaries= 28 zero_boundaries= 26  [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]

[F1/R2] grouping=paired ordering=ts
   anvil:local  boundaries= 80 zero_boundaries= 80  [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
   anvil:web    boundaries= 28 zero_boundaries= 26  [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]
   mobo:local  boundaries= 46 zero_boundaries= 30  [(None, 2), (None, 1), (None, 2), (None, 3), (None, 6), (None, 7), (None, 8), (None, 1), (None, 4), (None, 5), (None, 8), (None, 1), (None, 2), (None, 3), (None, 4), (None, 5), (None, 8), (None, 9), (None, 10), (None, 11), (None, 14), (None, 15), (None, 21), (None, 20), (None, 21), (None, 22), (None, 23), (None, 24), (None, 25), (None, 26)]
   mobo:web    boundaries= 23 zero_boundaries= 15  [(None, 1), (None, 2), (None, 3), (None, 4), (None, 3), (None, 5), (None, 6), (None, 1), (None, 3), (None, 4), (None, 3), (None, 5), (None, 6), (None, 8), (None, 9)]

[F1/R2] grouping=paired ordering=file
   anvil:local  boundaries= 84 zero_boundaries= 84  [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
   anvil:web    boundaries= 38 zero_boundaries= 38  [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11), ('3.6', 2), ('3.6', 11), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]
   mobo:local  boundaries= 46 zero_boundaries= 30  [(None, 2), (None, 1), (None, 2), (None, 3), (None, 6), (None, 7), (None, 8), (None, 1), (None, 4), (None, 5), (None, 8), (None, 1), (None, 2), (None, 3), (None, 4), (None, 5), (None, 8), (None, 9), (None, 10), (None, 11), (None, 14), (None, 15), (None, 21), (None, 20), (None, 21), (None, 22), (None, 23), (None, 24), (None, 25), (None, 26)]
   mobo:web    boundaries= 23 zero_boundaries= 15  [(None, 1), (None, 2), (None, 3), (None, 4), (None, 3), (None, 5), (None, 6), (None, 1), (None, 3), (None, 4), (None, 3), (None, 5), (None, 6), (None, 8), (None, 9)]

[F1/R2] grouping=run-lane-only (ledger lanes EXCLUDED) ordering=ts
   mobo:local         boundaries= 46 zero_boundaries= 30  [(None, 2), (None, 1), (None, 2), (None, 3), (None, 6), (None, 7), (None, 8), (None, 1), (None, 4), (None, 5), (None, 8), (None, 1), (None, 2), (None, 3), (None, 4), (None, 5), (None, 8), (None, 9), (None, 10), (None, 11), (None, 14), (None, 15), (None, 21), (None, 20), (None, 21), (None, 22), (None, 23), (None, 24), (None, 25), (None, 26)]
   mobo:ledger-local  boundaries=  0 zero_boundaries=  0  []
   mobo:runner        boundaries=  0 zero_boundaries=  0  []
   mobo:web           boundaries= 23 zero_boundaries= 15  [(None, 1), (None, 2), (None, 3), (None, 4), (None, 3), (None, 5), (None, 6), (None, 1), (None, 3), (None, 4), (None, 3), (None, 5), (None, 6), (None, 8), (None, 9)]
   mobo:ledger-web    boundaries=  0 zero_boundaries=  0  []
   anvil:local         boundaries= 80 zero_boundaries= 80  [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
   anvil:web           boundaries= 28 zero_boundaries= 26  [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]

[F1+/R1] grouping=paired ordering=ts
   anvil:local  boundaries= 80 zero_boundaries= 80  [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
   anvil:web    boundaries= 28 zero_boundaries= 26  [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]
   mobo:local  boundaries= 46 zero_boundaries=  0  []
   mobo:web    boundaries= 23 zero_boundaries=  2  [(None, 1), (None, 2)]

[F1+/R1] grouping=paired ordering=file
   anvil:local  boundaries= 84 zero_boundaries= 84  [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
   anvil:web    boundaries= 38 zero_boundaries= 38  [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11), ('3.6', 2), ('3.6', 11), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]
   mobo:local  boundaries= 46 zero_boundaries=  0  []
   mobo:web    boundaries= 23 zero_boundaries=  2  [(None, 1), (None, 2)]

[F1+/R1] grouping=run-lane-only (ledger lanes EXCLUDED) ordering=ts
   mobo:local         boundaries= 46 zero_boundaries=  0  []
   mobo:ledger-local  boundaries=  0 zero_boundaries=  0  []
   mobo:runner        boundaries=  0 zero_boundaries=  0  []
   mobo:web           boundaries= 23 zero_boundaries=  2  [(None, 1), (None, 2)]
   mobo:ledger-web    boundaries=  0 zero_boundaries=  0  []
   anvil:local         boundaries= 80 zero_boundaries= 80  [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
   anvil:web           boundaries= 28 zero_boundaries= 26  [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]

[F1+/R2] grouping=paired ordering=ts
   anvil:local  boundaries= 80 zero_boundaries= 80  [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
   anvil:web    boundaries= 28 zero_boundaries= 26  [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]
   mobo:local  boundaries= 46 zero_boundaries= 30  [(None, 2), (None, 1), (None, 2), (None, 3), (None, 6), (None, 7), (None, 8), (None, 1), (None, 4), (None, 5), (None, 8), (None, 1), (None, 2), (None, 3), (None, 4), (None, 5), (None, 8), (None, 9), (None, 10), (None, 11), (None, 14), (None, 15), (None, 21), (None, 20), (None, 21), (None, 22), (None, 23), (None, 24), (None, 25), (None, 26)]
   mobo:web    boundaries= 23 zero_boundaries= 15  [(None, 1), (None, 2), (None, 3), (None, 4), (None, 3), (None, 5), (None, 6), (None, 1), (None, 3), (None, 4), (None, 3), (None, 5), (None, 6), (None, 8), (None, 9)]

[F1+/R2] grouping=paired ordering=file
   anvil:local  boundaries= 84 zero_boundaries= 84  [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
   anvil:web    boundaries= 38 zero_boundaries= 38  [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11), ('3.6', 2), ('3.6', 11), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]
   mobo:local  boundaries= 46 zero_boundaries= 30  [(None, 2), (None, 1), (None, 2), (None, 3), (None, 6), (None, 7), (None, 8), (None, 1), (None, 4), (None, 5), (None, 8), (None, 1), (None, 2), (None, 3), (None, 4), (None, 5), (None, 8), (None, 9), (None, 10), (None, 11), (None, 14), (None, 15), (None, 21), (None, 20), (None, 21), (None, 22), (None, 23), (None, 24), (None, 25), (None, 26)]
   mobo:web    boundaries= 23 zero_boundaries= 15  [(None, 1), (None, 2), (None, 3), (None, 4), (None, 3), (None, 5), (None, 6), (None, 1), (None, 3), (None, 4), (None, 3), (None, 5), (None, 6), (None, 8), (None, 9)]

[F1+/R2] grouping=run-lane-only (ledger lanes EXCLUDED) ordering=ts
   mobo:local         boundaries= 46 zero_boundaries= 30  [(None, 2), (None, 1), (None, 2), (None, 3), (None, 6), (None, 7), (None, 8), (None, 1), (None, 4), (None, 5), (None, 8), (None, 1), (None, 2), (None, 3), (None, 4), (None, 5), (None, 8), (None, 9), (None, 10), (None, 11), (None, 14), (None, 15), (None, 21), (None, 20), (None, 21), (None, 22), (None, 23), (None, 24), (None, 25), (None, 26)]
   mobo:ledger-local  boundaries=  0 zero_boundaries=  0  []
   mobo:runner        boundaries=  0 zero_boundaries=  0  []
   mobo:web           boundaries= 23 zero_boundaries= 15  [(None, 1), (None, 2), (None, 3), (None, 4), (None, 3), (None, 5), (None, 6), (None, 1), (None, 3), (None, 4), (None, 3), (None, 5), (None, 6), (None, 8), (None, 9)]
   mobo:ledger-web    boundaries=  0 zero_boundaries=  0  []
   anvil:local         boundaries= 80 zero_boundaries= 80  [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
   anvil:web           boundaries= 28 zero_boundaries= 26  [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]

[F2/R1] grouping=paired ordering=ts
   anvil:local  boundaries= 80 zero_boundaries= 80  [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
   anvil:web    boundaries= 28 zero_boundaries= 26  [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]
   mobo:local  boundaries= 46 zero_boundaries=  0  []
   mobo:web    boundaries= 23 zero_boundaries=  2  [(None, 1), (None, 2)]

[F2/R1] grouping=paired ordering=file
   anvil:local  boundaries= 84 zero_boundaries= 84  [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
   anvil:web    boundaries= 38 zero_boundaries= 38  [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11), ('3.6', 2), ('3.6', 11), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]
   mobo:local  boundaries= 46 zero_boundaries=  0  []
   mobo:web    boundaries= 23 zero_boundaries=  2  [(None, 1), (None, 2)]

[F2/R1] grouping=run-lane-only (ledger lanes EXCLUDED) ordering=ts
   mobo:local         boundaries= 46 zero_boundaries=  0  []
   mobo:ledger-local  boundaries=  0 zero_boundaries=  0  []
   mobo:runner        boundaries=  0 zero_boundaries=  0  []
   mobo:web           boundaries= 23 zero_boundaries=  2  [(None, 1), (None, 2)]
   mobo:ledger-web    boundaries=  0 zero_boundaries=  0  []
   anvil:local         boundaries= 80 zero_boundaries= 80  [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
   anvil:web           boundaries= 28 zero_boundaries= 26  [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]

[F2/R2] grouping=paired ordering=ts
   anvil:local  boundaries= 80 zero_boundaries= 80  [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
   anvil:web    boundaries= 28 zero_boundaries= 26  [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]
   mobo:local  boundaries= 46 zero_boundaries= 30  [(None, 2), (None, 1), (None, 2), (None, 3), (None, 6), (None, 7), (None, 8), (None, 1), (None, 4), (None, 5), (None, 8), (None, 1), (None, 2), (None, 3), (None, 4), (None, 5), (None, 8), (None, 9), (None, 10), (None, 11), (None, 14), (None, 15), (None, 21), (None, 20), (None, 21), (None, 22), (None, 23), (None, 24), (None, 25), (None, 26)]
   mobo:web    boundaries= 23 zero_boundaries= 15  [(None, 1), (None, 2), (None, 3), (None, 4), (None, 3), (None, 5), (None, 6), (None, 1), (None, 3), (None, 4), (None, 3), (None, 5), (None, 6), (None, 8), (None, 9)]

[F2/R2] grouping=paired ordering=file
   anvil:local  boundaries= 84 zero_boundaries= 84  [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
   anvil:web    boundaries= 38 zero_boundaries= 38  [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11), ('3.6', 2), ('3.6', 11), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]
   mobo:local  boundaries= 46 zero_boundaries= 30  [(None, 2), (None, 1), (None, 2), (None, 3), (None, 6), (None, 7), (None, 8), (None, 1), (None, 4), (None, 5), (None, 8), (None, 1), (None, 2), (None, 3), (None, 4), (None, 5), (None, 8), (None, 9), (None, 10), (None, 11), (None, 14), (None, 15), (None, 21), (None, 20), (None, 21), (None, 22), (None, 23), (None, 24), (None, 25), (None, 26)]
   mobo:web    boundaries= 23 zero_boundaries= 15  [(None, 1), (None, 2), (None, 3), (None, 4), (None, 3), (None, 5), (None, 6), (None, 1), (None, 3), (None, 4), (None, 3), (None, 5), (None, 6), (None, 8), (None, 9)]

[F2/R2] grouping=run-lane-only (ledger lanes EXCLUDED) ordering=ts
   mobo:local         boundaries= 46 zero_boundaries= 30  [(None, 2), (None, 1), (None, 2), (None, 3), (None, 6), (None, 7), (None, 8), (None, 1), (None, 4), (None, 5), (None, 8), (None, 1), (None, 2), (None, 3), (None, 4), (None, 5), (None, 8), (None, 9), (None, 10), (None, 11), (None, 14), (None, 15), (None, 21), (None, 20), (None, 21), (None, 22), (None, 23), (None, 24), (None, 25), (None, 26)]
   mobo:ledger-local  boundaries=  0 zero_boundaries=  0  []
   mobo:runner        boundaries=  0 zero_boundaries=  0  []
   mobo:web           boundaries= 23 zero_boundaries= 15  [(None, 1), (None, 2), (None, 3), (None, 4), (None, 3), (None, 5), (None, 6), (None, 1), (None, 3), (None, 4), (None, 3), (None, 5), (None, 6), (None, 8), (None, 9)]
   mobo:ledger-web    boundaries=  0 zero_boundaries=  0  []
   anvil:local         boundaries= 80 zero_boundaries= 80  [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
   anvil:web           boundaries= 28 zero_boundaries= 26  [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]

==============================================================================
SECTION 3 — anvil web round 3.2 iteration 13, specifically
==============================================================================
  [F1/R1] counter_before=0 counter_after=0 at event web:0815 ts=2026-08-20T10:19:00Z  open_before=[]
  [F1/R2] counter_before=0 counter_after=0 at event web:0815 ts=2026-08-20T10:19:00Z  open_before=[]
  [F1+/R1] counter_before=0 counter_after=0 at event web:0815 ts=2026-08-20T10:19:00Z  open_before=[]
  [F1+/R2] counter_before=0 counter_after=0 at event web:0815 ts=2026-08-20T10:19:00Z  open_before=[]
  [F2/R1] counter_before=0 counter_after=0 at event web:0815 ts=2026-08-20T10:19:00Z  open_before=[]
  [F2/R2] counter_before=0 counter_after=0 at event web:0815 ts=2026-08-20T10:19:00Z  open_before=[]

  ORCHESTRATE phase records in the corpus: 1
    event_id=web:0816 repo=anvil lane=web round='3.2' iteration=None ts=2026-08-20T10:24:29Z subclass=phase_entered tier=reconstructed/C
    ids_for=[]
    raw='| 2026-08-20T10:24:29Z | **ORCHESTRATE** | `SLUG=anvil-convert-batch` — **the design layer is complete enough to build.** Ten phases of oracle/steward/plan work reached code. |'

  ORCHESTRATE web:0816 sits at ordered position 234 in anvil:web (401 records).
    nearest preceding iteration boundary: ('3.2', 13, 'web:0815')
    next following iteration boundary:    ('3.6', 1, 'web:0847')
    => the r3.2/it=13 segment carries the ORCHESTRATE phase event: True
    ordered neighbours (i, event_id, round, iteration, ts, phase):
       231 web:1010       None it= None 2026-08-20T10:10:21Z  None
       232 web:0814        3.2 it=   12 2026-08-20T10:10:37Z  ORACLE
       233 web:0815        3.2 it=   13 2026-08-20T10:19:00Z  STEWARD
       234 web:0816        3.2 it= None 2026-08-20T10:24:29Z  ORCHESTRATE <<<
       235 web:0817        3.2 it= None None                  None
       236 web:0818        3.2 it= None None                  None
       237 web:0819        3.2 it= None None                  None

==============================================================================
SECTION 3b — why (round, iteration) boundary pairs repeat within an anvil lane
==============================================================================
  anvil:local: 80 boundaries, 41 distinct (round, iteration) pairs, 30 pairs appearing more than once.
      boundary records with (file_class, ts_source, tier)=('driver_log', None, 'recorded'): 46
      boundary records with (file_class, ts_source, tier)=('ledger', 'ledger_table_time_cell', 'reconstructed'): 18
      boundary records with (file_class, ts_source, tier)=('run_report', 'run_md_event_line', 'recorded'): 16
  anvil:web: 28 boundaries, 26 distinct (round, iteration) pairs, 2 pairs appearing more than once.
      boundary records with (file_class, ts_source, tier)=('ledger', 'ledger_table_time_cell', 'reconstructed'): 25
      boundary records with (file_class, ts_source, tier)=('ledger', None, 'reconstructed'): 2
      boundary records with (file_class, ts_source, tier)=('run_report', 'worker_log_header (derived — run/web run.md has no timestamped event lines)', 'reconstructed'): 1

==============================================================================
SECTION 3c — ROUND-BLIND sensitivity (S2): anvil ids pooled across rounds
==============================================================================
  DELIBERATE DEVIATION, flagged: harness ids_for() scopes every anvil id by
  (lane, round) because anvil coverage.md §3c says each (lane, round)
  restarts the id space. Under that rule a BL filed in round 3.6 can never
  match a ruling read in round 3.2 and vice versa. S2 strips the round
  segment off the key AFTER ids_for() produced it (ids_for stays the only
  reader) to see how much of the zero-counter result is an artefact of
  round scoping. S2 is NOT the primary result.

  [F1/R1] round-blind, paired grouping, ts ordering
     anvil:local  boundaries= 80 zero_boundaries= 80
        zeros: [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
     anvil:web    boundaries= 28 zero_boundaries= 26  r3.2/it13 counter_before=0
        zeros: [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]
     mobo:local  boundaries= 46 zero_boundaries=  0
     mobo:web    boundaries= 23 zero_boundaries=  2

  [F1/R2] round-blind, paired grouping, ts ordering
     anvil:local  boundaries= 80 zero_boundaries= 80
        zeros: [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
     anvil:web    boundaries= 28 zero_boundaries= 26  r3.2/it13 counter_before=0
        zeros: [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]
     mobo:local  boundaries= 46 zero_boundaries= 30
     mobo:web    boundaries= 23 zero_boundaries= 15

  [F1+/R1] round-blind, paired grouping, ts ordering
     anvil:local  boundaries= 80 zero_boundaries= 80
        zeros: [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
     anvil:web    boundaries= 28 zero_boundaries= 26  r3.2/it13 counter_before=0
        zeros: [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]
     mobo:local  boundaries= 46 zero_boundaries=  0
     mobo:web    boundaries= 23 zero_boundaries=  2

  [F1+/R2] round-blind, paired grouping, ts ordering
     anvil:local  boundaries= 80 zero_boundaries= 80
        zeros: [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
     anvil:web    boundaries= 28 zero_boundaries= 26  r3.2/it13 counter_before=0
        zeros: [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]
     mobo:local  boundaries= 46 zero_boundaries= 30
     mobo:web    boundaries= 23 zero_boundaries= 15

  [F2/R1] round-blind, paired grouping, ts ordering
     anvil:local  boundaries= 80 zero_boundaries= 80
        zeros: [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
     anvil:web    boundaries= 28 zero_boundaries= 26  r3.2/it13 counter_before=0
        zeros: [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]
     mobo:local  boundaries= 46 zero_boundaries=  0
     mobo:web    boundaries= 23 zero_boundaries=  2

  [F2/R2] round-blind, paired grouping, ts ordering
     anvil:local  boundaries= 80 zero_boundaries= 80
        zeros: [('2.0', 1), ('2.1', 1), ('2.1', 2), ('2.1', 3), ('2.1', 4), ('2.1', 5), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('2.2', 1), ('2.2', 2), ('2.2', 3), ('2.2', 4), ('3.1', 1), ('3.1', 2), ('3.1', 1), ('3.1', 2), ('3.1', 3), ('3.1', 4), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.2', 14), ('3.3', 1), ('3.4', 1), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.5', 1), ('3.5', 2), ('3.5', 3), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8)]
     anvil:web    boundaries= 28 zero_boundaries= 26  r3.2/it13 counter_before=0
        zeros: [('3', 1), ('3.1', 1), ('3.2', 1), ('3.2', 2), ('3.2', 3), ('3.2', 4), ('3.2', 5), ('3.2', 6), ('3.2', 7), ('3.2', 8), ('3.2', 9), ('3.2', 10), ('3.2', 11), ('3.2', 12), ('3.2', 13), ('3.6', 1), ('3.6', 2), ('3.6', 3), ('3.6', 4), ('3.6', 5), ('3.6', 6), ('3.6', 7), ('3.6', 8), ('3.6', 9), ('3.6', 10), ('3.6', 11)]
     mobo:local  boundaries= 46 zero_boundaries= 30
     mobo:web    boundaries= 23 zero_boundaries= 15

==============================================================================
SECTION 4 — scoped-id space of anvil web round 3.2 (why filings may be absent)
==============================================================================
  anvil:web id references per round scope: [('2.1', 14), ('3', 26), ('3.1', 27), ('3.2', 44), ('3.4', 6), ('3.6', 106), ('4', 9), ('None', 15), ('setup', 10)]
  distinct scoped ids in anvil:web:3.2 (27): ['anvil:web:3.2:BL-3', 'anvil:web:3.2:BL-4', 'anvil:web:3.2:BL-5', 'anvil:web:3.2:BL-6', 'anvil:web:3.2:BL-7', 'anvil:web:3.2:BL-8', 'anvil:web:3.2:BL-9', 'anvil:web:3.2:C12', 'anvil:web:3.2:ESC-1', 'anvil:web:3.2:ESC-21', 'anvil:web:3.2:ESC-51', 'anvil:web:3.2:ESC-61', 'anvil:web:3.2:F27', 'anvil:web:3.2:F28', 'anvil:web:3.2:F29', 'anvil:web:3.2:F30', 'anvil:web:3.2:F31', 'anvil:web:3.2:F32', 'anvil:web:3.2:F33', 'anvil:web:3.2:OD-1', 'anvil:web:3.2:OD-2', 'anvil:web:3.2:OD-3', 'anvil:web:3.2:OD-4', 'anvil:web:3.2:OD-5', 'anvil:web:3.2:OD-6', 'anvil:web:3.2:OD-7', 'anvil:web:3.2:OD-8']
  filings (F1) scoped to anvil:web:3.2: []
  rulings (R2) with any anvil:web:3.2 id: []

==============================================================================
SECTION 5 — cluster intermediate
==============================================================================
  wrote /home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/analysis/queries/cluster-queue-intermediate.json
  lanes=7 events_total=1650 (expected 1650: True)
  boundaries per lane: {'mobo:local': 46, 'mobo:ledger-local': 0, 'mobo:runner': 0, 'mobo:web': 23, 'mobo:ledger-web': 0, 'anvil:local': 80, 'anvil:web': 28}

==============================================================================
PROVENANCE
==============================================================================
provenance: in=1650 out=1650 dropped=0 (harness.load() — no tier filter applied; Q08 needs the whole id lifecycle, and the recorded tier is nearly id-blind (preflight-calibration.md))
provenance: in=1650 out=1157 dropped=493 (records carrying a non-null timestamp_utc (the rest keep file order via the carry-forward ordering rule; none are dropped from the counter))
provenance: in=1650 out=421 dropped=1229 (records carrying a non-null iteration (only these can open an iteration boundary; the rest still move the counter))
provenance: in=1650 out=22 dropped=1628 (filing rule F1: records that file >=1 scoped id)
provenance: in=1650 out=23 dropped=1627 (filing rule F1+: records that file >=1 scoped id)
provenance: in=1650 out=31 dropped=1619 (filing rule F2: records that file >=1 scoped id)
provenance: in=1650 out=21 dropped=1629 (ruling rule R1: records treated as rulings)
provenance: in=1650 out=49 dropped=1601 (ruling rule R2: records treated as rulings)
```

---

## 6. Provenance

```text
provenance: in=1650 out=1650 dropped=0 (harness.load() — no tier filter applied; Q08 needs the whole id lifecycle, and the recorded tier is nearly id-blind (preflight-calibration.md))
provenance: in=1650 out=1157 dropped=493 (records carrying a non-null timestamp_utc (the rest keep file order via the carry-forward ordering rule; none are dropped from the counter))
provenance: in=1650 out=421 dropped=1229 (records carrying a non-null iteration (only these can open an iteration boundary; the rest still move the counter))
provenance: in=1650 out=22 dropped=1628 (filing rule F1: records that file >=1 scoped id)
provenance: in=1650 out=23 dropped=1627 (filing rule F1+: records that file >=1 scoped id)
provenance: in=1650 out=31 dropped=1619 (filing rule F2: records that file >=1 scoped id)
provenance: in=1650 out=21 dropped=1629 (ruling rule R1: records treated as rulings)
provenance: in=1650 out=49 dropped=1601 (ruling rule R2: records treated as rulings)```

---

## 7. Data limits — how each one bit

**Plan's stated limit 1 — "most anvil rounds' `DESIGN.oracle.md` did not survive,
so a decrement may not resolve to its filing there."** Realised in full. Only 21
anvil ruling records survive, in rounds 3, 3.1 and final(=3.6); rounds 2.0, 2.1,
2.2, 3.2, 3.3, 3.4, 3.5 and setup contribute **no** ruling record on either
anvil lane. Zero anvil rulings ever intersected an open filing
(`rulings_that_closed = 0` on both anvil lanes). The anvil counter is therefore
driven entirely by its 8 filings, all of which are undated round-3.6 backlog
entries — so the counter is 0 across the whole of rounds 2.x through 3.5 for
want of any filing record to raise it, not because a queue was observed to drain.

**Plan's stated limit 2 — "`iteration` may be null on reconstructed web records
(H038), which would break the sampling points in exactly the lane that
matters."** Realised, and it lands on the single record the hypothesis names.
anvil:web is 88.3% null-iteration (354 of 401); the ORCHESTRATE record `web:0816`
itself has `iteration = null`, so it is not a sampling point and the query can
only report which iteration *segment* it falls in (r3.2/it 13, by ordering
adjacency: positions 233 -> 234). anvil:web round 3.2 supplies exactly one
record per iteration for 11 of its 13 iteration values (iterations 5 and 10 have
two each), so the iteration-13 "boundary" is a single reconstructed ledger-table
row.

**Tier.** No tier filter was applied, and `harness.provenance` logs that
decision. Filtering to `recorded` would delete the entire anvil:web lane (0
recorded records there — 293 reconstructed + 108 derived; both repos' web lanes
are prose-derived per the harness module doc) and with it the hypothesis's own
sampling point. Every anvil:web
boundary in Section 1 of the raw output is tier `reconstructed`
(evidence_tier_source C); mobo boundaries are a mix.

**Surviving n per group.** Paired lanes: anvil:local 633 records / 80
boundaries; anvil:web 401 / 28; mobo:local 372 / 46; mobo:web 244 / 23. Raw
lanes contributing 0 boundaries: mobo:ledger-local (78), mobo:ledger-web (67),
mobo:runner (7) — 152 records that move no counter and open no boundary under
any rule.

**Harness gaps met (noted, not patched).**
1. `bl_opened` has no harness reader. It was resolved to scoped keys by
   suffix-matching against `harness.ids_for(record)` output, so `ids_for` remains
   the only id reader; `bl_derivation` guarantees the bare id is present in
   `ids_referenced` on both repos' derivations. All 22 filings resolved (0
   unresolved).
2. `harness.key_for` canonicalises `final` -> `3.6` for ids but the raw `round`
   field still reads `final`; the boundary tables print the canonical form and
   the JSON carries both (`round`, `round_canon`).
3. The round-blind sensitivity strips the round segment off keys `ids_for`
   already produced. It is labelled a deliberate deviation in the output and is
   not the primary result.

**Not computed.** No de-duplication of multi-source boundaries; no attribution of
the null-`iteration` ORCHESTRATE record to an iteration beyond ordering
adjacency; no attempt to recover rulings from the non-surviving
`DESIGN.oracle.md` files.
