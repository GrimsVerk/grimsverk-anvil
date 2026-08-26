# Cluster QUEUE — sub-orchestrator verdict report (verbatim, as received)

Ruler: Fable sub-orchestrator. Authors: 5 independent Opus workers; none ruled on their own output.
Query files: queries/Q08-uncertainty-counter.md, Q12-planless-od.md, Q18-depth-unbuilt.md, Q21-zerocross-refill.md, Q22-cardinality.md; shared derivation cluster-queue-intermediate.json (all 1650 events; Q12 and Q18 independently recomputed its booleans with 0 mismatches).

## H006 (Q08) — VERDICT: FALSIFIED
Falsify arm: "the counter reaches 0 at three or more other iterations that did not produce ORCHESTRATE."
Raw: anvil web 3.2 iteration 13 (boundary web:0815, 10:19:00Z): counter_before = 0, counter_after = 0, open set = [] — identical under all 6 filing×ruling rule combinations, both orderings, both lane groupings. Zero boundaries elsewhere (primary rules): anvil:local 80 of 80, anvil:web 26 of 28, mobo:local 30 of 46, mobo:web 15 of 23. Plan-literal ruling rule (ruling_kind non-null — null on all 616 mobo rows): mobo:local 0, mobo:web 2, anvil unchanged. ORCHESTRATE: exactly 1 record (web:0816, iteration null), in the it-13 segment.
Under every variant the count of other zero boundaries is ≥ 105 vs threshold 3. Confirm's first clause (0 at it13) holds; second clause fails everywhere.
Caveat stated: the anvil decrement never fires (0 of 21 anvil rulings close any filing; all 8 anvil filings are undated round-3.6 backlog entries) — anvil zeros substantially reflect invisible filings. Falsification does not rest on anvil alone: mobo:local contributes 30 zero boundaries with real filings (8) and rulings (8 closures).
Provenance: in=1650 out=1650 (no tier filter) · in=1650 out=1157 (non-null ts; rest keep file order carry-forward) · in=1650 out=421 (non-null iteration = boundary openers) · in=1650 out=22 (filing rule F1) · in=1650 out=21 (ruling R1) · in=1650 out=49 (ruling R2).
Note: null-iteration is 74.5% corpus-wide (anvil:local 85.0%, anvil:web 88.3%) — the sampling grid sits on a quarter of the corpus.

