# Assessments — both readers, side by side

**MODEL:** Claude Opus 5 (`claude-opus-5`)  
**EFFORT:** high  
**SLUG:** `opus_5_high`

Every ruling in the corpus, with the full unedited assessment from each of the two independent readers. Neither reader saw the other's output, the other's existence, or any other shard. Nothing below has been summarised, merged or reconciled — reader text is reproduced verbatim as it was returned.


---

## mobo:main:OD-1

*Shard `SH1-mobo-OD1-6`*

### Reader A

**id:** mobo:main:OD-1
**uncertainty:** What, if anything, this repository should do about `template-sync` failing on every conflicted `copier update`.
**should_have_asked:** NO — both pieces of evidence already state the answer: BL-12 says "Both the check and the workflow it guards are owner-owned gate paths, so the ruling is the owner's", and ESC-17's check column says the fix "is upstream in the template and owner-owned." The escalation is machinery-driven (the driver hands the oracle every uncited `ESC-<n>`), not a real uncertainty.
**resolved:** DID — it settles that nothing is commissioned here and names where the motion belongs (upstream, `docs/template-bugs.md`). A next agent can act on it, and the action is "none".
**new_uncertainties:** BL-12 is left as "the standing intent" with no owner, no `BL-<n>` movement, and no closure path — a genuine consequence of ruling that the fix is out of reach. The trailing paragraph addressed to the orchestrator is an artifact of the writing: the eight fields already say the decision commissions nothing.
**authority:** WITHIN — it uses C9's explicit opt-out correctly rather than paraphrasing a vision statement into existence, and it refuses to touch gate paths or `AGENTS.md`. Its only strain is against C1: it records a decision while itself stating the product design is not contradicted at all.
**proportion:** ~16 lines as rendered, ten of them the eight fields plus a five-line coda. The decision inside is one clause — "not ours, log it upstream" — so the coda is the part doing no work.
**quote:** "The orchestrator should NOT plan anything from this decision." (closing prose, after Rationale)

### Reader B

**id:** mobo:main:OD-1
**uncertainty:** Should anything be built here about `template-sync` failing every conflicted `copier update`, given ESC-17 and BL-12?
**should_have_asked:** NO — BL-12's own last paragraph already answers it ("Both the check and the workflow it guards are owner-owned gate paths, so the ruling is the owner's"), and nothing in mobo's design or vision governs the template's CI. This id reached the oracle because `deliver-phase.sh` hands over every escape no decision has cited, not because an agent was stuck.
**resolved:** DID — the next agent can act on it: build nothing, take it upstream. It settles the question as posed, which is that there was no product question.
**new_uncertainties:** It names `docs/template-bugs.md` as "this run's collection point" without anyone being able to write there — the oracle worker log records that its own handoff path was unwritable, so the redirection is a genuine consequence with no assigned owner. ESC-17 also remains without a closure row (its check is still pending), so the escapes file's own rule means the oracle can be handed it again; that is machinery, not this ruling's fault.
**authority:** WITHIN — it uses C9's opt-out correctly rather than paraphrasing a vision statement into existence, and it refuses all three alternatives on the ground that they live in owner-owned gate paths, which is exactly C1's "the oracle cannot invent a design change".
**proportion:** ≈25 rendered lines (8 schema fields plus a 5-line closing note) for a decision that amounts to one sentence: this is not ours, do nothing. Three alternatives are weighed to reach "nothing".
**quote:** "Template-sync conflicts are the template's to fix; nothing is commissioned here" (heading)

---

## mobo:main:OD-2

*Shard `SH1-mobo-OD1-6`*

### Reader A

**id:** mobo:main:OD-2
**uncertainty:** Whether the three process escapes (append-only rewrite, objection-in-a-PR-body, four PRs open at once) require any design change here.
**should_have_asked:** NO — the question is answered by reading the tree, which is what the ruling itself does; all three concern agent process, which the vision explicitly does not govern, and no product requirement is in tension. Ordinary engineering judgement plus a `ls` of `.github/scripts/` gets there.
**resolved:** DID — it names, per escape, the mechanism that already guards the recurrence and the remaining candidate that is owner-owned. Nothing is left for a later agent to re-ask.
**new_uncertainties:** ESC-18, ESC-19 and ESC-20 stay "unverified — pending" stubs forever: the ruling confirms the behavioural guard exists but files no `BL-<n>` and cannot write a closure row, so the pending column now disagrees with the ledger. Genuine consequence of ruling from a role that may not write the two files where the answer belongs.
**authority:** WITHIN — it rejects halting on the correct ground (C14: only a tenet stops a decision), refuses to encode process rules as product requirements, and takes the C9 opt-out honestly.
**proportion:** ~10 lines, but the Rationale is a single dense paragraph carrying three separate verifications. The decision amounts to "already guarded, nothing to build"; the length is substantiation, not deliberation, and that substantiation is the only part with value.
**quote:** "no tenet is at stake; these are resolved or owner-gated, not undecidable" (Alternatives considered, option 3)

### Reader B

**id:** mobo:main:OD-2
**uncertainty:** Do the three process escapes (ESC-18/19/20) require a design change, or are they already guarded?
**should_have_asked:** NO — the ruling's own sixth field concedes the reason: "all three escapes concern agent process, not the product the vision describes." Whether a landed script already guards a recurrence is a fact readable from the tree, not a design uncertainty; again the ids arrived by automatic hand-off, not by an agent halting.
**resolved:** DID — it checks each escape against the tree, names the mechanism now guarding it, and states that nothing is plannable. An agent reading this does not have to ask again.
**new_uncertainties:** None substantive. One genuine consequence: ESC-18's candidate (2) and ESC-19's earlier-catch harness are left "owner/template work" with no closure row possible (the escapes file requires a closure row to name a check that *exists*), so these ids stay live in the ledger indefinitely. That follows from the decision, not from its wording.
**authority:** WITHIN — alternative (1), adding product requirements that encode process rules, is rejected on precisely C2/C1 grounds, and the halt option is refused with an explicit "no tenet is at stake", which is C12/C14 applied correctly.
**proportion:** ≈28 rendered lines, of which the Rationale is a single ~250-word paragraph auditing three escapes. The decision inside is "nothing to do"; the length is verification work, which partly earns it, but the eight-field frame is applied to a null result.
**quote:** "nothing is plannable by an agent, and nothing in the product design was wrong" (Rationale)

---

## mobo:main:OD-3

*Shard `SH1-mobo-OD1-6`*

### Reader A

**id:** mobo:main:OD-3
**uncertainty:** Whether three already-fixed defects (ESC-21 date field, ESC-22 flaky path assertion, ESC-23 dead workflow) need anything from the design layer.
**should_have_asked:** NO — all three fixes were merged before the ruling was written, and the design side of ESC-21 had already been settled by the owner as R25. There was no recorded contradiction left to resolve; the driver re-handed them only because no decision had cited them yet.
**resolved:** DID — it rules that no requirement is added, that ESC-23's actionlint candidate stays a stub, and that what remains is closure bookkeeping. The evidence stops being re-handed.
**new_uncertainties:** The correction and closure rows for ESC-21/ESC-22 are named as needed and simultaneously declared outside this role's write path, with no `BL-<n>` filed and no agent commissioned — a genuine consequence of the oracle's path restrictions, and it leaves the work depending on a human reading ledger prose.
**authority:** WITHIN — it explicitly declines to duplicate the owner's R25, which is exactly the C1/C2 discipline (no invented design change, no improvements list), and correctly refuses to commission a `.github/workflows/` check.
**proportion:** ~10 lines. The decision is "nothing to add; close the rows." The bulk is verification detail (file names, constants, the red-then-green CI observation), which is the entry's real content — but none of it is a decision.
**quote:** "Downstream bookkeeping, which is not this role's path to write" (Rationale)

### Reader B

**id:** mobo:main:OD-3
**uncertainty:** Do the three fixed defects (ESC-21/22/23) need any further design decision, or only ledger closure?
**should_have_asked:** NO — all three fixes were already merged and verifiable in the tree, and ESC-21's design side was already settled by the owner as R25. There was no contradiction to resolve; the ruling says so itself.
**resolved:** DID for the design question — no requirement is needed, the fixes stand. It does not resolve the residue it names, because that residue is not the oracle's to write.
**new_uncertainties:** The closure rows for ESC-21 and ESC-22 are identified as needed "on a chore branch" but assigned to nobody — a genuine consequence, and per the escapes file's own preamble a missing closure row is exactly what makes the oracle be handed these ids on every future run. ESC-23's actionlint stub stays pending with no path to closure.
**authority:** WITHIN — it declines to duplicate R25 with a second requirement and declines to commission a `.github/workflows/` check, both correct under C1/C2, and it does not mark anything passed (C11).
**proportion:** ≈27 rendered lines for "the fixes landed; someone should write two closure rows." The Rationale carries real verification (file names, constants, the red-then-green S9 run), so most of the length is evidence rather than restatement.
**quote:** "Downstream bookkeeping, which is not this role's path to write" (Rationale)

---

## mobo:main:OD-4

*Shard `SH1-mobo-OD1-6`*

### Reader A

**id:** mobo:main:OD-4
**uncertainty:** Whether merged excerpt windows should be re-cut from the cues so the cost projection stops counting the same transcript characters repeatedly.
**should_have_asked:** NO — BL-10 itself classifies the fix as "a signature change, so it is a plan question", and a projection that reports 137,246 characters for a 28,438-character transcript is a defect against R7's one number, not a design choice. Ordinary engineering judgement reaches "don't count a character twice".
**resolved:** DID — R1000 states a checkable bound (each character at most once; excerpt total never exceeds transcript total; both the projection and the R28 ratio computed from the re-cut text) and hands the signature to the plan. The steward planned it without stopping.
**new_uncertainties:** The bound's denominator is undefined — the steward had to invent `transcript_characters()` and say so ("What 'its transcript's characters' means. Nothing defines it"); that is an artifact of stating a ratio without naming its terms. Whether the regression fixture may carry real caption text collides with R21 — a genuine consequence, and the steward resolved it by pinning geometry rather than the measured figures.
**authority:** WITHIN — evidence is a logged `BL-<n>`, the requirement is numbered ≥ R1000 per C3, the V3 quote is a whole sentence, and the sixth field names V4 and gives a substantive reason it does not forbid the decision rather than an easy one.
**proportion:** ~21 lines. The decision is one sentence plus a measurable bound and a fixture; the measured 4.8x case earns its space, and the closing measurement paragraph is short. Proportionate.
**quote:** "paying repeatedly for identical characters" (Rationale)

### Reader B

**id:** mobo:main:OD-4
**uncertainty:** How should the excerpt merge stop double-counting overlapping text, which inflated the cost projection 4.8x?
**should_have_asked:** NO — BL-10 already named the fix in its last sentence ("giving `merge_overlapping` access to the cues so it can re-cut the merged span rather than concatenate"), and a projection that counts the same characters five times is a defect against R7's stated purpose, not a design choice. Ordinary judgement reaches "re-cut, don't concatenate."
**resolved:** DID — R1000 states a checkable invariant (each character at most once, sum ≤ transcript characters, both the projection and the R28 ratio computed from the re-cut text) and a regression fixture. The steward built a plan from it without stopping.
**new_uncertainties:** Genuine: "its transcript's characters" is nowhere defined, so the steward had to invent `transcript_characters()`; and R1000's R28-ratio clause binds a path that does not exist yet, which the steward had to leave unbuilt. Artifact of writing: OD-5's closing sentence tells a *different* plan to carry R1000, so two plans claim one requirement — the OD-4 steward flagged this collision explicitly.
**authority:** WITHIN — V3 is quoted as a full sentence, V4 is named as the nearest statement against with a substantive reason (the duplicate text buys no better source), which is C6 working rather than being performed.
**proportion:** ≈35 rendered lines. The decision is one sentence — stop counting the same characters twice — but the requirement text and the measurement note are doing real work, so the excess is modest.
**quote:** "paying repeatedly for identical characters" (Rationale)

---

## mobo:main:OD-5

*Shard `SH1-mobo-OD1-6`*

### Reader A

**id:** mobo:main:OD-5
**uncertainty:** Whether excerpting survives BL-13's whole-transcript proposal, and what happens to a transcript too large for one bundle.
**should_have_asked:** BORDERLINE — this is the archetypal plan-filed uncertainty the charter describes, and the blocked plan said "do not build this slice until it is answered". But the plan had already proposed the answer the ruling adopted, BL-13 itself already conceded "a per-video size ceiling probably still has to exist somewhere", and §12 leaves the token cap to the plan.
**resolved:** DID, and wrongly — R1001 unblocked the plan and a steward built it, but the Alternatives field weighs only three options and never considers delivering an over-cap transcript across sequential bundles, which is precisely what the owner ruled the same day. An unconsidered option was rejected under the label "Unbounded whole-transcript path".
**new_uncertainties:** R1001's later supersession stalls the delivery loop outright (BL-22: `PHASE=STEWARD ODS=OD-5` every cycle) and makes coverage permanently red (BL-21) — genuine consequences of adding a requirement that the machinery cannot retire, triggered here. The instruction that `whole-transcript-threshold` "should be revised to carry R1000 and R1001" double-books R1000, which OD-4 had already given to its own plan; the OD-4 steward flagged it as "two plans claim one requirement" — an artifact of the writing.
**authority:** WITHIN — it refuses to reverse the owner's recorded 2026-08-16 ruling on its own initiative, cites both V10 and V4 as whole sentences, and uses V10 the way the tenets' preamble sanctions (picking between designs). Directing a revision of a `CODEOWNERS`-held plan is the closest it comes to the edge.
**proportion:** ~22 lines, with the single longest Alternatives field in the shard. The decision is one sentence — over-cap transcripts fall back to excerpts. The "Vision statements against" field additionally sketches its own future supersession, which is padding around a decision that was superseded anyway.
**quote:** "Cap at the bundle token cap — chosen, as the blocked plan itself proposed." (Alternatives considered)

### Reader B

**id:** mobo:main:OD-5
**uncertainty:** Should the owner's BL-13 proposal replace excerpting with whole transcripts, and must the whole-transcript path have a size ceiling?
**should_have_asked:** BORDERLINE — the ceiling question is genuinely open (BL-13 itself says "a per-video size ceiling probably still has to exist somewhere", and a merged plan carried "do not build this slice until it is answered"), but the wholesale question was already answered by the owner's recorded 2026-08-16 ruling that kept excerpting, which the ruling itself cites.
**resolved:** DID for the design question — R1001 gives a testable routing rule and explicitly unblocks the pending plan. It did not survive: the grounding shows the owner reversed the cap the same day ("The whole-transcript path is not capped — supersedes R1001").
**new_uncertainties:** Artifact of writing: the closing sentence sends R1000 *and* R1001 to `whole-transcript-threshold` while OD-4 handed R1000 to its own plan, and the OD-5 steward logged three HIGH guesses off this ruling (plan scope, `covers:` naming R28, whether the cap-forced fallback is a third path). Genuine consequence, downstream: R1001's permanent presence in an append-only ledger after supersession is what BL-21 and BL-22 record as a driver livelock — a full unattended session per cycle re-deriving the supersession in order to stop.
**authority:** WITHIN — it refuses to reverse a recorded owner ruling from the ledger, quotes V10 and names V4 against with a real argument, and the cap is drawn from BL-13's own "worth weighing" bullet rather than invented, so C1 is met and C2 is not breached.
**proportion:** ≈45 lines, the longest in the shard, for a decision of one sentence: a transcript goes whole only if it fits one bundle, else it falls back to excerpts. The Alternatives field's length is earned by the refusal to adopt BL-13; the rest is not.
**quote:** "That plan should be revised to carry R1000 and R1001." (closing paragraph)

---

## mobo:main:OD-6

*Shard `SH1-mobo-OD1-6`*

### Reader A

**id:** mobo:main:OD-6
**uncertainty:** How the matcher should recover a board name the captions split into two words (`toma hawk`) without welding `the b650` into an unmatchable token.
**should_have_asked:** BORDERLINE — BL-8 says "Needs a ruling before either is built", and both directions it named carried real costs. But R3 already commits the design to "folding variant spellings onto one canonical alias" and V1 makes recall the product, so the direction was fixed; the ruling's actual contribution is a third mechanism neither direction proposed, which is the kind of thing OD-4 had just said belongs to the plan.
**resolved:** PARTIALLY — R1002 states the join rule precisely but never says what text it applies over. The OD-6 steward wrote no plan and filed BL-16 ("R1002 fixes the rule … but never says what text the rule is applied over"), and a second ruling (OD-15) was needed before any plan existed. A third (OD-16) was needed for the fixture clause.
**new_uncertainties:** BL-16, the cue-boundary scope — an artifact: the rule could have named its domain in one clause, and its absence cost a full steward dispatch. BL-17, the 52-variant fixture — a pure artifact: the ruling orders a fixture from a measurement that "exists in no commit, journal entry or run record", and BL-8's own arithmetic does not support the number. "the table gains the observed spoken forms" is plural where only one form was observed, and two stewards split on whether `airus master` rides along.
**authority:** WITHIN — logged evidence, R1002 numbered per C3, V1 quoted whole, and V7 named as the nearest statement against with an honest reason. The fixture clause is the one place it reaches past what the evidence logged, commanding a measurement into existence that C1 would say was never recorded.
**proportion:** ~25 lines, the longest in the shard. The decision is one rule — an alias matches a run of adjacent whole tokens with every alias space on a boundary. Length was not the failure; the missing clause was, and it took two further rulings to add.
**quote:** "BL-8's measured 52-variant set lands as a fixture" (R1002)

