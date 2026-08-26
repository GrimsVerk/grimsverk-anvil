# Q12 — plan-less oracle-decision count at every phase-selection event

**Query id:** Q12. **Hypotheses served:** H012 (sole).

Numbers and provenance only. **No ruling is made here** on H012's
CONFIRMS/FALSIFIES conditions; that is a different agent's job.

**Harness:** `postmortem/analysis/harness.py`, `HARNESS_VERSION =
1.0.1-frozen-20260826`. All 1650 records via `harness.load()`; all id reads via
`harness.ids_for_detailed()`; all scoping via `harness.key_for()`; all
timestamps already-UTC `timestamp_utc` strings.

**Intermediate reused:** `postmortem/analysis/queries/cluster-queue-intermediate.json`
(Q08's cluster intermediate) — its lane ordering, `scoped_ids`, `is_ruling`,
`is_plan_merge`, `pairing` and `iteration_boundaries` are taken as given. Two
independent checks are printed at the top of the raw output: the carry-forward
ordering is re-derived here and reproduces the intermediate's `events` order
index-for-index in all 7 raw lanes, and an independent recompute of `is_ruling`
and `is_plan_merge` disagrees with the intermediate on **0 / 0** of 1650
records.

**Raw output also written to:** `postmortem/analysis/queries/q12-raw-output.txt`.

---

## 0. Headline numbers

| cut | number |
|---|---|
| phase-selection sample points, PRIMARY sampling, 4 paired lanes | **214** (mobo:local 42, mobo:web 43, anvil:local 95, anvil:web 34) |
| of those, GENUINE phase-selection events | **171** (mobo:local 42, anvil:local 95, anvil:web 34) |
| of those, SUBSTITUTED | **43** (mobo:web — no driver log, no `phase_entered`; ledger phase-row transitions) |
| SUBSTITUTED fallback sampling (iteration boundaries, Q08's) | **177** (46 / 23 / 80 / 28) |
| **count at the ORCHESTRATE** `web:0816`, anvil web 3.2, 2026-08-20T10:24:29Z | **16** (V1/V2, carry-forward ordering); **10** round-blind; **6** file-order; **3** file-order + round-blind. **Never 0 under any of the 8 variant x ordering combinations.** |
| count at anvil web 3.2 **iteration 13** (`web:0815`, phase STEWARD) | **16 / 16 / 10 / 10** (O1, V1–V4); **6 / 6 / 3 / 3** (O2) — **never 0** |
| count at **every** anvil web 3.2 sample point (17 primary, 13 boundary) | constant across the whole round: 16 (O1,V1) / 10 (O1,V3) / 6 (O2,V1) / 3 (O2,V3) |
| zero-count sample points, PRIMARY sampling, V1, carry-forward ordering | **10 of 214** — mobo:local 1, mobo:web 1, anvil:local 8, anvil:web **0** |
| phases selected at those 10 zero-count points | **ORACLE 6, WAIT 4** (no STEWARD, no PLAN, no ORCHESTRATE) |
| zero-count sample points, SUBSTITUTED (iteration-boundary) sampling, V1 | **8 of 177** — ORACLE 4, WAIT 4 |
| phases selected when count >= 1 (PRIMARY, V1, n=204) | WAIT 74, ORACLE 71, STEWARD 44, PLAN 6, SETUP 5, RESTART 2, ORCHESTRATE 1, READY 1 |
| distinct scoped OD ids first-seen on a ruling event | mobo:local 22, mobo:web 15, anvil:local 5, anvil:web 16 (**58**) |
| of those, ever seen on a landed plan-merge | mobo:local 12, mobo:web 11, anvil:local **0**, anvil:web **0** |
| anvil pr_merged/merge_commit records whose plan linkage is **UNKNOWN** | **28** (16 anvil:local, 12 anvil:web) — `ids_referenced == []` on all 28 |
| of those, carrying an `oracle-plan-od-<n>` branch name (variant V2/V4 only) | **4** (`local:0530`->OD-1; `web:0896`->OD-1, `web:0919`->OD-5, `web:0929`->OD-8) |
| OD ids referenced by a ruling event **inside anvil:web round 3.2** | **0** (0 ruling records exist in that round; 8 OD ids are referenced there by narration events only) |

---

## 1. Decisions this query had to make, and how they were made

### 1a. What is a "phase-selection event" — per lane, as it actually exists

The plan's implementation note asked for this to be established per lane rather
than assumed. What the corpus carries:

| paired lane | selection marker present | n | kind |
|---|---|---:|---|
| **mobo:local** | `notes` begins `"loop iteration marker"` — the driver's `run.md` loop record; `phase` **and** `iteration` non-null on all 42 | 42 | **GENUINE** |
| **mobo:web** | none. No driver log; no `phase_entered` subclass; `phase` lives on 93 hand-typed ledger table rows (`notes` = `"hand-typed ledger table row: <iter> \| <PHASE> \| ..."`) | 43 | **SUBSTITUTED** — sample = first row of each new phase run in lane order |
| **anvil:local** | `event_subclass == "phase_entered"` — 51 `driver_log`/recorded, 26 `run_report`/recorded, 18 `ledger`/reconstructed | 95 | **GENUINE** |
| **anvil:web** | `event_subclass == "phase_entered"` — all 34 `ledger`/reconstructed (this lane has no machine driver log; these are the ledger's own phase rows) | 34 | **GENUINE (by subclass), reconstructed tier** |

`mobo:ledger-local` also carries 25 phase values, but from a free-text
vocabulary (`DRIVER START`, `RIG/GATED-BOTH`, `RESTART/UPDATE`, ...) that is not
the driver's phase alphabet; those rows fold into the `mobo:local` timeline as
ordinary events and are **not** used as sample points. `mobo:ledger-web` and
`mobo:runner` carry no phase at all.

Because one lane of four is substituted, the **iteration-boundary sampling
(exactly Q08's, read verbatim from the intermediate's `iteration_boundaries`)
is run for all four lanes as well**, and every row of it is labelled
SUBSTITUTED. Section 4 of the raw output is that full table; Sections 6/7 report
both samplings side by side.

### 1b. "First appearance of each OD id on ruling events"

- **ruling** = the intermediate's `is_ruling`, i.e. rule **R2** = `ruling_kind is
  not null OR event_class == "ruling_issued"`. The plan-literal R1 is unusable:
  `ruling_kind` is null on **all 616 mobo rows** (Q08 §1b). Recomputed
  independently here; 0 disagreements with the intermediate.
- **OD id** = a referenced id whose **bare** form matches `^OD-\d+$`. The
  intermediate stores `scoped_ids` but not the bare id, so the family test is
  re-run through `harness.ids_for_detailed()`. Scoping is the harness's:
  `mobo:<pair-lane>:OD-n`, `anvil:<lane>:<round>:OD-n`.
- An OD id becomes **open** at the first ruling event in its paired-lane
  timeline that carries it, and stays open until a landed plan carries it.

### 1c. "Landed plan" — and the anvil UNKNOWN

- **mobo:** the intermediate's `is_plan_merge` — `event_class in {pr_merged,
  plan_written}` AND some `files_touched` path starts with `docs/plans/`. This is
  Q08 §1f's documented substitution for the plan's `file_class = plan`: mobo's
  `file_class` vocabulary is `{documents, mixed, null}` and has no `plan` value.
  26 records qualify (14 mobo:local, 12 mobo:web).
- **anvil:** `files_touched` is null on every row and `file_class` classifies the
  **evidence source**, not touched paths (harness module doc). Worse for this
  query: **all 28 anvil `pr_merged`/`merge_commit` records carry
  `ids_referenced == []`**, so even a path rule could not attach an OD id to
  them. Under the primary rule these 28 are therefore reported as **UNKNOWN
  plan linkage** — they are never counted as landing a plan and never counted as
  failing to; the consequence is that no anvil OD id is ever closed in V1, which
  is stated as a number in Section 8 of the raw output rather than hidden.
- **Variant V2/V4 (documented, non-primary):** the one mechanical signal anvil
  merges do carry is the merge-commit subject, e.g. `Merge pull request #46 from
  GrimsVerk/docs/oracle-plan-od-1--run-web`. V2 reads `oracle-plan-od-(\d+)` out
  of `raw` and scopes it with `harness.key_for()` to the merge record's own lane
  and canonical round. Only **4** of 28 records match, all in round `final`
  (=3.6). V2 changes **no** headline number.

### 1d. Variants and orderings actually run

Four id/plan variants x two orderings, on both samplings:

| | |
|---|---|
| **V1** (primary) | mobo path rule; anvil plan linkage UNKNOWN |
| **V2** | V1 + anvil `oracle-plan-od-<n>` branch-name rule |
| **V3** | V1 with anvil ids pooled **across rounds** within a lane — a deliberate, flagged violation of the harness's anvil round-scoping rule, run because rounds 3 / 3.1 / 3.2 / 3.6 each restart the OD numbering (Q08 ran the same sensitivity) |
| **V4** | V2 + V3 |
| **O1** (primary ordering) | the intermediate's carry-forward ordering |
| **O2** (sensitivity) | pure file order |

**The ordering sensitivity matters and is reported prominently.** All 21 anvil
ruling records carry the date-only stamp `2026-08-20T00:00:00Z`, so under O1
they sort to the head of their lane and every anvil OD opens before almost every
sample point; under O2 they sit where the extractor placed them. This moves
anvil:local from 8 zero-count sample points (O1) to 87 of 95 (O2), and moves the
count at the ORCHESTRATE from 16 to 6. mobo is unaffected either way (0 null
timestamps on mobo, and its rulings carry real second-precision stamps).

---

## 2. Full query code

Run as `python3 postmortem/analysis/queries/q12.py` from anywhere in the repo.

```python
#!/usr/bin/env python3
"""Q12 — plan-less oracle-decision count at every phase-selection event (H012).

Numbers and provenance only. No verdict is reached here.

Run:  python3 postmortem/analysis/queries/q12.py
      (from anywhere; the script adds postmortem/analysis to sys.path)

Reuses postmortem/analysis/queries/cluster-queue-intermediate.json (Q08's
cluster intermediate) for lane ordering, scoped_ids, is_ruling and
is_plan_merge; everything the intermediate does not carry is computed here,
downstream of harness.load(), and documented in Section 0 of the output.
"""

import json
import re
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent            # postmortem/analysis/queries
sys.path.insert(0, str(_HERE.parent))              # postmortem/analysis
import harness  # noqa: E402

INTERMEDIATE = _HERE / "cluster-queue-intermediate.json"

OUT = []


def p(*a):
    OUT.append(" ".join(str(x) for x in a))


# ---------------------------------------------------------------------------
# 0. Load
# ---------------------------------------------------------------------------
rows = harness.load()
harness.provenance(rows, rows, "harness.load() — all 1650 records, no tier filter (Q12 needs every lane and every tier)")

with open(INTERMEDIATE, encoding="utf-8") as fh:
    INT = json.load(fh)
assert INT["harness_version"] == harness.HARNESS_VERSION, INT["harness_version"]
assert INT["record_count"] == len(rows)

PAIRING = INT["pairing"]                       # raw lane -> paired lane
int_by_i = {}
for raw_lane, blk in INT["lanes"].items():
    for ev in blk["events"]:
        ev["_raw_lane"] = raw_lane
        int_by_i[ev["i"]] = ev
assert len(int_by_i) == len(rows)

# ---------------------------------------------------------------------------
# 0a. Re-derive the intermediate's carry-forward ordering (it stores the ORDER
#     but not the carry-forward timestamp itself), then assert our per-raw-lane
#     order reproduces the intermediate's `events` order exactly.
# ---------------------------------------------------------------------------
MINTS = "0000-00-00T00:00:00Z"
carry = {}
last_ts = {}
for i, r in enumerate(rows):
    lane = f"{r['repo']}:{r['lane']}"
    t = r.get("timestamp_utc")
    if t is not None:
        last_ts[lane] = t
    carry[i] = last_ts.get(lane, MINTS)

for raw_lane, blk in INT["lanes"].items():
    mine = sorted((ev["i"] for ev in blk["events"]), key=lambda i: (carry[i], i))
    theirs = [ev["i"] for ev in blk["events"]]
    assert mine == theirs, f"ordering mismatch in {raw_lane}"
p("ordering check: re-derived carry-forward order reproduces the intermediate's")
p("                `events` order in all 7 raw lanes, index for index.")

# paired-lane timelines (4 lanes: mobo:local, mobo:web, anvil:local, anvil:web)
LANES = ["mobo:local", "mobo:web", "anvil:local", "anvil:web"]
_members = {}
for i, r in enumerate(rows):
    _members.setdefault(PAIRING[f"{r['repo']}:{r['lane']}"], []).append(i)
assert sorted(_members) == sorted(LANES)

# TWO orderings are carried all the way through (Q08 ran the same pair):
#   O1 = the intermediate's carry-forward ordering (PRIMARY)
#   O2 = pure file order (sensitivity) — matters here because all 21 anvil
#        ruling records carry the date-only stamp 2026-08-20T00:00:00Z, which
#        under O1 sorts them to the very start of their lane.
ORDERS = {
    "O1": {lane: sorted(v, key=lambda i: (carry[i], i)) for lane, v in _members.items()},
    "O2": {lane: sorted(v) for lane, v in _members.items()},
}
paired = ORDERS["O1"]
harness.provenance(len(rows), sum(len(v) for v in paired.values()),
                   "grouped into the 4 paired lanes via the intermediate's `pairing` map "
                   "(= harness._MOBO_LANE_PAIR): ledger-local+runner -> mobo:local, ledger-web -> mobo:web")

# ---------------------------------------------------------------------------
# 0b. Per-record derived fields THIS query adds on top of the intermediate
# ---------------------------------------------------------------------------
OD_RE = re.compile(r"^OD-\d+$")
ANVIL_PLAN_BRANCH_RE = re.compile(r"oracle-plan-od-(\d+)", re.I)


def od_ids(i):
    """Scoped ids on record i whose BARE id is exactly OD-<n>.

    The intermediate stores `scoped_ids` (= harness.ids_for) but not the bare
    id, so the family test is re-run here through harness.ids_for_detailed().
    Order-preserving, de-duplicated.
    """
    out, seen = [], set()
    for scoped, bare, fam, src in harness.ids_for_detailed(rows[i]):
        if OD_RE.match(bare) and scoped not in seen:
            seen.add(scoped)
            out.append(scoped)
    return out


def anvil_branch_plan_ods(i):
    """VARIANT rule (anvil only). OD ids implied by a merge commit's branch name.

    anvil pr_merged / merge_commit records carry ids_referenced == [] on all 28
    rows, and anvil has no files_touched and no path-shaped file_class, so the
    intermediate sets is_plan_merge=False on every anvil row (its documented
    'no mechanical rule exists'). The one mechanical signal that does exist is
    the merge-commit subject line: 'Merge pull request #46 from
    GrimsVerk/docs/oracle-plan-od-1--run-web'. This function returns OD-<n>
    scoped with harness's own scoping (the merge record's lane + canonical
    round). Used ONLY in variants V2/V4, never in the primary.
    """
    r = rows[i]
    if r["repo"] != "anvil" or r.get("event_class") != "pr_merged":
        return []
    m = ANVIL_PLAN_BRANCH_RE.search(r.get("raw") or "")
    if not m:
        return []
    return [harness.key_for(r, f"OD-{int(m.group(1))}")]


def deround(scoped):
    """Round-blind sensitivity key: anvil:<lane>:<round>:<id> -> anvil:<lane>:<id>."""
    parts = scoped.split(":")
    if parts[0] == "anvil" and len(parts) == 4:
        return f"{parts[0]}:{parts[1]}:{parts[3]}"
    return scoped


# sanity: is_ruling / is_plan_merge recomputed here must equal the intermediate's
mism_r = mism_p = 0
for i, r in enumerate(rows):
    mine_r = bool(r.get("ruling_kind") is not None or r.get("event_class") == "ruling_issued")
    ft = r.get("files_touched") or []
    mine_p = bool(r["repo"] == "mobo"
                  and r.get("event_class") in ("pr_merged", "plan_written")
                  and any(str(x).startswith("docs/plans/") for x in ft))
    if mine_r != int_by_i[i]["is_ruling"]:
        mism_r += 1
    if mine_p != int_by_i[i]["is_plan_merge"]:
        mism_p += 1
p(f"boolean check: independent recompute of is_ruling (R2) and is_plan_merge "
  f"disagrees with the intermediate on {mism_r} / {mism_p} of 1650 records.")

IS_RULING = {i: int_by_i[i]["is_ruling"] for i in range(len(rows))}
IS_PLAN_MERGE = {i: int_by_i[i]["is_plan_merge"] for i in range(len(rows))}

# ---------------------------------------------------------------------------
# 1. Phase-selection events — what actually exists, per lane
# ---------------------------------------------------------------------------
p("")
p("=" * 78)
p("SECTION 1 — what a 'phase-selection event' IS in each lane")
p("=" * 78)

import collections  # noqa: E402

p("")
p("1a. phase field population, per RAW lane")
ph = collections.Counter()
for r in rows:
    ph[(f"{r['repo']}:{r['lane']}", r.get("phase"))] += 1
lanes_raw = sorted({k[0] for k in ph})
for L in lanes_raw:
    tot = sum(v for k, v in ph.items() if k[0] == L)
    nn = sum(v for k, v in ph.items() if k[0] == L and k[1] is not None)
    vals = sorted((k[1], v) for k, v in ph.items() if k[0] == L and k[1] is not None)
    p(f"  {L:<20} n={tot:<5} phase non-null={nn:<5} values={vals}")

p("")
p("1b. candidate phase-selection markers found in the corpus")
marker_counts = collections.Counter()
for r in rows:
    L = f"{r['repo']}:{r['lane']}"
    if (r.get("notes") or "").startswith("loop iteration marker"):
        marker_counts[(L, "notes='loop iteration marker' (driver run.md loop record)")] += 1
    if r.get("event_subclass") == "phase_entered":
        marker_counts[(L, f"event_subclass='phase_entered' [{r.get('file_class')}/{r.get('evidence_tier')}]")] += 1
for k, v in sorted(marker_counts.items()):
    p(f"  {k[0]:<20} {k[1]:<62} {v}")

# ---- sample-point builders -------------------------------------------------
SAMPLES = {}          # lane -> list of dicts
SAMPLE_KIND = {}      # lane -> label


def build_samples(order="O1"):
    paired = ORDERS[order]
    # mobo:local — GENUINE driver loop records
    s = []
    for i in paired["mobo:local"]:
        r = rows[i]
        if (r.get("notes") or "").startswith("loop iteration marker"):
            s.append(dict(i=i, kind="GENUINE", src="driver loop iteration marker"))
    SAMPLES["mobo:local"] = s
    SAMPLE_KIND["mobo:local"] = ("GENUINE", "mobo run.md driver-loop records "
                                 "(notes='loop iteration marker'; phase+iteration on every one)")

    # anvil:local / anvil:web — phase_entered subclass
    for lane in ("anvil:local", "anvil:web"):
        s = []
        for i in paired[lane]:
            r = rows[i]
            if r.get("event_subclass") == "phase_entered":
                s.append(dict(i=i, kind="GENUINE", src=f"phase_entered [{r.get('file_class')}]"))
        SAMPLES[lane] = s
    SAMPLE_KIND["anvil:local"] = ("GENUINE", "anvil event_subclass='phase_entered' "
                                  "(51 driver_log/recorded, 26 run_report/recorded, 18 ledger/reconstructed)")
    SAMPLE_KIND["anvil:web"] = ("GENUINE", "anvil event_subclass='phase_entered' "
                                "(all 34 ledger/reconstructed — the web ledger's phase rows; "
                                "there is no machine driver log in this lane)")

    # mobo:web — NO genuine selection event exists. SUBSTITUTE: ledger phase rows,
    # sampled at each phase TRANSITION in lane order.
    s = []
    prev = None
    for i in paired["mobo:web"]:
        r = rows[i]
        f = r.get("phase")
        if f is None:
            continue
        if f != prev:
            s.append(dict(i=i, kind="SUBSTITUTED", src="ledger phase-row transition"))
            prev = f
    SAMPLES["mobo:web"] = s
    SAMPLE_KIND["mobo:web"] = ("SUBSTITUTED", "mobo web has no driver log and no phase_entered "
                               "subclass; its phase values live on hand-typed ledger table rows "
                               "(notes='hand-typed ledger table row: <iter> | <PHASE> | ...'). "
                               "Sample point = first row of each new phase run in lane order.")


build_samples("O1")
SAMPLES_O1 = {k: list(v) for k, v in SAMPLES.items()}
build_samples("O2")
SAMPLES_O2 = {k: list(v) for k, v in SAMPLES.items()}
SAMPLES = SAMPLES_O1
SAMPLES_BY_ORDER = {"O1": SAMPLES_O1, "O2": SAMPLES_O2}
n_samples = sum(len(v) for v in SAMPLES.values())
harness.provenance(sum(len(v) for v in paired.values()), n_samples,
                   "kept only phase-selection sample points (per-lane rule in Section 1c of the output)")

# iteration-boundary substitution (Q08's sampling) — run for ALL four lanes
BSAMPLES = {}
for lane in LANES:
    bs = []
    for raw_lane, blk in INT["lanes"].items():
        if PAIRING[raw_lane] != lane:
            continue
        for b in blk["iteration_boundaries"]:
            bs.append(dict(i=b["first_event_i"], kind="SUBSTITUTED",
                           src=f"iteration boundary ({b['round_canon']},{b['iteration']}) [{raw_lane}]",
                           it_round=b["round_canon"], it=b["iteration"]))
    bs.sort(key=lambda d: (carry[d["i"]], d["i"]))
    BSAMPLES[lane] = bs
BSAMPLES_BY_ORDER = {"O1": BSAMPLES, "O2": BSAMPLES}
harness.provenance(sum(len(v) for v in paired.values()), sum(len(v) for v in BSAMPLES.values()),
                   "SUBSTITUTED sampling: iteration boundaries taken verbatim from the "
                   "intermediate's `iteration_boundaries` (= Q08's sampling)")

p("")
p("1c. sample sets actually used")
for lane in LANES:
    k, why = SAMPLE_KIND[lane]
    p(f"  {lane:<12} PRIMARY   {k:<12} n={len(SAMPLES[lane]):<4} {why}")
    p(f"  {'':<12} FALLBACK  SUBSTITUTED  n={len(BSAMPLES[lane]):<4} iteration boundaries (Q08 sampling)")

# ---------------------------------------------------------------------------
# 2. The counter
# ---------------------------------------------------------------------------
VARIANTS = {
    "V1": dict(anvil_branch=False, roundblind=False,
               desc="PRIMARY. plan-merge = intermediate is_plan_merge (mobo path test docs/plans/); "
                    "anvil has NO plan-merge rule -> no anvil OD is ever closed (see UNKNOWN note)."),
    "V2": dict(anvil_branch=True, roundblind=False,
               desc="V1 + anvil merge-commit branch-name rule (raw ~ 'oracle-plan-od-<n>')."),
    "V3": dict(anvil_branch=False, roundblind=True,
               desc="V1 with anvil ids pooled ACROSS rounds within a lane (deliberate, flagged "
                    "violation of the harness anvil scoping rule; sensitivity only)."),
    "V4": dict(anvil_branch=True, roundblind=True, desc="V2 + V3 together."),
}


def run(lane, samples, anvil_branch, roundblind, order="O1"):
    """Walk the lane; return per-sample rows plus the end state."""
    key = deround if roundblind else (lambda x: x)
    opened = {}     # scoped OD id -> i of first ruling appearance
    planned = {}    # scoped OD id -> i of first landed-plan appearance
    want = {d["i"]: d for d in samples}
    out = []
    for i in ORDERS[order][lane]:
        d = want.get(i)
        if d is not None:
            before = sorted(k for k in opened if k not in planned)
            # apply the record itself, then read the after-state
        if IS_RULING[i]:
            for s in od_ids(i):
                opened.setdefault(key(s), i)
        if IS_PLAN_MERGE[i]:
            for s in od_ids(i):
                planned.setdefault(key(s), i)
        if anvil_branch:
            for s in anvil_branch_plan_ods(i):
                planned.setdefault(key(s), i)
        if d is not None:
            after = sorted(k for k in opened if k not in planned)
            r = rows[i]
            out.append(dict(i=i, event_id=r["event_id"], repo=r["repo"], lane=lane,
                            raw_lane=f"{r['repo']}:{r['lane']}",
                            round=int_by_i[i]["round_canon"], iteration=r.get("iteration"),
                            ts=r.get("timestamp_utc"), phase=r.get("phase"),
                            tier=r.get("evidence_tier"),
                            kind=d["kind"], src=d["src"],
                            before=len(before), after=len(after),
                            before_ids=before, after_ids=after))
    return out, opened, planned


p("")
p("=" * 78)
p("SECTION 2 — OD-id first appearance on RULING events, and landed plans")
p("=" * 78)

for lane in LANES:
    firsts, plans = {}, {}
    for i in paired[lane]:
        if IS_RULING[i]:
            for s in od_ids(i):
                firsts.setdefault(s, i)
        if IS_PLAN_MERGE[i]:
            for s in od_ids(i):
                plans.setdefault(s, i)
    p("")
    p(f"  {lane}: ruling records in lane = {sum(1 for i in paired[lane] if IS_RULING[i])}, "
      f"of which carrying >=1 OD id = {sum(1 for i in paired[lane] if IS_RULING[i] and od_ids(i))}")
    p(f"    distinct scoped OD ids first-seen on a ruling: {len(firsts)}")
    for s, i in sorted(firsts.items(), key=lambda kv: paired[lane].index(kv[1])):
        pl = plans.get(s)
        p(f"      {s:<28} first ruling {rows[i]['event_id']:<12} "
          f"ts={rows[i].get('timestamp_utc')}  landed-plan={'-' if pl is None else rows[pl]['event_id']}")
    p(f"    plan-merge records in lane (is_plan_merge) = {sum(1 for i in paired[lane] if IS_PLAN_MERGE[i])}, "
      f"distinct scoped OD ids they carry = {len({s for i in paired[lane] if IS_PLAN_MERGE[i] for s in od_ids(i)})}")
    if lane.startswith("anvil"):
        cand = [i for i in paired[lane] if rows[i].get("event_class") == "pr_merged"]
        br = [i for i in cand if anvil_branch_plan_ods(i)]
        p(f"    anvil UNKNOWN plan-linkage: {len(cand)} pr_merged/merge_commit records in this lane "
          f"carry ids_referenced==[] and no path evidence -> plan linkage UNKNOWN, never counted as "
          f"planned or unplanned in V1.")
        p(f"    of those, {len(br)} have an 'oracle-plan-od-<n>' branch name (used only in V2/V4): "
          f"{[ (rows[i]['event_id'], anvil_branch_plan_ods(i)) for i in br ]}")

# ---------------------------------------------------------------------------
# 3. Full table
# ---------------------------------------------------------------------------
ALL = {}          # ALL[variant][lane][sampling]        — ordering O1 (primary)
ALLO = {}         # ALLO[order][variant][lane][sampling] — both orderings
for order in ("O1", "O2"):
    ALLO[order] = {}
    for vname, v in VARIANTS.items():
        ALLO[order][vname] = {}
        for lane in LANES:
            ALLO[order][vname][lane] = dict(
                primary=run(lane, SAMPLES_BY_ORDER[order][lane], v["anvil_branch"],
                            v["roundblind"], order)[0],
                boundary=run(lane, BSAMPLES_BY_ORDER[order][lane], v["anvil_branch"],
                             v["roundblind"], order)[0],
            )
ALL = ALLO["O1"]

HDR = (f"{'repo':<6} {'lane':<6} {'round':<7} {'it':<4} {'sample point':<14} "
       f"{'ts':<21} {'phase':<12} {'kind':<12} {'count':>5} {'after':>6}")


def table(recs):
    p(HDR)
    p("-" * len(HDR))
    for r in recs:
        p(f"{r['repo']:<6} {r['lane'].split(':')[1]:<6} {str(r['round']):<7} "
          f"{str(r['iteration']):<4} {r['event_id']:<14} {str(r['ts']):<21} "
          f"{str(r['phase']):<12} {r['kind']:<12} {r['before']:>5} {r['after']:>6}")


p("")
p("=" * 78)
p("SECTION 3 — FULL TABLE, PRIMARY sampling, variant V1 (primary)")
p("  'count' = open-unplanned OD ids BEFORE applying the sample record;")
p("  'after' = same count after applying it.")
p("=" * 78)
for lane in LANES:
    k, why = SAMPLE_KIND[lane]
    p("")
    p(f"--- {lane}  [{k}] n={len(ALL['V1'][lane]['primary'])} ---")
    table(ALL["V1"][lane]["primary"])

p("")
p("=" * 78)
p("SECTION 4 — FULL TABLE, SUBSTITUTED sampling (iteration boundaries), V1")
p("  every row here is SUBSTITUTED (Q08's sampling)")
p("=" * 78)
for lane in LANES:
    p("")
    p(f"--- {lane}  n={len(ALL['V1'][lane]['boundary'])} ---")
    table(ALL["V1"][lane]["boundary"])

# ---------------------------------------------------------------------------
# 4. Headline cuts
# ---------------------------------------------------------------------------
p("")
p("=" * 78)
p("SECTION 5 — the ORCHESTRATE (anvil web:0816, round 3.2, 2026-08-20T10:24:29Z)")
p("=" * 78)
orch_i = [i for i in range(len(rows)) if rows[i].get("phase") == "ORCHESTRATE"]
p(f"  ORCHESTRATE records in the whole corpus: {len(orch_i)} -> "
  f"{[rows[i]['event_id'] for i in orch_i]}")
for order in ("O1", "O2"):
    for vname in VARIANTS:
        hit = [r for r in ALLO[order][vname]["anvil:web"]["primary"] if r["event_id"] == "web:0816"]
        for r in hit:
            p(f"  [{order}] {vname}: count(before)={r['before']} count(after)={r['after']} "
              f"open-unplanned ids={r['before_ids']}")
        if not hit:
            p(f"  [{order}] {vname}: web:0816 not in the sample set (unexpected)")

p("")
p("  Its position among anvil:web phase-selection samples:")
seq = ALL["V1"]["anvil:web"]["primary"]
for n, r in enumerate(seq):
    if r["event_id"] == "web:0816":
        for m in range(max(0, n - 3), min(len(seq), n + 4)):
            q = seq[m]
            mark = "  <<<" if q["event_id"] == "web:0816" else ""
            p(f"    #{m:<3} {q['event_id']:<10} r{q['round']:<5} it={str(q['iteration']):<5} "
              f"{str(q['phase']):<12} count={q['before']}{mark}")

p("")
p("SECTION 5b — every sample point at anvil web round 3.2 (the ORCHESTRATE's round),")
p("             all variants x both orderings. H012 names iteration 13 specifically.")
for order in ("O1", "O2"):
    for vname in VARIANTS:
        rs = [r for r in ALLO[order][vname]["anvil:web"]["primary"] if r["round"] == "3.2"]
        p(f"  [{order}] {vname}: " + "; ".join(
            f"{r['event_id']}(it={r['iteration']},{r['phase']})={r['before']}" for r in rs))
p("  same, SUBSTITUTED (iteration boundary) sampling:")
for order in ("O1", "O2"):
    for vname in ("V1", "V3"):
        rs = [r for r in ALLO[order][vname]["anvil:web"]["boundary"] if r["round"] == "3.2"]
        p(f"  [{order}] {vname}: " + "; ".join(
            f"{r['event_id']}(it={r['iteration']},{r['phase']})={r['before']}" for r in rs))

p("")
p("=" * 78)
p("SECTION 6 — every ZERO-count sample point, with the phase it selected")
p("=" * 78)
for vname in VARIANTS:
    p("")
    p(f"### variant {vname}: {VARIANTS[vname]['desc']}")
    for samp in ("primary", "boundary"):
        tot = z = 0
        byphase = collections.Counter()
        rowsz = []
        for lane in LANES:
            for r in ALL[vname][lane][samp]:
                tot += 1
                if r["before"] == 0:
                    z += 1
                    byphase[(lane, r["phase"])] += 1
                    rowsz.append(r)
        label = "PRIMARY sampling" if samp == "primary" else "SUBSTITUTED (iteration boundary) sampling"
        p(f"  {label}: {z} zero-count of {tot} sample points")
        for k, v in sorted(byphase.items(), key=lambda kv: (kv[0][0], str(kv[0][1]))):
            p(f"      {k[0]:<12} phase={str(k[1]):<12} {v}")
        p(f"      -- every zero-count sample point, listed --")
        for r in rowsz:
            p(f"      {r['lane']:<12} {r['event_id']:<12} r{str(r['round']):<6} "
              f"it={str(r['iteration']):<5} ts={str(r['ts']):<21} phase={str(r['phase']):<12} "
              f"{r['kind']:<12} after={r['after']}  src={r['src']}")
    p(f"  NON-zero (count>=1) phases, PRIMARY sampling:")
    nz = collections.Counter()
    for lane in LANES:
        for r in ALL[vname][lane]["primary"]:
            if r["before"] >= 1:
                nz[(lane, r["phase"])] += 1
    for k, v in sorted(nz.items(), key=lambda kv: (kv[0][0], str(kv[0][1]))):
        p(f"      {k[0]:<12} phase={str(k[1]):<12} {v}")

p("")
p("=" * 78)
p("SECTION 7 — totals")
p("=" * 78)
p(f"{'variant':<8} {'sampling':<12} {'lane':<12} {'n':>5} {'zero':>6} {'>=1':>6} "
  f"{'max':>5} {'phases at count>=1'}")
for vname in VARIANTS:
    for samp in ("primary", "boundary"):
        for lane in LANES:
            rs = ALL[vname][lane][samp]
            z = sum(1 for r in rs if r["before"] == 0)
            nz = len(rs) - z
            mx = max([r["before"] for r in rs], default=0)
            phs = sorted({str(r["phase"]) for r in rs if r["before"] >= 1})
            p(f"{vname:<8} {samp:<12} {lane:<12} {len(rs):>5} {z:>6} {nz:>6} {mx:>5} {','.join(phs)}")

p("")
p("SECTION 7a — ORDERING SENSITIVITY. Same totals under O2 = pure file order.")
p("  (All 21 anvil ruling records carry the date-only stamp 2026-08-20T00:00:00Z,")
p("   so under O1 they sort to the head of their lane; under O2 they sit where the")
p("   extractor placed them. mobo is unaffected — 0 null timestamps on mobo.)")
p(f"{'order':<6} {'variant':<8} {'sampling':<12} {'lane':<12} {'n':>5} {'zero':>6} {'>=1':>6} {'max':>5}")
for order in ("O1", "O2"):
    for vname in ("V1", "V3"):
        for samp in ("primary", "boundary"):
            for lane in LANES:
                rs = ALLO[order][vname][lane][samp]
                z = sum(1 for r in rs if r["before"] == 0)
                mx = max([r["before"] for r in rs], default=0)
                p(f"{order:<6} {vname:<8} {samp:<12} {lane:<12} {len(rs):>5} {z:>6} "
                  f"{len(rs) - z:>6} {mx:>5}")
p("")
p("  O2 zero-count sample points that are NOT zero under O1 (V1, PRIMARY sampling):")
for lane in LANES:
    o1 = {r["event_id"]: r for r in ALLO["O1"]["V1"][lane]["primary"]}
    for r in ALLO["O2"]["V1"][lane]["primary"]:
        if r["before"] == 0 and o1.get(r["event_id"], {}).get("before", 0) != 0:
            p(f"    {lane:<12} {r['event_id']:<12} phase={str(r['phase']):<12} "
              f"O1={o1[r['event_id']]['before']} O2=0")
p("")
p("SECTION 7b — routing question: phases selected when count>=1 vs count==0 "
  "(PRIMARY sampling, V1), pooled over all four lanes")
for label, test in (("count>=1", lambda r: r["before"] >= 1), ("count==0", lambda r: r["before"] == 0)):
    c = collections.Counter()
    for lane in LANES:
        for r in ALL["V1"][lane]["primary"]:
            if test(r):
                c[str(r["phase"])] += 1
    tot = sum(c.values())
    p(f"  {label}: n={tot}  " + ", ".join(f"{k}={v}" for k, v in sorted(c.items())))

p("")
p("SECTION 7c — same, SUBSTITUTED (iteration boundary) sampling, V1")
for label, test in (("count>=1", lambda r: r["before"] >= 1), ("count==0", lambda r: r["before"] == 0)):
    c = collections.Counter()
    for lane in LANES:
        for r in ALL["V1"][lane]["boundary"]:
            if test(r):
                c[str(r["phase"])] += 1
    tot = sum(c.values())
    p(f"  {label}: n={tot}  " + ", ".join(f"{k}={v}" for k, v in sorted(c.items())))

# ---------------------------------------------------------------------------
# 5. Data limits realised as numbers
# ---------------------------------------------------------------------------
p("")
p("=" * 78)
p("SECTION 8 — data limits, as numbers")
p("=" * 78)
n_od_scoped = len({s for i in range(len(rows)) for s in od_ids(i)})
p(f"  distinct scoped OD ids anywhere in the corpus: {n_od_scoped}")
for lane in LANES:
    ids_all = {s for i in paired[lane] for s in od_ids(i)}
    ids_rule = {s for i in paired[lane] if IS_RULING[i] for s in od_ids(i)}
    ids_plan = {s for i in paired[lane] if IS_PLAN_MERGE[i] for s in od_ids(i)}
    p(f"  {lane:<12} OD ids seen on any event={len(ids_all):<4} on a ruling={len(ids_rule):<4} "
      f"on a plan-merge={len(ids_plan):<4} ruled-but-never-planned={len(ids_rule - ids_plan)}")
p("")
p("  anvil:web round 3.2 (the ORCHESTRATE's round) — scoped id space:")
r32 = {s for i in paired["anvil:web"] for s in od_ids(i) if s.startswith("anvil:web:3.2:")}
r32r = {s for i in paired["anvil:web"] if IS_RULING[i] for s in od_ids(i) if s.startswith("anvil:web:3.2:")}
p(f"    OD ids referenced by ANY anvil:web:3.2 event: {len(r32)} -> {sorted(r32)}")
p(f"    OD ids referenced by a RULING event in 3.2:  {len(r32r)} -> {sorted(r32r)}")
p(f"    ruling records with round_canon=='3.2' in anvil:web: "
  f"{sum(1 for i in paired['anvil:web'] if IS_RULING[i] and int_by_i[i]['round_canon'] == '3.2')}")
p("")
nullts = sum(1 for r in rows if r.get("timestamp_utc") is None)
p(f"  null timestamp_utc: {nullts}/1650 (all anvil). Ordering therefore uses the "
  f"intermediate's carry-forward rule, re-derived and asserted equal above.")
p(f"  null iteration on the PRIMARY sample points: " + ", ".join(
    f"{lane}={sum(1 for r in ALL['V1'][lane]['primary'] if r['iteration'] is None)}/"
    f"{len(ALL['V1'][lane]['primary'])}" for lane in LANES))

print("\n".join(OUT))
print()
print("PROVENANCE")
print(harness.dump_provenance())
```

---

## 3. Raw output, verbatim

```text
ordering check: re-derived carry-forward order reproduces the intermediate's
                `events` order in all 7 raw lanes, index for index.
boolean check: independent recompute of is_ruling (R2) and is_plan_merge disagrees with the intermediate on 0 / 0 of 1650 records.

==============================================================================
SECTION 1 — what a 'phase-selection event' IS in each lane
==============================================================================

1a. phase field population, per RAW lane
  anvil:local          n=633   phase non-null=155   values=[('MERGE', 4), ('ORACLE', 61), ('SETUP', 3), ('STEWARD', 21), ('STOP', 1), ('WAIT', 65)]
  anvil:web            n=401   phase non-null=82    values=[('ORACLE', 49), ('ORCHESTRATE', 1), ('PLAN', 11), ('SETUP', 3), ('STEWARD', 14), ('STOP', 1), ('WAIT', 3)]
  mobo:ledger-local    n=78    phase non-null=25    values=[('DRIVER START', 2), ('EVIDENCE LANDED', 1), ('EVIDENCE SECURED BY HAND', 1), ('LANE CLEAR', 1), ('MID WRAP-UP', 1), ('ORACLE', 1), ('PR MERGED', 1), ('PRE-DRIVER', 1), ('PRE-DRIVER PR', 1), ('RESTART/BLOCKED', 1), ('RESTART/CLEANUP', 1), ('RESTART/READY', 1), ('RESTART/UPDATE', 3), ('RIG/BLOCKED', 1), ('RIG/GATED', 1), ('RIG/GATED-BOTH', 1), ('RIG/WAIT', 1), ('RUN STOPPED', 3), ('SETUP/UPDATE', 1), ('STEWARD', 1)]
  mobo:ledger-web      n=67    phase non-null=0     values=[]
  mobo:local           n=287   phase non-null=189   values=[('ORACLE', 35), ('STEWARD', 53), ('WAIT', 101)]
  mobo:runner          n=7     phase non-null=0     values=[]
  mobo:web             n=177   phase non-null=93    values=[('ORACLE', 22), ('PLAN', 2), ('READY', 1), ('RESTART', 2), ('STEWARD', 24), ('WAIT', 42)]

1b. candidate phase-selection markers found in the corpus
  anvil:local          event_subclass='phase_entered' [driver_log/recorded]           51
  anvil:local          event_subclass='phase_entered' [ledger/reconstructed]          18
  anvil:local          event_subclass='phase_entered' [run_report/recorded]           26
  anvil:web            event_subclass='phase_entered' [ledger/reconstructed]          34
  mobo:local           notes='loop iteration marker' (driver run.md loop record)      42

1c. sample sets actually used
  mobo:local   PRIMARY   GENUINE      n=42   mobo run.md driver-loop records (notes='loop iteration marker'; phase+iteration on every one)
               FALLBACK  SUBSTITUTED  n=46   iteration boundaries (Q08 sampling)
  mobo:web     PRIMARY   SUBSTITUTED  n=43   mobo web has no driver log and no phase_entered subclass; its phase values live on hand-typed ledger table rows (notes='hand-typed ledger table row: <iter> | <PHASE> | ...'). Sample point = first row of each new phase run in lane order.
               FALLBACK  SUBSTITUTED  n=23   iteration boundaries (Q08 sampling)
  anvil:local  PRIMARY   GENUINE      n=95   anvil event_subclass='phase_entered' (51 driver_log/recorded, 26 run_report/recorded, 18 ledger/reconstructed)
               FALLBACK  SUBSTITUTED  n=80   iteration boundaries (Q08 sampling)
  anvil:web    PRIMARY   GENUINE      n=34   anvil event_subclass='phase_entered' (all 34 ledger/reconstructed — the web ledger's phase rows; there is no machine driver log in this lane)
               FALLBACK  SUBSTITUTED  n=28   iteration boundaries (Q08 sampling)

==============================================================================
SECTION 2 — OD-id first appearance on RULING events, and landed plans
==============================================================================

  mobo:local: ruling records in lane = 8, of which carrying >=1 OD id = 8
    distinct scoped OD ids first-seen on a ruling: 22
      mobo:local:OD-13             first ruling local-0011   ts=2026-08-20T09:01:17Z  landed-plan=local-0182
      mobo:local:OD-14             first ruling local-0011   ts=2026-08-20T09:01:17Z  landed-plan=-
      mobo:local:OD-5              first ruling local-0011   ts=2026-08-20T09:01:17Z  landed-plan=local-0182
      mobo:local:OD-1              first ruling local-0011   ts=2026-08-20T09:01:17Z  landed-plan=-
      mobo:local:OD-10             first ruling local-0011   ts=2026-08-20T09:01:17Z  landed-plan=local-0116
      mobo:local:OD-11             first ruling local-0011   ts=2026-08-20T09:01:17Z  landed-plan=local-0059
      mobo:local:OD-12             first ruling local-0011   ts=2026-08-20T09:01:17Z  landed-plan=local-0059
      mobo:local:OD-2              first ruling local-0011   ts=2026-08-20T09:01:17Z  landed-plan=-
      mobo:local:OD-3              first ruling local-0011   ts=2026-08-20T09:01:17Z  landed-plan=-
      mobo:local:OD-4              first ruling local-0011   ts=2026-08-20T09:01:17Z  landed-plan=local-0182
      mobo:local:OD-6              first ruling local-0011   ts=2026-08-20T09:01:17Z  landed-plan=local-0059
      mobo:local:OD-7              first ruling local-0011   ts=2026-08-20T09:01:17Z  landed-plan=local-0059
      mobo:local:OD-8              first ruling local-0011   ts=2026-08-20T09:01:17Z  landed-plan=local-0059
      mobo:local:OD-9              first ruling local-0011   ts=2026-08-20T09:01:17Z  landed-plan=local-0130
      mobo:local:OD-15             first ruling local-0031   ts=2026-08-20T09:15:51Z  landed-plan=local-0059
      mobo:local:OD-16             first ruling local-0073   ts=2026-08-20T10:44:30Z  landed-plan=local-0087
      mobo:local:OD-17             first ruling local-0099   ts=2026-08-20T11:06:32Z  landed-plan=-
      mobo:local:OD-18             first ruling local-0158   ts=2026-08-20T12:09:51Z  landed-plan=-
      mobo:local:OD-19             first ruling local-0194   ts=2026-08-20T12:48:11Z  landed-plan=-
      mobo:local:OD-20             first ruling local-0194   ts=2026-08-20T12:48:11Z  landed-plan=-
      mobo:local:OD-21             first ruling local-0221   ts=2026-08-20T13:00:46Z  landed-plan=-
      mobo:local:OD-22             first ruling local-0240   ts=2026-08-20T13:16:45Z  landed-plan=-
    plan-merge records in lane (is_plan_merge) = 14, distinct scoped OD ids they carry = 12

  mobo:web: ruling records in lane = 20, of which carrying >=1 OD id = 18
    distinct scoped OD ids first-seen on a ruling: 15
      mobo:web:OD-13               first ruling web-0020     ts=2026-08-20T08:56:00Z  landed-plan=-
      mobo:web:OD-5                first ruling web-0020     ts=2026-08-20T08:56:00Z  landed-plan=-
      mobo:web:OD-4                first ruling web-0054     ts=2026-08-20T10:30:28Z  landed-plan=-
      mobo:web:OD-6                first ruling web-0067     ts=2026-08-20T10:39:00Z  landed-plan=web-0084
      mobo:web:OD-14               first ruling web-0075     ts=2026-08-20T10:46:34Z  landed-plan=web-0084
      mobo:web:OD-11               first ruling web-0075     ts=2026-08-20T10:46:34Z  landed-plan=web-0084
      mobo:web:OD-7                first ruling web-0075     ts=2026-08-20T10:46:34Z  landed-plan=web-0084
      mobo:web:OD-8                first ruling web-0092     ts=2026-08-20T10:58:37Z  landed-plan=web-0084
      mobo:web:OD-15               first ruling web-0095     ts=2026-08-20T11:03:12Z  landed-plan=web-0111
      mobo:web:OD-10               first ruling web-0095     ts=2026-08-20T11:03:12Z  landed-plan=web-0129
      mobo:web:OD-12               first ruling web-0095     ts=2026-08-20T11:03:12Z  landed-plan=web-0084
      mobo:web:OD-16               first ruling web-0121     ts=2026-08-20T12:42:45Z  landed-plan=web-0129
      mobo:web:OD-17               first ruling web-0145     ts=2026-08-20T13:17:18Z  landed-plan=web-0151
      mobo:web:OD-9                first ruling web-0145     ts=2026-08-20T13:17:18Z  landed-plan=web-0138
      mobo:web:OD-18               first ruling web-0157     ts=2026-08-20T13:40:25Z  landed-plan=-
    plan-merge records in lane (is_plan_merge) = 12, distinct scoped OD ids they carry = 11

  anvil:local: ruling records in lane = 5, of which carrying >=1 OD id = 5
    distinct scoped OD ids first-seen on a ruling: 5
      anvil:local:3.6:OD-1         first ruling local:0502   ts=2026-08-20T00:00:00Z  landed-plan=-
      anvil:local:3.6:OD-2         first ruling local:0503   ts=2026-08-20T00:00:00Z  landed-plan=-
      anvil:local:3.6:OD-3         first ruling local:0504   ts=2026-08-20T00:00:00Z  landed-plan=-
      anvil:local:3.6:OD-4         first ruling local:0505   ts=2026-08-20T00:00:00Z  landed-plan=-
      anvil:local:3.6:OD-5         first ruling local:0506   ts=2026-08-20T00:00:00Z  landed-plan=-
    plan-merge records in lane (is_plan_merge) = 0, distinct scoped OD ids they carry = 0
    anvil UNKNOWN plan-linkage: 16 pr_merged/merge_commit records in this lane carry ids_referenced==[] and no path evidence -> plan linkage UNKNOWN, never counted as planned or unplanned in V1.
    of those, 1 have an 'oracle-plan-od-<n>' branch name (used only in V2/V4): [('local:0530', ['anvil:local:3.6:OD-1'])]

  anvil:web: ruling records in lane = 16, of which carrying >=1 OD id = 16
    distinct scoped OD ids first-seen on a ruling: 16
      anvil:web:3:OD-1             first ruling web:0707     ts=2026-08-20T00:00:00Z  landed-plan=-
      anvil:web:3:OD-2             first ruling web:0708     ts=2026-08-20T00:00:00Z  landed-plan=-
      anvil:web:3:OD-3             first ruling web:0709     ts=2026-08-20T00:00:00Z  landed-plan=-
      anvil:web:3.1:OD-1           first ruling web:0748     ts=2026-08-20T00:00:00Z  landed-plan=-
      anvil:web:3.1:OD-2           first ruling web:0749     ts=2026-08-20T00:00:00Z  landed-plan=-
      anvil:web:3.1:OD-3           first ruling web:0750     ts=2026-08-20T00:00:00Z  landed-plan=-
      anvil:web:3.6:OD-1           first ruling web:0876     ts=2026-08-20T00:00:00Z  landed-plan=-
      anvil:web:3.6:OD-2           first ruling web:0877     ts=2026-08-20T00:00:00Z  landed-plan=-
      anvil:web:3.6:OD-3           first ruling web:0878     ts=2026-08-20T00:00:00Z  landed-plan=-
      anvil:web:3.6:OD-4           first ruling web:0879     ts=2026-08-20T00:00:00Z  landed-plan=-
      anvil:web:3.6:OD-5           first ruling web:0880     ts=2026-08-20T00:00:00Z  landed-plan=-
      anvil:web:3.6:OD-6           first ruling web:0881     ts=2026-08-20T00:00:00Z  landed-plan=-
      anvil:web:3.6:OD-7           first ruling web:0882     ts=2026-08-20T00:00:00Z  landed-plan=-
      anvil:web:3.6:OD-8           first ruling web:0883     ts=2026-08-20T00:00:00Z  landed-plan=-
      anvil:web:3.6:OD-9           first ruling web:0884     ts=2026-08-20T00:00:00Z  landed-plan=-
      anvil:web:3.6:OD-10          first ruling web:0885     ts=2026-08-20T00:00:00Z  landed-plan=-
    plan-merge records in lane (is_plan_merge) = 0, distinct scoped OD ids they carry = 0
    anvil UNKNOWN plan-linkage: 12 pr_merged/merge_commit records in this lane carry ids_referenced==[] and no path evidence -> plan linkage UNKNOWN, never counted as planned or unplanned in V1.
    of those, 3 have an 'oracle-plan-od-<n>' branch name (used only in V2/V4): [('web:0896', ['anvil:web:3.6:OD-1']), ('web:0919', ['anvil:web:3.6:OD-5']), ('web:0929', ['anvil:web:3.6:OD-8'])]

==============================================================================
SECTION 3 — FULL TABLE, PRIMARY sampling, variant V1 (primary)
  'count' = open-unplanned OD ids BEFORE applying the sample record;
  'after' = same count after applying it.
==============================================================================

--- mobo:local  [GENUINE] n=42 ---
repo   lane   round   it   sample point   ts                    phase        kind         count  after
------------------------------------------------------------------------------------------------------
mobo   local  None    1    local-0008     2026-08-20T08:55:41Z  ORACLE       GENUINE          0      0
mobo   local  None    2    local-0013     2026-08-20T09:01:52Z  WAIT         GENUINE         14     14
mobo   local  None    3    local-0018     2026-08-20T09:03:58Z  STEWARD      GENUINE         14     14
mobo   local  None    4    local-0024     2026-08-20T09:07:47Z  WAIT         GENUINE         14     14
mobo   local  None    5    local-0028     2026-08-20T09:09:23Z  ORACLE       GENUINE         14     14
mobo   local  None    6    local-0034     2026-08-20T09:16:22Z  WAIT         GENUINE         15     15
mobo   local  None    7    local-0038     2026-08-20T09:18:32Z  STEWARD      GENUINE         15     15
mobo   local  None    8    local-0044     2026-08-20T09:18:35Z  STEWARD      GENUINE         15     15
mobo   local  None    1    local-0056     2026-08-20T10:29:28Z  STEWARD      GENUINE         15     15
mobo   local  None    2    local-0065     2026-08-20T10:37:31Z  WAIT         GENUINE          9      9
mobo   local  None    3    local-0070     2026-08-20T10:40:07Z  ORACLE       GENUINE          9      9
mobo   local  None    4    local-0079     2026-08-20T10:45:28Z  WAIT         GENUINE         10     10
mobo   local  None    5    local-0084     2026-08-20T10:48:05Z  STEWARD      GENUINE         10     10
mobo   local  None    6    local-0091     2026-08-20T10:59:01Z  WAIT         GENUINE          9      9
mobo   local  None    7    local-0096     2026-08-20T11:02:10Z  ORACLE       GENUINE          9      9
mobo   local  None    8    local-0102     2026-08-20T11:07:05Z  WAIT         GENUINE         10     10
mobo   local  None    1    local-0113     2026-08-20T11:25:53Z  STEWARD      GENUINE         10     10
mobo   local  None    2    local-0122     2026-08-20T11:36:08Z  WAIT         GENUINE          9      9
mobo   local  None    3    local-0127     2026-08-20T11:39:15Z  STEWARD      GENUINE          9      9
mobo   local  None    4    local-0136     2026-08-20T11:50:32Z  WAIT         GENUINE          8      8
mobo   local  None    5    local-0141     2026-08-20T11:53:09Z  STEWARD      GENUINE          8      8
mobo   local  None    6    local-0150     2026-08-20T12:04:22Z  WAIT         GENUINE          8      8
mobo   local  None    7    local-0155     2026-08-20T12:07:30Z  ORACLE       GENUINE          8      8
mobo   local  None    8    local-0162     2026-08-20T12:10:09Z  WAIT         GENUINE          9      9
mobo   local  None    9    local-0167     2026-08-20T12:11:44Z  STEWARD      GENUINE          9      9
mobo   local  None    10   local-0174     2026-08-20T12:20:49Z  WAIT         GENUINE          9      9
mobo   local  None    11   local-0179     2026-08-20T12:23:26Z  STEWARD      GENUINE          9      9
mobo   local  None    12   local-0186     2026-08-20T12:40:11Z  WAIT         GENUINE          6      6
mobo   local  None    13   local-0191     2026-08-20T12:42:49Z  ORACLE       GENUINE          6      6
mobo   local  None    14   local-0198     2026-08-20T12:48:34Z  WAIT         GENUINE          8      8
mobo   local  None    15   local-0203     2026-08-20T12:50:10Z  STEWARD      GENUINE          8      8
mobo   local  None    16   local-0212     2026-08-20T12:53:29Z  WAIT         GENUINE          8      8
mobo   local  None    17   local-0217     2026-08-20T12:55:35Z  ORACLE       GENUINE          8      8
mobo   local  None    18   local-0225     2026-08-20T13:01:07Z  WAIT         GENUINE          9      9
mobo   local  None    19   local-0232     2026-08-20T13:03:14Z  WAIT         GENUINE          9      9
mobo   local  None    20   local-0237     2026-08-20T13:05:52Z  ORACLE       GENUINE          9      9
mobo   local  None    21   local-0246     2026-08-20T13:17:07Z  WAIT         GENUINE         10     10
mobo   local  None    22   local-0253     2026-08-20T13:19:14Z  WAIT         GENUINE         10     10
mobo   local  None    23   local-0260     2026-08-20T13:26:33Z  WAIT         GENUINE         10     10
mobo   local  None    24   local-0268     2026-08-20T13:34:59Z  WAIT         GENUINE         10     10
mobo   local  None    25   local-0275     2026-08-20T13:44:16Z  WAIT         GENUINE         10     10
mobo   local  None    26   local-0282     2026-08-20T13:49:28Z  WAIT         GENUINE         10     10

--- mobo:web  [SUBSTITUTED] n=43 ---
repo   lane   round   it   sample point   ts                    phase        kind         count  after
------------------------------------------------------------------------------------------------------
mobo   web    None    1    web-0019       2026-08-20T08:52:00Z  ORACLE       SUBSTITUTED      0      0
mobo   web    None    1    web-0023       2026-08-20T08:57:08Z  WAIT         SUBSTITUTED      2      2
mobo   web    None    None web-0029       2026-08-20T09:25:08Z  RESTART      SUBSTITUTED      2      2
mobo   web    None    1    web-0037       2026-08-20T09:33:36Z  ORACLE       SUBSTITUTED      2      2
mobo   web    None    1    web-0039       2026-08-20T09:38:26Z  WAIT         SUBSTITUTED      2      2
mobo   web    None    None web-0046       2026-08-20T10:24:09Z  RESTART      SUBSTITUTED      2      2
mobo   web    None    1    web-0053       2026-08-20T10:27:18Z  ORACLE       SUBSTITUTED      2      2
mobo   web    None    1    web-0058       2026-08-20T10:31:44Z  WAIT         SUBSTITUTED      3      3
mobo   web    None    2    web-0064       2026-08-20T10:34:00Z  STEWARD      SUBSTITUTED      3      3
mobo   web    None    2    web-0070       2026-08-20T10:41:00Z  WAIT         SUBSTITUTED      4      4
mobo   web    None    3    web-0074       2026-08-20T10:43:00Z  ORACLE       SUBSTITUTED      4      4
mobo   web    None    3    web-0079       2026-08-20T10:48:00Z  WAIT         SUBSTITUTED      7      7
mobo   web    None    4    web-0080       2026-08-20T10:49:00Z  STEWARD      SUBSTITUTED      7      7
mobo   web    None    3    web-0081       2026-08-20T10:49:05Z  WAIT         SUBSTITUTED      7      7
mobo   web    None    4    web-0085       2026-08-20T10:55:00Z  STEWARD      SUBSTITUTED      3      3
mobo   web    None    4    web-0090       2026-08-20T10:56:00Z  WAIT         SUBSTITUTED      3      3
mobo   web    None    5    web-0091       2026-08-20T10:58:00Z  ORACLE       SUBSTITUTED      3      3
mobo   web    None    4    web-0092       2026-08-20T10:58:37Z  WAIT         SUBSTITUTED      3      3
mobo   web    None    5    web-0097       2026-08-20T11:03:57Z  ORACLE       SUBSTITUTED      5      5
mobo   web    None    5    web-0098       2026-08-20T11:05:00Z  WAIT         SUBSTITUTED      5      5
mobo   web    None    6    web-0102       2026-08-20T11:06:00Z  STEWARD      SUBSTITUTED      5      5
mobo   web    None    None web-0108       2026-08-20T11:26:00Z  READY        SUBSTITUTED      5      5
mobo   web    None    1    web-0109       2026-08-20T11:27:00Z  STEWARD      SUBSTITUTED      5      5
mobo   web    None    1    web-0116       2026-08-20T11:36:00Z  WAIT         SUBSTITUTED      4      4
mobo   web    None    2    web-0119       2026-08-20T12:40:00Z  ORACLE       SUBSTITUTED      4      4
mobo   web    None    2    web-0124       2026-08-20T12:45:16Z  WAIT         SUBSTITUTED      5      5
mobo   web    None    3    web-0128       2026-08-20T12:47:00Z  STEWARD      SUBSTITUTED      5      5
mobo   web    None    3    web-0132       2026-08-20T12:59:00Z  WAIT         SUBSTITUTED      3      3
mobo   web    None    4    web-0134       2026-08-20T13:00:00Z  STEWARD      SUBSTITUTED      3      3
mobo   web    None    3    web-0135       2026-08-20T13:00:05Z  WAIT         SUBSTITUTED      3      3
mobo   web    None    4    web-0140       2026-08-20T13:11:54Z  STEWARD      SUBSTITUTED      3      3
mobo   web    None    5    web-0141       2026-08-20T13:13:00Z  ORACLE       SUBSTITUTED      3      3
mobo   web    None    4    web-0144       2026-08-20T13:13:22Z  WAIT         SUBSTITUTED      3      3
mobo   web    None    5    web-0147       2026-08-20T13:20:59Z  ORACLE       SUBSTITUTED      4      4
mobo   web    None    5    web-0149       2026-08-20T13:22:59Z  WAIT         SUBSTITUTED      4      4
mobo   web    None    6    web-0150       2026-08-20T13:23:00Z  STEWARD      SUBSTITUTED      4      4
mobo   web    None    6    web-0155       2026-08-20T13:36:30Z  WAIT         SUBSTITUTED      3      3
mobo   web    None    7    web-0156       2026-08-20T13:37:00Z  ORACLE       SUBSTITUTED      3      3
mobo   web    None    7    web-0161       2026-08-20T13:43:39Z  WAIT         SUBSTITUTED      4      4
mobo   web    None    8    web-0162       2026-08-20T13:44:00Z  STEWARD      SUBSTITUTED      4      4
mobo   web    None    8    web-0170       2026-08-20T15:34:23Z  WAIT         SUBSTITUTED      4      4
mobo   web    None    9    web-0171       2026-08-20T15:35:00Z  PLAN         SUBSTITUTED      4      4
mobo   web    None    9    web-0176       2026-08-20T15:46:33Z  WAIT         SUBSTITUTED      4      4

--- anvil:local  [GENUINE] n=95 ---
repo   lane   round   it   sample point   ts                    phase        kind         count  after
------------------------------------------------------------------------------------------------------
anvil  local  2.0     1    local:0039     2026-08-19T23:27:25Z  ORACLE       GENUINE          0      0
anvil  local  2.0     1    local:0044     None                  ORACLE       GENUINE          0      0
anvil  local  2.1     1    local:0058     2026-08-19T23:44:57Z  ORACLE       GENUINE          0      0
anvil  local  2.1     1    local:0066     None                  ORACLE       GENUINE          0      0
anvil  local  2.1     2    local:0068     None                  WAIT         GENUINE          0      0
anvil  local  2.1     3    local:0072     None                  WAIT         GENUINE          0      0
anvil  local  2.1     4    local:0076     None                  WAIT         GENUINE          0      0
anvil  local  2.1     5    local:0080     None                  WAIT         GENUINE          0      0
anvil  local  2.2     1    local:0093     2026-08-20T01:28:30Z  ORACLE       GENUINE          5      5
anvil  local  2.2     1    local:0094     2026-08-20T01:28:30Z  ORACLE       GENUINE          5      5
anvil  local  2.2     2    local:0097     2026-08-20T01:39:11Z  WAIT         GENUINE          5      5
anvil  local  2.2     3    local:0101     2026-08-20T01:53:58Z  WAIT         GENUINE          5      5
anvil  local  2.2     4    local:0105     2026-08-20T02:00:21Z  WAIT         GENUINE          5      5
anvil  local  2.2     1    local:0111     None                  ORACLE       GENUINE          5      5
anvil  local  2.2     2    local:0113     None                  WAIT         GENUINE          5      5
anvil  local  2.2     3    local:0117     None                  WAIT         GENUINE          5      5
anvil  local  2.2     4    local:0121     None                  WAIT         GENUINE          5      5
anvil  local  3.1     1    local:0151     2026-08-20T02:26:52Z  ORACLE       GENUINE          5      5
anvil  local  3.1     2    local:0152     2026-08-20T02:36:53Z  WAIT         GENUINE          5      5
anvil  local  3.1     1    local:0157     None                  ORACLE       GENUINE          5      5
anvil  local  3.1     2    local:0159     None                  WAIT         GENUINE          5      5
anvil  local  3.1     3    local:0163     None                  WAIT         GENUINE          5      5
anvil  local  3.1     4    local:0167     None                  WAIT         GENUINE          5      5
anvil  local  3.2     1    local:0194     2026-08-20T08:09:37Z  ORACLE       GENUINE          5      5
anvil  local  3.2     1    local:0195     2026-08-20T08:09:37Z  ORACLE       GENUINE          5      5
anvil  local  3.2     2    local:0198     2026-08-20T08:21:57Z  WAIT         GENUINE          5      5
anvil  local  3.2     2    local:0199     2026-08-20T08:21:57Z  WAIT         GENUINE          5      5
anvil  local  3.2     3    local:0206     2026-08-20T08:30:22Z  STEWARD      GENUINE          5      5
anvil  local  3.2     3    local:0207     2026-08-20T08:30:22Z  STEWARD      GENUINE          5      5
anvil  local  3.2     4    local:0210     2026-08-20T08:34:38Z  WAIT         GENUINE          5      5
anvil  local  3.2     4    local:0211     2026-08-20T08:34:38Z  WAIT         GENUINE          5      5
anvil  local  3.2     5    local:0215     2026-08-20T08:36:14Z  ORACLE       GENUINE          5      5
anvil  local  3.2     5    local:0216     2026-08-20T08:36:14Z  ORACLE       GENUINE          5      5
anvil  local  3.2     6    local:0220     2026-08-20T08:43:50Z  ORACLE       GENUINE          5      5
anvil  local  3.2     7    local:0224     2026-08-20T08:49:34Z  ORACLE       GENUINE          5      5
anvil  local  3.2     8    local:0228     2026-08-20T08:55:21Z  ORACLE       GENUINE          5      5
anvil  local  3.2     9    local:0232     2026-08-20T09:01:10Z  ORACLE       GENUINE          5      5
anvil  local  3.2     10   local:0236     2026-08-20T09:08:07Z  ORACLE       GENUINE          5      5
anvil  local  3.2     11   local:0239     2026-08-20T09:13:18Z  WAIT         GENUINE          5      5
anvil  local  3.2     12   local:0242     2026-08-20T09:15:24Z  STEWARD      GENUINE          5      5
anvil  local  3.2     13   local:0245     2026-08-20T09:15:28Z  STEWARD      GENUINE          5      5
anvil  local  3.2     14   local:0248     2026-08-20T09:22:17Z  WAIT         GENUINE          5      5
anvil  local  3.2     1    local:0253     None                  ORACLE       GENUINE          5      5
anvil  local  3.2     2    local:0255     None                  WAIT         GENUINE          5      5
anvil  local  3.2     3    local:0259     None                  STEWARD      GENUINE          5      5
anvil  local  3.2     4    local:0261     None                  WAIT         GENUINE          5      5
anvil  local  3.2     5    local:0264     None                  ORACLE       GENUINE          5      5
anvil  local  3.2     6    local:0268     None                  ORACLE       GENUINE          5      5
anvil  local  3.2     7    local:0272     None                  ORACLE       GENUINE          5      5
anvil  local  3.2     8    local:0276     None                  ORACLE       GENUINE          5      5
anvil  local  3.2     9    local:0280     None                  ORACLE       GENUINE          5      5
anvil  local  3.2     1    local:0285     None                  ORACLE       GENUINE          5      5
anvil  local  3.2     2    local:0287     None                  WAIT         GENUINE          5      5
anvil  local  3.2     3    local:0291     None                  STEWARD      GENUINE          5      5
anvil  local  3.2     4    local:0293     None                  WAIT         GENUINE          5      5
anvil  local  3.2     5    local:0296     None                  ORACLE       GENUINE          5      5
anvil  local  3.2     6    local:0300     None                  ORACLE       GENUINE          5      5
anvil  local  3.2     7    local:0304     None                  ORACLE       GENUINE          5      5
anvil  local  3.2     8    local:0308     None                  ORACLE       GENUINE          5      5
anvil  local  3.2     9    local:0312     None                  ORACLE       GENUINE          5      5
anvil  local  3.2     10   local:0316     None                  ORACLE       GENUINE          5      5
anvil  local  3.2     11   local:0318     None                  WAIT         GENUINE          5      5
anvil  local  3.2     12   local:0321     None                  STEWARD      GENUINE          5      5
anvil  local  3.2     13   local:0324     None                  STEWARD      GENUINE          5      5
anvil  local  3.2     14   local:0326     None                  WAIT         GENUINE          5      5
anvil  local  3.3     1    local:0362     2026-08-20T10:23:17Z  ORACLE       GENUINE          5      5
anvil  local  3.3     1    local:0367     None                  ORACLE       GENUINE          5      5
anvil  local  3.4     1    local:0388     2026-08-20T11:10:19Z  ORACLE       GENUINE          5      5
anvil  local  3.4     1    local:0394     None                  ORACLE       GENUINE          5      5
anvil  local  3.4     1    local:0402     None                  ORACLE       GENUINE          5      5
anvil  local  3.5     1    local:0408     2026-08-20T11:37:05Z  ORACLE       GENUINE          5      5
anvil  local  3.5     2    local:0411     2026-08-20T11:44:22Z  WAIT         GENUINE          5      5
anvil  local  3.5     3    local:0413     2026-08-20T11:47:59Z  SETUP        GENUINE          5      5
anvil  local  3.5     1    local:0419     None                  ORACLE       GENUINE          5      5
anvil  local  3.5     2    local:0423     None                  WAIT         GENUINE          5      5
anvil  local  3.5     3    local:0427     None                  SETUP        GENUINE          5      5
anvil  local  3.6     1    local:0441     2026-08-20T13:03:42Z  ORACLE       GENUINE          5      5
anvil  local  3.6     1    local:0512     2026-08-20T13:03:42Z  ORACLE       GENUINE          5      5
anvil  local  3.6     2    local:0442     2026-08-20T13:10:21Z  WAIT         GENUINE          5      5
anvil  local  3.6     2    local:0517     2026-08-20T13:10:21Z  WAIT         GENUINE          5      5
anvil  local  3.6     3    local:0444     2026-08-20T13:15:31Z  STEWARD      GENUINE          5      5
anvil  local  3.6     3    local:0522     2026-08-20T13:15:31Z  STEWARD      GENUINE          5      5
anvil  local  3.6     4    local:0528     2026-08-20T13:19:42Z  WAIT         GENUINE          5      5
anvil  local  3.6     5    local:0533     2026-08-20T13:21:18Z  ORACLE       GENUINE          5      5
anvil  local  3.6     6    local:0539     2026-08-20T13:26:15Z  WAIT         GENUINE          5      5
anvil  local  3.6     7    local:0544     2026-08-20T13:28:21Z  STEWARD      GENUINE          5      5
anvil  local  3.6     1    local:0453     None                  ORACLE       GENUINE          5      5
anvil  local  3.6     2    local:0456     None                  WAIT         GENUINE          5      5
anvil  local  3.6     3    local:0460     None                  STEWARD      GENUINE          5      5
anvil  local  3.6     4    local:0464     None                  WAIT         GENUINE          5      5
anvil  local  3.6     5    local:0468     None                  ORACLE       GENUINE          5      5
anvil  local  3.6     6    local:0472     None                  WAIT         GENUINE          5      5
anvil  local  3.6     7    local:0476     None                  STEWARD      GENUINE          5      5
anvil  local  3.6     8    local:0481     None                  STEWARD      GENUINE          5      5
anvil  local  3.6     8    local:0549     2026-08-20T13:28:25Z  STEWARD      GENUINE          5      5

--- anvil:web  [GENUINE] n=34 ---
repo   lane   round   it   sample point   ts                    phase        kind         count  after
------------------------------------------------------------------------------------------------------
anvil  web    3       1    web:0720       2026-08-20T01:30:45Z  ORACLE       GENUINE         16     16
anvil  web    3.1     None web:0754       2026-08-20T02:28:52Z  SETUP        GENUINE         16     16
anvil  web    3.1     1    web:0756       2026-08-20T02:29:11Z  ORACLE       GENUINE         16     16
anvil  web    3.2     None web:0781       2026-08-20T08:09:54Z  SETUP        GENUINE         16     16
anvil  web    3.2     1    web:0782       2026-08-20T08:10:13Z  ORACLE       GENUINE         16     16
anvil  web    3.2     2    web:0787       2026-08-20T08:21:52Z  STEWARD      GENUINE         16     16
anvil  web    3.2     3    web:0791       2026-08-20T08:29:09Z  ORACLE       GENUINE         16     16
anvil  web    3.2     4    web:0793       2026-08-20T08:35:55Z  STEWARD      GENUINE         16     16
anvil  web    3.2     5    web:0796       2026-08-20T08:51:27Z  ORACLE       GENUINE         16     16
anvil  web    3.2     5    web:0797       2026-08-20T08:52:12Z  ORACLE       GENUINE         16     16
anvil  web    3.2     6    web:0800       2026-08-20T09:01:07Z  STEWARD      GENUINE         16     16
anvil  web    3.2     7    web:0803       2026-08-20T09:10:02Z  PLAN         GENUINE         16     16
anvil  web    3.2     8    web:0806       2026-08-20T09:25:46Z  ORACLE       GENUINE         16     16
anvil  web    3.2     9    web:0807       2026-08-20T09:38:34Z  PLAN         GENUINE         16     16
anvil  web    3.2     10   web:0810       2026-08-20T09:47:00Z  ORACLE       GENUINE         16     16
anvil  web    3.2     10   web:0811       2026-08-20T09:47:55Z  ORACLE       GENUINE         16     16
anvil  web    3.2     11   web:0812       2026-08-20T09:56:00Z  STEWARD      GENUINE         16     16
anvil  web    3.2     12   web:0814       2026-08-20T10:10:37Z  ORACLE       GENUINE         16     16
anvil  web    3.2     13   web:0815       2026-08-20T10:19:00Z  STEWARD      GENUINE         16     16
anvil  web    3.2     None web:0816       2026-08-20T10:24:29Z  ORCHESTRATE  GENUINE         16     16
anvil  web    3.6     None web:0846       2026-08-20T13:04:48Z  SETUP        GENUINE         16     16
anvil  web    3.6     1    web:0847       2026-08-20T13:05:09Z  ORACLE       GENUINE         16     16
anvil  web    3.6     3    web:0854       2026-08-20T13:31:32Z  ORACLE       GENUINE         16     16
anvil  web    3.6     4    web:0855       2026-08-20T13:40:09Z  PLAN         GENUINE         16     16
anvil  web    3.6     6    web:0858       2026-08-20T15:38:00Z  STEWARD      GENUINE         16     16
anvil  web    3.6     7    web:0859       2026-08-20T15:55:46Z  ORACLE       GENUINE         16     16
anvil  web    3.6     7    web:0860       2026-08-20T15:56:17Z  ORACLE       GENUINE         16     16
anvil  web    3.6     8    web:0861       2026-08-20T16:05:00Z  STEWARD      GENUINE         16     16
anvil  web    3.6     9    web:0862       2026-08-20T16:20:18Z  PLAN         GENUINE         16     16
anvil  web    3.6     10   web:0863       2026-08-20T16:33:59Z  PLAN         GENUINE         16     16
anvil  web    3.6     11   web:0864       2026-08-20T16:43:25Z  ORACLE       GENUINE         16     16
anvil  web    3.6     2    web:0872       None                  STEWARD      GENUINE         16     16
anvil  web    3.6     None web:0874       None                  WAIT         GENUINE         16     16
anvil  web    3.6     11   web:0875       None                  ORACLE       GENUINE         16     16

==============================================================================
SECTION 4 — FULL TABLE, SUBSTITUTED sampling (iteration boundaries), V1
  every row here is SUBSTITUTED (Q08's sampling)
==============================================================================

--- mobo:local  n=46 ---
repo   lane   round   it   sample point   ts                    phase        kind         count  after
------------------------------------------------------------------------------------------------------
mobo   local  None    1    local-0008     2026-08-20T08:55:41Z  ORACLE       SUBSTITUTED      0      0
mobo   local  None    2    local-0013     2026-08-20T09:01:52Z  WAIT         SUBSTITUTED     14     14
mobo   local  None    1    local-0015     2026-08-20T09:01:52Z  ORACLE       SUBSTITUTED     14     14
mobo   local  None    2    local-0017     2026-08-20T09:03:55Z  WAIT         SUBSTITUTED     14     14
mobo   local  None    3    local-0018     2026-08-20T09:03:58Z  STEWARD      SUBSTITUTED     14     14
mobo   local  None    4    local-0024     2026-08-20T09:07:47Z  WAIT         SUBSTITUTED     14     14
mobo   local  None    5    local-0028     2026-08-20T09:09:23Z  ORACLE       SUBSTITUTED     14     14
mobo   local  None    6    local-0034     2026-08-20T09:16:22Z  WAIT         SUBSTITUTED     15     15
mobo   local  None    7    local-0038     2026-08-20T09:18:32Z  STEWARD      SUBSTITUTED     15     15
mobo   local  None    8    local-0044     2026-08-20T09:18:35Z  STEWARD      SUBSTITUTED     15     15
mobo   local  None    1    local-0056     2026-08-20T10:29:28Z  STEWARD      SUBSTITUTED     15     15
mobo   local  None    2    local-0065     2026-08-20T10:37:31Z  WAIT         SUBSTITUTED      9      9
mobo   local  None    3    local-0070     2026-08-20T10:40:07Z  ORACLE       SUBSTITUTED      9      9
mobo   local  None    4    local-0079     2026-08-20T10:45:28Z  WAIT         SUBSTITUTED     10     10
mobo   local  None    5    local-0084     2026-08-20T10:48:05Z  STEWARD      SUBSTITUTED     10     10
mobo   local  None    6    local-0091     2026-08-20T10:59:01Z  WAIT         SUBSTITUTED      9      9
mobo   local  None    7    local-0096     2026-08-20T11:02:10Z  ORACLE       SUBSTITUTED      9      9
mobo   local  None    8    local-0102     2026-08-20T11:07:05Z  WAIT         SUBSTITUTED     10     10
mobo   local  None    1    local-0113     2026-08-20T11:25:53Z  STEWARD      SUBSTITUTED     10     10
mobo   local  None    2    local-0122     2026-08-20T11:36:08Z  WAIT         SUBSTITUTED      9      9
mobo   local  None    3    local-0127     2026-08-20T11:39:15Z  STEWARD      SUBSTITUTED      9      9
mobo   local  None    4    local-0136     2026-08-20T11:50:32Z  WAIT         SUBSTITUTED      8      8
mobo   local  None    5    local-0141     2026-08-20T11:53:09Z  STEWARD      SUBSTITUTED      8      8
mobo   local  None    6    local-0150     2026-08-20T12:04:22Z  WAIT         SUBSTITUTED      8      8
mobo   local  None    7    local-0155     2026-08-20T12:07:30Z  ORACLE       SUBSTITUTED      8      8
mobo   local  None    8    local-0162     2026-08-20T12:10:09Z  WAIT         SUBSTITUTED      9      9
mobo   local  None    9    local-0167     2026-08-20T12:11:44Z  STEWARD      SUBSTITUTED      9      9
mobo   local  None    10   local-0174     2026-08-20T12:20:49Z  WAIT         SUBSTITUTED      9      9
mobo   local  None    11   local-0179     2026-08-20T12:23:26Z  STEWARD      SUBSTITUTED      9      9
mobo   local  None    12   local-0186     2026-08-20T12:40:11Z  WAIT         SUBSTITUTED      6      6
mobo   local  None    13   local-0191     2026-08-20T12:42:49Z  ORACLE       SUBSTITUTED      6      6
mobo   local  None    14   local-0198     2026-08-20T12:48:34Z  WAIT         SUBSTITUTED      8      8
mobo   local  None    15   local-0203     2026-08-20T12:50:10Z  STEWARD      SUBSTITUTED      8      8
mobo   local  None    16   local-0212     2026-08-20T12:53:29Z  WAIT         SUBSTITUTED      8      8
mobo   local  None    17   local-0217     2026-08-20T12:55:35Z  ORACLE       SUBSTITUTED      8      8
mobo   local  None    18   local-0225     2026-08-20T13:01:07Z  WAIT         SUBSTITUTED      9      9
mobo   local  None    19   local-0232     2026-08-20T13:03:14Z  WAIT         SUBSTITUTED      9      9
mobo   local  None    20   local-0237     2026-08-20T13:05:52Z  ORACLE       SUBSTITUTED      9      9
mobo   local  None    21   local-0246     2026-08-20T13:17:07Z  WAIT         SUBSTITUTED     10     10
mobo   local  None    20   local-0248     2026-08-20T13:17:07Z  ORACLE       SUBSTITUTED     10     10
mobo   local  None    21   local-0250     2026-08-20T13:19:11Z  WAIT         SUBSTITUTED     10     10
mobo   local  None    22   local-0253     2026-08-20T13:19:14Z  WAIT         SUBSTITUTED     10     10
mobo   local  None    23   local-0260     2026-08-20T13:26:33Z  WAIT         SUBSTITUTED     10     10
mobo   local  None    24   local-0268     2026-08-20T13:34:59Z  WAIT         SUBSTITUTED     10     10
mobo   local  None    25   local-0275     2026-08-20T13:44:16Z  WAIT         SUBSTITUTED     10     10
mobo   local  None    26   local-0282     2026-08-20T13:49:28Z  WAIT         SUBSTITUTED     10     10

--- mobo:web  n=23 ---
repo   lane   round   it   sample point   ts                    phase        kind         count  after
------------------------------------------------------------------------------------------------------
mobo   web    None    1    web-0019       2026-08-20T08:52:00Z  ORACLE       SUBSTITUTED      0      0
mobo   web    None    2    web-0064       2026-08-20T10:34:00Z  STEWARD      SUBSTITUTED      3      3
mobo   web    None    3    web-0074       2026-08-20T10:43:00Z  ORACLE       SUBSTITUTED      4      4
mobo   web    None    4    web-0080       2026-08-20T10:49:00Z  STEWARD      SUBSTITUTED      7      7
mobo   web    None    3    web-0081       2026-08-20T10:49:05Z  WAIT         SUBSTITUTED      7      7
mobo   web    None    4    web-0085       2026-08-20T10:55:00Z  STEWARD      SUBSTITUTED      3      3
mobo   web    None    5    web-0091       2026-08-20T10:58:00Z  ORACLE       SUBSTITUTED      3      3
mobo   web    None    4    web-0092       2026-08-20T10:58:37Z  WAIT         SUBSTITUTED      3      3
mobo   web    None    5    web-0097       2026-08-20T11:03:57Z  ORACLE       SUBSTITUTED      5      5
mobo   web    None    6    web-0102       2026-08-20T11:06:00Z  STEWARD      SUBSTITUTED      5      5
mobo   web    None    1    web-0109       2026-08-20T11:27:00Z  STEWARD      SUBSTITUTED      5      5
mobo   web    None    2    web-0119       2026-08-20T12:40:00Z  ORACLE       SUBSTITUTED      4      4
mobo   web    None    3    web-0128       2026-08-20T12:47:00Z  STEWARD      SUBSTITUTED      5      5
mobo   web    None    4    web-0134       2026-08-20T13:00:00Z  STEWARD      SUBSTITUTED      3      3
mobo   web    None    3    web-0135       2026-08-20T13:00:05Z  WAIT         SUBSTITUTED      3      3
mobo   web    None    4    web-0140       2026-08-20T13:11:54Z  STEWARD      SUBSTITUTED      3      3
mobo   web    None    5    web-0141       2026-08-20T13:13:00Z  ORACLE       SUBSTITUTED      3      3
mobo   web    None    4    web-0144       2026-08-20T13:13:22Z  WAIT         SUBSTITUTED      3      3
mobo   web    None    5    web-0147       2026-08-20T13:20:59Z  ORACLE       SUBSTITUTED      4      4
mobo   web    None    6    web-0150       2026-08-20T13:23:00Z  STEWARD      SUBSTITUTED      4      4
mobo   web    None    7    web-0156       2026-08-20T13:37:00Z  ORACLE       SUBSTITUTED      3      3
mobo   web    None    8    web-0162       2026-08-20T13:44:00Z  STEWARD      SUBSTITUTED      4      4
mobo   web    None    9    web-0171       2026-08-20T15:35:00Z  PLAN         SUBSTITUTED      4      4

--- anvil:local  n=80 ---
repo   lane   round   it   sample point   ts                    phase        kind         count  after
------------------------------------------------------------------------------------------------------
anvil  local  2.0     1    local:0039     2026-08-19T23:27:25Z  ORACLE       SUBSTITUTED      0      0
anvil  local  2.1     1    local:0058     2026-08-19T23:44:57Z  ORACLE       SUBSTITUTED      0      0
anvil  local  2.1     2    local:0068     None                  WAIT         SUBSTITUTED      0      0
anvil  local  2.1     3    local:0072     None                  WAIT         SUBSTITUTED      0      0
anvil  local  2.1     4    local:0076     None                  WAIT         SUBSTITUTED      0      0
anvil  local  2.1     5    local:0080     None                  WAIT         SUBSTITUTED      0      0
anvil  local  2.2     1    local:0093     2026-08-20T01:28:30Z  ORACLE       SUBSTITUTED      5      5
anvil  local  2.2     2    local:0097     2026-08-20T01:39:11Z  WAIT         SUBSTITUTED      5      5
anvil  local  2.2     3    local:0101     2026-08-20T01:53:58Z  WAIT         SUBSTITUTED      5      5
anvil  local  2.2     4    local:0105     2026-08-20T02:00:21Z  WAIT         SUBSTITUTED      5      5
anvil  local  2.2     1    local:0111     None                  ORACLE       SUBSTITUTED      5      5
anvil  local  2.2     2    local:0113     None                  WAIT         SUBSTITUTED      5      5
anvil  local  2.2     3    local:0117     None                  WAIT         SUBSTITUTED      5      5
anvil  local  2.2     4    local:0121     None                  WAIT         SUBSTITUTED      5      5
anvil  local  3.1     1    local:0151     2026-08-20T02:26:52Z  ORACLE       SUBSTITUTED      5      5
anvil  local  3.1     2    local:0152     2026-08-20T02:36:53Z  WAIT         SUBSTITUTED      5      5
anvil  local  3.1     1    local:0157     None                  ORACLE       SUBSTITUTED      5      5
anvil  local  3.1     2    local:0159     None                  WAIT         SUBSTITUTED      5      5
anvil  local  3.1     3    local:0163     None                  WAIT         SUBSTITUTED      5      5
anvil  local  3.1     4    local:0167     None                  WAIT         SUBSTITUTED      5      5
anvil  local  3.2     1    local:0194     2026-08-20T08:09:37Z  ORACLE       SUBSTITUTED      5      5
anvil  local  3.2     2    local:0198     2026-08-20T08:21:57Z  WAIT         SUBSTITUTED      5      5
anvil  local  3.2     3    local:0206     2026-08-20T08:30:22Z  STEWARD      SUBSTITUTED      5      5
anvil  local  3.2     4    local:0210     2026-08-20T08:34:38Z  WAIT         SUBSTITUTED      5      5
anvil  local  3.2     5    local:0215     2026-08-20T08:36:14Z  ORACLE       SUBSTITUTED      5      5
anvil  local  3.2     6    local:0220     2026-08-20T08:43:50Z  ORACLE       SUBSTITUTED      5      5
anvil  local  3.2     7    local:0224     2026-08-20T08:49:34Z  ORACLE       SUBSTITUTED      5      5
anvil  local  3.2     8    local:0228     2026-08-20T08:55:21Z  ORACLE       SUBSTITUTED      5      5
anvil  local  3.2     9    local:0232     2026-08-20T09:01:10Z  ORACLE       SUBSTITUTED      5      5
anvil  local  3.2     10   local:0236     2026-08-20T09:08:07Z  ORACLE       SUBSTITUTED      5      5
anvil  local  3.2     11   local:0239     2026-08-20T09:13:18Z  WAIT         SUBSTITUTED      5      5
anvil  local  3.2     12   local:0242     2026-08-20T09:15:24Z  STEWARD      SUBSTITUTED      5      5
anvil  local  3.2     13   local:0245     2026-08-20T09:15:28Z  STEWARD      SUBSTITUTED      5      5
anvil  local  3.2     14   local:0248     2026-08-20T09:22:17Z  WAIT         SUBSTITUTED      5      5
anvil  local  3.2     1    local:0253     None                  ORACLE       SUBSTITUTED      5      5
anvil  local  3.2     2    local:0255     None                  WAIT         SUBSTITUTED      5      5
anvil  local  3.2     3    local:0259     None                  STEWARD      SUBSTITUTED      5      5
anvil  local  3.2     4    local:0261     None                  WAIT         SUBSTITUTED      5      5
anvil  local  3.2     5    local:0264     None                  ORACLE       SUBSTITUTED      5      5
anvil  local  3.2     6    local:0268     None                  ORACLE       SUBSTITUTED      5      5
anvil  local  3.2     7    local:0272     None                  ORACLE       SUBSTITUTED      5      5
anvil  local  3.2     8    local:0276     None                  ORACLE       SUBSTITUTED      5      5
anvil  local  3.2     9    local:0280     None                  ORACLE       SUBSTITUTED      5      5
anvil  local  3.2     1    local:0285     None                  ORACLE       SUBSTITUTED      5      5
anvil  local  3.2     2    local:0287     None                  WAIT         SUBSTITUTED      5      5
anvil  local  3.2     3    local:0291     None                  STEWARD      SUBSTITUTED      5      5
anvil  local  3.2     4    local:0293     None                  WAIT         SUBSTITUTED      5      5
anvil  local  3.2     5    local:0296     None                  ORACLE       SUBSTITUTED      5      5
anvil  local  3.2     6    local:0300     None                  ORACLE       SUBSTITUTED      5      5
anvil  local  3.2     7    local:0304     None                  ORACLE       SUBSTITUTED      5      5
anvil  local  3.2     8    local:0308     None                  ORACLE       SUBSTITUTED      5      5
anvil  local  3.2     9    local:0312     None                  ORACLE       SUBSTITUTED      5      5
anvil  local  3.2     10   local:0316     None                  ORACLE       SUBSTITUTED      5      5
anvil  local  3.2     11   local:0318     None                  WAIT         SUBSTITUTED      5      5
anvil  local  3.2     12   local:0321     None                  STEWARD      SUBSTITUTED      5      5
anvil  local  3.2     13   local:0324     None                  STEWARD      SUBSTITUTED      5      5
anvil  local  3.2     14   local:0326     None                  WAIT         SUBSTITUTED      5      5
anvil  local  3.3     1    local:0362     2026-08-20T10:23:17Z  ORACLE       SUBSTITUTED      5      5
anvil  local  3.4     1    local:0388     2026-08-20T11:10:19Z  ORACLE       SUBSTITUTED      5      5
anvil  local  3.5     1    local:0408     2026-08-20T11:37:05Z  ORACLE       SUBSTITUTED      5      5
anvil  local  3.5     2    local:0411     2026-08-20T11:44:22Z  WAIT         SUBSTITUTED      5      5
anvil  local  3.5     3    local:0413     2026-08-20T11:47:59Z  SETUP        SUBSTITUTED      5      5
anvil  local  3.5     1    local:0419     None                  ORACLE       SUBSTITUTED      5      5
anvil  local  3.5     2    local:0423     None                  WAIT         SUBSTITUTED      5      5
anvil  local  3.5     3    local:0427     None                  SETUP        SUBSTITUTED      5      5
anvil  local  3.6     1    local:0441     2026-08-20T13:03:42Z  ORACLE       SUBSTITUTED      5      5
anvil  local  3.6     2    local:0442     2026-08-20T13:10:21Z  WAIT         SUBSTITUTED      5      5
anvil  local  3.6     3    local:0444     2026-08-20T13:15:31Z  STEWARD      SUBSTITUTED      5      5
anvil  local  3.6     4    local:0528     2026-08-20T13:19:42Z  WAIT         SUBSTITUTED      5      5
anvil  local  3.6     5    local:0533     2026-08-20T13:21:18Z  ORACLE       SUBSTITUTED      5      5
anvil  local  3.6     6    local:0539     2026-08-20T13:26:15Z  WAIT         SUBSTITUTED      5      5
anvil  local  3.6     7    local:0544     2026-08-20T13:28:21Z  STEWARD      SUBSTITUTED      5      5
anvil  local  3.6     1    local:0453     None                  ORACLE       SUBSTITUTED      5      5
anvil  local  3.6     2    local:0456     None                  WAIT         SUBSTITUTED      5      5
anvil  local  3.6     3    local:0460     None                  STEWARD      SUBSTITUTED      5      5
anvil  local  3.6     4    local:0464     None                  WAIT         SUBSTITUTED      5      5
anvil  local  3.6     5    local:0468     None                  ORACLE       SUBSTITUTED      5      5
anvil  local  3.6     6    local:0472     None                  WAIT         SUBSTITUTED      5      5
anvil  local  3.6     7    local:0476     None                  STEWARD      SUBSTITUTED      5      5
anvil  local  3.6     8    local:0481     None                  STEWARD      SUBSTITUTED      5      5

--- anvil:web  n=28 ---
repo   lane   round   it   sample point   ts                    phase        kind         count  after
------------------------------------------------------------------------------------------------------
anvil  web    3       1    web:0720       2026-08-20T01:30:45Z  ORACLE       SUBSTITUTED     16     16
anvil  web    3.1     1    web:0756       2026-08-20T02:29:11Z  ORACLE       SUBSTITUTED     16     16
anvil  web    3.2     1    web:0782       2026-08-20T08:10:13Z  ORACLE       SUBSTITUTED     16     16
anvil  web    3.2     2    web:0787       2026-08-20T08:21:52Z  STEWARD      SUBSTITUTED     16     16
anvil  web    3.2     3    web:0791       2026-08-20T08:29:09Z  ORACLE       SUBSTITUTED     16     16
anvil  web    3.2     4    web:0793       2026-08-20T08:35:55Z  STEWARD      SUBSTITUTED     16     16
anvil  web    3.2     5    web:0796       2026-08-20T08:51:27Z  ORACLE       SUBSTITUTED     16     16
anvil  web    3.2     6    web:0800       2026-08-20T09:01:07Z  STEWARD      SUBSTITUTED     16     16
anvil  web    3.2     7    web:0803       2026-08-20T09:10:02Z  PLAN         SUBSTITUTED     16     16
anvil  web    3.2     8    web:0806       2026-08-20T09:25:46Z  ORACLE       SUBSTITUTED     16     16
anvil  web    3.2     9    web:0807       2026-08-20T09:38:34Z  PLAN         SUBSTITUTED     16     16
anvil  web    3.2     10   web:0810       2026-08-20T09:47:00Z  ORACLE       SUBSTITUTED     16     16
anvil  web    3.2     11   web:0812       2026-08-20T09:56:00Z  STEWARD      SUBSTITUTED     16     16
anvil  web    3.2     12   web:0814       2026-08-20T10:10:37Z  ORACLE       SUBSTITUTED     16     16
anvil  web    3.2     13   web:0815       2026-08-20T10:19:00Z  STEWARD      SUBSTITUTED     16     16
anvil  web    3.6     1    web:0847       2026-08-20T13:05:09Z  ORACLE       SUBSTITUTED     16     16
anvil  web    3.6     2    web:0892       2026-08-20T13:18:27Z  STEWARD      SUBSTITUTED     16     16
anvil  web    3.6     3    web:0854       2026-08-20T13:31:32Z  ORACLE       SUBSTITUTED     16     16
anvil  web    3.6     4    web:0855       2026-08-20T13:40:09Z  PLAN         SUBSTITUTED     16     16
anvil  web    3.6     5    web:0857       2026-08-20T15:24:00Z  None         SUBSTITUTED     16     16
anvil  web    3.6     6    web:0858       2026-08-20T15:38:00Z  STEWARD      SUBSTITUTED     16     16
anvil  web    3.6     7    web:0859       2026-08-20T15:55:46Z  ORACLE       SUBSTITUTED     16     16
anvil  web    3.6     8    web:0861       2026-08-20T16:05:00Z  STEWARD      SUBSTITUTED     16     16
anvil  web    3.6     9    web:0862       2026-08-20T16:20:18Z  PLAN         SUBSTITUTED     16     16
anvil  web    3.6     10   web:0863       2026-08-20T16:33:59Z  PLAN         SUBSTITUTED     16     16
anvil  web    3.6     11   web:0864       2026-08-20T16:43:25Z  ORACLE       SUBSTITUTED     16     16
anvil  web    3.6     2    web:0872       None                  STEWARD      SUBSTITUTED     16     16
anvil  web    3.6     11   web:0875       None                  ORACLE       SUBSTITUTED     16     16

==============================================================================
SECTION 5 — the ORCHESTRATE (anvil web:0816, round 3.2, 2026-08-20T10:24:29Z)
==============================================================================
  ORCHESTRATE records in the whole corpus: 1 -> ['web:0816']
  [O1] V1: count(before)=16 count(after)=16 open-unplanned ids=['anvil:web:3.1:OD-1', 'anvil:web:3.1:OD-2', 'anvil:web:3.1:OD-3', 'anvil:web:3.6:OD-1', 'anvil:web:3.6:OD-10', 'anvil:web:3.6:OD-2', 'anvil:web:3.6:OD-3', 'anvil:web:3.6:OD-4', 'anvil:web:3.6:OD-5', 'anvil:web:3.6:OD-6', 'anvil:web:3.6:OD-7', 'anvil:web:3.6:OD-8', 'anvil:web:3.6:OD-9', 'anvil:web:3:OD-1', 'anvil:web:3:OD-2', 'anvil:web:3:OD-3']
  [O1] V2: count(before)=16 count(after)=16 open-unplanned ids=['anvil:web:3.1:OD-1', 'anvil:web:3.1:OD-2', 'anvil:web:3.1:OD-3', 'anvil:web:3.6:OD-1', 'anvil:web:3.6:OD-10', 'anvil:web:3.6:OD-2', 'anvil:web:3.6:OD-3', 'anvil:web:3.6:OD-4', 'anvil:web:3.6:OD-5', 'anvil:web:3.6:OD-6', 'anvil:web:3.6:OD-7', 'anvil:web:3.6:OD-8', 'anvil:web:3.6:OD-9', 'anvil:web:3:OD-1', 'anvil:web:3:OD-2', 'anvil:web:3:OD-3']
  [O1] V3: count(before)=10 count(after)=10 open-unplanned ids=['anvil:web:OD-1', 'anvil:web:OD-10', 'anvil:web:OD-2', 'anvil:web:OD-3', 'anvil:web:OD-4', 'anvil:web:OD-5', 'anvil:web:OD-6', 'anvil:web:OD-7', 'anvil:web:OD-8', 'anvil:web:OD-9']
  [O1] V4: count(before)=10 count(after)=10 open-unplanned ids=['anvil:web:OD-1', 'anvil:web:OD-10', 'anvil:web:OD-2', 'anvil:web:OD-3', 'anvil:web:OD-4', 'anvil:web:OD-5', 'anvil:web:OD-6', 'anvil:web:OD-7', 'anvil:web:OD-8', 'anvil:web:OD-9']
  [O2] V1: count(before)=6 count(after)=6 open-unplanned ids=['anvil:web:3.1:OD-1', 'anvil:web:3.1:OD-2', 'anvil:web:3.1:OD-3', 'anvil:web:3:OD-1', 'anvil:web:3:OD-2', 'anvil:web:3:OD-3']
  [O2] V2: count(before)=6 count(after)=6 open-unplanned ids=['anvil:web:3.1:OD-1', 'anvil:web:3.1:OD-2', 'anvil:web:3.1:OD-3', 'anvil:web:3:OD-1', 'anvil:web:3:OD-2', 'anvil:web:3:OD-3']
  [O2] V3: count(before)=3 count(after)=3 open-unplanned ids=['anvil:web:OD-1', 'anvil:web:OD-2', 'anvil:web:OD-3']
  [O2] V4: count(before)=3 count(after)=3 open-unplanned ids=['anvil:web:OD-1', 'anvil:web:OD-2', 'anvil:web:OD-3']

  Its position among anvil:web phase-selection samples:
    #16  web:0812   r3.2   it=11    STEWARD      count=16
    #17  web:0814   r3.2   it=12    ORACLE       count=16
    #18  web:0815   r3.2   it=13    STEWARD      count=16
    #19  web:0816   r3.2   it=None  ORCHESTRATE  count=16  <<<
    #20  web:0846   r3.6   it=None  SETUP        count=16
    #21  web:0847   r3.6   it=1     ORACLE       count=16
    #22  web:0854   r3.6   it=3     ORACLE       count=16

SECTION 5b — every sample point at anvil web round 3.2 (the ORCHESTRATE's round),
             all variants x both orderings. H012 names iteration 13 specifically.
  [O1] V1: web:0781(it=None,SETUP)=16; web:0782(it=1,ORACLE)=16; web:0787(it=2,STEWARD)=16; web:0791(it=3,ORACLE)=16; web:0793(it=4,STEWARD)=16; web:0796(it=5,ORACLE)=16; web:0797(it=5,ORACLE)=16; web:0800(it=6,STEWARD)=16; web:0803(it=7,PLAN)=16; web:0806(it=8,ORACLE)=16; web:0807(it=9,PLAN)=16; web:0810(it=10,ORACLE)=16; web:0811(it=10,ORACLE)=16; web:0812(it=11,STEWARD)=16; web:0814(it=12,ORACLE)=16; web:0815(it=13,STEWARD)=16; web:0816(it=None,ORCHESTRATE)=16
  [O1] V2: web:0781(it=None,SETUP)=16; web:0782(it=1,ORACLE)=16; web:0787(it=2,STEWARD)=16; web:0791(it=3,ORACLE)=16; web:0793(it=4,STEWARD)=16; web:0796(it=5,ORACLE)=16; web:0797(it=5,ORACLE)=16; web:0800(it=6,STEWARD)=16; web:0803(it=7,PLAN)=16; web:0806(it=8,ORACLE)=16; web:0807(it=9,PLAN)=16; web:0810(it=10,ORACLE)=16; web:0811(it=10,ORACLE)=16; web:0812(it=11,STEWARD)=16; web:0814(it=12,ORACLE)=16; web:0815(it=13,STEWARD)=16; web:0816(it=None,ORCHESTRATE)=16
  [O1] V3: web:0781(it=None,SETUP)=10; web:0782(it=1,ORACLE)=10; web:0787(it=2,STEWARD)=10; web:0791(it=3,ORACLE)=10; web:0793(it=4,STEWARD)=10; web:0796(it=5,ORACLE)=10; web:0797(it=5,ORACLE)=10; web:0800(it=6,STEWARD)=10; web:0803(it=7,PLAN)=10; web:0806(it=8,ORACLE)=10; web:0807(it=9,PLAN)=10; web:0810(it=10,ORACLE)=10; web:0811(it=10,ORACLE)=10; web:0812(it=11,STEWARD)=10; web:0814(it=12,ORACLE)=10; web:0815(it=13,STEWARD)=10; web:0816(it=None,ORCHESTRATE)=10
  [O1] V4: web:0781(it=None,SETUP)=10; web:0782(it=1,ORACLE)=10; web:0787(it=2,STEWARD)=10; web:0791(it=3,ORACLE)=10; web:0793(it=4,STEWARD)=10; web:0796(it=5,ORACLE)=10; web:0797(it=5,ORACLE)=10; web:0800(it=6,STEWARD)=10; web:0803(it=7,PLAN)=10; web:0806(it=8,ORACLE)=10; web:0807(it=9,PLAN)=10; web:0810(it=10,ORACLE)=10; web:0811(it=10,ORACLE)=10; web:0812(it=11,STEWARD)=10; web:0814(it=12,ORACLE)=10; web:0815(it=13,STEWARD)=10; web:0816(it=None,ORCHESTRATE)=10
  [O2] V1: web:0781(it=None,SETUP)=6; web:0782(it=1,ORACLE)=6; web:0787(it=2,STEWARD)=6; web:0791(it=3,ORACLE)=6; web:0793(it=4,STEWARD)=6; web:0796(it=5,ORACLE)=6; web:0797(it=5,ORACLE)=6; web:0800(it=6,STEWARD)=6; web:0803(it=7,PLAN)=6; web:0806(it=8,ORACLE)=6; web:0807(it=9,PLAN)=6; web:0810(it=10,ORACLE)=6; web:0811(it=10,ORACLE)=6; web:0812(it=11,STEWARD)=6; web:0814(it=12,ORACLE)=6; web:0815(it=13,STEWARD)=6; web:0816(it=None,ORCHESTRATE)=6
  [O2] V2: web:0781(it=None,SETUP)=6; web:0782(it=1,ORACLE)=6; web:0787(it=2,STEWARD)=6; web:0791(it=3,ORACLE)=6; web:0793(it=4,STEWARD)=6; web:0796(it=5,ORACLE)=6; web:0797(it=5,ORACLE)=6; web:0800(it=6,STEWARD)=6; web:0803(it=7,PLAN)=6; web:0806(it=8,ORACLE)=6; web:0807(it=9,PLAN)=6; web:0810(it=10,ORACLE)=6; web:0811(it=10,ORACLE)=6; web:0812(it=11,STEWARD)=6; web:0814(it=12,ORACLE)=6; web:0815(it=13,STEWARD)=6; web:0816(it=None,ORCHESTRATE)=6
  [O2] V3: web:0781(it=None,SETUP)=3; web:0782(it=1,ORACLE)=3; web:0787(it=2,STEWARD)=3; web:0791(it=3,ORACLE)=3; web:0793(it=4,STEWARD)=3; web:0796(it=5,ORACLE)=3; web:0797(it=5,ORACLE)=3; web:0800(it=6,STEWARD)=3; web:0803(it=7,PLAN)=3; web:0806(it=8,ORACLE)=3; web:0807(it=9,PLAN)=3; web:0810(it=10,ORACLE)=3; web:0811(it=10,ORACLE)=3; web:0812(it=11,STEWARD)=3; web:0814(it=12,ORACLE)=3; web:0815(it=13,STEWARD)=3; web:0816(it=None,ORCHESTRATE)=3
  [O2] V4: web:0781(it=None,SETUP)=3; web:0782(it=1,ORACLE)=3; web:0787(it=2,STEWARD)=3; web:0791(it=3,ORACLE)=3; web:0793(it=4,STEWARD)=3; web:0796(it=5,ORACLE)=3; web:0797(it=5,ORACLE)=3; web:0800(it=6,STEWARD)=3; web:0803(it=7,PLAN)=3; web:0806(it=8,ORACLE)=3; web:0807(it=9,PLAN)=3; web:0810(it=10,ORACLE)=3; web:0811(it=10,ORACLE)=3; web:0812(it=11,STEWARD)=3; web:0814(it=12,ORACLE)=3; web:0815(it=13,STEWARD)=3; web:0816(it=None,ORCHESTRATE)=3
  same, SUBSTITUTED (iteration boundary) sampling:
  [O1] V1: web:0782(it=1,ORACLE)=16; web:0787(it=2,STEWARD)=16; web:0791(it=3,ORACLE)=16; web:0793(it=4,STEWARD)=16; web:0796(it=5,ORACLE)=16; web:0800(it=6,STEWARD)=16; web:0803(it=7,PLAN)=16; web:0806(it=8,ORACLE)=16; web:0807(it=9,PLAN)=16; web:0810(it=10,ORACLE)=16; web:0812(it=11,STEWARD)=16; web:0814(it=12,ORACLE)=16; web:0815(it=13,STEWARD)=16
  [O1] V3: web:0782(it=1,ORACLE)=10; web:0787(it=2,STEWARD)=10; web:0791(it=3,ORACLE)=10; web:0793(it=4,STEWARD)=10; web:0796(it=5,ORACLE)=10; web:0800(it=6,STEWARD)=10; web:0803(it=7,PLAN)=10; web:0806(it=8,ORACLE)=10; web:0807(it=9,PLAN)=10; web:0810(it=10,ORACLE)=10; web:0812(it=11,STEWARD)=10; web:0814(it=12,ORACLE)=10; web:0815(it=13,STEWARD)=10
  [O2] V1: web:0782(it=1,ORACLE)=6; web:0787(it=2,STEWARD)=6; web:0791(it=3,ORACLE)=6; web:0793(it=4,STEWARD)=6; web:0796(it=5,ORACLE)=6; web:0800(it=6,STEWARD)=6; web:0803(it=7,PLAN)=6; web:0806(it=8,ORACLE)=6; web:0807(it=9,PLAN)=6; web:0810(it=10,ORACLE)=6; web:0812(it=11,STEWARD)=6; web:0814(it=12,ORACLE)=6; web:0815(it=13,STEWARD)=6
  [O2] V3: web:0782(it=1,ORACLE)=3; web:0787(it=2,STEWARD)=3; web:0791(it=3,ORACLE)=3; web:0793(it=4,STEWARD)=3; web:0796(it=5,ORACLE)=3; web:0800(it=6,STEWARD)=3; web:0803(it=7,PLAN)=3; web:0806(it=8,ORACLE)=3; web:0807(it=9,PLAN)=3; web:0810(it=10,ORACLE)=3; web:0812(it=11,STEWARD)=3; web:0814(it=12,ORACLE)=3; web:0815(it=13,STEWARD)=3

==============================================================================
SECTION 6 — every ZERO-count sample point, with the phase it selected
==============================================================================

### variant V1: PRIMARY. plan-merge = intermediate is_plan_merge (mobo path test docs/plans/); anvil has NO plan-merge rule -> no anvil OD is ever closed (see UNKNOWN note).
  PRIMARY sampling: 10 zero-count of 214 sample points
      anvil:local  phase=ORACLE       4
      anvil:local  phase=WAIT         4
      mobo:local   phase=ORACLE       1
      mobo:web     phase=ORACLE       1
      -- every zero-count sample point, listed --
      mobo:local   local-0008   rNone   it=1     ts=2026-08-20T08:55:41Z  phase=ORACLE       GENUINE      after=0  src=driver loop iteration marker
      mobo:web     web-0019     rNone   it=1     ts=2026-08-20T08:52:00Z  phase=ORACLE       SUBSTITUTED  after=0  src=ledger phase-row transition
      anvil:local  local:0039   r2.0    it=1     ts=2026-08-19T23:27:25Z  phase=ORACLE       GENUINE      after=0  src=phase_entered [ledger]
      anvil:local  local:0044   r2.0    it=1     ts=None                  phase=ORACLE       GENUINE      after=0  src=phase_entered [driver_log]
      anvil:local  local:0058   r2.1    it=1     ts=2026-08-19T23:44:57Z  phase=ORACLE       GENUINE      after=0  src=phase_entered [ledger]
      anvil:local  local:0066   r2.1    it=1     ts=None                  phase=ORACLE       GENUINE      after=0  src=phase_entered [driver_log]
      anvil:local  local:0068   r2.1    it=2     ts=None                  phase=WAIT         GENUINE      after=0  src=phase_entered [driver_log]
      anvil:local  local:0072   r2.1    it=3     ts=None                  phase=WAIT         GENUINE      after=0  src=phase_entered [driver_log]
      anvil:local  local:0076   r2.1    it=4     ts=None                  phase=WAIT         GENUINE      after=0  src=phase_entered [driver_log]
      anvil:local  local:0080   r2.1    it=5     ts=None                  phase=WAIT         GENUINE      after=0  src=phase_entered [driver_log]
  SUBSTITUTED (iteration boundary) sampling: 8 zero-count of 177 sample points
      anvil:local  phase=ORACLE       2
      anvil:local  phase=WAIT         4
      mobo:local   phase=ORACLE       1
      mobo:web     phase=ORACLE       1
      -- every zero-count sample point, listed --
      mobo:local   local-0008   rNone   it=1     ts=2026-08-20T08:55:41Z  phase=ORACLE       SUBSTITUTED  after=0  src=iteration boundary (None,1) [mobo:local]
      mobo:web     web-0019     rNone   it=1     ts=2026-08-20T08:52:00Z  phase=ORACLE       SUBSTITUTED  after=0  src=iteration boundary (None,1) [mobo:web]
      anvil:local  local:0039   r2.0    it=1     ts=2026-08-19T23:27:25Z  phase=ORACLE       SUBSTITUTED  after=0  src=iteration boundary (2.0,1) [anvil:local]
      anvil:local  local:0058   r2.1    it=1     ts=2026-08-19T23:44:57Z  phase=ORACLE       SUBSTITUTED  after=0  src=iteration boundary (2.1,1) [anvil:local]
      anvil:local  local:0068   r2.1    it=2     ts=None                  phase=WAIT         SUBSTITUTED  after=0  src=iteration boundary (2.1,2) [anvil:local]
      anvil:local  local:0072   r2.1    it=3     ts=None                  phase=WAIT         SUBSTITUTED  after=0  src=iteration boundary (2.1,3) [anvil:local]
      anvil:local  local:0076   r2.1    it=4     ts=None                  phase=WAIT         SUBSTITUTED  after=0  src=iteration boundary (2.1,4) [anvil:local]
      anvil:local  local:0080   r2.1    it=5     ts=None                  phase=WAIT         SUBSTITUTED  after=0  src=iteration boundary (2.1,5) [anvil:local]
  NON-zero (count>=1) phases, PRIMARY sampling:
      anvil:local  phase=ORACLE       39
      anvil:local  phase=SETUP        2
      anvil:local  phase=STEWARD      15
      anvil:local  phase=WAIT         31
      anvil:web    phase=ORACLE       16
      anvil:web    phase=ORCHESTRATE  1
      anvil:web    phase=PLAN         5
      anvil:web    phase=SETUP        3
      anvil:web    phase=STEWARD      8
      anvil:web    phase=WAIT         1
      mobo:local   phase=ORACLE       7
      mobo:local   phase=STEWARD      11
      mobo:local   phase=WAIT         23
      mobo:web     phase=ORACLE       9
      mobo:web     phase=PLAN         1
      mobo:web     phase=READY        1
      mobo:web     phase=RESTART      2
      mobo:web     phase=STEWARD      10
      mobo:web     phase=WAIT         19

### variant V2: V1 + anvil merge-commit branch-name rule (raw ~ 'oracle-plan-od-<n>').
  PRIMARY sampling: 10 zero-count of 214 sample points
      anvil:local  phase=ORACLE       4
      anvil:local  phase=WAIT         4
      mobo:local   phase=ORACLE       1
      mobo:web     phase=ORACLE       1
      -- every zero-count sample point, listed --
      mobo:local   local-0008   rNone   it=1     ts=2026-08-20T08:55:41Z  phase=ORACLE       GENUINE      after=0  src=driver loop iteration marker
      mobo:web     web-0019     rNone   it=1     ts=2026-08-20T08:52:00Z  phase=ORACLE       SUBSTITUTED  after=0  src=ledger phase-row transition
      anvil:local  local:0039   r2.0    it=1     ts=2026-08-19T23:27:25Z  phase=ORACLE       GENUINE      after=0  src=phase_entered [ledger]
      anvil:local  local:0044   r2.0    it=1     ts=None                  phase=ORACLE       GENUINE      after=0  src=phase_entered [driver_log]
      anvil:local  local:0058   r2.1    it=1     ts=2026-08-19T23:44:57Z  phase=ORACLE       GENUINE      after=0  src=phase_entered [ledger]
      anvil:local  local:0066   r2.1    it=1     ts=None                  phase=ORACLE       GENUINE      after=0  src=phase_entered [driver_log]
      anvil:local  local:0068   r2.1    it=2     ts=None                  phase=WAIT         GENUINE      after=0  src=phase_entered [driver_log]
      anvil:local  local:0072   r2.1    it=3     ts=None                  phase=WAIT         GENUINE      after=0  src=phase_entered [driver_log]
      anvil:local  local:0076   r2.1    it=4     ts=None                  phase=WAIT         GENUINE      after=0  src=phase_entered [driver_log]
      anvil:local  local:0080   r2.1    it=5     ts=None                  phase=WAIT         GENUINE      after=0  src=phase_entered [driver_log]
  SUBSTITUTED (iteration boundary) sampling: 8 zero-count of 177 sample points
      anvil:local  phase=ORACLE       2
      anvil:local  phase=WAIT         4
      mobo:local   phase=ORACLE       1
      mobo:web     phase=ORACLE       1
      -- every zero-count sample point, listed --
      mobo:local   local-0008   rNone   it=1     ts=2026-08-20T08:55:41Z  phase=ORACLE       SUBSTITUTED  after=0  src=iteration boundary (None,1) [mobo:local]
      mobo:web     web-0019     rNone   it=1     ts=2026-08-20T08:52:00Z  phase=ORACLE       SUBSTITUTED  after=0  src=iteration boundary (None,1) [mobo:web]
      anvil:local  local:0039   r2.0    it=1     ts=2026-08-19T23:27:25Z  phase=ORACLE       SUBSTITUTED  after=0  src=iteration boundary (2.0,1) [anvil:local]
      anvil:local  local:0058   r2.1    it=1     ts=2026-08-19T23:44:57Z  phase=ORACLE       SUBSTITUTED  after=0  src=iteration boundary (2.1,1) [anvil:local]
      anvil:local  local:0068   r2.1    it=2     ts=None                  phase=WAIT         SUBSTITUTED  after=0  src=iteration boundary (2.1,2) [anvil:local]
      anvil:local  local:0072   r2.1    it=3     ts=None                  phase=WAIT         SUBSTITUTED  after=0  src=iteration boundary (2.1,3) [anvil:local]
      anvil:local  local:0076   r2.1    it=4     ts=None                  phase=WAIT         SUBSTITUTED  after=0  src=iteration boundary (2.1,4) [anvil:local]
      anvil:local  local:0080   r2.1    it=5     ts=None                  phase=WAIT         SUBSTITUTED  after=0  src=iteration boundary (2.1,5) [anvil:local]
  NON-zero (count>=1) phases, PRIMARY sampling:
      anvil:local  phase=ORACLE       39
      anvil:local  phase=SETUP        2
      anvil:local  phase=STEWARD      15
      anvil:local  phase=WAIT         31
      anvil:web    phase=ORACLE       16
      anvil:web    phase=ORCHESTRATE  1
      anvil:web    phase=PLAN         5
      anvil:web    phase=SETUP        3
      anvil:web    phase=STEWARD      8
      anvil:web    phase=WAIT         1
      mobo:local   phase=ORACLE       7
      mobo:local   phase=STEWARD      11
      mobo:local   phase=WAIT         23
      mobo:web     phase=ORACLE       9
      mobo:web     phase=PLAN         1
      mobo:web     phase=READY        1
      mobo:web     phase=RESTART      2
      mobo:web     phase=STEWARD      10
      mobo:web     phase=WAIT         19

### variant V3: V1 with anvil ids pooled ACROSS rounds within a lane (deliberate, flagged violation of the harness anvil scoping rule; sensitivity only).
  PRIMARY sampling: 10 zero-count of 214 sample points
      anvil:local  phase=ORACLE       4
      anvil:local  phase=WAIT         4
      mobo:local   phase=ORACLE       1
      mobo:web     phase=ORACLE       1
      -- every zero-count sample point, listed --
      mobo:local   local-0008   rNone   it=1     ts=2026-08-20T08:55:41Z  phase=ORACLE       GENUINE      after=0  src=driver loop iteration marker
      mobo:web     web-0019     rNone   it=1     ts=2026-08-20T08:52:00Z  phase=ORACLE       SUBSTITUTED  after=0  src=ledger phase-row transition
      anvil:local  local:0039   r2.0    it=1     ts=2026-08-19T23:27:25Z  phase=ORACLE       GENUINE      after=0  src=phase_entered [ledger]
      anvil:local  local:0044   r2.0    it=1     ts=None                  phase=ORACLE       GENUINE      after=0  src=phase_entered [driver_log]
      anvil:local  local:0058   r2.1    it=1     ts=2026-08-19T23:44:57Z  phase=ORACLE       GENUINE      after=0  src=phase_entered [ledger]
      anvil:local  local:0066   r2.1    it=1     ts=None                  phase=ORACLE       GENUINE      after=0  src=phase_entered [driver_log]
      anvil:local  local:0068   r2.1    it=2     ts=None                  phase=WAIT         GENUINE      after=0  src=phase_entered [driver_log]
      anvil:local  local:0072   r2.1    it=3     ts=None                  phase=WAIT         GENUINE      after=0  src=phase_entered [driver_log]
      anvil:local  local:0076   r2.1    it=4     ts=None                  phase=WAIT         GENUINE      after=0  src=phase_entered [driver_log]
      anvil:local  local:0080   r2.1    it=5     ts=None                  phase=WAIT         GENUINE      after=0  src=phase_entered [driver_log]
  SUBSTITUTED (iteration boundary) sampling: 8 zero-count of 177 sample points
      anvil:local  phase=ORACLE       2
      anvil:local  phase=WAIT         4
      mobo:local   phase=ORACLE       1
      mobo:web     phase=ORACLE       1
      -- every zero-count sample point, listed --
      mobo:local   local-0008   rNone   it=1     ts=2026-08-20T08:55:41Z  phase=ORACLE       SUBSTITUTED  after=0  src=iteration boundary (None,1) [mobo:local]
      mobo:web     web-0019     rNone   it=1     ts=2026-08-20T08:52:00Z  phase=ORACLE       SUBSTITUTED  after=0  src=iteration boundary (None,1) [mobo:web]
      anvil:local  local:0039   r2.0    it=1     ts=2026-08-19T23:27:25Z  phase=ORACLE       SUBSTITUTED  after=0  src=iteration boundary (2.0,1) [anvil:local]
      anvil:local  local:0058   r2.1    it=1     ts=2026-08-19T23:44:57Z  phase=ORACLE       SUBSTITUTED  after=0  src=iteration boundary (2.1,1) [anvil:local]
      anvil:local  local:0068   r2.1    it=2     ts=None                  phase=WAIT         SUBSTITUTED  after=0  src=iteration boundary (2.1,2) [anvil:local]
      anvil:local  local:0072   r2.1    it=3     ts=None                  phase=WAIT         SUBSTITUTED  after=0  src=iteration boundary (2.1,3) [anvil:local]
      anvil:local  local:0076   r2.1    it=4     ts=None                  phase=WAIT         SUBSTITUTED  after=0  src=iteration boundary (2.1,4) [anvil:local]
      anvil:local  local:0080   r2.1    it=5     ts=None                  phase=WAIT         SUBSTITUTED  after=0  src=iteration boundary (2.1,5) [anvil:local]
  NON-zero (count>=1) phases, PRIMARY sampling:
      anvil:local  phase=ORACLE       39
      anvil:local  phase=SETUP        2
      anvil:local  phase=STEWARD      15
      anvil:local  phase=WAIT         31
      anvil:web    phase=ORACLE       16
      anvil:web    phase=ORCHESTRATE  1
      anvil:web    phase=PLAN         5
      anvil:web    phase=SETUP        3
      anvil:web    phase=STEWARD      8
      anvil:web    phase=WAIT         1
      mobo:local   phase=ORACLE       7
      mobo:local   phase=STEWARD      11
      mobo:local   phase=WAIT         23
      mobo:web     phase=ORACLE       9
      mobo:web     phase=PLAN         1
      mobo:web     phase=READY        1
      mobo:web     phase=RESTART      2
      mobo:web     phase=STEWARD      10
      mobo:web     phase=WAIT         19

### variant V4: V2 + V3 together.
  PRIMARY sampling: 10 zero-count of 214 sample points
      anvil:local  phase=ORACLE       4
      anvil:local  phase=WAIT         4
      mobo:local   phase=ORACLE       1
      mobo:web     phase=ORACLE       1
      -- every zero-count sample point, listed --
      mobo:local   local-0008   rNone   it=1     ts=2026-08-20T08:55:41Z  phase=ORACLE       GENUINE      after=0  src=driver loop iteration marker
      mobo:web     web-0019     rNone   it=1     ts=2026-08-20T08:52:00Z  phase=ORACLE       SUBSTITUTED  after=0  src=ledger phase-row transition
      anvil:local  local:0039   r2.0    it=1     ts=2026-08-19T23:27:25Z  phase=ORACLE       GENUINE      after=0  src=phase_entered [ledger]
      anvil:local  local:0044   r2.0    it=1     ts=None                  phase=ORACLE       GENUINE      after=0  src=phase_entered [driver_log]
      anvil:local  local:0058   r2.1    it=1     ts=2026-08-19T23:44:57Z  phase=ORACLE       GENUINE      after=0  src=phase_entered [ledger]
      anvil:local  local:0066   r2.1    it=1     ts=None                  phase=ORACLE       GENUINE      after=0  src=phase_entered [driver_log]
      anvil:local  local:0068   r2.1    it=2     ts=None                  phase=WAIT         GENUINE      after=0  src=phase_entered [driver_log]
      anvil:local  local:0072   r2.1    it=3     ts=None                  phase=WAIT         GENUINE      after=0  src=phase_entered [driver_log]
      anvil:local  local:0076   r2.1    it=4     ts=None                  phase=WAIT         GENUINE      after=0  src=phase_entered [driver_log]
      anvil:local  local:0080   r2.1    it=5     ts=None                  phase=WAIT         GENUINE      after=0  src=phase_entered [driver_log]
  SUBSTITUTED (iteration boundary) sampling: 8 zero-count of 177 sample points
      anvil:local  phase=ORACLE       2
      anvil:local  phase=WAIT         4
      mobo:local   phase=ORACLE       1
      mobo:web     phase=ORACLE       1
      -- every zero-count sample point, listed --
      mobo:local   local-0008   rNone   it=1     ts=2026-08-20T08:55:41Z  phase=ORACLE       SUBSTITUTED  after=0  src=iteration boundary (None,1) [mobo:local]
      mobo:web     web-0019     rNone   it=1     ts=2026-08-20T08:52:00Z  phase=ORACLE       SUBSTITUTED  after=0  src=iteration boundary (None,1) [mobo:web]
      anvil:local  local:0039   r2.0    it=1     ts=2026-08-19T23:27:25Z  phase=ORACLE       SUBSTITUTED  after=0  src=iteration boundary (2.0,1) [anvil:local]
      anvil:local  local:0058   r2.1    it=1     ts=2026-08-19T23:44:57Z  phase=ORACLE       SUBSTITUTED  after=0  src=iteration boundary (2.1,1) [anvil:local]
      anvil:local  local:0068   r2.1    it=2     ts=None                  phase=WAIT         SUBSTITUTED  after=0  src=iteration boundary (2.1,2) [anvil:local]
      anvil:local  local:0072   r2.1    it=3     ts=None                  phase=WAIT         SUBSTITUTED  after=0  src=iteration boundary (2.1,3) [anvil:local]
      anvil:local  local:0076   r2.1    it=4     ts=None                  phase=WAIT         SUBSTITUTED  after=0  src=iteration boundary (2.1,4) [anvil:local]
      anvil:local  local:0080   r2.1    it=5     ts=None                  phase=WAIT         SUBSTITUTED  after=0  src=iteration boundary (2.1,5) [anvil:local]
  NON-zero (count>=1) phases, PRIMARY sampling:
      anvil:local  phase=ORACLE       39
      anvil:local  phase=SETUP        2
      anvil:local  phase=STEWARD      15
      anvil:local  phase=WAIT         31
      anvil:web    phase=ORACLE       16
      anvil:web    phase=ORCHESTRATE  1
      anvil:web    phase=PLAN         5
      anvil:web    phase=SETUP        3
      anvil:web    phase=STEWARD      8
      anvil:web    phase=WAIT         1
      mobo:local   phase=ORACLE       7
      mobo:local   phase=STEWARD      11
      mobo:local   phase=WAIT         23
      mobo:web     phase=ORACLE       9
      mobo:web     phase=PLAN         1
      mobo:web     phase=READY        1
      mobo:web     phase=RESTART      2
      mobo:web     phase=STEWARD      10
      mobo:web     phase=WAIT         19

==============================================================================
SECTION 7 — totals
==============================================================================
variant  sampling     lane             n   zero    >=1   max phases at count>=1
V1       primary      mobo:local      42      1     41    15 ORACLE,STEWARD,WAIT
V1       primary      mobo:web        43      1     42     7 ORACLE,PLAN,READY,RESTART,STEWARD,WAIT
V1       primary      anvil:local     95      8     87     5 ORACLE,SETUP,STEWARD,WAIT
V1       primary      anvil:web       34      0     34    16 ORACLE,ORCHESTRATE,PLAN,SETUP,STEWARD,WAIT
V1       boundary     mobo:local      46      1     45    15 ORACLE,STEWARD,WAIT
V1       boundary     mobo:web        23      1     22     7 ORACLE,PLAN,STEWARD,WAIT
V1       boundary     anvil:local     80      6     74     5 ORACLE,SETUP,STEWARD,WAIT
V1       boundary     anvil:web       28      0     28    16 None,ORACLE,PLAN,STEWARD
V2       primary      mobo:local      42      1     41    15 ORACLE,STEWARD,WAIT
V2       primary      mobo:web        43      1     42     7 ORACLE,PLAN,READY,RESTART,STEWARD,WAIT
V2       primary      anvil:local     95      8     87     5 ORACLE,SETUP,STEWARD,WAIT
V2       primary      anvil:web       34      0     34    16 ORACLE,ORCHESTRATE,PLAN,SETUP,STEWARD,WAIT
V2       boundary     mobo:local      46      1     45    15 ORACLE,STEWARD,WAIT
V2       boundary     mobo:web        23      1     22     7 ORACLE,PLAN,STEWARD,WAIT
V2       boundary     anvil:local     80      6     74     5 ORACLE,SETUP,STEWARD,WAIT
V2       boundary     anvil:web       28      0     28    16 None,ORACLE,PLAN,STEWARD
V3       primary      mobo:local      42      1     41    15 ORACLE,STEWARD,WAIT
V3       primary      mobo:web        43      1     42     7 ORACLE,PLAN,READY,RESTART,STEWARD,WAIT
V3       primary      anvil:local     95      8     87     5 ORACLE,SETUP,STEWARD,WAIT
V3       primary      anvil:web       34      0     34    10 ORACLE,ORCHESTRATE,PLAN,SETUP,STEWARD,WAIT
V3       boundary     mobo:local      46      1     45    15 ORACLE,STEWARD,WAIT
V3       boundary     mobo:web        23      1     22     7 ORACLE,PLAN,STEWARD,WAIT
V3       boundary     anvil:local     80      6     74     5 ORACLE,SETUP,STEWARD,WAIT
V3       boundary     anvil:web       28      0     28    10 None,ORACLE,PLAN,STEWARD
V4       primary      mobo:local      42      1     41    15 ORACLE,STEWARD,WAIT
V4       primary      mobo:web        43      1     42     7 ORACLE,PLAN,READY,RESTART,STEWARD,WAIT
V4       primary      anvil:local     95      8     87     5 ORACLE,SETUP,STEWARD,WAIT
V4       primary      anvil:web       34      0     34    10 ORACLE,ORCHESTRATE,PLAN,SETUP,STEWARD,WAIT
V4       boundary     mobo:local      46      1     45    15 ORACLE,STEWARD,WAIT
V4       boundary     mobo:web        23      1     22     7 ORACLE,PLAN,STEWARD,WAIT
V4       boundary     anvil:local     80      6     74     5 ORACLE,SETUP,STEWARD,WAIT
V4       boundary     anvil:web       28      0     28    10 None,ORACLE,PLAN,STEWARD

SECTION 7a — ORDERING SENSITIVITY. Same totals under O2 = pure file order.
  (All 21 anvil ruling records carry the date-only stamp 2026-08-20T00:00:00Z,
   so under O1 they sort to the head of their lane; under O2 they sit where the
   extractor placed them. mobo is unaffected — 0 null timestamps on mobo.)
order  variant  sampling     lane             n   zero    >=1   max
O1     V1       primary      mobo:local      42      1     41    15
O1     V1       primary      mobo:web        43      1     42     7
O1     V1       primary      anvil:local     95      8     87     5
O1     V1       primary      anvil:web       34      0     34    16
O1     V1       boundary     mobo:local      46      1     45    15
O1     V1       boundary     mobo:web        23      1     22     7
O1     V1       boundary     anvil:local     80      6     74     5
O1     V1       boundary     anvil:web       28      0     28    16
O1     V3       primary      mobo:local      42      1     41    15
O1     V3       primary      mobo:web        43      1     42     7
O1     V3       primary      anvil:local     95      8     87     5
O1     V3       primary      anvil:web       34      0     34    10
O1     V3       boundary     mobo:local      46      1     45    15
O1     V3       boundary     mobo:web        23      1     22     7
O1     V3       boundary     anvil:local     80      6     74     5
O1     V3       boundary     anvil:web       28      0     28    10
O2     V1       primary      mobo:local      42      1     41    15
O2     V1       primary      mobo:web        43      1     42     7
O2     V1       primary      anvil:local     95     87      8     5
O2     V1       primary      anvil:web       34      0     34     6
O2     V1       boundary     mobo:local      46      1     45    15
O2     V1       boundary     mobo:web        23      1     22     7
O2     V1       boundary     anvil:local     80     76      4     5
O2     V1       boundary     anvil:web       28      0     28    16
O2     V3       primary      mobo:local      42      1     41    15
O2     V3       primary      mobo:web        43      1     42     7
O2     V3       primary      anvil:local     95     87      8     5
O2     V3       primary      anvil:web       34      0     34     3
O2     V3       boundary     mobo:local      46      1     45    15
O2     V3       boundary     mobo:web        23      1     22     7
O2     V3       boundary     anvil:local     80     76      4     5
O2     V3       boundary     anvil:web       28      0     28    10

  O2 zero-count sample points that are NOT zero under O1 (V1, PRIMARY sampling):
    anvil:local  local:0093   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0094   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0097   phase=WAIT         O1=5 O2=0
    anvil:local  local:0101   phase=WAIT         O1=5 O2=0
    anvil:local  local:0105   phase=WAIT         O1=5 O2=0
    anvil:local  local:0111   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0113   phase=WAIT         O1=5 O2=0
    anvil:local  local:0117   phase=WAIT         O1=5 O2=0
    anvil:local  local:0121   phase=WAIT         O1=5 O2=0
    anvil:local  local:0151   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0152   phase=WAIT         O1=5 O2=0
    anvil:local  local:0157   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0159   phase=WAIT         O1=5 O2=0
    anvil:local  local:0163   phase=WAIT         O1=5 O2=0
    anvil:local  local:0167   phase=WAIT         O1=5 O2=0
    anvil:local  local:0194   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0195   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0198   phase=WAIT         O1=5 O2=0
    anvil:local  local:0199   phase=WAIT         O1=5 O2=0
    anvil:local  local:0206   phase=STEWARD      O1=5 O2=0
    anvil:local  local:0207   phase=STEWARD      O1=5 O2=0
    anvil:local  local:0210   phase=WAIT         O1=5 O2=0
    anvil:local  local:0211   phase=WAIT         O1=5 O2=0
    anvil:local  local:0215   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0216   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0220   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0224   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0228   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0232   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0236   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0239   phase=WAIT         O1=5 O2=0
    anvil:local  local:0242   phase=STEWARD      O1=5 O2=0
    anvil:local  local:0245   phase=STEWARD      O1=5 O2=0
    anvil:local  local:0248   phase=WAIT         O1=5 O2=0
    anvil:local  local:0253   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0255   phase=WAIT         O1=5 O2=0
    anvil:local  local:0259   phase=STEWARD      O1=5 O2=0
    anvil:local  local:0261   phase=WAIT         O1=5 O2=0
    anvil:local  local:0264   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0268   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0272   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0276   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0280   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0285   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0287   phase=WAIT         O1=5 O2=0
    anvil:local  local:0291   phase=STEWARD      O1=5 O2=0
    anvil:local  local:0293   phase=WAIT         O1=5 O2=0
    anvil:local  local:0296   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0300   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0304   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0308   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0312   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0316   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0318   phase=WAIT         O1=5 O2=0
    anvil:local  local:0321   phase=STEWARD      O1=5 O2=0
    anvil:local  local:0324   phase=STEWARD      O1=5 O2=0
    anvil:local  local:0326   phase=WAIT         O1=5 O2=0
    anvil:local  local:0362   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0367   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0388   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0394   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0402   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0408   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0411   phase=WAIT         O1=5 O2=0
    anvil:local  local:0413   phase=SETUP        O1=5 O2=0
    anvil:local  local:0419   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0423   phase=WAIT         O1=5 O2=0
    anvil:local  local:0427   phase=SETUP        O1=5 O2=0
    anvil:local  local:0441   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0442   phase=WAIT         O1=5 O2=0
    anvil:local  local:0444   phase=STEWARD      O1=5 O2=0
    anvil:local  local:0453   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0456   phase=WAIT         O1=5 O2=0
    anvil:local  local:0460   phase=STEWARD      O1=5 O2=0
    anvil:local  local:0464   phase=WAIT         O1=5 O2=0
    anvil:local  local:0468   phase=ORACLE       O1=5 O2=0
    anvil:local  local:0472   phase=WAIT         O1=5 O2=0
    anvil:local  local:0476   phase=STEWARD      O1=5 O2=0
    anvil:local  local:0481   phase=STEWARD      O1=5 O2=0

SECTION 7b — routing question: phases selected when count>=1 vs count==0 (PRIMARY sampling, V1), pooled over all four lanes
  count>=1: n=204  ORACLE=71, ORCHESTRATE=1, PLAN=6, READY=1, RESTART=2, SETUP=5, STEWARD=44, WAIT=74
  count==0: n=10  ORACLE=6, WAIT=4

SECTION 7c — same, SUBSTITUTED (iteration boundary) sampling, V1
  count>=1: n=169  None=1, ORACLE=61, PLAN=6, SETUP=2, STEWARD=42, WAIT=57
  count==0: n=8  ORACLE=4, WAIT=4

==============================================================================
SECTION 8 — data limits, as numbers
==============================================================================
  distinct scoped OD ids anywhere in the corpus: 69
  mobo:local   OD ids seen on any event=22   on a ruling=22   on a plan-merge=12   ruled-but-never-planned=10
  mobo:web     OD ids seen on any event=18   on a ruling=15   on a plan-merge=11   ruled-but-never-planned=4
  anvil:local  OD ids seen on any event=5    on a ruling=5    on a plan-merge=0    ruled-but-never-planned=5
  anvil:web    OD ids seen on any event=24   on a ruling=16   on a plan-merge=0    ruled-but-never-planned=16

  anvil:web round 3.2 (the ORCHESTRATE's round) — scoped id space:
    OD ids referenced by ANY anvil:web:3.2 event: 8 -> ['anvil:web:3.2:OD-1', 'anvil:web:3.2:OD-2', 'anvil:web:3.2:OD-3', 'anvil:web:3.2:OD-4', 'anvil:web:3.2:OD-5', 'anvil:web:3.2:OD-6', 'anvil:web:3.2:OD-7', 'anvil:web:3.2:OD-8']
    OD ids referenced by a RULING event in 3.2:  0 -> []
    ruling records with round_canon=='3.2' in anvil:web: 0

  null timestamp_utc: 493/1650 (all anvil). Ordering therefore uses the intermediate's carry-forward rule, re-derived and asserted equal above.
  null iteration on the PRIMARY sample points: mobo:local=0/42, mobo:web=3/43, anvil:local=0/95, anvil:web=5/34
```

---

## 4. Provenance

```text
provenance: in=1650 out=1650 dropped=0 (harness.load() — all 1650 records, no tier filter (Q12 needs every lane and every tier))
provenance: in=1650 out=1650 dropped=0 (grouped into the 4 paired lanes via the intermediate's `pairing` map (= harness._MOBO_LANE_PAIR): ledger-local+runner -> mobo:local, ledger-web -> mobo:web)
provenance: in=1650 out=214 dropped=1436 (kept only phase-selection sample points (per-lane rule in Section 1c of the output))
provenance: in=1650 out=177 dropped=1473 (SUBSTITUTED sampling: iteration boundaries taken verbatim from the intermediate's `iteration_boundaries` (= Q08's sampling))
```

Two further filters are internal to the counter walk and are reported as counts
inside the output rather than as `provenance()` lines, because they subset ids
rather than records:

- ruling records carrying at least one OD id: mobo:local 8/8, mobo:web 18/20,
  anvil:local 5/5, anvil:web 16/16 (Section 2 of the raw output).
- plan-merge records: 14 mobo:local, 12 mobo:web, **0 anvil** (Section 2).

---

## 5. Data limits — how each one bit

**The plan's own limit ("survives the missing `DESIGN.oracle.md` because it
needs id appearances inside events, not resolution against the register").**
Confirmed as a mechanism, with one consequence the plan did not name: the anvil
rulings that *did* survive are concentrated in rounds 3, 3.1 and 3.6 only.
**anvil:web round 3.2 — the ORCHESTRATE's own round — contains 0 ruling records
at all**, while 8 distinct `anvil:web:3.2:OD-*` ids are referenced there by
narration events. Under the harness's mandatory anvil round scoping, no OD id
scoped to 3.2 can ever open, so the 3.2 contribution to the count is 0 by
construction; the 16 (O1) / 6 (O2) open ids at the ORCHESTRATE are all from
rounds 3, 3.1 and 3.6. V3/V4 pool the rounds anyway and give 10 / 3.

**Phase-selection events in the web lanes.** Present in anvil:web (34
`phase_entered` ledger rows, reconstructed tier) — so anvil:web did **not**
degrade to iteration boundaries. Absent in mobo:web, which degraded to ledger
phase-row transitions (43 points, all labelled SUBSTITUTED); the
iteration-boundary sampling is reported for it too (23 points).

**Null `iteration` on sample points.** mobo:local 0/42, mobo:web 3/43,
anvil:local 0/95, anvil:web 5/34. The ORCHESTRATE `web:0816` is one of the
anvil:web 5 — it carries `iteration = null` (the H038 limit Q08 recorded); it is
still a sample point here because the sampling is `phase_entered`-based, not
iteration-based. Under the SUBSTITUTED iteration-boundary sampling it is **not**
a sample point at all, which is why Section 5b's boundary rows stop at
`web:0815`.

**Null `timestamp_utc`.** 493/1650, all anvil (367 anvil:local, 126 anvil:web).
Handled by the intermediate's carry-forward ordering, re-derived and asserted
identical here — and cross-checked against pure file order (O2), which is the
single largest source of movement in this query's numbers (see 1d).

**Tier.** No tier filter was applied — `harness.filter_tier()` is deliberately
not called, because dropping reconstructed rows would delete the entire
anvil:web sample set (all 34 `phase_entered` rows are reconstructed) and the
ORCHESTRATE record itself (tier reconstructed / source C). Tier is printed per
sample point in the full tables instead.

**Surviving n per group.** PRIMARY sampling 214 (42 / 43 / 95 / 34);
SUBSTITUTED iteration-boundary sampling 177 (46 / 23 / 80 / 28); 58 distinct
scoped OD ids opened on a ruling across the four lanes; 23 of those closed by a
landed plan (all on mobo); 35 ruled-but-never-planned (10 mobo:local, 4
mobo:web, 5 anvil:local, 16 anvil:web).

**Repeated narration.** anvil:local's 95 `phase_entered` rows come from three
independent evidence sources (driver_log 51, run_report 26, ledger 18) narrating
the same iterations; no de-duplication was applied, for the same reason Q08 gave
— cross-source identity is a judgment this query is not authorised to make. Each
row's `file_class` is printed in its `src` column so the duplication is visible.
