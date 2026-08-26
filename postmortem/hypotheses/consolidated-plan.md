# Consolidated hypothesis inventory and test plan
### grimsverk four-lane run, 19–20 August 2026 — four independent hypothesis documents merged into one test plan

---

## 1. Counts

| | |
|---|---|
| **Hypotheses in, across four input files** | **40** |
| **Hypotheses out, in this plan** | **40** |

Per source file:

| Source file | Agent label used here | Entries |
|---|---|---|
| `hypothesesround2.md` | AGENT-ROUND2 | 11 (H1–H10, plus U1) |
| `hypotheses20260826.md` | AGENT-0826 | 10 (H1–H10) |
| `hypotheses.md` | AGENT-BASE | 10 (H1–H10) |
| `hypothesesopus.md` | AGENT-OPUS | 9 (H1–H9) |
| **Total** | | **40** |

**One judgement call affecting the count, stated openly.** AGENT-ROUND2's file carries ten numbered hypotheses plus a section headed *"U1 — Not submitted as a hypothesis: why a steward files an uncertainty instead of writing a plan"*. Its author explicitly declined to submit it. Because the instruction is that nothing may be dropped, it is carried as **H011**, tagged BLOCKED and UNFALSIFIABLE, with its author's disclaimer quoted in full. If you prefer the count read as "39 hypotheses plus 1 carried question", the entries below are unchanged either way — but the number stated in both boxes above must stay equal, so it is counted.

---

## 2. Conventions used

**Verbatim.** Claims, CONFIRMS IF and FALSIFIES IF conditions are reproduced word for word. Only whitespace has been reflowed (the source files hard-wrap at ~80 characters). Nothing was tightened, corrected or clarified — including where an author's grammar, threshold or cross-reference is awkward.

**Which text the inventory table carries.** Each author supplied a one-line claim in their own summary table; that line is what appears in the inventory column, verbatim. H011 has no table row, so its section heading is used. The full CLAIM paragraph for every hypothesis appears in the test plan in section 4.

**Grouping rule applied in step 2** (stated so you can audit the grouping rather than trust it): two hypotheses share a query group only when a single pass over the **same rows**, under the **same filter**, with the **same grouping key**, answers both — even if the two authors then read different aggregates off that one pass. If a hypothesis needs additional rows, an extra join, a different grouping key, or a field the other does not touch, it gets its own group. Where the call was close, both are separate and the case is recorded in Appendix A for you to overrule.

**Tag scoping.** SOLO and CONVERGENT are judged on the substance of the assertion across the four agents, *not* on the query grouping. Two agents can assert the same thing and still need two different queries (that is most of this document); one agent can assert something nobody else did and share a query with them.

**SHARP vs UNFALSIFIABLE.** SHARP means the FALSIFIES IF names a concrete numeric or structural outcome that the stated data collection can reach. A falsifier that is concrete but waits on a named collection step is SHARP **and** BLOCKED, not UNFALSIFIABLE. UNFALSIFIABLE is reserved for a falsifier that is missing, circular, or that no reachable collection can satisfy.

---

## 3. Inventory (step 1) — input order, 40 rows

