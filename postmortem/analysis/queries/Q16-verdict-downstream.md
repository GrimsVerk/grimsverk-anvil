# Q16 — Downstream event count per BL id by initial verdict

**Query id:** Q16
**Serves:** H020 (AGENT-0826 H9, `SOLO` `SHARP`)
**Harness:** `postmortem/analysis/harness.py`, `HARNESS_VERSION = 1.0.1-frozen-20260826`
**Corpus:** `postmortem/reconciled/events_unified.jsonl`, 1650 records, branch `postmortem_anvil`

Numbers and provenance only. No ruling is made here on H020's confirm/falsify
conditions.

---

## 0. Headline (gate result first, as instructed)

The caller asked that the `verdict` population be established before anything
else, because the plan's own "Data limits" line says the inputs do not confirm
`verdict` is populated on reconstructed-tier records.

| measure | value |
| --- | ---: |
| records with `verdict` non-null (whole corpus) | **58 / 1650** |
| records with `ruling_kind` non-null (whole corpus) | **21 / 1650** |
| records with **both** `verdict` and `ruling_kind` non-null | **0** |
| distinct scoped BL ids in the corpus | **73** |
| **BL ids with `verdict` populated on ANY referencing event** | **0 / 73** |
| BL ids with ≥1 referencing event carrying `ruling_kind` | 16 / 73 |
| BL ids whose **first `ruling_kind` event** carries a non-null `verdict` | **0 / 16** |
| `HIGH` / `MEDIUM` / `LOW` present as a `verdict` **value** anywhere | **False** |

The `verdict` field's observed value domain is
`{GREEN: 10, PASS: 16, success: 26, failure: 4, ENGINE_ERROR: 2}` — CI/review
outcomes, on anvil rows only. It never carries a HIGH/MEDIUM/LOW risk level.
`verdict` and `ruling_kind` are **disjoint** in this corpus: no record carries
both, so no BL id's first ruling event can supply an initial verdict.

**Author's mandatory guard fires.**

```
class HIGH      : n_ids = 0
class non-HIGH  : n_ids = 0
RESULT: insufficient sample
  HIGH ids = 0 (< 3 required)
  non-HIGH ids = 0 (< 3 required)
  mean(HIGH) = n/a; mean(non-HIGH) = n/a; ratio = n/a
```

The downstream-count machinery was still run to completion over all 16 ruled
BL ids so the counts exist independently of the (absent) verdict split — see
§4 step 5. Unsplit: n=16, mean 3.875, median 3.5, min 1, max 8.

---

## 1. Query code (reproducible as-is)

Saved at `postmortem/analysis/queries/q16.py`. Run with
`python3 postmortem/analysis/queries/q16.py` from anywhere.