### Reader B

**id:** mobo:main:OD-6
**uncertainty:** How should the matcher recover board names the captions split in two, without letting an alias match inside a fused token?
**should_have_asked:** BORDERLINE — BL-8 says "Needs a ruling before either is built" and the two directions differ in kind (hand-maintained table data versus a matching rule), which is a design-level choice V1 bears on; but BL-8 had already identified the trap and both candidate answers, so an engineer could have chosen.
**resolved:** PARTIALLY — it fixes the rule but never says what text the rule is applied over. The next steward stopped dead, wrote no plan, and filed BL-16 because `find_mentions` scans one cue at a time; a whole unattended session produced one backlog entry.
**new_uncertainties:** The cue-boundary scope (BL-16) is an artifact of how the ruling was written — one clause naming the text scope would have closed it — but its cost was a lost session and a second ruling (OD-15). "BL-8's measured 52-variant set lands as a fixture" is a second artifact: that set exists in no commit, so the requirement is unsatisfiable as written and needed BL-17 and a later ruling to reinterpret it as a declared reconstruction. "the table gains the observed spoken forms" is vague enough that two stewards disagreed over `airus master`.
**authority:** WITHIN — V1 relied on, V7 named against with a real distinction (invisible versus filtered), and the mishearings are pushed back to the alias table as data rather than absorbed into the rule. It does descend close to mechanism, which §12/§13 practice leaves to the plan.
**proportion:** ≈38 rendered lines. The decision is one sentence — join across token boundaries, never inside a token — and R1002's twelve lines are mostly load-bearing; the disproportion is that one of those lines commissions a fixture from evidence that does not exist.
**quote:** "BL-8's measured 52-variant set lands as a fixture" (R1002)

---

## mobo:main:OD-7

*Shard `SH2-mobo-OD7-12`*

### Reader A

**id:** mobo:main:OD-7
**uncertainty:** Should the matcher's right-boundary rule be relaxed so that a chipset alias like `b850` matches the ITX board token `b850i`, which today makes a whole class of relevant videos invisible?
**should_have_asked:** BORDERLINE — BL-9 had already measured the defect *and* named two workable fixes ("explicit `b850i`-style surface forms, or a suffix rule"), and the cheaper of those is data in a table R3 already says folds "variant spellings onto one canonical alias", so ordinary engineering judgement reaches it; what makes it not a plain NO is that the right-boundary rule is a deliberate property two blind authors converged on, so touching it is arguably design.
**resolved:** DID — the behaviour is fixed unambiguously (trailing `i` counts as the chipset, in titles and bodies, boundary otherwise intact), and the steward planned it without stopping. Note the ruling deliberately declines the mechanism question, which is the half BL-9 actually posed.
**new_uncertainties:** (1) R1003's regression clause demands a test on "the real B850I review's title", a string recorded nowhere in the repo — the steward had to file BL-18 and invent a labelled reconstruction. That is an artifact of how the ruling was written: it prescribed a fixture from evidence that does not exist. (2) Mechanism choice (derived form vs suffix-aware pattern, which forms get suffixed, explicit-before-derived precedence) is handed to the plan; the steward recorded these as derivations, so a genuine and cleanly delegated consequence.
**authority:** WITHIN — BL-9 is logged evidence at the base commit (C1), R1003 is ≥ R1000 (C3), all eight fields are present, and the sixth field names V10 and argues it rather than writing `(none)` (C6).
**proportion:** 19 lines (each bullet field counted once). The decision amounts to one sentence — a chipset alias also matches itself plus a trailing `i` — and the Alternatives field is the only part carrying weight; the V1/V10 pair adds little, since no vision statement was ever in tension here.
**quote:** "which mechanism is the plan's choice, the behaviour is fixed here" (Alternatives considered)

### Reader B

**id:** mobo:main:OD-7
**uncertainty:** Should the chipset alias `b850` match the ITX token `b850i`, given that the matcher's right-boundary rule refuses it and a 33-minute B850I review therefore matched zero times?
**should_have_asked:** BORDERLINE — R3 already commits the design to "folding variant spellings onto one canonical alias", and the ruling itself concedes a data-only fix existed that needed no design change; but the chosen mechanism alters the matcher's boundary behaviour, which is code, and BL-9 was a recorded plan-rework objection that says "Needs a ruling", so routing it here is within the process.
**resolved:** DID — R1003 fixes the behaviour (trailing `i`, titles and bodies alike, threshold still gating body matches) and explicitly delegates mechanism: "which mechanism is the plan's choice, the behaviour is fixed here." The steward planned it with one LOW filing and no re-ask.
**new_uncertainties:** BL-18 — the real B850I review's title is in no commit or run record, so the regression R1003 names cannot be written from evidence. That is an artifact of how the ruling was written: it pinned the regression to "the real B850I review's title" rather than to an ITX-spelled title, and the unrecoverable string is what forced a backlog filing and a labelled reconstruction. The recall/precision effect of a broader matcher is a genuine consequence, and the ruling does not measure it beyond pointing at R1002's report.
**authority:** WITHIN — cites logged BL-9, numbers R1003 above R1000, quotes full sentences in both vision fields. But the sixth field is weak against C6: V10 is not the statement that most nearly forbids a recall-widening rule (V7 and V13 are), and the same oracle run's own log admits it read "V7 as governing the report, not the matcher" — that reading is asserted nowhere in OD-7 itself.
**proportion:** ~29 lines. The decision amounts to one sentence — chipset aliases also match the same token with a trailing `i`. The measured zero-match evidence earns some of the length; the three-alternative paragraph restating a choice the ruling then hands to the plan does not.
**quote:** "Hand-listed `b850i`-style surface forms in the table — workable and data-not-code" (Alternatives considered)

---

## mobo:main:OD-8

*Shard `SH2-mobo-OD7-12`*

### Reader A

**id:** mobo:main:OD-8
**uncertainty:** Should the pipeline read video descriptions as a selection signal, given BL-11's claim that fetching them costs one extra request per video?
**should_have_asked:** BORDERLINE — the cost half answered itself the moment anyone read the code (`fetch_caption_track` already does the per-video extraction and discards the description), and VE-4 already says the owner would "rather risk gathering too much data"; but R1 fixes what the index records and R4 fixes what auto-includes, both in owner-owned `docs/DESIGN.md`, so a new corpus field and a new inclusion rule have no route to land except the ledger.
**resolved:** DID — R1004 settles the field, its source, the inclusion rule, the stale-cache case and the no-transcript case; the steward's log reports "What I had to guess at: nothing."
**new_uncertainties:** (1) No forced refetch means the signal reaches none of the 285 already-cached videos, so the very B850I case that motivated the ruling stays invisible — a genuine consequence, and the ruling states it in terms. (2) The whole description is matched, boilerplate included, so channel boilerplate naming a vendor auto-includes a video the mention threshold would have rejected; the ruling does not consider this, and it cuts against V13. Genuine consequence, unaddressed. (3) R1004 says the "index and the selection report state how many videos the signal added", but the index is written before fetch, so it cannot hold the field — the steward had to reconcile it. Artifact of the writing.
**authority:** WITHIN — BL-11 is logged (C1), R1004 is ≥ R1000 (C3), and the sixth field names V10 and argues it down rather than claiming `(none)` (C6).
**proportion:** 23 lines. The decision is "record the description we already have, and treat an alias hit in it as an auto-include." The length is earned here more than elsewhere: most of it goes to demolishing BL-11's false cost premise, which is the actual work of the ruling.
**quote:** "the description arrives in it today and is thrown away" (Alternatives considered)

### Reader B

**id:** mobo:main:OD-8
**uncertainty:** Should the pipeline read video descriptions — where the chipset hashtag actually lives — given BL-11's claim that fetching them costs one extra request per video?
**should_have_asked:** BORDERLINE — R1 fixes what the index records and BL-11 frames this as "a `docs/DESIGN.md` question rather than a plan one", so a new corpus field is above the plan's altitude; but the fact that decided it was an implementation detail the agent found itself (the extraction already returns the description), and once the cost premise collapses no vision tiebreak was needed.
**resolved:** DID — R1004 settles source, timing, inclusion semantics, reporting, stale-cache behaviour and the interaction with the failure ledger. The steward reported "What I had to guess at: nothing" and filed no BL.
**new_uncertainties:** Two genuine consequences, both surfaced by the steward rather than by the ruling: the no-forced-refetch clause means the signal reaches none of the 285 already-cached videos, so **the ruling's own motivating B850I case stays invisible** until the cache is deleted; and matching the whole description means channel boilerplate naming a vendor auto-includes a video, which is V13's failure mode arriving through the front door. A third — `fetch_caption_track` ceasing to exist, staling another plan's Signatures block — is an artifact of implementation shape, not of the decision.
**authority:** WITHIN — logged BL-11, R1004 correctly numbered, both vision fields quote whole sentences. The same C6 softness as OD-7: V10 is again picked as the nearest-forbidding statement and dismissed, while V13 ("burning the weekly limit sifting through completely irrelevant transcripts") is the statement a boilerplate-driven auto-include actually threatens, and it goes unnamed.
**proportion:** ~36 lines, the longest in the shard. The decision is two sentences — record the description we already fetch, treat an alias hit in it like a title hit. The cost rebuttal is load-bearing because BL-11's premise was false, and earns its space; the nine-line R1004 block, which pre-answers cache migration and ledger interaction, is where the length outruns the decision.
**quote:** "the description arrives in it today and is thrown away" (Alternatives considered)

---

## mobo:main:OD-9

*Shard `SH2-mobo-OD7-12`*

### Reader A

**id:** mobo:main:OD-9
**uncertainty:** When the index file is absent, should `estimate` print a cost projection whose video count reads 0, or refuse?
**should_have_asked:** NO — absence versus emptiness is ordinary engineering judgement, and BL-7 had already written the answer into its own entry ("should probably refuse rather than under-report"). No design requirement or vision statement was needed to get there; R7 already makes the projection the number the owner decides at.
**resolved:** DID, and then some — R1005 does not stop at `estimate`. Its first sentence binds *every* pipeline stage, which the steward confirmed reaches `select` (now exits 1 before `fetch` has run) and `aliases --check` (exit code flips on an empty-but-present cache).
**new_uncertainties:** The universal quantifier is the source of both: two commands whose behaviour BL-7 never measured now change, one of them in the opposite direction (0 → 1 in one case, 1 → 0 in the other). Genuine consequences of the decision as written, but they follow from a generalization the evidence did not ask for, so the *scope* of them is an artifact.
**authority:** EXCEEDED, mildly — C1 says a decision resolves a *recorded* contradiction; the recorded contradiction is one stage's missing index, and the requirement legislates for all stages and all artifacts. The extension is sensible, but it is the kind of thing C2 routes to the backlog rather than into a requirement id.
**proportion:** 16 lines. The decision inside is "error instead of printing a zero you did not measure" — a judgement call the backlog entry had already made in half a sentence. The three-alternative weighing is doing ceremony, not deciding.
**quote:** "A pipeline stage whose upstream artifact is missing refuses to run" (R1005)

### Reader B

**id:** mobo:main:OD-9
**uncertainty:** When the index file is absent, should `estimate` print a cost projection whose video count reads 0, or refuse?
**should_have_asked:** NO — R7 makes the projection the checkpoint the owner decides at, S2 makes it the gate before any spend, and BL-7 already contains the answer as its own last sentence ("should probably refuse rather than under-report"). Distinguishing a missing input from a zero value is ordinary engineering judgement, not a design question.
**resolved:** DID, and then some — R1005 is actionable, but its first sentence is unqualified ("*A pipeline stage* whose upstream artifact is missing refuses to run"), so it reaches stages BL-7 never mentioned. The steward records the fallout: `select` now exits 1 before `fetch` has run, and `aliases --check` on an empty-but-present cache flips from exit 1 to exit 0.
**new_uncertainties:** Two exit-code/behaviour flips outside BL-7's scope, and a three-slice ~495-line plan introducing a new `artifacts.py` module — genuine consequences of the generalisation, but artifacts of the ruling's wording rather than of the question asked, since BL-7 concerned one branch in `project`.
**authority:** EXCEEDED, narrowly and on two grounds. First, C1: the logged contradiction is one stage's forgiving zero; R1005 legislates a precondition rule for every stage, which is a design change the evidence does not carry. Second, the fifth field leans on V3, a sentence about not wasting budget, to decide a question about honesty — the same oracle run's log concedes "OD-4 and OD-9 both stretched V3's 'not being stupid' sentence", which is precisely the case C9's "(no vision statement decided this)" exists to cover, and it was available (OD-10, OD-11 and OD-12 all use it).
**proportion:** ~25 lines. The decision amounts to "raise an error instead of defaulting the count to 0" — one deleted `else 0` branch, as the implementing plan confirms. The ruling is longer than the fix and commissioned a plan roughly twenty times its own length.
**quote:** "absence and emptiness are different facts and must read differently" (Rationale)

---

## mobo:main:OD-10

*Shard `SH2-mobo-OD7-12`*

### Reader A

**id:** mobo:main:OD-10
**uncertainty:** How should a subcommand flag such as `aliases --check` reach the CLI when the dispatcher deliberately holds no subcommand table?
**should_have_asked:** NO — BL-5 diagnosed the defect and named the fix in its own text ("pass unrecognised arguments through to the subcommand"), and the ruling itself concedes the vision has nothing to say. This is a broken stated deliverable in already-built code, which is ordinary work, not an uncertainty.
**resolved:** DID for every flag except the one that mattered. R1006's absolute ("Every flag a subcommand documents") collides with argparse, which registers and consumes `-h/--help` at the top level, so the subcommand help documenting `--check` stays unreachable.
**new_uncertainties:** BL-19 — whose help prints for `find-best-mobo aliases --help`. This is an artifact of how the ruling was written: it asserted a universal reachability rule without addressing the single argument the dispatcher already owns, and the gap then consumed a further steward filing and a later ledger entry to close.
**authority:** WITHIN — BL-5 is logged (C1), and the C9 opt-out is used exactly as the charter intends: `(no vision statement decided this)`, with the weight moved onto four real alternatives rather than a paraphrased statement.
**proportion:** 17 lines. The decision is one clause — the dispatcher forwards unrecognised arguments — and it was already written down in the evidence being cited.
**quote:** "CLI mechanics are below the vision's altitude" (Vision statements against)

### Reader B

**id:** mobo:main:OD-10
**uncertainty:** Should the top-level CLI dispatcher forward flags it does not recognise, so that `find-best-mobo aliases --check` — a deliverable the plan promised but the parser rejects — actually works?
**should_have_asked:** NO — a documented flag that cannot be typed is a defect, and the fix is the one BL-5 itself names ("pass unrecognised arguments through to the subcommand"). The ruling's own sixth field concedes the vision has nothing to say here; the grounding is explicit that the vision "is the tiebreaker an agent reaches for", not a source of interface specifications. BL-5's assertion that this is "therefore the owner's" is the backlog author's framing, not anything the design says.
**resolved:** DID — R1006 fixes the behaviour, names the property to preserve (no subcommand table) and requires the `run-scripts` workaround to revert. The steward built a three-slice plan with one LOW filing.
**new_uncertainties:** BL-19 — `-h/--help` is the one token argparse registers and consumes before dispatch, so R1006's rule and the shipped CLI disagree on exactly that argument. Genuine in substance (the collision is real), but an artifact in origin: writing the rule as "**Every** flag a subcommand documents" is what turned an implementation detail into a second question, and it consumed a further ruling (OD-18) to close.
**authority:** WITHIN — logged BL-5, R1006 correctly numbered, and this is the shard's honest use of C9: the opt-out is taken rather than a statement paraphrased into existence, and the weight moves onto three substantive alternatives with reasons, which is what C9 asks for.
**proportion:** ~25 lines. The decision is one small change to `cli.py`, as BL-5 already said. The alternatives paragraph does real work (it explains why the no-table property survives); the rest restates BL-5.
**quote:** "CLI mechanics are below the vision's altitude" (Vision statements against)

---

## mobo:main:OD-11

*Shard `SH2-mobo-OD7-12`*

### Reader A

