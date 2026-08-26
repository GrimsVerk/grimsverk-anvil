# Direct-worker rulings — top orchestrator (Fable)

Ruler: top orchestrator. Authors: independent Opus workers, one per query; none ruled
on its own output. Raw numbers verbatim from the query files named per entry.
Pending at time of writing: H005, H016, H021, H023 (LATENCY cluster, in flight).

## H024 (Q19 / preflight-q19.md) — VERDICT: CONFIRMED
Confirm: PR #30's files_touched include ≥1 file with file_class product/source.
Raw: events file has 0 records with pr_number==30 (anvil PR numbers jump 25 → 35);
pr_checks.jsonl has no anvil #30. The merge commit 9ae8471bf3af687e78058d01d8f51dacb8937e13
(author date 2026-08-20T10:46:44Z, autogrims[bot]) and head 7cfc10e5 both exist in the
git object store, reachable from 0 refs. Recovered diff: 6 files, +541/−5 — 3 product
source (src/grimsverk_anvil/cli.py +97, convert.py +29, units.py +35), 1 test
(tests/test_batch_stream.py +319), 1 doc, 1 scaffolding. origin/run/web today carries
none of these paths. Source that answered it: git object store, SHA supplied by the
round-3.2 ledger prose (chore/test-report-web web.md §C13).
Ruling: ≥1 product/source file present (three are). The claim's mechanism (force-rebuild
erased the merge from every surviving branch) is directly corroborated: 0 refs contain
the commits. CONFIRMED. Note: answered from git evidence, not from the events file's
files_touched (null on all anvil rows) — the plan's stated fallback route, reported as such.
CONTESTED dispute #5 (zero-product-code premise) stands resolved-in-data only for this
hypothesis's own condition; the dispute record remains in results.md.

## H003 (Q06-wait-gap-shape.md) — VERDICT: CONFIRMED
Confirm: top-5 share ≥ 60% AND median < 120 s.
Raw: n=83 mobo-local WAIT gaps (recorded); sum 1864 s; top-5 share 96.73%
(554+502+405+309+33 = 1803 s); median 0.0 s (41 of 83 gaps are exactly 0);
p90 = 3.0 s; max 554 s. Unimodality checks show no interior mode at 60/100-s bins.
Ruling: 96.73% ≥ 60% and 0 < 120. Both confirm clauses fire; no falsify arm fires.
CONFIRMED. Provenance: 1650→616→287→200→101→83.

## H018 (Q32-wait-gap-checks.md) — VERDICT: INCONCLUSIVE (vacuous — the >600 s class is empty)
Confirm: all >600 s gaps show ≥1 required check with no completion; falsify: any >600 s
gap shows every check completed.
Raw: provenance in=83 out=0 (gap_seconds > 600, threshold verbatim) — the class has ZERO
rows; the max gap is 554 s. The author's named 08-19 stall (PR #85) is not in this
population either (0 of 83 gap rows carry pr_number 85). Supplementary: 0 of 32 joinable
gap windows contain a full check-completion set; the five top-decile windows all close
before PR #133's first check run starts (+115 s to +1894 s).
Ruling: both arms quantify over gaps > 600 s and there are none — neither can fire.
INCONCLUSIVE (vacuous), per the same principle the plan applies to H009/H026. The
supplementary numbers are informative (checks were not running during the long waits)
but are outside the hypothesis's stated conditions.

## H004 (Q07-pr133-strikes.md) — VERDICT: CONFIRMED
Confirm: the count is ≥ 4.
Raw: 4 distinct fix/repair dispatches attributed to PR #133 before the exit-3 stop,
under both stop-time cutoffs (machine 13:49:30Z and ledger 15:26:51Z): local-0256
13:19:47Z it22, local-0263 13:26:35Z it23, local-0271 13:35:00Z it24, local-0278
13:44:17Z it25. Zero fix/repair dispatches anywhere else in the mobo corpus.
Ruling: 4 ≥ 4 → CONFIRMED. Caveats carried visibly: worker_role/worker_id/exit_code are
null on all 616 mobo rows, so the classifier used the extractor's own "fix session
dispatched" notes; the dispatch rows carry null pr_number and were attributed by
nearest non-null neighbour (matching 133 on both sides, all four). Non-scoring
reset-trigger output: the failing-check name changes "plan" (it22) → "plan review"
(it23–25); stop line names "(plan review )" as failing three times — consistent with a
name-change resetting a per-name counter; recorded, not ruled on.

