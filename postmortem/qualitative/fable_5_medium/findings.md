# findings.md — patterns across 37 rulings

Produced by: Claude Fable 5, effort medium (arm `fable_5_medium`).
Corpus: 22 mobo rulings, 10 anvil run/web, 5 anvil run/local; 74 paired assessments in `assessments.md`. Counts below use the two readers' consensus where they agree and say so where they split. This file describes what the rulings do; it makes no recommendations.

## 1. How many escalations were unnecessary

By reader consensus, escalation verdicts across 37 rulings:

- **YES (warranted): 17** — mobo OD-5, OD-6, OD-7, OD-8, OD-10, OD-13, OD-15, OD-19, OD-20, OD-21; web OD-1, OD-5, OD-6, OD-9, OD-10; local OD-1, OD-5.
- **NO (answer already available): 6** — mobo OD-1, OD-3, OD-18(one reader BORDERLINE-leaning-NO); web OD-3, OD-4; local OD-2.
- **BORDERLINE by consensus: 8** — mobo OD-9, OD-11, OD-14, OD-17, OD-22; web OD-2, OD-8; local OD-3, OD-4 (9 counting both).
- **Split between readers: 6** — mobo OD-2 (UNCLEAR/NO), OD-4 (YES/BORDERLINE), OD-12 (YES/BORDERLINE), OD-16 (BORDERLINE/YES); web OD-7 (BORDERLINE/NO); (OD-18 counted under NO above).

So roughly a sixth of the corpus is a clear "why are you even asking", and another third sits in a zone where both readers say the answer was reachable but the process forced a ruling anyway. The unnecessary and borderline cases cluster into three shapes:

1. **Owner-filed feature proposals already answered by the owner's own documents.** BL-4 (currency) was rejected in both anvil lanes against an explicit non-goal and R8 (web OD-3, local OD-2); BL-3 (`rich` tables) was halted in both lanes against V5 (web OD-2, local OD-3). Four rulings, two lanes, zero new information — the design had already decided, and every reader who judged these NO quoted the same non-goal line and V5 text.
2. **Coverage bookkeeping.** Web OD-4 and OD-7, local OD-4, mobo OD-18 rule on "may this plan claim `covers:` …" or "which document carries the requirement" questions their own filers classed LOW and proceeded on. Reader W2b on web OD-7: "ordinary engineering judgement (or citing OD-4) sufficed." What forces these into rulings is the queue mechanic — "An item leaves this section only by being cited from a decision" (quoted by W2a) — and, on local OD-4, the rule one reader quoted from the ruling itself: "not choosing is the one option the process has already ruled out."
3. **Escape-closure bookkeeping.** Mobo OD-1, OD-2, OD-3 decide nothing; each verifies that fixes already landed and stops the driver re-handing the items. Reader M1b on OD-1: BL-12 "itself already contains the answer."

Against this, both readers of every relevant shard agreed that the three anvil gaps the owner reserved on purpose (precision, invocation syntax, batch format — web OD-1/OD-5/OD-6/OD-9/OD-10, local OD-1/OD-5) were legitimate escalations "by construction", and that mobo's mid-corpus rulings on measured defects (OD-4..OD-8, OD-10) answered real questions the design left open.

## 2. How many rulings resolved nothing

