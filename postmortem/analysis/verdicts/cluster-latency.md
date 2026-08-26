# Cluster LATENCY — rulings by the top orchestrator (Fable)

The LATENCY sub-orchestrator (fork) terminated on a session-limit API error before
reporting. Its three Opus workers had already written complete query files to disk:
queries/Q15-latency-floor.md, queries/Q17-drain-rates.md, queries/Q04-check-join-r32.md
(+ cluster-latency-intermediate.json, 61 per-PR rows). Nothing was re-run. The top
orchestrator ruled directly from those files. Raw numbers verbatim.

## H016 (Q15) — VERDICT: INCONCLUSIVE (confirm's WAIT clause fails; no falsify arm fires)
Confirm: floor 80–120 s in every lane, |ρ| < 0.3 against size, mobo-local WAIT wall clock
within ±20% of (PR count × median latency). Falsify: ρ > 0.5, or floors differ > 2× across lanes.
Raw (primary n=59 PRs; open = pr_opened event or open-pr check started_at; merge = commit
metadata > run report > ledger): per-lane median open→merge mobo/local 102 s (n=25, p10 68),
mobo/web 119 s (n=17, p10 93), anvil/local 94 s (n=5, p10 66), anvil/web 115 s (n=12, p10 95);
pooled median 111 s. Cross-lane spread of medians 119/94 = 1.27×; of p10 95/66 = 1.44×.
Size (mobo only, files_touched null on all 1034 anvil rows; n=40): Spearman ρ pooled +0.164,
mobo/local −0.060, mobo/web +0.409 (n=15, 3 distinct x); p95-trimmed pooled +0.015.
WAIT: mobo-local WAIT wall clock 1864 s (83 non-null gaps) vs 25 × 102 = 2550 s → 0.731
(−26.9%), outside the ±20% band [2040, 3060].
Ruling: floors 80–120 ✓ on all four medians; |ρ| < 0.3 ✓ on the pooled statistic (0.409 on
the 15-PR web subgroup is < 0.5 and > 0.3 — stated); WAIT clause ✗ (−26.9%). Falsify: ρ > 0.5
nowhere (max 0.409); lane floors 1.27–1.44× < 2×. Neither arm fires → INCONCLUSIVE.
Note: 2 negative-anchor PRs (anvil #42, mobo #131) dropped, not corrected; anvil #35 no merge
timestamp; mobo #142/#144 no open anchor.
Provenance: in=1650 out=110 (pr_merged) · in=64 out=63 (merge ts) · in=63 out=61 (open anchor)
· in=61 out=59 (open precedes merge — PRIMARY) · in=59 out=40 (size proxy, mobo commit
metadata) · in=1650 out=287 (mobo local) · in=287 out=101 (WAIT) · in=101 out=83 (gap non-null).

## H021 (Q17) — VERDICT: INCONCLUSIVE (confirm clause 1 fires; clause 2 rule-dependent; clause 3 not derivable; falsify arm 1 does not fire; arm 2 borderline on n=3 vs 2)
Confirm: round-3.2 post-09:35 median latency ≤ 30 s vs ≥ 90 s in all gated rounds; 3.2 plan-drain
rate ≥ 2× anvil web 3.6's; 3.6's projected drain time exceeds its remaining duration at every point.
Falsify: anvil web 3.6 drained its plan queue to zero (H1's count reaches 0) and still routed to
ORACLE/STEWARD; or 3.2's pre-/post-09:35 drain rates are indistinguishable.
Raw: SOURCE A (GitHub API anchors, tier "api", 32 merged anvil PRs): 3.2 post-09:35 median 18 s
(n=3: 17, 18, 21 — PRs #23 #24 #25, all merged before review completion), pre-09:35 median 101 s
(n=11); gated rounds 3.5 median 193 s (n=1), 3.6 median 109 s (n=16) → clause 1 ✓.
SOURCE B (corpus anchors, thinner): post-09:35 n=1 = 189 s (PR #24 ledger row, reconstructed,
merge drift +166 s vs API) — the corpus tier alone does NOT show the drop.
Plan-drain rate 3.2/web vs web-3.6, by rule (anvil file_class is evidence-source, so the plan's
literal "file_class = plan" is not computable; three substitutes): P-A branch-name 0.000/h vs
1.489/h = 0.00× (branch null on every web 3.2 PR); P-B PR-joined text 1.296 vs 0.993 = 1.31×;
P-E event-level text 2.160 vs 0.993 = 2.18×; all merges 5.616 vs 2.978 = 1.89× → clause 2 fires
only under P-E.
Clause 3: needs the queue size per point (Q12's reconstruction); Q17 emits Q*(t) = largest queue
drainable in remaining lifetime (web 3.6: 18 after #43 → 0 after #56). Q12 gives no per-point
count for web 3.6 → not derivable.
Falsify arm 1: Q12 zero-count sample points anvil:web = 0 of 34 (anvil:local 8); web 3.6 depth
never zero → arm does not fire. Arm 2: 3.2/web pre vs post: P-E 2.013/h vs 2.425/h (3 vs 2
plan-landing merges); new-plans-only 1.342 vs 1.213/h; all merges 4.698 vs 7.275/h — within
~20% on plan-landing counts of 3 and 2 — not distinguishable at that n, not clearly equal.
Ruling: one clause confirmed on API tier and contradicted on corpus tier; the other two clauses
rest on an operationalization the plan did not fix or on data Q17 could not derive. Not rounded
→ INCONCLUSIVE. CONTESTED dispute #2 (H021 vs H005/H023) untouched.
Provenance: in=1650 out=1034 (anvil) · in=1034 out=541 (parsable ts) · in=91 out=43 (anvil checks)
· in=43 out=32 (merged) · in=32 out=31 (SOURCE A valid) · in=32 out=24 (SOURCE B) · in=24 out=23
(valid) · in=1034 out=56 (merge records) · in=56 out=34 (distinct merges) · in=34 out=33 (dedup)
· in=541 out=520 (clock-timed) · in=520 out=54 (W1) · in=520 out=101 (W2).

## H005 (Q04) — VERDICT: INCONCLUSIVE (in-band: 17.65% between the ≤10% confirm and the <3× falsify)
Confirm: ≥1 merge-before-review-conclusion PR strictly before 10:24:29Z, AND the pre-ORCHESTRATE
five-PR median open→merge ≤ 10% of the protected-window median. Falsify: every 3.2 merge concluded
its check first, or the earliest premature merge postdates 10:24:29Z, or the medians differ < 3×.
Raw (11 round-3.2 web PRs joined 11/11 to pr_checks.jsonl; merge = API merged_at): premature
merges #23 (09:35:21Z, review ended 58 s later), #24 (09:44:14Z, +76 s), #25 (09:53:28Z, +80 s);
earliest 09:35:21Z = 2948 s before the ORCHESTRATE anchor 10:24:29Z (web:0816). Five PRs
preceding ORCHESTRATE [18, 20, 23, 24, 25] latencies [122, 153, 21, 17, 18] → median 21 s (same
by open order). Protected window [11,13,14,16,17,18,20] median 119 s. Ratio 21/119 = 17.65%;
inverse 5.67×. Second baseline (web round-final, n=12) 115.5 s → 18.18%, 5.50×.
Ruling: clause 1 ✓; clause 2 ✗ (17.65% > 10%). Falsify: premature merges exist, precede the
anchor, and medians differ 5.67× ≥ 3× → no arm fires. In-band → INCONCLUSIVE. Triage PARTIAL
stands: the join covers #23–#25 only; #26–#34 were never fetched.
Provenance: in=1650 out=1034 (anvil) · in=1034 out=401 (web) · in=401 out=53 (round 3.2) · in=11
out=11 (joined) · in=11 out=3 (premature) · in=11 out=10 (open+merge) · in=10 out=5 (five latest)
· in=10 out=7 (protected) · in=61 out=12 (round-final web baseline).

## H023 (Q04) — VERDICT: INCONCLUSIVE (4 of the 7 named PRs are uncollected; the margin itself has two values)
Confirm: summed avoided wait ≥ the ~25-minute margin. Falsify: summed avoided wait < the margin,
or merges in the ungated window did not precede review completion.
Raw: named PRs [23, 24, 25, 26, 27, 28, 30]; covered [23, 24, 25]; absent [26, 27, 28, 30] from
BOTH pr_checks.jsonl and events_unified.jsonl. Avoided wait (review completed_at − merged_at):
58 + 76 + 80 = 214 s (3.57 min) — identical under sums [A] named, [B] all covered 3.2 merges,
[C] iterations 6–12. PR #30 git merge 10:46:44Z (preflight-q19.md); its review end 10:49:15Z is
ledger prose only → not summed (would add 151 s). Margin: vs the plan's "~10:49Z" 1471 s
(24.5 min) → 214/1471 = 14.55%; vs events_unified the ORCHESTRATE (10:24:29Z) is the LAST
timestamped web-3.2 event → margin 0 s, and 214 > 0.
Ruling: on collected data the sum is 14.55% of the plan's margin (falsify side), but 4 of 7 named
PRs contribute nothing because they were never collected (the missing four would need to average
314 s each to reach the margin; the covered three average 71 s), and against the events-file
margin (0 s) the confirm fires. Second falsify arm does not fire (all three covered merges
preceded review end). Partial coverage plus a margin that depends on an anchor outside the corpus
→ INCONCLUSIVE. CONTESTED dispute #2 untouched.
Provenance: in=11 out=3 (premature) · in=7 out=3 (named PRs present) · in=3 out=3 (preceded
review) · in=3 out=3 (iterations 6–12).

## Cluster summary
H016 INCONCLUSIVE · H021 INCONCLUSIVE · H005 INCONCLUSIVE · H023 INCONCLUSIVE.
Retries: sub-orchestrator fork failed (session limit); no worker re-run — files were complete.
