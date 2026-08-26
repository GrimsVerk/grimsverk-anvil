# Q18 — Iterations with queue depth zero AND a merged plan with unbuilt slices

**Query id:** Q18. **Hypotheses served:** H022 (sole).

Numbers and provenance only. No ruling is made here on H022's CONFIRMS/FALSIFIES
conditions; that is a different agent's job.

**Harness:** `postmortem/analysis/harness.py`, `HARNESS_VERSION =
1.0.1-frozen-20260826`. All 1650 records via `harness.load()`; all id reads via
`harness.ids_for()` / `ids_for_detailed()`; all timestamp parsing via
`harness.ts()` / `to_utc()`.

**Intermediate reused, not rebuilt:** `queries/cluster-queue-intermediate.json`
(ordering, `iteration_boundaries`, `scoped_ids`, `is_filing`/`is_ruling`/
`is_plan_merge`/`ruling_kind_present`, `filed_ids`, `pairing`, `caveats`).
Documented rule substitutions read from `Q08-uncertainty-counter.md` §1.

**Scripts:** `postmortem/analysis/queries/q18.py` ->
`postmortem/analysis/queries/q18-raw-output.txt`.

---

## 0. What was computed, and the choices the corpus forced

Both conjuncts of H022 are computed. The second conjunct — *a merged plan with
unbuilt slices* — is the whole difference between Q18 and Q08 and is **not**
dropped anywhere below.

### 0a. Conjunct 1 — queue depth. Four variants, because the plan's literal rule is not Q08's rule

The plan's read line says: *`ids_referenced` (OD/BL **first-seen** minus ids
closed by events with `ruling_kind` set)*. That is a different population from
the one Q08 counted (Q08 opened the queue from `bl_opened` **filings**, 22
records corpus-wide). Both are run, plus two more, so the ruler can see how far
the answer travels on this choice alone:

| variant | opens the queue with | closes with | rationale |
|---|---|---|---|
| **QA** plan-literal | every OD- or BL-family scoped key at its **first-seen** event in the paired-lane order | events with `ruling_kind` non-null (R1) — **21 records, anvil only** | exactly as the plan's read line is written |
| **QB** substituted | same first-seen population | `is_ruling` (R2 = `ruling_kind` non-null **or** `event_class=='ruling_issued'`) — 49 records | the documented substitution from Q08 §1b; `ruling_kind` is null on all 616 mobo rows so R1 can never decrement mobo |
| **QC** Q08 primary | `bl_opened` filings, F1 — 22 records | R2 | carried verbatim so Q18 and Q08 are directly comparable |
| **QD** anvil-shaped | first-seen **BL** keys only | any event that first-sees an **OD** key closes every BL key it co-references | on anvil an OD *is* the ruling on a BL; anvil round 3.2 contains **no** `ruling_issued` row and **no** non-null `ruling_kind` at all, so neither R1 nor R2 can ever fire there |

A ruling closes every currently-open scoped key its `harness.ids_for()` set
intersects, one close each. Depth is reported **before** the sample record
(`counter_before` in Q08's sense); `after` is also emitted and never differs at
any sample point in this query.

Sensitivity also reported: depth over **round-attributable ids only** (dropping
anvil `...:None:...` keys, which the harness module doc says are not
attributable to a round).

### 0b. Conjunct 2 — "merged plan with unbuilt slices"

**Plan identification.** Three rules, all mechanical, all stated:

| rule | repo | definition | landings | merged |
|---|---|---|---:|---:|
| **PM-M** | mobo | the intermediate's `is_plan_merge`: `event_class in {pr_merged, plan_written}` AND some `files_touched` path starts with `docs/plans/` (mobo `file_class` has no `plan` value, so the path test replaces the plan's literal `file_class` test) | 26 | 26 |
| **PM-A1** | anvil | `event_class=='pr_merged'` AND `event_subclass=='merge_commit'` AND `branch` matches `^docs/(oracle-)?plan-`. **`branch` is the only path-shaped field populated on anvil rows** — `files_touched` is null on all 1034, and anvil `file_class` classifies the evidence source, not paths (Q08 §1f) | 7 | 7 |
| **PM-A2** | anvil | ledger prose: `event_subclass=='run_event'` with a **non-null round**, whose `raw`+`notes` names `docs/plans/` or a `slug: <x>` / ``slug `<x>` `` marker. Round-null `ledger_commit` rows are excluded (they are commit subjects, not lane events — this drops the single false positive `web:1009`, "slug bait") | 3 | 3 |

PM-A2 is the route the plan's own Data-limits line points at: *"for round 3.2
the plan content survives only on a ledger branch."* The three PM-A2 landings
are exactly the anvil web round-3.2 plans, and their merge is confirmed
mechanically — either the landing row names a numbered merge (`web:0813`,
"Merge 11") or a later lane row with the same `pr_number` and round names a
merge (`web:0795`/PR #16 -> `web:0823`; `web:0804`/PR #20 -> `web:0805`).

I verified independently that the round-3.2 plan **files** do not survive in
git: `git log --all --diff-filter=A -- 'docs/plans/oracle/*'` on
`grimsverk-anvil` returns four plan additions, all authored 13:25–16:28Z on
2026-08-20 (round 3.6); `origin/run/web` was force-rebuilt off `main` at
13:00:38Z (`web:0844`), destroying round 3.2's tree. The ledger prose is
therefore the *only* surviving record of round-3.2 plan content, as the plan
states.

**Build identification.** Two rules, both computed rather than assumed:

- **BUILD-1** `phase == 'ORCHESTRATE'` -> **1 record corpus-wide**: `web:0816`.
- **BUILD-2** any `files_touched` path outside `docs/`, `.claude/`, `.github/`,
  `scripts/` and the root config files -> **0 records**. The full non-`docs/`
  path census is 24 distinct paths, every one a harness/template/CI/config
  file; there is no product-code path anywhere in the corpus. This is the
  mechanical form of "zero product code".

**Slice state.** For each sample point, in its plan scope (anvil: `(lane,
canonical round)` — the lane is force-rebuilt at each round start, evidenced by
the `rebuild and re-render` setup rows; mobo: lane-cumulative, `round` being
null on all 616 mobo rows):

| state | condition |
|---|---|
| **TRUE** | >=1 rule-matched merged plan landed at or before the sample point, and no build event since the last landing |
| **FALSE** (built) | a merged plan landed but a build event consumed it before the sample point |
| **FALSE** (none) | no plan landing and no unresolved plan candidate in scope |
| **UNKNOWN** | no rule-matched landing, but >=1 **unresolved plan candidate** in scope — a row in the intermediate's `caveats.plan_merge_unknown_anvil` (39 anvil `pr_merged`-or-`PLAN` rows) that neither PM-A1 nor PM-A2 could resolve. 32 of the 39 stay unresolved. |

No slice state is guessed. Section 6 of the raw output prints, per `(lane,
round)` scope, which landings determined it and how many unresolved candidates
forced UNKNOWN.

### 0c. Ordering and sample points

Ordering is the intermediate's documented carry-forward rule (sort key = most
recent non-null `timestamp_utc` at or before the record in file order within its
raw lane, then file-order index), with raw lanes folded into the four paired
lanes via the intermediate's `pairing` (`ledger-local`+`runner` -> `mobo:local`,
`ledger-web` -> `mobo:web`). Every mobo record carries a timestamp, so the mobo
fold is exact; anvil lanes are 1:1 and are not folded.

Sample points = **177 iteration boundaries** (mobo:local 46, mobo:web 23,
anvil:local 80, anvil:web 28) **+ the single ORCHESTRATE record `web:0816`**
(whose own `iteration` is null) = **178**.

---

## 1. Headline numbers

**Both conditions true, by queue variant, over all 178 sample points:**

| queue variant | depth==0 & slice TRUE | depth==0 & slice UNKNOWN | depth>0 & slice TRUE | depth==0 (any slice) |
|---|---:|---:|---:|---:|
| **QA** (plan-literal, first-seen minus `ruling_kind`) | **0** | 0 | 85 | 4 |
| **QB** (first-seen minus R2) | **0** | 0 | 85 | 12 |
| **QC** (Q08 primary, filings minus R2) | **62** | 37 | 23 | 152 |
| **QD** (anvil-shaped, BL minus OD) | **0** | 0 | 85 | 12 |

**anvil web round 3.2, iteration 13 — boundary record `web:0815`,
2026-08-20T10:19:00Z, phase STEWARD:**

| | depth before | depth after | round-attributable ids only |
|---|---:|---:|---:|
| QA | **17** | 17 | 15 |
| QB | **17** | 17 | 15 |
| QC | **0** | 0 | 0 |
| QD | **3** | 3 | 1 |

