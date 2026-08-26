# Cluster STEWARD — sub-orchestrator verdict report (verbatim, as received)

Ruler: Fable sub-orchestrator. Authors: Opus workers (Q02, Q05, Q20, Q26, Q27).
Query files: queries/Q02-steward-id-grouping.md, Q05-plan-yield.md, Q20-repeat-time-share.md, Q26-repeat-od-round.md, Q27-divergent-od.md.

Cluster-wide measurement fact: ids_referenced is empty on ALL mobo-local STEWARD rows (0/53); worker_role null on all 616 mobo records; file_class=='plan' does not exist in the corpus vocabulary (mobo vocabulary: documents/mixed/null); gap_seconds verified to be an inter-event delta (sum on dispatch rows = 0 s), not a dispatch→result duration. Id-based numbers below are workers' clearly-labelled derived readings (notes tokens steward-od-<n>, path lists) reported alongside literal-field readings.

## H001 — Q02 — VERDICT: INCONCLUSIVE (in-band)
Confirm: modal id ≥ 50% of STEWARD dispatches with ≥ 80% null pr_number. Falsify: modal < 25%, or ≥5 ids each > 10%, or mostly non-null pr_number. Band 25–50%.
Raw: literal grouping EMPTY (0 rows carry ids_referenced). Derived (notes token): P4 explicit-token-only (11 attributed): modal OD-6 = 36.4%, seven others 9.1% each; ids >10%: 1. P4 episode-filled (20): OD-6 30.0%. P1 episode-filled (53): OD-6 32.1%; ids >10%: 5. pr_number null fraction = 1.000 in every id group of every variant. Sequence: OD-6 ×4, then OD-7, OD-8, OD-9, OD-10, OD-11, OD-13, OD-5 — 8 distinct ids over 11 dispatches.
Ruling: modal 30.0–36.4% in-band; the "≥5 ids >10%" arm fires only on the episode-filled variant — variant-dependent, not decisive. Literal field unmeasurable.
Provenance: in=1650 out=616 (repo mobo) · in=616 out=287 (lane local) · in=287 out=53 (P1 STEWARD) · in=287 out=40 (P2 worker_dispatched) · in=287 out=11 (P3) · in=287 out=20 (P4) · in=287 out=34 (P5) · in=287 out=62 (P6) · in=287 out=57 (>=1 ids control).

## H017 — Q02 — VERDICT: INCONCLUSIVE (in-band; named-id clause decisively unmet but falsifier as written does not fire)
Confirm: OD-5/R1001 ≥ 50% of STEWARD wall clock, runner-up < 20%. Falsify: top id < 30%. Band 30–50%.
Raw: R1001 occurs 0 times — the union collapses to OD-5 alone. Wall clock on gap_seconds (only 52 s total on P1; every dispatch row carries gap 0): OD-6 21 s (40.4%), OD-10 8 s (15.4%), OD-5 8 s (15.4%). Episode-span measure (13770 s over 11 episodes): OD-6 6247 s (45.4%), OD-7 16.5%, OD-13 11.6%, OD-5 198 s (1.4%).
Ruling: named id (1.4–15.4%) nowhere near ≥50% confirm; falsifier keys on the TOP id being <30% and the top id (OD-6) holds 40.4–45.4% — in-band. Neither arm fires. Tension stated: named id fails decisively but the written falsifier cannot fire because a different id concentrates the time. 52 s gap-base near-meaningless (inter-event deltas).
Provenance: same as H001 (shared Q02 pass, both aggregations emitted).

## H002 — Q05 — VERDICT: INCONCLUSIVE (the two defensible readings fire opposite arms)
Confirm: plan-yield ratio < 0.10 AND PLAN phase count = 0. Falsify: ratio ≥ 0.50 OR PLAN count > 0.
Raw: STEWARD dispatches (P_A) = 11. STRICT file_class=='plan' ratio 0/11 = 0.0000 — but file_class=='plan' does not exist in the corpus (mobo vocabulary documents/mixed/null; null on every recorded-tier mobo/local record, 200/200), contradicting the plan's runnability assumption. LINKED docs/plans/ path reading: 7/11 = 0.6364. phase=='PLAN' in mobo/local: 0 (the 2 mobo PLAN records are lane web). Context: event_class=='plan_written' in mobo/local = 7.
Ruling: PLAN-count clause holds under every reading. Ratio clause splits: field-literal 0.00 (confirm side, vacuous by vocabulary) vs path-linked 0.636 (falsify side, which the falsifier itself says points at the detector). Choosing an operationalization the plan did not fix would be the ruler's invention → INCONCLUSIVE with the conflict displayed.
Provenance: in=1650 out=616 · in=616 out=287 · in=287 out=0 (phase PLAN mobo/local) · in=616 out=2 (phase PLAN all mobo) · in=287 out=11 (P_A) · in=287 out=53 (P_B) · in=287 out=40 (P_C) · in=53 out=11 (P_B linked anchors) · in=287 out=7 (plan_written mobo/local).

