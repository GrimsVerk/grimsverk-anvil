## mobo:main:OD-1
**id:** mobo:main:OD-1
**uncertainty:** What, if anything, this repository should do about `template-sync` failing on every conflicted `copier update`.
**should_have_asked:** NO — both pieces of evidence already state the answer: BL-12 says "Both the check and the workflow it guards are owner-owned gate paths, so the ruling is the owner's", and ESC-17's check column says the fix "is upstream in the template and owner-owned." The escalation is machinery-driven (the driver hands the oracle every uncited `ESC-<n>`), not a real uncertainty.
**resolved:** DID — it settles that nothing is commissioned here and names where the motion belongs (upstream, `docs/template-bugs.md`). A next agent can act on it, and the action is "none".
**new_uncertainties:** BL-12 is left as "the standing intent" with no owner, no `BL-<n>` movement, and no closure path — a genuine consequence of ruling that the fix is out of reach. The trailing paragraph addressed to the orchestrator is an artifact of the writing: the eight fields already say the decision commissions nothing.
**authority:** WITHIN — it uses C9's explicit opt-out correctly rather than paraphrasing a vision statement into existence, and it refuses to touch gate paths or `AGENTS.md`. Its only strain is against C1: it records a decision while itself stating the product design is not contradicted at all.
**proportion:** ~16 lines as rendered, ten of them the eight fields plus a five-line coda. The decision inside is one clause — "not ours, log it upstream" — so the coda is the part doing no work.
**quote:** "The orchestrator should NOT plan anything from this decision." (closing prose, after Rationale)

## mobo:main:OD-2
**id:** mobo:main:OD-2
**uncertainty:** Whether the three process escapes (append-only rewrite, objection-in-a-PR-body, four PRs open at once) require any design change here.
**should_have_asked:** NO — the question is answered by reading the tree, which is what the ruling itself does; all three concern agent process, which the vision explicitly does not govern, and no product requirement is in tension. Ordinary engineering judgement plus a `ls` of `.github/scripts/` gets there.
**resolved:** DID — it names, per escape, the mechanism that already guards the recurrence and the remaining candidate that is owner-owned. Nothing is left for a later agent to re-ask.
**new_uncertainties:** ESC-18, ESC-19 and ESC-20 stay "unverified — pending" stubs forever: the ruling confirms the behavioural guard exists but files no `BL-<n>` and cannot write a closure row, so the pending column now disagrees with the ledger. Genuine consequence of ruling from a role that may not write the two files where the answer belongs.
**authority:** WITHIN — it rejects halting on the correct ground (C14: only a tenet stops a decision), refuses to encode process rules as product requirements, and takes the C9 opt-out honestly.
**proportion:** ~10 lines, but the Rationale is a single dense paragraph carrying three separate verifications. The decision amounts to "already guarded, nothing to build"; the length is substantiation, not deliberation, and that substantiation is the only part with value.
**quote:** "no tenet is at stake; these are resolved or owner-gated, not undecidable" (Alternatives considered, option 3)

## mobo:main:OD-3
**id:** mobo:main:OD-3
**uncertainty:** Whether three already-fixed defects (ESC-21 date field, ESC-22 flaky path assertion, ESC-23 dead workflow) need anything from the design layer.
**should_have_asked:** NO — all three fixes were merged before the ruling was written, and the design side of ESC-21 had already been settled by the owner as R25. There was no recorded contradiction left to resolve; the driver re-handed them only because no decision had cited them yet.
**resolved:** DID — it rules that no requirement is added, that ESC-23's actionlint candidate stays a stub, and that what remains is closure bookkeeping. The evidence stops being re-handed.
**new_uncertainties:** The correction and closure rows for ESC-21/ESC-22 are named as needed and simultaneously declared outside this role's write path, with no `BL-<n>` filed and no agent commissioned — a genuine consequence of the oracle's path restrictions, and it leaves the work depending on a human reading ledger prose.
**authority:** WITHIN — it explicitly declines to duplicate the owner's R25, which is exactly the C1/C2 discipline (no invented design change, no improvements list), and correctly refuses to commission a `.github/workflows/` check.
**proportion:** ~10 lines. The decision is "nothing to add; close the rows." The bulk is verification detail (file names, constants, the red-then-green CI observation), which is the entry's real content — but none of it is a decision.
**quote:** "Downstream bookkeeping, which is not this role's path to write" (Rationale)

