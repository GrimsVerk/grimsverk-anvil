# Hypothesis test results — 40 in / 40 out

Corpus: `postmortem/reconciled/events_unified.jsonl` (1650 records) + `postmortem/api/pr_checks.jsonl` (91 PRs), read only through the frozen harness `harness.py` (1.0.1-frozen-20260826).
Verdict vocabulary: CONFIRMED · FALSIFIED · INCONCLUSIVE · NOT RUN (reason). In-band = INCONCLUSIVE; vacuous = INCONCLUSIVE; contested disputes not resolved.
Full raw output, code and provenance chain: `queries/Qnn-*.md`. Ruling text with numbers: `verdicts/*.md`. Numbers below are copied verbatim from those files, not digested.

## Tally
| verdict | n | hypotheses |
|---|---|---|
| CONFIRMED | 4 | H003 H004 H024 H034 |
| FALSIFIED | 11 | H006 H010 H012 H015 H022 H025 H026 H028 H035 H037 H038 |
| INCONCLUSIVE | 23 | H001 H002 H005 H007 H008 H009 H013 H014 H016 H017 H018 H019 H020 H021 H023 H027 H029 H031 H032 H033 H036 H039 H040 |
| NOT RUN | 2 | H011 (Q31 — no collected prompts/responses, no DESIGN.oracle.md) · H030 (Q33 — release-timestamp fixture does not exist) |
| **total** | **40** | |

## Per hypothesis
Columns: id · verdict · key numbers · query · primary provenance line (in→out) · ruling file.