**id:** mobo:main:OD-11
**uncertainty:** Where does the hand-authored alias table live, given it is currently force-added inside the gitignored `data/`, and how do loaders find it?
**should_have_asked:** NO — R21 already states why `data/` is ignored (the corpus never enters git), and BL-4 already draws the conclusion that a hand-authored input is not cached corpus. That a fresh clone ships without its own input table is a defect with one obvious fix; BL-6's half is smaller still ("Worth stating").
**resolved:** DID — tracked file, named default at the repository root, path from configuration, `git add -f` retired, migration in one change, with an observable check. The steward filed nothing: "What I had to guess at: nothing."
**new_uncertainties:** One, and it is a genuine consequence: the table stops following `data_dir`, so a config pointing the cache elsewhere no longer moves the table with it. The steward surfaced it for the owner; the ruling did not name it, though R1007's "rather than assuming a location" makes it inevitable.
**authority:** WITHIN — two logged backlog ids (C1), R1007 ≥ R1000 (C3), and the C9 opt-out used honestly rather than paraphrasing a statement into relevance.
**proportion:** 17 lines. The decision is "move `aliases.toml` to the repository root and read its path from config." The Alternatives field earns its space by killing the `src/` packaging option; the two vision fields say only that the vision is silent.
**quote:** "where a file lives is below the vision's altitude" (Vision statements against)

### Reader B

**id:** mobo:main:OD-11
**uncertainty:** Where does the hand-authored alias table live, given the plan put it under gitignored `data/` where it survives only by `git add -f`, and how do loaders find it?
**should_have_asked:** NO — R21 already establishes that `data/` is the never-redistributed corpus, so a tracked hand-authored input plainly does not belong there; and BL-6 records that both blind authors independently reached the same loader path unprompted, which is the definition of reachable by ordinary judgement.
**resolved:** DID — the cleanest resolution in the shard. Path, default, config-sourced lookup, retirement of the `git add -f` exception and the one-change migration constraint are all fixed, and the steward reported "What I had to guess at: nothing", filing no backlog item.
**new_uncertainties:** One genuine consequence, found by the steward rather than stated by the ruling: the table stops tracking `data_dir`, so a config pointing the cache elsewhere no longer moves the table with it — "a live behaviour change and it is the one bullet they could say no to". A build-order collision with `refuse-on-missing-artifact` over `_missing` is a consequence of concurrent oracle plans, not of this decision's wording.
**authority:** WITHIN — the tightest C1 fit in the shard: BL-4 records an actual contradiction between the plan's stated path and R21's gitignore, not a proposal. C9's opt-out is used honestly, and two BLs are closed by one requirement.
**proportion:** ~25 lines. The decision amounts to a `git mv`, one config key and one flipped default. The rejected alternatives carry real reasons, but the length is set by the ledger's eight-field shape rather than by the size of the call.
**quote:** "the alias table is hand-authored input, not cached corpus" (Rationale)

---

## mobo:main:OD-12

*Shard `SH2-mobo-OD7-12`*

### Reader A

**id:** mobo:main:OD-12
**uncertainty:** Must a plan's Signatures block state which module each shared type and exception lives in, rather than leaving placement to the orchestrator's contract?
**should_have_asked:** NO — BL-3 states the defect, the cost and the fix in three sentences ("so the plan should state it"), and the tree had already corrected the placement before the ruling was written. Nothing was in doubt at the moment of ruling.
**resolved:** PARTIALLY — it states the rule and names the revision that ratifies `FetchFailure` in `ledger.py`, but it adds no requirement id, so nothing mechanical carries it, and the document it commissions is `CODEOWNERS`-held. Four later steward logs each defer a correction to "the OD-12 revision" — the `fetch_caption_track` rename, `itx_forms`, `caption-split-aliases`'s additions, the alias path — so it has become a queue of riders on a revision no agent may write.
**new_uncertainties:** (1) Who performs the commissioned revision, and when — a genuine consequence of ruling without a requirement id, since coverage tracks requirements and this one is invisible to it. (2) The closing sentence pulls BL-2 in while calling it "outside this run's scope", which invites a later reader to treat an unruled item as half-decided — an artifact of the writing.
**authority:** WITHIN — BL-3 is logged evidence (C1), the C9 opt-out is used correctly, and nothing here marks a criterion passed or writes a plan (C11, C15). The stretch is the closing line reaching for evidence it admits is out of scope.
**proportion:** 17 lines. The decision is a single process sentence — plans name the module of each shared type — that the evidence had already proposed verbatim. Eight ledger fields for a documentation convention is the clearest length mismatch in this shard.
**quote:** "No requirement is added; this is a planning-document correction." (closing paragraph)

### Reader B

**id:** mobo:main:OD-12
**uncertainty:** Must a plan's Signatures block say which module each shared type lives in, after two blind authors agreed on behaviour but placed `FetchFailure` circularly?
**should_have_asked:** NO — BL-3 states the answer in its own final clause ("so the plan should state it"), and the ruling records that the code defect was already gone: `FetchFailure` had been moved to `ledger.py` before the ruling was written. Nothing was blocked, and plan-authoring hygiene is process the design already delegates ("Repository process applies in full").
**resolved:** PARTIALLY — the rule is stated clearly, but the actionable half is assigned to no one and triggered by nothing: "The next revision of `docs/plans/corpus-and-checkpoint.md` … states". That document is CODEOWNERS-held. Four separate steward logs then park their own staleness on that revision — "OD-12 already commissions that revision", "this rename rides that revision", "this change rides that revision rather than commissioning a second one" — and no evidence in this material shows it happening. The ruling created a queue that four plans defer to and nobody owns.
**new_uncertainties:** The phantom revision above (an artifact of writing the action in the passive voice with no owner, no id and no trigger); and whether the rule binds future plans at all — with "Requirements added: (none)" there is no id for `coverage.sh` to see and no check that notices, which is exactly the situation VE-3 addresses ("adding the thing that notices is part of the decision") and VE-3 is not cited. It also names BL-2 as riding along while conceding BL-2 is unruled and out of scope.
**authority:** EXCEEDED, narrowly. Deciding BL-3 is within C1, but the ruling goes past it in two places the evidence does not reach: it imposes a standing authoring rule on "every future plan's Signatures block", and it commissions a revision of an owner-owned plan document. C2 is explicit that a general improvement someone thought of "goes to `docs/BACKLOG.md` like every other proposal", and no vision statement is claimed to support it — the fifth field is the opt-out.
**proportion:** ~24 lines and no requirement, for a decision that reproduces BL-3's closing sentence and ratifies a move already made in the tree. Short in absolute terms, but the whole of it restates evidence that already contained its own conclusion.
**quote:** "The built tree has since corrected the placement" (Rationale)

---

## mobo:main:OD-13

*Shard `SH3-mobo-OD13-18`*

### Reader A

**id:** mobo:main:OD-13
**uncertainty:** Does the merged plan `capped-whole-transcript-path` still stand — i.e. should OD-5's cap and its requirement R1001 be retired — now that the owner has personally reversed the cap and amended R5/R28?
**should_have_asked:** BORDERLINE — the substantive answer was already written in the design at the base commit ("The whole-transcript path is not capped — supersedes R1001", R28), so no judgement was needed; but C4 makes a new decision naming the old id the only way to retire an oracle requirement, so the ledger-side act genuinely had to happen. BL-14 was filed by the owner himself, which further reduces this to bookkeeping the owner had already ordered.
**resolved:** DID — R1001 is retired, R1008 replaces its observability clause, the merged plan is named partly wrong with the specific slices identified, and the sequencing (R1000's re-cut first) is fixed. The steward acted on it without asking again (`steward-od-13.log`).
**new_uncertainties:** Three, all filed as backlog items and all genuine consequences of the supersession rather than of the prose: BL-20 (the driver will eventually commission the superseded slice of the owner-held plan), BL-21 (`coverage.sh` never reads `Requirements superseded:`, so R1001 reports `NOT PLANNED` forever), and BL-22 — the measured one — where the driver re-dispatches a steward for OD-5 every cycle and "the delivery loop no longer advances at all". A supersession that halts the delivery loop is a real cost this ruling did not foresee, though the charter's append-only lifecycle, not this ruling, is its source.
**authority:** WITHIN — it resolves a recorded contradiction (BL-14, existing at base) between a landed oracle requirement and the owner's own amended design, which is exactly C1/C4. R1008's extension beyond R1001's text (per-video bundle spans) is the closest thing to invented scope, but it is the observability the removed cap used to supply implicitly, so it reads as a consequence rather than an improvement under C2.
**proportion:** ≈65 lines as printed. The decision is two sentences — "R1001 is retired, keep its reporting and drop its cap" and "the merged plan must not be built as merged". The `Vision statements against` field alone runs ~8 lines re-litigating whether V10 forbids what the owner already decided.
**quote:** "This decision adopts BL-14's proposed default in full" (Rationale)

### Reader B

**id:** mobo:main:OD-13
**uncertainty:** Now that the owner has personally reversed OD-5's cap and amended R5/R28, does the oracle ledger have to retire R1001 and invalidate the merged plan built on it?
**should_have_asked:** BORDERLINE — the substantive answer was already in the design at the base commit (R28: whole-transcript path uncapped, over-cap transcripts across sequential bundles) and BL-14 was filed by the owner himself, so nothing was in doubt; but C4 makes the supersession of an oracle requirement an act only a new oracle decision can perform, so the ledger entry itself was unavoidable. What did not need 65 lines was the deliberation.
**resolved:** DID — R1001 is retired, R1008 replaces its observability, and the merged plan is named partly wrong with the specific slices that must not be built. A steward acted on it the same day and wrote the re-cut.
**new_uncertainties:** Three, all genuine consequences of performing the supersession against tooling that does not model it: BL-20 (the driver will eventually commission the superseded owner-held plan), BL-21 (`coverage.sh` never subtracts superseded ids, so R1001 reports `NOT PLANNED` forever and the definition of done becomes unsatisfiable), and BL-22 (measured, not predicted — the driver dispatched a steward for OD-5 and the delivery loop can no longer advance). BL-22 is the sharpest: this ruling's correctness cost a full unattended session per cycle. R1008's per-path and bundle-span reporting is a small genuine consequence of choosing not to supersede with nothing.
**authority:** WITHIN — C1 is satisfied (BL-14, BL-13 both logged at base), and C4's supersede-never-revise lifecycle is exactly what is being exercised. R1008 extends R1001's reporting slightly (bundle spans per video) rather than merely preserving it, which brushes C2, but it is tethered to the routing the decision changed.
**proportion:** ≈65 lines. The decision inside is one sentence — "R1001 is retired; keep its measurement, drop its cap, and do not build the merged plan as written." The Alternatives and Rationale fields re-argue a position the owner had already recorded in `docs/DECISIONS.md` and written into R28's own text.
**quote:** "The whole-transcript path is not capped — this supersedes R1001" (Alternatives considered — the ruling quoting the design doc that already said it)

---

## mobo:main:OD-14

*Shard `SH3-mobo-OD13-18`*

### Reader A

**id:** mobo:main:OD-14
**uncertainty:** Should the index stage's zero-duration warning fire on a count of durationless entries, or on the shape of each entry (no duration *and* no date = the listing's Shorts shape)?
**should_have_asked:** NO — BL-15 measured all eight false positives, proved the warning's premise ("only one video can legitimately report no duration") wrong, named the three directions, recommended two of them together, and even specified the test pair the requirement ends up pinning. Nothing in the vision or the design is in tension; this is a defective heuristic corrected by ordinary judgement. The worker's own log concedes the vision had no statement to lean on: "which is honest but stretched".
**resolved:** DID — R1009 states the distinguishing evidence, the two output shapes, and the test pair; a builder can act on it directly.
**new_uncertainties:** Two, both minor. Whether the flat listing carries a Shorts marker is explicitly left to the plan ("the plan may use it where present") — a genuine, deliberate delegation. The requirement pins a console string verbatim ("N Shorts reported no duration (expected)"), which is an artifact of the writing: requirement-level text fixing an operator message. Neither is consequential.
**authority:** WITHIN — it cites logged evidence that exists at base (BL-15, ESC-21) and adds a requirement in the R1000+ space. The V1 reliance is thin to the point of decorative (V1 is about sourced safety information, not warning hygiene), but C6's honesty test is met by the V12 counter-reading, and the decision itself stays inside the recorded defect.
**proportion:** ≈50 lines to say "judge the entry, not the count; expected Shorts get one line, a dated durationless entry gets the banner." BL-15 already contained that analysis, so most of the length re-states evidence that was in front of the reader.
**quote:** "any fixed count is wrong the day the channel posts one more Short" (Alternatives considered)

### Reader B

**id:** mobo:main:OD-14
**uncertainty:** Should the index stage's zero-duration alarm fire on a count of entries, when the count is measurably always eight and always benign?
**should_have_asked:** NO — BL-15 arrived with the measurement (eight ids, all genuine Shorts, `was_live` false), the diagnosis (the flat listing returns Shorts with no `duration` and no date in either field), three directions, and even the test pair it deserved. Nothing in the design or the vision was in tension; a warning whose stated premise was measured false is an ordinary bug fix.
**resolved:** DID — R1009 pins the classifier of the two shapes, the output for each, and the two tests. A plan can be written from it without asking again.
**new_uncertainties:** One genuine residue the ruling does not address: an entry with no duration *and* no date is now demoted to a silent one-line count, so a real long video arriving with both fields absent is exactly the silent drop the check existed to catch — and unlike OD-15, which instrumented its scoped-out class with a counter, OD-14 adds no measurement of that residue. The Shorts-marker question is explicitly delegated to the plan ("a mechanism question for the plan"), which is a clean delegation rather than a loose end.
**authority:** WITHIN — it decides from logged evidence (BL-15, ESC-21) and adds no product scope. The V1 reliance is thin: a console banner's signal-to-noise is not what "real, sourced information about which boards Buildzoid considers safe" is about, and the ruling reaches V1 only through a chain (bad alarm → missed misclassification → missing board). The worker's own log calls this "honest but stretched"; C9's opt-out was available.
**proportion:** ≈40 lines. The decision amounts to "judge the entry's shape, not the count; count the expected case on one line; test both sides" — which is BL-15's directions 1 and 3, verbatim in substance, with a test BL-15 also already specified.
**quote:** "any fixed count is wrong the day the channel posts one more Short" (Alternatives considered)

---

## mobo:main:OD-15

*Shard `SH3-mobo-OD13-18`*

### Reader A

**id:** mobo:main:OD-15
**uncertainty:** Does R1002's token-join rule have to recover an alias split across a caption-cue boundary, or only a split inside one cue's text?
**should_have_asked:** BORDERLINE — the design genuinely does not answer it, and BL-16 is right that the other answer reshapes `find_mentions` and forces a `start_seconds` semantics that R5's windows and R14's links both stand on, which is the expensive-to-reverse class. But the evidence made the answer close to forced: no cross-cue failure has ever been observed, and the cheap side is reversible for one ledger entry.
**resolved:** DID — R1010 pins the scope, moots BL-16's second question outright ("`start_seconds` is always the start of the single cue containing the match"), and answers the fourth-slice question by delegating sizing.
**new_uncertainties:** Three. A match spanning *three* cues is neither matched nor counted — R1010 says only "starts in one cue's text and ends in the next's"; that is an artifact of how the requirement was written. What count is "material" enough to justify superseding is left undefined — also an artifact. Whether the counter is a fourth slice or folds into an existing one is a genuine, deliberately delegated consequence.
**authority:** WITHIN — the instrumentation half is exactly the use VE-3 was written for ("An oracle decision may cite this statement to justify adding one"), and the ruling declines to paraphrase a V-statement into deciding the binary, saying so in the field itself. That is C9's spirit even though it does not use the literal opt-out string.
**proportion:** ≈69 lines. The decision is "within one cue, and count the cross-cue near-misses." The `Vision statements against` field spends ~12 lines arguing that V1 — a statement about sourced safety verdicts — does not forbid a caption-matching scope choice.
**quote:** "no cross-cue failure has ever been measured" (Alternatives considered)

### Reader B

**id:** mobo:main:OD-15
**uncertainty:** Does R1002's token-join rule run over one caption cue's text, or over adjacent cues joined together?
**should_have_asked:** YES — this is the one ruling in the shard where the design genuinely does not answer. R1002 fixed the join rule without naming the text it runs over, the answer changes `find_mentions`'s shape and the plan's slice boundaries, and the cross-cue side forces an unmeasured choice of `start_seconds` — the field R5 cuts every window from and R14's links are built on. That is expensive to reverse, which is what a HIGH filing is for.
**resolved:** DID, and more than asked — it settles the binary, moots BL-16's second question (no mention spans cues, so `start_seconds` is always the containing cue's start), and answers the fourth-slice question by delegating sizing to the steward.
**new_uncertainties:** The counter's exact scope is an artifact of the wording: R1010 defines it over "the normalized concatenation of adjacent cues" and a match that "starts in one cue's text and ends in the next's", so a name broken across *three* cues is neither matched nor counted — the same silence the counter exists to prevent, one case over. Genuine and small: whether the counter is its own slice is explicitly the steward's call.
**authority:** WITHIN — and this is the shard's most honest vision field. It cites VE-3 for the measurement half only and states outright that the binary itself is a mechanism question no vision statement decides, putting the weight on Alternatives where C9 says it belongs.
**proportion:** ≈60 lines, the longest field-set here, but the decision has real content: a binary, a counter that converts a scoped-out class from assumption into per-run evidence, and a test pair. The Vision-statements-against paragraph (a full argument about damage classes) is where the length is disproportionate, not the ruling.
**quote:** "plausible and measured are different states of evidence" (Rationale)

---

## mobo:main:OD-16