**None.** No reader gave "DID NOT" to any of the 37 rulings. Consensus DID: 31. PARTIALLY by consensus: 1 (mobo OD-6 — both readers: the join rule was fixed but its domain wasn't, which stalled the next steward and forced OD-15). Split DID/PARTIALLY: 4 (mobo OD-5, OD-20, OD-21; web OD-2) plus one authority-adjacent split on local. The owner's fear that rulings "restate the uncertainty in more words" is not what this corpus shows — the rulings settle things. The recurring failure is different: a ruling settles its question and leaves one edge unstated, and that edge costs a full dispatch cycle (OD-6 → BL-16 → OD-15; OD-10 → BL-19 → OD-18; OD-1(local) → BL-5 → OD-4/OD-5).

## 3. Rulings that generate new uncertainties

Two distinct generators, one genuine and one artifactual:

- **The supersession cascade (genuine consequences).** Mobo OD-5's cap was reversed by the owner within a day; retiring R1001 (OD-13) then exposed that no script understands supersession, producing BL-20, BL-21, BL-22 and three more rulings (OD-19, OD-20, OD-21) whose only content is making a stuck pipeline harmless. Five of mobo's 22 rulings exist to absorb the consequences of one earlier ruling colliding with owner tooling.
- **The unrecorded-measurement artifact (artifacts of how rulings were written).** Mobo OD-6 ordered "BL-8's measured 52-variant set lands as a fixture" — data in no commit; OD-7 anchored a regression on "the real B850I review's title" — a string in a gitignored file. Both spawned their own uncertainties (BL-17, BL-18) and two of the corpus's longest rulings (OD-16, OD-17) exist solely to declare those fixtures labelled reconstructions. Both readers of both mobo shards flagged this independently as the same repeated pattern. Local OD-1 is the same shape milder: it mandated an acceptance row in a file that did not exist, under a syntax not yet decided, which is part of what BL-5 had to untangle (both L readers).

Anvil web rulings mostly pre-answer their edges instead (OD-9/OD-10 pre-wire the BL-1 dependency and offer one-entry supersessions for their soft spots) — and correspondingly web generated almost no follow-on filings from ruling wording.

## 4. Authority

**No ruling is EXCEEDED by consensus; 33 of 37 are WITHIN for both readers.** The four strains, all in mobo:

- OD-5 (split BORDERLINE/WITHIN): the cap it added is the one piece of invented shape, and the owner deleted it (grounding R28).
- OD-20 (WITHIN vs "WITHIN, at the edge"): instructs agents to read an owner-owned gate's exit 1 as "no gap".
- OD-21 (both WITHIN, both flagging the same stretch): V3 "not wasting tokens" stretched to cover agent-session cost — a stretch the oracle itself flagged to the owner.
- OD-22 (split WITHIN-closest-call / UNCLEAR): the ruling's own words concede "BL-23 contradicts nothing", and it commissions Stage B planning through the ledger knowing the steward path "is the one path the livelock leaves open".

The pattern in the strains: authority bends not on product scope (nobody invented features) but at the process boundary — when the oracle is the only writable surface left and uses ruling text to steer dispatch, coverage reading, or work scheduling.

## 5. Length versus decision content

Measured sizes are in `inventory.md`; the divergences both readers called out:

- **Same design, same questions, ~3x the text on the web lane.** Local OD-5 fixes the invocation syntax in 20 lines; web OD-5 fixes the same syntax in 71. Local OD-2 rejects currency in 11 lines; web OD-3 does it in 37. Local OD-3 halts BL-3 in 8 lines; web OD-2 in 21. The decisions are materially identical; the anvil web oracle's mean ruling is 61 lines against local's 16.
- **The worst mismatches are LOW-stakes rulings.** Mobo OD-17: 44 lines / 5,467 bytes to name a test fixture's title — "the shard's longest ruling, for LOW fixture content" (M2b) — and OD-16: 40 lines for the variant list. Web OD-8: 78 lines for what the ruling itself calls "one guard inside `parse_value`"; web OD-4: 59 lines for what it itself calls "coverage bookkeeping, not design"; web OD-7: 46 lines to grant one line of plan frontmatter.
- **The best-proportioned rulings are mostly the short mobo ones**: OD-9 (17 lines, a real behaviour rule), OD-18 (21 lines — "the shard's best-proportioned ruling", M2b), OD-11 (18 lines closing two BL items at once), and the three 10-line closure rulings OD-1..OD-3, whose brevity matches their emptiness.
- Length correlates with the ruling schema, not with decision difficulty: the fields (alternatives, vision-for, vision-against, measurement) are filled at full length even when the ruling's own rationale declares the question trivial. Both readers of web OD-4/OD-7/OD-8 made this observation independently by quoting the rulings' own self-deprecations ("this is coverage bookkeeping, not design") from inside 45–78-line entries.

## 6. One cross-cutting observation

The rulings the readers judged unnecessary are almost all rulings the *process* demanded, not questions any agent was confused about: LOW items that must be "cited from a decision" to leave the queue, escapes re-handed by the driver until a ruling records their closure, and owner proposals only the ledger could formally decline. The rulings the readers judged genuinely needed — the reserved anvil gaps, mobo's measured matcher defects, the supersession cleanup — were also, with one exception (OD-6's missing domain sentence), the ones that let the next agent act without guessing.
