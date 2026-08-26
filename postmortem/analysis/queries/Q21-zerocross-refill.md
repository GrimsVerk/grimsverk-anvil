# Q21 — Queue zero-crossings and HIGH refills within two iterations

**Query id:** Q21. **Hypotheses served:** H026 (sole).

Numbers and provenance only. **No ruling is made here** on H026's CONFIRMS /
FALSIFIES conditions, and nothing below should be read as a verdict; that is a
different agent's job.

**Harness:** `postmortem/analysis/harness.py`, `HARNESS_VERSION =
1.0.1-frozen-20260826`. All 1650 records loaded via `harness.load()` with **no
tier filter**; every id read via `harness.ids_for()` / `ids_for_detailed()`;
every timestamp parsed via `harness.ts()`.

**Intermediate reused:** `postmortem/analysis/queries/cluster-queue-intermediate.json`
(Q08). Its `pairing`, per-lane carry-forward **ordering**, `is_filing`,
`bl_opened` / `filed_ids` and `iteration_boundaries` rule are reused verbatim.
The script re-derives the lane orderings from `harness.load()` and asserts they
reproduce the intermediate **event-id for event-id in all 7 raw lanes** before
using anything else from it (`ordering cross-check = OK` in the raw output).

---

## 1. The loud answer to the vacuity question

The implementation notes require the real-crossing vs never-positive split to be
made unmissable. Under the **primary** rules (OD+BL, first-seen enqueue, R2
closure, paired lanes, carry-forward order):

| lane | iteration segments | **REAL zero-crossings** (depth went >0 then back to 0) | never-positive zeros (trivially zero, nothing filed yet) | entry depth > 0 |
|---|---:|---:|---:|---:|
| anvil:local | 81 | **0** | 2 | 79 |
| anvil:web | 29 | **0** | 4 | 25 |
| mobo:local | 47 | **7** | 1 | 39 |
| mobo:web | 24 | **1** | 1 | 22 |
| **total** | **181** | **8** | **8** | **165** |

> **Does ANY real non-anvil-web-3.2 zero-crossing exist in the corpus?**
> **YES — all 8 of them.** Every real zero-crossing found is on a **mobo** lane
> (7 mobo:local, 1 mobo:web). **anvil:web round 3.2 contains ZERO real
> zero-crossings** — its 4 never-positive segments are the pre-3.2 prefix
> (`None`, round 3, round 3.1, and 3.2 iteration 1 itself, which *enters* at 0
> and leaves at 5). anvil:web's depth **rises monotonically 0 -> 5 -> 20 and
> never returns to 0**; anvil:local's rises 0 -> 2 -> 4 and never returns to 0.
> Neither anvil lane's queue ever drains at all.

So the question is not vacuous: 8 real crossings exist to test. It is however
**lane-asymmetric** — the crossings are all mobo, and the excepted round
(anvil-web-3.2) is one of the rounds that has none.

Event-granularity crossings (a single record taking depth from >0 to exactly 0)
agree: **3 corpus-wide**, all mobo (`local-0011`, `local-0031`, `web-0020`);
**0 on either anvil lane**.

## 2. Refill within <=2 iterations, over the 8 real crossings

"Refill event" = an event inside the next <=2 iteration segments that either
carries the intermediate's `is_filing` (`bl_opened` non-empty) **or** is the
first sighting of a BL-family scoped id ("events creating new BL ids").

| measure | count (of 8 real crossings) |
|---|---:|
| >=1 refill event within 2 iterations | **6** |
| **NO** refill event within 2 iterations | **2** — both mobo:local (`local-0013` it 2; `local-0018` it 3) |
| >=1 refill event under the NARROW marker only (`is_filing`/`bl_opened`) | 4 |
| zero persisted >=2 consecutive segments at entry depth 0 | 5 |
| ... of those, with no refill event in the window | **1** (`local-0013`, zero persisted **4** consecutive segments) |
| >=1 refill event carrying `verdict == 'HIGH'` | **0** |
| >=1 refill event with the token HIGH in prose | **0** |

Per-crossing detail, with iterations-to-first-refill:

| lane | round | iter | crossing event | zero persisted (segs) | refill events in <=2 it | iters-to-first-refill | verdict classes |
|---|---|---:|---|---:|---:|---|---|
| mobo:local | None | 2 | `local-0013` | 4 | **0** | — | — |
| mobo:local | None | 1 | `local-0015` | 3 | 1 | +2 | `{None: 1}` |
| mobo:local | None | 2 | `local-0017` | 2 | 1 | +1 | `{None: 1}` |
| mobo:local | None | 3 | `local-0018` | 1 | **0** | — | — |
| mobo:local | None | 6 | `local-0034` | 3 | 2 | +2 | `{None: 2}` |
| mobo:local | None | 7 | `local-0038` | 2 | 3 | +1 | `{None: 3}` |
| mobo:local | None | 8 | `local-0044` | 1 | 1 | +1 | `{None: 1}` |
| mobo:web | None | 2 | `web-0064` | 1 | 1 | +1 | `{None: 1}` |

**Every verdict value on every refill event in the corpus is `None`.** See §3.

## 3. Two fields the plan reads that the corpus cannot supply as written

### 3a. `verdict` (HIGH) — the class label does not exist

`verdict` is **null on all 616 mobo records** and on **976 of 1034 anvil
records**. Its only non-null values corpus-wide are CI/check outcomes:
`ENGINE_ERROR` (2), `GREEN` (10), `PASS` (16), `failure` (4), `success` (26) —
all anvil.

> **`verdict == 'HIGH'` occurs 0 times anywhere in the corpus**, on filing rows
> or any other row. The plan's "HIGH-class BL id" therefore has **no structured
> field to read**, and the "classify their verdict" step returns a single class:
> null.

Null-verdict counts on the two filing markers, **per lane** as the
implementation notes require:

| lane | F1 filings (`bl_opened`) | null verdict | non-null | records first-sighting a BL id | null verdict | non-null |
|---|---:|---:|---:|---:|---:|---:|
| anvil:local | 1 | 1 | **0** | 6 | 6 | **0** |
| anvil:web | 7 | 7 | **0** | 24 | 24 | **0** |
| mobo:local | 8 | 8 | **0** | 10 | 10 | **0** |
| mobo:web | 6 | 6 | **0** | 12 | 12 | **0** |
| **total** | **22** | **22 (100%)** | **0** | **52** | **52 (100%)** | **0** |

This confirms the plan's own stated doubt ("needs `verdict` on filing records,
which the inputs do not confirm is populated on reconstructed rows") in the
strongest form: it is populated on **no** filing record, reconstructed or not.