```python
#!/usr/bin/env python3
"""Q16 — Downstream event count per BL id by initial verdict (serves H020).

Frozen harness 1.0.1. Numbers + provenance only; no verdicts on hypotheses.
"""
import sys, re, statistics, collections
sys.path.insert(0, "/home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/analysis")
import harness

print("HARNESS_VERSION =", harness.HARNESS_VERSION)

rows = harness.load()
print("rows loaded:", len(rows))
# keep file order as the tiebreak ordinal; harness.load() guarantees it
for i, r in enumerate(rows):
    r["_ix"] = i

# ---------------------------------------------------------------- step 0
# Field state of `verdict` and `ruling_kind` across the whole corpus.
print("\n=== STEP 0 — field state, whole corpus ===")
v_counts = collections.Counter(str(r.get("verdict")) for r in rows)
print("verdict value counts:", dict(v_counts))
rk_counts = collections.Counter(str(r.get("ruling_kind")) for r in rows)
print("ruling_kind value counts:", dict(rk_counts))
v_pop = [r for r in rows if r.get("verdict") is not None]
rk_pop = [r for r in rows if r.get("ruling_kind") is not None]
harness.provenance(rows, v_pop, "verdict is not null (whole corpus)")
harness.provenance(rows, rk_pop, "ruling_kind is not null (whole corpus)")
print("rows with verdict populated:", len(v_pop))
print("rows with ruling_kind populated:", len(rk_pop))
both = [r for r in rows if r.get("verdict") is not None and r.get("ruling_kind") is not None]
print("rows with BOTH verdict and ruling_kind populated:", len(both))
print("verdict populated by (repo,lane,tier):",
      dict(collections.Counter((r["repo"], r["lane"], r["evidence_tier"]) for r in v_pop)))
print("verdict populated by tier:",
      dict(collections.Counter(r["evidence_tier"] for r in v_pop)))
print("ruling_kind populated by (repo,lane,tier):",
      dict(collections.Counter((r["repo"], r["lane"], r["evidence_tier"]) for r in rk_pop)))
print("HIGH / MEDIUM / LOW present as a `verdict` value anywhere:",
      any(str(r.get("verdict")).upper() in ("HIGH", "MEDIUM", "LOW") for r in rows))

# ---------------------------------------------------------------- step 1
# BL id universe, scoped via the harness (never read ids_referenced raw).
print("\n=== STEP 1 — BL id universe (harness-scoped) ===")


def bl_keys(rec):
    out = []
    for scoped, bare, fam, src in harness.ids_for_detailed(rec):
        tail = bare.split("/")[-1]
        if re.match(r"^BL[-_]?\d", tail):
            out.append(scoped)
    return out


bl_refs = 0          # (record, bl id) reference pairs
bl_index = collections.defaultdict(list)   # scoped BL key -> [records]
for r in rows:
    ks = bl_keys(r)
    bl_refs += len(ks)
    for k in set(ks):
        bl_index[k].append(r)
rows_with_bl = [r for r in rows if bl_keys(r)]
harness.provenance(rows, rows_with_bl, "record references >=1 BL id (harness ids_for_detailed)")
print("records referencing >=1 BL id:", len(rows_with_bl))
print("(record, BL id) reference pairs:", bl_refs)
print("distinct scoped BL ids:", len(bl_index))
print("distinct scoped BL ids by repo:",
      dict(collections.Counter(k.split(":")[0] for k in bl_index)))
print("distinct scoped BL ids by (repo,lane):",
      dict(collections.Counter(":".join(k.split(":")[:2]) for k in bl_index)))

# ---------------------------------------------------------------- step 2
# THE GATE the caller asked to establish first:
# how many BL ids have a populated `verdict` ANYWHERE among their events.
print("\n=== STEP 2 — BL ids with `verdict` populated ANYWHERE ===")
bl_verdict_anywhere = {k: [r for r in recs if r.get("verdict") is not None]
                       for k, recs in bl_index.items()}
n_any = sum(1 for k, v in bl_verdict_anywhere.items() if v)
harness.provenance(len(bl_index), n_any,
                   "BL ids with >=1 referencing event carrying a non-null verdict")
print("BL ids total:", len(bl_index))
print("BL ids with verdict populated on ANY referencing event:", n_any)
print("BL ids with NO verdict on any referencing event:", len(bl_index) - n_any)

# ---------------------------------------------------------------- step 3
# Per BL id: first ruling_kind event, and the verdict carried on it.
print("\n=== STEP 3 — per BL id: first ruling_kind event and its verdict ===")


def order_key(rec):
    """Chronological where possible; file order as the deterministic tiebreak.

    48% of anvil records have timestamp_utc null (harness module doc); those
    sort after the timestamped ones, in file order. Both orderings are also
    reported separately below.
    """
    t = harness.ts(rec)
    return (0, t.timestamp(), rec["_ix"]) if t else (1, 0.0, rec["_ix"])


bl_with_ruling = {}
for k, recs in bl_index.items():
    rk = sorted([r for r in recs if r.get("ruling_kind") is not None], key=order_key)
    if rk:
        bl_with_ruling[k] = rk[0]
harness.provenance(len(bl_index), len(bl_with_ruling),
                   "BL ids having >=1 referencing event with ruling_kind set")
print("BL ids with >=1 ruling_kind event:", len(bl_with_ruling))
init_verdicts = collections.Counter(
    str(v.get("verdict")) for v in bl_with_ruling.values())
print("initial-verdict value counts over those ids:", dict(init_verdicts))
n_init_pop = sum(1 for v in bl_with_ruling.values() if v.get("verdict") is not None)
harness.provenance(len(bl_with_ruling), n_init_pop,
                   "BL ids whose FIRST ruling_kind event carries a non-null verdict")
print("BL ids whose first ruling_kind event has a populated verdict:", n_init_pop)

# ---------------------------------------------------------------- step 4
# Cutoff: plan-landing merge. file_class == "plan".
print("\n=== STEP 4 — plan-landing merge cutoff availability ===")
fc = collections.Counter((r["repo"], str(r.get("file_class"))) for r in rows)
print("file_class values by repo:", dict(fc))
plan_rows = [r for r in rows if r.get("file_class") == "plan"]
harness.provenance(rows, plan_rows, "file_class == 'plan' (merge cutoff candidates)")
print("records with file_class == 'plan':", len(plan_rows))
merged_plan = [r for r in plan_rows if r.get("merge_ts_utc") or r.get("merge_commit_sha")]
print("of those, with a merge timestamp/sha:", len(merged_plan))
print("-> cutoff falls back to END OF DATA for every id"
      if not plan_rows else "-> per-id cutoff usable")

# ---------------------------------------------------------------- step 5
# Downstream event counts per BL id (cutoff = end of data, per step 4).
print("\n=== STEP 5 — downstream event counts per BL id ===")
downstream = {}
for k, first in bl_with_ruling.items():
    ordered = sorted(bl_index[k], key=order_key)
    fk = order_key(first)
    after = [r for r in ordered if order_key(r) > fk]
    ts_after = [r for r in after if harness.ts(r) is not None]
    downstream[k] = (len(after), len(ts_after))
for k in sorted(downstream):
    fv = bl_with_ruling[k]
    print(f"  {k:28s} first_ruling={fv['event_id']:12s} ruling_kind={fv.get('ruling_kind')!s:9s} "
          f"verdict={fv.get('verdict')!s:6s} downstream_all={downstream[k][0]} "
          f"downstream_ts_only={downstream[k][1]} total_refs={len(bl_index[k])}")
if downstream:
    alln = [v[0] for v in downstream.values()]
    print("downstream_all over all ruled BL ids: n=%d mean=%.3f median=%.1f min=%d max=%d"
          % (len(alln), statistics.mean(alln), statistics.median(alln), min(alln), max(alln)))

# ---------------------------------------------------------------- step 6
# HIGH vs non-HIGH split + the author's mandatory guard.
print("\n=== STEP 6 — HIGH vs non-HIGH split (author's guard) ===")
HIGH = {k: d for k, d in downstream.items()
        if str(bl_with_ruling[k].get("verdict")).upper() == "HIGH"}
NONHIGH = {k: d for k, d in downstream.items()
           if bl_with_ruling[k].get("verdict") is not None
           and str(bl_with_ruling[k].get("verdict")).upper() != "HIGH"}
UNCLASSED = {k: d for k, d in downstream.items()
             if bl_with_ruling[k].get("verdict") is None}
print("class HIGH      : n_ids =", len(HIGH))
print("class non-HIGH  : n_ids =", len(NONHIGH))
print("class UNCLASSED (verdict null on first ruling event): n_ids =", len(UNCLASSED))
harness.provenance(len(downstream), len(HIGH) + len(NONHIGH),
                   "BL ids classifiable into HIGH / non-HIGH by initial verdict")
if len(HIGH) < 3 or len(NONHIGH) < 3:
    print("RESULT: insufficient sample")
    print(f"  HIGH ids = {len(HIGH)} (< 3 required)" if len(HIGH) < 3
          else f"  HIGH ids = {len(HIGH)}")
    print(f"  non-HIGH ids = {len(NONHIGH)} (< 3 required)" if len(NONHIGH) < 3
          else f"  non-HIGH ids = {len(NONHIGH)}")
    print("  mean(HIGH) = n/a; mean(non-HIGH) = n/a; ratio = n/a")
else:
    mh = statistics.mean([v[0] for v in HIGH.values()])
    mn = statistics.mean([v[0] for v in NONHIGH.values()])
    print(f"  mean(HIGH) = {mh:.3f}  mean(non-HIGH) = {mn:.3f}  ratio = {mh/mn:.3f}")

# ---------------------------------------------------------------- step 7
# Where HIGH/MEDIUM/LOW actually live in the corpus (prose, not `verdict`).
print("\n=== STEP 7 — HIGH/MEDIUM/LOW occurrences outside the `verdict` field ===")
import json as _json
hits = collections.Counter()
for r in rows:
    for field in ("raw", "notes"):
        val = r.get(field)
        if isinstance(val, str):
            for m in re.finditer(r"\b(HIGH|MEDIUM|LOW)\b", val):
                hits[(r["repo"], r["lane"], field, m.group(1))] += 1
for k in sorted(hits):
    print("  ", k, hits[k])
print("total prose occurrences:", sum(hits.values()))

print("\n=== PROVENANCE ===")
print(harness.dump_provenance())
```