- slice state = **TRUE** (`plan_state = (3 merged plans, 2 unresolved
  candidates, built_since=False)`); the three merged plans are
  `anvil-convert-mvp` (`web:0795`, PR #16), `anvil-temperature` (`web:0804`,
  PR #20) and `anvil-convert-batch` (`web:0813`, "Merge 11").
- following iteration = **3.6 / it 1, phase ORACLE** (round 3.2 has no further
  boundary); next phase-bearing event of any kind = **ORCHESTRATE `web:0816`**.
- `web:0816` itself carries identical numbers (depth QA/QB 17, QC 0, QD 3;
  slice TRUE), since no OD/BL id and no plan landing sits between the two.

**Why QA/QB read 17 and not 0 at that point:** anvil web round 3.2 contains
**zero** rulings under either rule — `[]` for `is_ruling`, `[]` for
`ruling_kind` non-null — and **zero** F1 filings. All 15 round-3.2 OD/BL keys
(BL-3..BL-9, OD-1..OD-8) are first-seen by narration rows and never closed;
the other 2 open keys are round-null ledger-branch keys
(`anvil:web:None:BL-5` first seen `web:1005` 08:27:17Z,
`anvil:web:None:BL-8` first seen `web:1009` 09:47:42Z).

**Depth==0 sample points under the non-QC variants — all of them, with slice
state:** every one has slice **FALSE**. Under QA the four are
`anvil:local` 2.0/it1, `anvil:web` 3/it1, `anvil:web` 3.1/it1, `anvil:web`
3.2/it1 — all first iterations of a round, all phase ORACLE, next-iteration
phase ORACLE, ORACLE, ORACLE, STEWARD respectively. QB and QD add seven
`mobo:local` and (QB) one `mobo:web` early boundaries, again all slice FALSE.
Full listings in Section 3 of the raw output.

**Under QC (Q08's counter) the 62 both-true points and the phase that
followed them:**

| following-iteration phase | n of the 62 |
|---|---:|
| STEWARD | 22 |
| WAIT | 18 |
| ORACLE | 11 |
| PLAN | 6 |
| None (4 = last boundary in lane, incl. `web:0816`; 1 = `web:0855`, whose next boundary carries no phase) | 5 |

61 of the 62 are iteration boundaries and 1 is the ORCHESTRATE record
`web:0816`. `web:0815` (anvil web 3.2, iteration 13) is among them. Lane split
of the 62: mobo:local 22, mobo:web 10, anvil:local 11, anvil:web 19 (the last
figure includes both `web:0815` and `web:0816`).

**Slice state over all 178 sample points:** TRUE 85, FALSE 56,
**UNKNOWN 37**. Per lane: mobo:local {TRUE 35, FALSE 11}; mobo:web {TRUE 18,
FALSE 5}; anvil:local {FALSE 33, UNKNOWN 36, TRUE 11}; anvil:web {TRUE 21,
FALSE 7, UNKNOWN 1}. Under the no-per-round-reset sensitivity: TRUE 85,
FALSE 48, UNKNOWN 45.

**UNKNOWN slice states = 37**, in 4 distinct `(lane, round)` scopes:
`anvil:local` 3.2 (33 points, 5 unresolved `pr_merged` rows), `anvil:local` 3.5
(1), `anvil:local` 3.6 (2), `anvil:web` 3.6 (1). No mobo sample point is
UNKNOWN.

---

## 2. How each iteration's slice state was determined

Per the query's Data-limits line, this is stated per scope rather than per row
(every sample point inside a scope is determined by the same landings and the
same absence). Section 6 of the raw output is the machine-generated form.

| scope | sample pts | landings that determined it | unresolved candidates | states |
|---|---:|---|---:|---|
| mobo:local (round null) | 46 | 14 PM-M landings, `local-0059` .. `local-0188` | 0 | 35 TRUE / 11 FALSE |
| mobo:web (round null) | 23 | 12 PM-M landings, `web-0084` .. `web-0169` | 0 | 18 TRUE / 5 FALSE |
| anvil:local 2.0 / 2.1 / 2.2 / 3.1 / 3.3 / 3.4 | 1/5/8/6/1/1 | none | 0 | all FALSE (no landing, no candidate) |
| anvil:local 3.2 | 37 | none | 5 (`local:0214`, `local:0241`, `local:0263`, `local:0295`, `local:0320` — bare `pr_merged` rows, no branch, no plan prose) | 33 UNKNOWN / 4 FALSE |
| anvil:local 3.5 | 6 | none | 1 | 1 UNKNOWN / 5 FALSE |
| anvil:local 3.6 | 15 | `local:0530` (PM-A1, branch `docs/oracle-plan-od-1--run-local`) | 9 | 11 TRUE / 2 UNKNOWN / 2 FALSE |
| anvil:web 3 / 3.1 | 1 / 1 | none | 0 | FALSE |
| anvil:web 3.2 | 14 | `web:0795`, `web:0804`, `web:0813` (all PM-A2, ledger prose; merges confirmed via `web:0823`/PR #16, `web:0805`/PR #20, own "Merge 11") | 2 | 10 TRUE / 4 FALSE |
| anvil:web 3.6 | 13 | `web:0896`, `web:0906`, `web:0919`, `web:0929`, `web:0934`, `web:0939` (all PM-A1, branch rule) | 15 | 11 TRUE / 1 UNKNOWN / 1 FALSE |

The four FALSE points inside anvil:web 3.2 are iterations 1–4, which precede the
first plan landing (`web:0795`, 08:46:44Z); iterations 5 through 13 and the
ORCHESTRATE are the 10 TRUE points.

---

## 3. Full query code

Run as `python3 postmortem/analysis/queries/q18.py` from that directory.

```python
"""q18.py — Q18 / H022.

Iterations where queue depth == 0 AND at least one merged plan has unbuilt
slices, against the phase of the following iteration.

Frozen harness only (harness.py 1.0.1-frozen-20260826). ids read ONLY via
harness.ids_for(). Reuses the cluster intermediate
queries/cluster-queue-intermediate.json (ordering, iteration boundaries,
is_ruling, is_plan_merge, ruling_kind_present) — NOT rebuilt here.

Both conjuncts are computed. Conjunct 1 (queue depth) is run in FOUR variants
because the plan's literal rule ("first-seen OD/BL minus ids closed by events
with ruling_kind set") is not the same rule Q08 used; Q08's rule is carried as
variant QC so the two queries are comparable. Conjunct 2 (merged plan with
unbuilt slices) is run in TWO plan-identification rules x one build rule, with
an explicit UNKNOWN state for every scope where plan-ness is undeterminable.

No verdicts. Numbers and provenance only.
"""

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))  # postmortem/analysis
import harness  # noqa: E402

INTERMEDIATE = HERE / "cluster-queue-intermediate.json"
OUT = []


def p(*a):
    line = " ".join(str(x) for x in a)
    OUT.append(line)
    print(line)


# ---------------------------------------------------------------- load
rows = harness.load()
by_event_id = {r["event_id"]: r for r in rows}
by_index = {i: r for i, r in enumerate(rows)}
harness.provenance(rows, rows, "harness.load(); no tier filter — Q18 samples "
                              "every iteration boundary regardless of tier")

inter = json.loads(INTERMEDIATE.read_text(encoding="utf-8"))
assert inter["harness_version"] == harness.HARNESS_VERSION
assert inter["record_count"] == len(rows)
PAIRING = inter["pairing"]
LANES = inter["lanes"]

n_inter_events = sum(L["n_events"] for L in LANES.values())
harness.provenance(len(rows), n_inter_events,
                   "cluster-queue-intermediate.json reused verbatim: 7 raw "
                   "lanes, every record present")

# ---------------------------------------------------------- paired ordering
# Carry-forward ts within each RAW lane (the intermediate's documented ordering
# rule), then merge raw lanes into their paired lane by (carry-forward ts,
# file-order index). Only mobo actually merges; anvil lanes are 1:1 and every
# mobo record has a non-null timestamp, so the merge is exact there.
SENTINEL = "0000-00-00T00:00:00Z"


def carry_forward(events):
    out = []
    last = None
    for e in events:
        if e["ts"] is not None:
            last = e["ts"]
        out.append((last if last is not None else SENTINEL, e["i"], e))
    return out


paired = defaultdict(list)
for raw_lane, L in LANES.items():
    pl = PAIRING[raw_lane]
    paired[pl].extend(carry_forward(L["events"]))
for pl in paired:
    paired[pl].sort(key=lambda t: (t[0], t[1]))
    paired[pl] = [t[2] for t in paired[pl]]

PAIRED_LANES = ["mobo:local", "mobo:web", "anvil:local", "anvil:web"]
assert set(paired) == set(PAIRED_LANES)
harness.provenance(n_inter_events, sum(len(v) for v in paired.values()),
                   "raw lanes folded into 4 paired lanes via intermediate "
                   "'pairing' (ledger-local+runner->mobo:local, "
                   "ledger-web->mobo:web); no record dropped")

pos = {}          # (paired_lane, event_id) -> position in paired order
for pl, evs in paired.items():
    for k, e in enumerate(evs):
        pos[(pl, e["event_id"])] = k

# ------------------------------------------------------------- helpers
FAM_RE = re.compile(r"^([A-Za-z]+)-")


def family(scoped_key):
    bare = scoped_key.rsplit(":", 1)[-1]
    m = FAM_RE.match(bare)
    return m.group(1) if m else None


def odbl(scoped_ids):
    return [k for k in scoped_ids if family(k) in ("OD", "BL")]


def canon_round(e):
    return e["round_canon"]


def scope_key(pl, e):
    """Plan-state scope: anvil resets per round (the lane is force-rebuilt at
    each round start — 'rebuild and re-render' setup_step rows); mobo has
    round == null on all 616 records, so mobo is lane-cumulative."""
    if pl.startswith("mobo"):
        return (pl, None)
    return (pl, canon_round(e))


# ============================================================ CONJUNCT 1
# Queue depth variants. All four run over the same paired ordering.
#
#   QA  plan-literal : first-seen OD/BL scoped ids, minus ids referenced by a
#                      ruling with ruling_kind non-null (R1).
#   QB  substituted  : first-seen OD/BL, minus ids referenced by is_ruling (R2
#                      = ruling_kind non-null OR event_class=='ruling_issued';
#                      the documented substitution, ruling_kind being null on
#                      all 616 mobo rows).
#   QC  Q08 primary  : bl_opened filings (F1) minus R2 rulings — carried so
#                      Q18 and Q08 are directly comparable.
#   QD  anvil-shaped : first-seen BL ids only, closed by any event that
#                      first-sees an OD id and co-references that BL (on anvil
#                      an OD *is* the ruling on a BL; no ruling_issued row
#                      exists in anvil round 3.2 at all).

VARIANTS = ("QA", "QB", "QC", "QD")


def run_queue(pl, evs):
    """Return per-position dict: state BEFORE applying event k, for each variant."""
    open_sets = {v: set() for v in VARIANTS}
    seen = set()          # scoped ids already first-seen (any family)
    before = []           # before[k][variant] = frozenset
    for k, e in enumerate(evs):
        before.append({v: frozenset(open_sets[v]) for v in VARIANTS})
        ids = e["scoped_ids"]
        new = [i for i in ids if i not in seen]
        new_odbl = odbl(new)
        new_bl = [i for i in new if family(i) == "BL"]
        new_od = [i for i in new if family(i) == "OD"]

        # --- openings
        open_sets["QA"].update(new_odbl)
        open_sets["QB"].update(new_odbl)
        open_sets["QD"].update(new_bl)
        if e["is_filing"]:
            open_sets["QC"].update(e["filed_ids"])

        # --- closings (a ruling closes every open id it references)
        ref = set(ids)
        if e["ruling_kind_present"]:
            open_sets["QA"] -= ref
        if e["is_ruling"]:
            open_sets["QB"] -= ref
            open_sets["QC"] -= ref
        if new_od:
            open_sets["QD"] -= {i for i in ref if family(i) == "BL"}

        seen.update(ids)
    after = []
    for k in range(len(evs)):
        after.append(before[k + 1] if k + 1 < len(before) else
                     {v: frozenset(open_sets[v]) for v in VARIANTS})
    return before, after


QUEUE = {}
for pl in PAIRED_LANES:
    QUEUE[pl] = run_queue(pl, paired[pl])

# ============================================================ CONJUNCT 2
# Plan identification rules.
#
#  PM-M   (mobo, from the intermediate): is_plan_merge — event_class in
#         {pr_merged, plan_written} AND some files_touched path starts with
#         'docs/plans/'. 26 records. mobo file_class has no 'plan' value, so
#         the path test replaces the plan's literal file_class test.
#  PM-A1  (anvil, structural): event_class=='pr_merged' AND
#         event_subclass=='merge_commit' AND branch matches
#         ^docs/(oracle-)?plan- . 'branch' is the ONLY path-shaped field
#         populated on anvil rows (files_touched is null on all 1034).
#  PM-A2  (anvil, ledger prose): event_subclass=='run_event' with a non-null
#         round whose raw/notes names 'docs/plans/' or a 'slug: <x>' /
#         'slug `<x>`' marker. Round-null ledger_commit rows are excluded (they
#         are commit subjects, not lane events). The plan's own data-limits
#         line states round 3.2's plan content survives only on a ledger
#         branch, so this rule is the sanctioned route for that round.

BRANCH_PLAN_RE = re.compile(r"^docs/(oracle-)?plan-")
PATH_PLAN_RE = re.compile(r"docs/plans/")
SLUG_RE = re.compile(r"\bslug[`: ]+`?([A-Za-z0-9._-]+)")
MERGE_RE = re.compile(r"\bmerged?\b", re.I)
MERGE_N_RE = re.compile(r"\bmerge\s+\d+\b", re.I)


def rawtext(r):
    return ((r.get("raw") or "") + " " + (r.get("notes") or ""))


plan_landings = {}   # (paired_lane, event_id) -> dict
for pl in PAIRED_LANES:
    for e in paired[pl]:
        r = by_event_id[e["event_id"]]
        if r["repo"] == "mobo":
            if e["is_plan_merge"]:
                plan_landings[(pl, e["event_id"])] = dict(
                    rule="PM-M", slug=None, merged=True,
                    merge_evidence="is_plan_merge (event_class in "
                                   "{pr_merged,plan_written} + docs/plans/ path)")
            continue
        # anvil
        br = r.get("branch") or ""
        if r.get("event_class") == "pr_merged" and \
           r.get("event_subclass") == "merge_commit" and BRANCH_PLAN_RE.match(br):
            plan_landings[(pl, e["event_id"])] = dict(
                rule="PM-A1", slug=br, merged=True,
                merge_evidence=f"merge_commit row, branch {br}")
            continue
        txt = rawtext(r)
        if r.get("event_subclass") == "run_event" and r.get("round") is not None \
           and (PATH_PLAN_RE.search(txt) or SLUG_RE.search(txt)):
            m = SLUG_RE.search(txt)
            plan_landings[(pl, e["event_id"])] = dict(
                rule="PM-A2", slug=(m.group(1) if m else None), merged=None,
                merge_evidence=None)

# merge confirmation for PM-A2 landings
for (pl, eid), d in list(plan_landings.items()):
    if d["rule"] != "PM-A2":
        continue
    r = by_event_id[eid]
    txt = rawtext(r)
    if MERGE_N_RE.search(txt):
        d["merged"] = True
        d["merge_evidence"] = ("own row names a numbered merge: "
                               + MERGE_N_RE.search(txt).group(0))
        continue
    prn = r.get("pr_number")
    if prn is not None:
        k0 = pos[(pl, eid)]
        for e2 in paired[pl][k0 + 1:]:
            r2 = by_event_id[e2["event_id"]]
            if r2.get("pr_number") == prn and r2.get("round") == r.get("round") \
               and MERGE_RE.search(rawtext(r2)):
                d["merged"] = True
                d["merge_evidence"] = (f"later lane row {e2['event_id']} same "
                                       f"PR #{prn} names a merge")
                d["merge_event"] = e2["event_id"]
                break
    if d["merged"] is None:
        d["merged"] = False
        d["merge_evidence"] = "no merge row found for this landing"

# Build events.
#  BUILD-1: phase == 'ORCHESTRATE'.
#  BUILD-2: any files_touched path outside the docs/harness/config census
#           (i.e. product code). Computed, not assumed.
DOC_HARNESS_PREFIXES = ("docs/", ".claude/", ".github/", "scripts/")
ROOT_CONFIG = {".pr-request.json", ".copier-answers.yml", ".pre-commit-config.yaml",
               "AGENTS.md", "README.md", "pyproject.toml", "uv.lock"}
build1 = [r["event_id"] for r in rows if r.get("phase") == "ORCHESTRATE"]
build2 = []
for r in rows:
    for path in (r.get("files_touched") or []):
        if not path.startswith(DOC_HARNESS_PREFIXES) and path not in ROOT_CONFIG:
            build2.append((r["event_id"], path))
            break
BUILD_IDS = set(build1) | {e for e, _ in build2}

# Unresolved anvil plan candidates -> UNKNOWN scopes.
anvil_candidates = set(inter["caveats"]["plan_merge_unknown_anvil"])
unresolved = {}
for pl in PAIRED_LANES:
    if pl.startswith("mobo"):
        continue
    for e in paired[pl]:
        eid = e["event_id"]
        if eid in anvil_candidates and (pl, eid) not in plan_landings:
            unresolved[(pl, eid)] = by_event_id[eid]

# ------------------------------------------------- per-position plan state
def run_plan_state(pl, evs, reset_by_round=True):
    """state BEFORE event k: (n_merged_plans_open_unbuilt, n_unresolved,
    built_since_last_plan)."""
    scope_merged = defaultdict(int)
    scope_unresolved = defaultdict(int)
    scope_built_after = defaultdict(bool)
    before = []
    for k, e in enumerate(evs):
        sc = scope_key(pl, e) if reset_by_round else (pl, None)
        before.append((scope_merged[sc], scope_unresolved[sc],
                       scope_built_after[sc]))
        eid = e["event_id"]
        d = plan_landings.get((pl, eid))
        if d and d["merged"]:
            scope_merged[sc] += 1
            scope_built_after[sc] = False
        if (pl, eid) in unresolved:
            scope_unresolved[sc] += 1
        if eid in BUILD_IDS:
            scope_built_after[sc] = True
    return before


PLAN_STATE = {pl: run_plan_state(pl, paired[pl]) for pl in PAIRED_LANES}
PLAN_STATE_NORESET = {pl: run_plan_state(pl, paired[pl], reset_by_round=False)
                      for pl in PAIRED_LANES}


def slice_verdict(state):
    n_merged, n_unres, built = state
    if n_merged > 0 and not built:
        return "TRUE", "merged plan(s) landed in scope; no build event since"
    if n_merged > 0 and built:
        return "FALSE", "merged plan(s) landed but a build event consumed them"
    if n_unres > 0:
        return "UNKNOWN", "no rule-matched plan landing, but unresolved " \
                          "plan-candidate row(s) in scope"
    return "FALSE", "no plan landing and no unresolved candidate in scope"


# ------------------------------------------------------- sample points
samples = []   # dicts
for pl in PAIRED_LANES:
    bnds = []
    for raw_lane, L in LANES.items():
        if PAIRING[raw_lane] != pl:
            continue
        bnds.extend(L["iteration_boundaries"])
    bnds.sort(key=lambda b: pos[(pl, b["first_event_id"])])
    for bi, b in enumerate(bnds):
        eid = b["first_event_id"]
        k = pos[(pl, eid)]
        e = paired[pl][k]
        nxt = bnds[bi + 1] if bi + 1 < len(bnds) else None
        nxt_e = paired[pl][pos[(pl, nxt["first_event_id"])]] if nxt else None
        # next phase-bearing event of ANY kind after this boundary
        nxt_any = None
        for e2 in paired[pl][k + 1:]:
            if e2["phase"]:
                nxt_any = e2
                break
        samples.append(dict(
            paired_lane=pl, kind="boundary", event_id=eid, k=k,
            round=b["round_canon"], iteration=b["iteration"], ts=b["ts_first"],
            phase=e["phase"],
            next_iter=(f"{nxt['round_canon']}/it{nxt['iteration']}" if nxt else None),
            next_iter_phase=(nxt_e["phase"] if nxt_e else None),
            next_phase_any=(f"{nxt_any['phase']} ({nxt_any['event_id']})"
                            if nxt_any else None),
        ))

# the ORCHESTRATE record, sampled explicitly (iteration is null on it)
for eid in build1:
    r = by_event_id[eid]
    pl = PAIRING[f"{r['repo']}:{r['lane']}"]
    k = pos[(pl, eid)]
    e = paired[pl][k]
    nxt_any = None
    for e2 in paired[pl][k + 1:]:
        if e2["phase"]:
            nxt_any = e2
            break
    samples.append(dict(
        paired_lane=pl, kind="ORCHESTRATE", event_id=eid, k=k,
        round=e["round_canon"], iteration=e["iteration"], ts=e["ts"],
        phase=e["phase"], next_iter=None, next_iter_phase=None,
        next_phase_any=(f"{nxt_any['phase']} ({nxt_any['event_id']})"
                        if nxt_any else None)))

harness.provenance(sum(len(v) for v in paired.values()), len(samples),
                   "sample points = every iteration boundary in the "
                   "intermediate (177) + the single ORCHESTRATE record")

def _round_attributable(keys):
    """Drop anvil round-null keys (':None:'): harness module doc says an id on a
    ledger-branch commit is NOT attributable to a round."""
    return {k for k in keys if ":None:" not in k}


for s in samples:
    pl, k = s["paired_lane"], s["k"]
    for v in VARIANTS:
        s[f"depth_{v}"] = len(QUEUE[pl][0][k][v])
        s[f"depthafter_{v}"] = len(QUEUE[pl][1][k][v])
        s[f"depthRA_{v}"] = len(_round_attributable(QUEUE[pl][0][k][v]))
    s["plan_state"] = PLAN_STATE[pl][k]
    s["slice"], s["slice_reason"] = slice_verdict(PLAN_STATE[pl][k])
    s["plan_state_noreset"] = PLAN_STATE_NORESET[pl][k]
    s["slice_noreset"], _ = slice_verdict(PLAN_STATE_NORESET[pl][k])

# ==================================================================== OUTPUT
p("=" * 78)
p("Q18 — queue depth zero AND a merged plan with unbuilt slices (H022)")
p("harness", harness.HARNESS_VERSION, "| intermediate", INTERMEDIATE.name)
p("=" * 78)

p("\n--- SECTION 0. Rule populations ---")
p(f"queue variants: {VARIANTS}")
p(f"  QA plan-literal  first-seen OD/BL minus ruling_kind-non-null rulings "
  f"(R1: {sum(1 for r in rows if r.get('ruling_kind') is not None)} records, "
  f"anvil only)")
nR2 = sum(1 for L in LANES.values() for e in L["events"] if e["is_ruling"])
p(f"  QB substituted   first-seen OD/BL minus is_ruling (R2: {nR2} records)")
nF1 = sum(1 for L in LANES.values() for e in L["events"] if e["is_filing"])
p(f"  QC Q08 primary   bl_opened filings (F1: {nF1} records) minus R2")
p(f"  QD anvil-shaped  first-seen BL minus BLs co-referenced by an OD-first-"
  f"seeing event")
tot_odbl = set()
for pl in PAIRED_LANES:
    for e in paired[pl]:
        tot_odbl.update(odbl(e["scoped_ids"]))
p(f"distinct OD/BL scoped keys corpus-wide: {len(tot_odbl)}")
allkeys = set()
for pl in PAIRED_LANES:
    for e in paired[pl]:
        allkeys.update(e["scoped_ids"])
p(f"distinct scoped keys of any family: {len(allkeys)} "
  f"(cluster-firstseen-intermediate.json reports 549 — cross-check)")

p("\nplan-identification rules:")
byrule = Counter(d["rule"] for d in plan_landings.values())
for rule in ("PM-M", "PM-A1", "PM-A2"):
    n = byrule.get(rule, 0)
    nm = sum(1 for d in plan_landings.values() if d["rule"] == rule and d["merged"])
    p(f"  {rule}: {n} landing(s), {nm} confirmed merged")
p(f"  anvil is_plan_merge in the intermediate: "
  f"{sum(1 for L in LANES.values() for e in L['events'] if e['is_plan_merge'] and e['event_id'] in by_event_id and by_event_id[e['event_id']]['repo'] == 'anvil')}"
  f" (False on every anvil row by the intermediate's own rule)")
p(f"  unresolved anvil plan candidates (caveats.plan_merge_unknown_anvil not "
  f"matched by PM-A1/PM-A2): {len(unresolved)} of {len(anvil_candidates)}")

p("\nbuild-event rules:")
p(f"  BUILD-1 phase=='ORCHESTRATE': {len(build1)} record(s) -> {build1}")
p(f"  BUILD-2 files_touched path outside docs/.claude/.github/scripts/ + root "
  f"config: {len(build2)} record(s) -> {build2}")
p(f"  BUILD set used: {sorted(BUILD_IDS)}")

p("\n--- SECTION 1. Every plan landing found, with its merge evidence ---")
p(f"{'paired_lane':<12} {'event_id':<12} {'rule':<6} {'round':<6} {'ts':<21} "
  f"{'merged':<7} slug / evidence")
for pl in PAIRED_LANES:
    for e in paired[pl]:
        d = plan_landings.get((pl, e["event_id"]))
        if not d:
            continue
        p(f"{pl:<12} {e['event_id']:<12} {d['rule']:<6} "
          f"{str(e['round_canon']):<6} {str(e['ts']):<21} "
          f"{str(d['merged']):<7} {d.get('slug') or ''} | {d['merge_evidence']}")

p("\n--- SECTION 2. FULL FLAG TABLE (all 4 paired lanes) ---")
p("depth_* = queue depth BEFORE the sample record. slice = merged plan with "
  "unbuilt slices in scope.")
hdr = (f"{'repo:lane':<12} {'round':<6} {'it':<4} {'ts':<21} {'phase':<12} "
       f"{'QA':>4} {'QB':>4} {'QC':>4} {'QD':>4} {'slice':<8} "
       f"{'next_iter':<12} {'next_it_phase':<13} next_phase_any")
p(hdr)
p("-" * len(hdr))
for s in samples:
    itcol = str(s["iteration"]) if s["kind"] == "boundary" else "ORCH"
    p(f"{s['paired_lane']:<12} {str(s['round']):<6} {itcol:<4} "
      f"{str(s['ts']):<21} {str(s['phase']):<12} "
      f"{s['depth_QA']:>4} {s['depth_QB']:>4} {s['depth_QC']:>4} "
      f"{s['depth_QD']:>4} {s['slice']:<8} {str(s['next_iter']):<12} "
      f"{str(s['next_iter_phase']):<13} {s['next_phase_any']}")

p("\n--- SECTION 3. BOTH-CONDITIONS-TRUE sample points, per queue variant ---")
for v in VARIANTS:
    hits = [s for s in samples if s[f"depth_{v}"] == 0 and s["slice"] == "TRUE"]
    p(f"\n[{v}] depth==0 AND slice==TRUE : {len(hits)} sample point(s)")
    for s in hits:
        p(f"    {s['paired_lane']} round {s['round']} it "
          f"{s['iteration'] if s['kind'] == 'boundary' else 'ORCHESTRATE'} "
          f"{s['event_id']} {s['ts']} phase={s['phase']} "
          f"-> next iter {s['next_iter']} phase={s['next_iter_phase']} "
          f"| next phase-bearing event: {s['next_phase_any']}")
        p(f"        slice reason: {s['slice_reason']}")
    unk = [s for s in samples if s[f"depth_{v}"] == 0 and s["slice"] == "UNKNOWN"]
    p(f"    depth==0 AND slice==UNKNOWN: {len(unk)} sample point(s)")
    nz = [s for s in samples if s[f"depth_{v}"] > 0 and s["slice"] == "TRUE"]
    p(f"    depth>0  AND slice==TRUE   : {len(nz)} sample point(s)")
    if v != "QC":
        z = [s for s in samples if s[f"depth_{v}"] == 0]
        p(f"    every depth==0 sample point under {v} ({len(z)}), with its "
          f"slice state:")
        for s in z:
            p(f"        {s['paired_lane']} r{s['round']} it"
              f"{s['iteration'] if s['kind'] == 'boundary' else 'ORCH'} "
              f"{s['event_id']} {s['ts']} phase={s['phase']} "
              f"slice={s['slice']} next_iter={s['next_iter']} "
              f"next_it_phase={s['next_iter_phase']}")

p("\n--- SECTION 4. Marginals ---")
p(f"{'variant':<8} {'depth==0':>9} {'depth>0':>9} {'depth==0 (round-attributable ids only)':>40}")
for v in VARIANTS:
    z = sum(1 for s in samples if s[f"depth_{v}"] == 0)
    zr = sum(1 for s in samples if s[f"depthRA_{v}"] == 0)
    p(f"{v:<8} {z:>9} {len(samples) - z:>9} {zr:>40}")
p("\nboth-conditions-true counts, summary:")
p(f"{'variant':<8} {'depth0 & slice TRUE':>20} {'depth0 & UNKNOWN':>18} "
  f"{'depth>0 & slice TRUE':>21}")
for v in VARIANTS:
    a = sum(1 for s in samples if s[f"depth_{v}"] == 0 and s["slice"] == "TRUE")
    b = sum(1 for s in samples if s[f"depth_{v}"] == 0 and s["slice"] == "UNKNOWN")
    c = sum(1 for s in samples if s[f"depth_{v}"] > 0 and s["slice"] == "TRUE")
    p(f"{v:<8} {a:>20} {b:>18} {c:>21}")
p("\ndepth==0 sample points per lane, per variant:")
for v in VARIANTS:
    c = Counter(s["paired_lane"] for s in samples if s[f"depth_{v}"] == 0)
    p(f"  {v}: {dict(c)}")
p("")
sl = Counter(s["slice"] for s in samples)
p(f"slice state over all {len(samples)} sample points: {dict(sl)}")
p(f"UNKNOWN slice states: {sl['UNKNOWN']}")
sl2 = Counter(s["slice_noreset"] for s in samples)
p(f"slice state, no per-round reset (sensitivity): {dict(sl2)}")

p("\nper-lane slice-state breakdown:")
for pl in PAIRED_LANES:
    c = Counter(s["slice"] for s in samples if s["paired_lane"] == pl)
    p(f"  {pl:<12} {dict(c)}")

p("\nper-(lane,round) UNKNOWN scopes:")
unk_scope = Counter()
for s in samples:
    if s["slice"] == "UNKNOWN":
        unk_scope[(s["paired_lane"], s["round"])] += 1
for k, n in sorted(unk_scope.items()):
    p(f"  {k}: {n} sample point(s)")
p(f"  distinct (lane, round) scopes with UNKNOWN slice state: {len(unk_scope)}")

p("\n--- SECTION 5. The anvil web 3.2 iteration-13 record, in detail ---")
tgt = [s for s in samples if s["event_id"] in ("web:0815", "web:0816")]
for s in tgt:
    p(f"\n{s['event_id']} ({s['kind']}) round {s['round']} it {s['iteration']} "
      f"{s['ts']} phase={s['phase']}")
    for v in VARIANTS:
        p(f"    depth_{v} before={s[f'depth_{v}']} after={s[f'depthafter_{v}']} "
          f"round-attributable-only={s[f'depthRA_{v}']}")
    st = QUEUE[s['paired_lane']][0][s['k']]
    for v in VARIANTS:
        p(f"    open_{v} before = {sorted(st[v])}")
    p(f"    plan_state (n_merged, n_unresolved, built_since) = {s['plan_state']}")
    p(f"    slice = {s['slice']} — {s['slice_reason']}")
    p(f"    next iteration = {s['next_iter']} phase={s['next_iter_phase']}")
    p(f"    next phase-bearing event = {s['next_phase_any']}")

p("\nDIAGNOSTIC — round-null ('...:None:...') keys open at web:0815, and where "
  "they were first seen (harness: such ids are NOT attributable to a round):")
k815 = pos[("anvil:web", "web:0815")]
for key in sorted(QUEUE["anvil:web"][0][k815]["QA"]):
    if ":None:" not in key:
        continue
    for e in paired["anvil:web"][:k815]:
        if key in e["scoped_ids"]:
            p(f"    {key} first seen at {e['event_id']} ts={e['ts']} "
              f"round={e['round']} class={e['event_class']}/{e['event_subclass']}")
            break

p("\nDIAGNOSTIC — anvil:web round 3.2, every event carrying an OD/BL id "
  "(shows why QD leaves ids open: the OD-introducing rows do not always "
  "co-reference the BL they rule on):")
for e in paired["anvil:web"]:
    if e["round_canon"] != "3.2":
        continue
    ob = odbl(e["scoped_ids"])
    if ob:
        p(f"    {e['event_id']} it={e['iteration']} phase={e['phase']} "
          f"ids={[k.rsplit(':', 1)[-1] for k in ob]}")

p("\nanvil:web round 3.2 — rulings present? "
  f"{[e['event_id'] for e in paired['anvil:web'] if e['round_canon'] == '3.2' and e['is_ruling']]}")
p("anvil:web round 3.2 — ruling_kind non-null? "
  f"{[e['event_id'] for e in paired['anvil:web'] if e['round_canon'] == '3.2' and e['ruling_kind_present']]}")
p("anvil:web round 3.2 — filings (F1)? "
  f"{[e['event_id'] for e in paired['anvil:web'] if e['round_canon'] == '3.2' and e['is_filing']]}")

p("\n--- SECTION 6. Per-sample slice-state determination provenance ---")
p("how each sample point's slice state was determined (grouped by scope):")
seen_scope = {}
for s in samples:
    sc = (s["paired_lane"], s["round"])
    if sc in seen_scope:
        continue
    seen_scope[sc] = True
for sc in seen_scope:
    pts = [s for s in samples if (s["paired_lane"], s["round"]) == sc]
    states = Counter((s["slice"], s["slice_reason"]) for s in pts)
    lands = [e["event_id"] for e in paired[sc[0]]
             if (sc[0], e["event_id"]) in plan_landings
             and (e["round_canon"] == sc[1] or sc[0].startswith("mobo"))]
    unres = [eid for (pl2, eid) in unresolved if pl2 == sc[0]
             and by_event_id[eid].get("round") in (sc[1], "final" if sc[1] == "3.6" else sc[1])]
    p(f"  {sc}: {len(pts)} sample point(s); landings in scope={lands or 'none'}; "
      f"unresolved candidates={len(unres)}")
    for (st, why), n in states.items():
        p(f"      {n} x {st}: {why}")

p("\n--- PROVENANCE ---")
p(harness.dump_provenance())

(HERE / "q18-raw-output.txt").write_text("\n".join(OUT) + "\n", encoding="utf-8")
```

---

## 4. Raw output, verbatim

```text
==============================================================================
Q18 — queue depth zero AND a merged plan with unbuilt slices (H022)
harness 1.0.1-frozen-20260826 | intermediate cluster-queue-intermediate.json
==============================================================================

--- SECTION 0. Rule populations ---
queue variants: ('QA', 'QB', 'QC', 'QD')
  QA plan-literal  first-seen OD/BL minus ruling_kind-non-null rulings (R1: 21 records, anvil only)
  QB substituted   first-seen OD/BL minus is_ruling (R2: 49 records)
  QC Q08 primary   bl_opened filings (F1: 22 records) minus R2
  QD anvil-shaped  first-seen BL minus BLs co-referenced by an OD-first-seeing event
distinct OD/BL scoped keys corpus-wide: 142
distinct scoped keys of any family: 549 (cluster-firstseen-intermediate.json reports 549 — cross-check)

plan-identification rules:
  PM-M: 26 landing(s), 26 confirmed merged
  PM-A1: 7 landing(s), 7 confirmed merged
  PM-A2: 3 landing(s), 3 confirmed merged
  anvil is_plan_merge in the intermediate: 0 (False on every anvil row by the intermediate's own rule)
  unresolved anvil plan candidates (caveats.plan_merge_unknown_anvil not matched by PM-A1/PM-A2): 32 of 39

build-event rules:
  BUILD-1 phase=='ORCHESTRATE': 1 record(s) -> ['web:0816']
  BUILD-2 files_touched path outside docs/.claude/.github/scripts/ + root config: 0 record(s) -> []
  BUILD set used: ['web:0816']

--- SECTION 1. Every plan landing found, with its merge evidence ---
paired_lane  event_id     rule   round  ts                    merged  slug / evidence
mobo:local   local-0059   PM-M   None   2026-08-20T10:36:59Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:local   local-0067   PM-M   None   2026-08-20T10:39:35Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:local   local-0087   PM-M   None   2026-08-20T10:58:38Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:local   local-0093   PM-M   None   2026-08-20T11:01:39Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:local   local-0116   PM-M   None   2026-08-20T11:35:23Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:local   local-0124   PM-M   None   2026-08-20T11:38:50Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:local   local-0130   PM-M   None   2026-08-20T11:50:11Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:local   local-0138   PM-M   None   2026-08-20T11:52:22Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:local   local-0144   PM-M   None   2026-08-20T12:04:00Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:local   local-0152   PM-M   None   2026-08-20T12:07:03Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:local   local-0170   PM-M   None   2026-08-20T12:20:26Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:local   local-0176   PM-M   None   2026-08-20T12:22:44Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:local   local-0182   PM-M   None   2026-08-20T12:39:38Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:local   local-0188   PM-M   None   2026-08-20T12:42:20Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:web     web-0084     PM-M   None   2026-08-20T10:54:38Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:web     web-0093     PM-M   None   2026-08-20T10:58:40Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:web     web-0111     PM-M   None   2026-08-20T11:34:36Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:web     web-0117     PM-M   None   2026-08-20T11:37:35Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:web     web-0129     PM-M   None   2026-08-20T12:57:02Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:web     web-0136     PM-M   None   2026-08-20T13:00:07Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:web     web-0138     PM-M   None   2026-08-20T13:11:13Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:web     web-0143     PM-M   None   2026-08-20T13:13:21Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:web     web-0151     PM-M   None   2026-08-20T13:33:27Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:web     web-0154     PM-M   None   2026-08-20T13:36:30Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:web     web-0166     PM-M   None   2026-08-20T15:31:33Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
mobo:web     web-0169     PM-M   None   2026-08-20T15:34:23Z  True     | is_plan_merge (event_class in {pr_merged,plan_written} + docs/plans/ path)
anvil:local  local:0530   PM-A1  3.6    2026-08-20T13:20:47Z  True    docs/oracle-plan-od-1--run-local | merge_commit row, branch docs/oracle-plan-od-1--run-local
anvil:web    web:0795     PM-A2  3.2    2026-08-20T08:46:44Z  True    anvil-convert-mvp | later lane row web:0823 same PR #16 names a merge
anvil:web    web:0804     PM-A2  3.2    2026-08-20T09:21:19Z  True    anvil-temperature | later lane row web:0805 same PR #20 names a merge
anvil:web    web:0813     PM-A2  3.2    2026-08-20T10:06:39Z  True    anvil-convert-batch | own row names a numbered merge: Merge 11
anvil:web    web:0896     PM-A1  3.6    2026-08-20T13:30:33Z  True    docs/oracle-plan-od-1--run-web | merge_commit row, branch docs/oracle-plan-od-1--run-web
anvil:web    web:0906     PM-A1  3.6    2026-08-20T13:46:59Z  True    docs/plan-20260820134009--run-web | merge_commit row, branch docs/plan-20260820134009--run-web
anvil:web    web:0919     PM-A1  3.6    2026-08-20T15:53:00Z  True    docs/oracle-plan-od-5--run-web | merge_commit row, branch docs/oracle-plan-od-5--run-web
anvil:web    web:0929     PM-A1  3.6    2026-08-20T16:18:26Z  True    docs/oracle-plan-od-8--run-web | merge_commit row, branch docs/oracle-plan-od-8--run-web
anvil:web    web:0934     PM-A1  3.6    2026-08-20T16:32:19Z  True    docs/plan-20260820162018--run-web | merge_commit row, branch docs/plan-20260820162018--run-web
anvil:web    web:0939     PM-A1  3.6    2026-08-20T16:41:35Z  True    docs/plan-20260820163359--run-web | merge_commit row, branch docs/plan-20260820163359--run-web

--- SECTION 2. FULL FLAG TABLE (all 4 paired lanes) ---
depth_* = queue depth BEFORE the sample record. slice = merged plan with unbuilt slices in scope.
repo:lane    round  it   ts                    phase          QA   QB   QC   QD slice    next_iter    next_it_phase next_phase_any
----------------------------------------------------------------------------------------------------------------------------------
mobo:local   None   1    2026-08-20T08:55:41Z  ORACLE          1    1    1    1 FALSE    None/it2     WAIT          ORACLE (local-0009)
mobo:local   None   2    2026-08-20T09:01:52Z  WAIT           19    0    0    0 FALSE    None/it1     ORACLE        WAIT (local-0014)
mobo:local   None   1    2026-08-20T09:01:52Z  ORACLE         19    0    0    0 FALSE    None/it2     WAIT          WAIT (local-0017)
mobo:local   None   2    2026-08-20T09:03:55Z  WAIT           19    0    0    0 FALSE    None/it3     STEWARD       STEWARD (local-0018)
mobo:local   None   3    2026-08-20T09:03:58Z  STEWARD        19    0    0    0 FALSE    None/it4     WAIT          STEWARD (local-0019)
mobo:local   None   4    2026-08-20T09:07:47Z  WAIT           21    2    1    2 FALSE    None/it5     ORACLE        WAIT (local-0025)
mobo:local   None   5    2026-08-20T09:09:23Z  ORACLE         21    2    1    2 FALSE    None/it6     WAIT          ORACLE (local-0029)
mobo:local   None   6    2026-08-20T09:16:22Z  WAIT           22    0    0    0 FALSE    None/it7     STEWARD       WAIT (local-0035)
mobo:local   None   7    2026-08-20T09:18:32Z  STEWARD        22    0    0    0 FALSE    None/it8     STEWARD       STEWARD (local-0039)
mobo:local   None   8    2026-08-20T09:18:35Z  STEWARD        22    0    0    0 FALSE    None/it1     STEWARD       STEWARD (local-0045)
mobo:local   None   1    2026-08-20T10:29:28Z  STEWARD        32   10    0   10 FALSE    None/it2     WAIT          STEWARD (local-0057)
mobo:local   None   2    2026-08-20T10:37:31Z  WAIT           32   10    1   10 TRUE     None/it3     ORACLE        WAIT (local-0066)
mobo:local   None   3    2026-08-20T10:40:07Z  ORACLE         32   10    1   10 TRUE     None/it4     WAIT          ORACLE (local-0071)
mobo:local   None   4    2026-08-20T10:45:28Z  WAIT           33    9    0    9 TRUE     None/it5     STEWARD       WAIT (local-0080)
mobo:local   None   5    2026-08-20T10:48:05Z  STEWARD        33    9    0    9 TRUE     None/it6     WAIT          STEWARD (local-0085)
mobo:local   None   6    2026-08-20T10:59:01Z  WAIT           34   10    1   10 TRUE     None/it7     ORACLE        WAIT (local-0092)
mobo:local   None   7    2026-08-20T11:02:10Z  ORACLE         34   10    1   10 TRUE     None/it8     WAIT          ORACLE (local-0097)
mobo:local   None   8    2026-08-20T11:07:05Z  WAIT           35    8    0    8 TRUE     None/it1     STEWARD       WAIT (local-0103)
mobo:local   None   1    2026-08-20T11:25:53Z  STEWARD        35    8    0    8 TRUE     None/it2     WAIT          STEWARD (local-0114)
mobo:local   None   2    2026-08-20T11:36:08Z  WAIT           35    8    0    8 TRUE     None/it3     STEWARD       WAIT (local-0123)
mobo:local   None   3    2026-08-20T11:39:15Z  STEWARD        35    8    0    8 TRUE     None/it4     WAIT          STEWARD (local-0128)
mobo:local   None   4    2026-08-20T11:50:32Z  WAIT           35    8    0    8 TRUE     None/it5     STEWARD       WAIT (local-0137)
mobo:local   None   5    2026-08-20T11:53:09Z  STEWARD        35    8    0    8 TRUE     None/it6     WAIT          STEWARD (local-0142)
mobo:local   None   6    2026-08-20T12:04:22Z  WAIT           36    9    1    9 TRUE     None/it7     ORACLE        WAIT (local-0151)
mobo:local   None   7    2026-08-20T12:07:30Z  ORACLE         36    9    1    9 TRUE     None/it8     WAIT          ORACLE (local-0156)
mobo:local   None   8    2026-08-20T12:10:09Z  WAIT           37    7    0    7 TRUE     None/it9     STEWARD       WAIT (local-0163)
mobo:local   None   9    2026-08-20T12:11:44Z  STEWARD        37    7    0    7 TRUE     None/it10    WAIT          STEWARD (local-0168)
mobo:local   None   10   2026-08-20T12:20:49Z  WAIT           37    7    0    7 TRUE     None/it11    STEWARD       WAIT (local-0175)
mobo:local   None   11   2026-08-20T12:23:26Z  STEWARD        37    7    0    7 TRUE     None/it12    WAIT          STEWARD (local-0180)
mobo:local   None   12   2026-08-20T12:40:11Z  WAIT           39    9    2    9 TRUE     None/it13    ORACLE        WAIT (local-0187)
mobo:local   None   13   2026-08-20T12:42:49Z  ORACLE         39    9    2    9 TRUE     None/it14    WAIT          ORACLE (local-0192)
mobo:local   None   14   2026-08-20T12:48:34Z  WAIT           41    7    0    7 TRUE     None/it15    STEWARD       WAIT (local-0199)
mobo:local   None   15   2026-08-20T12:50:10Z  STEWARD        41    7    0    7 TRUE     None/it16    WAIT          STEWARD (local-0204)
mobo:local   None   16   2026-08-20T12:53:29Z  WAIT           42    8    1    8 TRUE     None/it17    ORACLE        WAIT (local-0213)
mobo:local   None   17   2026-08-20T12:55:35Z  ORACLE         42    8    1    8 TRUE     None/it18    WAIT          ORACLE (local-0218)
mobo:local   None   18   2026-08-20T13:01:07Z  WAIT           44    8    1    8 TRUE     None/it19    WAIT          WAIT (local-0226)
mobo:local   None   19   2026-08-20T13:03:14Z  WAIT           44    8    1    8 TRUE     None/it20    ORACLE        WAIT (local-0233)
mobo:local   None   20   2026-08-20T13:05:52Z  ORACLE         44    8    1    8 TRUE     None/it21    WAIT          ORACLE (local-0238)
mobo:local   None   21   2026-08-20T13:17:07Z  WAIT           45    6    0    6 TRUE     None/it20    ORACLE        WAIT (local-0247)
mobo:local   None   20   2026-08-20T13:17:07Z  ORACLE         45    6    0    6 TRUE     None/it21    WAIT          WAIT (local-0250)
mobo:local   None   21   2026-08-20T13:19:11Z  WAIT           45    6    0    6 TRUE     None/it22    WAIT          WAIT (local-0251)
mobo:local   None   22   2026-08-20T13:19:14Z  WAIT           45    6    0    6 TRUE     None/it23    WAIT          WAIT (local-0254)
mobo:local   None   23   2026-08-20T13:26:33Z  WAIT           45    6    0    6 TRUE     None/it24    WAIT          WAIT (local-0261)
mobo:local   None   24   2026-08-20T13:34:59Z  WAIT           45    6    0    6 TRUE     None/it25    WAIT          WAIT (local-0269)
mobo:local   None   25   2026-08-20T13:44:16Z  WAIT           45    6    0    6 TRUE     None/it26    WAIT          WAIT (local-0276)
mobo:local   None   26   2026-08-20T13:49:28Z  WAIT           45    6    0    6 TRUE     None         None          WAIT (local-0283)
mobo:web     None   1    2026-08-20T08:52:00Z  ORACLE          1    1    0    1 FALSE    None/it2     STEWARD       ORACLE (web-0020)
mobo:web     None   2    2026-08-20T10:34:00Z  STEWARD         5    0    0    1 FALSE    None/it3     ORACLE        STEWARD (web-0066)
mobo:web     None   3    2026-08-20T10:43:00Z  ORACLE         13    6    0    3 FALSE    None/it4     STEWARD       ORACLE (web-0077)
mobo:web     None   4    2026-08-20T10:49:00Z  STEWARD        15    3    0    1 FALSE    None/it3     WAIT          WAIT (web-0081)
mobo:web     None   3    2026-08-20T10:49:05Z  WAIT           15    3    0    1 FALSE    None/it4     STEWARD       WAIT (web-0083)
mobo:web     None   4    2026-08-20T10:55:00Z  STEWARD        17    5    1    1 TRUE     None/it5     ORACLE        STEWARD (web-0086)
mobo:web     None   5    2026-08-20T10:58:00Z  ORACLE         17    5    1    1 TRUE     None/it4     WAIT          WAIT (web-0092)
mobo:web     None   4    2026-08-20T10:58:37Z  WAIT           17    5    1    1 TRUE     None/it5     ORACLE        WAIT (web-0094)
mobo:web     None   5    2026-08-20T11:03:57Z  ORACLE         18    1    0    1 TRUE     None/it6     STEWARD       WAIT (web-0098)
mobo:web     None   6    2026-08-20T11:06:00Z  STEWARD        18    1    0    1 TRUE     None/it1     STEWARD       READY (web-0108)
mobo:web     None   1    2026-08-20T11:27:00Z  STEWARD        18    1    0    1 TRUE     None/it2     ORACLE        STEWARD (web-0112)
mobo:web     None   2    2026-08-20T12:40:00Z  ORACLE         19    2    1    2 TRUE     None/it3     STEWARD       ORACLE (web-0120)
mobo:web     None   3    2026-08-20T12:47:00Z  STEWARD        23    4    0    1 TRUE     None/it4     STEWARD       STEWARD (web-0131)
mobo:web     None   4    2026-08-20T13:00:00Z  STEWARD        24    5    0    2 TRUE     None/it3     WAIT          WAIT (web-0135)
mobo:web     None   3    2026-08-20T13:00:05Z  WAIT           24    5    0    2 TRUE     None/it4     STEWARD       WAIT (web-0137)
mobo:web     None   4    2026-08-20T13:11:54Z  STEWARD        26    7    1    4 TRUE     None/it5     ORACLE        ORACLE (web-0141)
mobo:web     None   5    2026-08-20T13:13:00Z  ORACLE         26    7    1    4 TRUE     None/it4     WAIT          ORACLE (web-0142)
mobo:web     None   4    2026-08-20T13:13:22Z  WAIT           26    7    1    4 TRUE     None/it5     ORACLE        ORACLE (web-0147)
mobo:web     None   5    2026-08-20T13:20:59Z  ORACLE         27    4    0    2 TRUE     None/it6     STEWARD       WAIT (web-0149)
mobo:web     None   6    2026-08-20T13:23:00Z  STEWARD        27    4    0    2 TRUE     None/it7     ORACLE        STEWARD (web-0153)
mobo:web     None   7    2026-08-20T13:37:00Z  ORACLE         29    6    1    4 TRUE     None/it8     STEWARD       ORACLE (web-0159)
mobo:web     None   8    2026-08-20T13:44:00Z  STEWARD        30    4    0    2 TRUE     None/it9     PLAN          STEWARD (web-0163)
mobo:web     None   9    2026-08-20T15:35:00Z  PLAN           35    9    0    7 TRUE     None         None          PLAN (web-0174)
anvil:local  2.0    1    2026-08-19T23:27:25Z  ORACLE          0    0    0    0 FALSE    2.1/it1      ORACLE        ORACLE (local:0040)
anvil:local  2.1    1    2026-08-19T23:44:57Z  ORACLE          2    2    0    2 FALSE    2.1/it2      WAIT          ORACLE (local:0066)
anvil:local  2.1    2    None                  WAIT            2    2    0    2 FALSE    2.1/it3      WAIT          WAIT (local:0069)
anvil:local  2.1    3    None                  WAIT            2    2    0    2 FALSE    2.1/it4      WAIT          WAIT (local:0073)
anvil:local  2.1    4    None                  WAIT            2    2    0    2 FALSE    2.1/it5      WAIT          WAIT (local:0077)
anvil:local  2.1    5    None                  WAIT            2    2    0    2 FALSE    2.2/it1      ORACLE        WAIT (local:0081)
anvil:local  2.2    1    2026-08-20T01:28:30Z  ORACLE          2    2    0    2 FALSE    2.2/it2      WAIT          ORACLE (local:0094)
anvil:local  2.2    2    2026-08-20T01:39:11Z  WAIT            2    2    0    2 FALSE    2.2/it3      WAIT          WAIT (local:0098)
anvil:local  2.2    3    2026-08-20T01:53:58Z  WAIT            2    2    0    2 FALSE    2.2/it4      WAIT          WAIT (local:0102)
anvil:local  2.2    4    2026-08-20T02:00:21Z  WAIT            2    2    0    2 FALSE    2.2/it1      ORACLE        WAIT (local:0106)
anvil:local  2.2    1    None                  ORACLE          2    2    0    2 FALSE    2.2/it2      WAIT          WAIT (local:0113)
anvil:local  2.2    2    None                  WAIT            2    2    0    2 FALSE    2.2/it3      WAIT          WAIT (local:0114)
anvil:local  2.2    3    None                  WAIT            2    2    0    2 FALSE    2.2/it4      WAIT          WAIT (local:0118)
anvil:local  2.2    4    None                  WAIT            2    2    0    2 FALSE    3.1/it1      ORACLE        WAIT (local:0122)
anvil:local  3.1    1    2026-08-20T02:26:52Z  ORACLE          2    2    0    2 FALSE    3.1/it2      WAIT          WAIT (local:0152)
anvil:local  3.1    2    2026-08-20T02:36:53Z  WAIT            2    2    0    2 FALSE    3.1/it1      ORACLE        ORACLE (local:0157)
anvil:local  3.1    1    None                  ORACLE          2    2    0    2 FALSE    3.1/it2      WAIT          WAIT (local:0159)
anvil:local  3.1    2    None                  WAIT            2    2    0    2 FALSE    3.1/it3      WAIT          WAIT (local:0160)
anvil:local  3.1    3    None                  WAIT            2    2    0    2 FALSE    3.1/it4      WAIT          WAIT (local:0164)
anvil:local  3.1    4    None                  WAIT            2    2    0    2 FALSE    3.2/it1      ORACLE        WAIT (local:0168)
anvil:local  3.2    1    2026-08-20T08:09:37Z  ORACLE          2    2    0    2 FALSE    3.2/it2      WAIT          ORACLE (local:0195)
anvil:local  3.2    2    2026-08-20T08:21:57Z  WAIT            2    2    0    2 FALSE    3.2/it3      STEWARD       WAIT (local:0199)
anvil:local  3.2    3    2026-08-20T08:30:22Z  STEWARD         2    2    0    2 FALSE    3.2/it4      WAIT          STEWARD (local:0207)
anvil:local  3.2    4    2026-08-20T08:34:38Z  WAIT            2    2    0    2 FALSE    3.2/it5      ORACLE        WAIT (local:0211)
anvil:local  3.2    5    2026-08-20T08:36:14Z  ORACLE          2    2    0    2 UNKNOWN  3.2/it6      ORACLE        ORACLE (local:0216)
anvil:local  3.2    6    2026-08-20T08:43:50Z  ORACLE          2    2    0    2 UNKNOWN  3.2/it7      ORACLE        ORACLE (local:0222)
anvil:local  3.2    7    2026-08-20T08:49:34Z  ORACLE          2    2    0    2 UNKNOWN  3.2/it8      ORACLE        ORACLE (local:0226)
anvil:local  3.2    8    2026-08-20T08:55:21Z  ORACLE          2    2    0    2 UNKNOWN  3.2/it9      ORACLE        ORACLE (local:0230)
anvil:local  3.2    9    2026-08-20T09:01:10Z  ORACLE          2    2    0    2 UNKNOWN  3.2/it10     ORACLE        ORACLE (local:0234)
anvil:local  3.2    10   2026-08-20T09:08:07Z  ORACLE          2    2    0    2 UNKNOWN  3.2/it11     WAIT          ORACLE (local:0238)
anvil:local  3.2    11   2026-08-20T09:13:18Z  WAIT            2    2    0    2 UNKNOWN  3.2/it12     STEWARD       WAIT (local:0240)
anvil:local  3.2    12   2026-08-20T09:15:24Z  STEWARD         2    2    0    2 UNKNOWN  3.2/it13     STEWARD       STEWARD (local:0245)
anvil:local  3.2    13   2026-08-20T09:15:28Z  STEWARD         2    2    0    2 UNKNOWN  3.2/it14     WAIT          STEWARD (local:0247)
anvil:local  3.2    14   2026-08-20T09:22:17Z  WAIT            2    2    0    2 UNKNOWN  3.2/it1      ORACLE        WAIT (local:0249)
anvil:local  3.2    1    None                  ORACLE          2    2    0    2 UNKNOWN  3.2/it2      WAIT          WAIT (local:0255)
anvil:local  3.2    2    None                  WAIT            2    2    0    2 UNKNOWN  3.2/it3      STEWARD       WAIT (local:0256)
anvil:local  3.2    3    None                  STEWARD         2    2    0    2 UNKNOWN  3.2/it4      WAIT          WAIT (local:0261)
anvil:local  3.2    4    None                  WAIT            2    2    0    2 UNKNOWN  3.2/it5      ORACLE        WAIT (local:0262)
anvil:local  3.2    5    None                  ORACLE          2    2    0    2 UNKNOWN  3.2/it6      ORACLE        ORACLE (local:0268)
anvil:local  3.2    6    None                  ORACLE          2    2    0    2 UNKNOWN  3.2/it7      ORACLE        ORACLE (local:0272)
anvil:local  3.2    7    None                  ORACLE          2    2    0    2 UNKNOWN  3.2/it8      ORACLE        ORACLE (local:0276)
anvil:local  3.2    8    None                  ORACLE          2    2    0    2 UNKNOWN  3.2/it9      ORACLE        ORACLE (local:0280)
anvil:local  3.2    9    None                  ORACLE          2    2    0    2 UNKNOWN  3.2/it1      ORACLE        ORACLE (local:0285)
anvil:local  3.2    1    None                  ORACLE          2    2    0    2 UNKNOWN  3.2/it2      WAIT          WAIT (local:0287)
anvil:local  3.2    2    None                  WAIT            2    2    0    2 UNKNOWN  3.2/it3      STEWARD       WAIT (local:0288)
anvil:local  3.2    3    None                  STEWARD         2    2    0    2 UNKNOWN  3.2/it4      WAIT          WAIT (local:0293)
anvil:local  3.2    4    None                  WAIT            2    2    0    2 UNKNOWN  3.2/it5      ORACLE        WAIT (local:0294)
anvil:local  3.2    5    None                  ORACLE          2    2    0    2 UNKNOWN  3.2/it6      ORACLE        ORACLE (local:0300)
anvil:local  3.2    6    None                  ORACLE          2    2    0    2 UNKNOWN  3.2/it7      ORACLE        ORACLE (local:0304)
anvil:local  3.2    7    None                  ORACLE          2    2    0    2 UNKNOWN  3.2/it8      ORACLE        ORACLE (local:0308)
anvil:local  3.2    8    None                  ORACLE          2    2    0    2 UNKNOWN  3.2/it9      ORACLE        ORACLE (local:0312)
anvil:local  3.2    9    None                  ORACLE          2    2    0    2 UNKNOWN  3.2/it10     ORACLE        ORACLE (local:0316)
anvil:local  3.2    10   None                  ORACLE          2    2    0    2 UNKNOWN  3.2/it11     WAIT          WAIT (local:0318)
anvil:local  3.2    11   None                  WAIT            2    2    0    2 UNKNOWN  3.2/it12     STEWARD       WAIT (local:0319)
anvil:local  3.2    12   None                  STEWARD         2    2    0    2 UNKNOWN  3.2/it13     STEWARD       STEWARD (local:0324)
anvil:local  3.2    13   None                  STEWARD         2    2    0    2 UNKNOWN  3.2/it14     WAIT          WAIT (local:0326)
anvil:local  3.2    14   None                  WAIT            2    2    0    2 UNKNOWN  3.3/it1      ORACLE        WAIT (local:0327)
anvil:local  3.3    1    2026-08-20T10:23:17Z  ORACLE          2    2    0    2 FALSE    3.4/it1      ORACLE        ORACLE (local:0367)
anvil:local  3.4    1    2026-08-20T11:10:19Z  ORACLE          2    2    0    2 FALSE    3.5/it1      ORACLE        ORACLE (local:0389)
anvil:local  3.5    1    2026-08-20T11:37:05Z  ORACLE          2    2    0    2 FALSE    3.5/it2      WAIT          ORACLE (local:0409)
anvil:local  3.5    2    2026-08-20T11:44:22Z  WAIT            2    2    0    2 FALSE    3.5/it3      SETUP         MERGE (local:0412)
anvil:local  3.5    3    2026-08-20T11:47:59Z  SETUP           2    2    0    2 FALSE    3.5/it1      ORACLE        STOP (local:0414)
anvil:local  3.5    1    None                  ORACLE          2    2    0    2 FALSE    3.5/it2      WAIT          WAIT (local:0423)
anvil:local  3.5    2    None                  WAIT            2    2    0    2 FALSE    3.5/it3      SETUP         WAIT (local:0424)
anvil:local  3.5    3    None                  SETUP           2    2    0    2 UNKNOWN  3.6/it1      ORACLE        SETUP (local:0428)
anvil:local  3.6    1    2026-08-20T13:03:42Z  ORACLE          2    2    0    2 FALSE    3.6/it2      WAIT          ORACLE (local:0512)
anvil:local  3.6    2    2026-08-20T13:10:21Z  WAIT            2    2    0    2 FALSE    3.6/it3      STEWARD       WAIT (local:0517)
anvil:local  3.6    3    2026-08-20T13:15:31Z  STEWARD         2    2    0    2 UNKNOWN  3.6/it4      WAIT          STEWARD (local:0445)
anvil:local  3.6    4    2026-08-20T13:19:42Z  WAIT            2    2    0    2 UNKNOWN  3.6/it5      ORACLE        WAIT (local:0529)
anvil:local  3.6    5    2026-08-20T13:21:18Z  ORACLE          2    2    0    2 TRUE     3.6/it6      WAIT          ORACLE (local:0535)
anvil:local  3.6    6    2026-08-20T13:26:15Z  WAIT            2    2    0    2 TRUE     3.6/it7      STEWARD       WAIT (local:0540)
anvil:local  3.6    7    2026-08-20T13:28:21Z  STEWARD         2    2    0    2 TRUE     3.6/it1      ORACLE        STEWARD (local:0446)
anvil:local  3.6    1    None                  ORACLE          2    2    0    2 TRUE     3.6/it2      WAIT          WAIT (local:0456)
anvil:local  3.6    2    None                  WAIT            2    2    0    2 TRUE     3.6/it3      STEWARD       WAIT (local:0457)
anvil:local  3.6    3    None                  STEWARD         2    2    0    2 TRUE     3.6/it4      WAIT          WAIT (local:0464)
anvil:local  3.6    4    None                  WAIT            2    2    0    2 TRUE     3.6/it5      ORACLE        WAIT (local:0465)
anvil:local  3.6    5    None                  ORACLE          2    2    0    2 TRUE     3.6/it6      WAIT          WAIT (local:0472)
anvil:local  3.6    6    None                  WAIT            2    2    0    2 TRUE     3.6/it7      STEWARD       WAIT (local:0473)
anvil:local  3.6    7    None                  STEWARD         2    2    0    2 TRUE     3.6/it8      STEWARD       STEWARD (local:0481)
anvil:local  3.6    8    None                  STEWARD         2    2    0    2 TRUE     None         None          STEWARD (local:0549)
anvil:web    3      1    2026-08-20T01:30:45Z  ORACLE          0    0    0    0 FALSE    3.1/it1      ORACLE        ORACLE (web:0722)
anvil:web    3.1    1    2026-08-20T02:29:11Z  ORACLE          0    0    0    0 FALSE    3.2/it1      ORACLE        ORACLE (web:0758)
anvil:web    3.2    1    2026-08-20T08:10:13Z  ORACLE          0    0    0    0 FALSE    3.2/it2      STEWARD       STEWARD (web:0787)
anvil:web    3.2    2    2026-08-20T08:21:52Z  STEWARD         5    5    0    0 FALSE    3.2/it3      ORACLE        ORACLE (web:0791)
anvil:web    3.2    3    2026-08-20T08:29:09Z  ORACLE          6    6    0    1 FALSE    3.2/it4      STEWARD       STEWARD (web:0793)
anvil:web    3.2    4    2026-08-20T08:35:55Z  STEWARD         8    8    0    1 FALSE    3.2/it5      ORACLE        ORACLE (web:0796)
anvil:web    3.2    5    2026-08-20T08:51:27Z  ORACLE          9    9    0    2 TRUE     3.2/it6      STEWARD       ORACLE (web:0797)
anvil:web    3.2    6    2026-08-20T09:01:07Z  STEWARD        10   10    0    2 TRUE     3.2/it7      PLAN          PLAN (web:0803)
anvil:web    3.2    7    2026-08-20T09:10:02Z  PLAN           10   10    0    2 TRUE     3.2/it8      ORACLE        ORACLE (web:0806)
anvil:web    3.2    8    2026-08-20T09:25:46Z  ORACLE         11   11    0    3 TRUE     3.2/it9      PLAN          PLAN (web:0807)
anvil:web    3.2    9    2026-08-20T09:38:34Z  PLAN           12   12    0    2 TRUE     3.2/it10     ORACLE        ORACLE (web:0810)
anvil:web    3.2    10   2026-08-20T09:47:00Z  ORACLE         13   13    0    3 TRUE     3.2/it11     STEWARD       ORACLE (web:0811)
anvil:web    3.2    11   2026-08-20T09:56:00Z  STEWARD        15   15    0    3 TRUE     3.2/it12     ORACLE        ORACLE (web:0814)
anvil:web    3.2    12   2026-08-20T10:10:37Z  ORACLE         16   16    0    4 TRUE     3.2/it13     STEWARD       STEWARD (web:0815)
anvil:web    3.2    13   2026-08-20T10:19:00Z  STEWARD        17   17    0    3 TRUE     3.6/it1      ORACLE        ORCHESTRATE (web:0816)
anvil:web    3.6    1    2026-08-20T13:05:09Z  ORACLE         17   17    0    3 FALSE    3.6/it2      STEWARD       ORACLE (web:0887)
anvil:web    3.6    2    2026-08-20T13:18:27Z  STEWARD        17   17    0    3 UNKNOWN  3.6/it3      ORACLE        STEWARD (web:0893)
anvil:web    3.6    3    2026-08-20T13:31:32Z  ORACLE         17   17    0    3 TRUE     3.6/it4      PLAN          ORACLE (web:0897)
anvil:web    3.6    4    2026-08-20T13:40:09Z  PLAN           17   17    0    3 TRUE     3.6/it5      None          PLAN (web:0902)
anvil:web    3.6    5    2026-08-20T15:24:00Z  None           17   17    0    3 TRUE     3.6/it6      STEWARD       ORACLE (web:0910)
anvil:web    3.6    6    2026-08-20T15:38:00Z  STEWARD        17   17    0    3 TRUE     3.6/it7      ORACLE        STEWARD (web:0915)
anvil:web    3.6    7    2026-08-20T15:55:46Z  ORACLE         17   17    0    3 TRUE     3.6/it8      STEWARD       ORACLE (web:0860)
anvil:web    3.6    8    2026-08-20T16:05:00Z  STEWARD        17   17    0    3 TRUE     3.6/it9      PLAN          STEWARD (web:0925)
anvil:web    3.6    9    2026-08-20T16:20:18Z  PLAN           17   17    0    3 TRUE     3.6/it10     PLAN          PLAN (web:0930)
anvil:web    3.6    10   2026-08-20T16:33:59Z  PLAN           17   17    0    3 TRUE     3.6/it11     ORACLE        PLAN (web:0935)
anvil:web    3.6    11   2026-08-20T16:43:25Z  ORACLE         17   17    0    3 TRUE     3.6/it2      STEWARD       ORACLE (web:0940)
anvil:web    3.6    2    None                  STEWARD        20   20    7    6 TRUE     3.6/it11     ORACLE        WAIT (web:0874)
anvil:web    3.6    11   None                  ORACLE         20   20    7    6 TRUE     None         None          None
anvil:web    3.2    ORCH 2026-08-20T10:24:29Z  ORCHESTRATE    17   17    0    3 TRUE     None         None          SETUP (web:0846)

--- SECTION 3. BOTH-CONDITIONS-TRUE sample points, per queue variant ---

[QA] depth==0 AND slice==TRUE : 0 sample point(s)
    depth==0 AND slice==UNKNOWN: 0 sample point(s)
    depth>0  AND slice==TRUE   : 85 sample point(s)
    every depth==0 sample point under QA (4), with its slice state:
        anvil:local r2.0 it1 local:0039 2026-08-19T23:27:25Z phase=ORACLE slice=FALSE next_iter=2.1/it1 next_it_phase=ORACLE
        anvil:web r3 it1 web:0720 2026-08-20T01:30:45Z phase=ORACLE slice=FALSE next_iter=3.1/it1 next_it_phase=ORACLE
        anvil:web r3.1 it1 web:0756 2026-08-20T02:29:11Z phase=ORACLE slice=FALSE next_iter=3.2/it1 next_it_phase=ORACLE
        anvil:web r3.2 it1 web:0782 2026-08-20T08:10:13Z phase=ORACLE slice=FALSE next_iter=3.2/it2 next_it_phase=STEWARD

[QB] depth==0 AND slice==TRUE : 0 sample point(s)
    depth==0 AND slice==UNKNOWN: 0 sample point(s)
    depth>0  AND slice==TRUE   : 85 sample point(s)
    every depth==0 sample point under QB (12), with its slice state:
        mobo:local rNone it2 local-0013 2026-08-20T09:01:52Z phase=WAIT slice=FALSE next_iter=None/it1 next_it_phase=ORACLE
        mobo:local rNone it1 local-0015 2026-08-20T09:01:52Z phase=ORACLE slice=FALSE next_iter=None/it2 next_it_phase=WAIT
        mobo:local rNone it2 local-0017 2026-08-20T09:03:55Z phase=WAIT slice=FALSE next_iter=None/it3 next_it_phase=STEWARD
        mobo:local rNone it3 local-0018 2026-08-20T09:03:58Z phase=STEWARD slice=FALSE next_iter=None/it4 next_it_phase=WAIT
        mobo:local rNone it6 local-0034 2026-08-20T09:16:22Z phase=WAIT slice=FALSE next_iter=None/it7 next_it_phase=STEWARD
        mobo:local rNone it7 local-0038 2026-08-20T09:18:32Z phase=STEWARD slice=FALSE next_iter=None/it8 next_it_phase=STEWARD
        mobo:local rNone it8 local-0044 2026-08-20T09:18:35Z phase=STEWARD slice=FALSE next_iter=None/it1 next_it_phase=STEWARD
        mobo:web rNone it2 web-0064 2026-08-20T10:34:00Z phase=STEWARD slice=FALSE next_iter=None/it3 next_it_phase=ORACLE
        anvil:local r2.0 it1 local:0039 2026-08-19T23:27:25Z phase=ORACLE slice=FALSE next_iter=2.1/it1 next_it_phase=ORACLE
        anvil:web r3 it1 web:0720 2026-08-20T01:30:45Z phase=ORACLE slice=FALSE next_iter=3.1/it1 next_it_phase=ORACLE
        anvil:web r3.1 it1 web:0756 2026-08-20T02:29:11Z phase=ORACLE slice=FALSE next_iter=3.2/it1 next_it_phase=ORACLE
        anvil:web r3.2 it1 web:0782 2026-08-20T08:10:13Z phase=ORACLE slice=FALSE next_iter=3.2/it2 next_it_phase=STEWARD

[QC] depth==0 AND slice==TRUE : 62 sample point(s)
    mobo:local round None it 4 local-0079 2026-08-20T10:45:28Z phase=WAIT -> next iter None/it5 phase=STEWARD | next phase-bearing event: WAIT (local-0080)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:local round None it 5 local-0084 2026-08-20T10:48:05Z phase=STEWARD -> next iter None/it6 phase=WAIT | next phase-bearing event: STEWARD (local-0085)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:local round None it 8 local-0102 2026-08-20T11:07:05Z phase=WAIT -> next iter None/it1 phase=STEWARD | next phase-bearing event: WAIT (local-0103)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:local round None it 1 local-0113 2026-08-20T11:25:53Z phase=STEWARD -> next iter None/it2 phase=WAIT | next phase-bearing event: STEWARD (local-0114)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:local round None it 2 local-0122 2026-08-20T11:36:08Z phase=WAIT -> next iter None/it3 phase=STEWARD | next phase-bearing event: WAIT (local-0123)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:local round None it 3 local-0127 2026-08-20T11:39:15Z phase=STEWARD -> next iter None/it4 phase=WAIT | next phase-bearing event: STEWARD (local-0128)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:local round None it 4 local-0136 2026-08-20T11:50:32Z phase=WAIT -> next iter None/it5 phase=STEWARD | next phase-bearing event: WAIT (local-0137)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:local round None it 5 local-0141 2026-08-20T11:53:09Z phase=STEWARD -> next iter None/it6 phase=WAIT | next phase-bearing event: STEWARD (local-0142)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:local round None it 8 local-0162 2026-08-20T12:10:09Z phase=WAIT -> next iter None/it9 phase=STEWARD | next phase-bearing event: WAIT (local-0163)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:local round None it 9 local-0167 2026-08-20T12:11:44Z phase=STEWARD -> next iter None/it10 phase=WAIT | next phase-bearing event: STEWARD (local-0168)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:local round None it 10 local-0174 2026-08-20T12:20:49Z phase=WAIT -> next iter None/it11 phase=STEWARD | next phase-bearing event: WAIT (local-0175)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:local round None it 11 local-0179 2026-08-20T12:23:26Z phase=STEWARD -> next iter None/it12 phase=WAIT | next phase-bearing event: STEWARD (local-0180)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:local round None it 14 local-0198 2026-08-20T12:48:34Z phase=WAIT -> next iter None/it15 phase=STEWARD | next phase-bearing event: WAIT (local-0199)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:local round None it 15 local-0203 2026-08-20T12:50:10Z phase=STEWARD -> next iter None/it16 phase=WAIT | next phase-bearing event: STEWARD (local-0204)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:local round None it 21 local-0246 2026-08-20T13:17:07Z phase=WAIT -> next iter None/it20 phase=ORACLE | next phase-bearing event: WAIT (local-0247)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:local round None it 20 local-0248 2026-08-20T13:17:07Z phase=ORACLE -> next iter None/it21 phase=WAIT | next phase-bearing event: WAIT (local-0250)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:local round None it 21 local-0250 2026-08-20T13:19:11Z phase=WAIT -> next iter None/it22 phase=WAIT | next phase-bearing event: WAIT (local-0251)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:local round None it 22 local-0253 2026-08-20T13:19:14Z phase=WAIT -> next iter None/it23 phase=WAIT | next phase-bearing event: WAIT (local-0254)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:local round None it 23 local-0260 2026-08-20T13:26:33Z phase=WAIT -> next iter None/it24 phase=WAIT | next phase-bearing event: WAIT (local-0261)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:local round None it 24 local-0268 2026-08-20T13:34:59Z phase=WAIT -> next iter None/it25 phase=WAIT | next phase-bearing event: WAIT (local-0269)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:local round None it 25 local-0275 2026-08-20T13:44:16Z phase=WAIT -> next iter None/it26 phase=WAIT | next phase-bearing event: WAIT (local-0276)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:local round None it 26 local-0282 2026-08-20T13:49:28Z phase=WAIT -> next iter None phase=None | next phase-bearing event: WAIT (local-0283)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:web round None it 5 web-0097 2026-08-20T11:03:57Z phase=ORACLE -> next iter None/it6 phase=STEWARD | next phase-bearing event: WAIT (web-0098)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:web round None it 6 web-0102 2026-08-20T11:06:00Z phase=STEWARD -> next iter None/it1 phase=STEWARD | next phase-bearing event: READY (web-0108)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:web round None it 1 web-0109 2026-08-20T11:27:00Z phase=STEWARD -> next iter None/it2 phase=ORACLE | next phase-bearing event: STEWARD (web-0112)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:web round None it 3 web-0128 2026-08-20T12:47:00Z phase=STEWARD -> next iter None/it4 phase=STEWARD | next phase-bearing event: STEWARD (web-0131)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:web round None it 4 web-0134 2026-08-20T13:00:00Z phase=STEWARD -> next iter None/it3 phase=WAIT | next phase-bearing event: WAIT (web-0135)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:web round None it 3 web-0135 2026-08-20T13:00:05Z phase=WAIT -> next iter None/it4 phase=STEWARD | next phase-bearing event: WAIT (web-0137)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:web round None it 5 web-0147 2026-08-20T13:20:59Z phase=ORACLE -> next iter None/it6 phase=STEWARD | next phase-bearing event: WAIT (web-0149)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:web round None it 6 web-0150 2026-08-20T13:23:00Z phase=STEWARD -> next iter None/it7 phase=ORACLE | next phase-bearing event: STEWARD (web-0153)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:web round None it 8 web-0162 2026-08-20T13:44:00Z phase=STEWARD -> next iter None/it9 phase=PLAN | next phase-bearing event: STEWARD (web-0163)
        slice reason: merged plan(s) landed in scope; no build event since
    mobo:web round None it 9 web-0171 2026-08-20T15:35:00Z phase=PLAN -> next iter None phase=None | next phase-bearing event: PLAN (web-0174)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:local round 3.6 it 5 local:0533 2026-08-20T13:21:18Z phase=ORACLE -> next iter 3.6/it6 phase=WAIT | next phase-bearing event: ORACLE (local:0535)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:local round 3.6 it 6 local:0539 2026-08-20T13:26:15Z phase=WAIT -> next iter 3.6/it7 phase=STEWARD | next phase-bearing event: WAIT (local:0540)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:local round 3.6 it 7 local:0544 2026-08-20T13:28:21Z phase=STEWARD -> next iter 3.6/it1 phase=ORACLE | next phase-bearing event: STEWARD (local:0446)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:local round 3.6 it 1 local:0453 None phase=ORACLE -> next iter 3.6/it2 phase=WAIT | next phase-bearing event: WAIT (local:0456)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:local round 3.6 it 2 local:0456 None phase=WAIT -> next iter 3.6/it3 phase=STEWARD | next phase-bearing event: WAIT (local:0457)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:local round 3.6 it 3 local:0460 None phase=STEWARD -> next iter 3.6/it4 phase=WAIT | next phase-bearing event: WAIT (local:0464)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:local round 3.6 it 4 local:0464 None phase=WAIT -> next iter 3.6/it5 phase=ORACLE | next phase-bearing event: WAIT (local:0465)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:local round 3.6 it 5 local:0468 None phase=ORACLE -> next iter 3.6/it6 phase=WAIT | next phase-bearing event: WAIT (local:0472)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:local round 3.6 it 6 local:0472 None phase=WAIT -> next iter 3.6/it7 phase=STEWARD | next phase-bearing event: WAIT (local:0473)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:local round 3.6 it 7 local:0476 None phase=STEWARD -> next iter 3.6/it8 phase=STEWARD | next phase-bearing event: STEWARD (local:0481)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:local round 3.6 it 8 local:0481 None phase=STEWARD -> next iter None phase=None | next phase-bearing event: STEWARD (local:0549)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:web round 3.2 it 5 web:0796 2026-08-20T08:51:27Z phase=ORACLE -> next iter 3.2/it6 phase=STEWARD | next phase-bearing event: ORACLE (web:0797)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:web round 3.2 it 6 web:0800 2026-08-20T09:01:07Z phase=STEWARD -> next iter 3.2/it7 phase=PLAN | next phase-bearing event: PLAN (web:0803)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:web round 3.2 it 7 web:0803 2026-08-20T09:10:02Z phase=PLAN -> next iter 3.2/it8 phase=ORACLE | next phase-bearing event: ORACLE (web:0806)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:web round 3.2 it 8 web:0806 2026-08-20T09:25:46Z phase=ORACLE -> next iter 3.2/it9 phase=PLAN | next phase-bearing event: PLAN (web:0807)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:web round 3.2 it 9 web:0807 2026-08-20T09:38:34Z phase=PLAN -> next iter 3.2/it10 phase=ORACLE | next phase-bearing event: ORACLE (web:0810)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:web round 3.2 it 10 web:0810 2026-08-20T09:47:00Z phase=ORACLE -> next iter 3.2/it11 phase=STEWARD | next phase-bearing event: ORACLE (web:0811)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:web round 3.2 it 11 web:0812 2026-08-20T09:56:00Z phase=STEWARD -> next iter 3.2/it12 phase=ORACLE | next phase-bearing event: ORACLE (web:0814)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:web round 3.2 it 12 web:0814 2026-08-20T10:10:37Z phase=ORACLE -> next iter 3.2/it13 phase=STEWARD | next phase-bearing event: STEWARD (web:0815)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:web round 3.2 it 13 web:0815 2026-08-20T10:19:00Z phase=STEWARD -> next iter 3.6/it1 phase=ORACLE | next phase-bearing event: ORCHESTRATE (web:0816)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:web round 3.6 it 3 web:0854 2026-08-20T13:31:32Z phase=ORACLE -> next iter 3.6/it4 phase=PLAN | next phase-bearing event: ORACLE (web:0897)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:web round 3.6 it 4 web:0855 2026-08-20T13:40:09Z phase=PLAN -> next iter 3.6/it5 phase=None | next phase-bearing event: PLAN (web:0902)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:web round 3.6 it 5 web:0857 2026-08-20T15:24:00Z phase=None -> next iter 3.6/it6 phase=STEWARD | next phase-bearing event: ORACLE (web:0910)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:web round 3.6 it 6 web:0858 2026-08-20T15:38:00Z phase=STEWARD -> next iter 3.6/it7 phase=ORACLE | next phase-bearing event: STEWARD (web:0915)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:web round 3.6 it 7 web:0859 2026-08-20T15:55:46Z phase=ORACLE -> next iter 3.6/it8 phase=STEWARD | next phase-bearing event: ORACLE (web:0860)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:web round 3.6 it 8 web:0861 2026-08-20T16:05:00Z phase=STEWARD -> next iter 3.6/it9 phase=PLAN | next phase-bearing event: STEWARD (web:0925)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:web round 3.6 it 9 web:0862 2026-08-20T16:20:18Z phase=PLAN -> next iter 3.6/it10 phase=PLAN | next phase-bearing event: PLAN (web:0930)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:web round 3.6 it 10 web:0863 2026-08-20T16:33:59Z phase=PLAN -> next iter 3.6/it11 phase=ORACLE | next phase-bearing event: PLAN (web:0935)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:web round 3.6 it 11 web:0864 2026-08-20T16:43:25Z phase=ORACLE -> next iter 3.6/it2 phase=STEWARD | next phase-bearing event: ORACLE (web:0940)
        slice reason: merged plan(s) landed in scope; no build event since
    anvil:web round 3.2 it ORCHESTRATE web:0816 2026-08-20T10:24:29Z phase=ORCHESTRATE -> next iter None phase=None | next phase-bearing event: SETUP (web:0846)
        slice reason: merged plan(s) landed in scope; no build event since
    depth==0 AND slice==UNKNOWN: 37 sample point(s)
    depth>0  AND slice==TRUE   : 23 sample point(s)

[QD] depth==0 AND slice==TRUE : 0 sample point(s)
    depth==0 AND slice==UNKNOWN: 0 sample point(s)
    depth>0  AND slice==TRUE   : 85 sample point(s)
    every depth==0 sample point under QD (12), with its slice state:
        mobo:local rNone it2 local-0013 2026-08-20T09:01:52Z phase=WAIT slice=FALSE next_iter=None/it1 next_it_phase=ORACLE
        mobo:local rNone it1 local-0015 2026-08-20T09:01:52Z phase=ORACLE slice=FALSE next_iter=None/it2 next_it_phase=WAIT
        mobo:local rNone it2 local-0017 2026-08-20T09:03:55Z phase=WAIT slice=FALSE next_iter=None/it3 next_it_phase=STEWARD
        mobo:local rNone it3 local-0018 2026-08-20T09:03:58Z phase=STEWARD slice=FALSE next_iter=None/it4 next_it_phase=WAIT
        mobo:local rNone it6 local-0034 2026-08-20T09:16:22Z phase=WAIT slice=FALSE next_iter=None/it7 next_it_phase=STEWARD
        mobo:local rNone it7 local-0038 2026-08-20T09:18:32Z phase=STEWARD slice=FALSE next_iter=None/it8 next_it_phase=STEWARD
        mobo:local rNone it8 local-0044 2026-08-20T09:18:35Z phase=STEWARD slice=FALSE next_iter=None/it1 next_it_phase=STEWARD
        anvil:local r2.0 it1 local:0039 2026-08-19T23:27:25Z phase=ORACLE slice=FALSE next_iter=2.1/it1 next_it_phase=ORACLE
        anvil:web r3 it1 web:0720 2026-08-20T01:30:45Z phase=ORACLE slice=FALSE next_iter=3.1/it1 next_it_phase=ORACLE
        anvil:web r3.1 it1 web:0756 2026-08-20T02:29:11Z phase=ORACLE slice=FALSE next_iter=3.2/it1 next_it_phase=ORACLE
        anvil:web r3.2 it1 web:0782 2026-08-20T08:10:13Z phase=ORACLE slice=FALSE next_iter=3.2/it2 next_it_phase=STEWARD
        anvil:web r3.2 it2 web:0787 2026-08-20T08:21:52Z phase=STEWARD slice=FALSE next_iter=3.2/it3 next_it_phase=ORACLE

--- SECTION 4. Marginals ---
variant   depth==0   depth>0   depth==0 (round-attributable ids only)
QA               4       174                                        4
QB              12       166                                       12
QC             152        26                                      152
QD              12       166                                       14

both-conditions-true counts, summary:
variant   depth0 & slice TRUE   depth0 & UNKNOWN  depth>0 & slice TRUE
QA                          0                  0                    85
QB                          0                  0                    85
QC                         62                 37                    23
QD                          0                  0                    85

depth==0 sample points per lane, per variant:
  QA: {'anvil:local': 1, 'anvil:web': 3}
  QB: {'mobo:local': 7, 'mobo:web': 1, 'anvil:local': 1, 'anvil:web': 3}
  QC: {'mobo:local': 30, 'mobo:web': 15, 'anvil:local': 80, 'anvil:web': 27}
  QD: {'mobo:local': 7, 'anvil:local': 1, 'anvil:web': 4}

slice state over all 178 sample points: {'FALSE': 56, 'TRUE': 85, 'UNKNOWN': 37}
UNKNOWN slice states: 37
slice state, no per-round reset (sensitivity): {'FALSE': 48, 'TRUE': 85, 'UNKNOWN': 45}

per-lane slice-state breakdown:
  mobo:local   {'FALSE': 11, 'TRUE': 35}
  mobo:web     {'FALSE': 5, 'TRUE': 18}
  anvil:local  {'FALSE': 33, 'UNKNOWN': 36, 'TRUE': 11}
  anvil:web    {'FALSE': 7, 'TRUE': 21, 'UNKNOWN': 1}

per-(lane,round) UNKNOWN scopes:
  ('anvil:local', '3.2'): 33 sample point(s)
  ('anvil:local', '3.5'): 1 sample point(s)
  ('anvil:local', '3.6'): 2 sample point(s)
  ('anvil:web', '3.6'): 1 sample point(s)
  distinct (lane, round) scopes with UNKNOWN slice state: 4

--- SECTION 5. The anvil web 3.2 iteration-13 record, in detail ---

web:0815 (boundary) round 3.2 it 13 2026-08-20T10:19:00Z phase=STEWARD
    depth_QA before=17 after=17 round-attributable-only=15
    depth_QB before=17 after=17 round-attributable-only=15
    depth_QC before=0 after=0 round-attributable-only=0
    depth_QD before=3 after=3 round-attributable-only=1
    open_QA before = ['anvil:web:3.2:BL-3', 'anvil:web:3.2:BL-4', 'anvil:web:3.2:BL-5', 'anvil:web:3.2:BL-6', 'anvil:web:3.2:BL-7', 'anvil:web:3.2:BL-8', 'anvil:web:3.2:BL-9', 'anvil:web:3.2:OD-1', 'anvil:web:3.2:OD-2', 'anvil:web:3.2:OD-3', 'anvil:web:3.2:OD-4', 'anvil:web:3.2:OD-5', 'anvil:web:3.2:OD-6', 'anvil:web:3.2:OD-7', 'anvil:web:3.2:OD-8', 'anvil:web:None:BL-5', 'anvil:web:None:BL-8']
    open_QB before = ['anvil:web:3.2:BL-3', 'anvil:web:3.2:BL-4', 'anvil:web:3.2:BL-5', 'anvil:web:3.2:BL-6', 'anvil:web:3.2:BL-7', 'anvil:web:3.2:BL-8', 'anvil:web:3.2:BL-9', 'anvil:web:3.2:OD-1', 'anvil:web:3.2:OD-2', 'anvil:web:3.2:OD-3', 'anvil:web:3.2:OD-4', 'anvil:web:3.2:OD-5', 'anvil:web:3.2:OD-6', 'anvil:web:3.2:OD-7', 'anvil:web:3.2:OD-8', 'anvil:web:None:BL-5', 'anvil:web:None:BL-8']
    open_QC before = []
    open_QD before = ['anvil:web:3.2:BL-6', 'anvil:web:None:BL-5', 'anvil:web:None:BL-8']
    plan_state (n_merged, n_unresolved, built_since) = (3, 2, False)
    slice = TRUE — merged plan(s) landed in scope; no build event since
    next iteration = 3.6/it1 phase=ORACLE
    next phase-bearing event = ORCHESTRATE (web:0816)

web:0816 (ORCHESTRATE) round 3.2 it None 2026-08-20T10:24:29Z phase=ORCHESTRATE
    depth_QA before=17 after=17 round-attributable-only=15
    depth_QB before=17 after=17 round-attributable-only=15
    depth_QC before=0 after=0 round-attributable-only=0
    depth_QD before=3 after=3 round-attributable-only=1
    open_QA before = ['anvil:web:3.2:BL-3', 'anvil:web:3.2:BL-4', 'anvil:web:3.2:BL-5', 'anvil:web:3.2:BL-6', 'anvil:web:3.2:BL-7', 'anvil:web:3.2:BL-8', 'anvil:web:3.2:BL-9', 'anvil:web:3.2:OD-1', 'anvil:web:3.2:OD-2', 'anvil:web:3.2:OD-3', 'anvil:web:3.2:OD-4', 'anvil:web:3.2:OD-5', 'anvil:web:3.2:OD-6', 'anvil:web:3.2:OD-7', 'anvil:web:3.2:OD-8', 'anvil:web:None:BL-5', 'anvil:web:None:BL-8']
    open_QB before = ['anvil:web:3.2:BL-3', 'anvil:web:3.2:BL-4', 'anvil:web:3.2:BL-5', 'anvil:web:3.2:BL-6', 'anvil:web:3.2:BL-7', 'anvil:web:3.2:BL-8', 'anvil:web:3.2:BL-9', 'anvil:web:3.2:OD-1', 'anvil:web:3.2:OD-2', 'anvil:web:3.2:OD-3', 'anvil:web:3.2:OD-4', 'anvil:web:3.2:OD-5', 'anvil:web:3.2:OD-6', 'anvil:web:3.2:OD-7', 'anvil:web:3.2:OD-8', 'anvil:web:None:BL-5', 'anvil:web:None:BL-8']
    open_QC before = []
    open_QD before = ['anvil:web:3.2:BL-6', 'anvil:web:None:BL-5', 'anvil:web:None:BL-8']
    plan_state (n_merged, n_unresolved, built_since) = (3, 2, False)
    slice = TRUE — merged plan(s) landed in scope; no build event since
    next iteration = None phase=None
    next phase-bearing event = SETUP (web:0846)

DIAGNOSTIC — round-null ('...:None:...') keys open at web:0815, and where they were first seen (harness: such ids are NOT attributable to a round):
    anvil:web:None:BL-5 first seen at web:1005 ts=2026-08-20T08:27:17Z round=None class=other/ledger_commit
    anvil:web:None:BL-8 first seen at web:1009 ts=2026-08-20T09:47:42Z round=None class=other/ledger_commit

DIAGNOSTIC — anvil:web round 3.2, every event carrying an OD/BL id (shows why QD leaves ids open: the OD-introducing rows do not always co-reference the BL they rule on):
    web:0782 it=1 phase=ORACLE ids=['BL-3', 'BL-4']
    web:0783 it=None phase=None ids=['OD-1', 'OD-2', 'BL-3', 'OD-3', 'BL-4']
    web:0787 it=2 phase=STEWARD ids=['OD-1']
    web:0791 it=3 phase=ORACLE ids=['BL-5']
    web:0792 it=None phase=None ids=['OD-4', 'BL-5']
    web:0793 it=4 phase=STEWARD ids=['OD-1', 'OD-4']
    web:0795 it=None phase=None ids=['BL-6']
    web:0796 it=5 phase=ORACLE ids=['BL-6']
    web:0797 it=5 phase=ORACLE ids=['BL-6']
    web:0798 it=None phase=None ids=['OD-5']
    web:0800 it=6 phase=STEWARD ids=['OD-5']
    web:0804 it=None phase=None ids=['BL-7']
    web:0806 it=8 phase=ORACLE ids=['BL-7', 'OD-6']
    web:0808 it=None phase=None ids=['BL-8']
    web:0810 it=10 phase=ORACLE ids=['BL-8']
    web:0811 it=10 phase=ORACLE ids=['BL-8', 'OD-7']
    web:0812 it=11 phase=STEWARD ids=['OD-7']
    web:0813 it=None phase=None ids=['BL-9', 'OD-7']
    web:0814 it=12 phase=ORACLE ids=['BL-9', 'OD-8']
    web:0815 it=13 phase=STEWARD ids=['OD-8']

anvil:web round 3.2 — rulings present? []
anvil:web round 3.2 — ruling_kind non-null? []
anvil:web round 3.2 — filings (F1)? []

--- SECTION 6. Per-sample slice-state determination provenance ---
how each sample point's slice state was determined (grouped by scope):
  ('mobo:local', None): 46 sample point(s); landings in scope=['local-0059', 'local-0067', 'local-0087', 'local-0093', 'local-0116', 'local-0124', 'local-0130', 'local-0138', 'local-0144', 'local-0152', 'local-0170', 'local-0176', 'local-0182', 'local-0188']; unresolved candidates=0
      11 x FALSE: no plan landing and no unresolved candidate in scope
      35 x TRUE: merged plan(s) landed in scope; no build event since
  ('mobo:web', None): 23 sample point(s); landings in scope=['web-0084', 'web-0093', 'web-0111', 'web-0117', 'web-0129', 'web-0136', 'web-0138', 'web-0143', 'web-0151', 'web-0154', 'web-0166', 'web-0169']; unresolved candidates=0
      5 x FALSE: no plan landing and no unresolved candidate in scope
      18 x TRUE: merged plan(s) landed in scope; no build event since
  ('anvil:local', '2.0'): 1 sample point(s); landings in scope=none; unresolved candidates=0
      1 x FALSE: no plan landing and no unresolved candidate in scope
  ('anvil:local', '2.1'): 5 sample point(s); landings in scope=none; unresolved candidates=0
      5 x FALSE: no plan landing and no unresolved candidate in scope
  ('anvil:local', '2.2'): 8 sample point(s); landings in scope=none; unresolved candidates=0
      8 x FALSE: no plan landing and no unresolved candidate in scope
  ('anvil:local', '3.1'): 6 sample point(s); landings in scope=none; unresolved candidates=0
      6 x FALSE: no plan landing and no unresolved candidate in scope
  ('anvil:local', '3.2'): 37 sample point(s); landings in scope=none; unresolved candidates=5
      4 x FALSE: no plan landing and no unresolved candidate in scope
      33 x UNKNOWN: no rule-matched plan landing, but unresolved plan-candidate row(s) in scope
  ('anvil:local', '3.3'): 1 sample point(s); landings in scope=none; unresolved candidates=0
      1 x FALSE: no plan landing and no unresolved candidate in scope
  ('anvil:local', '3.4'): 1 sample point(s); landings in scope=none; unresolved candidates=0
      1 x FALSE: no plan landing and no unresolved candidate in scope
  ('anvil:local', '3.5'): 6 sample point(s); landings in scope=none; unresolved candidates=1
      5 x FALSE: no plan landing and no unresolved candidate in scope
      1 x UNKNOWN: no rule-matched plan landing, but unresolved plan-candidate row(s) in scope
  ('anvil:local', '3.6'): 15 sample point(s); landings in scope=['local:0530']; unresolved candidates=9
      2 x FALSE: no plan landing and no unresolved candidate in scope
      2 x UNKNOWN: no rule-matched plan landing, but unresolved plan-candidate row(s) in scope
      11 x TRUE: merged plan(s) landed in scope; no build event since
  ('anvil:web', '3'): 1 sample point(s); landings in scope=none; unresolved candidates=0
      1 x FALSE: no plan landing and no unresolved candidate in scope
  ('anvil:web', '3.1'): 1 sample point(s); landings in scope=none; unresolved candidates=0
      1 x FALSE: no plan landing and no unresolved candidate in scope
  ('anvil:web', '3.2'): 14 sample point(s); landings in scope=['web:0795', 'web:0804', 'web:0813']; unresolved candidates=2
      4 x FALSE: no plan landing and no unresolved candidate in scope
      10 x TRUE: merged plan(s) landed in scope; no build event since
  ('anvil:web', '3.6'): 13 sample point(s); landings in scope=['web:0896', 'web:0906', 'web:0919', 'web:0929', 'web:0934', 'web:0939']; unresolved candidates=15
      1 x FALSE: no plan landing and no unresolved candidate in scope
      1 x UNKNOWN: no rule-matched plan landing, but unresolved plan-candidate row(s) in scope
      11 x TRUE: merged plan(s) landed in scope; no build event since

--- PROVENANCE ---
provenance: in=1650 out=1650 dropped=0 (harness.load(); no tier filter — Q18 samples every iteration boundary regardless of tier)
provenance: in=1650 out=1650 dropped=0 (cluster-queue-intermediate.json reused verbatim: 7 raw lanes, every record present)
provenance: in=1650 out=1650 dropped=0 (raw lanes folded into 4 paired lanes via intermediate 'pairing' (ledger-local+runner->mobo:local, ledger-web->mobo:web); no record dropped)
provenance: in=1650 out=178 dropped=1472 (sample points = every iteration boundary in the intermediate (177) + the single ORCHESTRATE record)
```

---

## 5. Provenance

```text
provenance: in=1650 out=1650 dropped=0 (harness.load(); no tier filter — Q18 samples every iteration boundary regardless of tier)
provenance: in=1650 out=1650 dropped=0 (cluster-queue-intermediate.json reused verbatim: 7 raw lanes, every record present)
provenance: in=1650 out=1650 dropped=0 (raw lanes folded into 4 paired lanes via intermediate 'pairing' (ledger-local+runner->mobo:local, ledger-web->mobo:web); no record dropped)
provenance: in=1650 out=178 dropped=1472 (sample points = every iteration boundary in the intermediate (177) + the single ORCHESTRATE record)
```

---

## 6. Data-limit notes — what dropped out, and what it cost

**Surviving n per group.** No record was dropped: all 1650 enter the paired
ordering (mobo:local 372, mobo:web 244, anvil:local 633, anvil:web 401). The
178 sample points are the 177 iteration boundaries the intermediate defines plus
`web:0816`; the remaining 1472 records are not sample points but every one of
them still moves the queue and the plan state.

**Limit 1 — "unbuilt slices" has no named field (the plan's own words).**
Realised exactly as stated. There is no slice field, no slice id family (the
corpus's id families are OD, BL, R, ESC, F, V, S, RN, C), and the string
"slice" appears in only 2 of 1650 records, both mobo prose. Slice state had to
be derived as *plan landed AND no build event since*, which makes it a
**plan-level**, not a slice-level, reading: the query can say a merged plan had
**no code built against it**, not that *some* of its slices were built and
others were not. That distinction is unrecoverable from these inputs.

**Limit 2 — round 3.2 plan content survives only on a ledger branch.** Confirmed
against git, not assumed: the only surviving `docs/plans/oracle/*` additions in
`grimsverk-anvil` are four commits from 13:25–16:28Z (round 3.6), and
`origin/run/web` was force-rebuilt at 13:00:38Z. Round 3.2's three plan
landings are therefore known **only** through the ledger `raw` prose (rule
PM-A2), giving them a strictly weaker evidence basis than mobo's PM-M landings
(which read a real `files_touched` list) or anvil's PM-A1 landings (which read a
real merge-commit branch name). All three PM-A2 rows are `evidence_tier`
reconstructed.

**Limit 3 — the anvil side is weakened, quantified.** `files_touched` is null on
all 1034 anvil records and `is_plan_merge` is False on all of them by the
intermediate's own rule, so **every** anvil plan landing in this query comes
from a substitute rule I wrote. 32 of the 39 anvil rows the intermediate flags
as plan-merge candidates remain unresolvable under both substitutes, and they
are what produces all 37 UNKNOWN slice states. The worst-hit scope is
`anvil:local` round 3.2 — 33 of its 37 sample points are UNKNOWN, i.e. the
lane where H022's mobo/anvil comparison would most want an answer is the lane
where the second conjunct cannot be evaluated at all.

**Limit 4 — `ruling_kind` is null on all 616 mobo rows** (Q08 §1b). Under the
plan-literal QA the mobo queue can never decrement, which is why QA finds only 4
zero-depth points corpus-wide and none of them on mobo. R2 (QB) is the
documented substitute and adds 8 mobo zero-depth points.

**Limit 5 — anvil round 3.2 has no ruling record of any kind.** `is_ruling` and
`ruling_kind`-non-null are both empty over all 53 round-3.2 anvil:web records,
and F1 filings are empty too. Every first-seen OD/BL key opened in that round
stays open under QA/QB for the rest of the round by construction of the fields,
independent of what the run actually did.

**Limit 6 — 74.5% of records have null `iteration`** (Q08 §2), including
`web:0816` itself. The ORCHESTRATE is therefore sampled as an explicit extra
point rather than as an iteration; its nearest preceding boundary is
`('3.2', 13, web:0815)`.

**Limit 7 — QD's mechanical BL-close rule under-closes.** On anvil web 3.2 the
OD-introducing rows do not always co-reference the BL they rule on
(`web:0798` carries only `OD-5`, though the ledger prose says OD-5 rules on
BL-6), so QD leaves `anvil:web:3.2:BL-6` open through iteration 13. The
diagnostic in Section 5 of the raw output prints every round-3.2 OD/BL
reference so this can be checked line by line.

**Limit 8 — repeated `(round, iteration)` pairs on anvil:local** (Q08 §3): its
80 boundaries cover only 41 distinct pairs because three evidence sources
narrate the same iterations. No de-duplication was applied here either, so
anvil:local sample points are over-represented in every count above relative to
distinct iterations.

**Limit 9 — plan-scope reset choice.** Resetting plan state at each anvil round
boundary is a stated judgment (the lane is force-rebuilt each round). The
no-reset sensitivity is reported: TRUE is unchanged at 85, FALSE falls 56 -> 48
and UNKNOWN rises 37 -> 45. It does not change the both-conditions-true count
under any variant.

**Harness gaps noted, not patched.** The harness has no plan-merge, build-event
or first-seen accessor; all three were computed downstream of `harness.load()`
in `q18.py`, reading ids only through `harness.ids_for()`. The distinct-scoped-
key total computed here (549) matches
`cluster-firstseen-intermediate.json`'s independently produced 549 — an
end-to-end check that the paired-lane ordering did not lose or duplicate ids.