## H012 (Q12) — VERDICT: FALSIFIED (both falsify arms fire; CONTESTED dispute #4 left standing)
Raw: plan-less OD count AT the ORCHESTRATE (web:0816): 16 (primary, carry-forward); 10 round-blind; 6 file-order; 3 file-order+round-blind — never 0 under any of 8 variant×ordering combinations → falsify arm 2 ("count ≥ 1 at the ORCHESTRATE itself") fires. Zero-count sample points: 10 of 214 (mobo:local 1, mobo:web 1, anvil:local 8, anvil:web 0); phases selected there: ORACLE 6, WAIT 4 → falsify arm 1 ("count = 0 yet routed to ORACLE or STEWARD") fires on the 6 ORACLE routings. 58 distinct scoped OD ids first-seen on rulings; 23 closed by a landed plan (all mobo); 35 ruled-but-never-planned. Sampling: mobo:local 42 genuine driver selection points; anvil:local 95, anvil:web 34 genuine-by-subclass; mobo:web NONE — 43 SUBSTITUTED ledger phase-row transitions, labelled per the plan's instruction.
Tension stated: all 28 anvil merge records carry empty ids_referenced, so anvil plan-linkage is UNKNOWN and anvil open-counts (incl. the 16) may be inflated by unseen plans. Cannot rescue the confirm (count must be 0; it is ≥ 3 under every ordering) and arm 1 fires on mobo:local where linkage works. CONTESTED dispute #4 (precedence: finding vs hypothesis) untouched.
Provenance: in=1650 out=1650 (load, no tier filter) · in=1650 out=1650 (paired lanes) · in=1650 out=214 (phase-selection sample points) · in=1650 out=177 (SUBSTITUTED sampling: iteration boundaries = Q08's grid).

## H022 (Q18) — VERDICT: FALSIFIED (a falsify arm fires under every queue variant; which arm differs by variant)
Raw (178 sample points = 177 boundaries + ORCHESTRATE):
| queue variant | depth==0 & merged-unbuilt TRUE | depth==0 & UNKNOWN | depth>0 & TRUE | depth==0 (any) |
| QA plan-literal (first-seen minus ruling_kind) | 0 | 0 | 85 | 4 |
| QB (first-seen minus R2) | 0 | 0 | 85 | 12 |
| QC (Q08 primary: filings minus R2) | 62 | 37 | 23 | 152 |
| QD (anvil-shaped: BL minus OD) | 0 | 0 | 85 | 12 |
At it13/ORCHESTRATE: depth QA=17, QB=17, QC=0, QD=3; slice state TRUE (3 merged round-3.2 plans, none built). Under QA/QB/QD: nonempty queue at it13 → falsify arm 2; also zero both-true iterations exist at all. Under QC: 62 other both-true points (mobo:local 22, mobo:web 10, anvil:local 11, anvil:web 19), following phases STEWARD 22, WAIT 18, ORACLE 11, PLAN 6, None 5 → falsify arm 1. Slice state over 178 points: TRUE 85, FALSE 56, UNKNOWN 37 (all anvil; 32 of 39 anvil plan-merge candidates unresolvable). Second conjunct computed, not dropped; three round-3.2 web plans recovered from ledger prose (PM-A2), verified against git (run/web force-rebuilt 13:00:38Z).
No variant confirms; every variant falsifies through one arm or the other. anvil web 3.2 contains zero ruling records and zero filings, so QA/QB can never decrement there — structural degradation stated, not resolved.
Provenance: in=1650 out=1650 (load) · in=1650 out=1650 (intermediate reused) · in=1650 out=1650 (paired lanes) · in=1650 out=178 (sample points).

## H026 (Q21) — VERDICT: FALSIFIED under the only workable ruling rule; vacuous (INCONCLUSIVE) under the plan-literal rule — recorded as FALSIFIED with the sensitivity as part of the verdict
Raw: real zero-crossings (depth >0 then back to 0): anvil:local 0 (2 never-positive), anvil:web 0 (4), mobo:local 7, mobo:web 1 — total 8, all outside anvil-web-3.2, so the vacuity precondition does NOT hold. anvil:web 3.2 itself: 0 real crossings — depth rises 0→5→20, never returns. Refill within ≤2 iterations over the 8 crossings: 6 have ≥1 refill; 2 have none (mobo:local local-0013 it 2 — zero persisted 4 consecutive segments — and local-0018 it 3). verdict=='HIGH' occurs 0 times anywhere; verdict null on 22/22 filings and 52/52 new-BL records. Confirm's "HIGH-class BL id" unmeasurable as written; 0 HIGH refills by either reading. Sensitivity: plan-literal closure rule (ruling_kind non-null, null on ALL 616 mobo rows) → 0 real crossings anywhere → vacuous.
Ruling: the falsify arm ("any mobo (or anvil non-3.2) queue-zero persisted ≥2 iterations without new filings") is HIGH-independent and fires on measured data (local-0013). Confirm cannot fire (no HIGH exists). The only nothing-fires reading is the plan-literal rule, structurally impossible for mobo — treating it as operative would report field absence as evidence. Defensible alternative stated: INCONCLUSIVE (vacuous under plan-literal rules); both readings in the query file.
Provenance: in=1650 out=1650 (load, no tier filter) · in=1650 out=272 (OD/BL-referencing records) · in=1650 out=21 (R1) · in=1650 out=49 (R2) · in=1650 out=22 (F1) · in=1650 out=5 (HIGH-token substitute in notes/raw) · in=1650 out=16 (file_class backlog, anvil-only) · in=1650 out=28 (mobo backlog stand-in: BACKLOG.md path).
Cross-reference: H013's confirm asserts the mobo open-count is nowhere zero — Q21's 8 real mobo crossings bear on that.

## H027 (Q22) — VERDICT: INCONCLUSIVE (neither arm fires on the claim's own denominator)
Raw (n=151 dispatch events; anvil subclasses worker_dispatch_log 34, fix_session_dispatched 12, dispatch_without_outcome 1):
| OD/BL cardinality | count | % of ALL (n=151) | % of id-bearing (n=14) |
| 0 | 137 | 90.7% | — |
| 1 | 5 | 3.3% | 35.7% |
| 2 | 2 | 1.3% | 14.3% |
| ≥3 | 7 | 4.6% | 50.0% |
Confirm ("≥90% cardinality 1; none ≥3") fails on both clauses (cardinality-1 = 3.3%/35.7%; 7 dispatches ≥3, max 6: web-0064, web-0102, web-0109). Falsify ("multi-id ≥10%, or cardinality rises with depth"): multi-id 6.0% of all dispatches — under threshold on the claim's own denominator; 64.3% on id-bearing. Cardinality FALLS with depth (mobo:web means: depth 0 → 2.92, depth 1 → 1.60, depth 3 → 0.00); depth≥3 cell n=1. Neither arm fires on the stated denominator → INCONCLUSIVE. Load-bearing fact: 90.7% of dispatches carry zero OD/BL ids; all 14 id-bearing dispatches in one lane (mobo:web); corpus cannot distinguish "referenced nothing" from "extractor recorded no reference". Both denominator readings reported; not rounded.
Provenance: in=1650 out=151 (worker_dispatched incl. anvil subclasses) · in=151 out=14 (>=1 OD/BL id) · in=151 out=18 (>=1 id any family) · in=1650 out=1650 (depth walk covers all) · in=151 out=151 (depth computable).

## Cluster summary
| hypothesis | verdict | one-line basis |
| H006 | FALSIFIED | ≥105 other zero boundaries vs threshold 3 (robust to all variants); anvil-zero caveat stated |
| H012 | FALSIFIED | count 16 (never 0) at the ORCHESTRATE; 6 zero-count points routed to ORACLE; anvil linkage UNKNOWN stated |
| H022 | FALSIFIED | every variant fires a falsify arm (nonempty queue at it13 under QA/QB/QD; 62 other both-true under QC); 37 UNKNOWN slice states |
| H026 | FALSIFIED | crossing with 4 zero segments and no refill; HIGH unmeasurable (0 occurrences); plan-literal reading vacuous, stated |
| H027 | INCONCLUSIVE | confirm fails; falsify under-threshold on own denominator (6.0% < 10%); premise nearly absent |
Retries: none — all five workers succeeded first dispatch. No-tier-filter choice deliberate on all five queries.