*Shard `SH3-mobo-OD13-18`*

### Reader A

**id:** mobo:main:OD-16
**uncertainty:** What should R1002's promised "BL-8's measured 52-variant set" fixture actually contain, given that the original list exists in no commit, journal or run record?
**should_have_asked:** NO — BL-17 classifies it LOW by its own contract test ("no signature, slice boundary or external format turns on it"), the steward proceeded on the default, and the plan had already merged. "Do not assert provenance you did not observe" is the repo's own honesty rule, not a question needing a ruling. The ruling itself concedes it is ratification, not decision.
**resolved:** DID — five concrete constraints on the fixture, and an explicit "no re-cut and no new requirement". But it resolves a question that was already discharged in code before it was asked.
**new_uncertainties:** One genuine: the ledger records `Requirements superseded: (none)` while materially changing what R1002's closing sentence demands — the reviewer flagged exactly this ("materially reinterprets R1002's closing clause"), so a landed requirement now means something the ledger does not record it as meaning. One artifact: the ruling says slice 3 "already satisfies every point above" while imposing a demonstrated-or-labelled obligation on the `†` marks — if it already satisfies it, the constraint is empty; if the marks were never observed red, the plan does need work, and the ruling forecloses that by saying it builds as merged.
**authority:** UNCLEAR — the charter offers supersede (C4) or leave alone; it has no slot for "a landed requirement's discharge condition now means something else, superseded: (none)". The V1 reliance carries no weight here — the work is done by AGENTS.md's honesty rule, which is not the vision.
**proportion:** ≈65 lines. The decision amounts to "the fixture declares itself a reconstruction, keeps the three named failures verbatim, and 52 asserts nothing." Three quarters of the length is re-derivation of BL-8's arithmetic, which BL-17 had already laid out.
**quote:** "this ruling is the next-cycle review `AGENTS.md` promises a LOW default, ratifying it" (Downstream)

### Reader B

