## mobo:main:OD-1
**id:** mobo:main:OD-1
**uncertainty:** Should anything be built here about `template-sync` failing every conflicted `copier update`, given ESC-17 and BL-12?
**should_have_asked:** NO — BL-12's own last paragraph already answers it ("Both the check and the workflow it guards are owner-owned gate paths, so the ruling is the owner's"), and nothing in mobo's design or vision governs the template's CI. This id reached the oracle because `deliver-phase.sh` hands over every escape no decision has cited, not because an agent was stuck.
**resolved:** DID — the next agent can act on it: build nothing, take it upstream. It settles the question as posed, which is that there was no product question.
**new_uncertainties:** It names `docs/template-bugs.md` as "this run's collection point" without anyone being able to write there — the oracle worker log records that its own handoff path was unwritable, so the redirection is a genuine consequence with no assigned owner. ESC-17 also remains without a closure row (its check is still pending), so the escapes file's own rule means the oracle can be handed it again; that is machinery, not this ruling's fault.
**authority:** WITHIN — it uses C9's opt-out correctly rather than paraphrasing a vision statement into existence, and it refuses all three alternatives on the ground that they live in owner-owned gate paths, which is exactly C1's "the oracle cannot invent a design change".
**proportion:** ≈25 rendered lines (8 schema fields plus a 5-line closing note) for a decision that amounts to one sentence: this is not ours, do nothing. Three alternatives are weighed to reach "nothing".
**quote:** "Template-sync conflicts are the template's to fix; nothing is commissioned here" (heading)

## mobo:main:OD-2
**id:** mobo:main:OD-2
**uncertainty:** Do the three process escapes (ESC-18/19/20) require a design change, or are they already guarded?
**should_have_asked:** NO — the ruling's own sixth field concedes the reason: "all three escapes concern agent process, not the product the vision describes." Whether a landed script already guards a recurrence is a fact readable from the tree, not a design uncertainty; again the ids arrived by automatic hand-off, not by an agent halting.
**resolved:** DID — it checks each escape against the tree, names the mechanism now guarding it, and states that nothing is plannable. An agent reading this does not have to ask again.
**new_uncertainties:** None substantive. One genuine consequence: ESC-18's candidate (2) and ESC-19's earlier-catch harness are left "owner/template work" with no closure row possible (the escapes file requires a closure row to name a check that *exists*), so these ids stay live in the ledger indefinitely. That follows from the decision, not from its wording.
**authority:** WITHIN — alternative (1), adding product requirements that encode process rules, is rejected on precisely C2/C1 grounds, and the halt option is refused with an explicit "no tenet is at stake", which is C12/C14 applied correctly.
**proportion:** ≈28 rendered lines, of which the Rationale is a single ~250-word paragraph auditing three escapes. The decision inside is "nothing to do"; the length is verification work, which partly earns it, but the eight-field frame is applied to a null result.
**quote:** "nothing is plannable by an agent, and nothing in the product design was wrong" (Rationale)

## mobo:main:OD-3
**id:** mobo:main:OD-3
**uncertainty:** Do the three fixed defects (ESC-21/22/23) need any further design decision, or only ledger closure?
**should_have_asked:** NO — all three fixes were already merged and verifiable in the tree, and ESC-21's design side was already settled by the owner as R25. There was no contradiction to resolve; the ruling says so itself.
**resolved:** DID for the design question — no requirement is needed, the fixes stand. It does not resolve the residue it names, because that residue is not the oracle's to write.
**new_uncertainties:** The closure rows for ESC-21 and ESC-22 are identified as needed "on a chore branch" but assigned to nobody — a genuine consequence, and per the escapes file's own preamble a missing closure row is exactly what makes the oracle be handed these ids on every future run. ESC-23's actionlint stub stays pending with no path to closure.
**authority:** WITHIN — it declines to duplicate R25 with a second requirement and declines to commission a `.github/workflows/` check, both correct under C1/C2, and it does not mark anything passed (C11).
**proportion:** ≈27 rendered lines for "the fixes landed; someone should write two closure rows." The Rationale carries real verification (file names, constants, the red-then-green S9 run), so most of the length is evidence rather than restatement.
**quote:** "Downstream bookkeeping, which is not this role's path to write" (Rationale)