---

## 2. Raw output, verbatim

```
HARNESS_VERSION = 1.0.1-frozen-20260826
rows loaded: 1650

=== STEP 0 — field state, whole corpus ===
verdict value counts: {'None': 1592, 'GREEN': 10, 'ENGINE_ERROR': 2, 'PASS': 16, 'success': 26, 'failure': 4}
ruling_kind value counts: {'None': 1629, 'decision': 17, 'halt': 4}
rows with verdict populated: 58
rows with ruling_kind populated: 21
rows with BOTH verdict and ruling_kind populated: 0
verdict populated by (repo,lane,tier): {('anvil', 'local', 'recorded'): 10, ('anvil', 'local', 'reconstructed'): 18, ('anvil', 'web', 'reconstructed'): 30}
verdict populated by tier: {'recorded': 10, 'reconstructed': 48}
ruling_kind populated by (repo,lane,tier): {('anvil', 'local', 'reconstructed'): 5, ('anvil', 'web', 'reconstructed'): 16}
HIGH / MEDIUM / LOW present as a `verdict` value anywhere: False

=== STEP 1 — BL id universe (harness-scoped) ===
records referencing >=1 BL id: 228
(record, BL id) reference pairs: 652
distinct scoped BL ids: 73
distinct scoped BL ids by repo: {'mobo': 41, 'anvil': 32}
distinct scoped BL ids by (repo,lane): {'mobo:local': 23, 'mobo:web': 18, 'anvil:local': 7, 'anvil:web': 25}

=== STEP 2 — BL ids with `verdict` populated ANYWHERE ===
BL ids total: 73
BL ids with verdict populated on ANY referencing event: 0
BL ids with NO verdict on any referencing event: 73

=== STEP 3 — per BL id: first ruling_kind event and its verdict ===
BL ids with >=1 ruling_kind event: 16
initial-verdict value counts over those ids: {'None': 16}
BL ids whose first ruling_kind event has a populated verdict: 0

=== STEP 4 — plan-landing merge cutoff availability ===
file_class values by repo: {('mobo', 'mixed'): 10, ('mobo', 'documents'): 406, ('mobo', 'None'): 200, ('anvil', 'ledger'): 370, ('anvil', 'setup_log'): 5, ('anvil', 'worker_log'): 36, ('anvil', 'driver_log'): 233, ('anvil', 'run_report'): 141, ('anvil', 'review_verdict'): 9, ('anvil', 'review_index'): 31, ('anvil', 'other'): 2, ('anvil', 'oracle_decisions'): 21, ('anvil', 'commit_metadata'): 149, ('anvil', 'backlog'): 16, ('anvil', 'wait_log'): 5, ('anvil', 'review_tombstone'): 15, ('anvil', 'salvage_index'): 1}
records with file_class == 'plan': 0
of those, with a merge timestamp/sha: 0
-> cutoff falls back to END OF DATA for every id

=== STEP 5 — downstream event counts per BL id ===
  anvil:local:3.6:BL-3         first_ruling=local:0504   ruling_kind=halt      verdict=None   downstream_all=1 downstream_ts_only=0 total_refs=2
  anvil:local:3.6:BL-4         first_ruling=local:0503   ruling_kind=decision  verdict=None   downstream_all=1 downstream_ts_only=0 total_refs=2
  anvil:local:3.6:BL-5         first_ruling=local:0505   ruling_kind=decision  verdict=None   downstream_all=4 downstream_ts_only=3 total_refs=5
  anvil:web:3.1:BL-3           first_ruling=web:0750     ruling_kind=halt      verdict=None   downstream_all=2 downstream_ts_only=2 total_refs=3
  anvil:web:3.1:BL-4           first_ruling=web:0749     ruling_kind=decision  verdict=None   downstream_all=2 downstream_ts_only=2 total_refs=3
  anvil:web:3.6:BL-10          first_ruling=web:0884     ruling_kind=decision  verdict=None   downstream_all=8 downstream_ts_only=6 total_refs=9
  anvil:web:3.6:BL-11          first_ruling=web:0885     ruling_kind=decision  verdict=None   downstream_all=6 downstream_ts_only=4 total_refs=7
  anvil:web:3.6:BL-3           first_ruling=web:0877     ruling_kind=halt      verdict=None   downstream_all=3 downstream_ts_only=2 total_refs=4
  anvil:web:3.6:BL-4           first_ruling=web:0878     ruling_kind=decision  verdict=None   downstream_all=3 downstream_ts_only=2 total_refs=4
  anvil:web:3.6:BL-5           first_ruling=web:0879     ruling_kind=decision  verdict=None   downstream_all=7 downstream_ts_only=6 total_refs=8
  anvil:web:3.6:BL-6           first_ruling=web:0880     ruling_kind=decision  verdict=None   downstream_all=5 downstream_ts_only=4 total_refs=6
  anvil:web:3.6:BL-7           first_ruling=web:0881     ruling_kind=decision  verdict=None   downstream_all=5 downstream_ts_only=4 total_refs=6
  anvil:web:3.6:BL-8           first_ruling=web:0882     ruling_kind=decision  verdict=None   downstream_all=5 downstream_ts_only=4 total_refs=6
  anvil:web:3.6:BL-9           first_ruling=web:0883     ruling_kind=decision  verdict=None   downstream_all=6 downstream_ts_only=5 total_refs=7
  anvil:web:3:BL-3             first_ruling=web:0709     ruling_kind=halt      verdict=None   downstream_all=2 downstream_ts_only=2 total_refs=3
  anvil:web:3:BL-4             first_ruling=web:0708     ruling_kind=decision  verdict=None   downstream_all=2 downstream_ts_only=2 total_refs=3
downstream_all over all ruled BL ids: n=16 mean=3.875 median=3.5 min=1 max=8

=== STEP 6 — HIGH vs non-HIGH split (author's guard) ===
class HIGH      : n_ids = 0
class non-HIGH  : n_ids = 0
class UNCLASSED (verdict null on first ruling event): n_ids = 16
RESULT: insufficient sample
  HIGH ids = 0 (< 3 required)
  non-HIGH ids = 0 (< 3 required)
  mean(HIGH) = n/a; mean(non-HIGH) = n/a; ratio = n/a

=== STEP 7 — HIGH/MEDIUM/LOW occurrences outside the `verdict` field ===
   ('anvil', 'web', 'raw', 'LOW') 4
   ('mobo', 'ledger-web', 'notes', 'HIGH') 2
   ('mobo', 'web', 'notes', 'HIGH') 5
   ('mobo', 'web', 'notes', 'LOW') 6
total prose occurrences: 17

=== PROVENANCE ===
provenance: in=1650 out=58 dropped=1592 (verdict is not null (whole corpus))
provenance: in=1650 out=21 dropped=1629 (ruling_kind is not null (whole corpus))
provenance: in=1650 out=228 dropped=1422 (record references >=1 BL id (harness ids_for_detailed))
provenance: in=73 out=0 dropped=73 (BL ids with >=1 referencing event carrying a non-null verdict)
provenance: in=73 out=16 dropped=57 (BL ids having >=1 referencing event with ruling_kind set)
provenance: in=16 out=0 dropped=16 (BL ids whose FIRST ruling_kind event carries a non-null verdict)
provenance: in=1650 out=0 dropped=1650 (file_class == 'plan' (merge cutoff candidates))
provenance: in=16 out=0 dropped=16 (BL ids classifiable into HIGH / non-HIGH by initial verdict)
```