**Documented substitute, reported but not promoted to a rule:** the token `HIGH`
appears in free prose (`notes`/`raw`) on exactly **5 records**, all on the
mobo:web-paired timeline — `web-0067` (it 2, ruling_issued), `web-0074` (it 3,
ruling_issued), `web-0088` (it 4, check_failed), `web-0174` (it 9,
plan_written), `ledger-web-0063` (finding_logged, no iteration). **None of the
5 is an `is_filing` record**, and **none falls inside any real crossing's
2-iteration probe window** — hence the 0 in §2. The prose is narration *about*
HIGH filings (e.g. "it filed a HIGH uncertainty", "filing three HIGH
uncertainties — BL-20, BL-21, BL-22"), not a field on the filing rows
themselves, and it exists on mobo:web only — mobo:local, anvil:local and
anvil:web have no HIGH marker of any kind.

### 3b. `file_class` = backlog — exists, but ANVIL-ONLY and iteration-less

Unlike `verdict`, `file_class == 'backlog'` **does** exist: **16 records, all
anvil** (5 anvil:local, 11 anvil:web). But on anvil `file_class` classifies the
**evidence source**, not touched paths (harness module doc), so these are the
rows read out of a `BACKLOG.md`, all `event_subclass == 'backlog_item_present'`.

All 16 carry **`round = final` (canonically 3.6) and `iteration = null`**, so
none can ever land inside a probe window keyed on iteration, and none is in
round 3.2. 8 of the 16 carry `is_filing`. mobo has no `backlog` file_class
value; its stand-in (a `files_touched` path ending `BACKLOG.md`, a mobo-only
field) matches **28 records**. Both flags are carried on every refill row in the
raw output (`fc_backlog=`, `backlog_touch=`) so a ruler can re-slice either way.

## 4. Rule substitutions inherited from Q08 §1, and this query's deviations

Inherited unchanged from `Q08-uncertainty-counter.md` §1:

- **Ruling rule.** The plan says "closure (`ruling_kind`)". `ruling_kind` is
  **null on all 616 mobo records**; under the plan-literal rule (R1) mobo can
  never decrement and therefore has **no zero-crossings at all** (see V2 in the
  sensitivity table: 0 real crossings on every lane). The primary rule here is
  Q08's documented substitute **R2** = `ruling_kind is not None` **or**
  `event_class == 'ruling_issued'` (49 records: 21 anvil + 28 mobo).
  **Under the plan-literal R1, the corpus contains 0 real zero-crossings in any
  lane** — the entire H026 test collapses to vacuity. That contrast is the
  single most rule-sensitive number in this file.
- **Ordering.** Carry-forward `(last non-null timestamp_utc in file order, file
  index)`, per lane, identical to the intermediate (asserted).
- **Lane pairing.** mobo `ledger-local` + `runner` -> `mobo:local`;
  `ledger-web` -> `mobo:web`; anvil lanes stand alone. Four run lanes, as the
  plan's "all four lanes" requires.
- **Round canonicalisation.** anvil `final` -> `3.6`.
- **Filing marker.** Q08's F1 (`bl_opened` non-empty, 22 records) is used as the
  *narrow* refill marker; the plan's own broader phrase ("events creating new BL
  ids") is implemented as first-sighting of a BL-family scoped id and is the
  primary. Both are reported separately per crossing.

Deviations this query makes, all deliberate and all named here:

1. **Enqueue is FIRST-SEEN, not `bl_opened`.** The plan's Reads line says
   "`ids_referenced` first-seen vs closure", so the primary queue enqueues any
   OD- or BL-family scoped id the first time **any** record in the lane
   references it — a strictly broader queue than Q08's filing-only counter.
   Q08's rule is preserved as sensitivity variants V5/V6.
2. **Families.** The queue holds `OD` and `BL` families only (the plan says
   "OD/BL queue"). Family comes from `harness.ids_for_detailed()` — the
   reference object's own `family` on mobo, the harness's leading-alpha
   inference on anvil. Corpus OD/BL references: mobo OD 952 / BL 549, anvil OD
   72 / BL 103; 272 of 1650 records touch >=1 OD/BL id.
3. **Within-record order is ENQUEUE then CLOSE.** A ruling that is itself an
   id's first sighting opens and closes it in the same step. This is common:
   `opened_and_closed_same_event` = 8 (anvil:local), 29 (anvil:web), 26
   (mobo:local), 10 (mobo:web). It is why anvil's depth still rises despite
   rulings firing — the rulings mostly retire ids nobody's event ever
   introduced separately.
4. **Zero-crossing is measured at SEGMENT ENTRY** (`depth_before` of the first
   record of each iteration segment), because "within 2 iterations" is only
   definable on the iteration axis. Event-level crossings are reported
   alongside as a second granularity and agree on the lane split (3 mobo, 0
   anvil).
5. **`is_plan_merge`** from the intermediate is not used; Q21 needs no
   plan-merge marker.

## 5. Data limits and how each one bit

The plan flags Q21 as **partial**. Realised effects:

- **`verdict` unusable — the largest bite.** 100% null on all 22 F1 filings and
  all 52 new-BL records (§3a). The "classify their verdict" and "HIGH-class"
  halves of both the CLAIM and the CONFIRMS condition have **no data**, in every
  lane, at every crossing. Reported as a count (0 HIGH), not skipped.
- **`ruling_kind` mobo-null (616/616).** Under the plan-literal closure rule the
  count of real zero-crossings is **0 everywhere**. Every crossing reported here
  exists only because of the documented R2 substitute.
- **anvil rounds with unresolved ids — reported per round, not skipped**, as the
  author instructed. Section 4 of the raw output gives per-round enqueued /
  closed / max-depth / crossings for both anvil lanes. Ids still open at lane
  end: **anvil:local 4** (`2.0:BL-3`, `2.0:BL-4`, `3.6:BL-1`, `3.6:BL-2`),
  **anvil:web 20** (all 15 of round 3.2's ids, plus `3.6:BL-1/2` and three
  round-`None` ids). Per round:
  - anvil:local — 2.0: 2 enqueued / 0 closed; 2.1: 8/8; 2.2, 3.1, 3.2, 3.3,
    3.4, 3.5: 0 enqueued / 0 closed each (depth frozen at 2 for 58 consecutive
    segments); 3.6: 2/0.
  - anvil:web — round `None`: 29 enqueued / 29 closed (all inside single
    records); round 3: 0/0; round 3.1: 0/0; **round 3.2: 17 enqueued, 0
    closed**; round 3.6: 3/0.
  - **`rulings that closed any anvil:web:3.2 id = 0`.** The 15 distinct OD/BL
    ids of round 3.2 (`BL-3..BL-9`, `OD-1..OD-8`) are all still open at lane
    end. This is the plan's "most anvil rounds' DESIGN.oracle.md did not
    survive" limit as an exact number, and it is why anvil:web:3.2 can have no
    crossing: **nothing there was ever closed.**
- **Round-`None` id leakage inside 3.2 segments.** Two ids enqueued during
  round-3.2 *segments* are scoped `anvil:web:None:*` (`BL-5` in it 2, `BL-8` in
  it 10) — ledger-branch commits whose round is null and which the harness
  forbids merging into a round by guesswork. They inflate the 3.2 segment depth
  but are not round-3.2 ids; the "distinct ids enqueued in anvil:web:3.2 = 15"
  line counts only genuinely 3.2-scoped ones.
- **`iteration` null on 74.5% of the corpus** (Q08 §2 table; anvil:local 85.0%,
  anvil:web 88.3%, mobo:web 48.6%, mobo:local 34.5%). Null-iteration records
  never open a segment but **do** move the queue and **do** count as refill
  events inside whatever segment is open. This is why several refill events
  above are ledger rows with no iteration of their own.
- **Repeated (round, iteration) pairs on anvil** (three evidence sources
  narrating the same iterations; Q08 §3). No de-duplication is applied here
  either — it would need a cross-source identity judgment this query is not
  authorised to make. It cannot change the headline: anvil has 0 real crossings
  under every variant.
- **mobo `round` is null on all 616 records**, so all 8 real crossings report
  `round=None`; they are located by (lane, iteration, event_id).
- **No tier filter applied.** Per `preflight-calibration.md`, only ~34% of
  events carry any id and the recorded tier is nearly id-blind; filtering tiers
  would delete queue transitions rather than noise. Tier drift (+194 s / +228 s
  / +5841 s on the three mobo runs) does not affect this query — nothing here is
  a wall-clock measurement, only within-lane ordering.

**Surviving n per group:** 1650 records loaded, 0 dropped. Paired lane sizes
mobo:local 372, mobo:web 244, anvil:local 633, anvil:web 401. Iteration segments
47 / 24 / 81 / 29 (each including one pre-boundary segment). Records able to
move the queue: 272.

## 6. Sensitivity — six variants

Full table in Section 5 of the raw output. Real segment-entry zero-crossings by
variant, summed over lanes:

| variant | anvil:local | anvil:web | mobo:local | mobo:web | total |
|---|---:|---:|---:|---:|---:|
| **V1 primary** OD+BL / first-seen / R2 | 0 | **0** | 7 | 1 | **8** |
| V2 plan-literal OD+BL / first-seen / **R1** | 0 | **0** | 0 | 0 | **0** |
| V3 BL only / first-seen / R2 | 0 | **0** | 7 | 7 | 14 |
| V4 OD only / first-seen / R2 | 0 | **0** | 0 | 0 | 0 |
| V5 Q08-style OD+BL / **bl_opened** / R2 | 0 | **0** | 30 | 13 | 43 |
| V6 Q08-literal OD+BL / bl_opened / R1 | 0 | **0** | 0 | 0 | 0 |

> **No variant produces a single real zero-crossing on either anvil lane** —
> under every filing rule, every closure rule and every family subset tried.
> Conversely, **every variant that produces a real crossing anywhere produces
> one outside anvil:web:3.2**, because all of them are mobo.
> The count of mobo crossings swings from 0 (R1 closure) to 43 (Q08 filing-only
> queue with R2 closure) — an order of magnitude driven purely by the two
> documented substitutions.

---

## 7. Query code

Run as `python3 postmortem/analysis/q21.py` from `postmortem/analysis/`.

```python
#!/usr/bin/env python3
"""Q21 — queue zero-crossings and HIGH refills within two iterations.

Serves H026 (sole). Emits NUMBERS and PROVENANCE only. No verdict, no ruling.

Run from postmortem/analysis/ :  python3 q21.py

Reuses postmortem/analysis/queries/cluster-queue-intermediate.json (Q08's
per-lane ordered event tables, scoped_ids, is_filing/is_ruling, bl_opened,
iteration_boundaries) for ORDERING and for the is_filing/is_ruling booleans, and
re-derives everything id-related through harness.ids_for_detailed() so the
family split (OD / BL vs the rest) uses the only sanctioned id reader.
"""
import sys, os, json, re, collections

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import harness

INTER = os.path.join(HERE, "queries", "cluster-queue-intermediate.json")
P = print

# ===================================================================== load
rows = harness.load()
harness.provenance(rows, rows,
                   "harness.load() — NO tier filter: Q21 needs the whole id "
                   "lifecycle and the recorded tier is nearly id-blind "
                   "(preflight-calibration.md); dropping tiers would delete "
                   "queue transitions rather than noise")
by_eid = {r["event_id"]: r for r in rows}
for i, r in enumerate(rows):
    r["_i"] = i

inter = json.load(open(INTER, encoding="utf-8"))
PAIR = inter["pairing"]
P(f"HARNESS_VERSION      = {harness.HARNESS_VERSION}")
P(f"records loaded       = {len(rows)}")
P(f"intermediate harness = {inter['harness_version']}  records={inter['record_count']}")
assert inter["harness_version"] == harness.HARNESS_VERSION
assert inter["record_count"] == len(rows)

# Rebuild the paired lane timelines in the intermediate's CARRY-FORWARD order.
# The intermediate stores each RAW lane already ordered; a paired timeline is
# the merge of its raw lanes re-sorted by the same key. We recompute the key
# (carry-forward ts, file index) rather than trusting a merge of merges.
from datetime import datetime, timezone
SENTINEL = datetime(1, 1, 1, tzinfo=timezone.utc)


def order_lane(recs):
    carry = SENTINEL
    keyed = []
    for r in recs:
        t = harness.ts(r)
        if t is not None:
            carry = t
        keyed.append(((carry, r["_i"]), r))
    keyed.sort(key=lambda kr: kr[0])
    return [r for _, r in keyed]


RAW_LANES = list(inter["lanes"].keys())
raw_rows = {L: [r for r in rows if f"{r['repo']}:{r['lane']}" == L] for L in RAW_LANES}

# cross-check our ordering against the intermediate's, lane by lane
for L in RAW_LANES:
    mine = [r["event_id"] for r in order_lane(raw_rows[L])]
    theirs = [e["event_id"] for e in inter["lanes"][L]["events"]]
    assert mine == theirs, f"ordering mismatch in {L}"
P("ordering cross-check  = OK (all 7 raw lanes reproduce the intermediate exactly)")

TARGETS = sorted(set(PAIR.values()))          # the four run lanes
paired = {}
for tgt in TARGETS:
    merged = [r for L in RAW_LANES if PAIR[L] == tgt for r in raw_rows[L]]
    merged.sort(key=lambda r: r["_i"])
    paired[tgt] = order_lane(merged)

# annotate each record with the intermediate's booleans
inter_by_eid = {e["event_id"]: e for L in inter["lanes"].values() for e in L["events"]}
assert len(inter_by_eid) == len(rows)


def canon_round(r):
    rr = r.get("round")
    return "3.6" if rr == "final" else rr


# =========================================================== id family split
FAM_RE = re.compile(r"^([A-Za-z]+)")


def fam_of(bare):
    m = FAM_RE.match(bare.split("/")[-1])
    return m.group(1) if m else None


def queue_ids(r, families=("OD", "BL")):
    """Scoped keys of this record's ids whose family is in `families`.

    Family comes from harness.ids_for_detailed(); on mobo rows that is the
    reference object's own `family` field, on anvil rows it is the leading
    alpha run of the bare id (the harness's own inference). Both are used
    as-is — this query never re-parses ids_referenced itself.
    """
    out = set()
    for key, bare, fam, src in harness.ids_for_detailed(r):
        f = fam if fam else fam_of(bare)
        if f in families:
            out.add(key)
    return out


# family census, for the output
fam_census = collections.Counter()
for r in rows:
    for key, bare, fam, src in harness.ids_for_detailed(r):
        fam_census[(r["repo"], fam if fam else fam_of(bare))] += 1

n_odbl_rows = sum(1 for r in rows if queue_ids(r))
harness.provenance(rows, [r for r in rows if queue_ids(r)],
                   "records referencing >=1 OD- or BL-family scoped id "
                   "(the only records that can move the queue)")

# ============================================================ ruling rules
def is_ruling_R1(r):
    return r.get("ruling_kind") is not None


def is_ruling_R2(r):
    return is_ruling_R1(r) or r.get("event_class") == "ruling_issued"


harness.provenance(rows, [r for r in rows if is_ruling_R1(r)],
                   "ruling rule R1 (plan-literal: ruling_kind non-null)")
harness.provenance(rows, [r for r in rows if is_ruling_R2(r)],
                   "ruling rule R2 (primary substitute: R1 or "
                   "event_class=='ruling_issued'; ruling_kind is null on ALL "
                   "616 mobo rows)")

# ============================================================ filing rules
def filing_F1(r):
    """Intermediate's is_filing: bl_opened non-empty (Q08 rule F1)."""
    return bool(inter_by_eid[r["event_id"]]["is_filing"])


def new_bl_ids(r, seen_bl):
    """BL-family scoped keys this record is the FIRST to reference in its lane."""
    return sorted(k for k in queue_ids(r, ("BL",)) if k not in seen_bl)


harness.provenance(rows, [r for r in rows if filing_F1(r)],
                   "filing rule F1 (intermediate is_filing == bl_opened "
                   "non-empty) — the refill test's narrow filing marker")

# =================================================== HIGH-class substitute
# `verdict` NEVER takes the value HIGH anywhere in the corpus (see census
# below): it is null on all 616 mobo rows and on 976/1034 anvil rows, and its
# 58 non-null values are CI/check outcomes. The plan's "HIGH-class BL id"
# therefore has no structured field. Documented substitute, prose-only:
HIGH_RE = re.compile(r"\bHIGH\b")


def high_prose(r):
    """True if the token HIGH appears in this record's notes or raw text."""
    for k in ("notes", "raw"):
        v = r.get(k)
        if v is None:
            continue
        if HIGH_RE.search(v if isinstance(v, str) else json.dumps(v)):
            return True
    return False


def fc_backlog(r):
    """The plan's file_class=='backlog', read LITERALLY.

    It exists on ANVIL ONLY (16 records): anvil file_class classifies the
    EVIDENCE SOURCE, so 'backlog' there means "this row was read out of a
    BACKLOG.md". mobo's file_class vocabulary is {documents, mixed, null} and
    has no 'backlog' value at all.
    """
    return r.get("file_class") == "backlog"


def backlog_touch(r):
    """mobo-side stand-in for file_class=='backlog': a files_touched path
    ending in BACKLOG.md. files_touched is MOBO-ONLY (null on all 1034 anvil
    rows), so this and fc_backlog() cover disjoint halves of the corpus."""
    return any(str(p).endswith("BACKLOG.md") for p in (r.get("files_touched") or []))


harness.provenance(rows, [r for r in rows if high_prose(r)],
                   "HIGH-class substitute: token 'HIGH' present in notes/raw "
                   "(verdict never carries HIGH anywhere in the corpus)")
harness.provenance(rows, [r for r in rows if fc_backlog(r)],
                   "file_class == 'backlog' read literally (ANVIL-ONLY value; "
                   "mobo file_class vocabulary has no such value)")
harness.provenance(rows, [r for r in rows if backlog_touch(r)],
                   "mobo-side backlog stand-in: files_touched contains a "
                   "BACKLOG.md path (files_touched is mobo-only)")

# ======================================================= the queue timeline
def build_timeline(ordered, families, ruling_fn, enqueue="first_seen"):
    """Walk one paired lane; return the per-event depth trace.

    Queue = scoped ids of `families` that have been FIRST SEEN in this lane's
    ordered stream and not yet closed by a ruling.
      * enqueue == 'first_seen': any record referencing an id not yet seen in
        this lane enqueues it (the plan's "ids_referenced first-seen").
      * enqueue == 'bl_opened' : only the intermediate's is_filing records
        enqueue, using their filed_ids (Q08's rule; sensitivity only).
    Closure: a ruling record closes EVERY currently-open id its
    harness.ids_for() set intersects. Within one record the order is
    ENQUEUE then CLOSE, so a ruling that is itself an id's first sighting
    opens and closes it in the same step (counted in stats['same_event']).

    Returns list of per-event dicts with depth_before / depth_after.
    """
    open_set = set()
    seen = set()
    trace = []
    st = collections.Counter()
    for r in ordered:
        ie = inter_by_eid[r["event_id"]]
        before = len(open_set)
        ids = queue_ids(r, families)
        if enqueue == "first_seen":
            new = sorted(k for k in ids if k not in seen)
        else:
            new = sorted(k for k in ie["filed_ids"]
                         if fam_of(k.split(":")[-1]) in families and k not in seen)
        for k in new:
            seen.add(k)
            open_set.add(k)
            st["enqueued"] += 1
        closed = []
        if ruling_fn(r):
            st["ruling_records"] += 1
            hit = open_set & set(harness.ids_for(r))
            hit = {k for k in hit if fam_of(k.split(":")[-1]) in families}
            if hit:
                st["ruling_records_that_closed"] += 1
            for k in sorted(hit):
                open_set.discard(k)
                closed.append(k)
                st["closed"] += 1
                if k in new:
                    st["same_event"] += 1
        trace.append({
            "i": r["_i"], "event_id": r["event_id"], "ts": r.get("timestamp_utc"),
            "round": canon_round(r), "iteration": r.get("iteration"),
            "phase": r.get("phase"), "event_class": r.get("event_class"),
            "verdict": r.get("verdict"), "file_class": r.get("file_class"),
            "enqueued": new, "closed": closed,
            "depth_before": before, "depth_after": len(open_set),
            "is_filing": bool(ie["is_filing"]), "bl_opened": ie["bl_opened"],
            "filed_ids": ie["filed_ids"],
            "new_bl": sorted(k for k in new
                             if fam_of(k.split(":")[-1]) == "BL"),
            "high_prose": high_prose(r), "backlog_touch": backlog_touch(r),
            "fc_backlog": fc_backlog(r),
        })
    return trace, sorted(open_set), st


def segment(trace):
    """Split a lane trace into iteration SEGMENTS.

    A segment opens at each record whose (round, iteration) differs from the
    previous non-null-iteration record's (the intermediate's boundary rule).
    Records with a null iteration join the segment already open. Records
    before the lane's first boundary form segment index -1 ('pre').
    """
    segs = []
    cur = object()
    for ev in trace:
        it = ev["iteration"]
        if it is not None:
            k = (ev["round"], it)
            if k != cur:
                segs.append({"round": k[0], "iteration": it,
                             "first_event_id": ev["event_id"], "first_i": ev["i"],
                             "ts_first": ev["ts"], "events": []})
                cur = k
        if not segs:
            segs.append({"round": None, "iteration": None,
                         "first_event_id": ev["event_id"], "first_i": ev["i"],
                         "ts_first": ev["ts"], "events": [], "pre": True})
        segs[-1]["events"].append(ev)
    for s in segs:
        s["depth_before"] = s["events"][0]["depth_before"]
        s["depth_after"] = s["events"][-1]["depth_after"]
        s["depth_max"] = max(e["depth_after"] for e in s["events"])
        s["depth_min"] = min(e["depth_after"] for e in s["events"])
    return segs


def crossings(segs):
    """Classify every segment whose ENTRY depth is 0.

    real       : depth was > 0 at some earlier point in this lane and has
                 returned to 0 by this segment's entry  -> a true
                 depth>0 -> depth==0 zero-crossing
    never_pos  : depth has never been positive in this lane up to here — a
                 trivially-zero boundary, NOT a crossing
    """
    out = []
    ever_pos = False
    for idx, s in enumerate(segs):
        entry = s["depth_before"]
        kind = None
        if entry == 0:
            kind = "real" if ever_pos else "never_positive"
        out.append({"seg_index": idx, "round": s["round"], "iteration": s["iteration"],
                    "first_event_id": s["first_event_id"], "ts": s["ts_first"],
                    "depth_before": entry, "depth_after": s["depth_after"],
                    "depth_max": s["depth_max"], "zero_kind": kind,
                    "is_pre": bool(s.get("pre"))})
        if s["depth_max"] > 0 or entry > 0:
            ever_pos = True
    return out


def event_level_crossings(trace):
    """Event-granularity crossings: depth_before>0 and depth_after==0."""
    return [ev for ev in trace if ev["depth_before"] > 0 and ev["depth_after"] == 0]


def refill_probe(segs, cidx, window=2):
    """The <=`window` iteration segments FOLLOWING segment index cidx.

    Returns (probe_segments, filings) where filings lists every event in the
    probe that either (a) carries the intermediate's is_filing, or (b) is the
    first sighting of a BL-family scoped id ("events creating new BL ids"),
    with that event's verdict field value.
    """
    probe = segs[cidx + 1: cidx + 1 + window]
    fil = []
    for off, s in enumerate(probe, start=1):
        for ev in s["events"]:
            if ev["is_filing"] or ev["new_bl"]:
                fil.append({"iters_after": off, "round": s["round"],
                            "iteration": s["iteration"], "event_id": ev["event_id"],
                            "event_class": ev["event_class"], "phase": ev["phase"],
                            "is_filing": ev["is_filing"], "new_bl": ev["new_bl"],
                            "bl_opened": ev["bl_opened"], "verdict": ev["verdict"],
                            "file_class": ev["file_class"],
                            "high_prose": ev["high_prose"],
                            "backlog_touch": ev["backlog_touch"],
                            "fc_backlog": ev["fc_backlog"]})
    return probe, fil


def zero_persistence(segs, cidx):
    """How many CONSECUTIVE segments from cidx onward enter at depth 0.

    The falsify condition asks whether a queue-zero 'persisted >=2 iterations
    without new filings'; this is the persistence half of that measure.
    """
    n = 0
    for s in segs[cidx:]:
        if s["depth_before"] == 0:
            n += 1
        else:
            break
    return n


# ============================================================ SECTION 0
P("\n" + "=" * 78)
P("SECTION 0 — the two fields the plan reads that the corpus does not carry")
P("=" * 78)

vc = collections.Counter((r["repo"], r.get("verdict")) for r in rows)
P("\n0a. `verdict` census, per repo (the plan wants verdict == HIGH):")
for k in sorted(vc, key=str):
    P(f"    {k[0]:<6} verdict={str(k[1]):<14} {vc[k]:>5}")
P(f"    -> distinct non-null verdict values corpus-wide: "
  f"{sorted({r['verdict'] for r in rows if r.get('verdict') is not None})}")
P("    -> occurrences of verdict == 'HIGH': 0  (0 on filing records, 0 anywhere)")
nv_f = [r for r in rows if filing_F1(r)]
P(f"    -> F1 filing records: {len(nv_f)}; of those, verdict null on "
  f"{sum(1 for r in nv_f if r.get('verdict') is None)} "
  f"({100*sum(1 for r in nv_f if r.get('verdict') is None)/len(nv_f):.1f}%)")
P("    -> per lane, F1 filings with a NULL verdict:")
lc = collections.Counter((PAIR[f"{r['repo']}:{r['lane']}"],
                          r.get("verdict") is None) for r in nv_f)
for L in TARGETS:
    tot = sum(v for (l, _), v in lc.items() if l == L)
    nul = lc.get((L, True), 0)
    P(f"         {L:<12} filings={tot:>3}  null_verdict={nul:>3}  "
      f"non_null={tot-nul:>3}")
P("    -> per lane, ALL records first-sighting a BL id (the broad refill "
  "marker), verdict nullity:")
seen_bl_l = collections.Counter()
for L in TARGETS:
    seen = set()
    tot = nul = 0
    for r in paired[L]:
        nb = [k for k in queue_ids(r, ("BL",)) if k not in seen]
        seen |= set(nb)
        if nb:
            tot += 1
            nul += (r.get("verdict") is None)
    P(f"         {L:<12} new-BL records={tot:>3}  null_verdict={nul:>3}  "
      f"non_null={tot-nul:>3}")

P("\n0b. `file_class` vocabulary, per repo (the plan wants file_class=='backlog'):")
fcc = collections.Counter((r["repo"], r.get("file_class")) for r in rows)
for k in sorted(fcc, key=str):
    P(f"    {k[0]:<6} file_class={str(k[1]):<18} {fcc[k]:>5}")
P(f"    -> occurrences of file_class == 'backlog': "
  f"{sum(1 for r in rows if fc_backlog(r))} "
  f"(repos: {sorted({r['repo'] for r in rows if fc_backlog(r)})}; "
  f"lanes: {sorted({r['repo']+':'+r['lane'] for r in rows if fc_backlog(r)})})")
P("       those 16 anvil file_class=='backlog' rows:")
for r in rows:
    if fc_backlog(r):
        P(f"         {r['event_id']:<12} {r['repo']}:{r['lane']:<6} "
          f"round={str(r.get('round')):<6} it={str(r.get('iteration')):<5} "
          f"{str(r['event_subclass']):<24} is_filing={filing_F1(r)} "
          f"verdict={r.get('verdict')} ids={harness.ids_for(r)}")
P(f"    -> mobo-side stand-in (files_touched contains a BACKLOG.md path, "
  f"MOBO-ONLY field): {sum(1 for r in rows if backlog_touch(r))} records")

P("\n0c. HIGH-class substitute — token 'HIGH' in notes/raw prose:")
for r in rows:
    if high_prose(r):
        P(f"    {r['event_id']:<18} {r['repo']}:{r['lane']:<12} round={str(r.get('round')):<6} "
          f"it={str(r.get('iteration')):<5} {r['event_class']:<16} "
          f"is_filing={filing_F1(r)} verdict={r.get('verdict')}")
P(f"    total: {sum(1 for r in rows if high_prose(r))} records, all mobo:web-paired")

P("\n0d. OD/BL id-family census (harness.ids_for_detailed families):")
for k in sorted(fam_census, key=str):
    if k[1] in ("OD", "BL"):
        P(f"    {k[0]:<6} family={k[1]:<4} references={fam_census[k]:>5}")
P(f"    records referencing >=1 OD/BL id: {n_odbl_rows} of {len(rows)}")

# ============================================================ SECTION 1
P("\n" + "=" * 78)
P("SECTION 1 — per-lane queue-depth timeline (PRIMARY: OD+BL, first-seen")
P("            enqueue, R2 closure, paired lanes, carry-forward order)")
P("=" * 78)

PRIM = {}
for tgt in TARGETS:
    tr, fin, st = build_timeline(paired[tgt], ("OD", "BL"), is_ruling_R2, "first_seen")
    segs = segment(tr)
    cr = crossings(segs)
    PRIM[tgt] = (tr, fin, st, segs, cr)

for tgt in TARGETS:
    tr, fin, st, segs, cr = PRIM[tgt]
    depths = [e["depth_after"] for e in tr]
    nseg = len([s for s in segs if not s.get("pre")])
    P(f"\n--- {tgt}  (n={len(tr)} records, {nseg} iteration segments"
      f"{' + 1 pre-boundary segment' if segs and segs[0].get('pre') else ''}) ---")
    P(f"    enqueued={st['enqueued']} closed={st['closed']} "
      f"ruling_records={st['ruling_records']} "
      f"rulings_that_closed={st['ruling_records_that_closed']} "
      f"opened_and_closed_same_event={st['same_event']}")
    P(f"    depth: min={min(depths)} max={max(depths)} final={len(fin)} "
      f"first_positive_at_event_index="
      f"{next((i for i,d in enumerate(depths) if d>0), None)}")
    P(f"    events at depth 0: {sum(1 for d in depths if d==0)} / {len(depths)}")
    zr = [c for c in cr if c["zero_kind"] == "real"]
    zn = [c for c in cr if c["zero_kind"] == "never_positive"]
    nz = [c for c in cr if c["zero_kind"] is None]
    P(f"    segments by entry depth: REAL zero-crossings={len(zr)}  "
      f"never-positive zeros={len(zn)}  entry depth>0={len(nz)}")
    P(f"    event-level real crossings (depth_before>0 -> depth_after==0): "
      f"{len(event_level_crossings(tr))}")
    P(f"\n    {'seg':>4} {'round':>7} {'iter':>5} {'in':>4} {'max':>4} {'out':>4}  "
      f"{'first_event':<16} {'kind'}")
    for c in cr:
        P(f"    {c['seg_index']:>4} {str(c['round']):>7} {str(c['iteration']):>5} "
          f"{c['depth_before']:>4} {c['depth_max']:>4} {c['depth_after']:>4}  "
          f"{c['first_event_id']:<16} "
          f"{c['zero_kind'] or 'nonzero-entry'}{'  [pre-boundary]' if c['is_pre'] else ''}")

# ============================================================ SECTION 2
P("\n" + "=" * 78)
P("SECTION 2 — REAL zero-crossings and their <=2-iteration refill probe")
P("=" * 78)

all_real = []
for tgt in TARGETS:
    tr, fin, st, segs, cr = PRIM[tgt]
    reals = [c for c in cr if c["zero_kind"] == "real"]
    P(f"\n--- {tgt}: {len(reals)} REAL zero-crossing(s) ---")
    if not reals:
        P("    none")
        continue
    for c in reals:
        probe, fil = refill_probe(segs, c["seg_index"], 2)
        nulls = sum(1 for f in fil if f["verdict"] is None)
        highs = [f for f in fil if f["high_prose"]]
        first = min((f["iters_after"] for f in fil), default=None)
        all_real.append((tgt, c, probe, fil))
        persist = zero_persistence(segs, c["seg_index"])
        P(f"    crossing seg#{c['seg_index']} round={c['round']} "
          f"iter={c['iteration']} at {c['first_event_id']} ts={c['ts']}")
        P(f"      consecutive segments entered at depth 0 from here: {persist}")
        P(f"      probe = next {len(probe)} iteration segment(s): "
          f"{[(s['round'], s['iteration'], s['first_event_id']) for s in probe]}")
        P(f"      refill events (is_filing OR first-sighting of a BL id): {len(fil)}"
          f"   iterations_to_first_refill={first}")
        P(f"      verdict values on those events: "
          f"{dict(collections.Counter(str(f['verdict']) for f in fil))}  "
          f"(null verdict on {nulls}/{len(fil)})")
        P(f"      HIGH-prose among them: {len(highs)} "
          f"{[f['event_id'] for f in highs]}")
        for f in fil:
            P(f"        +{f['iters_after']} it  {f['event_id']:<16} "
              f"{str(f['event_class']):<18} phase={str(f['phase']):<10} "
              f"is_filing={str(f['is_filing']):<5} bl_opened={f['bl_opened']} "
              f"new_bl={f['new_bl']} verdict={f['verdict']} "
              f"HIGHprose={f['high_prose']} backlog_touch={f['backlog_touch']} "
              f"fc_backlog={f['fc_backlog']}")

P("\n--- corpus roll-up over REAL zero-crossings (primary rules) ---")
P(f"    total REAL zero-crossings: {len(all_real)}")
no_refill = [(t, c) for t, c, p, f in all_real if not f]
P(f"    with >=1 refill event within 2 iterations: "
  f"{sum(1 for t,c,p,f in all_real if f)}")
P(f"    with NO refill event within 2 iterations : {len(no_refill)}")
for t, c in no_refill:
    segs = PRIM[t][3]
    P(f"        {t} round={c['round']} iter={c['iteration']} "
      f"{c['first_event_id']}  zero_persisted_segments="
      f"{zero_persistence(segs, c['seg_index'])}")
P(f"    with the narrow filing marker (is_filing / bl_opened) inside 2 "
  f"iterations: {sum(1 for t,c,p,f in all_real if any(x['is_filing'] for x in f))}")
P(f"    zeros that persisted >=2 consecutive segments at entry depth 0: "
  f"{sum(1 for t,c,p,f in all_real if zero_persistence(PRIM[t][3], c['seg_index'])>=2)}")
P(f"    ... of those, with NO refill event in the window: "
  f"{sum(1 for t,c,p,f in all_real if zero_persistence(PRIM[t][3], c['seg_index'])>=2 and not f)}")
hi = [(t, c) for t, c, p, f in all_real if any(x["high_prose"] for x in f)]
P(f"    with >=1 HIGH-prose refill event within 2 iterations: {len(hi)}")
P(f"    with >=1 refill event carrying verdict=='HIGH'        : 0 "
  f"(verdict never equals HIGH anywhere in the corpus)")

non32 = [(t, c) for t, c, p, f in all_real
         if not (t == "anvil:web" and c["round"] == "3.2")]
P(f"\n    REAL zero-crossings OUTSIDE anvil:web round 3.2: {len(non32)}")
for t, c in non32:
    P(f"        {t} round={c['round']} iter={c['iteration']} {c['first_event_id']}")
P(f"    REAL zero-crossings INSIDE anvil:web round 3.2 : "
  f"{len(all_real) - len(non32)}")

# ============================================================ SECTION 3
P("\n" + "=" * 78)
P("SECTION 3 — anvil:web round 3.2 in full (the round the claim excepts)")
P("=" * 78)
tr, fin, st, segs, cr = PRIM["anvil:web"]
s32 = [s for s in segs if s["round"] == "3.2"]
P(f"anvil:web round 3.2 iteration segments: {len(s32)}")
P(f"  {'round':>6} {'iter':>5} {'in':>4} {'max':>4} {'out':>4} {'n_ev':>5}  "
  f"{'first_event':<14} enqueued_in_segment")
for s in s32:
    enq = [k for e in s["events"] for k in e["enqueued"]]
    P(f"  {s['round']:>6} {s['iteration']:>5} {s['depth_before']:>4} "
      f"{s['depth_max']:>4} {s['depth_after']:>4} {len(s['events']):>5}  "
      f"{s['first_event_id']:<14} {enq}")
ids32 = sorted({k for e in tr for k in e["enqueued"] if ":3.2:" in k})
P(f"\ndistinct OD/BL scoped ids ever enqueued in anvil:web:3.2 = {len(ids32)}")
P(f"  {ids32}")
cl32 = [(e["event_id"], e["closed"]) for e in tr if any(":3.2:" in k for k in e["closed"])]
P(f"rulings that closed any anvil:web:3.2 id = {len(cl32)} {cl32}")

# ============================================================ SECTION 4
P("\n" + "=" * 78)
P("SECTION 4 — per-round depth summary for BOTH anvil lanes")
P("            (anvil ids restart per (lane, round): harness coverage §3c)")
P("=" * 78)
for tgt in ("anvil:local", "anvil:web"):
    tr, fin, st, segs, cr = PRIM[tgt]
    P(f"\n--- {tgt} ---")
    P(f"  {'round':>7} {'segs':>5} {'ids_enqueued':>13} {'ids_closed':>11} "
      f"{'max_depth':>10} {'real_zx':>8} {'neverpos':>9}")
    rounds = []
    for s in segs:
        if s["round"] not in rounds:
            rounds.append(s["round"])
    for rr in rounds:
        ss = [s for s in segs if s["round"] == rr]
        cc = [c for c in cr if c["round"] == rr]
        enq = sum(len(e["enqueued"]) for s in ss for e in s["events"])
        clo = sum(len(e["closed"]) for s in ss for e in s["events"])
        P(f"  {str(rr):>7} {len(ss):>5} {enq:>13} {clo:>11} "
          f"{max(s['depth_max'] for s in ss):>10} "
          f"{sum(1 for c in cc if c['zero_kind']=='real'):>8} "
          f"{sum(1 for c in cc if c['zero_kind']=='never_positive'):>9}")
    unres = [k for k in fin]
    P(f"  ids still OPEN at lane end (unresolved): {len(unres)}")
    P(f"    {unres if len(unres) <= 40 else unres[:40] + ['...']}")

# ============================================================ SECTION 5
P("\n" + "=" * 78)
P("SECTION 5 — sensitivity: does any variant produce a REAL zero-crossing?")
P("=" * 78)
VARIANTS = [
    ("V1 primary  OD+BL / first-seen / R2", ("OD", "BL"), is_ruling_R2, "first_seen"),
    ("V2 plan-lit  OD+BL / first-seen / R1", ("OD", "BL"), is_ruling_R1, "first_seen"),
    ("V3 BL only   BL    / first-seen / R2", ("BL",), is_ruling_R2, "first_seen"),
    ("V4 OD only   OD    / first-seen / R2", ("OD",), is_ruling_R2, "first_seen"),
    ("V5 Q08-style OD+BL / bl_opened  / R2", ("OD", "BL"), is_ruling_R2, "bl_opened"),
    ("V6 Q08-lit   OD+BL / bl_opened  / R1", ("OD", "BL"), is_ruling_R1, "bl_opened"),
]
P(f"\n{'variant':<38} {'lane':<12} {'maxdepth':>8} {'segs':>5} "
  f"{'REALzx':>7} {'neverpos0':>10} {'evt_zx':>7}")
sens = {}
for name, fams, rf, enq in VARIANTS:
    for tgt in TARGETS:
        tr, fin, st, = build_timeline(paired[tgt], fams, rf, enq)[0:3]
        segs = segment(tr)
        cr = crossings(segs)
        ev = event_level_crossings(tr)
        sens[(name, tgt)] = (cr, ev)
        P(f"{name:<38} {tgt:<12} {max(e['depth_after'] for e in tr):>8} "
          f"{len(segs):>5} {sum(1 for c in cr if c['zero_kind']=='real'):>7} "
          f"{sum(1 for c in cr if c['zero_kind']=='never_positive'):>10} "
          f"{len(ev):>7}")

P("\nREAL segment-entry zero-crossings found by ANY variant, listed:")
found = False
for (name, tgt), (cr, ev) in sorted(sens.items()):
    for c in cr:
        if c["zero_kind"] == "real":
            found = True
            P(f"    {name} | {tgt} round={c['round']} iter={c['iteration']} "
              f"{c['first_event_id']}")
if not found:
    P("    (none — no variant produces a segment-entry zero-crossing anywhere)")

P("\nEVENT-level real crossings (depth>0 -> depth==0 at a single record) by variant:")
for (name, tgt), (cr, ev) in sorted(sens.items()):
    if ev:
        P(f"    {name} | {tgt}: {len(ev)}")
        for e in ev:
            P(f"        {e['event_id']:<16} round={str(e['round']):<6} "
              f"it={str(e['iteration']):<5} closed={e['closed']} "
              f"depth {e['depth_before']}->0")

# ============================================================ SECTION 6
P("\n" + "=" * 78)
P("SECTION 6 — how long each lane's queue sat at zero BEFORE it first went")
P("            positive (the never-positive prefix), and the tail")
P("=" * 78)
for tgt in TARGETS:
    tr, fin, st, segs, cr = PRIM[tgt]
    pre = [c for c in cr if c["zero_kind"] == "never_positive"]
    P(f"\n--- {tgt} ---")
    P(f"  never-positive segments (queue never yet non-empty): {len(pre)} of "
      f"{len(segs)}")
    if pre:
        P(f"    from ({pre[0]['round']}, {pre[0]['iteration']}) "
          f"{pre[0]['first_event_id']} through ({pre[-1]['round']}, "
          f"{pre[-1]['iteration']}) {pre[-1]['first_event_id']}")
    firstpos = next((e for e in tr if e["depth_after"] > 0), None)
    P(f"  first event to make depth>0: "
      f"{firstpos['event_id'] if firstpos else None} "
      f"round={firstpos['round'] if firstpos else None} "
      f"it={firstpos['iteration'] if firstpos else None} "
      f"enqueued={firstpos['enqueued'] if firstpos else None}")
    P(f"  depth at last event of lane: {tr[-1]['depth_after']} "
      f"({tr[-1]['event_id']})")
    P(f"  segments after the first positive depth: "
      f"{sum(1 for c in cr if c['zero_kind'] != 'never_positive')}, of which "
      f"entry-depth==0: {sum(1 for c in cr if c['zero_kind']=='real')}")

# ============================================================ provenance
P("\n" + "=" * 78)
P("PROVENANCE")
P("=" * 78)
P(harness.dump_provenance())
```

---

## 8. Raw output, verbatim

```text
HARNESS_VERSION      = 1.0.1-frozen-20260826
records loaded       = 1650
intermediate harness = 1.0.1-frozen-20260826  records=1650
ordering cross-check  = OK (all 7 raw lanes reproduce the intermediate exactly)

==============================================================================
SECTION 0 — the two fields the plan reads that the corpus does not carry
==============================================================================

0a. `verdict` census, per repo (the plan wants verdict == HIGH):
    anvil  verdict=ENGINE_ERROR       2
    anvil  verdict=GREEN             10
    anvil  verdict=PASS              16
    anvil  verdict=failure            4
    anvil  verdict=success           26
    anvil  verdict=None             976
    mobo   verdict=None             616
    -> distinct non-null verdict values corpus-wide: ['ENGINE_ERROR', 'GREEN', 'PASS', 'failure', 'success']
    -> occurrences of verdict == 'HIGH': 0  (0 on filing records, 0 anywhere)
    -> F1 filing records: 22; of those, verdict null on 22 (100.0%)
    -> per lane, F1 filings with a NULL verdict:
         anvil:local  filings=  1  null_verdict=  1  non_null=  0
         anvil:web    filings=  7  null_verdict=  7  non_null=  0
         mobo:local   filings=  8  null_verdict=  8  non_null=  0
         mobo:web     filings=  6  null_verdict=  6  non_null=  0
    -> per lane, ALL records first-sighting a BL id (the broad refill marker), verdict nullity:
         anvil:local  new-BL records=  6  null_verdict=  6  non_null=  0
         anvil:web    new-BL records= 24  null_verdict= 24  non_null=  0
         mobo:local   new-BL records= 10  null_verdict= 10  non_null=  0
         mobo:web     new-BL records= 12  null_verdict= 12  non_null=  0

0b. `file_class` vocabulary, per repo (the plan wants file_class=='backlog'):
    anvil  file_class=backlog               16
    anvil  file_class=commit_metadata      149
    anvil  file_class=driver_log           233
    anvil  file_class=ledger               370
    anvil  file_class=oracle_decisions      21
    anvil  file_class=other                  2
    anvil  file_class=review_index          31
    anvil  file_class=review_tombstone      15
    anvil  file_class=review_verdict         9
    anvil  file_class=run_report           141
    anvil  file_class=salvage_index          1
    anvil  file_class=setup_log              5
    anvil  file_class=wait_log               5
    anvil  file_class=worker_log            36
    mobo   file_class=documents            406
    mobo   file_class=mixed                 10
    mobo   file_class=None                 200
    -> occurrences of file_class == 'backlog': 16 (repos: ['anvil']; lanes: ['anvil:local', 'anvil:web'])
       those 16 anvil file_class=='backlog' rows:
         local:0560   anvil:local  round=final  it=None  backlog_item_present     is_filing=False verdict=None ids=['anvil:local:3.6:BL-1']
         local:0561   anvil:local  round=final  it=None  backlog_item_present     is_filing=False verdict=None ids=['anvil:local:3.6:BL-2']
         local:0562   anvil:local  round=final  it=None  backlog_item_present     is_filing=False verdict=None ids=['anvil:local:3.6:BL-3']
         local:0563   anvil:local  round=final  it=None  backlog_item_present     is_filing=False verdict=None ids=['anvil:local:3.6:BL-4']
         local:0564   anvil:local  round=final  it=None  backlog_item_present     is_filing=True verdict=None ids=['anvil:local:3.6:BL-5']
         web:0947     anvil:web    round=final  it=None  backlog_item_present     is_filing=False verdict=None ids=['anvil:web:3.6:BL-1']
         web:0948     anvil:web    round=final  it=None  backlog_item_present     is_filing=False verdict=None ids=['anvil:web:3.6:BL-2']
         web:0949     anvil:web    round=final  it=None  backlog_item_present     is_filing=False verdict=None ids=['anvil:web:3.6:BL-3']
         web:0950     anvil:web    round=final  it=None  backlog_item_present     is_filing=False verdict=None ids=['anvil:web:3.6:BL-4']
         web:0951     anvil:web    round=final  it=None  backlog_item_present     is_filing=True verdict=None ids=['anvil:web:3.6:BL-5']
         web:0952     anvil:web    round=final  it=None  backlog_item_present     is_filing=True verdict=None ids=['anvil:web:3.6:BL-6']
         web:0953     anvil:web    round=final  it=None  backlog_item_present     is_filing=True verdict=None ids=['anvil:web:3.6:BL-7']
         web:0954     anvil:web    round=final  it=None  backlog_item_present     is_filing=True verdict=None ids=['anvil:web:3.6:BL-8']
         web:0955     anvil:web    round=final  it=None  backlog_item_present     is_filing=True verdict=None ids=['anvil:web:3.6:BL-9']
         web:0956     anvil:web    round=final  it=None  backlog_item_present     is_filing=True verdict=None ids=['anvil:web:3.6:BL-10']
         web:0957     anvil:web    round=final  it=None  backlog_item_present     is_filing=True verdict=None ids=['anvil:web:3.6:BL-11']
    -> mobo-side stand-in (files_touched contains a BACKLOG.md path, MOBO-ONLY field): 28 records

0c. HIGH-class substitute — token 'HIGH' in notes/raw prose:
    web-0067           mobo:web          round=None   it=2     ruling_issued    is_filing=False verdict=None
    web-0074           mobo:web          round=None   it=3     ruling_issued    is_filing=False verdict=None
    web-0088           mobo:web          round=None   it=4     check_failed     is_filing=False verdict=None
    web-0174           mobo:web          round=None   it=9     plan_written     is_filing=False verdict=None
    ledger-web-0063    mobo:ledger-web   round=None   it=None  finding_logged   is_filing=False verdict=None
    total: 5 records, all mobo:web-paired

0d. OD/BL id-family census (harness.ids_for_detailed families):
    anvil  family=BL   references=  103
    anvil  family=OD   references=   72
    mobo   family=BL   references=  549
    mobo   family=OD   references=  952
    records referencing >=1 OD/BL id: 272 of 1650

==============================================================================
SECTION 1 — per-lane queue-depth timeline (PRIMARY: OD+BL, first-seen
            enqueue, R2 closure, paired lanes, carry-forward order)
==============================================================================

--- anvil:local  (n=633 records, 80 iteration segments + 1 pre-boundary segment) ---
    enqueued=12 closed=8 ruling_records=5 rulings_that_closed=5 opened_and_closed_same_event=8
    depth: min=0 max=4 final=4 first_positive_at_event_index=27
    events at depth 0: 27 / 633
    segments by entry depth: REAL zero-crossings=0  never-positive zeros=2  entry depth>0=79
    event-level real crossings (depth_before>0 -> depth_after==0): 0

     seg   round  iter   in  max  out  first_event      kind
       0    None  None    0    0    0  local:0581       never_positive  [pre-boundary]
       1     2.0     1    0    2    2  local:0039       never_positive
       2     2.1     1    2    2    2  local:0058       nonzero-entry
       3     2.1     2    2    2    2  local:0068       nonzero-entry
       4     2.1     3    2    2    2  local:0072       nonzero-entry
       5     2.1     4    2    2    2  local:0076       nonzero-entry
       6     2.1     5    2    2    2  local:0080       nonzero-entry
       7     2.2     1    2    2    2  local:0093       nonzero-entry
       8     2.2     2    2    2    2  local:0097       nonzero-entry
       9     2.2     3    2    2    2  local:0101       nonzero-entry
      10     2.2     4    2    2    2  local:0105       nonzero-entry
      11     2.2     1    2    2    2  local:0111       nonzero-entry
      12     2.2     2    2    2    2  local:0113       nonzero-entry
      13     2.2     3    2    2    2  local:0117       nonzero-entry
      14     2.2     4    2    2    2  local:0121       nonzero-entry
      15     3.1     1    2    2    2  local:0151       nonzero-entry
      16     3.1     2    2    2    2  local:0152       nonzero-entry
      17     3.1     1    2    2    2  local:0157       nonzero-entry
      18     3.1     2    2    2    2  local:0159       nonzero-entry
      19     3.1     3    2    2    2  local:0163       nonzero-entry
      20     3.1     4    2    2    2  local:0167       nonzero-entry
      21     3.2     1    2    2    2  local:0194       nonzero-entry
      22     3.2     2    2    2    2  local:0198       nonzero-entry
      23     3.2     3    2    2    2  local:0206       nonzero-entry
      24     3.2     4    2    2    2  local:0210       nonzero-entry
      25     3.2     5    2    2    2  local:0215       nonzero-entry
      26     3.2     6    2    2    2  local:0220       nonzero-entry
      27     3.2     7    2    2    2  local:0224       nonzero-entry
      28     3.2     8    2    2    2  local:0228       nonzero-entry
      29     3.2     9    2    2    2  local:0232       nonzero-entry
      30     3.2    10    2    2    2  local:0236       nonzero-entry
      31     3.2    11    2    2    2  local:0239       nonzero-entry
      32     3.2    12    2    2    2  local:0242       nonzero-entry
      33     3.2    13    2    2    2  local:0245       nonzero-entry
      34     3.2    14    2    2    2  local:0248       nonzero-entry
      35     3.2     1    2    2    2  local:0253       nonzero-entry
      36     3.2     2    2    2    2  local:0255       nonzero-entry
      37     3.2     3    2    2    2  local:0259       nonzero-entry
      38     3.2     4    2    2    2  local:0261       nonzero-entry
      39     3.2     5    2    2    2  local:0264       nonzero-entry
      40     3.2     6    2    2    2  local:0268       nonzero-entry
      41     3.2     7    2    2    2  local:0272       nonzero-entry
      42     3.2     8    2    2    2  local:0276       nonzero-entry
      43     3.2     9    2    2    2  local:0280       nonzero-entry
      44     3.2     1    2    2    2  local:0285       nonzero-entry
      45     3.2     2    2    2    2  local:0287       nonzero-entry
      46     3.2     3    2    2    2  local:0291       nonzero-entry
      47     3.2     4    2    2    2  local:0293       nonzero-entry
      48     3.2     5    2    2    2  local:0296       nonzero-entry
      49     3.2     6    2    2    2  local:0300       nonzero-entry
      50     3.2     7    2    2    2  local:0304       nonzero-entry
      51     3.2     8    2    2    2  local:0308       nonzero-entry
      52     3.2     9    2    2    2  local:0312       nonzero-entry
      53     3.2    10    2    2    2  local:0316       nonzero-entry
      54     3.2    11    2    2    2  local:0318       nonzero-entry
      55     3.2    12    2    2    2  local:0321       nonzero-entry
      56     3.2    13    2    2    2  local:0324       nonzero-entry
      57     3.2    14    2    2    2  local:0326       nonzero-entry
      58     3.3     1    2    2    2  local:0362       nonzero-entry
      59     3.4     1    2    2    2  local:0388       nonzero-entry
      60     3.5     1    2    2    2  local:0408       nonzero-entry
      61     3.5     2    2    2    2  local:0411       nonzero-entry
      62     3.5     3    2    2    2  local:0413       nonzero-entry
      63     3.5     1    2    2    2  local:0419       nonzero-entry
      64     3.5     2    2    2    2  local:0423       nonzero-entry
      65     3.5     3    2    2    2  local:0427       nonzero-entry
      66     3.6     1    2    2    2  local:0441       nonzero-entry
      67     3.6     2    2    2    2  local:0442       nonzero-entry
      68     3.6     3    2    2    2  local:0444       nonzero-entry
      69     3.6     4    2    2    2  local:0528       nonzero-entry
      70     3.6     5    2    2    2  local:0533       nonzero-entry
      71     3.6     6    2    2    2  local:0539       nonzero-entry
      72     3.6     7    2    2    2  local:0544       nonzero-entry
      73     3.6     1    2    2    2  local:0453       nonzero-entry
      74     3.6     2    2    2    2  local:0456       nonzero-entry
      75     3.6     3    2    2    2  local:0460       nonzero-entry
      76     3.6     4    2    2    2  local:0464       nonzero-entry
      77     3.6     5    2    2    2  local:0468       nonzero-entry
      78     3.6     6    2    2    2  local:0472       nonzero-entry
      79     3.6     7    2    2    2  local:0476       nonzero-entry
      80     3.6     8    2    4    4  local:0481       nonzero-entry

--- anvil:web  (n=401 records, 28 iteration segments + 1 pre-boundary segment) ---
    enqueued=49 closed=29 ruling_records=16 rulings_that_closed=16 opened_and_closed_same_event=29
    depth: min=0 max=20 final=20 first_positive_at_event_index=193
    events at depth 0: 193 / 401
    segments by entry depth: REAL zero-crossings=0  never-positive zeros=4  entry depth>0=25
    event-level real crossings (depth_before>0 -> depth_after==0): 0

     seg   round  iter   in  max  out  first_event      kind
       0    None  None    0    0    0  web:0634         never_positive  [pre-boundary]
       1       3     1    0    0    0  web:0720         never_positive
       2     3.1     1    0    0    0  web:0756         never_positive
       3     3.2     1    0    5    5  web:0782         never_positive
       4     3.2     2    5    6    6  web:0787         nonzero-entry
       5     3.2     3    6    8    8  web:0791         nonzero-entry
       6     3.2     4    8    9    9  web:0793         nonzero-entry
       7     3.2     5    9   10   10  web:0796         nonzero-entry
       8     3.2     6   10   10   10  web:0800         nonzero-entry
       9     3.2     7   10   11   11  web:0803         nonzero-entry
      10     3.2     8   11   12   12  web:0806         nonzero-entry
      11     3.2     9   12   13   13  web:0807         nonzero-entry
      12     3.2    10   13   15   15  web:0810         nonzero-entry
      13     3.2    11   15   16   16  web:0812         nonzero-entry
      14     3.2    12   16   17   17  web:0814         nonzero-entry
      15     3.2    13   17   17   17  web:0815         nonzero-entry
      16     3.6     1   17   17   17  web:0847         nonzero-entry
      17     3.6     2   17   17   17  web:0892         nonzero-entry
      18     3.6     3   17   17   17  web:0854         nonzero-entry
      19     3.6     4   17   17   17  web:0855         nonzero-entry
      20     3.6     5   17   17   17  web:0857         nonzero-entry
      21     3.6     6   17   17   17  web:0858         nonzero-entry
      22     3.6     7   17   17   17  web:0859         nonzero-entry
      23     3.6     8   17   17   17  web:0861         nonzero-entry
      24     3.6     9   17   17   17  web:0862         nonzero-entry
      25     3.6    10   17   17   17  web:0863         nonzero-entry
      26     3.6    11   17   20   20  web:0864         nonzero-entry
      27     3.6     2   20   20   20  web:0872         nonzero-entry
      28     3.6    11   20   20   20  web:0875         nonzero-entry

--- mobo:local  (n=372 records, 46 iteration segments + 1 pre-boundary segment) ---
    enqueued=45 closed=39 ruling_records=8 rulings_that_closed=8 opened_and_closed_same_event=26
    depth: min=0 max=10 final=6 first_positive_at_event_index=17
    events at depth 0: 43 / 372
    segments by entry depth: REAL zero-crossings=7  never-positive zeros=1  entry depth>0=39
    event-level real crossings (depth_before>0 -> depth_after==0): 2

     seg   round  iter   in  max  out  first_event      kind
       0    None  None    0    1    1  ledger-local-0001 never_positive  [pre-boundary]
       1    None     1    1    1    0  local-0008       nonzero-entry
       2    None     2    0    0    0  local-0013       real
       3    None     1    0    0    0  local-0015       real
       4    None     2    0    0    0  local-0017       real
       5    None     3    0    2    2  local-0018       real
       6    None     4    2    2    2  local-0024       nonzero-entry
       7    None     5    2    2    0  local-0028       nonzero-entry
       8    None     6    0    0    0  local-0034       real
       9    None     7    0    0    0  local-0038       real
      10    None     8    0   10   10  local-0044       real
      11    None     1   10   10   10  local-0056       nonzero-entry
      12    None     2   10   10   10  local-0065       nonzero-entry
      13    None     3   10   10    9  local-0070       nonzero-entry
      14    None     4    9    9    9  local-0079       nonzero-entry
      15    None     5    9   10   10  local-0084       nonzero-entry
      16    None     6   10   10   10  local-0091       nonzero-entry
      17    None     7   10   10    8  local-0096       nonzero-entry
      18    None     8    8    8    8  local-0102       nonzero-entry
      19    None     1    8    8    8  local-0113       nonzero-entry
      20    None     2    8    8    8  local-0122       nonzero-entry
      21    None     3    8    8    8  local-0127       nonzero-entry
      22    None     4    8    8    8  local-0136       nonzero-entry
      23    None     5    8    9    9  local-0141       nonzero-entry
      24    None     6    9    9    9  local-0150       nonzero-entry
      25    None     7    9    9    7  local-0155       nonzero-entry
      26    None     8    7    7    7  local-0162       nonzero-entry
      27    None     9    7    7    7  local-0167       nonzero-entry
      28    None    10    7    7    7  local-0174       nonzero-entry
      29    None    11    7    9    9  local-0179       nonzero-entry
      30    None    12    9    9    9  local-0186       nonzero-entry
      31    None    13    9    9    7  local-0191       nonzero-entry
      32    None    14    7    7    7  local-0198       nonzero-entry
      33    None    15    7    8    8  local-0203       nonzero-entry
      34    None    16    8    8    8  local-0212       nonzero-entry
      35    None    17    8    9    8  local-0217       nonzero-entry
      36    None    18    8    8    8  local-0225       nonzero-entry
      37    None    19    8    8    8  local-0232       nonzero-entry
      38    None    20    8    8    6  local-0237       nonzero-entry
      39    None    21    6    6    6  local-0246       nonzero-entry
      40    None    20    6    6    6  local-0248       nonzero-entry
      41    None    21    6    6    6  local-0250       nonzero-entry
      42    None    22    6    6    6  local-0253       nonzero-entry
      43    None    23    6    6    6  local-0260       nonzero-entry
      44    None    24    6    6    6  local-0268       nonzero-entry
      45    None    25    6    6    6  local-0275       nonzero-entry
      46    None    26    6    6    6  local-0282       nonzero-entry

--- mobo:web  (n=244 records, 23 iteration segments + 1 pre-boundary segment) ---
    enqueued=36 closed=26 ruling_records=20 rulings_that_closed=10 opened_and_closed_same_event=10
    depth: min=0 max=10 final=10 first_positive_at_event_index=16
    events at depth 0: 75 / 244
    segments by entry depth: REAL zero-crossings=1  never-positive zeros=1  entry depth>0=22
    event-level real crossings (depth_before>0 -> depth_after==0): 1

     seg   round  iter   in  max  out  first_event      kind
       0    None  None    0    1    1  web-0001         never_positive  [pre-boundary]
       1    None     1    1    1    0  web-0019         nonzero-entry
       2    None     2    0    8    6  web-0064         real
       3    None     3    6    6    3  web-0074         nonzero-entry
       4    None     4    3    3    3  web-0080         nonzero-entry
       5    None     3    3    5    5  web-0081         nonzero-entry
       6    None     4    5    5    5  web-0085         nonzero-entry
       7    None     5    5    5    5  web-0091         nonzero-entry
       8    None     4    5    3    1  web-0092         nonzero-entry
       9    None     5    1    1    1  web-0097         nonzero-entry
      10    None     6    1    1    1  web-0102         nonzero-entry
      11    None     1    1    2    2  web-0109         nonzero-entry
      12    None     2    2    4    4  web-0119         nonzero-entry
      13    None     3    4    5    5  web-0128         nonzero-entry
      14    None     4    5    5    5  web-0134         nonzero-entry
      15    None     3    5    7    7  web-0135         nonzero-entry
      16    None     4    7    7    7  web-0140         nonzero-entry
      17    None     5    7    7    7  web-0141         nonzero-entry
      18    None     4    7    7    4  web-0144         nonzero-entry
      19    None     5    4    4    4  web-0147         nonzero-entry
      20    None     6    4    6    6  web-0150         nonzero-entry
      21    None     7    6    6    4  web-0156         nonzero-entry
      22    None     8    4    9    9  web-0162         nonzero-entry
      23    None     9    9   10   10  web-0171         nonzero-entry

==============================================================================
SECTION 2 — REAL zero-crossings and their <=2-iteration refill probe
==============================================================================

--- anvil:local: 0 REAL zero-crossing(s) ---
    none

--- anvil:web: 0 REAL zero-crossing(s) ---
    none

--- mobo:local: 7 REAL zero-crossing(s) ---
    crossing seg#2 round=None iter=2 at local-0013 ts=2026-08-20T09:01:52Z
      consecutive segments entered at depth 0 from here: 4
      probe = next 2 iteration segment(s): [(None, 1, 'local-0015'), (None, 2, 'local-0017')]
      refill events (is_filing OR first-sighting of a BL id): 0   iterations_to_first_refill=None
      verdict values on those events: {}  (null verdict on 0/0)
      HIGH-prose among them: 0 []
    crossing seg#3 round=None iter=1 at local-0015 ts=2026-08-20T09:01:52Z
      consecutive segments entered at depth 0 from here: 3
      probe = next 2 iteration segment(s): [(None, 2, 'local-0017'), (None, 3, 'local-0018')]
      refill events (is_filing OR first-sighting of a BL id): 1   iterations_to_first_refill=2
      verdict values on those events: {'None': 1}  (null verdict on 1/1)
      HIGH-prose among them: 0 []
        +2 it  local-0021       uncertainty_opened phase=None       is_filing=True  bl_opened=['BL-16'] new_bl=['mobo:local:BL-16', 'mobo:local:BL-8'] verdict=None HIGHprose=False backlog_touch=True fc_backlog=False
    crossing seg#4 round=None iter=2 at local-0017 ts=2026-08-20T09:03:55Z
      consecutive segments entered at depth 0 from here: 2
      probe = next 2 iteration segment(s): [(None, 3, 'local-0018'), (None, 4, 'local-0024')]
      refill events (is_filing OR first-sighting of a BL id): 1   iterations_to_first_refill=1
      verdict values on those events: {'None': 1}  (null verdict on 1/1)
      HIGH-prose among them: 0 []
        +1 it  local-0021       uncertainty_opened phase=None       is_filing=True  bl_opened=['BL-16'] new_bl=['mobo:local:BL-16', 'mobo:local:BL-8'] verdict=None HIGHprose=False backlog_touch=True fc_backlog=False
    crossing seg#5 round=None iter=3 at local-0018 ts=2026-08-20T09:03:58Z
      consecutive segments entered at depth 0 from here: 1
      probe = next 2 iteration segment(s): [(None, 4, 'local-0024'), (None, 5, 'local-0028')]
      refill events (is_filing OR first-sighting of a BL id): 0   iterations_to_first_refill=None
      verdict values on those events: {}  (null verdict on 0/0)
      HIGH-prose among them: 0 []
    crossing seg#8 round=None iter=6 at local-0034 ts=2026-08-20T09:16:22Z
      consecutive segments entered at depth 0 from here: 3
      probe = next 2 iteration segment(s): [(None, 7, 'local-0038'), (None, 8, 'local-0044')]
      refill events (is_filing OR first-sighting of a BL id): 2   iterations_to_first_refill=2
      verdict values on those events: {'None': 2}  (null verdict on 2/2)
      HIGH-prose among them: 0 []
        +2 it  local-0047       operator_action    phase=None       is_filing=False bl_opened=[] new_bl=['mobo:local:BL-10', 'mobo:local:BL-11', 'mobo:local:BL-12', 'mobo:local:BL-3', 'mobo:local:BL-4', 'mobo:local:BL-5', 'mobo:local:BL-6', 'mobo:local:BL-7', 'mobo:local:BL-9'] verdict=None HIGHprose=False backlog_touch=False fc_backlog=False
        +2 it  ledger-local-0052 finding_logged     phase=None       is_filing=False bl_opened=[] new_bl=['mobo:local:BL-17'] verdict=None HIGHprose=False backlog_touch=False fc_backlog=False
    crossing seg#9 round=None iter=7 at local-0038 ts=2026-08-20T09:18:32Z
      consecutive segments entered at depth 0 from here: 2
      probe = next 2 iteration segment(s): [(None, 8, 'local-0044'), (None, 1, 'local-0056')]
      refill events (is_filing OR first-sighting of a BL id): 3   iterations_to_first_refill=1
      verdict values on those events: {'None': 3}  (null verdict on 3/3)
      HIGH-prose among them: 0 []
        +1 it  local-0047       operator_action    phase=None       is_filing=False bl_opened=[] new_bl=['mobo:local:BL-10', 'mobo:local:BL-11', 'mobo:local:BL-12', 'mobo:local:BL-3', 'mobo:local:BL-4', 'mobo:local:BL-5', 'mobo:local:BL-6', 'mobo:local:BL-7', 'mobo:local:BL-9'] verdict=None HIGHprose=False backlog_touch=False fc_backlog=False
        +1 it  ledger-local-0052 finding_logged     phase=None       is_filing=False bl_opened=[] new_bl=['mobo:local:BL-17'] verdict=None HIGHprose=False backlog_touch=False fc_backlog=False
        +2 it  local-0059       plan_written       phase=None       is_filing=True  bl_opened=['BL-17'] new_bl=[] verdict=None HIGHprose=False backlog_touch=True fc_backlog=False
    crossing seg#10 round=None iter=8 at local-0044 ts=2026-08-20T09:18:35Z
      consecutive segments entered at depth 0 from here: 1
      probe = next 2 iteration segment(s): [(None, 1, 'local-0056'), (None, 2, 'local-0065')]
      refill events (is_filing OR first-sighting of a BL id): 1   iterations_to_first_refill=1
      verdict values on those events: {'None': 1}  (null verdict on 1/1)
      HIGH-prose among them: 0 []
        +1 it  local-0059       plan_written       phase=None       is_filing=True  bl_opened=['BL-17'] new_bl=[] verdict=None HIGHprose=False backlog_touch=True fc_backlog=False

--- mobo:web: 1 REAL zero-crossing(s) ---
    crossing seg#2 round=None iter=2 at web-0064 ts=2026-08-20T10:34:00Z
      consecutive segments entered at depth 0 from here: 1
      probe = next 2 iteration segment(s): [(None, 3, 'web-0074'), (None, 4, 'web-0080')]
      refill events (is_filing OR first-sighting of a BL id): 1   iterations_to_first_refill=1
      verdict values on those events: {'None': 1}  (null verdict on 1/1)
      HIGH-prose among them: 0 []
        +1 it  web-0075         ruling_issued      phase=None       is_filing=False bl_opened=[] new_bl=['mobo:web:BL-9'] verdict=None HIGHprose=False backlog_touch=False fc_backlog=False

--- corpus roll-up over REAL zero-crossings (primary rules) ---
    total REAL zero-crossings: 8
    with >=1 refill event within 2 iterations: 6
    with NO refill event within 2 iterations : 2
        mobo:local round=None iter=2 local-0013  zero_persisted_segments=4
        mobo:local round=None iter=3 local-0018  zero_persisted_segments=1
    with the narrow filing marker (is_filing / bl_opened) inside 2 iterations: 4
    zeros that persisted >=2 consecutive segments at entry depth 0: 5
    ... of those, with NO refill event in the window: 1
    with >=1 HIGH-prose refill event within 2 iterations: 0
    with >=1 refill event carrying verdict=='HIGH'        : 0 (verdict never equals HIGH anywhere in the corpus)

    REAL zero-crossings OUTSIDE anvil:web round 3.2: 8
        mobo:local round=None iter=2 local-0013
        mobo:local round=None iter=1 local-0015
        mobo:local round=None iter=2 local-0017
        mobo:local round=None iter=3 local-0018
        mobo:local round=None iter=6 local-0034
        mobo:local round=None iter=7 local-0038
        mobo:local round=None iter=8 local-0044
        mobo:web round=None iter=2 web-0064
    REAL zero-crossings INSIDE anvil:web round 3.2 : 0

==============================================================================
SECTION 3 — anvil:web round 3.2 in full (the round the claim excepts)
==============================================================================
anvil:web round 3.2 iteration segments: 13
   round  iter   in  max  out  n_ev  first_event    enqueued_in_segment
     3.2     1    0    5    5     6  web:0782       ['anvil:web:3.2:BL-3', 'anvil:web:3.2:BL-4', 'anvil:web:3.2:OD-1', 'anvil:web:3.2:OD-2', 'anvil:web:3.2:OD-3']
     3.2     2    5    6    6     5  web:0787       ['anvil:web:None:BL-5']
     3.2     3    6    8    8     2  web:0791       ['anvil:web:3.2:BL-5', 'anvil:web:3.2:OD-4']
     3.2     4    8    9    9     3  web:0793       ['anvil:web:3.2:BL-6']
     3.2     5    9   10   10     5  web:0796       ['anvil:web:3.2:OD-5']
     3.2     6   10   10   10     3  web:0800       []
     3.2     7   10   11   11     5  web:0803       ['anvil:web:3.2:BL-7']
     3.2     8   11   12   12     1  web:0806       ['anvil:web:3.2:OD-6']
     3.2     9   12   13   13     3  web:0807       ['anvil:web:3.2:BL-8']
     3.2    10   13   15   15     3  web:0810       ['anvil:web:None:BL-8', 'anvil:web:3.2:OD-7']
     3.2    11   15   16   16     3  web:0812       ['anvil:web:3.2:BL-9']
     3.2    12   16   17   17     1  web:0814       ['anvil:web:3.2:OD-8']
     3.2    13   17   17   17    50  web:0815       []

distinct OD/BL scoped ids ever enqueued in anvil:web:3.2 = 15
  ['anvil:web:3.2:BL-3', 'anvil:web:3.2:BL-4', 'anvil:web:3.2:BL-5', 'anvil:web:3.2:BL-6', 'anvil:web:3.2:BL-7', 'anvil:web:3.2:BL-8', 'anvil:web:3.2:BL-9', 'anvil:web:3.2:OD-1', 'anvil:web:3.2:OD-2', 'anvil:web:3.2:OD-3', 'anvil:web:3.2:OD-4', 'anvil:web:3.2:OD-5', 'anvil:web:3.2:OD-6', 'anvil:web:3.2:OD-7', 'anvil:web:3.2:OD-8']
rulings that closed any anvil:web:3.2 id = 0 []

==============================================================================
SECTION 4 — per-round depth summary for BOTH anvil lanes
            (anvil ids restart per (lane, round): harness coverage §3c)
==============================================================================

--- anvil:local ---
    round  segs  ids_enqueued  ids_closed  max_depth  real_zx  neverpos
     None     1             0           0          0        0         1
      2.0     1             2           0          2        0         1
      2.1     5             8           8          2        0         0
      2.2     8             0           0          2        0         0
      3.1     6             0           0          2        0         0
      3.2    37             0           0          2        0         0
      3.3     1             0           0          2        0         0
      3.4     1             0           0          2        0         0
      3.5     6             0           0          2        0         0
      3.6    15             2           0          4        0         0
  ids still OPEN at lane end (unresolved): 4
    ['anvil:local:2.0:BL-3', 'anvil:local:2.0:BL-4', 'anvil:local:3.6:BL-1', 'anvil:local:3.6:BL-2']

--- anvil:web ---
    round  segs  ids_enqueued  ids_closed  max_depth  real_zx  neverpos
     None     1            29          29          0        0         1
        3     1             0           0          0        0         1
      3.1     1             0           0          0        0         1
      3.2    13            17           0         17        0         1
      3.6    13             3           0         20        0         0
  ids still OPEN at lane end (unresolved): 20
    ['anvil:web:3.2:BL-3', 'anvil:web:3.2:BL-4', 'anvil:web:3.2:BL-5', 'anvil:web:3.2:BL-6', 'anvil:web:3.2:BL-7', 'anvil:web:3.2:BL-8', 'anvil:web:3.2:BL-9', 'anvil:web:3.2:OD-1', 'anvil:web:3.2:OD-2', 'anvil:web:3.2:OD-3', 'anvil:web:3.2:OD-4', 'anvil:web:3.2:OD-5', 'anvil:web:3.2:OD-6', 'anvil:web:3.2:OD-7', 'anvil:web:3.2:OD-8', 'anvil:web:3.6:BL-1', 'anvil:web:3.6:BL-2', 'anvil:web:None:BL-10', 'anvil:web:None:BL-5', 'anvil:web:None:BL-8']

==============================================================================
SECTION 5 — sensitivity: does any variant produce a REAL zero-crossing?
==============================================================================

variant                                lane         maxdepth  segs  REALzx  neverpos0  evt_zx
V1 primary  OD+BL / first-seen / R2    anvil:local         4    81       0          2       0
V1 primary  OD+BL / first-seen / R2    anvil:web          20    29       0          4       0
V1 primary  OD+BL / first-seen / R2    mobo:local         10    47       7          1       2
V1 primary  OD+BL / first-seen / R2    mobo:web           10    24       1          1       1
V2 plan-lit  OD+BL / first-seen / R1   anvil:local         4    81       0          2       0
V2 plan-lit  OD+BL / first-seen / R1   anvil:web          20    29       0          4       0
V2 plan-lit  OD+BL / first-seen / R1   mobo:local         45    47       0          1       0
V2 plan-lit  OD+BL / first-seen / R1   mobo:web           36    24       0          1       0
V3 BL only   BL    / first-seen / R2   anvil:local         4    81       0          2       0
V3 BL only   BL    / first-seen / R2   anvil:web          12    29       0          4       0
V3 BL only   BL    / first-seen / R2   mobo:local         10    47       7          1       2
V3 BL only   BL    / first-seen / R2   mobo:web            7    24       7          1       4
V4 OD only   OD    / first-seen / R2   anvil:local         0    81       0         81       0
V4 OD only   OD    / first-seen / R2   anvil:web           8    29       0          4       0
V4 OD only   OD    / first-seen / R2   mobo:local          0    47       0         47       0
V4 OD only   OD    / first-seen / R2   mobo:web            6    24       0          3       0
V5 Q08-style OD+BL / bl_opened  / R2   anvil:local         1    81       0         81       0
V5 Q08-style OD+BL / bl_opened  / R2   anvil:web           7    29       0         27       0
V5 Q08-style OD+BL / bl_opened  / R2   mobo:local          2    47      30          1       7
V5 Q08-style OD+BL / bl_opened  / R2   mobo:web            3    24      13          3       5
V6 Q08-lit   OD+BL / bl_opened  / R1   anvil:local         1    81       0         81       0
V6 Q08-lit   OD+BL / bl_opened  / R1   anvil:web           7    29       0         27       0
V6 Q08-lit   OD+BL / bl_opened  / R1   mobo:local          9    47       0          1       0
V6 Q08-lit   OD+BL / bl_opened  / R1   mobo:web            8    24       0          3       0

REAL segment-entry zero-crossings found by ANY variant, listed:
    V1 primary  OD+BL / first-seen / R2 | mobo:local round=None iter=2 local-0013
    V1 primary  OD+BL / first-seen / R2 | mobo:local round=None iter=1 local-0015
    V1 primary  OD+BL / first-seen / R2 | mobo:local round=None iter=2 local-0017
    V1 primary  OD+BL / first-seen / R2 | mobo:local round=None iter=3 local-0018
    V1 primary  OD+BL / first-seen / R2 | mobo:local round=None iter=6 local-0034
    V1 primary  OD+BL / first-seen / R2 | mobo:local round=None iter=7 local-0038
    V1 primary  OD+BL / first-seen / R2 | mobo:local round=None iter=8 local-0044
    V1 primary  OD+BL / first-seen / R2 | mobo:web round=None iter=2 web-0064
    V3 BL only   BL    / first-seen / R2 | mobo:local round=None iter=2 local-0013
    V3 BL only   BL    / first-seen / R2 | mobo:local round=None iter=1 local-0015
    V3 BL only   BL    / first-seen / R2 | mobo:local round=None iter=2 local-0017
    V3 BL only   BL    / first-seen / R2 | mobo:local round=None iter=3 local-0018
    V3 BL only   BL    / first-seen / R2 | mobo:local round=None iter=6 local-0034
    V3 BL only   BL    / first-seen / R2 | mobo:local round=None iter=7 local-0038
    V3 BL only   BL    / first-seen / R2 | mobo:local round=None iter=8 local-0044
    V3 BL only   BL    / first-seen / R2 | mobo:web round=None iter=2 web-0064
    V3 BL only   BL    / first-seen / R2 | mobo:web round=None iter=4 web-0080
    V3 BL only   BL    / first-seen / R2 | mobo:web round=None iter=3 web-0081
    V3 BL only   BL    / first-seen / R2 | mobo:web round=None iter=5 web-0097
    V3 BL only   BL    / first-seen / R2 | mobo:web round=None iter=6 web-0102
    V3 BL only   BL    / first-seen / R2 | mobo:web round=None iter=1 web-0109
    V3 BL only   BL    / first-seen / R2 | mobo:web round=None iter=3 web-0128
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=2 local-0013
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=1 local-0015
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=2 local-0017
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=3 local-0018
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=6 local-0034
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=7 local-0038
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=8 local-0044
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=1 local-0056
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=4 local-0079
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=5 local-0084
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=8 local-0102
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=1 local-0113
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=2 local-0122
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=3 local-0127
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=4 local-0136
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=5 local-0141
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=8 local-0162
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=9 local-0167
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=10 local-0174
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=11 local-0179
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=14 local-0198
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=15 local-0203
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=21 local-0246
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=20 local-0248
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=21 local-0250
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=22 local-0253
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=23 local-0260
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=24 local-0268
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=25 local-0275
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local round=None iter=26 local-0282
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:web round=None iter=3 web-0074
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:web round=None iter=4 web-0080
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:web round=None iter=3 web-0081
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:web round=None iter=5 web-0097
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:web round=None iter=6 web-0102
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:web round=None iter=1 web-0109
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:web round=None iter=3 web-0128
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:web round=None iter=4 web-0134
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:web round=None iter=3 web-0135
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:web round=None iter=5 web-0147
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:web round=None iter=6 web-0150
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:web round=None iter=8 web-0162
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:web round=None iter=9 web-0171

EVENT-level real crossings (depth>0 -> depth==0 at a single record) by variant:
    V1 primary  OD+BL / first-seen / R2 | mobo:local: 2
        local-0011       round=None   it=None  closed=['mobo:local:BL-1', 'mobo:local:BL-13', 'mobo:local:BL-14', 'mobo:local:BL-15', 'mobo:local:BL-2', 'mobo:local:OD-1', 'mobo:local:OD-10', 'mobo:local:OD-11', 'mobo:local:OD-12', 'mobo:local:OD-13', 'mobo:local:OD-14', 'mobo:local:OD-2', 'mobo:local:OD-3', 'mobo:local:OD-4', 'mobo:local:OD-5', 'mobo:local:OD-6', 'mobo:local:OD-7', 'mobo:local:OD-8', 'mobo:local:OD-9'] depth 1->0
        local-0031       round=None   it=None  closed=['mobo:local:BL-16', 'mobo:local:BL-8', 'mobo:local:OD-15'] depth 2->0
    V1 primary  OD+BL / first-seen / R2 | mobo:web: 1
        web-0020         round=None   it=1     closed=['mobo:web:BL-14', 'mobo:web:OD-13', 'mobo:web:OD-5'] depth 1->0
    V3 BL only   BL    / first-seen / R2 | mobo:local: 2
        local-0011       round=None   it=None  closed=['mobo:local:BL-1', 'mobo:local:BL-13', 'mobo:local:BL-14', 'mobo:local:BL-15', 'mobo:local:BL-2'] depth 1->0
        local-0031       round=None   it=None  closed=['mobo:local:BL-16', 'mobo:local:BL-8'] depth 2->0
    V3 BL only   BL    / first-seen / R2 | mobo:web: 4
        web-0020         round=None   it=1     closed=['mobo:web:BL-14'] depth 1->0
        web-0075         round=None   it=None  closed=['mobo:web:BL-8', 'mobo:web:BL-9'] depth 1->0
        web-0092         round=None   it=4     closed=['mobo:web:BL-16'] depth 1->0
        web-0121         round=None   it=None  closed=['mobo:web:BL-17'] depth 1->0
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:local: 7
        local-0011       round=None   it=None  closed=['mobo:local:BL-15'] depth 1->0
        local-0031       round=None   it=None  closed=['mobo:local:BL-16'] depth 1->0
        local-0073       round=None   it=None  closed=['mobo:local:BL-17'] depth 1->0
        local-0099       round=None   it=None  closed=['mobo:local:BL-18'] depth 1->0
        local-0158       round=None   it=None  closed=['mobo:local:BL-19'] depth 1->0
        local-0194       round=None   it=None  closed=['mobo:local:BL-20', 'mobo:local:BL-21'] depth 2->0
        local-0240       round=None   it=None  closed=['mobo:local:BL-23'] depth 1->0
    V5 Q08-style OD+BL / bl_opened  / R2 | mobo:web: 5
        web-0067         round=None   it=2     closed=['mobo:web:BL-15'] depth 1->0
        web-0092         round=None   it=4     closed=['mobo:web:BL-16'] depth 1->0
        web-0121         round=None   it=None  closed=['mobo:web:BL-17'] depth 1->0
        web-0145         round=None   it=None  closed=['mobo:web:BL-18'] depth 1->0
        web-0157         round=None   it=None  closed=['mobo:web:BL-19'] depth 1->0

==============================================================================
SECTION 6 — how long each lane's queue sat at zero BEFORE it first went
            positive (the never-positive prefix), and the tail
==============================================================================

--- anvil:local ---
  never-positive segments (queue never yet non-empty): 2 of 81
    from (None, None) local:0581 through (2.0, 1) local:0039
  first event to make depth>0: local:0039 round=2.0 it=1 enqueued=['anvil:local:2.0:BL-3', 'anvil:local:2.0:BL-4']
  depth at last event of lane: 4 (local:0633)
  segments after the first positive depth: 79, of which entry-depth==0: 0

--- anvil:web ---
  never-positive segments (queue never yet non-empty): 4 of 29
    from (None, None) web:0634 through (3.2, 1) web:0782
  first event to make depth>0: web:0782 round=3.2 it=1 enqueued=['anvil:web:3.2:BL-3', 'anvil:web:3.2:BL-4']
  depth at last event of lane: 20 (web:1034)
  segments after the first positive depth: 25, of which entry-depth==0: 0

--- mobo:local ---
  never-positive segments (queue never yet non-empty): 1 of 47
    from (None, None) ledger-local-0001 through (None, None) ledger-local-0001
  first event to make depth>0: local-0002 round=None it=None enqueued=['mobo:local:BL-15']
  depth at last event of lane: 6 (runner-0007)
  segments after the first positive depth: 46, of which entry-depth==0: 7

--- mobo:web ---
  never-positive segments (queue never yet non-empty): 1 of 24
    from (None, None) web-0001 through (None, None) web-0001
  first event to make depth>0: web-0011 round=None it=None enqueued=['mobo:web:BL-14']
  depth at last event of lane: 10 (ledger-web-0067)
  segments after the first positive depth: 23, of which entry-depth==0: 1

==============================================================================
PROVENANCE
==============================================================================
provenance: in=1650 out=1650 dropped=0 (harness.load() — NO tier filter: Q21 needs the whole id lifecycle and the recorded tier is nearly id-blind (preflight-calibration.md); dropping tiers would delete queue transitions rather than noise)
provenance: in=1650 out=272 dropped=1378 (records referencing >=1 OD- or BL-family scoped id (the only records that can move the queue))
provenance: in=1650 out=21 dropped=1629 (ruling rule R1 (plan-literal: ruling_kind non-null))
provenance: in=1650 out=49 dropped=1601 (ruling rule R2 (primary substitute: R1 or event_class=='ruling_issued'; ruling_kind is null on ALL 616 mobo rows))
provenance: in=1650 out=22 dropped=1628 (filing rule F1 (intermediate is_filing == bl_opened non-empty) — the refill test's narrow filing marker)
provenance: in=1650 out=5 dropped=1645 (HIGH-class substitute: token 'HIGH' present in notes/raw (verdict never carries HIGH anywhere in the corpus))
provenance: in=1650 out=16 dropped=1634 (file_class == 'backlog' read literally (ANVIL-ONLY value; mobo file_class vocabulary has no such value))
provenance: in=1650 out=28 dropped=1622 (mobo-side backlog stand-in: files_touched contains a BACKLOG.md path (files_touched is mobo-only))
```

---

## 9. Provenance (`harness.dump_provenance()`)

```text
provenance: in=1650 out=1650 dropped=0 (harness.load() — NO tier filter: Q21 needs the whole id lifecycle and the recorded tier is nearly id-blind (preflight-calibration.md); dropping tiers would delete queue transitions rather than noise)
provenance: in=1650 out=272 dropped=1378 (records referencing >=1 OD- or BL-family scoped id (the only records that can move the queue))
provenance: in=1650 out=21 dropped=1629 (ruling rule R1 (plan-literal: ruling_kind non-null))
provenance: in=1650 out=49 dropped=1601 (ruling rule R2 (primary substitute: R1 or event_class=='ruling_issued'; ruling_kind is null on ALL 616 mobo rows))
provenance: in=1650 out=22 dropped=1628 (filing rule F1 (intermediate is_filing == bl_opened non-empty) — the refill test's narrow filing marker)
provenance: in=1650 out=5 dropped=1645 (HIGH-class substitute: token 'HIGH' present in notes/raw (verdict never carries HIGH anywhere in the corpus))
provenance: in=1650 out=16 dropped=1634 (file_class == 'backlog' read literally (ANVIL-ONLY value; mobo file_class vocabulary has no such value))
provenance: in=1650 out=28 dropped=1622 (mobo-side backlog stand-in: files_touched contains a BACKLOG.md path (files_touched is mobo-only))
```