## mobo:main:OD-4
**id:** mobo:main:OD-4
**uncertainty:** How should the excerpt merge stop double-counting overlapping text, which inflated the cost projection 4.8x?
**should_have_asked:** NO — BL-10 already named the fix in its last sentence ("giving `merge_overlapping` access to the cues so it can re-cut the merged span rather than concatenate"), and a projection that counts the same characters five times is a defect against R7's stated purpose, not a design choice. Ordinary judgement reaches "re-cut, don't concatenate."
**resolved:** DID — R1000 states a checkable invariant (each character at most once, sum ≤ transcript characters, both the projection and the R28 ratio computed from the re-cut text) and a regression fixture. The steward built a plan from it without stopping.
**new_uncertainties:** Genuine: "its transcript's characters" is nowhere defined, so the steward had to invent `transcript_characters()`; and R1000's R28-ratio clause binds a path that does not exist yet, which the steward had to leave unbuilt. Artifact of writing: OD-5's closing sentence tells a *different* plan to carry R1000, so two plans claim one requirement — the OD-4 steward flagged this collision explicitly.
**authority:** WITHIN — V3 is quoted as a full sentence, V4 is named as the nearest statement against with a substantive reason (the duplicate text buys no better source), which is C6 working rather than being performed.
**proportion:** ≈35 rendered lines. The decision is one sentence — stop counting the same characters twice — but the requirement text and the measurement note are doing real work, so the excess is modest.
**quote:** "paying repeatedly for identical characters" (Rationale)

## mobo:main:OD-5
**id:** mobo:main:OD-5
**uncertainty:** Should the owner's BL-13 proposal replace excerpting with whole transcripts, and must the whole-transcript path have a size ceiling?
**should_have_asked:** BORDERLINE — the ceiling question is genuinely open (BL-13 itself says "a per-video size ceiling probably still has to exist somewhere", and a merged plan carried "do not build this slice until it is answered"), but the wholesale question was already answered by the owner's recorded 2026-08-16 ruling that kept excerpting, which the ruling itself cites.
**resolved:** DID for the design question — R1001 gives a testable routing rule and explicitly unblocks the pending plan. It did not survive: the grounding shows the owner reversed the cap the same day ("The whole-transcript path is not capped — supersedes R1001").
**new_uncertainties:** Artifact of writing: the closing sentence sends R1000 *and* R1001 to `whole-transcript-threshold` while OD-4 handed R1000 to its own plan, and the OD-5 steward logged three HIGH guesses off this ruling (plan scope, `covers:` naming R28, whether the cap-forced fallback is a third path). Genuine consequence, downstream: R1001's permanent presence in an append-only ledger after supersession is what BL-21 and BL-22 record as a driver livelock — a full unattended session per cycle re-deriving the supersession in order to stop.
**authority:** WITHIN — it refuses to reverse a recorded owner ruling from the ledger, quotes V10 and names V4 against with a real argument, and the cap is drawn from BL-13's own "worth weighing" bullet rather than invented, so C1 is met and C2 is not breached.
**proportion:** ≈45 lines, the longest in the shard, for a decision of one sentence: a transcript goes whole only if it fits one bundle, else it falls back to excerpts. The Alternatives field's length is earned by the refusal to adopt BL-13; the rest is not.
**quote:** "That plan should be revised to carry R1000 and R1001." (closing paragraph)

## mobo:main:OD-6
**id:** mobo:main:OD-6
**uncertainty:** How should the matcher recover board names the captions split in two, without letting an alias match inside a fused token?
**should_have_asked:** BORDERLINE — BL-8 says "Needs a ruling before either is built" and the two directions differ in kind (hand-maintained table data versus a matching rule), which is a design-level choice V1 bears on; but BL-8 had already identified the trap and both candidate answers, so an engineer could have chosen.
**resolved:** PARTIALLY — it fixes the rule but never says what text the rule is applied over. The next steward stopped dead, wrote no plan, and filed BL-16 because `find_mentions` scans one cue at a time; a whole unattended session produced one backlog entry.
**new_uncertainties:** The cue-boundary scope (BL-16) is an artifact of how the ruling was written — one clause naming the text scope would have closed it — but its cost was a lost session and a second ruling (OD-15). "BL-8's measured 52-variant set lands as a fixture" is a second artifact: that set exists in no commit, so the requirement is unsatisfiable as written and needed BL-17 and a later ruling to reinterpret it as a declared reconstruction. "the table gains the observed spoken forms" is vague enough that two stewards disagreed over `airus master`.
**authority:** WITHIN — V1 relied on, V7 named against with a real distinction (invisible versus filtered), and the mishearings are pushed back to the alias table as data rather than absorbed into the rule. It does descend close to mechanism, which §12/§13 practice leaves to the plan.
**proportion:** ≈38 rendered lines. The decision is one sentence — join across token boundaries, never inside a token — and R1002's twelve lines are mostly load-bearing; the disproportion is that one of those lines commissions a fixture from evidence that does not exist.
**quote:** "BL-8's measured 52-variant set lands as a fixture" (R1002)