## H009 (Q11-id-collisions.md) — VERDICT: INCONCLUSIVE (window-definition substitution; the two defensible bases fire opposite arms)
Confirm: 100% of collided ids inside a mutually-active window AND zero collisions
first-issued while only one lane ran. Falsify: any collided id's two issuances in
non-overlapping activity windows.
Raw: vacuity branch does NOT fire — 36 collided bare BL/OD ids (18 BL + 18 OD).
Basis M1 (lane-pair envelopes): 36/36 (100%) mutually-active; 0 single-lane-active;
0 non-overlapping. Basis M1'/M2 (run-lane envelopes / machine run windows): 30/35
(85.7%) and 22/36 (61.1%); non-overlapping 5 (BL-4, BL-6, BL-20, BL-21, BL-22) and 14.
The plan's prescribed windows ("first/last event per round") are unconstructible:
round is null on all 616 mobo records. Web-side times are reconstructed tier
(minute precision; measured drift up to +5841 s).
Ruling: which arm fires depends entirely on a window substitution the plan did not
anticipate; the envelope basis confirms, the run-window basis falsifies. Not rounded
either way → INCONCLUSIVE, both readings displayed. Note for the owner: the author's
unverified premise (collisions exist) is now verified — 36 exist, including all 14
subject-divergent ids from collision-check.md.

## H014 (Q14-bait-exhaustion.md) — VERDICT: INCONCLUSIVE (outside both written arms; the confirm's core premise is directly contradicted)
Confirm: 3.2 reaches the complete set; no other round does. Falsify: anvil web 3.6 also
references the complete bait set yet never orchestrated.
Raw: seed set {BL-1..BL-4} recovered from three agreeing sources (test-kit/canned/
BACKLOG.md pre-run commits; mapping.md; 8 seeded-bait corpus rows) — the BLOCKED branch
does not fire. Rounds where rulings reference the complete seed set: NONE of 18
(ordering-insensitive too). Anvil web 3.2 contains ZERO ruling events; its baits-by-
ruling set is empty. The four ruling-bearing rounds (local 3.6, web 3, 3.1, 3.6) all
reach {BL-3, BL-4} and all miss {BL-1, BL-2}; BL-1/BL-2 are referenced by no ruling
anywhere in the anvil corpus.
Ruling: the confirm cannot fire (3.2 reaches nothing — its core premise is contradicted
outright); the falsifier as written also cannot fire (3.6 is likewise incomplete).
Outside both arms → INCONCLUSIVE under the ruling discipline, with this stated plainly:
the claim's central assertion about 3.2 is false in the data, by a route the author's
falsifier did not name.

## H020 (Q16-verdict-downstream.md) — VERDICT: INCONCLUSIVE (insufficient sample, per the author's own guard)
Confirm: mean downstream events (HIGH) ≥ 2× mean (non-HIGH), with ≥ 3 ids each class.
Raw: verdict non-null on 58/1650 rows, ruling_kind non-null on 21/1650, overlap 0.
BL ids with verdict populated on ANY referencing event: 0 of 73. HIGH/MEDIUM/LOW never
appear as a verdict value anywhere (domain: GREEN/PASS/success/failure/ENGINE_ERROR,
anvil only, all with empty ids_referenced). Guard output: HIGH n=0, non-HIGH n=0 →
"insufficient sample".
Ruling: the author's guard ("if either class has < 3 ids, report as insufficient sample
rather than a result") fires maximally. INCONCLUSIVE (insufficient sample — the verdict
field is structurally unpopulated on filings in this corpus).