---

## 3. Provenance

```
provenance: in=1650 out=58 dropped=1592 (verdict is not null (whole corpus))
provenance: in=1650 out=21 dropped=1629 (ruling_kind is not null (whole corpus))
provenance: in=1650 out=228 dropped=1422 (record references >=1 BL id (harness ids_for_detailed))
provenance: in=73 out=0 dropped=73 (BL ids with >=1 referencing event carrying a non-null verdict)
provenance: in=73 out=16 dropped=57 (BL ids having >=1 referencing event with ruling_kind set)
provenance: in=16 out=0 dropped=16 (BL ids whose FIRST ruling_kind event carries a non-null verdict)
provenance: in=1650 out=0 dropped=1650 (file_class == 'plan' (merge cutoff candidates))
provenance: in=16 out=0 dropped=16 (BL ids classifiable into HIGH / non-HIGH by initial verdict)
```

---

## 4. Data-limit notes — how each limit bit these numbers

**(a) The plan's own partial-data flag: `verdict` on reconstructed rows.**
The flag is confirmed in the sharpest possible form. `verdict` *is* populated
on 48 reconstructed-tier records (plus 10 recorded), so the field is not
empty — but its value domain is `{GREEN, PASS, success, failure,
ENGINE_ERROR}`, and every one of those 58 records carries `ids_referenced ==
[]`. Zero of the 73 BL ids have a verdict on any referencing event. The
HIGH/MEDIUM/LOW split H020 reads off `verdict` has no support in the field at
all, on any tier.