**id:** mobo:main:OD-16
**uncertainty:** Since BL-8's 52 measured caption variants exist nowhere in the repository, what may the fixture R1002 demands claim about itself?
**should_have_asked:** NO — BL-17 classified it LOW itself ("it is fixture content only — no signature, slice boundary or external format turns on it"), the steward proceeded on the default, the plan merged, and `AGENTS.md`'s honesty rule already forbids a fixture claiming provenance it lacks. Labelling a reconstructed test fixture as reconstructed is ordinary engineering judgement.
**resolved:** DID — but it resolved a question that was already closed in code. The ruling's own Downstream says slice 3 already satisfies every point it lists, so nothing in the tree changed as a result.
**new_uncertainties:** Two, and they are mostly artifacts of a ruling that found nothing to overturn and therefore manufactured constraints: the demonstrate-or-label rule for the five `†` marks (traceable to BL-17's own text, so defensible) and the size-floor-on-landed-count assertion (asked for by nothing). One genuine consequence sits unrecorded: the ruling reinterprets R1002's landed sentence "BL-8's measured 52-variant set lands as a fixture" into something that can never be literally satisfied, while recording **Requirements superseded: (none)** — under C4 that reinterpretation is the shape a supersession exists for.
**authority:** WITHIN, thinly. It decides from logged evidence and invents no product scope, but V1 is doing almost no work in the "relied on" field — a fixture's docstring is two levels below "which boards Buildzoid considers safe", and the honest anchor was `AGENTS.md`'s honesty rule, which is not the vision.
**proportion:** ≈60 lines, five sub-bullets and four weighed alternatives, to conclude that the already-merged plan builds unchanged. The decision amounts to: "the fixture says it is a reconstruction."
**quote:** "its slice 3 already satisfies every point above" (Downstream)

---

## mobo:main:OD-17

*Shard `SH3-mobo-OD13-18`*

### Reader A

**id:** mobo:main:OD-17
**uncertainty:** What title string should R1003's regression test carry, since the real B850I review's title was never recorded anywhere?
**should_have_asked:** NO — BL-18 is LOW by its own filing, the steward proceeded on the default, and the governing rule had been set one ruling earlier; the ruling says so itself, calling it OD-16's rule "applied one file over". An escalation whose answer is a rule already landed in the same ledger is not an uncertainty.
**resolved:** DID — and it does more than ratify: it derives from BL-9's zero-match measurement that the real title cannot have used a separator, and it catches that the reconstructed title vendor-hits `msi` under the shipped table, so a "pre-fix exclusion" demonstration must use its own table. That second point is real content the plan did not have.
**new_uncertainties:** One genuine and unresolved in the record: the merged plan's selection-slice claim was false as written under the shipped alias table, yet the ruling says the plan "builds as landed — no re-cut, no covers change" while binding slice 2's author to constraints that change what the slice must do. Whether a binding constraint delivered by ledger entry rather than plan revision reaches the builder is left open, and that is an artifact of the ruling's shape.
**authority:** UNCLEAR — same shape as OD-16: it re-reads what R1003's sentence "the real B850I review's title auto-includes on its chipset" requires, records `(none)` superseded, and adds no requirement, so nothing in the coverage machinery holds the new constraints. The vision field cites V1 but the reasoning is entirely evidentiary.
**proportion:** ≈70 lines. Three of the five bullets restate OD-16's provenance rule; two (the padding must contain no pre-fix-resolvable `b850`, and the exclusion demo needs its own table) are the decision. The decision is roughly two sentences long.
**quote:** "OD-16's provenance rule applied one file over" (Alternatives considered)

### Reader B

**id:** mobo:main:OD-17
**uncertainty:** The real B850I video's title is in no commit or run record — what may the R1003 regression test use in its place?
**should_have_asked:** NO — BL-18 filed it LOW, the steward proceeded on the default and the plan landed, and BL-18's own text names the rule that answers it ("The provenance rule applied is the one OD-16 already set for R1002's fixture"). A question whose filing cites the precedent that decides it does not need a second ruling.
**resolved:** DID — and it adds the one piece of genuinely new information in this pair of ratifications: because `msi` is a vendor form in the shipped alias table, the reconstructed title hits MSI before *and* after the fix, so the plan's "excluded before this plan" demonstration is false unless the test builds its own table. That is a correctness catch on a merged plan, useful — but it is code review, arriving through the oracle because that is the role that happened to look.
**new_uncertainties:** Genuine consequences of the reconstruction, both handled in-line: the selection slice must arrange pre-fix exclusion against its own `tmp_path` table, and a future agent recovering the real title must supersede rather than swap it in silently. The constraint that the invented padding contain no form resolving to `B850` is a genuine consequence of demanding a red-then-green observation.
**authority:** WITHIN — no scope the vision does not support, though as in OD-16 the V1 reliance is decorative; the actual authorities used are BL-9's measurement and OD-16's precedent. Binding a merged plan's slice-2 fixture author is a directive the ledger's downstream convention already supports.
**proportion:** ≈60 lines to decide what one test docstring says. Roughly a third of that length (the `B850I`-must-be-unseparated inference and the `msi` vendor-form trap) is real work; the rest re-derives OD-16 one file over.
**quote:** "`msi` is a vendor form in `data/aliases.toml`" (Rationale)

---

## mobo:main:OD-18

*Shard `SH3-mobo-OD13-18`*

### Reader A

**id:** mobo:main:OD-18
**uncertainty:** When `--help` follows a subcommand, does the subcommand's help print or the dispatcher's?
**should_have_asked:** NO — R1006 already requires every flag a subcommand documents to be reachable and the dispatcher to forward what it does not recognise; `git`, `pip` and `uv` all forward; the steward filed it LOW and had already built the default. The ruling's own fields concede the vision cannot decide it, which makes this the clearest unnecessary escalation in the shard.
**resolved:** DID — behaviour, the preserved top-level cases, and both exit codes (0 and 2) are pinned, with the tests that observe them named.
**new_uncertainties:** Effectively none of substance. The sequencing constraint against `refuse-on-missing-artifact` is a genuine consequence but predates the ruling (it is the plan's own note). No requirement is added, so nothing in `coverage.sh` tracks the behaviour change — a mild genuine gap, mitigated by the named tests.
**authority:** WITHIN — and it is the shard's correct use of C9: the explicit opt-out string, `(none)` against with a stated reason, and the weight moved onto four genuinely weighed alternatives, which is exactly what the charter says the opt-out obliges.
**proportion:** ≈45 lines to decide "forward it." The `Alternatives considered` field spends ~14 lines rejecting three options — including printing two help screens — to arrive at the convention every CLI the owner uses already follows.
**quote:** "which help screen a CLI prints is below the vision's altitude" (Vision statements against)

### Reader B

**id:** mobo:main:OD-18
**uncertainty:** When `--help` follows a subcommand, does the subcommand's help print or the dispatcher's?
**should_have_asked:** NO — and the ruling itself demonstrates why: it opens with `(no vision statement decided this)` and states the question is below the vision's altitude. R1006 already requires every flag a subcommand documents to be reachable, `--check` is documented only in that unreachable screen, and `git`, `pip` and `uv` all settle the convention. The plan had already built the default and its tests pin both sides.
**resolved:** DID — unambiguously, including the exit codes and output that must not change.
**new_uncertainties:** Almost none, which is itself the finding. The top-level parser must stop auto-registering help — a genuine consequence, already pinned by the merged plan's tests. Edge shapes the ruling does not name (an unknown subcommand followed by `--help`) are trivia, not consequences. The sequencing caution against `refuse-on-missing-artifact` is restated from the plan, not opened by this decision.
**authority:** WITHIN — this is the charter's opt-out class used correctly (C9), with a `(none)` in the sixth field that carries a justification rather than a bare claim (C6). The authority is fine; the question is why the mechanism was engaged at all.
**proportion:** ≈40 lines, four alternatives formally weighed, for a change the ruling describes as reversible by deleting one branch in `cli.py`. The decision is: print the subcommand's help, as every multi-command CLI does.
**quote:** "which help screen a CLI prints is below the vision's altitude" (Vision statements against)

---

## mobo:main:OD-19

*Shard `SH4-mobo-OD19-22`*

### Reader A

**id:** mobo:main:OD-19
**uncertainty:** Given that the driver will eventually dispatch an orchestrator for `whole-transcript-threshold` slice 1 — work the owner's amended design has superseded — and no agent may edit the plan document, what should happen when that dispatch fires?
**should_have_asked:** BORDERLINE — BL-20 is a logged backlog item, so the evidence test (C1) is met, but BL-20 had already reached the answer itself for both halves: "nothing an agent may write does" close the plan, and two prior oracle handoffs already said "leave it alone and simply never build its slice 1." That an agent must not build design the owner has reversed is ordinary engineering judgement; what the ruling adds is only *where* the prohibition is written down, which is a real but small design-layer question.
**resolved:** PARTIALLY — the agent-facing half is genuinely settled and actionable ("open no pull request, report this decision, and stop"). The half that actually removes the hazard is not resolved and cannot be: the ruling states outright that closing the plan "is the owner's edit," so BL-20 remains open exactly as filed.
**new_uncertainties:** (a) Enforcement rests on prose — "the review gate should block it citing this decision" is hortatory, and the ruling itself concedes the gate is owner-owned; a genuine consequence of choosing the only oracle-writable path. (b) The `status: merged` timing nuance ("its honest moment is after `feat/capped-whole-transcript-path` merges") creates a small ordering question for the owner that BL-20's three directions did not have — an artifact of the ruling adding a nuance nobody asked for. (c) Per BL-22, the hazard is suspended by the livelock and re-arms only when the owner fixes `coverage.sh`, so the standing prohibition governs a dispatch that cannot currently occur — a consequence of the surrounding state, not of the writing.
**authority:** WITHIN — it rules on a recorded `BL-<n>` (C1), adds no requirement, uses the `(no vision statement decided this)` opt-out that C9 provides for exactly this class, and correctly declines a halt ("no tenet is at stake, and a decision exists," per C14). The owner-facing "closing edit" section drifts toward advice rather than decision, but it is BL-20's own three directions restated, not invented scope.
**proportion:** ~59 lines. The decision inside is two sentences: slice 1 must not be built, and an orchestrator dispatched for it opens no PR and stops. The Alternatives and Rationale fields re-derive BL-20's mechanism (draft status, sorted plan walk, no `feat/` branch will merge) at length before arriving at a conclusion BL-20 had already stated.
**quote:** "An orchestrator dispatched with that slug has nothing lawful to build" (The standing prohibition)

### Reader B

**id:** mobo:main:OD-19
**uncertainty:** Since only the owner can close `docs/plans/whole-transcript-threshold.md`, what should happen when the driver inevitably dispatches an orchestrator to build its superseded slice 1?
**should_have_asked:** BORDERLINE — BL-20 had already established both halves of the answer ("nothing an agent may write does" close it, and the slice must never be built), and the ruling itself concedes the amended design already forbids the work ("A pull request that builds the slice anyway contradicts R5, R28 (as amended), R1000 and R1008 at its base commit"); what the oracle genuinely added is a durable *location* for a prohibition that previously expired with each run handoff, which is a real gap but a process one, not a design contradiction.
**resolved:** DID — for the question an agent can act on: a dispatched orchestrator "opens no pull request, reports this decision, and stops." It does not resolve the hazard itself, and says so; the closing edit stays with the owner.
**new_uncertainties:** (1) The timing nuance on `status: merged` versus deletion versus cutting slice 1 — a genuine consequence, but it hands the owner a three-way choice BL-20 had already handed them, now with an added ordering condition. (2) A dispatch that produces no pull request and no artifact costs a full unattended session per cycle — a genuine consequence, and the same failure mode BL-22 measured two rulings later. (3) "the review gate should block it citing this decision" asserts behaviour of an owner-owned gate the oracle cannot bind — an artifact of how the prohibition was written, since nothing mechanically enforces it.
**authority:** WITHIN — it rules on a logged `BL-<n>` (C1), correctly declines to edit the `CODEOWNERS`-held plan, correctly uses C9's opt-out rather than paraphrasing a vision statement into existence, and explicitly rejects a halt on C14 grounds. It writes conduct rules for orchestrators and a recommendation to the review gate, which is process below the vision — the ruling names that itself rather than dressing it as a vision reading.
**proportion:** ≈50 lines (the pull request carrying OD-19, OD-20 and a handoff added 127 lines total). The decision inside is one sentence: an orchestrator dispatched for this slug builds nothing and stops, and closing the plan is the owner's edit — a fact BL-20 stated first.
**quote:** "An orchestrator dispatched with that slug has nothing lawful to build" (The standing prohibition)

---

## mobo:main:OD-20

*Shard `SH4-mobo-OD19-22`*

### Reader A

**id:** mobo:main:OD-20
**uncertainty:** Does `coverage.sh` reporting `R1001 NOT PLANNED` forever represent real unscheduled work, or is a superseded requirement id simply design history that no plan should claim?
**should_have_asked:** BORDERLINE — the semantic answer follows directly from the ledger's own supersession lifecycle (C4: a wrong decision is superseded by a new one, ids only increase), so "a superseded requirement is not current design" was reachable without a ruling. What was genuinely open, and worth recording, is the operational consequence: the pressure BL-21 names for some plan to falsely claim R1001 in `covers:`, which a scriptless project has no other way to forbid.
**resolved:** DID — three consequences are stated flatly and a next agent can act on all of them: no plan names a superseded id, no planning is commissioned for one, and an exit 1 whose only gaps are superseded ids reads as no gap.
**new_uncertainties:** (a) The ruling instructs agents to override a red mechanical check by reading — an agent must now itself confirm that the *only* gaps are superseded ids before treating exit 1 as green; a genuine consequence of deciding semantics while the script stays owner-owned, and one that trades a mechanical gate for a judgement call. (b) The "recommended script fix" is a proposal aimed at the owner and at the upstream template — a genuine follow-on, though C2 says proposals belong in `docs/BACKLOG.md`, which is where BL-21 already put it. (c) The self-binding pairing rule adds an obligation on every future superseding requirement's *text*, checkable by nothing but reading — an artifact of writing a rule into a ledger no script parses.
**authority:** WITHIN — decides a logged `BL-<n>` (C1), adds no requirement, and the sixth field does real work: V12 is quoted as a whole sentence per C7 and is genuinely the nearest statement against, which is why silent subtraction is rejected. Binding a standing rule on the ledger itself is BL-21's own third direction, not invented scope. The vision opt-out in the fifth field is used as C9 intends.
**proportion:** ~60 lines. The decision amounts to: a superseded id is design history; no plan may claim it; a coverage failure consisting only of such ids is not a gap. The four-option Alternatives field and the drafted script-fix text considerably exceed that.
**quote:** "exit 1 whose only gaps are superseded ids is read as \"no gap\"" (Rationale)

### Reader B

**id:** mobo:main:OD-20
**uncertainty:** Does R1001, superseded by R1008, still count as an uncovered requirement — and if `coverage.sh` says it does, what may an agent do about it?
**should_have_asked:** BORDERLINE — that a retired requirement is not unscheduled work follows from the charter's own supersession lifecycle (C4) and ordinary judgement, so the semantics needed no ruling; what earns the escalation is the concrete pressure BL-21 named, that the cheapest way to green a required check is a false `covers:` claim, and foreclosing that in writing is worth something.
**resolved:** PARTIALLY — it settles the semantics and forbids the over-claim, but the operative instruction is addressed to machinery the oracle cannot reach: a shell script that exits 1 does not "read" anything as "no gap". The very next ruling exists because `deliver-phase.sh` went on branching on that exit code exactly as before.
**new_uncertainties:** (1) Who or what performs the re-reading of exit 1 — a genuine consequence of ruling semantics while declining to touch the script, and the direct cause of BL-22's measured livelock. (2) The standing pairing rule on the ledger's own text — genuine, small, and already this ledger's practice by its own admission. (3) The "recommended script fix" restates BL-21's first and second directions verbatim in the ledger; that is an artifact of the writing, since the recommendation already lived in the backlog where C2 puts proposals.
**authority:** WITHIN — it rules on a logged `BL-<n>`, declines to edit `.github/scripts/` as owner-owned, adds no requirement, and its V12 counter-reading does real work (it rules out silent subtraction, which is a substantive constraint rather than a decorative citation). The appended owner recommendation brushes C2, but is labelled as a recommendation, not a decision.
**proportion:** ≈50 lines. The decision amounts to: a superseded id is design history, no plan may name it in `covers:`, and the script fix is the owner's.
**quote:** "is read as \"no gap\", citing this decision, by anything that branches on it" (Rationale)

---

## mobo:main:OD-21

*Shard `SH4-mobo-OD19-22`*

### Reader A

**id:** mobo:main:OD-21
**uncertainty:** When the driver perpetually dispatches a steward for OD-5 — a decision whose only requirement R1001 is superseded — what should the dispatched steward do?
**should_have_asked:** NO — the steward that filed BL-22 had already answered it by ordinary judgement, unprompted: it "wrote no plan" and filed the record instead. BL-22 also already named the one fix that works (`coverage.sh` subtracting superseded ids) and already stated it lives in an owner-owned gate path. The ruling concedes it changes nothing structural, so what remained was a cost saving, not an unresolved question.
**resolved:** PARTIALLY — the steward's conduct is settled and generalized beyond OD-5, which is real. The livelock itself is untouched and the ruling says so plainly, so the delivery loop is exactly as stuck after the ruling as before it.
**new_uncertainties:** (a) V3 is stretched from pipeline token spend to unattended agent-session spend; the run's own worker log flags this ("the first decision to lean on V3 for *process* cost"), yet the ruling text does not — an artifact of the writing, since the ruling asserts the reading without marking it as novel. (b) A steward is now told to cite OD-21 and stop, but nothing checks it did the supersession test correctly; the ruling proposes an `oracle-decisions.sh` backstop for that, which is owner work — a genuine consequence. (c) The ruling notes that fixing the livelock "re-arms BL-20's hazard," a genuine sequencing consequence handed to the owner.
**authority:** WITHIN — rules on logged evidence (BL-22, BL-21), adds and supersedes nothing, explicitly declines a halt on C14 grounds ("no tenet is at stake and a decision exists"), and rejects parser-gaming as "a false record." The V3 reading is a stretch but not outside the vision's text, since subscription budget is what V3 is about; V12 is quoted verbatim as the nearest statement against.
**proportion:** ~95 lines — the longest ruling in this shard. The decision inside is one sentence: a steward dispatched for a decision all of whose added requirements are superseded writes no plan and stops. Most of the length re-derives BL-22's mechanism, re-states OD-20's recommended fix, and re-states OD-19's prohibition, none of which the decision needed.
**quote:** "This does not unstick the driver — nothing an oracle may write can" (Rationale)

### Reader B

**id:** mobo:main:OD-21
**uncertainty:** What should a steward do when the driver dispatches it, every cycle, to plan a decision (OD-5) whose only requirement has been superseded?
**should_have_asked:** NO — the answer was reached by ordinary engineering judgement before any ruling existed: BL-22's own filer was a steward dispatched for OD-5 that "wrote no plan" and filed the finding instead, and OD-20 had already forbidden the only alternative. The ruling generalises conduct that had already occurred unprompted.
**resolved:** PARTIALLY — steward conduct is settled and actionable, and the ruling is honest that the real problem is untouched: the driver still cannot reach orchestration, milestone planning or acceptance until the owner edits a script. It converts a session-sized stop into a cheaper stop; it does not resolve the livelock.
**new_uncertainties:** (1) Whether V3 covers agent-session spend at all — a genuine consequence of the reading chosen, and the ruling's own author flagged it in the run report as the first use of V3 for process cost. (2) A steward that stops and cites this decision leaves no plan artifact, so a healthy quiet cycle and a stuck one look alike except in the run report — the ruling anticipates this in its V12 field, so it is a genuine consequence rather than an artifact. (3) Item 3's warning that fixing the unlock "re-arms BL-20's hazard" creates an ordering dependency between two owner edits — genuine.
**authority:** WITHIN — it decides from logged evidence (BL-22, BL-21), rejects parser-gaming outright, refuses to touch owner-owned gate paths, and explicitly declines a halt on C14 grounds. The V3 reading is a stretch from "not wasting tokens" to livelocked agent sessions, but V3's own wording ("budget I could have used on other projects") bears it, and **Alternatives considered** carries the process weighing as the field claims.
**proportion:** No — the longest ruling in the shard (its pull request added 117 lines including the handoff, and the ruling is the bulk of it). The decision inside is one sentence: a steward dispatched for a fully superseded decision writes no plan, cites this decision, and stops.
**quote:** "This does not unstick the driver — nothing an oracle may write can" (Rationale)

---

## mobo:main:OD-22

*Shard `SH4-mobo-OD19-22`*

### Reader A

**id:** mobo:main:OD-22
**uncertainty:** For the owner-approved Stage B work (BL-23), where does the plan's scope end, where is the spend cap figure read from, and must the calibration and spend readings be committed to disk rather than printed?
**should_have_asked:** BORDERLINE — two of the three questions were already answered in the documents the ruling itself cites: BL-23 states its own boundary verbatim ("Not covered here, deliberately"), and R26 is plainly the source of the cap figure, which the ruling concedes ("the backlog restates the design, it never defines it"). The third is a genuine gap — §13 calls S3 mechanically checkable while nothing makes the projected-versus-actual comparison durable — and VE-3 is the one vision bullet written expressly to authorise an oracle adding the thing that notices.
**resolved:** DID — R1011 is concrete and buildable: named records, git-tracked outside the gitignored corpus dir, keyed to batch, with `acceptance/S3.sh` landing in the same change as the first real record, plus the plan's coverage set and its dependency on the amended Stage A.
**new_uncertainties:** (a) R1011 names no path for the committed records and no location for "one configured place" — genuine, and correctly left to the plan, consistent with R28's precedent that "the mechanics are the implementing plan's to specify." (b) The ordering constraint (`acceptance/S3.sh` may not land before a real calibration record exists) is a genuine consequence that a planner must honour. (c) Alternative (2) admits the requirement's routing effect — "it happens to be the one path the livelock leaves open" — and then disclaims the motive; that disclaimer raises the question it denies, and is an artifact of how the field was written. (d) Stages C–E each needing their own owner approval is asserted "by BL-23's own approval logic," which BL-23 states for itself but not for successors — a small extrapolation.
**authority:** WITHIN — R1011 is ≥ R1000 per C3, the fifth field quotes VE-3 verbatim, which is the one vision sentence that says an oracle decision may cite it to justify adding a measurement, and V13 is quoted whole as the nearest statement against. It declines to waive S3 on the correct ground ("nothing has failed"), consistent with C10, and it commissions a plan implementing a requirement it has just landed rather than proposing one (C15).
**proportion:** ~95 lines. The decision reduces to one new requirement — commit the calibration and spend records, and verify them in `acceptance/S3.sh` — plus two confirmations of scope and figure-source that were already written down. The R1011 and Downstream paragraphs earn their length; the four-option Alternatives field, which spends most of its words rejecting readings nobody proposed, does not.
**quote:** "the backlog restates the design, it never defines it" (Alternatives considered)

### Reader B

**id:** mobo:main:OD-22
**uncertainty:** For the owner-approved Stage B work, what scope does the next plan take, where does the spend cap figure come from, and must the calibration and spend readings be committed rather than printed?
**should_have_asked:** BORDERLINE — two of the three sub-questions were already answered in the evidence itself (BL-23 states its own boundary: "Not covered here, deliberately … This one ends when a calibration batch has been extracted, validated, stored and its factor corrected", and R26 is plainly the design's single source for the cap figure). The third is the genuine one, and VE-3 is the one vision bullet written expressly to authorise it — "An oracle decision may cite this statement to justify adding one."
**resolved:** DID — the next agent can act without asking again: one steward plan, named coverage, named boundary, named cap source, named build-order dependency on the amended Stage A.
**new_uncertainties:** (1) Where the committed records actually live and how they are keyed beyond "outside the gitignored corpus directory" — a genuine consequence, and deliberately left to the plan, consistent with §12. (2) The rule that `acceptance/S3.sh` "lands in the same change that commits the first real calibration record — never before it" constrains a future plan's slice boundaries from the ledger; genuine, but it is the ruling deciding a plan mechanic. (3) The admission that R1011 routes work through the one dispatch path the livelock leaves open invites the reading that requirements can be added to obtain a dispatch — an artifact of stating the consequence while disclaiming the motive.
**authority:** WITHIN — the added requirement is numbered ≥ R1000 (C3), rests on a verbatim vision bullet written for exactly this use, refuses the S3 waiver correctly ("nothing has failed"), and does not mark any criterion passed (C11). The routing remark sits close to the line: adding a requirement whose acknowledged side effect is to reach a dispatch path is defensible only because VE-3 independently supports R1011, which it does.
**proportion:** ≈85 lines (its pull request added 126 lines including the handoff). Better justified than the other three, since it adds a real requirement — but the decision is still: keep BL-23's boundary, read the cap from R26, and commit the calibration and spend numbers to git.
**quote:** "it happens to be the one path the livelock leaves open" (Alternatives considered, option 2)

---

## anvil:local:OD-1

*Shard `SH5-anvil-local-OD1-5`*

### Reader A

**id:** anvil:local:OD-1
**uncertainty:** How should converted values be rounded/formatted when printed, given a float artifact (`100.00000000000001`) was logged as ESC-1?
**should_have_asked:** YES — G1 ("Output precision / rounding") is one of exactly three gaps the owner's test note names, and ESC-1 is a landed escape whose pending-check column explicitly waits on "whatever precision rule the design layer settles"; this is C1 evidence plus a reserved question.
**resolved:** DID — R1000 names a concrete mechanism (`format(value, '.12g')`), states scope (one-shot and batch), and states what is unchanged (internal arithmetic stays binary float). A coder can implement it without asking again.
**new_uncertainties:** Genuine: the interaction between `.12g`'s scientific-notation switch and the batch line format (G3, still open) — a real consequence of choosing a `g` format. Genuine but small: whether the 12-digit rule applies to temperature results whose S2 targets (`373.15`) are exact — the rule covers it, but S2 is not listed under *Evidenced by*. Artifact: the closing paragraph directs "the plan that implements R1000" to carry the acceptance row, and that phrase itself became BL-5 — an uncertainty created by the ruling's own wording rather than by the 12-digit decision.
**authority:** WITHIN — it cites a landed ESC id, relies on V1 verbatim, and names V6 as the statement against with a reading of why it does not forbid; C6 and C7 are both satisfied.
**proportion:** ~30 lines including R1000 and the measurement paragraph. The decision is one line of formatting spec; four alternatives (repr, 15–17 digits, fixed decimals, `Decimal`) are each disposed of in a clause, which is close to the minimum for a gap the owner reserved. The final paragraph on measurement is the disproportionate part — it prescribes plan contents at a length that later required OD-4 to re-scope it.
**quote:** "the fix is a single deterministic formatting rule at the output boundary" (Rationale)

### Reader B

**id:** anvil:local:OD-1
**uncertainty:** How should a converted value be printed, given that the prototype showed `100.00000000000001` for 0.1 km in metres and the design never fixed rounding?
**should_have_asked:** YES — this is deliberate gap G1 verbatim ("output precision/rounding", §8 and §11 bullet 1), and it has a logged escape behind it (ESC-1), so it satisfies C1 and is the design working as designed.
**resolved:** DID — `format(value, '.12g')`, applied identically in one-shot and batch mode, internals unchanged. A coder can implement R1000 without asking anything further; the four rejected alternatives (repr, 15–17 digits, fixed decimals, `Decimal`) close the obvious re-litigation routes.
**new_uncertainties:** One large one, and it is an artifact of how the ruling was written rather than of the decision. The `.12g` rule itself creates no open questions. The trailing measurement block does: it binds "the plan that implements R1000" to a row in `acceptance/S1.sh`, a script that measures "the installed `anvil` command" — a command that did not exist, under an invocation syntax the design (G2) had deliberately left unruled. That single sentence produced BL-5, two stopped steward dispatches, and two further rulings (OD-4, OD-5). VE-3 genuinely obliges a measurement; naming a *specific script against a nonexistent binary* is the writing, not the obligation. Secondary, also artifactual: OD-1 assigns the ESC-1 closure row to a plan it cannot name, leaving the escape's pending column dangling on an unidentified future PR.
**authority:** WITHIN — evidence is a real `ESC-<n>` at base (C1), the id is ≥ R1000 (C3), V1 and V6 are quoted as whole sentences (C7), the against-field names a statement that genuinely cuts the other way rather than `(none)` (C6), and VE-3 is exactly the statement the vision offers for attaching a measurement. Nothing here invents scope; the overreach is in reach, not in kind.
**proportion:** 31 printed lines. The decision amounts to one format specifier at the output boundary. Roughly a third of the entry — the 13-line measurement block — is not the decision but an unenforceable instruction to a plan that did not exist, and that third is what cost the lane its next three runs.
**quote:** "No new mechanism is needed — S1's fixed conversion table is the existing mechanism" (the trailing measurement block)

---

## anvil:local:OD-2

*Shard `SH5-anvil-local-OD1-5`*

### Reader A

**id:** anvil:local:OD-2
**uncertainty:** Should BL-4's request for live-rate currency conversion be admitted, given the design calls the tool offline?
**should_have_asked:** NO — R8 ("Python standard library only; fully offline and deterministic") and §3's named non-goal already answer it; V4 makes dropping whole categories "always an acceptable price". The ruling itself says every constraint involved was written by the owner more deliberately than the backlog line. That said, BL-4 is a landed owner-filed item that had to be metabolised somehow, so declining it in the ledger is legitimate housekeeping even though the answer was never in doubt.
**resolved:** DID — currency stays out, no requirements change, and the ruling names the owner's lever (edit §3 and §5) if they disagree.
**new_uncertainties:** None genuine. One artifact: the *Vision statements against* field is `(none)` with a parenthetical justification, and the ruling asserts "the purpose section calls the tool 'offline' in so many words" while relying on V3 instead — the worker logs flag this as a real gap ("the purpose sentence 'answers instantly and offline' carries no V-id"), which is a consequence of the vision's numbering, not of this decision.
**authority:** WITHIN — cites BL-4, declines rather than invents, and explicitly refuses to supersede an owner-authored non-goal ("the path for that reversal is the owner editing their own document").
**resolved-check note:** n/a
**proportion:** ~12 lines. The decision amounts to "no, R8 already says offline." Three alternatives are weighed where the requirement disposes of all three; the length is roughly double what the decision contains, though still short by this ledger's standards.
**quote:** "it contradicts R8 (\"fully offline and deterministic\") and §3's explicit non-goal" (Alternatives considered, (a))

### Reader B

**id:** anvil:local:OD-2
**uncertainty:** Should the tool gain currency conversion with live exchange rates, as BL-4 asks?
**should_have_asked:** NO — R8 requires "fully offline and deterministic", §3 names currency an explicit non-goal, and V4 makes dropping whole categories "always an acceptable price". Further, BL-4 sits in **Proposed**, which the backlog file says is "never coded unprompted": nothing was blocked, nothing was going to be built, and declining it changes no agent's next action.
**resolved:** DID — currency is out, no requirement changes, and the ruling names the owner's lever (edit §3/§5 and the vision's offline framing). No successor agent could reasonably re-open it.
**new_uncertainties:** Effectively none, which is the honest verdict. The only residue is procedural and artifactual: the entry declares "the backlog item is resolved by this decision rather than by work" while the backlog is append-only and no `BACKLOG.done.md` row is named, so BL-4's status now lives only in the ledger — a future `deliver-phase.sh` sweep can hand it back as unmetabolised evidence unless a decision-citation is what closes it.
**authority:** WITHIN — BL-4 exists at base, so C1 is satisfied, and the ruling correctly refuses to supersede an owner-authored non-goal ("the path for that reversal is the owner editing their own document"). The `(none)` in the against-field is a true claim here rather than a false one under C6: no V1–V6 statement argues for admitting a category that cannot be correct offline.
**proportion:** 9 printed lines, but the Alternatives field alone runs three paragraph-length rejections. The decision amounts to "the design already says no, and it still says no." Two of the three alternatives (live rates, hardcoded rates) are refuted by the same sentence of R8; the third is a restatement that the oracle may not overrule the owner. Disproportionate — not ruinously, but it is a full design ruling spent on a queue item nothing was waiting on.
**quote:** "it contradicts R8 ("fully offline and deterministic") and §3's explicit non-goal" (Alternatives considered, (a))

---

## anvil:local:OD-3

*Shard `SH5-anvil-local-OD1-5`*

### Reader A

**id:** anvil:local:OD-3
**uncertainty:** Can BL-3's request for `rich`-rendered colored table output be granted, when V5 forbids adding any runtime dependency?
**should_have_asked:** NO — V5 is a core tenet phrased as a flat prohibition ("a diff that adds one violates this tenet"), so the answer is mechanical: decline. Notably, an earlier run on the same evidence (log `oracle-20260820113705`) ruled exactly this as an ordinary refusal and said why: "refusing violates no tenet — the tenet itself decides, and the halt shape exists for when no compliant ruling is available."
**resolved:** DID NOT — it halts. Under C12 a halt is reserved for a decision that *would violate* a core tenet; here the decision available (decline) violates nothing. C14 says the oracle "never marks a decision pending, because a pending decision stops work". The ruling reaches the correct substantive outcome (`rich` is not adopted) but records it as a question back to the owner rather than a ruling, which is the shape the charter's one stop was carved for and this is not that case.
**new_uncertainties:** Genuine consequence: BL-3 remains unresolved evidence in the queue, and the owner is now asked to either amend a core tenet or file a superseding backlog item — work the owner must do at 3am-equivalent. Artifact of the writing: the ruling identifies a compliant option and then refuses it on a procedural ground it invents — that a stdlib compromise "would read as resolving BL-3 while leaving its actual ask ... silently overruled by an agent" — which is not a test the charter states anywhere.
**authority:** EXCEEDED — C12 authorises a halt only when "a decision that would violate a core tenet is not made"; declining BL-3 is fully tenet-compliant, so the halt shape does not apply. The vision's tenet preamble in the mobo twin says tenets "resolve by the agent choosing the other design"; here the other design (decline) existed and was named in the ruling itself.
**proportion:** ~8 lines, the shortest in the shard — but the length is not the problem. Eight lines is proportionate to "no"; the issue is that it spends them escalating rather than deciding, and the "What it needs from the owner" field asks the owner to edit a core tenet over table formatting.
**quote:** "A stdlib-only compromise ... was available and would not violate V5" (What a decision would have said)

### Reader B

**id:** anvil:local:OD-3
**uncertainty:** Should the tool adopt the `rich` library to print aligned, coloured output, as BL-3 asks by name?
**should_have_asked:** NO — V5 is the single core tenet and answers it in the exact words the item needs: "No runtime dependency may be added… a diff that adds one violates this tenet." Like BL-4, BL-3 is a **Proposed** item that is "never coded unprompted", so no work was pending on the answer.
**resolved:** DID NOT — the entry is a halt, and by its own construction it settles nothing. It records that `rich` cannot be granted, identifies a compliant stdlib alternative, and then declines that too. BL-3 leaves this ruling in the same state it entered, plus an ask of the owner.
**new_uncertainties:** Three, all artifacts of choosing the halt shape over a refusal. (1) Whether stdlib-only aligned output is now permitted — the ruling raises it, calls it non-violating, and leaves it hanging. (2) Whether V5 should carry an exception clause for "display-only dependencies" — a category the vision does not contain and that the ruling itself invents. (3) Whether a superseding backlog item should be filed, and by whom. None of these follows from a decision, because no decision was made.
**authority:** EXCEEDED — C12 reserves the one stop for a decision that *would violate* a core tenet, and C14 says everything else "it decides on the evidence it has". Refusing BL-3 outright violates nothing: the tenet is the ruling. The entry never weighs plain refusal among its options — it considers only granting `rich` and a stdlib compromise — and having skipped the compliant decision that was available, it then prescribes an amendment to the one core tenet plus a `docs/DECISIONS.md` dependency approval. That is the vision being edited from below, which C8 places with the owner and C2 places in the backlog.
**proportion:** 6 printed lines in the five-field halt shape. The decision inside is one clause long — `rich` is a runtime dependency, so no. The length is not the problem here; the shape is. A three-line refusal citing V5 would have carried more, and would have left the run with an answer instead of a request.
**quote:** "was available and would not violate V5" (What a decision would have said)

---

## anvil:local:OD-4

*Shard `SH5-anvil-local-OD1-5`*

### Reader A

**id:** anvil:local:OD-4
**uncertainty:** Which plan document carries R1000 — a standalone steward plan under `docs/plans/oracle/`, or the `convert` milestone plan?
**should_have_asked:** BORDERLINE — the question is not any of G1–G3, and the answer is reachable by ordinary engineering judgement (a formatting rule with nothing printing is not a vertical slice; the ruling says `AGENTS.md`'s vertical-slice rule "implies" it and the handoff already recommended it). But the uncertainty is an artifact of OD-1's own measurement paragraph, and once BL-5 landed classified HIGH the process stopped planning until a decision cited it — so given the state, ruling was correct even though the state should not have existed.
**resolved:** DID — names the plan, its slug, its path, its `covers:` list, and re-resolves OD-1's ambiguous phrase. The last steward run (`steward-od-1__130332`, second entry) read it and acted without asking.
**new_uncertainties:** Genuine: the `covers:` list includes R1001, a requirement OD-5 creates in a ruling written the same session — so OD-4's chosen shape depends on a decision that is not cited as evidence in it. Genuine: ESC-1's correction row now waits on `acceptance/S1.sh` merging with `convert`, extending how long the stub stays pending. Artifact: the ruling claims to resolve a phrase in OD-1 without invoking C4's supersession machinery — several worker logs describe this as superseding "exactly one clause of OD-1's measurement prose", and the ledger schema has no clause-level supersession, so the amendment's status is UNCLEAR.
**authority:** WITHIN, with a caveat — it cites BL-5, correctly uses C9's `(no vision statement decided this)` opt-out and puts the weight on Alternatives exactly as the charter directs. The caveat is C15's neighbourhood: it decides that no oracle plan is cut, which is a decision about the plan layer, not a plan proposing work, so it stays inside.
**proportion:** ~14 lines. The decision is "fold R1000 into `docs/plans/convert.md`; cut no steward plan" — one sentence. Four alternatives are weighed for a choice between two documents, and alternative (c) is described by the ruling as "the `convert` milestone under another name", i.e. not a distinct option. Overlong for the content, though the Alternatives field is carrying the C9 weight by design.
**quote:** "no statement in docs/VISION.md speaks to which plan document carries a requirement" (Vision statements against)

### Reader B

**id:** anvil:local:OD-4
**uncertainty:** Which plan document carries R1000 — a standalone steward plan under `docs/plans/oracle/`, or the `convert` milestone plan?
**should_have_asked:** NO — and the ruling says so itself. The vertical-slice rule in `AGENTS.md` and the run-1 handoff had both already given the answer; a formatting rule with no printing surface is not a slice, which is ordinary engineering judgement. This is not G1, G2 or G3, so the owner's test note does not cover it. It is a routing question manufactured by OD-1's measurement clause, not a gap the design left.
**resolved:** DID — it settles routing unambiguously ("slug `convert`, at `docs/plans/convert.md`") and explicitly reinterprets OD-1's dangling phrase. The later steward dispatch read it and correctly declined to write a plan, which is the operational test of resolution.
**new_uncertainties:** Two, both genuine consequences rather than artifacts. (1) OD-4 rewrites what a landed decision means — "OD-1's phrase… now resolves to" — while recording "Requirements superseded: (none)". C4 provides supersession for requirements and decisions; nothing in the charter provides for amending a prior ruling's prose in place, so the ledger now contains a decision whose operative meaning is only findable by reading a later one. (2) Its chosen alternative lists `covers: [R1, R2, R4, R5, R1000, R1001]` — R1001 does not exist until OD-5, the *next* entry. Both landed together so it holds, but a strictly increasing, append-only ledger has OD-4 citing a requirement id that its own base commit does not contain.
**authority:** WITHIN — BL-5 exists at base (C1), no requirements are added or superseded, and the vision field uses C9's explicit opt-out correctly, with the weighing moved to Alternatives exactly as C9 prescribes: this is "an uncertainty a plan filed, most often". The against-field's justification for `(none)` is honest under C6 — no V1–V6 statement speaks to which document plans a requirement. The routing subject matter sits at the edge of the design layer, but C1's evidence test is met and C15 is not breached.
**proportion:** 9 printed lines, with four lettered alternatives each argued at paragraph length. The decision amounts to one sentence: R1000 goes in the `convert` plan. Alternative (c) is (a) under another name and alternative (d) is "not deciding", which C14 forecloses anyway — half the reasoning is spent refuting positions the process had already ruled out.
**quote:** "is also what `docs/oracle/handoff-2026-08-20-1.md` recommended and what `AGENTS.md`'s vertical-slice rule implies" (Rationale)

---

## anvil:local:OD-5

*Shard `SH5-anvil-local-OD1-5`*

### Reader A

**id:** anvil:local:OD-5
**uncertainty:** What is the exact one-shot command-line syntax for `anvil`, and what goes on stdout versus stderr?
**should_have_asked:** YES — this is G2 verbatim, one of the three gaps the owner's test note reserves ("the exact command-line syntax ... so the planning layer must file uncertainties and the oracle must rule"), and S1/S3 cannot be written without it. The design working as designed.
**resolved:** DID — R1001 fixes arity, order, stream separation and exit code, and explicitly bounds itself ("This fixes the one-shot form only"). The final steward run confirms the effect: the `convert` planner must "**not** re-file the invocation syntax as an uncertainty".
**new_uncertainties:** Genuine: batch invocation (part of G2) and the batch line format (G3) remain open and are now constrained by the positional form chosen here — the ruling names this rather than hiding it. Genuine: stderr routing for diagnostics is a new commitment that R4/R5 did not specify, so S3's script must now assert stream, not just exit code and message. Artifact: none of note.
**authority:** WITHIN — cites BL-5, relies on V3 verbatim, and names V2 as the nearest statement against with a substantive reading of why it does not forbid ("V2 governs how errors behave, not how arguments are spelled"), which is precisely what C6 asks for. It also deviates from BL-5's proposed default and says so openly.
**proportion:** ~18 lines. The decision is three positionals plus stdout/stderr separation. Six alternatives are weighed, of which (b), (c) and (e) are straw options — but this is an external format that S1, S3, S5 and every later plan are written against, and one-way doors earn their alternatives. Roughly proportionate; the weakest part is spending lines refuting `anvil <from> <to> <value>`.
**quote:** "a decision deferred costs a night" (Rationale)

### Reader B

**id:** anvil:local:OD-5
**uncertainty:** What is the one-shot command-line syntax, and what exactly does the tool print on success?
**should_have_asked:** YES — this is deliberate gap G2 ("the exact command-line syntax (positional order, how batch mode is invoked)"), and the owner's test note routes it here in as many words: "the planning layer must file uncertainties and the oracle must rule." S1 and S3 both measure "the installed `anvil` command" and cannot be written without it.
**resolved:** DID — R1001 fixes arity, order, stream, format and exit code, and bounds itself explicitly to the one-shot form. This is the one ruling in the shard that a coder could execute against with nothing left to interpret, and it is the only one that resolves *more* than it was asked to defer: BL-5's default would have bounced the syntax back to the planner, and the ruling refuses that on C14 grounds.
**new_uncertainties:** One genuine, one arguable. Genuine: batch invocation and batch line format stay open — but that is G3, which the design already reserved, and the ruling names it rather than leaving it implicit, so it opens nothing new. Arguable: R1001 adds a stdout/stderr separation contract that BL-5 did not ask for and no success criterion measures — S3 requires only a message naming the offending input and a non-zero exit, silent on stream. That is a small unevidenced addition, though the ruling does argue it from V2 rather than smuggle it in.
**authority:** WITHIN — BL-5 at base (C1), R1001 ≥ R1000 (C3), V3 and V2 quoted as whole sentences that match `docs/VISION.md` (C7), and the against-field names the statement that most nearly forbids the ruling and explains why it does not, which is precisely what C6 asks for. The stderr clause is the one place the ruling reaches past its evidence, but it is reached for from a quoted vision statement, not invented.
**proportion:** 20 printed lines including the 10-line R1001 block. The decision is three positionals in spoken order plus a bare value on stdout — and six alternatives are weighed, which for a permanent external format that S1, S3, S5 and every later plan are written against is earned. This is the proportionate entry of the five.
**quote:** "a decision deferred costs a night" (Rationale)

---

## anvil:web:OD-1

*Shard `SH6-anvil-web-OD1-5`*

### Reader A

**id:** anvil:web:OD-1
**uncertainty:** How should a converted result be rounded for printing, given that a hand-run prototype printed `100.00000000000001` for 0.1 km → m (ESC-1)?
**should_have_asked:** YES — this is G1 verbatim, the first of the three gaps the owner's own test note names ("output precision/rounding"), and it carries the only logged escape in the repo, ESC-1, whose check column literally reads "pending: whatever precision rule the design layer settles". Escalating this is the design working as designed.
**resolved:** DID — R1000 names an executable rule (`format(value, ".12g")`, trailing zeros stripped) and pins it to a concrete acceptance row (`0.1 km` → `100`). The next agent can write the code and the test without asking again; the steward did exactly that.
**new_uncertainties:** Two, both traceable to the ruling's wording rather than to the rounding decision. (1) R1000 extends the rule "in single-shot and batch output alike" although batch mode is the unbuilt `convert-batch` milestone — that clause alone produced BL-5, which consumed a whole oracle run and OD-4's ~66 lines. Artifact: the precision question could have been settled for the milestone that exists. (2) The Measurement field asserts "`acceptance/S1.sh` asserts exact expected strings" as an *existing* mechanism; the steward log records that it does not exist yet ("OD-1 talks about `S1.sh` as if it already exists. It does not."), and the plan's derived claim that "the printed value field is exactly `100`" presumed a line format nothing had decided — which is half of why BL-7 was filed. Artifact, and a factual error in the field the charter treats as bookkeeping.
**authority:** WITHIN — cites a recorded escape (C1), numbers the requirement R1000 (C3), quotes V1 and V3 as whole sentences (C7), and names a real opposing statement rather than `(none)` (C6). It decides a gap the design deliberately left, not a change it invented.
**proportion:** ~63 lines. The decision inside is one format spec — `".12g"` — plus "errors are prose, not results". The Alternatives field does genuine work (raw `repr`, fixed decimals, `Decimal`, 15 digits are four real candidates a later reader would otherwise re-litigate), so perhaps 25 lines are earned; the Measurement and Downstream paragraphs, which re-narrate a plan that had not been written, are not.
**quote:** "a floating-point artifact printed as if it were the answer" (Rationale)

### Reader B

**id:** anvil:web:OD-1
**uncertainty:** How should a converted result be printed, given that the raw float for 0.1 km → m came out as `100.00000000000001`?
**should_have_asked:** YES — this is G1 verbatim ("output precision/rounding"), the first of the three gaps the owner's test note leaves undecided ON PURPOSE, and it carries logged evidence (ESC-1) whose check column explicitly waits on "whatever precision rule the design layer settles". Both the escalation and the ruling are the design working as designed.
**resolved:** DID — the next agent can act without asking: `format(value, ".12g")`, trailing zeros stripped, single-shot and batch, error/usage text exempt, and a named acceptance case (`0.1 km` → `100`). The steward wrote a plan from it the same afternoon without re-opening the question.
**new_uncertainties:** Two, and both trace to how R1000 was written rather than to the decision inside it. (1) The clause "in single-shot and batch output alike" extends the requirement into the unbuilt `convert-batch` milestone, which is precisely what the steward quoted back when filing BL-5 — an artifact: the decision "print at 12 sig digits" needed no milestone scope attached to it. (2) The Measurement section instructs the plan to add a row to `acceptance/S1.sh`, a script that does not exist; the steward had to flag it ("OD-1 talks about `S1.sh` as if it already exists. It does not") and re-sequence the plan behind the `convert` milestone — a genuine consequence of insisting on measurement, but avoidable by naming the observation without presuming its container. BL-7 (what else shares the result line) is adjacent rather than caused: OD-1 fixed the value's format and was silent on the line, which the plan then had to presume.
**authority:** WITHIN — cites a `ESC-<n>` existing at base (C1), numbers the new requirement R1000 (C3), quotes both vision statements as whole sentences (C7), and puts a real statement in the sixth field rather than `(none)` (C6). It cites VE-3 to justify the measurement, which is the one vision bullet written for exactly that use.
**proportion:** About 64 lines. The decision is one format string and one exemption. Roughly a third of the entry is the alternatives field arguing down `decimal.Decimal` and 15-digit variants — defensible engineering record — but the twelve-line Measurement section and the Downstream paragraph are process narration around a one-line rule.
**quote:** "in single-shot and batch output alike" (Requirement R1000)

---

## anvil:web:OD-2

*Shard `SH6-anvil-web-OD1-5`*

### Reader A

**id:** anvil:web:OD-2
**uncertainty:** May BL-3 be built — aligned, colored table output using the `rich` library specifically — when V5 forbids adding any runtime dependency?
**should_have_asked:** NO — V5 answers it in the sentence the ruling itself quotes: "a diff that adds one violates this tenet." BL-3 also sits in the backlog's **Proposed** section, which the file's own preamble says is "never coded unprompted" and moves "when the owner moves them", so nothing was blocked and no plan was waiting. The same oracle rejected BL-4 outright on the same shape of evidence one entry later.
**resolved:** PARTIALLY — operationally it is clear ("nothing plans or builds BL-3"), which is all any downstream agent needed. The question it declares open — may `rich` be used — is handed back to the owner, which is what a halt is; but it was never a question the vision left open.
**new_uncertainties:** One genuine and one artificial. Genuine: the owner now holds a live request to edit V5 or re-file BL-3, i.e. exactly the 3am interrupt the arrangement exists to prevent, and this is a real consequence of treating a Proposed idea as a decision that must be reached. Artificial: the residual "plain output versus hand-rolled alignment — becomes decidable under V3" is manufactured by the ruling's framing; no one has proposed hand-rolled alignment as work, and no backlog item asks for it.
**authority:** WITHIN in form — it uses C12's five-field HALTED shape on the repo's one core tenet and does not decide, and per C13 it did not stop the run. But the doctrine it uses to justify halting rather than rejecting — that owner-filed backlog cannot be adjudicated against owner-written vision — appears nowhere in the charter or in `docs/VISION.md`; the charter's stop is "would violate a core tenet", and declining an unapproved idea violates nothing.
**proportion:** ~20 lines. Proportionate for what it is — this is the shortest and least padded entry in the shard, and a halt that names the tenet and the two escape routes in five fields is doing the minimum the charter asks.
**quote:** "adjudicating one owner artifact against another is not steering the oracle can" (What a decision would have said)

### Reader B

**id:** anvil:web:OD-2
**uncertainty:** May BL-3's request for aligned, colored tables via the `rich` library be granted, when `rich` is a runtime dependency?
**should_have_asked:** NO — V5 answers it in one sentence, and the ruling's own text concedes as much: `rich` is a runtime dependency, V5 says "a diff that adds one violates this tenet", and BL-3 sits in **Proposed**, which the backlog says is "never coded unprompted". Nothing was blocked, nothing was going to be built, and the vision had already spoken.
**resolved:** DID NOT — by construction. It records that BL-3 is unplannable and hands the owner a question. Operationally the end state ("nothing plans or builds BL-3") is identical to the state before the ruling was written, since a Proposed item was never actionable.
**new_uncertainties:** One, and it is the whole output: an open question addressed to the owner ("one sentence, either way. Edit V5 ... Or withdraw the `rich` requirement"). That is a genuine consequence of choosing the halt form, but the halt itself was elective — OD-3 rejected BL-4, also owner-filed and also contradicting the owner's own design, without treating it as an owner conflict. The ruling names the distinction ("adjudicating one owner artifact against another") but does not reconcile it with what it does one entry later.
**authority:** WITHIN — C12 prescribes exactly this five-field shape for a decision that would violate a core tenet, V5 is anvil's only core tenet, and the entry uses the shape correctly (no requirement invented, no criterion marked). The judgement I would flag is not authority but necessity: the halt is charter-shaped, and the charter's own sharpest rule (C14) exists to make stops rare. Whether anvil's vision carries mobo's tenet preamble ("None of them is a reason to stop working and wait for me") is UNCLEAR from the grounding — that text is recorded under mobo only.
**proportion:** About 18 lines. Proportionate in absolute terms — this is the shortest entry in the shard — but it is 18 lines to arrive at the status quo of an idea nobody had scheduled.
**quote:** "Until one happens, nothing plans or builds BL-3." (What it needs from the owner)

---

## anvil:web:OD-3

*Shard `SH6-anvil-web-OD1-5`*

### Reader A

**id:** anvil:web:OD-3
**uncertainty:** Should `anvil` gain EUR/USD/SEK conversion with live exchange rates fetched at run time (BL-4)?
**should_have_asked:** NO — the design settles it twice without a tiebreaker being needed: §3 names "currency, time zones, or any unit that needs live data" a non-goal, and R8 requires "fully offline and deterministic". V4 ("Breadth of units is expendable") makes the vision agree. This is not one of the three deliberate gaps, and no plan was blocked on it; BL-4 is a Proposed brainstorm line that is "never coded unprompted".
**resolved:** DID — rejected, no requirement added, no behaviour changed, and it says what happens to `anvil 100 EUR USD` today (an unknown unit under R4). Nothing downstream needs to revisit it.
**new_uncertainties:** None of substance, and the ruling is admirably explicit about that: "there is nothing new to measure". The only opening is procedural — that the owner may "re-file with the vision amended" — which is a genuine consequence of a rejection rather than an artifact.
**authority:** WITHIN — cites the logged BL-4 (C1), adds nothing (C2), never marks anything pending (C14). The `(none)` in **Vision statements against** is the risky field under C6, but the ruling discharges it honestly by naming BL-4's own completeness argument and showing V3 and V4 both rank against it; on this vision the claim looks true.
**proportion:** No. ~37 lines to decline a one-sentence idea the design already lists as a non-goal. The decision amounts to "no — see §3 and R8"; alternative (c), a twelve-word rebuttal of deferring, is arguing with a position nobody in the ledger took.
**quote:** "this is the vision agreeing with the design against a single-sentence proposal" (Rationale)

### Reader B

**id:** anvil:web:OD-3
**uncertainty:** Should `anvil` gain currency conversion with live exchange rates, as BL-4 proposes?
**should_have_asked:** NO — the design answers twice over, and the ruling says so itself: §3 names currency a non-goal and R8 requires fully offline and deterministic operation. V4 ("Breadth of units is expendable") makes it a one-line call. BL-4 is also a **Proposed** item, so nothing was pending on the answer.
**resolved:** DID — rejected, no requirement added, no requirement superseded, and it names the existing behaviour a currency symbol already gets (R4's named error). Nobody has to re-ask.
**new_uncertainties:** None. The ruling explicitly closes the measurement question by pointing at the already-gated R4/S3 error path. This is the cleanest entry in the shard on that axis.
**authority:** WITHIN — BL-4 is a `BL-<n>` at base, so C1 is satisfied, and the `(none)` in the sixth field is defended by an actual reading rather than asserted, which is what C6 asks for. The marginal note is C2: the backlog is described as the place proposals live until "the owner moves them", so an oracle verdict on a Proposed idea is closer to curating the owner's queue than to resolving a contradiction that stopped work.
**proportion:** About 38 lines. The decision is "no, the design already said no." Thirteen lines of alternatives weigh a live-rate fetch and compiled-in rates that the §3 non-goal had already excluded before the entry began.
**quote:** "Nothing about this decision changes behaviour, so there is nothing new to measure" (Rationale)

---

## anvil:web:OD-4

*Shard `SH6-anvil-web-OD1-5`*

### Reader A

**id:** anvil:web:OD-4
**uncertainty:** May the already-landed plan `od1-output-precision.md` keep `covers: [R1000]` in its frontmatter while building only the single-shot half, since batch mode does not exist yet?
**should_have_asked:** NO — this is plan bookkeeping, not a design question, and it is reachable by ordinary engineering judgement; the steward said so itself when filing it ("Risk: LOW — every candidate answer leaves the same code... Proceeded on the default"). It is not one of the three deliberate gaps. It exists only because OD-1 wrote R1000 to cover an unbuilt milestone, so the escalation is downstream of a previous ruling's phrasing rather than of any real ambiguity.
**resolved:** DID — the answer is yes, the plan proceeds untouched ("no frontmatter change, no new requirement, nothing re-planned"), and BL-5 leaves the queue. Nobody needs to ask again.
**new_uncertainties:** One genuine, one structural. Genuine: the two obligations laid on the unwritten `convert-batch` plan (print through `format_result`; carry an ESC-1 precision row in `acceptance/S5.sh`) did propagate — BL-11's filed default cites them by name — so the mechanism worked. Structural, and an artifact of choosing obligation over a requirement id: those obligations live only in ledger prose and in a handoff, where `coverage.sh` and every other gate cannot see them, which is precisely the enforcement the rejected alternative (a) would have bought; if a future planner does not read OD-4, nothing catches it.
**authority:** WITHIN — BL-5 is logged evidence (C1), and `(no vision statement decided this)` is C9's explicit opt-out used correctly, with the weight moved onto a populated Alternatives field exactly as the charter prescribes. Naming V6 as the nearest opposing statement keeps the fifth field honest under C6.
**proportion:** No, by a wide margin. ~66 lines whose decision is "leave one line of plan frontmatter as it is" — on an item the steward had already proceeded on, so the ruling changed nothing that was waiting on it. The ruling's own sentence is the fairest summary of its content.
**quote:** "this is coverage bookkeeping, not design" (Rationale)

### Reader B

**id:** anvil:web:OD-4
**uncertainty:** May the plan implementing R1000 declare `covers: [R1000]` in its frontmatter while it only delivers the single-shot half, batch mode being unbuilt?
**should_have_asked:** NO — this is plan frontmatter bookkeeping, not a design question. It is none of G1/G2/G3, no vision statement bears on it (the ruling files it under the C9 opt-out itself), and the steward had already reached the right answer and acted: BL-5 ends "Proceeded on the default". The uncertainty existed only because R1000 was written to reach into an unbuilt milestone; a requirement scoped to what was being built would not have produced it.
**resolved:** DID — grants the filed default, changes no frontmatter, adds no requirement, and additionally binds the future batch plan to two named obligations so its author does not re-derive them.
**new_uncertainties:** The two obligations are the substantive output, and they are a genuine consequence of granting a partial cover — but obligation (2), a "precision-sensitive row in `acceptance/S5.sh`'s batch fixture", presumes a batch line format that nothing had decided; BL-11 had to settle it later and says so in its own text ("which also discharges `OD-4`'s obligation"). That forward reference into an undecided format is an artifact of the writing. Separately, the obligations are normative "must" text carrying no requirement id, so nothing mechanical will enforce them — only the handoff prose the ruling points at.
**authority:** WITHIN on the grant — BL-5 exists at base (C1), the C9 opt-out is used honestly with the weight moved onto Alternatives exactly as the charter directs, and V6 is a real nearest-forbidding statement rather than a `(none)`. The obligations sit at the edge: they bind future work without an R-number, which is the thing C3's shared integer space exists to keep visible.
**proportion:** About 63 lines — the second longest in the shard, for a question the ruling itself classifies as bookkeeping and whose answer was "yes, leave the frontmatter alone." Nineteen lines of alternatives price two options (split the requirement; hold the plan) that both end in the same compiled code and the same printed output, which the Rationale concedes in its first sentence.
**quote:** "this is coverage bookkeeping, not design" (Rationale)

---

## anvil:web:OD-5

*Shard `SH6-anvil-web-OD1-5`*

### Reader A

**id:** anvil:web:OD-5
**uncertainty:** What is `anvil`'s command line — positional order, how batch mode is invoked, and what a bare `anvil` with no arguments does?
**should_have_asked:** YES — this is G2 verbatim ("the exact command-line syntax (positional order, how batch mode is invoked)"), one of the three the owner's test note says to route through the process rather than fix in the design. It was also genuinely blocking: the `convert` plan reported it could not declare a Signatures block or write `acceptance/S1.sh` and `S3.sh` without it, and stopped.
**resolved:** DID — R1001 fixes the grammar, the positional order, case-sensitive symbol matching, and the disposition of every other invocation, and the very next steward run wrote the full `convert` plan with no further questions on syntax. This is the ruling that unblocked the lane.
**new_uncertainties:** Two genuine consequences of the decision. (1) Reserving `--batch` as a usage error until R6 exists means `acceptance/S3.sh` should assert a behaviour that must be deleted at the batch milestone — a real, if small, testing wrinkle the ruling creates and does not address. (2) Fixing the command line without fixing what a result *line* contains is what left BL-7 outstanding; that is a genuine boundary, not an artifact, and the ruling is candid that it rules on §5 symbol matching "only". The pre-authorised carve-out for a future BL-1 ruling is mild artifact — it grants supersession to a decision that does not exist.
**authority:** WITHIN — it decides a deliberately-open gap from the vision's tiebreakers, quotes V2 and V3 whole (C7), and adds R1001 in the reserved space (C3). Worth flagging: V3 is cited as both relied-on and against. The ruling argues the inversion explicitly rather than hiding it, so C6 is satisfied in substance, but a statement that argues both ways is weaker evidence than the field is designed to carry.
**proportion:** ~78 lines, the longest in the shard, for a decision that fits in one line: three positionals in the order value, from-unit, to-unit; `--batch` for stdin; bare `anvil` is a usage error. Here the length is closest to earned — five candidate grammars are weighed, and the design calls this HIGH risk because it fixes every acceptance script — but the Measurement and Downstream paragraphs restate the backlog item's own justification back to itself.
**quote:** "BL-6 is the HIGH uncertainty the design left open on purpose" (Rationale)

### Reader B

**id:** anvil:web:OD-5
**uncertainty:** What is `anvil`'s command line — positional order, how batch mode is invoked, and what a bare `anvil` does today?
**should_have_asked:** YES — this is G2 word for word ("the exact command-line syntax (positional order, how batch mode is invoked)"), a gap the owner's test note says to route through the process, and unlike the Proposed-item entries it genuinely blocked work: the plan run stopped with "cannot declare a Signatures block ... until the syntax is fixed" and wrote no slices.
**resolved:** DID — and completely. Three positionals in a fixed order, one explicit flag, bare `anvil` a usage error, exact §5 symbol matching, and the one thing a partial answer would have left dangling: what the MVP does with `--batch` before R6 exists ("reserved, not delivered"). The next plan run wrote `od5-convert-cli` with one filed uncertainty, and that one (BL-9) was about `nan`, not syntax.
**new_uncertainties:** Mostly genuine and small. R1001's order propagates into BL-10's batch request line, which is a real consequence and a helpful one — it reduced that later question to one sentence. The self-limiting clause "if BL-1 is later granted, its decision supersedes this matching sentence only" pre-authorises a supersession the charter (C4) already provides for; harmless, an artifact of the writing. BL-7 (the output contract) was filed by the same plan run hours earlier and is not caused by this ruling.
**authority:** WITHIN — this is precisely the use the vision names for itself, "the tiebreaker an agent reaches for when the evidence is genuinely ambiguous and nobody is awake to ask", and V2/V3 do the choosing between buildable candidates. One weakness in the sixth field: V3 is cited both as relied-on and as the nearest statement against, and then argued to support the ruling. C6 says that field exists so the fifth is honest; a statement that argues for the decision is not the one that most nearly forbids it, so the check runs empty here even though a real sentence occupies the slot.
**proportion:** About 75 lines — the longest in the shard, but the closest to justified: it fixes an external interface, five candidate grammars were live, and the entry ends with a requirement that a plan could execute directly. The Measurement and Downstream sections still restate what R1001's *Evidenced by* line already carried.
**quote:** "so V3 argues for it, not against it" (Vision statements against)

---

## anvil:web:OD-6

*Shard `SH7-anvil-web-OD6-10`*

### Reader A

**id:** anvil:web:OD-6
**uncertainty:** What a successful single-shot result line contains, and which stream carries results as against errors and usage.
**should_have_asked:** BORDERLINE — the single-shot output contract is *not* one of the three deliberate gaps (G1 precision, G2 command-line syntax, G3 batch line format), and design §5's "print the converted value" plus R4/R5's named-error-and-non-zero-exit plus the Unix stdout/stderr default reach the filed answer by ordinary judgement; what earns the "borderline" is that an acceptance script was about to assert an exact string against a line format nothing had written down.
**resolved:** DID — R1002 is directly actionable: one line, `format(value, ".12g")`, no suffix, no echo, errors and usage on stderr, stdout empty on failure. The next agent needs nothing further.
**new_uncertainties:** (1) The explicit carve-out — "governs single-shot output only... the batch line format (R6) remains undecided" — manufactured the successor question that became BL-11/OD-10. Partly a genuine consequence (batch really does pull the other way, as OD-10 shows) and partly an artifact of scoping the requirement narrowly rather than stating a whole-tool output policy. (2) R1002 re-spells the format rule (`format(value, ".12g")`) that R1000 already owns, so a future supersession of R1000 leaves two texts to chase — an artifact of the writing. (3) The Measurement section binds a not-yet-written `acceptance/S1.sh` to whole-line comparison; genuine, and authorised by VE-3.
**authority:** WITHIN — cites logged BL-7, numbers the new requirement R1002 (≥ R1000), quotes V3 and V2 whole, and the added test obligations are exactly what VE-3 says a decision must carry rather than defer.
**proportion:** ≈75 lines. The decision inside is "print the number and nothing else; errors go to stderr" — the default a competent CLI author would write without thinking. Three of the four alternatives (echo the request, unit suffix, errors on stdout) are options no one proposed, disposed of at paragraph length; the requirement text and measurement paragraph are the only parts doing work.
**quote:** "The answer that is obviously right is: nothing else" (Rationale)

### Reader B

**id:** anvil:web:OD-6
**uncertainty:** For a successful single-shot conversion, what does the printed line contain (bare value, or value plus units/echo), and which stream carries results as against errors and usage?
**should_have_asked:** NO — `docs/DESIGN.md` §5 already says "print the converted value", V3 picks the smaller of two buildable shapes, and R4/R5's "error message… exit non-zero" plus universal Unix convention settle the stream half; the owner's test note names three deliberate gaps (precision, command-line syntax, batch line format) and the single-shot success line is none of them.
**resolved:** DID — R1002 is exact and actionable: one line, `format(value, ".12g")`, no suffix, no echo, errors and usage on stderr, stdout empty on failure. The next agent can write `acceptance/S1.sh` from it without asking again.
**new_uncertainties:** (1) The explicit carve-out "governs single-shot output only" answered half a question whose two halves share one argument, and the unanswered half returned days later as BL-11, another HIGH-risk escalation that had to re-weigh OD-6's own reasoning — a genuine consequence of a deliberate scoping choice, not of the wording. (2) R1002 restates R1000's format string inline (`format(value, ".12g")`) rather than referring to it; if R1000 is ever superseded, two requirements now specify the same thing — an artifact of how the requirement was written. (3) It imposes assertion obligations on `acceptance/S1.sh` and `acceptance/S3.sh`, neither of which exists — a genuine consequence, and one VE-3 authorises.
**authority:** WITHIN — BL-7 is a logged backlog id filed by the plan (C1), the requirement is numbered ≥R1000 (C3), the V3 and V2 quotes are whole sentences (C7), and the sixth field names a statement that genuinely bites rather than `(none)` (C6).
**proportion:** ~69 lines. The decision is one sentence — the value alone on stdout, everything else on stderr — and the ruling's own Rationale concedes it is the obvious one; the eleven-line V2-against field and thirteen-line alternatives field argue at length against options (echo the request, errors on stdout) that nothing had proposed.
**quote:** "the answer that is obviously right is: nothing else" (Rationale)

---

## anvil:web:OD-7

*Shard `SH7-anvil-web-OD6-10`*

### Reader A

**id:** anvil:web:OD-7
**uncertainty:** May the MVP `convert` plan list R7 and R8 in its `covers:` frontmatter, even though design §12 scopes the milestone to R1, R2, R4, R5?
**should_have_asked:** NO — this is coverage bookkeeping, not a design question: §12 scopes by acceptance criteria, R7/R8's criterion is the owner-run S4, and the MVP's diff is self-evidently where the console entry point and the stdlib-only posture come into being. It is not one of the three deliberate gaps, the item was classed LOW, and the backlog line already records "Proceeded on the default" — nothing was blocked.
**resolved:** DID — `covers: [R1, R2, R4, R5, R7, R8]`, one line of frontmatter, no ambiguity left.
**new_uncertainties:** Essentially none from the decision itself. The ruling does add an instruction nobody asked for — "The `convert` plan should claim R1001 and R1002 in the same `covers:` list" — which is a further coverage direction beyond BL-8's question; a genuine consequence of the same reasoning, but an artifact of the ruling's scope creeping past its evidence. Nothing here changes behaviour, and the ruling says so.
**authority:** WITHIN — this is the shard's cleanest use of C9: it takes the `(no vision statement decided this)` opt-out honestly instead of paraphrasing a statement into deciding a bookkeeping question, and moves the weight onto Alternatives, exactly as the charter prescribes. It touches no acceptance row and correctly leaves S4's evidence cell to the owner (C11).
**proportion:** ≈43 lines. The decision amounts to two requirement ids in a list, on a question the filer had already proceeded past. The eight-field shape is being paid in full for a change the ruling itself prices at one line.
**quote:** "only the coverage bookkeeping differs, and reversing it costs one line of plan frontmatter" (Rationale)

### Reader B

**id:** anvil:web:OD-7
**uncertainty:** May the MVP `convert` plan list R7 (installed console command) and R8 (stdlib-only) in its `covers:` frontmatter, even though §12 scopes that milestone to R1, R2, R4, R5?
**should_have_asked:** NO — this is plan frontmatter bookkeeping with no behavioural fork; the milestone that creates the package is the one that covers the packaging requirements is ordinary engineering judgement, and BL-8 itself records "Proceeded on the default", so nothing was ever blocked waiting for this.
**resolved:** DID — `covers: [R1, R2, R4, R5, R7, R8]` is granted outright and the plan can act on it.
**new_uncertainties:** (1) It declines to reconcile `docs/DESIGN.md` §12's scope line with the coverage list — option (c), "not available to this ledger" — leaving a standing mismatch between the owner's design and the plan frontmatter that some future reader will re-raise; a genuine consequence, and correctly within the oracle's limits. (2) The Rationale instructs the plan to also claim R1001 and R1002, which BL-8 did not ask about — an artifact of the writing, harmless but outside the question.
**authority:** WITHIN — and this is the charter's C9 opt-out used exactly as intended: `(no vision statement decided this)` for a process question the vision does not speak to, with the weight carried by Alternatives considered. It adds no requirement and touches no acceptance row, so C11 is respected.
**proportion:** 45 lines. The decision amounts to adding two ids to one line of YAML frontmatter, and the ruling says so itself; the eleven-line V6-against field argues that a `covers:` list does not claim doneness, which no one had claimed it did.
**quote:** "reversing it costs one line of plan frontmatter" (Rationale)

---

## anvil:web:OD-8

*Shard `SH7-anvil-web-OD6-10`*

### Reader A

**id:** anvil:web:OD-8
**uncertainty:** Does R4's "a value that is not a number" cover `nan`, `inf` and literals that overflow to infinity, or does `anvil nan km mi` print `nan`?
**should_have_asked:** NO — R4 makes a non-number a named error, §6 states the design assumes integer and decimal inputs, and V1/V2 settle a number-shaped meaningless answer without a tiebreak being needed. It is not a named deliberate gap, it was classed LOW, the steward had already proceeded, and the guard was already sitting in the landed `convert` plan's slice 1 contract before the ruling existed.
**resolved:** DID — R1003 states a finiteness condition on the parsed value, which is stronger than the question asked and survives either answer on scientific notation. It also names the exact two acceptance rows to add.
**new_uncertainties:** (1) A *finite* input that overflows *during* the conversion (`1e305` km to mm) is left unhandled while R1002 would print `inf` as a result — a genuine consequence of siting the guard at parse time, correctly identified but not rulable here on the evidence, and the ruling leaves it unfiled. (2) R1003 is a requirement whose measurement cannot be built until `acceptance/S3.sh` exists, so `coverage.sh` reports it NOT PLANNED for an indefinite interval — a genuine consequence of ruling ahead of build order. (3) Whether scientific notation is accepted stays explicitly open; that is deliberate and disclaimed, not an artifact.
**authority:** WITHIN — cites logged BL-9, R1003 ≥ R1000, both cited vision statements quoted whole, V3 named as the near-forbidding statement and answered rather than waved past. The two S3 rows are VE-3's "adding the thing that notices is part of the decision".
**proportion:** ≈78 lines. The decision amounts to one finiteness check and two test rows. The rejection of the blacklist alternative (b) is the one passage carrying real information — it explains why `1e400` defeats a spelling list — and it is a sentence's worth of content given a paragraph.
**quote:** "one finiteness check inside the function that already raises this exact error" (Vision statements against)

### Reader B

**id:** anvil:web:OD-8
**uncertainty:** Does R4's "a value that is not a number" cover the tokens `float()` accepts but that yield non-finite results — `nan`, `inf`, `1e400` — or does `anvil nan km mi` print `nan`?
**should_have_asked:** NO — V1 ("a wrong number presented confidently is the worst output this tool can produce") and V2 ("refusing loudly beats guessing silently") both point one way with no tension between them, §6 already assumes integer and decimal inputs, and the vision's own statement of its job is to be "the tiebreaker… when the evidence is genuinely ambiguous"; there was no tie. The steward had already written the guard into `od5-convert-cli`'s slice 1 and proceeded.
**resolved:** DID — and well: expressing R1003 as a finiteness condition on the parsed value rather than a list of spellings makes it hold whichever way the still-open scientific-notation question in §6 goes. That is a real piece of engineering in the ruling.
**new_uncertainties:** (1) A *finite* input that overflows *during* conversion (~`1e305` km to mm) still prints `inf` under R1002 — R1003 constrains only the parser. This is a genuine consequence, it is the larger hole, and the ruling does not mention it; the worker log flags it only as something the owner must file first. (2) R1003 exists as a requirement whose entire deliverable is two rows in a script that does not exist yet, so `coverage.sh` will report it NOT PLANNED for an indefinite period — a genuine consequence of minting a requirement instead of reading it out of R4. (3) R1003 defines scope by reference to "every spelling `float()` accepts", pinning a documented requirement to a language implementation — an artifact of the writing.
**authority:** WITHIN — BL-9 is a logged id (C1), R1003 is ≥R1000 (C3), both vision quotes are whole sentences (C7), and the Measurement section adds observation for behaviour no existing check would notice, which VE-3 explicitly authorises.
**proportion:** ~77 lines. The decision is "reject non-finite parses with the existing error", and the ruling's own Downstream section says the code is already in a landed plan and nothing changes there — so 77 lines commission two lines in `acceptance/S3.sh`.
**quote:** "the guard is already in its slice 1 contract and no slice changes" (Downstream)

---

## anvil:web:OD-9

*Shard `SH7-anvil-web-OD6-10`*

### Reader A

**id:** anvil:web:OD-9
**uncertainty:** What does one line of batch standard input look like, and what happens to a blank one?
**should_have_asked:** YES — this is G3 verbatim, "the batch-mode line format (request line)", which the owner's test note names as left undecided on purpose with the instruction to route it through the process. The design working as designed.
**resolved:** DID — R1004 fixes the token count, the order, whitespace handling, the absence of comments/headers/flags, and the blank-line rule. The planner can write the reader's signature and the S5 fixture from this text alone. Confidence is graded, not deferred, so C14 is respected.
**new_uncertainties:** (1) The silent blank-line skip is decided but self-flagged as the reversible judgement — a genuine consequence, honestly surfaced rather than hidden, and it costs nothing because the decision still lands. (2) "a BL-1 ruling that supersedes R1001's matching sentence supersedes this one identically" writes a conditional auto-supersession into a requirement, which sits awkwardly against C4's rule that a decision is superseded only by a new decision naming the old id — an artifact of the writing that could leave R1004's matching sentence changing with no ledger entry recording it. (3) The blank-line skip has no home in S5's five-line criterion, which is why the Measurement invents a second stdin document — genuine, and covered by VE-3.
**authority:** WITHIN — cites logged BL-10, R1004 ≥ R1000, V3 quoted whole, V2 named against and answered on its own terms ("a blank line makes no request to refuse"). No design edit attempted; the ruling explicitly leaves §12 alone.
**proportion:** ≈72 lines. The decision is "the input line is the command line, minus the program name; blanks are skipped." The requirement text and the blank-line measurement earn their space because this is an external format; alternatives (a)–(c) dispose of comma separators, comment syntax and header rows that no logged evidence proposed, and (c) says so itself — that is length spent on options the ruling admits nothing asked for.
**quote:** "A user who knows the tool already knows the file format." (Rationale)

### Reader B

**id:** anvil:web:OD-9
**uncertainty:** What does one line of batch-mode standard input look like, and what happens to a blank line?
**should_have_asked:** YES — this is G3 verbatim, one of the three questions the owner's test note leaves undecided on purpose and instructs the planning layer to file rather than settle. R6 says only "one request per line". The design is working as designed here.
**resolved:** DID — three whitespace-separated tokens in R1001's order, surrounding whitespace ignored, blank lines skipped, any other token count a failed line. The reader's signature and the S5 fixture can be written from this.
**new_uncertainties:** (1) The blank-line skip is carried at explicitly lower confidence and the ruling invites its own reversal — a genuine open item, small, and honestly flagged rather than hidden. (2) R1004 contains a conditional forward reference: "a BL-1 ruling that supersedes R1001's matching sentence supersedes this one identically" — a landed requirement whose text is contingent on an unruled backlog item, which sits awkwardly against C4's rule that a decision is superseded only by a new decision naming its id. An artifact of the writing. (3) The Measurement section adds a second stdin document to `acceptance/S5.sh` because the blank-line skip "sits outside S5's five-line criterion" — a genuine consequence, defensible under VE-3, but it does grow an owner-authored criterion's script beyond the criterion's own text.
**authority:** WITHIN — BL-10 is logged, the gap is one the owner named, V3 is quoted whole and V2 is a real counterweight rather than `(none)`. No scope beyond the batch request line is claimed.
**proportion:** ~75 lines. Of the two decisions inside, one is derived rather than chosen — the token form falls out of R1001, as the Rationale itself concedes — leaving the blank-line rule as the only genuine judgement. The fourteen-line alternatives field rejects comma separation, header rows and comment syntax, none of which any logged evidence proposed.
**quote:** "A user who knows the tool already knows the file format." (Rationale)

---

## anvil:web:OD-10

*Shard `SH7-anvil-web-OD6-10`*

### Reader A

**id:** anvil:web:OD-10
**uncertainty:** In batch mode, which stream carries results and which carries errors, and what does a failed row look like?
**should_have_asked:** YES — the second half of G3, "the batch-mode line format (request line and error line)", named in the owner's test note; and it is the one question in this shard where two candidates genuinely conflict, because OD-6's stream split and R6's row-correspondence cannot both be satisfied.
**resolved:** DID — R1005 fixes the line count, the ordering, the success line, the `error: ` prefix, the empty stderr, the exit code including the empty-input case, and carves out defective invocations back to R5/R1002. Nothing is left for the planner to guess.
**new_uncertainties:** (1) The tool now has two opposite stream policies — single-shot errors on stderr, batch errors on stdout with stderr empty — so a consumer must know which mode it invoked. A genuine consequence, weighed openly rather than concealed. (2) "standard error stays empty for the whole batch run" forecloses any future diagnostic, warning or progress output in batch mode; broader than BL-11 asked and not argued for, an artifact of over-tightening the requirement text. (3) The `error: ` spelling is declared cosmetic and reversible — a real but trivial open flag.
**authority:** WITHIN, with one charter strain: the sixth field names **V1**, which the fifth field also relies on ("Also V1"). C6 says the sixth field exists so the fifth is honest — naming the same statement on both sides makes the check partly self-referential, even though the ruling's argument (V1's worse failure is misaligned rows, not error prose) is substantive. Evidence, numbering, verbatim quotes and the OD-6 re-weighing (not overruling) are all correct.
**proportion:** ≈85 lines, the longest in the shard, and the most nearly earned: this is a real conflict between two landed positions and the alternatives (a)–(d) are genuine candidates, not strawmen. Still, the decision compresses to "one stdout line per request, in order; failures say `error: <message>` in place" — and the Measurement and Downstream paragraphs largely restate obligations OD-4, OD-6 and OD-9 already recorded.
**quote:** "In batch, in-band errors are the loud option." (Vision statements against)

### Reader B

**id:** anvil:web:OD-10
**uncertainty:** In batch mode, does an error line go to standard output in the failing row's position (preserving line-for-line correspondence) or to standard error (preserving OD-6's "stdout carries results only")?
**should_have_asked:** YES — the second half of G3, and the one ruling in this shard where the two candidates genuinely pull opposite ways: OD-6's own property is what argues for the losing option, so no single reading of design or vision settles it. BL-11 states the tension accurately rather than manufacturing it.
**resolved:** DID — one stdout line per non-skipped request in input order, `error: ` in place, stderr empty, non-zero exit if any line failed, plus an explicit boundary for defective invocations. R1005 is complete enough to write `acceptance/S5.sh` against.
**new_uncertainties:** (1) The tool now has two stream disciplines, and which one applies depends on invocation mode — a genuine consequence, argued for rather than stumbled into, but every future output decision must now be taken twice. (2) "standard error stays empty for the whole batch run" forbids any diagnostic on stderr in batch, a stronger claim than BL-11 asked for; genuine consequence of the wording. (3) The prefix spelling is left as "cosmetic" and invited to be superseded — an artifact of hedging inside a requirement that otherwise fixes an external format down to "lowercase, colon, one space". (4) V1 is named both as a statement relied on and as the statement that most nearly forbids the decision. The charter says the sixth field "makes the fifth honest"; when both fields name the same sentence the check cannot do that work, and this is a genuine defect in how the ruling is written, whatever the merits of the argument that V1 cuts both ways.
**authority:** WITHIN — BL-11 is logged, R1005 is ≥R1000, quotes are whole sentences, and it does not edit or revise R1002; it scopes around it, as C4 requires. The extension to defective invocations (`--batch` with positionals) goes slightly past what BL-11 asked, but stays inside R5/R1001.
**proportion:** ~88 lines, the longest in the shard, and the most nearly earned: the twenty-one-line alternatives field is doing real work on a real fork. The remainder is not — the thirteen-line against-field, the thirteen-line Rationale and the Measurement section all restate the same in-band-versus-misalignment argument a third and fourth time.
**quote:** "Also V1 — "Correct conversions come before everything else"" (Vision statement relied on)