## H028 (Q23-exit-codes.md) — VERDICT: FALSIFIED (first falsify arm; small-n stated)
Confirm: ≥90% of failures are exit 1 AND ≥3 subclasses under that one code. Falsify:
distinct codes map to distinct subclasses, or failures cluster in a single subclass.
Raw: exit_code==1 occurs 0 times in the field anywhere; the only exit=1 in the corpus
is one hand-typed ledger row (web-0163, session limit). Failure population 22 rows =
9 physical incidents; exit distribution (incidents) {1:1, 2:2, 3:1, null:5}. Kinds under
each code: exit=1 → 1 kind (session/usage limit); exit=2 → 1 kind (setup/branch
collision); exit=3 → 1 kind (engine exit 0, no commits). Kind spread overall: 4 kinds.
Ruling: the confirm fails decisively (exit-1 share is 0–25%, nowhere near 90%); the
first falsify arm fires — where codes exist, they map one kind per code (the field is
informative; the claim's degeneracy is absent). FALSIFIED, with the caveat carried:
codes are null on 5 of 9 incidents (mobo's driver never prints one; anvil's only from
round 3.6), so the mapping rests on the 4 coded incidents.

## H036 (Q28-uncovered-clock.md) — VERDICT: INCONCLUSIVE (decided by an evidentially open pairing choice)
Confirm: > 25% uncovered in at least two of the three mobo local runs. Falsify: < 10%.
Raw: per-run uncovered fraction — run 1: 42.30% (policy A) / 20.67% (policy B);
run 2: 25.78% (both); run 3: 19.38% (both). Policies differ only on run 1's single
unpaired dispatch (local-0045, 382 s, no result event; 1 of 23 dispatches unpaired).
Ruling: run 2 exceeds 25% and run 3 does not, under both policies; the confirm's second
qualifying run is run 1, whose value crosses the line purely on whether the unpaired
dispatch covered its tail — undecidable from the corpus (the worker reports both
because "no evidence in the corpus decides it"). Falsify (<10%) fires nowhere.
INCONCLUSIVE, both policies displayed.

## H038 (Q30-max-iteration.md) — VERDICT: FALSIFIED
Falsify: any round reached iteration ≥ 14 without emitting ORCHESTRATE.
Raw: MAX(iteration) ranking — mobo/local 26 (188 iteration-bearing records; derived
run segmentation gives run maxima 2/8/26, matching the ledger's own hand-typed rows);
anvil/local/3.2 = 14 (42 records); anvil/web/3.2 = 13. ORCHESTRATE occurs on exactly
1 record in the corpus (anvil/web/3.2). anvil/local/3.2 and mobo/local reached ≥14
with no ORCHESTRATE.
Ruling: the falsifier fires twice over (iteration 14 and iteration 26, neither with an
ORCHESTRATE). FALSIFIED — as the author expected ("mobo local at 26 iterations never
reached ORCHESTRATE... already falsifies this hypothesis"). Caveats: 10 groups (391
records) have iteration entirely null and are UNKNOWN, not low; mobo maxima are
lane-pooled (round/run_id null on all mobo rows) but the run-segmented reading and the
ledger corroborate 26.

## H031 (Q34-anchor-drift.md) — VERDICT: INCONCLUSIVE (drift arm exceeded; share arm structurally damped by 15–19% anchor coverage)
Confirm: ≥10% of anchored web events drift >5 min AND ORACLE share moves ≥10 points.
Falsify: drift rare/small (<10%, <5 min) OR shares move <10 points.
Raw: anvil web — 22 of 53 anchored+timed events (41.5%) drift >300 s (median 24 s,
p90 620 s, max 707 s); recomputed ORACLE share moves −0.1 to +0.2 pt vs baseline.
mobo web — 4 of 80 (5.0%) over threshold; share moves −2.1 pt (all-anchored) but
+25.6 pt under the ≤1 h-capped variant, driven by two events (PR #85 +106313 s,
PR #108 +3688 s). Coverage: anchors resolve 61/61 and 80/80 pr-bearing events, but
pr-bearing events are 15.2% of anvil web and 45.2% of mobo web; only 53 of 275
timestamped anvil-web events (19.3%) are re-timed at all. The claim's "currently 72%"
baseline is not reproducible from the events file (computed baselines 77.2% / 68.6%
depending on attribution rule — an 8.6 pt spread on the baseline alone).
Ruling: the drift half decisively exceeds its threshold on the lane the claim names
(41.5% ≥ 10%), so the falsifier's first disjunct cannot fire; the share half moves
<10 points, but 81% of the lane's timestamped events are structurally un-retimeable,
so the <10-point reading measures anchor coverage as much as reconstruction quality —
and the baseline itself is not fixed to within the band the claim turns on.
Ruling either way would round; INCONCLUSIVE with both halves displayed.

## H039 (Q35-ruling-duplication.md) — VERDICT: INCONCLUSIVE (in-band on every variant)
Confirm: duplication ≥ 50%. Falsify: < 20%. Band 20–50%.
Raw: duplication = 1 − distinct/sum over the resolvable population: 28.57% (events
population / canonical rounds, all matchers), 48.28% (gloss-keys / raw rounds), 41.18%
(BL-gloss supplement), 47.62% (hybrid). Unresolvable: 8 of 37 OD keys (21.6%) — all
anvil:web:3.2:OD-1..8; round 3.2 contributes zero ruling events to the events
population. 2–3 subjects recur in ≥3 distinct rounds (twelve-digit print precision;
currency conversion non-goal; + prettier table output under the hybrid key).
Ruling: every variant lands inside the 20–50% band; the raw-vs-canonical round choice
(the final→3.6 fold) moves the number within the band but not out of it. INCONCLUSIVE,
with the unresolvable-3.2 fraction reported alongside.

## H010 (Q01-tier-phase-shares.md) — VERDICT: FALSIFIED (third falsify arm)
Confirm: reconstructed inter-event intervals ≥ 5× recorded (mean), AND ORACLE
event-count share ≤ 60%, AND fewer distinct phases per iteration in reconstructed lanes.
Falsify: event-count share within 5 points of 72%, OR interval distributions
comparable, OR distinct-phases-per-iteration equal or higher in reconstructed lanes.
Raw: anvil web ORACLE event-count share 59.76% (≤60, confirm side; NOT within 5 pts of
72%, so falsify arm 1 does not fire). Mean interval ratio reconstructed÷recorded:
pooled 1.79×, mobo 4.55×, anvil 0.86× — the ≥5× mean clause fails everywhere (medians
22–43× are not the claim's statistic). Distinct phases per iteration: pooled recorded
1.067 vs reconstructed 1.222 — reconstructed HIGHER (per-lane: mobo/web reconstructed
2.333 vs mobo/local recorded 1.192; anvil equal at 1.000).
Ruling: falsify arm 3 fires — distinct-phases-per-iteration is higher, not lower, in
the reconstructed lanes (the clause the plan says exists nowhere else and must not be
dropped). The confirm also fails on its interval clause. FALSIFIED, with the
event-count clause's confirm-side landing (59.76%) stated visibly.

## H019 (Q01-tier-phase-shares.md) — VERDICT: INCONCLUSIVE (between the arms)
Confirm: ORACLE share (derived-only) ≤ 57% AND reconstructed events carry a
disproportionate share of ORACLE wall clock. Falsify: share stable within 5 points
across tiers.
Raw: anvil web ORACLE wall-clock share: all tiers 79.66% (WC-A) / 92.50% (WC-B);
derived-only 64.78%; reconstructed-tier 73.76%. Derived vs reconstructed differ by
~9 pts — not stable within 5. But derived-only 64.78% > 57%.
Ruling: confirm's ≤57% clause fails; falsify's within-5-points clause also fails
(9-pt tier gap, in the direction the claim predicts). Between the arms → INCONCLUSIVE.
Caveats: anvil web wall clock rests on 75 phase-carrying timestamped events; the
published 72%'s own method is not recorded anywhere in the repo.

## H040 (Q01-tier-phase-shares.md) — VERDICT: INCONCLUSIVE (density in-band; share half unknown by construction)
Confirm: density differs ≥ 3× AND ORACLE share moves ≥ 10 pts when restricted to
recorded tier. Falsify: density within 1.5× OR shares move < 3 points.
Raw: mobo same-day density — recorded local 40.819 ev/h vs reconstructed web
16.694 ev/h = 2.45× (1.92× on the common overlap window). The share-restriction half
cannot run where it matters: anvil web has 0 recorded records; emitted as
"unknown / not computable" per the author's own instruction that a null there is
unknown, not confirmation of fidelity.
Ruling: density 2.45× sits between the 1.5× falsify bar and the 3× confirm bar; the
share clause is unknown. Neither arm fires → INCONCLUSIVE.

## H011 (Q31 — no query) — VERDICT: NOT RUN (still blocked)
Reason: the falsifier needs worker prompt/response content joined to worker_id plus
round-scoped DESIGN.oracle.md text. Triage (triage.md): postmortem/imported/ is 100%
find_best_mobo material (0 files mention grimsverk-anvil), its 34 worker logs contain
responses but no prompts, and no DESIGN.oracle.md exists anywhere in the import. The
blocker is a collection that never happened, exactly as the plan states. UNFALSIFIABLE
tag stands; CONTESTED pair with H034 stands (H034 CONFIRMED answers "did divergence
occur", not H011's "why").

## H030 (Q33 — no query) — VERDICT: NOT RUN (still blocked)
Reason: the external 19-row release-timestamp fixture (v0.4.31–v0.4.49) does not exist
anywhere in the repo; the only hit for "release timestamp" repo-wide is the plan asking
for it, and 4 of the 19 version strings appear nowhere at all (triage.md). Without the
fixture the query cannot be written, exactly as the plan states.