| id | source | claim (verbatim, author's own one-line form) | scope | testability | confidence |
|---|---|---|---|---|---|
| H001 | AGENT-ROUND2 H1 | One superseded decision id accounts for the majority of mobo local STEWARD dispatches | EXPERIMENT | testable now | high |
| H002 | AGENT-ROUND2 H2 | mobo local STEWARD dispatches almost never emit a plan artifact, so the STEWARD→PLAN edge never gets its precondition | EXPERIMENT | testable now | medium |
| H003 | AGENT-ROUND2 H3 | mobo local's 29% WAIT is a handful of very long gaps, not many short check polls | EXPERIMENT | testable now | medium |
| H004 | AGENT-ROUND2 H4 | The three-strikes counter is not a bound: PR #133 consumed ≥4 fix dispatches | EXPERIMENT | testable now | medium |
| H005 | AGENT-ROUND2 H5 | The single ORCHESTRATE sits inside anvil web's unprotected-base window and follows a collapse in merge latency | EXPERIMENT | after check-run timing | medium |
| H006 | AGENT-ROUND2 H6 | ORCHESTRATE is gated on a zero-length uncertainty queue; iteration 13 is the only zero-queue iteration in the corpus | TEMPLATE | testable now | medium |
| H007 | AGENT-ROUND2 H7 | Uncertainty amplification ≥ 1.0 — each ruling spawns at least one new uncertainty, so the design layer has no fixed point | TEMPLATE | testable now | medium |
| H008 | AGENT-ROUND2 H8 | Steward productivity decays against accumulated oracle prose — run length is self-limiting regardless of budget | TEMPLATE | testable now | low |
| H009 | AGENT-ROUND2 H9 | Id allocation is not lane-scoped; every BL/OD collision falls inside a concurrent-activity window | TEMPLATE | testable now | high |
| H010 | AGENT-ROUND2 H10 | Reconstructed-tier sampling over-represents whichever phase has the longest events; anvil web's ORACLE 72% is partly an artifact | TEMPLATE | testable now | medium |
| H011 | AGENT-ROUND2 U1 | Not submitted as a hypothesis: why a steward files an uncertainty instead of writing a plan | not labelled by author (stated as outside the ten) | "untestable with this dataset" | not labelled by author |
| H012 | AGENT-0826 H1 | ORCHESTRATE is reachable only when zero oracle decisions lack a landed plan; that count hit zero exactly once | TEMPLATE | testable now | medium-high |
| H013 | AGENT-0826 H2 | Oracle iterations mint new ids faster than steward iterations retire them, so the unplanned queue never empties on a real project | TEMPLATE | testable now | medium |
| H014 | AGENT-0826 H3 | Anvil web 3.2 is the only round that ruled every seeded bait before its end; bait exhaustion opened the door | EXPERIMENT | testable now | low |
| H015 | AGENT-0826 H4 | Oracle prose per ruling grows with the cumulative size of the design layer it reads | TEMPLATE | testable now | low-medium |
| H016 | AGENT-0826 H5 | Per-PR merge latency has a fixed floor uncorrelated with diff size, so WAIT scales with PR count, not content | TEMPLATE | testable now | medium-high |
| H017 | AGENT-0826 H6 | ≥50% of mobo-local STEWARD wall clock references the OD-5 / R1001 supersession id | EXPERIMENT | testable now | high |
| H018 | AGENT-0826 H7 | The longest WAIT gaps are checks that never reported, not checks that ran slowly | TEMPLATE | after check-run timing | low |
| H019 | AGENT-0826 H8 | The anvil web 72% ORACLE share is partly an artifact of reconstructed-tier timestamps | EXPERIMENT | testable now | low |
| H020 | AGENT-0826 H9 | A HIGH verdict on a BL filing multiplies downstream events ≥2× versus non-HIGH filings | TEMPLATE | testable now | low-medium |
| H021 | AGENT-0826 H10 | The single ORCHESTRATE happened because the base was ungated from ~09:30, draining the plan queue ~10× faster than any gated round could | EXPERIMENT | testable now | medium |
| H022 | AGENT-BASE H1 | ORCHESTRATE fired at the only iteration where the decision queue was empty AND a merged plan had unbuilt slices | TEMPLATE | now | medium-high |
| H023 | AGENT-BASE H2 | The ungated-merge window bought the ~17 min that let iteration 13 start before the 10:49 stop | EXPERIMENT | after check-run timing | medium |
| H024 | AGENT-BASE H3 | "Zero product code" is partly a teardown artifact: PR #30 merged product source that force-rebuilds erased | EXPERIMENT | now | medium |
| H025 | AGENT-BASE H4 | ≥50% of mobo-local STEWARD wall clock went to repeat dispatches of an already-dispatched id that added no plan file | TEMPLATE | now | high |
| H026 | AGENT-BASE H5 | Every queue-zero moment except anvil-web round 3.2 was refilled with a new HIGH item within 2 iterations | TEMPLATE | now | medium |
| H027 | AGENT-BASE H6 | >90% of dispatches carry exactly one OD/BL id even when queue depth ≥3 — no batching exists | TEMPLATE | now | high |
| H028 | AGENT-BASE H7 | Worker exit codes are degenerate: ≥90% of failures are exit 1 across ≥3 distinct failure kinds | TEMPLATE | now | high |
| H029 | AGENT-BASE H8 | Worker duration grows with cumulative oracle prose: last-quartile oracle workers run ≥1.5× first-quartile | TEMPLATE | now (mobo local only) | low-medium |
| H030 | AGENT-BASE H9 | Round length was set by the release cadence, not by defects: ≥75% of operator-ended rounds ended <60 min after a new release | EXPERIMENT | now, with the release-timestamp list joined in | medium-high |
| H031 | AGENT-BASE H10 | Web phase shares are reconstruction artifacts: check-run anchors will move anvil-web ORACLE share by ≥10 points | EXPERIMENT | after check-run timing | low |
| H032 | AGENT-OPUS H1 | Uncertainty branching factor ≥ 1.0 per plan-writing dispatch | Template | testable now | high |
| H033 | AGENT-OPUS H2 | Steward wall clock is dominated by repeat dispatches on the same OD | Template | testable now | medium-high |
| H034 | AGENT-OPUS H3 | The same OD produces plan-or-question stochastically across dispatches | Template | testable now | medium |
| H035 | AGENT-OPUS H4 | Oracle bytes per ruling grow with ruling ordinal | Template | testable now | medium |
| H036 | AGENT-OPUS H5 | Over a quarter of wall clock has no worker running | Template | testable now | medium |
| H037 | AGENT-OPUS H6 | The single ORCHESTRATE followed the only plan that filed zero uncertainties | Experiment | testable now | medium-low |
| H038 | AGENT-OPUS H7 | Iteration 13 is the deepest uninterrupted iteration any round reached | Experiment | testable now | medium |
| H039 | AGENT-OPUS H8 | Anvil rounds re-derive the same rulings; cumulative progress ≈ 0 | Experiment | untestable with this data | medium-high |
| H040 | AGENT-OPUS H9 | Reconstructed tier under-samples short phases, inflating ORACLE share | Experiment (measurement) | testable now | low-medium |

**Total: 40. This number is fixed from here on.**

---

## 4. Test plan (step 4) — 35 query groups

Ordered by how many hypotheses each group resolves, most first; single-hypothesis groups follow in id order, with the groups blocked on uncollected data last.

Four lanes are referenced throughout: **anvil local**, **anvil web** (grimsverk-anvil), **mobo local**, **mobo web** (find_best_mobo). mobo local is the only recorded-tier lane.

### Q01 — Tier-conditioned event density and phase-share recomputation — bears on 3 hypotheses

**Reads:** `evidence_tier`, `phase`, `lane`, `timestamp_utc`, `iteration`, derived inter-event intervals.

**Filter / computation:** one pass over all events, grouped by `(lane, phase, evidence_tier)`. From that one grouping emit: (a) inter-event interval distribution and events-per-hour per tier; (b) phase share by wall clock, all tiers; (c) phase share by wall clock, restricted to `evidence_tier` = derived; (d) phase share by event count; (e) phase share by distinct `iteration` in which each phase appears; (f) distinct phases per iteration, recorded vs reconstructed.

**Lanes / repos:** all four lanes. The headline number under attack (72% ORACLE) is anvil web. The density comparison for AGENT-OPUS's version is restricted to find_best_mobo (recorded local vs reconstructed web, same day, same repository).

**Data limits — partial:** 48% of anvil records have no parsed timestamp, so every wall-clock and interval figure for the anvil runs on the surviving half; anvil web has **no recorded tier at all**, so no within-lane recorded-vs-reconstructed comparison is possible there; the web lanes have no machine driver log in either repo. Event-count and distinct-iteration shares survive the missing timestamps and are the only fully-populated readings.

#### H010 — AGENT-ROUND2 H10 — `CONVERGENT` `CONTESTED` `SHARP`

**CLAIM.** Mean inter-event interval on `evidence_tier` = reconstructed records is at least 5× that on recorded records, and recomputing anvil web's phase mix by event count rather than by wall clock puts ORACLE at or below 60% — materially below the stated 72%.

**CONFIRMS IF.** Reconstructed inter-event intervals ≥ 5× recorded ones, and ORACLE's event-count share ≤ 60%, and reconstructed lanes show fewer distinct phases per iteration than recorded ones.

**FALSIFIES IF.** ORACLE's event-count share is within 5 points of 72%, or the two tiers' interval distributions are comparable, or distinct-phases-per-iteration is equal or higher in the reconstructed lanes.

*Notes.* CONVERGENT with H019, H031, H040 — four agents independently distrust the 72%. Per the standing instruction, treat that agreement as weak evidence: all four read the same published 72% and the same tier caveat, so this is very likely shared assumption rather than four independent observations. This hypothesis is the only one of the four that proposes **distinct-phases-per-iteration** as a discriminator; that clause exists nowhere else and must not be dropped when the query is written. CONTESTED on testability — see the quotes under H031.

#### H019 — AGENT-0826 H8 — `CONVERGENT` `CONTESTED` `SHARP`

**CLAIM.** Recomputing anvil-web phase shares using only `evidence_tier` = derived events (commit-dated) drops the ORACLE share by more than 15 percentage points relative to the published 72%, because reconstructed-tier prose timestamps bracket long untimed spans and assign them to the oracle phase.

**CONFIRMS IF.** ORACLE share (derived-only) ≤ 57%, and reconstructed-tier events carry a disproportionate share of ORACLE wall clock.

**FALSIFIES IF.** ORACLE share is stable within 5 points across tiers — then the 72% is real and the tier mix is innocent.

*Notes.* CONVERGENT (weak evidence, as above). Distinct from H010 in the cut it makes: **derived-only wall clock**, not event count. The two can disagree — an event-count share of 58% with a derived-only wall-clock share of 65% confirms H010 and falsifies H019 simultaneously. Both readings must be emitted. CONTESTED on testability: AGENT-0826 writes *"Testable now — this is exactly what `evidence_tier` exists for"*; AGENT-BASE writes of the same measurement problem *"Not testable now: the web lanes have no machine log and 48% of anvil records have no parsed timestamp, so there is currently no ground truth to drift against"*. Not resolved here.

#### H040 — AGENT-OPUS H9 — `CONVERGENT` `CONTESTED` `SHARP`

**CLAIM.** Reconstructed-tier records have at least 3× fewer events per hour than recorded-tier records covering the same repository and period, and the over-representation falls on short phases — so anvil web's 72% ORACLE share is inflated relative to what a driver log would have shown.

**CONFIRMS IF.** Density differs by ≥ 3×, **and** the ORACLE share moves by ≥ 10 percentage points when restricted to recorded tier.

**FALSIFIES IF.** Density is within 1.5×, or the phase shares move by < 3 points. The reconstruction would then be faithful enough to compare lanes directly.

*Notes.* CONVERGENT (weak evidence). Its density threshold (3×) differs from H010's interval threshold (5×) and its share threshold (10 points) differs from both H010's (≤60% absolute) and H019's (≤57% absolute) — three different falsifiers on one query, all preserved. Its author states the second half cannot be run where it matters: *"The share-comparison half cannot be run within the anvil web lane, which has no recorded tier at all — so a null result there is uninformative and must be reported as unknown rather than as confirmation of fidelity."* Honour that: a null must be reported as unknown, not as a falsification.

---

### Q02 — mobo-local STEWARD events grouped by `ids_referenced` — bears on 2 hypotheses

**Reads:** `lane`, `phase`, `event_class` / `worker_role`, `ids_referenced`, `gap_seconds`, `pr_number`.

**Filter / computation:** `lane` = mobo local, `phase` = STEWARD (dispatch events / `worker_role` = steward). One GROUP BY `ids_referenced`, emitting per id: dispatch count and its share of all STEWARD dispatches; sum of `gap_seconds` and its share of STEWARD wall clock; the fraction of that id's dispatches carrying a null `pr_number`. Rank by both measures.

**Lanes / repos:** mobo local only (find_best_mobo).

**Data limits — runnable in full:** mobo local is the recorded tier and is exactly where `gap_seconds` is populated; the ~73% null rate on mobo records falls on the other lane. If OD-5 or R1001 turn out to be ESC-class ids they will not resolve against the register, but this query needs id *appearances*, not resolution.

#### H001 — AGENT-ROUND2 H1 — `CONVERGENT` `SHARP`

**CLAIM.** In the find_best_mobo local lane, a single value of `ids_referenced` appears on more than half of all STEWARD-phase worker dispatches, and those dispatches carry a null `pr_number`.

**CONFIRMS IF.** The modal id holds ≥ 50% of STEWARD dispatches, and ≥ 80% of those dispatches have null `pr_number`.

**FALSIFIES IF.** The modal id holds < 25% of dispatches, or five or more distinct ids each hold > 10%, or the modal id's dispatches mostly carry a non-null `pr_number` (in which case the steward was producing work and something downstream discarded it).

*Notes.* Count-weighted and id-agnostic: it asks which id is modal, not whether a named id dominates. CONVERGENT with H017, H025, H033 (four agents on "mobo steward time is concentrated") — weak evidence, and note that the four disagree on the *unit* (dispatch count, wall clock, repeat status, round scope), which is why they occupy four query groups. Inconclusive band: a modal share between 25% and 50% neither confirms nor falsifies.

#### H017 — AGENT-0826 H6 — `CONVERGENT` `SHARP`

**CLAIM.** ≥ 50% of mobo-local STEWARD wall clock (sum of `gap_seconds` on recorded-tier steward events) is on events whose `ids_referenced` include OD-5 or R1001, and no other single id class reaches 20%.

**CONFIRMS IF.** OD-5/R1001 ≥ 50% share; runner-up < 20%.

**FALSIFIES IF.** Steward time is spread (top id < 30%) — then the loop was breadth, not a single blocker, and a terminal-classification fix would not have saved the day.

*Notes.* Time-weighted and id-specific: it names OD-5 / R1001 in advance. H001 and H017 can diverge — a named id could hold 55% of wall clock while a different id is modal by count, or the modal id could be one this hypothesis did not name, which falsifies H017 while confirming H001. Report both rankings, not one. Inconclusive band: a top-id share between 30% and 50%.

---

### Q03 — Oracle ruling size against position in the ruling sequence — bears on 2 hypotheses

**Reads:** `ruling_kind` (non-null), `oracle_bytes_added`, `timestamp_utc`, `lane`, repository.

**Filter / computation:** ruling events only. Order by `timestamp_utc` within lane and within repository; assign each ruling an ordinal and a running sum of prior `oracle_bytes_added`. From that one series emit: Spearman ρ of each ruling's bytes against the prior cumulative sum; first- vs last-quartile mean; first- vs last-tercile mean; the sign of the slope per repository. (A running sum of positive values is strictly increasing in ordinal, so the rank correlation against cumulative bytes and against ordinal are the same statistic — which is why these two hypotheses share one query despite naming different x-variables.)

**Lanes / repos:** both repos, all lanes. mobo has 14 rulings, per both authors; the anvil count is unknown to them.

**Data limits — partial:** ordering rulings in anvil rounds depends on timestamps that 48% of anvil records lack; the anvil half of the slope-sign test may run on too few dated rulings to report. AGENT-0826 asks for a restriction to recorded/derived tiers where possible.

#### H015 — AGENT-0826 H4 — `SHARP`

**CLAIM.** Within each lane, `oracle_bytes_added` per ruling correlates positively (Spearman ρ ≥ 0.5) with the cumulative oracle bytes already present at ruling time — each ruling re-reads and cross-cites the growing design layer and grows accordingly.

**CONFIRMS IF.** ρ ≥ 0.5 in mobo local (the lane with the cleanest timing) and the last-quartile mean ruling size ≥ 2× the first-quartile mean.

**FALSIFIES IF.** ρ ≤ 0.2, or ruling size is flat or declining over the day.

*Notes.* Raised by two agents (with H035), which is not CONVERGENT under the ≥3 rule. Quartiles, per lane, with a ρ threshold. Inconclusive band: 0.2 < ρ < 0.5.

#### H035 — AGENT-OPUS H4 — `SHARP`

**CLAIM.** Within a repository, `oracle_bytes_added` per ruling rises with the ruling's ordinal: the last third of rulings average at least 1.5× the bytes of the first third.

**CONFIRMS IF.** Last-tercile mean ≥ 1.5× first-tercile mean in mobo, and the sign of the slope is positive in the anvil too.

**FALSIFIES IF.** Ratio ≤ 1.1, or the slope is negative in either repository.

*Notes.* Terciles, per **repository** (not per lane), with a 1.5× threshold and an added cross-repository sign condition that H015 does not have. A mobo result of 1.7× with a negative anvil slope confirms H015's quartile clause and falsifies H035 outright. Both aggregations must be emitted from the one pass. Inconclusive band: ratio between 1.1 and 1.5.

---

### Q04 — Check-run join on anvil web round 3.2: merge times against review start/conclusion — bears on 2 hypotheses `BLOCKED`

**Reads:** per-PR check-run start and conclusion timestamps (**not yet collected**), joined on `pr_number` to PR-open and merge events; `iteration`; `lane` = anvil web; `round` = 3.2.

**Filter / computation:** for every round-3.2 PR, pair its open, merge, review-start and review-conclusion times. From that one joined table emit: the earliest PR whose merge precedes its required check's conclusion, and its timestamp against 10:24:29Z; open→merge medians for the five PRs preceding 10:24:29Z and for the protected window; per-PR avoided wait = (review completion − merge time) where merge preceded completion, summed over iterations 6–12; the comparison of that sum against the 10:24:29Z → ~10:49Z margin.

**Lanes / repos:** anvil web, round 3.2 only.

**Data limits — blocked:** the inputs state check-run timing is not yet collected and the events file carries no per-check completion field. Nothing in this group is runnable today. AGENT-BASE states the constraint directly: *"The events file alone has merge-derived timestamps but not review start/completion."* Round 3.2 also survives only on a ledger branch, so the PR-side records are reconstructed tier.

#### H005 — AGENT-ROUND2 H5 — `CONVERGENT` `CONTESTED` `SHARP` `BLOCKED`

**CLAIM.** The ORCHESTRATE event at 2026-08-20T10:24:29Z falls strictly inside the interval during which the anvil web base had no enforced required check, and the median open→merge interval for the five PRs immediately preceding it is at least an order of magnitude below the same lane's open→merge median from its protected window.

**CONFIRMS IF.** At least one merge-before-review-conclusion PR exists strictly before 10:24:29Z, and the pre-ORCHESTRATE five-PR median open→merge is ≤ 10% of the protected-window median.

**FALSIFIES IF.** Every round-3.2 merge concluded its required check before merging, or the earliest premature merge postdates 10:24:29Z, or the two open→merge medians differ by less than 3×.

*Notes.* CONVERGENT with H021 and H023 on "the ungated window explains the single ORCHESTRATE" — weak evidence; all three trace to the same ledger note and the same prior API read. CONTESTED on testability: this author says *"testable after check-run timing is collected"*, while AGENT-0826 says of its own version of the claim *"Testable now"* and *"timestamps are derived-tier commit dates — usable"*. Both positions stand; H021 is planned as runnable now in Q17 and this one is not.

#### H023 — AGENT-BASE H2 — `CONVERGENT` `CONTESTED` `SHARP` `BLOCKED`

**CLAIM.** Because the one-PR rule holds the driver in WAIT until the open PR merges, merge latency is on the critical path of every iteration; in round 3.2, seven merges (PRs #23–#28, #30) completed 3–9 s after review start instead of waiting ~2–3 min for review completion, and the summed avoided wait (~15–20 min) exceeds the margin between ORCHESTRATE's start (10:24:29Z) and the run's end (~10:49Z) — i.e., with gates intact, iteration 13 would have started after the stop and no ORCHESTRATE event would exist.

**CONFIRMS IF.** Summed avoided wait ≥ the ~25-minute margin.

**FALSIFIES IF.** Summed avoided wait < the margin (then ORCHESTRATE would have been reached even gated, just later), or merges in the ungated window did not in fact precede review completion.

*Notes.* CONVERGENT (weak evidence). Shares Q04's data collection with H005 but asks a different question of it: H005 asks whether the latency **collapsed** and where the ORCHESTRATE sits relative to the gate window; H023 asks whether the **arithmetic of the saved minutes** clears a 25-minute margin. H005 can confirm while H023 falsifies — that combination means the gate was off and the collapse real, but iteration 13 would have been reached anyway. Note also that H023 names seven specific PRs (#23–#28, #30) and a 3–9 s figure; H005 names none. CONTESTED as under H005.

---
### Q05 — Plan-artifact yield of mobo-local STEWARD dispatches, and the PLAN phase count — H002

**Reads:** `lane`, `phase`, `event_class`, `files_touched`, `file_class`.
**Filter / computation:** `lane` = mobo local, STEWARD dispatches. Count dispatches; count those whose `files_touched` carry a `file_class` indicating a plan document; take the ratio. Separately count records with `phase` = PLAN in that lane.
**Lanes / repos:** mobo local.
**Data limits — runnable in full**, assuming `file_class` is populated on recorded-tier records.

#### H002 — AGENT-ROUND2 H2 — `SOLO` `SHARP`

**CLAIM.** In the find_best_mobo local lane, the ratio of dispatch events whose `files_touched` includes a `file_class` of plan to total STEWARD dispatch events is below 0.10, and `phase` = PLAN appears zero times in that lane.

**CONFIRMS IF.** Ratio < 0.10 and PLAN event count = 0.

**FALSIFIES IF.** Ratio ≥ 0.50 (stewards were writing plans and PLAN still never ran, which points the blame at the detector rather than the worker), or PLAN event count > 0.

*Notes.* SOLO. No other agent asserts that PLAN is **structurally** absent from the lane rather than merely rare, and no other agent's test would notice the difference; H025's plan-file clause is scoped to repeat dispatches only, and H001/H017 do not look at `file_class` at all. This is the only entry whose falsifier splits blame between the worker and the detector. Inconclusive band: a ratio between 0.10 and 0.50.

---

### Q06 — WAIT gap distribution shape, mobo local — H003

**Reads:** `lane`, `phase`, `gap_seconds`.
**Filter / computation:** `lane` = mobo local, `phase` = WAIT, `gap_seconds` non-null. Sort descending; top-5 share of the sum; median; check for unimodality.
**Lanes / repos:** mobo local.
**Data limits — runnable in full:** this is the recorded tier, where `gap_seconds` is populated; the ~73% null rate on mobo records does not bite here.

#### H003 — AGENT-ROUND2 H3 — `SOLO` `SHARP`

**CLAIM.** In the find_best_mobo local lane, the five largest `gap_seconds` values on WAIT-phase records account for more than 60% of total WAIT seconds, and the median WAIT gap is under two minutes.

**CONFIRMS IF.** Top-5 share ≥ 60% and median < 120 s.

**FALSIFIES IF.** Top-5 share < 30%, or the distribution is unimodal with a median above 600 s (uniformly long waits, which would mean the driver was slow everywhere rather than stuck somewhere).

*Notes.* SOLO on the shape question. Three agents touch WAIT (H003 shape, H018 cause, H036 uncovered clock) but only this one asks whether the distribution is heavy-tailed, and only this one is answerable without check-run data. Its result feeds H018's join list (the >600 s gaps) without depending on it. Inconclusive band: top-5 share between 30% and 60%.

---

### Q07 — Fix/repair dispatch count on PR #133 up to the exit-3 record — H004

**Reads:** `pr_number`, `worker_id`, `worker_role`, `timestamp_utc`, `exit_code`, `files_touched`, `phase`.
**Filter / computation:** `pr_number` = 133. Count distinct `worker_id` with a fix/repair `worker_role`, ordered by `timestamp_utc`, up to the record carrying `exit_code` = 3. Inspect the interleaved events' `files_touched` and `phase` for a candidate counter-reset trigger.
**Lanes / repos:** whichever lane carries PR #133 (find_best_mobo, per the ledger discrepancy the author cites).
**Data limits — runnable in full.**

#### H004 — AGENT-ROUND2 H4 — `SOLO` `SHARP`

**CLAIM.** More than three distinct fix/repair worker dispatches targeted `pr_number` = 133 before the run terminated with `exit_code` = 3.

**CONFIRMS IF.** The count is ≥ 4.

**FALSIFIES IF.** The count is exactly 3 (the guard bounds correctly and the ledger's "three" is right), or fewer than 3 (the run stopped on something other than the strike count).

*Notes.* SOLO, and the only hypothesis in the whole corpus that tests whether a **stated cost ceiling actually bounds anything**. No other agent raises the three-strikes counter. Its confirm/falsify partition is complete (≥4, =3, <3), which is rare here. The reset-trigger inspection is a second, non-scoring output of the same query and should be reported even when the count is 3.

---

### Q08 — Filed-minus-ruled uncertainty counter sampled at every iteration boundary — H006

**Reads:** `event_subclass` (uncertainty filed), `ruling_kind`, `ids_referenced`, `lane`, `iteration`, `timestamp_utc`.
**Filter / computation:** per-lane running counter over `timestamp_utc`: increment on uncertainty-filing records, decrement when a record with non-null `ruling_kind` resolves a matching value in `ids_referenced`. Sample at every `iteration` boundary in both repositories.
**Lanes / repos:** all four lanes, both repos.
**Data limits — partial:** most anvil rounds' `DESIGN.oracle.md` did not survive, so a decrement may not resolve to its filing there; the author flags this himself. `iteration` may be null on reconstructed web records (see H038), which would break the sampling points in exactly the lane that matters.

#### H006 — AGENT-ROUND2 H6 — `CONVERGENT` `SHARP`

**CLAIM.** A running per-lane count of filed-minus-ruled uncertainties reaches zero at exactly one iteration boundary across both repositories — anvil web round 3.2, iteration 13 — and is strictly positive at every other iteration boundary.

**CONFIRMS IF.** Counter = 0 at anvil web r3.2 iteration 13 and > 0 at every other iteration boundary in the corpus.

**FALSIFIES IF.** The counter reaches 0 at three or more other iterations that did not produce ORCHESTRATE (emptiness is not sufficient), or the counter is > 0 at iteration 13 itself (emptiness is not necessary — something else let it through).

*Notes.* CONVERGENT with H012 and H022 on "ORCHESTRATE is gated on an empty design queue" — weak evidence; three agents built the same story from the same documented phase order. The three define the queue differently and therefore need three queries: **here** the queue is *uncertainties filed minus ruled*, closed by a ruling; in H012 it is *oracle decisions lacking a landed plan*, closed by a merged plan file; in H022 it is *unruled OD/BL ids* plus a second condition about unbuilt slices. A run where rulings are prompt but plans never land gives counter = 0 here and counter ≥ 1 in Q12 at the same iteration. Note the falsifier's tolerance: **two** other zero-iterations neither confirm nor falsify.

---

### Q09 — New uncertainty ids filed within two iterations after each mobo ruling — H007

**Reads:** `ruling_kind`, `lane`, `iteration`, `ids_referenced`, uncertainty-filing records.
**Filter / computation:** for each record with non-null `ruling_kind` in find_best_mobo, take its lane and iteration; count distinct new values in `ids_referenced` on uncertainty-filing records in the same lane within the next two iterations that appear nowhere earlier in the corpus. Mean across all rulings.
**Lanes / repos:** find_best_mobo, both lanes.
**Data limits — partial:** first-appearance detection is corpus-wide, so it inherits the anvil's id-resolution gaps only insofar as an id appears in both repos; within mobo it is clean. n = 14 rulings, stated by the author as fragile.

#### H007 — AGENT-ROUND2 H7 — `CONVERGENT` `SHARP`

**CLAIM.** In find_best_mobo, the mean number of previously-unseen uncertainty ids filed within two iterations after each ruling event is at least 1.0.

**CONFIRMS IF.** Mean ≥ 1.0.

**FALSIFIES IF.** Mean < 0.7 — at which point 14 rulings should have drained the queue and did not, so the hold-open mechanism is something else (most likely a single unresolvable entry, i.e. H1).

*Notes.* CONVERGENT with H013, H026, H032 on "the design queue refills itself" — weak evidence. The four use **four different denominators**, which is why they are four queries: per **ruling** within a two-iteration window (here); per **ORACLE iteration** against retirements per STEWARD iteration (H013); per **queue-zero crossing** (H026); per **completed STEWARD/PLAN dispatch** (H032). A mean of 1.2 new ids per ruling is compatible with a mean of 0.4 per dispatch if rulings are rare and dispatches are many. Inconclusive band: 0.7 to 1.0. The falsifier's cross-reference "i.e. H1" means AGENT-ROUND2's own H1 = **H001** here.

---

### Q10 — mobo STEWARD `pr_number` yield by quartile of cumulative `oracle_bytes_added` — H008

**Reads:** `lane`, `phase`, `timestamp_utc`, `oracle_bytes_added`, `pr_number`.
**Filter / computation:** order mobo STEWARD dispatch events by `timestamp_utc`; running sum of `oracle_bytes_added` for the lane; assign each dispatch to a quartile of that running sum; compute the non-null `pr_number` rate per quartile.
**Lanes / repos:** find_best_mobo.
**Data limits — partial:** the author notes cumulative bytes and elapsed time are near-collinear in this data, so a positive result cannot separate "prose grew" from "the run got later". That is a confound in the interpretation, not a blocker on the query.

#### H008 — AGENT-ROUND2 H8 — `SHARP`

**CLAIM.** In find_best_mobo, when STEWARD dispatches are ordered by time and binned into quartiles of cumulative `oracle_bytes_added` in the same lane, the fraction of dispatches producing a non-null `pr_number` falls monotonically, and the fourth quartile's rate is less than half the first's.

**CONFIRMS IF.** Rates decline across all four quartiles and Q4 < 0.5 × Q1.

**FALSIFIES IF.** The rates are flat within noise, or Q4 ≥ Q1, or the decline is non-monotonic with Q2 or Q3 as the minimum (which would point at a specific event rather than a gradient).

*Notes.* Raised by two agents in different forms (with H029), so not CONVERGENT. Measures **steward output** (did a PR come out) against accumulated prose; H029 measures **oracle worker duration** against the same x-axis and needs a different role filter and a different y-field. One can confirm while the other falsifies: workers getting slower while still producing PRs. "Flat within noise" is the weakest falsifier clause in this document — no noise threshold is given and the author does not supply one; it is left as written, not repaired.

---

### Q11 — BL/OD id collisions against lane activity windows — H009

**Reads:** `ids_referenced` (BL- and OD- prefixed), issuing `lane`, `timestamp_utc`, `round`.
**Filter / computation:** extract BL/OD ids with issuing lane and timestamp. Find ids issued in both mobo lanes. Build each lane's active windows from first/last event per `round`. For each collided id, test whether both issuance timestamps fall inside a window where both lanes were active.
**Lanes / repos:** find_best_mobo, both lanes.
**Data limits — runnable in full for mobo:** ESC ids do not resolve, but this query needs BL/OD prefixes and issuance timestamps, not register resolution. mobo web is reconstructed tier, so its issuance timestamps are prose-derived and the window boundaries are only as good as that reconstruction — state that in the result.

#### H009 — AGENT-ROUND2 H9 — `SOLO` `SHARP`

**CLAIM.** Every BL/OD id issued in both find_best_mobo lanes was issued by the second lane at a time when the first lane was also active, and no collision exists between ids issued in non-overlapping windows.

**CONFIRMS IF.** 100% of collided ids have both issuances inside a mutually-active window, and zero collisions involve an id first issued while only one lane was running.

**FALSIFIES IF.** Any collided id has its two issuances in non-overlapping activity windows — which promotes the branch-state mechanism over the concurrency mechanism.

*Notes.* SOLO, and it is the only hypothesis in the corpus that names a concrete allocator fix and distinguishes a cheap one (lane prefix or reservation range) from an expensive one (merge-time reconciliation). Nothing else tests id allocation at all. Vacuity risk to report explicitly: if **no** collided ids exist, neither condition fires and the result is "no collisions found", not a falsification — the author's own confidence line asserts collisions exist, which is itself unverified.

---

### Q12 — Plan-less oracle-decision count at every phase-selection event — H012

**Reads:** `event_class` (oracle ruling; PR-merge), `ids_referenced` (OD ids), `file_class` = plan, `phase`, `iteration`, `lane`.
**Filter / computation:** first appearance of each OD id on ruling events, minus OD ids appearing on PR-merge events with `file_class` = plan. At each phase-selection event, compute the open-unplanned count and record the phase actually selected.
**Lanes / repos:** all four lanes.
**Data limits — partial but favourable:** the author argues explicitly that this survives the anvil's missing `DESIGN.oracle.md` because it needs id appearances inside events, not resolution against the register. It does need phase-selection events to be identifiable in the log — if the driver's selection points are not represented as events in the web lanes (no machine driver log), the sampling degrades to iteration boundaries, which is Q08's sampling, and that must be reported as a substitution rather than a result.

#### H012 — AGENT-0826 H1 — `CONVERGENT` `CONTESTED` `SHARP`

**CLAIM.** At every phase-selection event, the driver routed to ORACLE or STEWARD whenever at least one oracle-decision id had no landed plan; the ORCHESTRATE at anvil web round 3.2, iteration 13 (2026-08-20T10:24:29Z) is the only phase selection at which the count of plan-less decision ids was zero.

**CONFIRMS IF.** Count = 0 at anvil web 3.2 iteration 13, and count ≥ 1 at every other phase-selection event in all four lanes.

**FALSIFIES IF.** Any other iteration shows count = 0 yet routed to ORACLE or STEWARD (routing is not queue-emptiness); or count ≥ 1 at the ORCHESTRATE itself (the precondition is imaginary).

*Notes.* CONVERGENT (weak evidence) with H006 and H022; queue defined by **landed plans**, not by rulings. CONTESTED: this hypothesis treats the routing precondition as unverified and provides for it being *"imaginary"*, while AGENT-OPUS states the gating is already established — *"I have read `deliver-phase.sh` and confirmed the precedence order (`WAIT → ORACLE(uncertainties) → ORACLE(evidence) → SETUP → STEWARD → PLAN → ORCHESTRATE → ACCEPTANCE`), so the gating half is a finding, not a hypothesis"* — and AGENT-BASE agrees: *"the phase order is documented behaviour; the 'only once in 1650' uniqueness is the part that can die."* Not resolved here. If AGENT-OPUS is right, this query's second falsifier arm is testing something already known; if AGENT-0826 is right, the other two have built on an unchecked assumption. Run it either way — it costs the same query.

---

### Q13 — Per-iteration mint rate against retire rate in both mobo lanes — H013

**Reads:** `ids_referenced` (OD, BL, R), `phase` (ORACLE, STEWARD), `iteration`, `lane`, merge events with `file_class` = plan.
**Filter / computation:** per mobo lane: first-seen timestamp of each id on ORACLE-phase events; retirement = that id's appearance in a merge event with `file_class` = plan. Compute mint per ORACLE iteration, retire per STEWARD iteration, the ratio, and the running open-count curve.
**Lanes / repos:** mobo local and mobo web.
**Data limits — partial:** mobo web is reconstructed tier with no machine driver log, so its per-iteration attribution is prose-derived; the ratio should be reported per lane, never pooled, so the recorded lane's figure stands alone.

#### H013 — AGENT-0826 H2 — `CONVERGENT` `SHARP`

**CLAIM.** In both mobo lanes, the mean number of first-seen design-layer ids (OD, BL, R) introduced per ORACLE iteration exceeds the mean number of ids retired (last event = plan-landing merge) per STEWARD iteration by a factor ≥ 1.5, and the cumulative open-id count never returns to zero after iteration 1 of any run.

**CONFIRMS IF.** Mint/retire ≥ 1.5 in both mobo lanes and the open-count curve is nowhere zero after the first iteration.

**FALSIFIES IF.** The open count touches zero in any mobo run (then ORCHESTRATE starvation needs another cause — see H1's falsifier arm), or mint ≤ retire on average.

*Notes.* CONVERGENT (weak evidence) with H007, H026, H032. Denominator is the **iteration**, and it counts three id families (OD, BL, R) where H007 counts uncertainties and H032 counts BL only. Retirement here requires a *landed plan merge*; in H007 a ruling suffices. Its falsifier is the strictest of the four — a **single** zero-touch in either mobo lane kills it. The cross-reference "H1's falsifier arm" is AGENT-0826's own H1 = **H012** here. Inconclusive band: mint/retire between 1.0 and 1.5.

---

### Q14 — Bait-id ruling completeness per anvil round — H014

**Reads:** `ids_referenced` on records with non-null `ruling_kind`, `round`, event ordering within round; the seeded bait set (the canned design's finite gap set).
**Filter / computation:** per anvil round, the set of bait-derived ids referenced by rulings, compared against the seed set; check completeness before each round's last event.
**Lanes / repos:** grimsverk-anvil, both lanes, all rounds.
**Data limits — partial:** needs the seed set as an external fixture (the canned design), and most anvil rounds' `DESIGN.oracle.md` did not survive — if the bait ids are only enumerable from those files, this becomes BLOCKED and should be reported as such rather than as an incomplete set. The author notes the ordering-not-clock point in his favour: *"web timing is reconstructed, but this test needs ordering within a round, not clock time"*, which sidesteps the 48% missing-timestamp limit.

#### H014 — AGENT-0826 H3 — `SOLO` `SHARP`

**CLAIM.** Anvil web round 3.2 is the only anvil round in whose events every seeded bait id (the canned design's finite gap set) is referenced by a ruling before the round's final iteration; every other anvil round ended with at least one seeded bait never ruled.

**CONFIRMS IF.** 3.2 reaches the complete set; no other round does.

**FALSIFIES IF.** Anvil web round 3.6 (11 iterations, 12 merged PRs, re-derived OD-1..OD-8) also references the complete bait set yet never orchestrated. I consider this falsification genuinely likely — and if it lands, it kills exhaustion as the mechanism and transfers its weight to H1/H10.

*Notes.* SOLO: no other agent proposes that the anvil measures time-to-exhaust-a-finite-seed rather than steady-state behaviour. If it holds, it bounds what **every** anvil-derived hypothesis in this document can claim about a real project, which makes it worth running early despite its author's low confidence. The author's own document states H14 and H21 are deliberately competing: *"H3 and H10 are deliberately competing; each one's falsifier strengthens the other."* Cross-references "H1/H10" are AGENT-0826's own = **H012 / H021** here.

---

### Q15 — Open-to-merge latency floor against diff size — H016

**Reads:** PR-open and merge events, `pr_number`, `timestamp_utc`, `files_touched` (count), `file_class`, `lane`, `round`.
**Filter / computation:** for every merge event with a `pr_number`, latency from PR-open to merge; regress against `files_touched` count and `file_class`; compare distribution floors across lanes and rounds; compare mobo-local WAIT wall clock against (PR count × median latency).
**Lanes / repos:** all four lanes, all rounds.
**Data limits — partial:** latency comes from event timestamps, so the 48% of anvil records without a parsed timestamp drop out of the anvil floors; the cross-lane floor comparison must state its surviving n per lane. The author states per-check attribution is not required for the claim.

#### H016 — AGENT-0826 H5 — `SOLO` `SHARP`

**CLAIM.** Open-to-merge latency on auto-merged PRs has a floor of roughly 80–120 seconds that does not correlate with diff size (proxy: `files_touched` count) or `file_class` (|ρ| < 0.3), so total WAIT wall clock scales linearly with the number of PRs, not with the amount of content moved.

**CONFIRMS IF.** Floor 80–120s in every lane, |ρ| < 0.3 against size, and mobo-local WAIT wall clock within ±20% of (PR count × median latency).

**FALSIFIES IF.** Latency correlates with size (ρ > 0.5), or floors differ by more than 2× across lanes under the same gating (which would point at checks, not granularity).

*Notes.* SOLO. The only hypothesis arguing that **PR granularity** (one ruling, one amendment, one filing per PR) is itself a top-three cost driver, and the only one whose implied fix is batching at the PR level rather than at the dispatch level (H027 argues batching at the dispatch level, from a different measurement). Shares the open→merge latency derivation with Q17 but groups by PR rather than by round-and-time-window, so the two are separate queries; run Q15 first and Q17 can reuse its latency table.

---

### Q16 — Downstream event count per BL id by initial verdict — H020

**Reads:** `ids_referenced` (BL ids), `verdict`, `ruling_kind`, `timestamp_utc`, merge events with `file_class` = plan.
**Filter / computation:** per BL id, take the initial `verdict` from its first `ruling_kind` event; count subsequent events referencing that id up to its plan-landing merge (or end of data); compare means for HIGH vs non-HIGH.
**Lanes / repos:** all four lanes.
**Data limits — partial:** requires `verdict` to be populated on reconstructed-tier records, which the inputs do not confirm. The author supplies his own guard: *"if either verdict class has < 3 ids, report as insufficient sample rather than a result."*

#### H020 — AGENT-0826 H9 — `SOLO` `SHARP`

**CLAIM.** BL ids whose first filing carries `verdict` = HIGH accumulate at least twice as many subsequent events (rulings, steward dispatches, amendments referencing the id) before their plan lands as BL ids first filed MEDIUM or LOW.

**CONFIRMS IF.** Mean downstream events (HIGH) ≥ 2× mean (non-HIGH), with ≥ 3 ids in each class.

**FALSIFIES IF.** Ratio < 1.3, or HIGH ids actually resolve in fewer events (the route is a shortcut, not a multiplier).

*Notes.* SOLO. The only hypothesis that treats the **verdict field as a cost control** and the only one that puts a number on a claim the mobo web ledger asserted without measuring ("the HIGH route earns its cost"). Nothing else in the corpus reads `verdict`. Inconclusive band: ratio between 1.3 and 2.0.

---

### Q17 — Per-round open→merge latency series and plan-drain rates, round 3.2 split at 09:35Z — H021

**Reads:** `pr_number`, PR-open and merge timestamps (derived-tier commit dates), `round`, `lane`, merge events with `file_class` = plan, `iteration`.
**Filter / computation:** per round, the open-to-merge latency series by `pr_number`; split round 3.2 at 09:35Z and compare medians either side; plan-landing merges per hour per round; for each gated round compute a hypothetical time-to-drain as (plan queue size at each point × gated median latency + observed worker time) and compare against that round's remaining lifetime.
**Lanes / repos:** grimsverk-anvil (round 3.2 and 3.6 named), extended to all rounds for the gated-latency baseline.
**Data limits — partial:** the author asserts derived-tier commit dates are usable for this; the 48% of anvil records with no parsed timestamp will still thin the per-round series, and "observed worker time" for rounds without a driver log is itself reconstructed. Report surviving PR counts per round alongside the medians.

#### H021 — AGENT-0826 H10 — `CONVERGENT` `CONTESTED` `SHARP`

**CLAIM.** From ~09:30Z the round-3.2 base merged PRs without waiting for review (latencies collapse to 11–15s); at that drain rate the plan queue emptied within the round's lifetime, whereas at gated latency (≥ 90s per PR plus review runtime) the queue drain time exceeds the actual duration of every gated round — so no gated round ever reached the H1 precondition, and the only iteration that built code did so under a broken gate.

**CONFIRMS IF.** Round 3.2 post-09:35 median latency ≤ 30s vs ≥ 90s in all gated rounds; its plan-drain rate ≥ 2× anvil web 3.6's; and 3.6's projected drain time exceeds 3.6's actual remaining duration at every point.

**FALSIFIES IF.** Anvil web 3.6, fully gated, drained its plan queue to zero (H1's count reaches 0) and still routed to ORACLE/STEWARD — that kills latency as the binding constraint and moves the cause back into the router (H1) or the seed (H3). Also falsified if 3.2's pre-09:35 and post-09:35 drain rates are indistinguishable.

*Notes.* CONVERGENT with H005 and H023 (weak evidence), but this is the **only one of the three that claims to be runnable today**, which is the CONTESTED point: AGENT-ROUND2 marks the same subject *"testable after check-run timing is collected"* and AGENT-BASE *"Testable after check-run timing is collected"*, while this author writes *"timestamps are derived-tier commit dates — usable"*. Not resolved. Note the dependency the falsifier smuggles in: its first arm requires H012's queue count, so Q12 must run before this falsifier can fire. Cross-references "H1 / H3" are AGENT-0826's own = **H012 / H014** here.

---

### Q18 — Iterations with queue depth zero AND a merged plan with unbuilt slices — H022

**Reads:** `ids_referenced` (OD/BL first-seen minus ids closed by events with `ruling_kind` set), `file_class` = plan with merged `pr_number`, slice/build state, `iteration`, `phase` of the following iteration.
**Filter / computation:** for every detector/iteration event, reconstruct queue depth and plan state; flag iterations where depth = 0 **and** at least one merged plan has unbuilt slices; compare against the phase of the following iteration.
**Lanes / repos:** all four lanes; the author states the mobo side is fully reconstructable and the anvil side is weakened.
**Data limits — partial:** "unbuilt slices" has no named field in the inputs; it must be derived from plan content against subsequent build events, and for round 3.2 the plan content survives only on a ledger branch. Report how each iteration's slice state was determined.

#### H022 — AGENT-BASE H1 — `CONVERGENT` `CONTESTED` `SHARP`

**CLAIM.** The phase detector orders design work strictly ahead of build work, so ORCHESTRATE is reachable only when zero unruled OD/BL ids exist AND at least one merged plan has unbuilt slices; anvil web round 3.2 iteration 13 (10:24:29Z) is the only iteration in 1650 events where both held at once.

**CONFIRMS IF.** Exactly one such iteration exists and it is the ORCHESTRATE one; every other queue-zero iteration lacked a merged unbuilt plan (or vice versa).

**FALSIFIES IF.** Any other iteration satisfied both conditions and went to ORACLE/STEWARD/PLAN/WAIT instead — or iteration 13 itself shows a nonempty queue.

*Notes.* CONVERGENT (weak evidence) with H006 and H012, and the **only one of the three carrying a second conjunct** (a merged plan with unbuilt slices). That conjunct is the entire difference between this and Q08: an iteration with depth 0 and no unbuilt plan falsifies nothing here but falsifies H006. Do not let the extra condition be dropped as redundant when the query is written. CONTESTED on the precedence question — see the three quoted positions under H012.

---

### Q19 — `files_touched` and `file_class` on PR #30 — H024

**Reads:** events with `pr_number` = 30: `files_touched`, `file_class`; alternatively the round-3.2 evidence copy on the anvil web ledger branch via `source_refs`.
**Filter / computation:** classify PR #30's touched files as product/source vs tests/docs/scaffolding.
**Lanes / repos:** anvil web, round 3.2.
**Data limits — partial:** round 3.2 survives only on a ledger branch, so `files_touched` here is likely reconstructed from prose rather than from a diff; if it is null, the author's stated fallback is the evidence copy on the ledger branch. Report which source answered it.

#### H024 — AGENT-BASE H3 — `SOLO` `CONTESTED` `SHARP`

**CLAIM.** The single ORCHESTRATE produced and MERGED product source code (anvil web PR #30, `feat/anvil-convert-batch--run-web`, merged 10:46:44Z), and "zero product source changed on any branch" is true today only because round 3.6's force-rebuild of run/web erased the merge from every surviving branch.

**CONFIRMS IF.** PR #30's `files_touched` include ≥1 file with `file_class` = product/source (not tests, not docs).

**FALSIFIES IF.** PR #30's diff contains only tests, docs, or scaffolding — then the pipeline truly never wrote a line of product code, and the established fact stands unqualified.

*Notes.* SOLO, and the highest-leverage entry in this document by the standing rule about single-agent findings. It attacks a premise the other files build on: AGENT-0826's document is titled *"Testable hypotheses — why four lanes produced zero product code"*, and AGENT-BASE asserts *"the pipeline built once and the test protocol destroyed the evidence"*. CONTESTED on exactly that. If this confirms, the framing of the entire investigation — and any template change aimed at "the pipeline cannot build" — is aimed at a teardown artifact. Cheapest query in the plan; run it first regardless of the ordering above.

---
### Q20 — Repeat vs first-time steward dispatch time share, lane-scoped, all ids — H025

**Reads:** `worker_role` = steward, `ids_referenced`, `timestamp_utc`, `gap_seconds` (dispatch→result), `files_touched`, `file_class`, `lane`.
**Filter / computation:** recorded-tier mobo events; group by `ids_referenced` **within the lane, across rounds**; order by `timestamp_utc` and mark dispatch 2..n as repeats; sum `gap_seconds` for repeats vs firsts; join the `file_class` of each dispatch's outcome.
**Lanes / repos:** mobo local.
**Data limits — runnable in full:** the author notes `gap_seconds` is populated exactly here.

#### H025 — AGENT-BASE H4 — `CONVERGENT` `SHARP`

**CLAIM.** In the mobo local lane, ≥50% of STEWARD-phase wall clock was spent on dispatches whose `ids_referenced` repeat an id already dispatched earlier in the same lane, and ≥90% of those repeat dispatches added zero files of `file_class`=plan.

**CONFIRMS IF.** Repeat-dispatch time ≥50% of steward time AND repeats are ≥90% plan-file-free.

**FALSIFIES IF.** Most steward time sits in first-time dispatches, or repeats regularly produced merged plan files (then re-dispatch was productive retry, not waste).

*Notes.* CONVERGENT (weak evidence) with H001, H017, H033. Distinct from all three in what it measures: **repeat status**, not id identity. A lane where forty distinct ids are each dispatched twice confirms this and falsifies H001 and H017 simultaneously. Distinct from H033 in scope (**lane**-scoped here, across rounds; round-scoped there) and in id family (**all** ids here, `OD-` only there) and in the added plan-file clause. Its falsifier is qualitative in both arms ("most", "regularly") where H033's is a hard 15% — noted, not repaired.

---

### Q21 — Queue zero-crossings and HIGH refills within two iterations — H026

**Reads:** `ids_referenced` first-seen vs closure (`ruling_kind`), `lane`, `iteration`, `event_class` = filing, `file_class` = backlog, `verdict` (HIGH).
**Filter / computation:** per lane, build the queue-depth timeline; find zero-crossings; for each, inspect the ≤2 following iterations for events creating new BL ids, and classify their verdict.
**Lanes / repos:** all four lanes.
**Data limits — partial:** weakened for anvil rounds with unresolved ids; the author's instruction is to *"say so per round rather than skipping"*. Also needs `verdict` on filing records, which the inputs do not confirm is populated on reconstructed rows.

#### H026 — AGENT-BASE H5 — `CONVERGENT` `SHARP`

**CLAIM.** Every time any lane's OD/BL queue reached zero, the next one or two iterations created ≥1 new HIGH-class BL id (planner or steward filing), except anvil web round 3.2 — the only drain that stayed drained long enough to reach a build phase.

**CONFIRMS IF.** All zero-crossings outside anvil-web-3.2 are followed within 2 iterations by ≥1 new HIGH filing.

**FALSIFIES IF.** Any mobo (or anvil non-3.2) queue-zero persisted ≥2 iterations without new filings — then the lanes simply ran out of time, and more hours (not a convergence rule) would have reached building.

*Notes.* CONVERGENT (weak evidence) with H007, H013, H032. Shares Q08's queue-depth timeline but needs a second row set (filing events in the following iterations) and two fields Q08 never touches (`verdict`, `file_class` = backlog), so it is a separate query — see Appendix A.2. **Vacuity risk, report explicitly:** if no non-3.2 zero-crossing exists anywhere in the corpus, neither the confirm nor the falsify condition fires and the correct result is "no zero-crossings to test", which is itself a strong result for H006/H012/H022 and must not be recorded as a confirmation here. Note also the interaction with H013, whose confirm condition asserts the mobo open-count is *nowhere* zero — if H013 confirms, this hypothesis has no mobo zero-crossings to examine at all.

---

### Q22 — `ids_referenced` cardinality histogram crossed with queue depth — H027

**Reads:** `event_class` = dispatch (all `worker_role`s), `ids_referenced` cardinality, reconstructed queue depth at dispatch time, `iteration`.
**Filter / computation:** histogram of `ids_referenced` cardinality over dispatch events; cross-tabulate against reconstructed queue depth at the time of each dispatch.
**Lanes / repos:** all four lanes.
**Data limits — partial:** the depth-conditioned half depends on the same queue reconstruction as Q08/Q12/Q18 and inherits the anvil's id gaps; the plain histogram half is fully runnable. Report the two halves separately.

#### H027 — AGENT-BASE H6 — `SOLO` `SHARP`

**CLAIM.** >90% of worker dispatches reference exactly one OD/BL id in `ids_referenced`, zero dispatches reference three or more, and this holds in iterations where reconstructed queue depth was ≥3.

**CONFIRMS IF.** ≥90% cardinality 1; none ≥3; depth-≥3 iterations show the same distribution.

**FALSIFIES IF.** Multi-id dispatches are common (≥10%), or cardinality rises with queue depth — then the bottleneck is elsewhere and batching already exists.

*Notes.* SOLO. The only hypothesis measuring **dispatch granularity** and the only one whose fix is batching rulings or plans per dispatch. Adjacent to H016 (batching per PR) but measured on a different object entirely — dispatch cardinality vs merge latency — so a confirm on both would name two independent batching levers, not one. The histogram half is one of the cheapest queries here.

---

### Q23 — `exit_code` × `event_subclass` crosstab on worker failures — H028

**Reads:** `exit_code`, `event_subclass`, `worker_id`, `source_ref` text, `evidence_tier`, `lane`.
**Filter / computation:** crosstab `exit_code` against `event_subclass` for worker failure events, across both lanes' local recorded tiers plus web reconstructed rows.
**Lanes / repos:** all four lanes.
**Data limits — partial:** failure subclasses on the web lanes come from prose with no machine driver log, so the "≥3 distinct kinds" count on those rows depends on how the ledger author phrased each failure. Report the crosstab split by `evidence_tier` so the recorded rows can be read alone.

#### H028 — AGENT-BASE H7 — `SOLO` `SHARP`

**CLAIM.** ≥90% of failed worker events carry `exit_code`=1 while their `event_subclass` (or source_ref text) spans at least three mechanically distinct failure kinds (session/usage limit, engine/install death, refusal or blocked action) — i.e., exit code alone cannot separate any two failure classes.

**CONFIRMS IF.** ≥90% of failures are exit 1 AND ≥3 subclasses appear under that one code.

**FALSIFIES IF.** Distinct codes map to distinct subclasses (the field is informative and the driver just ignores it), or failures cluster in a single subclass (degeneracy would then be moot).

*Notes.* SOLO. Nothing else in the corpus examines `exit_code` except H004 (which reads the single value 3 as a terminal marker, not as a taxonomy). This is the only hypothesis about the **driver's retry logic** and the only one whose confirmation implies re-dispatching into an exhausted subscription is a mechanical certainty rather than bad luck — which bears directly on the "a run that burns the week and delivers nothing" failure mode. Cheap query; no queue reconstruction needed.

---

### Q24 — Oracle worker duration by quartile of cumulative oracle bytes — H029

**Reads:** `worker_role` = oracle, `oracle_bytes_added`, `gap_seconds` (dispatch→result), `timestamp_utc`, `lane`, `evidence_tier`.
**Filter / computation:** recorded-tier mobo local events restricted to `worker_role` = oracle; x = running sum of `oracle_bytes_added` before each dispatch; y = `gap_seconds`; compare quartile medians and report the sign of the rank correlation.
**Lanes / repos:** mobo local only — the one lane with recorded `gap_seconds`.
**Data limits — partial by sample size:** n ≈ 14 rulings; the author requires it be reported as a small-n result either way.

#### H029 — AGENT-BASE H8 — `SHARP`

**CLAIM.** In the mobo local lane, oracle-role worker duration (dispatch→result `gap_seconds`) rises with cumulative `oracle_bytes_added` at dispatch time: the median duration of the last quartile (by cumulative bytes) is ≥1.5× the median of the first quartile.

**CONFIRMS IF.** Last-quartile median ≥1.5× first-quartile and correlation positive.

**FALSIFIES IF.** Durations are flat or falling with ledger growth (e.g., later rulings were simply easier), or the correlation is negative.

*Notes.* Raised by two agents in different forms (with H008), so not CONVERGENT. Three fields separate the two: role filter (**oracle** here, steward in Q10), y-variable (**duration** here, `pr_number` yield in Q10), and the implied fix (compaction/handoff artifact here; per-dispatch context budget there). Both could confirm, both could falsify, or they could split; nothing about one predicts the other. Its confound is stated by the author: ruling difficulty is uncontrolled.

---

### Q25 — New BL ids per completed STEWARD/PLAN dispatch, pooled and per lane — H032

**Reads:** `phase` IN ('STEWARD','PLAN'), `event_class` marking a completed dispatch (not a re-entry), `ids_referenced` matching `BL-\d+`, first-appearance-anywhere flag, `lane`.
**Filter / computation:** for each completed STEWARD/PLAN dispatch, count BL ids whose first appearance anywhere in the dataset is that event. Mean per dispatch, pooled and per lane.
**Lanes / repos:** all four lanes, pooled and separately.
**Data limits — partial:** distinguishing a completed dispatch from a re-entry requires `event_class` semantics the inputs do not spell out; on reconstructed web rows this distinction may not exist and those lanes' per-lane means may be unreportable, which matters because the confirm condition requires ≥0.8 in **each of the four lanes**.

#### H032 — AGENT-OPUS H1 — `CONVERGENT` `CONTESTED` `SHARP`

**CLAIM.** Pooled across all four lanes, the mean number of *newly created* `BL-` ids per completed STEWARD or PLAN dispatch is ≥ 1.0 — the queue that gates ORCHESTRATE grows at least as fast as the work that drains it.

**CONFIRMS IF.** Pooled mean ≥ 1.0, and ≥ 0.8 in each of the four lanes individually.

**FALSIFIES IF.** Pooled mean < 0.7, **or** find_best_mobo local alone < 0.5. If mobo local's branching factor is low, its 53% STEWARD share cannot be queue-refill driven and H2 must carry the whole explanation.

*Notes.* CONVERGENT (weak evidence) with H007, H013, H026; denominator is the **completed dispatch**, and it counts **BL ids only**. CONTESTED: this author states the precedence gating is already established fact rather than hypothesis — quoted in full under H012 — which AGENT-0826's H012 falsifier arm treats as possibly *"imaginary"*. Not resolved. The cross-reference "H2" is AGENT-OPUS's own H2 = **H033** here. Inconclusive band: pooled mean between 0.7 and 1.0.

---

### Q26 — Repeat-OD rate within (lane, round) for steward dispatches — H033

**Reads:** `phase` = STEWARD, `lane`, `round`, `ids_referenced` (`OD-\d+` only), `gap_seconds`.
**Filter / computation:** group by `(lane, round)`; extract OD ids; count dispatches whose OD id appeared in an earlier dispatch **of that round**; weight by `gap_seconds` for the wall-clock half.
**Lanes / repos:** mobo local for the thresholds; the grouping key admits all lanes, but the wall-clock half only means anything where `gap_seconds` is populated.
**Data limits — partial:** `gap_seconds` is null on ~73% of mobo records, which confines the wall-clock half to mobo local; the repeat-**rate** half survives on event ordering alone and can be reported more widely.

#### H033 — AGENT-OPUS H2 — `CONVERGENT` `SHARP`

**CLAIM.** More than 40% of STEWARD dispatches in the mobo local lane name an `OD-` id that an earlier STEWARD dispatch in the same round already named, and those repeats account for more than 40% of STEWARD wall clock.

**CONFIRMS IF.** Repeat rate > 40% and repeat wall-clock share > 40%.

**FALSIFIES IF.** Repeat rate < 15%. That would mean the steward phase was first-touch work throughout, and 53% is the honest cost of planning a real backlog rather than a defect.

*Notes.* CONVERGENT (weak evidence) with H001, H017, H025. **Round**-scoped where H025 is lane-scoped: a lane that re-dispatches the same OD once per round across three rounds counts as three first-touches here and as two repeats there. Also `OD-` only, where H025 takes all ids. Thresholds differ from H025 in both arms (40%/40% vs 50%/90%). Wide inconclusive band: a repeat rate between 15% and 40% resolves nothing. Note this hypothesis has no TESTABILITY line in its source document — its author omitted the field; the inventory row reports the summary-table value.

---

### Q27 — OD ids with divergent outcome classes across dispatches — H034

**Reads:** `phase` = STEWARD completion events, `files_touched` (`docs/plans/` vs `docs/BACKLOG.md`), `file_class`, `ids_referenced` (OD ids), `lane`, `round`, `source_ref` (template version).
**Filter / computation:** classify each steward completion as plan (any path under `docs/plans/`) or backlog (only `docs/BACKLOG.md`); group by OD id across lanes and rounds; find ids carrying both classes; cross-check the template version in play from `source_ref`.
**Lanes / repos:** all four lanes, across rounds.
**Data limits — partial:** the clean pair the author has in mind sits in anvil rounds whose lane branches are gone, so `files_touched` there is prose-derived; a null `files_touched` on those rows makes the id unclassifiable and must be reported as unknown rather than as same-class.

#### H034 — AGENT-OPUS H3 — `CONTESTED` `SHARP`

**CLAIM.** At least one `OD-` id dispatched to a steward more than once — across lanes or rounds — has divergent outcomes: at least one dispatch writes a file under `docs/plans/`, and at least one writes only a `docs/BACKLOG.md` filing, with no template-version difference that explains it.

**CONFIRMS IF.** ≥ 1 OD id shows both outcome classes at the same or adjacent template version.

**FALSIFIES IF.** Every OD id that appears more than once produces the same outcome class every time. The plan-or-ask decision would then be a deterministic function of the decision's content, and run variance must come from elsewhere.

*Notes.* CONTESTED against H011, which is the same phenomenon declared untestable by AGENT-ROUND2. AGENT-OPUS: *"TESTABILITY. testable now."* AGENT-ROUND2, on the same divergence: *"Why it is untestable with this data. The event log records no worker prompt or response content; `worker_id` is an identifier, not a transcript."* Both stand. They are not in fact the same question — H034 asks whether divergence **occurred** (answerable from outcome classes), H011 asks **why** (needs prompts) — but the two authors disagree about whether the observable half is worth calling testable, and one of them therefore submitted no falsifier. If H034 confirms, the stakes named by both authors follow: every single-run comparison in this experiment (web vs local, version A vs B) loses most of its evidential value.

---

### Q28 — Worker-interval coverage of run wall clock, mobo local — H036

**Reads:** `worker_id` on dispatch and result events, `timestamp_utc`, `gap_seconds`, `evidence_tier`, run start/stop events, `lane`.
**Filter / computation:** recorded-tier mobo local events; reconstruct worker intervals from dispatch/result pairs carrying `worker_id`; sum wall clock not covered by any interval; divide by the run's start-to-stop span. Report per run, not pooled.
**Lanes / repos:** mobo local, per run (three runs, per the author).
**Data limits — partial:** the author states check-run timing would sharpen this and that without it the estimate is coarse, but that the 25%/10% split is still decidable. Some WAIT intervals overlap CI, which the query cannot see today.

#### H036 — AGENT-OPUS H5 — `SOLO` `SHARP`

**CLAIM.** In find_best_mobo local — the only lane with recorded-tier `gap_seconds` — more than 25% of total run wall clock falls inside gaps during which no `worker_id` was active.

**CONFIRMS IF.** > 25% uncovered in at least two of the three mobo local runs.

**FALSIFIES IF.** < 10% uncovered. The loop would then be worker-bound, and the WAIT share is genuine work rather than idling.

*Notes.* SOLO. It is the only hypothesis that measures **dead air directly** rather than inferring it from phase labels: H003 asks about the shape of WAIT gaps and H018 about their cause, but both take the WAIT label at face value, whereas this one measures the complement of worker activity regardless of phase. A lane could show 29% WAIT and 5% uncovered clock (workers running through WAIT) or 29% WAIT and 40% uncovered (idling outside WAIT too); nothing else in the plan would distinguish those. Per-run reporting is part of the hypothesis, not a presentation choice. Inconclusive band: 10% to 25%.

---

### Q29 — New-BL count on the plan-producing event preceding ORCHESTRATE, against all plan-producing events — H037

**Reads:** `iteration`, `phase` IN ('STEWARD','PLAN'), `files_touched` (`docs/plans/`, `docs/BACKLOG.md`), `ids_referenced` (BL ids, first-seen), `lane` = anvil web, `round` = 3.2.
**Filter / computation:** order anvil web round 3.2 events by `iteration`; take the last event before iteration 13 with a `files_touched` entry under `docs/plans/`; test whether `docs/BACKLOG.md` is among its `files_touched` and whether any BL id in its `ids_referenced` is first-seen. Run the same computation for every other plan-producing event in the corpus and compare.
**Lanes / repos:** anvil web 3.2 for the target event; all four lanes for the comparison population.
**Data limits — partial, possibly blocking:** round 3.2 survives only on a ledger branch, so `evidence_tier` for these records is likely reconstructed and `files_touched` may be prose-derived. The author's instruction is explicit: *"If `files_touched` is null for that event, this becomes untestable and should be reported as such rather than inferred from the ledger's wording."*

#### H037 — AGENT-OPUS H6 — `SOLO` `SHARP`

**CLAIM.** The plan-producing event immediately preceding the ORCHESTRATE at `2026-08-20T10:24:29Z` created **zero** new `BL-` ids, and it is the only plan-producing event in all 1650 records to do so — or one of no more than two.

**CONFIRMS IF.** That event filed zero new BL ids, **and** ≥ 80% of all other plan-producing events filed at least one.

**FALSIFIES IF.** It filed one or more new BL ids, **or** more than five other plan-producing events also filed zero. Either result means asking-or-not is not the gate, and ORCHESTRATE's rarity needs a different mechanism — most likely H7.

*Notes.* SOLO. It is the only explanation of the single ORCHESTRATE that locates the cause in **one worker's decision not to ask a question**, as opposed to queue state (H006/H012/H022), gate failure (H005/H021/H023), seed exhaustion (H014) or run depth (H038). Distinct from Q25 despite sharing the new-BL-id computation: Q25 takes the mean over all completed STEWARD/PLAN dispatches, this one takes the zero-count distribution over plan-producing events only and singles out one named event — see Appendix A.5. The author's own framing is worth carrying into the result: *"This is the tidiest available story and tidiness is exactly what misled the previous round."* Cross-reference "H7" is AGENT-OPUS's own = **H038** here.

---

### Q30 — MAX(iteration) per (lane, round) with terminal event class — H038

**Reads:** `iteration`, `lane`, `round`, terminal event class (stop, restart, owner interruption, usage-limit pause).
**Filter / computation:** `MAX(iteration)` grouped by `(lane, round)`; cross-reference each round's terminal event class; rank.
**Lanes / repos:** all four lanes, both repos.
**Data limits — partial:** `iteration` may be null on reconstructed web records; the author requires that rounds with no iteration field be reported as **unknown**, not as low. That caveat decides the result, since the target round (anvil web 3.2) is exactly a reconstructed one.

#### H038 — AGENT-OPUS H7 — `SOLO` `SHARP`

**CLAIM.** Iteration 13 is the deepest iteration index reached by any round in either repository, and no other round exceeded iteration 12 before a stop, restart or interruption event.

**CONFIRMS IF.** 13 is the maximum or tied-maximum across all rounds, and the next-highest round maximum is ≤ 12.

**FALSIFIES IF.** Any round reached iteration ≥ 14 without emitting ORCHESTRATE. One such round kills the depth explanation outright.

*Notes.* SOLO. The only hypothesis proposing that **run continuity**, not pipeline logic, is the binding constraint — and therefore the only one whose implied template change is "protect run continuity" rather than "alter the router, the gate or the plan-or-ask rule". Its author expects it to die and says so: *"I know the anvil web round 3.6 reached iteration 11 and mobo local reached 26 — and mobo local at 26 iterations never reached ORCHESTRATE, which if the field is populated already falsifies this hypothesis... A hypothesis that dies on the first query is still worth the query."* It is also the cheapest query in the plan (one GROUP BY, no reconstruction), so run it even though its author has pre-conceded it. Note the tension with H030, which claims round length was set by the release clock — if H030 confirms, max-iteration differences measure the test protocol rather than the lanes, whichever way this one falls.

---
### Q31 — No runnable query: worker prompts and responses joined to `worker_id` — H011 `BLOCKED`

**Reads:** worker prompt and response content joined to `worker_id`, plus round-scoped `DESIGN.oracle.md` text. **Neither exists in `events_unified.jsonl`.**
**Filter / computation:** compare the prompts of the two divergent steward workers (same phase, same decision id, same role, minutes apart) byte for byte.
**Lanes / repos:** both anvil lanes at the same template version.
**Data limits — blocked, and not by a collection that has merely been deferred:** the event log records no worker prompt or response content; most anvil rounds' `DESIGN.oracle.md` did not survive; and the one clean pair sits in rounds whose lane branches are gone.

#### H011 — AGENT-ROUND2 U1 — `CONTESTED` `UNFALSIFIABLE` `BLOCKED`

**THE QUESTION (verbatim).** Two steward workers, same phase, same decision id, same role, minutes apart, on identical inputs: one wrote a plan, one filed an uncertainty and wrote nothing. Is that divergence driven by the semantic content of the requirement text — in which case sharper up-front specification suppresses it — or by sampled variation in the worker's output, in which case no specification will, and the template instead needs an output contract ("produce a plan or state mechanically why none is possible") plus a retry.

**CONFIRMS IF.** No confirm condition was written; the author submitted this outside his ten hypotheses.

**FALSIFIES IF.** No FALSIFIES IF section exists. The nearest statement, verbatim from "What would make it testable": *"Worker prompts and responses joined to `worker_id`, plus the round-scoped `DESIGN.oracle.md` text. With those: the claim is falsified if the two divergent stewards received byte-identical prompts, which would leave sampling as the only remaining explanation."*

*Notes.* Kept in the plan under the no-discard rule and tagged UNFALSIFIABLE because its falsifier is unreachable with any collection the inputs describe as possible — not because it is a bad question. Its author's position, verbatim: *"Stated here because it is the question that most changes the template, and because pretending it is answerable from this dataset would repeat the previous round's mistake."* and *"Absent that collection, any answer offered here would be confident and unfalsifiable — the failure mode this round exists to avoid."* CONTESTED against H034 (AGENT-OPUS marks the observable half *"testable now"*) — quotes under Q27. **This entry names a collection, not a query: worker prompt/response capture keyed to `worker_id`, and round-scoped `DESIGN.oracle.md` retention.** If nothing else in this document is actioned, that collection change is the one that makes a whole class of future questions answerable.

---

### Q32 — Top-decile WAIT gaps joined to per-check completion times — H018 `BLOCKED`

**Reads:** `gap_seconds` on WAIT events, `pr_number`, per-check start and completion times (**not collected**).
**Filter / computation:** join top-decile `gap_seconds` WAIT events to their `pr_number`, then to per-check start/completion times; test whether every gap > 600 s contains at least one required check with no completion record, and whether sub-median gaps show full completion sets.
**Lanes / repos:** mobo local (where `gap_seconds` is populated).
**Data limits — blocked:** the author states it plainly — *"Untestable today: the events file has no per-check completion field."* The gap list itself comes free from Q06, so this query is one join away from runnable the moment check-run timing lands.

#### H018 — AGENT-0826 H7 — `SOLO` `SHARP` `BLOCKED`

**CLAIM.** Every mobo-local WAIT gap > 600 seconds coincides with a PR on which at least one required check has no completion record inside the gap window; no gap > 600s is composed of checks that all completed.

**CONFIRMS IF.** All > 600s gaps show ≥ 1 required check with no completion; sub-median gaps show full completion sets.

**FALSIFIES IF.** Any > 600s gap shows every required check completed within it (slowness, not silence).

*Notes.* SOLO on the cause of long waits. The distinction it draws is the one that decides the fix — *"A never-reporting check needs a timeout-and-requeue rule; a slow check needs optimization. The two fixes are disjoint"* — and no other hypothesis can separate those two, including H003, which measures the same gaps but only their shape. Note the falsifier is absolute (**any** conforming gap kills it), which makes it cheap to run and easy to kill once the data exists. Its author's confidence line concedes the evidential base: *"one known instance (the 08-19 stall); one instance is not a pattern."*

---

### Q33 — Operator round-ends against the release-timestamp fixture — H030 `BLOCKED`

**Reads:** round-end events (`event_class` = stop/restart with operator attribution), `timestamp_utc`, `lane`, `round`; **plus an external 19-row release-timestamp table (v0.4.31–v0.4.49)** that is not in `events_unified.jsonl`.
**Filter / computation:** join each operator-attributed round end to the nearest preceding release timestamp; compute the fraction ending within 60 minutes; test whether any round spans two releases.
**Lanes / repos:** all four lanes, all rounds.
**Data limits — blocked on an external fixture, not on collection:** the author states the list *"lives in the template repository, which is out of scope for id resolution"* but *"was captured in the previous analysis round and can be supplied as a 19-row fixture table."* Supplying it makes this runnable immediately; without it the query cannot be written.

#### H030 — AGENT-BASE H9 — `SOLO` `SHARP` `BLOCKED`

**CLAIM.** For every round that ended in an operator stop/restart (not a defect stop), the stop came within 60 minutes of a new template release becoming available, in ≥75% of cases; and no round on any lane survived the publication of two releases.

**CONFIRMS IF.** ≥75% of operator-ended rounds end <60 min after a release, and zero rounds span two releases.

**FALSIFIES IF.** Operator stops are uncorrelated with release times (uniform gaps), or any lane demonstrably ran through ≥2 releases without being restarted.

*Notes.* SOLO, and the only hypothesis that questions whether the **experiment's own duration measurements mean anything**. If it confirms, every cross-lane duration comparison in the corpus — including "web ran long, local kept stopping" — measures the test protocol, and H038's depth ranking measures it too. That makes it a prerequisite for interpreting Q30, not an afterthought, despite sitting in the blocked section: the fixture is 19 rows and its absence is the cheapest blocker in this document to clear.

---

### Q34 — Web event drift against check-run anchors, and phase-share recomputation on anchored times — H031 `BLOCKED`

**Reads:** web events with `pr_number` and `evidence_tier` IN (derived, reconstructed), `timestamp_utc`, `phase`; per-PR check-run anchor timestamps (**not collected**).
**Filter / computation:** per web event, delta to the nearest same-PR check anchor; fraction drifting > 5 minutes; recompute phase shares using anchored times where available and compare against the current shares.
**Lanes / repos:** anvil web and mobo web.
**Data limits — blocked:** *"Not testable now: the web lanes have no machine log and 48% of anvil records have no parsed timestamp, so there is currently no ground truth to drift against."* Even after collection it is partial: only events carrying a `pr_number` get an anchor, so phases that never touch a PR stay unanchored and their share moves only as a residual.

#### H031 — AGENT-BASE H10 — `CONVERGENT` `CONTESTED` `SHARP` `BLOCKED`

**CLAIM.** When check-run timestamps are collected and used as ground anchors, ≥10% of web-lane events that carry a `pr_number` will disagree with their anchor by >5 minutes, and re-computing phase shares on corrected times will move anvil web's ORACLE share (currently 72%) by ≥10 percentage points in either direction.

**CONFIRMS IF.** ≥10% of anchored web events drift >5 min AND the ORACLE share moves ≥10 points.

**FALSIFIES IF.** Drift is rare/small (<10% of events, <5 min) or shares move <10 points — then the reconstruction is good and the established shares stand.

*Notes.* CONVERGENT (weak evidence) with H010, H019, H040, and the only one of the four that proposes an **external ground truth** rather than an internal tier comparison; the other three can only show that the tiers differ from each other, never which one is right. That is why it stays separate from Q01 rather than joining it — different rows, a join that does not yet exist, and a falsifier the internal comparison cannot reach. CONTESTED on testability against H019 — quotes under Q01. Note its confirm condition is direction-agnostic (*"in either direction"*), so a 12-point move **upward** confirms it while falsifying H010 and H019, which both predict the 72% is inflated.

---

### Q35 — Ruling duplication across anvil rounds — H039 `BLOCKED`

**Reads:** ruling events grouped by `round`; `ids_referenced`, `ruling_kind`; **or, as the author's fallback, the ledger prose that narrates rulings by id and subject.**
**Filter / computation:** compare `ids_referenced` and `ruling_kind` across anvil rounds; count distinct rulings against the sum of per-round ruling counts.
**Lanes / repos:** grimsverk-anvil, both lanes, all rounds.
**Data limits — blocked:** most anvil rounds' `DESIGN.oracle.md` did not survive and ids in those rounds cannot be resolved, which the author identifies as precisely what this test needs. His stated route around it is a **collection step, not a query**: parse the surviving web-lane ledger prose, which narrates its rulings by id and subject.

#### H039 — AGENT-OPUS H8 — `SOLO` `SHARP` `BLOCKED`

**CLAIM.** In grimsverk-anvil, at least three distinct rounds each contain a ruling covering the same subject, such that the count of *distinct* rulings across all rounds is at least 50% lower than the sum of per-round ruling counts.

**CONFIRMS IF.** Duplication ≥ 50%.

**FALSIFIES IF.** Duplication < 20% — each round ruled on genuinely new ground and the rebuilds cost little.

*Notes.* SOLO. Nobody else asks whether the anvil's ORACLE share measures **the same eight decisions being paid for repeatedly** rather than an oracle-heavy pipeline. If it confirms, the anvil's phase distribution must be excluded from any inference about a real project — which would bound H010, H019, H040 and H014 at the same stroke. The author is explicit that the blocker is a collection gap rather than an absence of evidence, and equally explicit about the weakness of what he has: *"The anvil web ledger states in prose that the oracle produced 'the same three rulings a fourth time'. That is one lane's self-report, not a measurement across rounds."* Inconclusive band: duplication between 20% and 50%.

---

## 5. Tag summary (step 3)

| tag | count | ids |
|---|---|---|
| **SOLO** (raised by exactly one agent) | **16** | H002, H003, H004, H009, H014, H016, H018, H020, H024, H027, H028, H030, H036, H037, H038, H039 |
| **CONVERGENT** (three or more agents — weak evidence, see below) | **18** | H001, H005, H006, H007, H010, H012, H013, H017, H019, H021, H022, H023, H025, H026, H031, H032, H033, H040 |
| **CONTESTED** | **13** | H005, H010, H011, H012, H019, H021, H022, H023, H024, H031, H032, H034, H040 |
| **SHARP** | **39** | all except H011 |
| **UNFALSIFIABLE** | **1** | H011 |
| **BLOCKED** | **7** | H005, H011, H018, H023, H030, H031, H039 |

Six hypotheses carry neither SOLO nor CONVERGENT because exactly two agents raised them: H008 and H029 (accumulated prose degrades worker output — different y-variables), H015 and H035 (ruling size grows — different aggregations), H011 and H034 (plan-or-question divergence — one calls it testable, one does not).

**The five convergence clusters, and why each is weak evidence.** All four agents read overlapping material and share a model lineage, so agreement here is close to worthless as corroboration; what matters is that the agreeing agents proposed **different tests**, which is why 18 CONVERGENT hypotheses occupy 14 separate query groups.

| cluster | agents | ids | what actually differs |
|---|---|---|---|
| mobo-local steward time is concentrated | 4 | H001, H017, H025, H033 | unit: dispatch count / wall clock on named ids / repeat status lane-scoped / repeat status round-scoped |
| ORCHESTRATE gated on an empty design queue | 3 | H006, H012, H022 | queue definition: uncertainties minus rulings / decisions lacking landed plans / unruled ids plus unbuilt slices |
| the design queue refills itself | 4 | H007, H013, H026, H032 | denominator: per ruling / per iteration / per zero-crossing / per dispatch |
| the ungated window explains the ORCHESTRATE | 3 | H005, H021, H023 | latency collapse / drain-rate arithmetic / avoided-wait margin — and whether it is runnable today at all |
| reconstructed tier inflates the ORACLE share | 4 | H010, H019, H031, H040 | event-count share / derived-only wall clock / external check anchors / cross-tier density |

**The five CONTESTED disputes, unresolved by design.**

1. **Is the plan-or-question divergence testable?** H011 (no, needs prompts) vs H034 (yes, from outcome classes). Quotes under Q27 and Q31.
2. **Is the ungated-window story runnable today?** H021 (*"timestamps are derived-tier commit dates — usable"*) vs H005 and H023 (both *"after check-run timing is collected"*). Quotes under Q04 and Q17.
3. **Is tier bias measurable without external anchors?** H019 (*"this is exactly what `evidence_tier` exists for"*) and H010 (testable now) vs H031 (*"no ground truth to drift against"*) and H040 (the share half cannot run inside anvil web). Quotes under Q01.
4. **Is the phase precedence a finding or a hypothesis?** H032 (*"the gating half is a finding, not a hypothesis"*) and H022 (*"documented behaviour"*) vs H012, whose falsifier provides for the precondition being *"imaginary"*. Quotes under Q12.
5. **Did the pipeline produce zero product code at all?** H024 says PR #30 merged product source that a later force-rebuild erased; AGENT-0826's document is premised on the opposite in its title — *"why four lanes produced zero product code"*. Quotes under Q19.

---
## 6. Appendix A — grouping calls, for you to overrule

No hypothesis was merged with another: all 40 keep their own id, claim, confirm and falsify conditions. What follows are the **query-grouping** decisions that were close. Four groups were merged (A.1–A.4); the rest were kept apart, each with the reason, so you can collapse any of them if you would rather pay one query than two.

### A.1 — MERGED: H001 + H017 into Q02
Both group mobo-local STEWARD events by `ids_referenced` over the same rows with the same key; one reads dispatch-count share and `pr_number` nullity off the result, the other reads `gap_seconds` share for two named ids. One GROUP BY answers both. **Risk if I am wrong:** the query author computes only one weighting and the other hypothesis silently goes untested — which is why both aggregations are written into the group's computation line. Split them if the implementation would otherwise drop the `pr_number` clause.

### A.2 — MERGED: H010 + H019 + H040 into Q01
One pass grouped by `(lane, phase, evidence_tier)` yields interval density, wall-clock share, derived-only share, event-count share and distinct-iteration share. Three authors read three different numbers off it with three different thresholds. **Risk:** their lane restrictions are not identical (H019 is anvil-web-only; H040's density half is mobo-only; H010's is corpus-wide). If your query engine cannot emit all lanes cheaply, split into three.

### A.3 — MERGED: H015 + H035 into Q03
Both order rulings and compare early against late size. Their x-variables differ in name only: a running sum of positive byte counts is strictly increasing in ordinal, so the two rank correlations are the same statistic. **Risk:** the aggregations genuinely differ (quartiles per lane vs terciles per repository) and can disagree on the same data; both are specified in the group.

### A.4 — MERGED: H005 + H023 into Q04
Both need the same not-yet-collected join (round-3.2 PRs to check-run start/conclusion) over the same rows. **Risk:** their computations are different questions of that table — latency collapse and window placement vs summed avoided wait against a 25-minute margin. If you would rather track them as two deliverables once the data lands, split; the collection step is identical either way.

### A.5 — KEPT APART: H006 vs H012 vs H022 (Q08, Q12, Q18)
All three say "ORCHESTRATE needs an empty queue". They define the queue by three different closure events: a **ruling** (H006), a **landed plan merge** (H012), an **unruled id count plus a merged plan with unbuilt slices** (H022). A lane that rules promptly but never lands plans reads zero on one and non-zero on another at the same iteration. This is the case the worked example in the brief warns about, and merging any two of them would destroy exactly the field that names the thing to edit.

### A.6 — KEPT APART: H006 vs H026 (Q08, Q21)
H026 needs H006's timeline, then a second row set (filing events in the following one to two iterations) and two fields H006 never reads (`verdict`, `file_class` = backlog). It is the single closest call in this document: if you run Q08 first, Q21 is an increment on it rather than a fresh query. Kept apart because a merged group risks the refill half being written off as a variant of the zero-count.

### A.7 — KEPT APART: H025 vs H033 (Q20, Q26)
Both count repeat steward dispatches. H025 scopes repeats to the **lane across rounds** and takes **all** id families; H033 scopes to **(lane, round)** and takes **`OD-` ids only**. A lane that touches the same OD once per round in three rounds is three first-touches under H033 and two repeats under H025 — opposite readings of the same events. Their thresholds also differ (50%/90% vs 40%/40%) and only H025 tests plan-file yield.

### A.8 — KEPT APART: H001/H017 vs H025/H033 (Q02 vs Q20/Q26)
Concentration by **id identity** and concentration by **repeat status** are not the same measurement. Forty distinct ids each dispatched twice confirms the repeat hypotheses and falsifies the identity hypotheses; one id dispatched forty times does the reverse. Both patterns are consistent with the established 53% STEWARD share.

### A.9 — KEPT APART: H007 vs H013 vs H026 vs H032 (Q09, Q13, Q21, Q25)
Four amplification claims with four denominators — per ruling, per iteration, per zero-crossing, per completed dispatch. Because rulings, iterations and dispatches occur at very different rates, a single underlying refill rate produces four different numbers, and each author's threshold is calibrated to his own denominator. Merging any pair would force one author's threshold onto the other's unit.

### A.10 — KEPT APART: H032 vs H037 (Q25, Q29)
The closest pair after A.6. Both count first-seen `BL-` ids on plan/steward events. H032 takes the **mean over all completed STEWARD/PLAN dispatches, pooled and per lane**; H037 takes the **zero-count distribution over plan-producing events only**, and hangs on one named event immediately before the ORCHESTRATE. A pooled mean of 1.4 is entirely compatible with five plan-producing events filing zero. Merge them only if you accept that H037's single-event question could be answered as a footnote to a corpus statistic.

### A.11 — KEPT APART: H008 vs H029 (Q10, Q24)
Same x-axis (cumulative `oracle_bytes_added`), different role filter (steward vs oracle) and different y (PR yield vs dispatch duration). Two different diseases: workers producing less, or workers taking longer. Their implied fixes differ (per-dispatch context budget vs a compaction/handoff artifact).

### A.12 — KEPT APART: H016 vs H021 (Q15, Q17)
Both derive open→merge latency from the same event pairs. H016 groups by **PR** and regresses against diff size; H021 groups by **round and time window** and computes drain rates against round lifetimes. Run Q15 first and Q17 can reuse its latency table — the derivation is shared even though the queries are not.

### A.13 — KEPT APART: H031 vs Q01 (Q34)
H031 is the only tier hypothesis that proposes an **external** ground truth (check-run anchors) rather than an internal tier comparison, and it is blocked while the other three are not. Merging it into Q01 would make three runnable hypotheses inherit a blocker they do not have.

### A.14 — KEPT APART: H003 vs H018 vs H036 (Q06, Q32, Q28)
Three views of idle time: the **shape** of WAIT gaps, the **cause** of the longest ones, and the **complement of worker activity** regardless of phase label. Only the first is runnable today; only the third can see idling that is not labelled WAIT. Q06's top-gap list feeds Q32's join list when the check data arrives.

### A.15 — KEPT APART: H002 vs H025 (Q05, Q20)
H025's plan-file clause is scoped to repeat dispatches; H002 asks about **all** steward dispatches and separately counts `phase` = PLAN records in the lane. H002's second clause (PLAN structurally zero) has no counterpart anywhere else in the corpus.

### A.16 — KEPT APART: H027's depth half vs Q08/Q12/Q18 (Q22)
H027 needs a queue depth at dispatch time, which the queue-reconstruction queries produce. Kept separate because its primary half — the cardinality histogram — needs no reconstruction at all and should not be delayed behind one. If the reconstruction is run first, feed it in rather than recomputing.

### A.17 — KEPT APART: H014 vs H039 (Q14, Q35)
Both concern the anvil re-covering the same ground across rounds. H014 asks whether a **finite seeded bait set was exhausted** in one round; H039 asks whether **rulings duplicate across rounds**. One is completeness against an external seed list before a round's end; the other is distinct-versus-total ruling counts across all rounds. Different inputs, different failure modes, and H039 is blocked while H014 may not be.

### A.18 — KEPT APART: H011 vs H034 (Q31, Q27)
Same phenomenon, and the two authors disagree about whether any part of it is testable. H034 asks whether divergence **occurred** (outcome classes, runnable); H011 asks **why** (prompts, not collectable). Merging them would either import H011's blocker into a runnable query or, worse, let H034's confirm be read as an answer to H011's question — the exact "confidently written report" failure the brief names.

---

## 7. Appendix B — my own material, kept out of the inventory

Nothing here is part of the 40. It is separated so it cannot be mistaken for an agent's hypothesis.

### B.1 — Inconclusive bands (an observation about the plan, not a hypothesis)

Eleven hypotheses have a gap between their confirm threshold and their falsify threshold, so a result landing in between resolves nothing and the query has to be reported as inconclusive rather than as either outcome. Worth knowing before you run them, because in several cases the band is wide enough to be the likeliest outcome.

| id | confirms at | falsifies at | inconclusive band |
|---|---|---|---|
| H001 | modal id ≥ 50% | modal id < 25% | 25–50% |
| H003 | top-5 ≥ 60% | top-5 < 30% | 30–60% |
| H007 | mean ≥ 1.0 | mean < 0.7 | 0.7–1.0 |
| H013 | mint/retire ≥ 1.5 | mint ≤ retire | 1.0–1.5 |
| H015 | ρ ≥ 0.5 | ρ ≤ 0.2 | 0.2–0.5 |
| H017 | top id ≥ 50% | top id < 30% | 30–50% |
| H020 | ratio ≥ 2.0 | ratio < 1.3 | 1.3–2.0 |
| H032 | pooled ≥ 1.0 | pooled < 0.7 | 0.7–1.0 |
| H033 | repeat rate > 40% | repeat rate < 15% | 15–40% |
| H035 | ratio ≥ 1.5 | ratio ≤ 1.1 | 1.1–1.5 |
| H039 | duplication ≥ 50% | duplication < 20% | 20–50% |

Two further cases are not bands but **vacuity risks**, flagged in their entries: H009 (no collided ids → neither condition fires) and H026 (no non-3.2 zero-crossing → neither condition fires).

### B.2 — Gaps nobody claimed (candidate hypotheses of mine, unranked, not for the inventory)

Stated only because the brief invites them and because absence of coverage is itself information about four agents who share a lineage:

- No hypothesis covers the **SETUP or ACCEPTANCE phases**, although both appear in the precedence order AGENT-OPUS quotes from `deliver-phase.sh`. If either consumes measurable wall clock, no query in this plan would notice.
- No hypothesis tests whether the **two lanes of a repository interfered with each other** beyond id collisions (H009) — for example whether one lane's merges triggered the other lane's WAIT.
- No hypothesis asks what fraction of events carry **no `ids_referenced` at all**, which would bound how much of the corpus every id-based query in this plan can actually see.
- No hypothesis tests the **`ESC-<n>` escape records** the template writes to `docs/escapes.md`, although the inputs state ESC ids do not resolve — the failure record is the one artifact designed to survive a teardown.

### B.3 — Suggested run order, given the above

Ordering in section 4 follows the brief (most hypotheses resolved first). If you would rather order by what changes the interpretation of everything else: **Q19** (H024 — did any product code ever exist), then **Q33** (H030 — do the durations mean anything; the blocker is a 19-row fixture), then **Q35/Q14** (do the anvil numbers generalise), then the rest as listed. Q19 and Q30 are the two cheapest queries in the document.
