# Cluster PROSE — sub-orchestrator verdict report (verbatim, as received)

Ruler: Fable sub-orchestrator. Authors: Opus workers (Q03, Q10, Q24).
Query files: queries/Q03-ruling-size.md, Q10-steward-yield.md, Q24-oracle-duration.md.

## H015 (Q03) — VERDICT: FALSIFIED

Falsifier: "ρ ≤ 0.2, or ruling size is flat or declining over the day." Confirm needed ρ ≥ 0.5 in mobo local AND last-quartile ≥ 2× first-quartile.

Raw numbers: Spearman ρ mobo/local n=8: +0.1905; mobo/web n=6: −0.4286; repo mobo n=14: −0.1473. Quartile means mobo/local first 6712.5 → last 6899.5, ratio 1.028; mobo/web 3903.5 → 3745.0, ratio 0.959 (k=1 rule: 0.777). Anvil: ρ not computable — 0 of 21 anvil ruling events carry any byte measure; all 21 share date-only timestamp 2026-08-20T00:00:00Z. ρ-vs-cum and ρ-vs-ordinal identical in every computable scope. Recorded+derived restriction changes no mobo digit.

Basis: mobo local ρ = 0.1905 ≤ 0.2 (falsify threshold), quartile ratio 1.028 flat. Small-n caveat (8). Band (0.2–0.5) not entered.

Provenance: in=1650 out=21 (ruling_kind non-null) · in=1650 out=49 (event_class ruling_issued) · in=8 out=8 (mobo/local non-null bytes) · in=20 out=6 (mobo/web non-null bytes) · in=21 out=0 (anvil non-null bytes) · in=49 out=14 (recorded+derived restriction).
Note: ruling_kind non-null selects only the 21 anvil rulings; mobo rulings are event_class=="ruling_issued" (28, of which 14 carry bytes). oracle_bytes_added is a dict; bytes_added used.

## H035 (Q03) — VERDICT: FALSIFIED

Falsifier: "Ratio ≤ 1.1, or the slope is negative in either repository."

Raw numbers: mobo tercile ratio first→last: 1.125 (ceil rule, k=5) / 0.921 (floor rule, k=4). Slope sign per repo: mobo negative, −41.11 bytes/ruling. anvil: not computable (0 byte-bearing rulings). Per-lane slopes: mobo/local +80.69, mobo/web −94.11.

Basis: mobo repository slope negative — "negative in either repository" fires regardless of tercile rule. Anvil half of confirm unrunnable (cannot confirm), but falsifier does not need it. Tension stated: ceil-rule tercile ratio (1.125) sits in the 1.1–1.5 band; verdict rests on the slope arm.

Provenance: same Q03 lines (one shared pass).

## H008 (Q10) — VERDICT: INCONCLUSIVE (degenerate y-variable — stated tension with the literal falsifier text)

Confirm: rates decline across all four quartiles and Q4 < 0.5×Q1. Falsify: flat within noise, or Q4 ≥ Q1, or non-monotonic with Q2/Q3 minimum.

Raw numbers: D1 (phase=STEWARD AND event_class=worker_dispatched), n=18, quartile rates [0.0000, 0.0000, 0.0000, 0.0000] — pr_number null on all 18 dispatch rows. Only 2 of 78 STEWARD rows repo-wide carry any pr_number (web-0067 PR 85, web-0112 PR 108 — both lane web, reconstructed, neither a dispatch). D2 (all 78 STEWARD rows) [0.0645, 0, 0, 0]; D3 (episode-joined) [0.4, 0, 0, 0] — every non-zero rate rests on those same two web events.

Basis: literally the falsifier fires (all-zero is flat; Q4 ≥ Q1 at 0 ≥ 0), but the y-variable is structurally empty on the rows the claim ranges over — vacuity principle → INCONCLUSIVE (vacuous: dispatch events never carry pr_number in this corpus).

Provenance: in=1650 out=616 (mobo) · in=616 out=14 (bytes non-null) · in=14 out=14 (non-null ts) · in=616 out=78 (STEWARD) · in=78 out=78 (non-null ts) · in=78 out=18 (D1) · in=78 out=78 (D2) · in=18 out=18 (D3).

## H029 (Q24) — VERDICT: INCONCLUSIVE (literal query returns n=0; nearest substitute lands between thresholds at n=8)

Confirm: last-quartile median ≥ 1.5× first AND correlation positive. Falsify: flat/falling, or correlation negative.

Raw numbers: literal filter 1650 → 616 → 287 → 200 → 0 (worker_role=='oracle'): worker_role populated on 0 of 616 mobo rows (all 126 non-null values corpus-wide are anvil). S1 (actor_role=='oracle', literal gap_seconds): n=21, all gap_seconds = 0 — undefined. S2 (dispatch→result intervals recomputed from timestamps; 8/8 pairs): n=8, quartile medians 395.0 / 304.0 / 251.0 / 500.0 s; last/first = 1.2658 (< 1.5); Spearman ρ = +0.0476. gap_seconds is NOT the dispatch→result interval in this corpus (all 21 oracle rows carry 0 while timestamps sit 158–668 s apart).

Basis: plan's query unrunnable as written (role field empty on mobo); nearest substitute in-band at small n. INCONCLUSIVE.

Provenance: in=1650 out=616 (L1 mobo) · in=616 out=287 (L2 local) · in=287 out=200 (L3 recorded) · in=200 out=0 (L4 worker_role oracle) · in=200 out=28 (S1a actor_role oracle) · in=28 out=21 (S1b gap non-null) · in=200 out=23 (S2a worker_dispatched) · in=23 out=8 (S2c oracle-stamp notes) · in=8 out=8 (S2e matched results) · in=200 out=163 (G1 gap non-null).

## Cluster summary
H015 FALSIFIED · H035 FALSIFIED · H008 INCONCLUSIVE (vacuous y) · H029 INCONCLUSIVE.
Cross-cluster notes: worker_role is anvil-only; gap_seconds is 0 on non-driver mobo rows; dispatch rows never carry pr_number.