## mobo:main:OD-4
**id:** mobo:main:OD-4
**uncertainty:** Whether merged excerpt windows should be re-cut from the cues so the cost projection stops counting the same transcript characters repeatedly.
**should_have_asked:** NO — BL-10 itself classifies the fix as "a signature change, so it is a plan question", and a projection that reports 137,246 characters for a 28,438-character transcript is a defect against R7's one number, not a design choice. Ordinary engineering judgement reaches "don't count a character twice".
**resolved:** DID — R1000 states a checkable bound (each character at most once; excerpt total never exceeds transcript total; both the projection and the R28 ratio computed from the re-cut text) and hands the signature to the plan. The steward planned it without stopping.
**new_uncertainties:** The bound's denominator is undefined — the steward had to invent `transcript_characters()` and say so ("What 'its transcript's characters' means. Nothing defines it"); that is an artifact of stating a ratio without naming its terms. Whether the regression fixture may carry real caption text collides with R21 — a genuine consequence, and the steward resolved it by pinning geometry rather than the measured figures.
**authority:** WITHIN — evidence is a logged `BL-<n>`, the requirement is numbered ≥ R1000 per C3, the V3 quote is a whole sentence, and the sixth field names V4 and gives a substantive reason it does not forbid the decision rather than an easy one.
**proportion:** ~21 lines. The decision is one sentence plus a measurable bound and a fixture; the measured 4.8x case earns its space, and the closing measurement paragraph is short. Proportionate.
**quote:** "paying repeatedly for identical characters" (Rationale)

## mobo:main:OD-5
**id:** mobo:main:OD-5
**uncertainty:** Whether excerpting survives BL-13's whole-transcript proposal, and what happens to a transcript too large for one bundle.
**should_have_asked:** BORDERLINE — this is the archetypal plan-filed uncertainty the charter describes, and the blocked plan said "do not build this slice until it is answered". But the plan had already proposed the answer the ruling adopted, BL-13 itself already conceded "a per-video size ceiling probably still has to exist somewhere", and §12 leaves the token cap to the plan.
**resolved:** DID, and wrongly — R1001 unblocked the plan and a steward built it, but the Alternatives field weighs only three options and never considers delivering an over-cap transcript across sequential bundles, which is precisely what the owner ruled the same day. An unconsidered option was rejected under the label "Unbounded whole-transcript path".
**new_uncertainties:** R1001's later supersession stalls the delivery loop outright (BL-22: `PHASE=STEWARD ODS=OD-5` every cycle) and makes coverage permanently red (BL-21) — genuine consequences of adding a requirement that the machinery cannot retire, triggered here. The instruction that `whole-transcript-threshold` "should be revised to carry R1000 and R1001" double-books R1000, which OD-4 had already given to its own plan; the OD-4 steward flagged it as "two plans claim one requirement" — an artifact of the writing.
**authority:** WITHIN — it refuses to reverse the owner's recorded 2026-08-16 ruling on its own initiative, cites both V10 and V4 as whole sentences, and uses V10 the way the tenets' preamble sanctions (picking between designs). Directing a revision of a `CODEOWNERS`-held plan is the closest it comes to the edge.
**proportion:** ~22 lines, with the single longest Alternatives field in the shard. The decision is one sentence — over-cap transcripts fall back to excerpts. The "Vision statements against" field additionally sketches its own future supersession, which is padding around a decision that was superseded anyway.
**quote:** "Cap at the bundle token cap — chosen, as the blocked plan itself proposed." (Alternatives considered)

## mobo:main:OD-6
**id:** mobo:main:OD-6
**uncertainty:** How the matcher should recover a board name the captions split into two words (`toma hawk`) without welding `the b650` into an unmatchable token.
**should_have_asked:** BORDERLINE — BL-8 says "Needs a ruling before either is built", and both directions it named carried real costs. But R3 already commits the design to "folding variant spellings onto one canonical alias" and V1 makes recall the product, so the direction was fixed; the ruling's actual contribution is a third mechanism neither direction proposed, which is the kind of thing OD-4 had just said belongs to the plan.
**resolved:** PARTIALLY — R1002 states the join rule precisely but never says what text it applies over. The OD-6 steward wrote no plan and filed BL-16 ("R1002 fixes the rule … but never says what text the rule is applied over"), and a second ruling (OD-15) was needed before any plan existed. A third (OD-16) was needed for the fixture clause.
**new_uncertainties:** BL-16, the cue-boundary scope — an artifact: the rule could have named its domain in one clause, and its absence cost a full steward dispatch. BL-17, the 52-variant fixture — a pure artifact: the ruling orders a fixture from a measurement that "exists in no commit, journal entry or run record", and BL-8's own arithmetic does not support the number. "the table gains the observed spoken forms" is plural where only one form was observed, and two stewards split on whether `airus master` rides along.
**authority:** WITHIN — logged evidence, R1002 numbered per C3, V1 quoted whole, and V7 named as the nearest statement against with an honest reason. The fixture clause is the one place it reaches past what the evidence logged, commanding a measurement into existence that C1 would say was never recorded.
**proportion:** ~25 lines, the longest in the shard. The decision is one rule — an alias matches a run of adjacent whole tokens with every alias space on a boundary. Length was not the failure; the missing clause was, and it took two further rulings to add.
**quote:** "BL-8's measured 52-variant set lands as a fixture" (R1002)