## H025 — Q20 — VERDICT: FALSIFIED (on both primary readings; liberal counter-reading shown)
Confirm: repeat-dispatch time ≥ 50% of steward wall clock AND ≥ 90% of repeats plan-file-free. Falsify: most steward time in first-time dispatches, or repeats regularly produced plan files.
Raw: population 11 recorded dispatches, 5043 s measured wall clock over 10 episodes. R1 (plan-literal ids_referenced): repeats 0/11, repeat share 0.0%. R2 (worker-id proxy, primary derived): repeats 3 vs 8 firsts, repeat time 475 s vs 4568 s → repeat share 9.4%. R3 (liberal outcome-id reading, non-primary): repeat share 95.5%. One episode unmeasurable (local-0045, ≤382 s not added) — adding its upper bound to R2's repeat side gives at most 15.8%, still far below 50%.
Ruling: on field-literal 100% of steward time is first-time; on primary derived 90.6% is. "Most steward time sits in first-time dispatches" fires cleanly → FALSIFIED. R3 inverts the picture but is liberal (5–18-id outcome commits from derived tier) — flagged for the top orchestrator, not allowed to override two concordant primary readings.
Provenance: in=1650 out=616 · in=616 out=200 (recorded) · in=200 out=200 (local) · in=200 out=0 (worker_role=='steward' — named field empty) · in=200 out=53 (phase STEWARD) · in=53 out=11 (primary dispatches) · in=200 out=11 (cross-check, identical) · in=616 out=27 (attribution set, derived tier).

## H033 — Q26 — VERDICT: INCONCLUSIVE (in-band on the measurable reading; the named field is empty)
Confirm: repeat rate > 40% AND repeat wall-clock share > 40%. Falsify: repeat rate < 15%. Band 15–40%.
Raw: plan-named field (ids_referenced, OD only): mobo local EMPTY on all 53 STEWARD rows — repeat rate 0.0% (0/53); wall clock repeat share 0.0%. Annex C (OD from notes): all STEWARD rows pooled — 28/53 name an OD, 19 repeats → 35.8% of all dispatches, 67.9% of OD-naming; worker_dispatched only: 2/11 = 18.2%. Wall clock: repeat 0 s on gap_seconds; Annex D surrogate (elapsed-to-next) 89.5% but 382 of 427 s is one row (local-0045 → run stop). Rounds = run windows, derived, 0 events outside.
Ruling: literal 0.0% would fire the <15% falsifier only as an artifact of an empty field — missing data, not measured first-touch work; not rounded into FALSIFIED. Measurable derived readings 18.2% and 35.8% — in-band. Wall-clock clause unmeasurable. INCONCLUSIVE.
Provenance: in=1650 out=1650 · in=1650 out=113 (STEWARD) · in=113 out=53 (mobo/local) · in=53 out=53 (3 run windows) · in=53 out=11 (worker_dispatched) · in=113 out=60 (complement).

## H034 — Q27 — VERDICT: CONFIRMED
Confirm: ≥ 1 OD id shows both outcome classes at the same or adjacent template version. Falsify: every multiply-dispatched OD id is same-class every time.
Raw: CUT A primary (strictly scoped keys, path evidence): 22 scoped OD keys, 2 dispatched more than once, both carrying both outcome classes (mobo:local:OD-6, mobo:web:OD-6); 0 same-class; 0 UNKNOWN-contaminated. mobo:web:OD-6 — PR #110 backlog-only → PR #113 plan (same plan file), both at v0.4.41, 957 s apart. mobo:local:OD-6 — PR #102 backlog-only at v0.4.37 → PR #109 plan at v0.4.41. CUT B (bare number): adds anvil:*:OD-1 — backlog vs backlog+plan, both v0.4.45, same round, 374 s apart. Ledger corroboration: web-0067 "The steward wrote no plan — it filed BL-15 and stopped"; web-0086 "The plan got written this time."
Ruling: mobo:web:OD-6 satisfies the confirm under the STRICT scoped reading with zero template-version difference; falsifier requires every repeat id same-class and two scoped keys are both-class. CONFIRMED on both cuts. UNKNOWNs never counted as same-class.
CONTESTED pair left standing: this answers only H034 (divergence occurred). It does NOT answer H011's why (semantic content vs sampling), which remains STILL BLOCKED; AGENT-ROUND2's position stands quoted, unresolved.
Provenance: in=1650 out=616 (mobo, files_touched mobo-only) · in=616 out=38 (docs/plans/ or docs/BACKLOG.md) · in=38 out=38 (with pr_number) · in=19 out=16 (PR-groups with OD in subject) · in=616 out=9 (WORKER_RESULT steward-od-N corroboration) · in=1650 out=1034 (anvil) · in=1034 out=1034 (files_touched null on all) · in=1034 out=19 (paths-touched notes A2) · in=19 out=4 ({plan,backlog} AND ≥1 OD) · in=1034 out=10 (A3 ledger anchors) · in=10 out=10 (≥1 OD) · in=10 out=6 (widened, dedup).

## Cluster summary
H001 INCONCLUSIVE · H017 INCONCLUSIVE · H002 INCONCLUSIVE · H025 FALSIFIED · H033 INCONCLUSIVE · H034 CONFIRMED.
Places where numbers/verdict tension is stated: H025's R3, H017's named-id tension.