**(b) `verdict` ⟂ `ruling_kind`.** 58 verdict rows, 21 ruling_kind rows, 0
overlap. The prescribed computation ("take the initial `verdict` from its first
`ruling_kind` event") is structurally unsatisfiable on this corpus, not merely
thin. All 21 ruling_kind rows are anvil, reconstructed tier, and are oracle
decision/halt records; the verdict rows are review/CI outcome records.

**(c) `file_class == 'plan'` does not exist.** 0 of 1650 records. On mobo rows
`file_class` ∈ {documents 406, mixed 10, null 200}; on anvil rows it
classifies the *evidence source* (ledger 370, driver_log 233, commit_metadata
149, run_report 141, …) per the harness module doc — never `plan`. The
"up to its plan-landing merge" cutoff is therefore not expressible; the query
falls back to the alternative the plan itself allows, **end of data**, for
every id. Downstream counts in §4 step 5 are consequently upper bounds on any
merge-truncated count.

**(d) Id coverage (preflight §i).** Only 560/1650 records (33.9 %) carry any
id, so the downstream counts are over the id-bearing third of the corpus only.
228 records reference ≥1 BL id; 652 (record, BL-id) reference pairs; 73
distinct scoped BL ids — mobo:local 23, mobo:web 18, anvil:local 7, anvil:web
25. Of the 73, only 16 (all anvil) ever appear on a ruling_kind event, so 57
BL ids drop out of the per-id series before the verdict question is even
reached. All 41 mobo BL ids drop out: mobo has 0 rows with `ruling_kind` and 0
rows with `verdict`, so the "all four lanes" scope collapses to anvil
local + web in practice.

**(e) Null timestamps (48 % of anvil rows).** Ordering for "first ruling
event" and "subsequent events" uses `harness.ts()` where available and file
order as a deterministic tiebreak for null-timestamp rows. Both variants are
reported per id: `downstream_all` (file-order fallback included) and
`downstream_ts_only` (rows with a parsed timestamp only). The two differ on 12
of 16 ids; unsplit means are 3.875 (all) vs 3.000 (ts-only). Neither variant
changes the guard outcome, since the class sizes are 0 either way.

**(f) Tier drift (preflight §ii, +194 s / +228 s / +5841 s).** Not load-bearing
here: no cross-tier timestamp comparison is made, and ordering is within a
single id's reference set. Noted for completeness.

**(g) Where HIGH/MEDIUM/LOW actually appear.** 17 occurrences, all in free
prose in `notes` / `raw`, never in a structured field:
mobo/web `notes` HIGH 5, LOW 6; mobo/ledger-web `notes` HIGH 2; anvil/web
`raw` LOW 4. `MEDIUM` occurs 0 times anywhere in the corpus. No structured
extraction of a risk level exists to compute against; recovering one would
require prose parsing, which is outside the frozen harness and is not done
here.

**Harness gap noted (per contract §"If the harness cannot express something"):**
the harness has no accessor for `verdict`, `ruling_kind`, `file_class` or
`merge_ts_utc`; those four fields were read directly off the dicts returned by
`harness.load()`, downstream of the loader, as the contract permits. All id
scoping went through `harness.ids_for_detailed()`; all timestamp parsing
through `harness.ts()`; the harness was not patched.

**Surviving n per group.**

| group | n |
| --- | ---: |
| BL ids, all | 73 |
| BL ids, mobo | 41 |
| BL ids, anvil | 32 |
| BL ids with ≥1 ruling_kind event | 16 (anvil:local 3, anvil:web 13) |
| BL ids with an initial verdict | 0 |
| class HIGH | 0 |
| class non-HIGH | 0 |
| class UNCLASSED (verdict null on first ruling event) | 16 |