| id | verdict | key numbers (verbatim) | query | primary provenance | ruling |
|---|---|---|---|---|---|
| H001 | INCONCLUSIVE (in-band) | literal ids_referenced grouping EMPTY (0/53 rows); derived notes-token modal OD-6 = 36.4% (P4 explicit, n=11) / 30.0% (episode-filled, n=20) / 32.1% (P1, n=53); band 25–50%; pr_number null fraction 1.000 | Q02 | 1650→616→287→53 (STEWARD) →11 (P3) | verdicts/cluster-steward.md |
| H002 | INCONCLUSIVE (readings fire opposite arms) | STEWARD dispatches 11; file_class=='plan' ratio 0/11 = 0.0000 (value does not exist in vocabulary); docs/plans/ path reading 7/11 = 0.6364; phase PLAN in mobo/local = 0 | Q05 | 1650→616→287→11 (P_A) | verdicts/cluster-steward.md |
| H003 | CONFIRMED | n=83 WAIT gaps; top-5 share 96.73% (≥60); median 0.0 s (<120); p90 3 s; max 554 s | Q06 | 1650→616→287→200→101→83 | verdicts/direct-rulings.md |
| H004 | CONFIRMED | 4 fix/repair dispatches on PR #133 before exit-3 (local-0256/0263/0271/0278, it22–25); 0 elsewhere; 4 ≥ 4 | Q07 | 1650→616→58 (dispatches) →4 | verdicts/direct-rulings.md |
| H005 | INCONCLUSIVE (in-band) | premature merges #23 #24 #25 (earliest 09:35:21Z, 2948 s before ORCHESTRATE); five-PR median 21 s vs protected median 119 s = 17.65% (confirm ≤10%; falsify <3×; observed 5.67×) | Q04 | 1650→1034→401→53; 11→11 joined; 11→3 premature; 10→5; 10→7 | verdicts/cluster-latency.md |
| H006 | FALSIFIED | counter = 0 at web it13 (boundary web:0815); other zero boundaries ≥105 (anvil:local 80/80, anvil:web 26/28, mobo:local 30/46, mobo:web 15/23) vs threshold 3, all 6 rule variants | Q08 | 1650→1650; 1650→421 (boundaries); 1650→22 (F1); 1650→21 (R1) | verdicts/cluster-queue.md |
| H007 | INCONCLUSIVE (vacuous) | mean new uncertainty ids per usable ruling 0.0000 (n=14 usable, 14 dropped null-iteration); local n=0; 7/8 filings unwindowable stranding 11 new ids | Q09 | 1650→616→28 (ruling_issued) →14 usable; 616→8 filings →1 windowable | verdicts/cluster-firstseen.md |
| H008 | INCONCLUSIVE (vacuous y) | D1 n=18 quartile rates [0,0,0,0] — pr_number null on all 18 dispatch rows; only 2/78 STEWARD rows carry pr_number | Q10 | 1650→616→78 (STEWARD) →18 (D1) | verdicts/cluster-prose.md |
| H009 | INCONCLUSIVE (window substitution) | 36 collided bare ids (18 BL + 18 OD); envelope basis 36/36 mutually-active, 0 non-overlapping; run-window basis 22/36 (61.1%), 14 non-overlapping; round null on all 616 mobo rows | Q11 | 1650→616→198 (id-bearing) ; 36 collisions | verdicts/direct-rulings.md |
| H010 | FALSIFIED (arm 3) | anvil web ORACLE event-count share 59.76%; mean interval ratio recon÷recorded pooled 1.79× (mobo 4.55×, anvil 0.86×) < 5×; distinct phases/iteration recorded 1.067 vs reconstructed 1.222 (higher) | Q01 | 1650→616 / 1034; 1157 timestamped →465 | verdicts/direct-rulings.md |
| H011 | NOT RUN (still blocked) | postmortem/imported/ is 100% find_best_mobo; 34 worker logs have responses, 0 prompts; no DESIGN.oracle.md anywhere | Q31 (no query) | — (triage.md) | verdicts/direct-rulings.md |
| H012 | FALSIFIED (both arms) | plan-less OD count at ORCHESTRATE (web:0816) = 16 (primary) / 10 / 6 / 3 — never 0; zero-count points 10/214 routed ORACLE 6, WAIT 4; 58 OD keys, 23 closed by plan (all mobo), 35 never planned | Q12 | 1650→214 (selection points); 1650→177 (boundaries) | verdicts/cluster-queue.md |
| H013 | INCONCLUSIVE | web mint/retire ratio INF (primary M1×V2; retire 0), other combos 1.30–2.00; web open-count never returns to 0 (minima 1–4); local mint 0 / retire 0 (0/0) — mobo-local ORACLE 36/36 and STEWARD 54/54 rows carry zero ids; file_class=='plan' absent (V1 = 0 merges) | Q13 | 1650→616; 549→322→156 (OD/BL/R keys); 82 merges →0 (V1) →13 (V2) →65 (V3) | verdicts/cluster-firstseen.md |
| H014 | INCONCLUSIVE (outside both arms) | seed set {BL-1..4} recovered; rounds whose rulings reference the complete set: 0 of 18; anvil web 3.2 has 0 ruling events; 4 ruling-bearing rounds reach {BL-3,BL-4}, miss {BL-1,BL-2} | Q14 | 1034→8 (seeded-bait rows); 916→21 (rulings) | verdicts/direct-rulings.md |
| H015 | FALSIFIED | Spearman ρ mobo/local +0.1905 (n=8) ≤ 0.2; quartile ratio 1.028; mobo/web ρ −0.4286 (n=6); anvil 0/21 rulings carry bytes | Q03 | 1650→49 (ruling_issued); 8→8 local bytes; 20→6 web bytes; 21→0 anvil bytes | verdicts/cluster-prose.md |
| H016 | INCONCLUSIVE | medians mobo/local 102 s (n=25), mobo/web 119 (17), anvil/local 94 (5), anvil/web 115 (12); lane spread 1.27× (<2×); ρ pooled +0.164 (n=40 mobo), mobo/web +0.409; WAIT 1864 s vs 25×102 = 2550 s → 0.731 (outside ±20%) | Q15 | 1650→110→64→63→61→59 (primary) →40 (size) ; 287→101→83 (WAIT) | verdicts/cluster-latency.md |
| H017 | INCONCLUSIVE (in-band) | R1001 occurs 0 times; OD-5 wall-clock share 15.4% (gap_seconds, 52 s base) / 1.4% (episode span, 13770 s); top id OD-6 40.4% / 45.4% (falsify needs top <30%) | Q02 | same as H001 | verdicts/cluster-steward.md |
| H018 | INCONCLUSIVE (vacuous) | gaps > 600 s: 0 of 83 (max 554 s); PR #85 not in population; 0/32 joinable windows contain a full check-completion set | Q32 | 83→0 (>600 s); 83→14→9 (joinable) | verdicts/direct-rulings.md |
| H019 | INCONCLUSIVE | anvil web ORACLE wall-clock share all tiers 79.66% / 92.50%; derived-only 64.78% (>57%); reconstructed 73.76% (gap ~9 pts, not within 5) | Q01 | 275 timestamped anvil-web →75 phase-carrying | verdicts/direct-rulings.md |
| H020 | INCONCLUSIVE (insufficient sample) | verdict non-null 58/1650, overlap with ruling_kind 0; BL ids with verdict on any event 0/73; HIGH/MEDIUM/LOW never appear; HIGH n=0, non-HIGH n=0 | Q16 | 1650→58; 73→0 | verdicts/direct-rulings.md |
| H021 | INCONCLUSIVE | API tier: 3.2 post-09:35 median 18 s (n=3) vs pre 101 s (n=11), gated rounds 193 s (n=1) / 109 s (n=16); corpus tier post n=1 = 189 s; drain 3.2/web vs web-3.6: P-A 0.00×, P-B 1.31×, P-E 2.18×, all merges 1.89×; pre/post 3.2 plan-landing 2.013 vs 2.425/h (3 vs 2); Q12 zero-count anvil:web 0/34 | Q17 (+Q12 for falsify arm 1) | 1650→1034→541; 91→43→32→31 (A) →24→23 (B); 1034→56→34→33 merges | verdicts/cluster-latency.md |
| H022 | FALSIFIED (all variants) | at it13 depth QA 17 / QB 17 / QC 0 / QD 3, slice state TRUE; QC other both-true points 62; slice state over 178 points TRUE 85 / FALSE 56 / UNKNOWN 37 | Q18 | 1650→178 (sample points) | verdicts/cluster-queue.md |
| H023 | INCONCLUSIVE (partial) | avoided wait 58+76+80 = 214 s over 3 of 7 named PRs (#26 #27 #28 #30 uncollected); margin 1471 s vs plan's ~10:49Z (ratio 14.55%) or 0 s vs events file (ORCHESTRATE is the last timestamped web-3.2 event); PR #30 ledger-only review end would add 151 s | Q04 | 11→3 premature; 7→3 named present | verdicts/cluster-latency.md |
| H024 | CONFIRMED | PR #30 merge 9ae8471b (10:46:44Z) + head 7cfc10e5 in object store, 0 refs; diff 6 files +541/−5 incl. src/grimsverk_anvil/cli.py, convert.py, units.py (product) | Q19 (preflight-q19.md) | 1650→0 (pr 30); 91→0; git 2 commits found | verdicts/direct-rulings.md |
| H025 | FALSIFIED | 11 dispatches, 5043 s; R1 literal repeats 0/11 (0.0%); R2 worker-id proxy repeats 3 vs 8, 475 s vs 4568 s = 9.4% (≤15.8% with unmeasured episode); R3 liberal 95.5% (flagged, not primary) | Q20 | 1650→616→200→53→11 | verdicts/cluster-steward.md |
| H026 | FALSIFIED (sensitivity stated) | real zero-crossings: mobo:local 7, mobo:web 1, anvil 0; 6/8 refilled ≤2 iterations, 2 not (local-0013 it2 zero persisted 4 segments; local-0018 it3); verdict=='HIGH' 0 occurrences; plan-literal rule → 0 crossings (vacuous alternative reading) | Q21 | 1650→272 (OD/BL rows); 1650→21 (R1); 1650→22 (F1) | verdicts/cluster-queue.md |
| H027 | INCONCLUSIVE | n=151 dispatches; cardinality 0: 137 (90.7%), 1: 5 (3.3%), 2: 2, ≥3: 7 (max 6); multi-id 6.0% of all (<10%) / 64.3% of id-bearing (n=14, all mobo:web); cardinality falls with depth | Q22 | 1650→151→14 | verdicts/cluster-queue.md |
| H028 | FALSIFIED (small n) | exit_code==1 in field 0 times; 22 failure rows = 9 incidents; exit {1:1, 2:2, 3:1, null:5}; one kind per code; 4 kinds overall | Q23 | 1650→22 (failures) →9 incidents; 7→0 | verdicts/direct-rulings.md |
| H029 | INCONCLUSIVE | worker_role=='oracle' on mobo: 0/616 (literal n=0); S1 gap_seconds all 0 (n=21); S2 dispatch→result n=8 quartile medians 395/304/251/500 s, last/first 1.2658 (<1.5), ρ +0.0476 | Q24 | 1650→616→287→200→0 (literal); 200→23→8 (S2) | verdicts/cluster-prose.md |
| H030 | NOT RUN (still blocked) | 19-row release-timestamp fixture absent repo-wide; 4/19 version strings appear nowhere | Q33 (no query) | — (triage.md) | verdicts/direct-rulings.md |
| H031 | INCONCLUSIVE | anvil web 22/53 anchored events (41.5%) drift >300 s (median 24 s, p90 620, max 707); ORACLE share moves −0.1…+0.2 pt; only 53/275 timestamped anvil-web events re-timeable (19.3%); baseline 77.2% / 68.6% by rule | Q34 | 1650→578→177 (pr-bearing) ; 401→61 anchored | verdicts/direct-rulings.md |
| H032 | INCONCLUSIVE (vacuous, contested) | plan-literal pooled mean 0.000 (mobo/local n=10, mobo/web n=2, anvil/local n=4, anvil/web unreportable); 0/73 BL keys first-appear on STEWARD/PLAN or worker_result; relaxed lane reading pooled 4.250 (a) / 1.562 (b) | Q25 | 549→73 (BL); 1498→125 (STEWARD/PLAN) →12 (D1) →4 (D2) | verdicts/cluster-firstseen.md |
| H033 | INCONCLUSIVE (in-band) | literal ids_referenced repeat rate 0/53 (field empty); notes-derived 19/53 = 35.8% (67.9% of OD-naming); worker_dispatched only 2/11 = 18.2%; band 15–40% | Q26 | 1650→113→53→11 | verdicts/cluster-steward.md |
| H034 | CONFIRMED | 2 scoped OD keys dispatched >1×, both carry both outcome classes: mobo:web:OD-6 (PR #110 backlog-only → #113 plan, both v0.4.41, 957 s apart), mobo:local:OD-6 (#102 v0.4.37 → #109 v0.4.41); 0 same-class | Q27 | 1650→616→38 (plan/backlog paths) →16 PR-groups | verdicts/cluster-steward.md |
| H035 | FALSIFIED | mobo tercile ratio 1.125 (ceil) / 0.921 (floor); mobo slope −41.11 bytes/ruling (negative); local +80.69, web −94.11; anvil not computable | Q03 | same as H015 | verdicts/cluster-prose.md |
| H036 | INCONCLUSIVE | uncovered fraction run 1: 42.30% (A) / 20.67% (B); run 2: 25.78%; run 3: 19.38%; policies differ on one unpaired dispatch (local-0045, 382 s) | Q28 | 1650→616→287→200→23 dispatches →22 paired | verdicts/direct-rulings.md |
| H037 | FALSIFIED (2nd disjunct) | zero-filing plan-producing events 17–18 under plan-literal mobo selector (n=26), 23–24 (M3), 34–35 (U1), 69–70 (U2) — all > 5; ≥1-filing share 11.3–22.0% (<80%); target event filed 0 under all 3 substitutes | Q29 | 1650→26 (M1); 1650→53→38 (pre-ORCHESTRATE web 3.2) | verdicts/cluster-firstseen.md |
| H038 | FALSIFIED | MAX(iteration): mobo/local 26, anvil/local/3.2 14, anvil/web/3.2 13; ORCHESTRATE on exactly 1 record (anvil/web/3.2); 10 groups (391 records) iteration entirely null | Q30 | 1650→421 (iteration-bearing) | verdicts/direct-rulings.md |
| H039 | INCONCLUSIVE (in-band) | duplication 28.57% (events/canonical rounds) / 48.28% (gloss keys, raw rounds) / 41.18% / 47.62%; unresolvable 8/37 OD keys (anvil:web:3.2:OD-1..8); band 20–50% | Q35 | 1034→21 rulings; 37 OD keys →29 resolvable | verdicts/direct-rulings.md |
| H040 | INCONCLUSIVE | mobo density recorded local 40.819 ev/h vs reconstructed web 16.694 = 2.45× (1.92× on overlap); share-restriction half not computable (anvil web has 0 recorded records) | Q01 | 1650→616; 287 local / 266 web | verdicts/direct-rulings.md |

## The five CONTESTED disputes — both sides, unresolved
1. **H011 vs H034.** H034 CONFIRMED: the same OD id (mobo:web:OD-6, mobo:local:OD-6) produced both backlog-only and plan outcomes at the same template version. H011 NOT RUN: whether that divergence is semantic (prompt/response content) or sampling cannot be tested — no prompts, no DESIGN.oracle.md were collected. AGENT-ROUND2's position stands quoted in the plan; nothing here decides "why".
2. **H021 vs H005/H023 runnability.** H005 and H023 ran on the pr_checks join (PARTIAL: #23–#25 only; #26–#34 never fetched) and both landed INCONCLUSIVE. H021 ran on 32 merged anvil PRs and landed INCONCLUSIVE with its first clause confirmed on the API tier and contradicted on the corpus tier. The dispute over whether the BLOCKED tag should have held is not resolved by these outcomes.
3. **H019/H010 vs H031/H040 tier bias.** H010 FALSIFIED (distinct phases/iteration higher in reconstructed lanes); H019 INCONCLUSIVE (derived-only ORACLE share 64.78%, 9-pt tier gap); H031 INCONCLUSIVE (41.5% of anchored anvil-web events drift >5 min but share moves <1 pt, 81% un-retimeable); H040 INCONCLUSIVE (density 2.45×). The direction of tier bias is not settled; each side has one number in its favour.
4. **H032/H022 vs H012 precedence.** H012 FALSIFIED (plan-less OD count never 0 at the ORCHESTRATE; zero-count points routed to ORACLE). H022 FALSIFIED (every queue variant fires a falsify arm). H032 INCONCLUSIVE (attribution vacuous). Which finding takes precedence over which hypothesis is a plan-level question; not ruled.
5. **H024 vs AGENT-0826 zero-product-code premise.** H024 CONFIRMED from git evidence: PR #30's merge carried three product-source files. AGENT-0826's premise that no product code landed in round 3.2 is contradicted for PR #30 specifically; whether the premise holds for the surviving branches (0 refs contain the commits) is a different statement and is not ruled.

## Verification
- Hypotheses in plan: 40. Hypotheses with a verdict row above: 40. ✔
- Count by verdict: CONFIRMED 4 · FALSIFIED 11 · INCONCLUSIVE 23 · NOT RUN 2 = 40.
- Query files present in `queries/`: Q01–Q30, Q32, Q34, Q35 (33 files, Q19 as a pointer to preflight-q19.md); Q31 and Q33 have no file (NOT RUN).

### Hypotheses whose query touched fewer records than the claim ranges over
| id | population reached | what was expected |
|---|---|---|
| H007 | 14 usable rulings, 1 windowable filing | 28 rulings, 8 filings — iteration null on 14 rulings and 7 filings |
| H008 | 18 dispatch rows, 0 with pr_number | y-variable empty on the whole population |
| H013 | local lane 0 id-bearing ORACLE/STEWARD rows | both lanes |
| H018 | 0 gaps > 600 s | the author's >600 s class |
| H020 | 0 BL ids with a verdict | ≥3 per class |
| H023 | 3 of 7 named PRs | 7 |
| H021 | post-09:35 n=3 (API) / n=1 (corpus) | a series |
| H029 | 0 worker_role=='oracle' mobo rows; substitute n=8 | oracle worker population |
| H032 | anvil/web n=0 worker_result rows | four lanes |
| H024 | 0 events-file records for PR #30 | answered from git instead |
| H001/H017/H002/H025/H033 | 11 recorded STEWARD dispatches; ids_referenced empty on 53/53 | id-bearing STEWARD rows |
| H015/H035 | 14 byte-bearing mobo rulings, 0 anvil | both repos |
| H028 | 9 incidents, 4 with a code | failure population |
| H040 | anvil web 0 recorded records | share restricted to recorded tier |

### Queries dropping >50% of their input at one or more steps
Computed from every `provenance: in=… out=…` line in `queries/*.md` (distinct in/out pairs). Every query except Q19 (pointer) has at least one such step; the corpus is split by repo (1650→616/1034) at the first step of almost every query, so the count is dominated by scope filters rather than losses. Steps that are LOSSES (records that should have counted but could not) are the ones listed in the table above. Per-query counts: Q01 30 of 54 steps; Q02 9/9; Q03 7/16; Q04 7/17; Q05 9/9; Q06 3/6; Q07 9/12; Q08 6/8; Q09 5/6; Q10 4/7; Q11 3/7; Q12 2/3; Q13 10/17; Q14 2/5; Q15 4/11; Q16 7/7; Q17 4/15; Q18 1/2; Q20 7/8; Q21 7/8; Q22 3/5; Q23 14/21; Q24 9/14; Q25 7/9; Q26 3/6; Q27 6/12; Q28 6/10; Q29 9/14; Q30 3/7; Q32 7/16; Q34 4/9; Q35 1/7.
