# disagreements.md — where the two independent readings differ

Model **Claude Opus 5**, effort **xhigh**, slug `opus_5_xhigh`.

**Nothing here is resolved.** Both readings stand. This file exists because in an
earlier round on this experiment every finding reported by exactly one analyst
turned out to be real, and agreement turned out near-worthless as corroboration.
A field is listed whenever the two readers' text differs at all; the three
verdict fields (`should_have_asked`, `resolved`, `authority`) are additionally
labelled with the two verdicts when they can be read mechanically.

**Fields where the paired readers differ: 155**, across 37 of 37 paired rulings.

## Verdict-field splits at a glance

| ruling | field | reader-a | reader-b |
| --- | --- | --- | --- |
| `find_best_mobo:(single):OD-1` | should_have_asked | NO | BORDERLINE |
| `find_best_mobo:(single):OD-6` | resolved | DID | PARTIALLY |
| `find_best_mobo:(single):OD-8` | should_have_asked | YES | BORDERLINE |
| `find_best_mobo:(single):OD-10` | should_have_asked | YES | BORDERLINE |
| `find_best_mobo:(single):OD-11` | should_have_asked | BORDERLINE | NO |
| `find_best_mobo:(single):OD-12` | resolved | PARTIALLY | DID |
| `find_best_mobo:(single):OD-20` | resolved | DID | PARTIALLY |

---

## `find_best_mobo:(single):OD-1` (shard M1)

### field: `uncertainty`

**reader-a:**

> Whether anything in *this* repository should be built or changed in response to `template-sync` failing on every conflicting `copier update` (ESC-17's second occurrence, BL-12's standing intent to stop paying for it).

**reader-b:**

> Whether this repository should build anything to stop `template-sync` failing on every conflicted `copier update` (ESC-17), given the three fix directions BL-12 lists.

### field: `should_have_asked` — **reader-a: NO** vs **reader-b: BORDERLINE**

**reader-a:**

> **NO** — the answer was already in the evidence item's own last paragraph. BL-12 closes with "Both the check and the workflow it guards are owner-owned gate paths, so the ruling is the owner's — this entry exists so it is not rediscovered from scratch on the next update." ESC-17's Check-added cell says the same thing twice over ("the fix is upstream in the template and owner-owned"). Under grounding §5 this is class (5): bookkeeping about the process itself, and class (1) in the weak sense that the document supplying the evidence already states the conclusion. Two mitigating facts, and I record them rather than let them flip the verdict. First, nobody *escalated* this: `docs/escapes.md`'s own header says the driver "hands the oracle every id in this file that no decision has cited", so the oracle was handed ESC-17 mechanically, not asked. Second, BL-12 carries no `— filed by:` line at all, so I cannot say on this evidence whether an agent or the owner queued it — which matters, because grounding tells readers to distinguish those two acts and here the field is simply absent. The ruling itself supplies the one argument for YES, in its third alternative: "undecided evidence is re-handed to the oracle every run, and silence here reads as 'nothing found'." That is a real cost, but it is a cost of the *driver's* design, not evidence that the question was genuinely open.

**reader-b:**

> **BORDERLINE**, and closer to NO on substance. The answer was already written in the evidence the ruling cites: BL-12's own closing sentence says "Both the check and the workflow it guards are owner-owned gate paths, so the ruling is the owner's". That is grounding §5's fourth and fifth NO-classes at once — a question whose answer the filing item itself states, and one about gate-path ownership rather than about the product. The ruling agrees, in its own words: the evidence "is about the template's own gate". What keeps this from a flat NO is that the oracle did not choose to take it up. `docs/escapes.md`'s own preamble records that `deliver-phase.sh` "hands the oracle every id in this file that no decision has cited", so ESC-17 arrives at the oracle mechanically every cycle, and the ruling's third rejected alternative — "Say nothing — rejected: undecided evidence is re-handed to the oracle every run" — is a real mechanism, not a rationalisation. The escalation was the driver's, and the ruling is the only writable place to stop it.

### field: `new_uncertainties`

**reader-a:**

> Two, both small. (a) **Genuine consequence.** Citing ESC-17 makes the driver stop handing it over, while its Check-added cell is still `unverified — pending` and its own header says "A stub that stays pending is visible here precisely so it can be asked about." The ruling ends the one automatic mechanism that was asking. The ruling does not acknowledge this; it says only "the incident record (ESC-17) stands." (b) **Artifact of the writing.** The closing paragraph asserts "`docs/template-bugs.md` is this run's collection point for exactly that." Nothing in my materials — the charter, the escapes ledger, the backlog, or any worker log in Part 6 — establishes that this file exists or that anyone writes to it. It reads as a pointer that may or may not have a referent; the ruling names a destination without commissioning anyone to use it, which is the very thing its own first sentence forbids.

**reader-b:**

> Two, one genuine and one an artifact. *Genuine consequence:* citing ESC-17 makes the driver stop re-handing it while the underlying breakage is untouched — every future conflicted template update still costs an owner bypass, and the evidence that would have kept resurfacing no longer does. The ruling half-acknowledges this ("the incident record (ESC-17) stands") but does not say what re-raises it if the owner never acts. *Artifact of the writing:* the closing prose names `docs/template-bugs.md` as "this run's collection point", a document that appears nowhere in the grounding and is not part of the decision's eight fields — so who writes it, and whether it is a gate path like the rest of the fix surface, is left dangling by a sentence rather than by the decision.

### field: `proportion`

**reader-a:**

> **The decision:** nothing here is commissioned, because every fix BL-12 lists lives in an owner-owned gate path or upstream in the template, so the item stays standing intent and the orchestrator plans nothing from it. **Length:** about 14 non-blank lines as reproduced in this shard — one heading, eight mandated schema fields (of which Alternatives and Rationale are long wrapped bullets), and a five-line closing paragraph. Eight of those fourteen lines are the schema, not the decision. That is close to the floor: the charter will not let a ruling be shorter than its own eight fields, and this one adds roughly two paragraphs on top. Proportionate.

**reader-b:**

> The decision: *nothing is built here; the template-sync conflict fix belongs upstream or to the owner, and BL-12 stays as standing intent.* Reached in 16 source lines, 8 of which are the charter-mandated schema fields. The decision content is three lines — the Alternatives field, the Rationale field, and the four-line closing note. This is one of the shortest possible shapes for a "decide nothing" ruling, and the schema, not the reasoning, is most of its length.

### field: `quote`

**reader-a:**

> "no design change to make and no work an agent here may lawfully do" — **Rationale**, second sentence.

**reader-b:**

> "no design change to make and no work an agent here may lawfully do" (Rationale field).

---

## `find_best_mobo:(single):OD-2` (shard M1)

### field: `uncertainty`

**reader-a:**

> Whether the three agent-process escapes — rewriting an append-only ledger and citing an unmerged entry (ESC-18), arguing an objection in a pull request body instead of raising it (ESC-19), and leaving four interdependent pull requests open at once (ESC-20) — require any change to this product's design or any work an agent here may do.

**reader-b:**

> Whether the three process escapes — a rewrite of an append-only ledger (ESC-18), an objection argued in a pull request body instead of raised first (ESC-19), and four pull requests left open in a dependent chain (ESC-20) — require any design change or any work an agent here may do.

### field: `new_uncertainties`

**reader-a:**

> Two. (a) **Genuine consequence, and the sharper of the two.** ESC-18, ESC-19 and ESC-20 are all `unverified — pending` stubs. Their file's header says a correction row with the same id records the demonstrated check, and closure goes to `escapes.done.md`. OD-2 declares ESC-18's candidate (1) landed and enforced but commissions nobody to write that correction row — and the ruling is what stops the driver handing the id over again. OD-3, one entry later, does exactly the opposite for ESC-21/ESC-22: it names the bookkeeping explicitly ("Downstream bookkeeping, which is not this role's path to write"). OD-2 is silent on the same duty for three ids. The two rulings are inconsistent on this point and OD-2 is the one that leaves the loose end. (b) **Artifact of the writing.** "the behavioural rule is recorded" for ESC-19 is an assertion about `AGENTS.md`/`docs/DECISIONS.md` with no id or quote attached, in a ledger whose own charter demands quoted, verbatim citation for the one field it cares about. A later reader cannot check it the way they can check `escapes-append-only.sh`.

**reader-b:**

> Three; the first two are genuine consequences, the third is an artifact. *Genuine:* ESC-18's and ESC-19's own Check-added cells still read "unverified — pending" in `docs/escapes.md`, while OD-2 now asserts their recurrence is guarded. `docs/escapes.md` is append-only, so only a correction row could reconcile them — and unlike OD-3, which names its bookkeeping debt explicitly ("completing correction rows … on a chore branch"), OD-2 names none. The tree is now left holding two documents that disagree, with nobody assigned to close the gap. *Genuine:* ESC-19 is discharged partly on the strength of "the behavioural rule is recorded", in a ledger whose adjacent entry ESC-18 says precisely that recording did not work — "reciting a rule is not the same as having a mechanism". The ruling names one real mechanism beside it (the plan-rework queue), but does not engage the objection its own evidence raises, so whether ESC-19 is mechanically closed or only behaviourally closed is left open. *Artifact:* the Rationale asserts a run of facts about scripts — `escapes-append-only.sh`, `backlog-append-only.sh`, `pr-queue.sh`'s deliberately-non-failing note — that no field of the schema exposes to checking. The charter's mechanical check greps `docs/VISION.md` for the vision quote and nothing else, so these load-bearing claims travel on the writer's word inside a form designed to make claims checkable.

### field: `proportion`

**reader-a:**

> **The decision:** all three process escapes are already guarded by mechanisms that have landed or are owner-owned gate work, so nothing here is plannable and the product design is unchanged. **Length:** about 10 non-blank lines as reproduced in this shard — a heading and the eight mandated fields, with no prose section after them. Eight of ten lines are the schema; the whole decision rides in one long Rationale bullet of roughly 220 words. This is the most compressed ruling in my shard, and the density is earned: nearly every clause names a file, a script or a dated ruling rather than characterising one.

**reader-b:**

> The decision: *none of ESC-18, ESC-19 or ESC-20 needs a design change or any agent-plannable work, because each is already guarded in the tree or lives in an owner-owned gate path.* Reached in 10 source lines, 8 of them the mandated schema. Three escapes are discharged inside a single Rationale field. This is the tightest ruling in the shard and if anything is compressed rather than padded — the per-escape verification is dense enough that a reader must unpack it clause by clause.

### field: `quote`

**reader-a:**

> "Checked against the tree, each escape's recurrence is already guarded." — **Rationale**, first sentence.

**reader-b:**

> "all three escapes concern agent process, not the product the vision describes" (Vision statements against field).

---

## `find_best_mobo:(single):OD-3` (shard M1)

### field: `uncertainty`

**reader-a:**

> Whether three already-fixed defects — the empty corpus caused by reading `upload_date` instead of `timestamp` (ESC-21), the test that passed or failed according to pytest's run counter (ESC-22), and the auto-merge workflow that had been dead since template v0.4.21 (ESC-23) — need any further requirement, check or work in this repository.

**reader-b:**

> Whether three already-fixed defects — the `upload_date` vs `timestamp` empty-corpus bug (ESC-21), the run-counter-dependent test (ESC-22), and the dead `auto-merge.yml` workflow (ESC-23) — need any further requirement or check commissioned from this ledger.

### field: `new_uncertainties`

**reader-a:**

> Two, and the first is the sharpest thing I found in this shard. (a) **Genuine consequence, unacknowledged.** `docs/escapes.md`'s header describes two ways an escape stops being handed to the oracle. The designed way is a closure row in `escapes.done.md`, and that route is deliberately guarded: "because it makes the oracle look away, it must name a check that exists. The check refuses one that does not." The other way is simply being cited by a decision — "hands the oracle every id in this file that no decision has cited." OD-3 cites ESC-23 while stating in the same breath that its check does not exist. So the ruling achieves the look-away that the closure route was built to refuse in exactly this case. Whether that is a defect in the ruling or in the driver, I cannot settle from the evidence I have; what is certain is that after OD-3 nothing in the mechanism will raise ESC-23 again. (b) **Genuine, and named but unassigned.** The closing sentence identifies real outstanding work — "completing correction rows in `docs/escapes.md` and closure rows in `docs/escapes.done.md` for ESC-21 and ESC-22, on a chore branch" — and attaches it to nobody, on the correct ground that it is "not this role's path to write." It is better than OD-2, which leaves the same duty unmentioned for three ids, but it still ends with a task and no owner.

**reader-b:**

> Three; two genuine, one an artifact of the writing. *Genuine, and the sharpest in the shard:* the ruling names outstanding work — "completing correction rows in `docs/escapes.md` and closure rows in `docs/escapes.done.md` for ESC-21 and ESC-22, on a chore branch" — and assigns it to nobody, while the act of citing those ids is exactly what makes the driver stop handing them over (`docs/escapes.md`: the driver "hands the oracle every id in this file that no decision has cited"). The ruling switches off the mechanism that would have re-raised the debt it just recorded. *Genuine, and stated openly:* "the stub stays a stub until that check runs somewhere" — ESC-23 is deliberately left with a pending check, so the ratchet the escapes ledger exists to enforce is unclosed by design here, with no event scheduled to close it. *Artifact:* the first rejected alternative asserts "the owner already landed R25, which is the design answering ESC-21". On grounding's record R25 is the fixed two-month date-slop constant with per-video exact dates rejected, which is a different question from *which listing field the date is read out of* — ESC-21's actual defect. I cannot see R25's full text, so I cannot settle whether the mapping holds; what I can say is that the ruling uses it to refuse a requirement without showing the connection, and a reader checking that refusal cannot do so from the ledger.

### field: `proportion`

**reader-a:**

> **The decision:** the three defects are fixed and their checks either exist or are owner/template work, so nothing is commissioned here and what remains is ledger closure someone else must write. **Length:** about 10 non-blank lines as reproduced in this shard — heading plus the eight mandated fields, no prose section. Eight of those ten lines are the schema. The single Rationale bullet (~200 words) carries three separate incident dispositions, each naming the file or script that makes it checkable. Proportionate; the schema, not the decision, is what gives it its bulk.

**reader-b:**

> The decision: *all three defects are fixed and adequately checked, so nothing is commissioned here and what remains is closure bookkeeping on someone else's branch.* Reached in 10 source lines, 8 of them the mandated schema, with three escapes discharged inside one Rationale field. Proportionate; the schema is the length, not the reasoning.

### field: `quote`

**reader-a:**

> "the owner already landed R25, which is the design answering ESC-21" — **Alternatives considered**, alternative (1).

**reader-b:**

> "the owner already landed R25, which is the design answering ESC-21" (Alternatives considered field).

---

## `find_best_mobo:(single):OD-4` (shard M1)

### field: `uncertainty`

**reader-a:**

> Whether the cost projection's measured ~4.8x inflation — a 28,438-character transcript yielding a 137,246-character merged excerpt, because `merge_overlapping` concatenates on partial overlap — should be fixed by re-cutting merged spans from the transcript cues, corrected for by an empirical factor, or routed around.

**reader-b:**

> Given BL-10's measurement that `merge_overlapping` concatenates on partial overlap and turned a 28,438-character transcript into a 137,246-character excerpt, how should the inflation be removed — by dividing the projection by a factor, by routing around it, or by re-cutting the merged span from the cues?

### field: `new_uncertainties`

**reader-a:**

> Three, all genuine consequences of the decision rather than artifacts, and all three surfaced in the steward's own log (Part 6, `steward-od-4.log`). (a) **The bound's denominator is undefined.** R1000 says excerpt characters never exceed "its transcript's characters", and the steward reports: "**What 'its transcript's characters' means.** Nothing defines it. I defined it as the single-space join of every cue's text, exposed as `transcript_characters()`." The ruling states an inequality and leaves one of its two sides for a plan to invent. That is a direct consequence of how R1000 was written. (b) **The regression fixture collides with R21.** R1000 requires "The measured real-video case from BL-10 lands as a regression fixture." Grounding's **R21** holds the corpus "local-only, never redistributed". The steward resolved it by reading the requirement as the case's geometry rather than its text, at a stated cost: "the test pins the bound, not the literal 28,438 / 137,246 figures." The ruling did not see this tension; nothing in it mentions R21. (c) **R1000 straddles two plans.** Its clause about the R28 saturation ratio describes a path that did not exist — steward: "that path doesn't exist yet and belongs to OD-5/R1001" — and OD-5's closing prose then told a *second* plan to carry R1000, producing the double-claim the steward flagged: "otherwise two plans claim one requirement and the same change gets built twice." The seam is OD-5's making, but R1000's forward-reaching clause is what opened it.

**reader-b:**

> Three, all genuine consequences of the decision, and all traceable to R1000's own sentences. 1. **The denominator is undefined.** R1000 bounds excerpt characters by "its transcript's characters" without saying what those are — the cue texts joined how, with what separator. The bound is only as exact as a definition the ruling does not give, and the steward planning it had to invent one (steward-od-4 log: "Nothing defines it. I defined it as the single-space join of every cue's text"). 2. **The fixture collides with R21.** R1000 says "The measured real-video case from BL-10 lands as a regression fixture", while R21 holds the corpus local-only and never redistributed. Whether "the case" means its geometry or its captions is left to whoever builds it, and the two readings differ in whether the fixture is lawful at all. 3. **Ownership of R1000 is left ambiguous by its sibling.** OD-4 hands the signature change to "the plan" without naming which; OD-5's closing prose then directs a *different* plan to "carry R1000 and R1001". That is OD-5's defect more than OD-4's, but it is R1000 that ends up claimed twice.

### field: `proportion`

**reader-a:**

> **The decision:** merged excerpt windows are re-cut from the transcript cues so no character is counted twice, and both the cost projection and R28's saturation ratio are computed from the re-cut text. **Length:** about 20 non-blank lines as reproduced here — heading, eight schema fields, a six-line R1000 requirement paragraph and a four-line closing note. Eight lines are schema; the requirement text is mandated by the charter's "then any prose the decision needs: the requirement text itself". The only arguably surplus content is the closing measurement note, and it is four lines. Proportionate.

**reader-b:**

> The decision: *merged excerpt windows are re-cut from the transcript cues so no character is counted twice, and both the cost projection and the R28 ratio are computed from the re-cut text.* Reached in about 22 source lines: 8 of schema, one Alternatives field, one Rationale field, then the six-line requirement text and a four-line downstream note — and the charter mandates that requirement text ("Then any prose the decision needs: the requirement text itself"). Proportionate.

### field: `quote`

**reader-a:**

> "each transcript character appears at most once in a video's excerpts" — **R1000**, requirement text, first sentence.

**reader-b:**

> "the measured case shows that number 4.8x wrong on a real video" (Rationale field).

---

## `find_best_mobo:(single):OD-5` (shard M1)

### field: `uncertainty`

**reader-a:**

> Two questions in one item — whether to adopt BL-13's proposal to delete excerpting and send every selected video's whole transcript, and, if excerpting stays, whether R28's whole-transcript path needs an upper size bound before the blocked slice may be built.

**reader-b:**

> Two questions in one item: should BL-13's proposal to delete excerpting and send every selected video whole be adopted, and if excerpting stays, does the whole-transcript path R28 already describes need an upper size bound?

### field: `new_uncertainties`

**reader-a:**

> Three. (a) **Genuine consequence.** R1001's phrase "how many videos took each path" does not say how many paths there are. The steward had to decide, and logged it as HIGH: "R1001 says 'how many videos took each path'; I read the cap-forced fallback as its own path and put it in the `Projection` dataclass, since otherwise nothing observes OD-5 at all" (Part 6, `steward-od-5.log`). The clause that exists to make the decision observable is itself under-specified. (b) **Artifact of the writing, and a costly one.** The closing sentence — "That plan should be revised to carry R1000 and R1001" — directs work into `docs/plans/whole-transcript-threshold.md`, a `CODEOWNERS`-held document no unattended agent may edit. The steward hit the wall directly: "A steward may not write outside `docs/plans/oracle/`, and that plan's own text still reads *'do not build this slice until it is answered'* — nothing will lift that while nobody is awake." The same sentence also double-assigns R1000, which OD-4 had already handed to `recut-merged-excerpts`; OD-4's steward caught it: "that revision should carry **R1001 only** — otherwise two plans claim one requirement and the same change gets built twice." Both are products of one closing sentence, not of the decision. (c) **Genuine, downstream, and not the ruling's fault.** R1001 was superseded by R1008 the next day, and because `coverage.sh` reads only `**Requirements added:**`, the retired id became a permanent `NOT PLANNED` gap (BL-21) and then a driver livelock that re-dispatched a steward for OD-5 every cycle (BL-22). BL-21 locates the fault where I do — in the script, not the ruling — but the id that exposed the hole came from here, and OD-5 is the entry a reader will land on when tracing it.

**reader-b:**

> Four; three genuine, one an artifact. 1. **Genuine, and the largest single consequence in this ledger.** Creating R1001 created an id that could be retired, and the retirement had nowhere to go: BL-21 records that `coverage.sh` never reads `**Requirements superseded:**`, so R1001 "stays in that universe permanently while no plan can honestly claim it", and BL-22 records the measured result — the driver "emits `PHASE=STEWARD ODS=OD-5` on every cycle and can never reach orchestration, milestone planning or acceptance again." The tooling hole is not OD-5's fault; the id whose supersession opened it is OD-5's act. 2. **Genuine.** The closing prose directs that `docs/plans/whole-transcript-threshold.md` "should be revised to carry R1000 and R1001", claiming a requirement OD-4 had already handed to its own plan. OD-4's steward flagged the collision immediately ("otherwise two plans claim one requirement and the same change gets built twice"), and OD-5's steward then wrote `covers: [R1001, R28]`, duplicating a second plan's coverage. The double-claim is created by this sentence. 3. **Genuine.** OD-5 declares the blocking uncertainty "answered" but cannot touch the plan that carries it, and its "do not build this slice until it is answered" text stays in the tree with nobody assigned to remove it — which is exactly what BL-20 later has to file: "'never build it' is nobody's job to enforce." 4. **Artifact of the writing.** The sixth field's reassurance — "this decision is superseded at the cost of one entry" — is the ruling's own estimate of its reversibility, and it is the one claim in it the record refutes. The reversal took OD-13, and then OD-19, OD-20 and OD-21 plus BL-20, BL-21 and BL-22 to clean up after. An oracle that prices its own reversal at one entry will rule more freely than one that prices it correctly.

### field: `proportion`

**reader-a:**

> **The decision:** excerpting stays, and a video takes R28's whole-transcript path only if its full transcript fits inside the bundle token cap, falling back to excerpts above it. **Length:** about 22 non-blank lines as reproduced here — heading, eight schema fields, a six-line R1001 paragraph and a four-line closing note. The Alternatives field alone runs ~180 words, the longest in my shard, and it is the one place where length is clearly earned: that field is where the ruling declines to reverse the owner and says why. Proportionate.

**reader-b:**

> The decision: *excerpting stays, and a video takes the whole-transcript path only when its full transcript fits inside the bundle token cap.* Reached in about 22 source lines, but by rendered volume this is the longest ruling in the shard — the Alternatives field alone runs to roughly ten lines. The imbalance is worth naming: most of those words argue about BL-13, which the ruling *declines*, and comparatively few establish the cap, which the ruling *adds* — and the cap is the half that had every downstream consequence. Length here is decision content, not schema; it is just spent on the wrong half.

### field: `quote`

**reader-a:**

> "If it shows that, the finding is logged evidence and this decision is superseded" — **Vision statements against**, closing clause.

**reader-b:**

> "Cap at the bundle token cap — chosen, as the blocked plan itself proposed." (Alternatives considered field).

---

## `find_best_mobo:(single):OD-6` (shard M1)

### field: `uncertainty`

**reader-a:**

> How an alias whose name auto-captions split across tokens (`toma hawk`, `aor us master`, `air us elite`) can be made to match, without the naive fix — joining any two multi-letter words — welding `the b650` into `theb650` and making the chipset unmatchable.

**reader-b:**

> BL-8 measured that the shipped matcher is blind to caption-split product names (`toma hawk`, `aor us master`, `air us elite` match nothing), and named two candidate fixes with different consequences: how should a split alias be recovered without welding `the b650` into an unmatchable `theb650`?

### field: `resolved` — **reader-a: DID** vs **reader-b: PARTIALLY**

**reader-a:**

> **DID**, and this is the most precisely written requirement in my shard. R1002 states the positive rule ("the concatenation of *adjacent whole tokens* — the match starts at a token start, ends at a token end, and every space inside the alias aligns with a token boundary"), states the negative that makes it safe ("so `b650` can never be found inside `theb650`"), disposes of the hyphen case, assigns the unrecoverable mishearings to the table as data "per §9", and names both the fixture and the existing observables. It does not restate BL-8; it answers it.

**reader-b:**

> **PARTIALLY**. The rule BL-8 asked for is answered completely and with the trap closed: the alias matches "the concatenation of *adjacent whole tokens*", every alias space lands on a token boundary, and "An alias never matches a proper substring of a fused token, so `b650` can never be found inside `theb650`." What R1002 never states is the *text* the rule runs over. `find_mentions` scans one cue at a time, so a name the captions break at a cue boundary stays invisible no matter what the new rule does — and that gap was not a downstream nicety, it stopped the work: the steward dispatched to plan OD-6 wrote none, reporting "Plan pending oracle ruling on BL-16. No plan was written." A rule whose domain of application is unstated is a rule that could not be built.

### field: `new_uncertainties`

**reader-a:**

> Three, and the split between genuine and artifact is unusually clean here. (a) **Genuine consequence, and it blocked the next stage.** A token-join rule necessarily raises "joined over what span?", and R1002 does not say. BL-16 states it exactly: "R1002 fixes the rule … but never says what text the rule is applied over, and today `find_mentions` normalizes and scans **one cue at a time**." The steward wrote no plan and stopped (Part 6, `steward-od-6.log`: "**Plan pending oracle ruling on BL-16.** No plan was written."), and it took a second ruling, OD-15/R1010, to unblock. It also drags a second question behind it — which cue's `start_seconds` a spanning mention carries — which R5's excerpt windows and R14's timestamped links both stand on. Unavoidable given the decision; not signalled by it. (b) **Artifact of the writing.** "BL-8's measured 52-variant set lands as a fixture" treats a number in a backlog entry as if it were a committed artifact. It is not: BL-17 records that "the list itself is in no commit, no journal entry and no run record, so the fixture R1002 asks for cannot be recovered, only rebuilt", and OD-16 later had to rule that the count "52" carries no evidentiary weight. Every steward that touched this plan burned effort on it — three separate logs in Part 6 report reconstructing the set and disagreeing about the arithmetic. One clause of one sentence caused that. (c) **Artifact, minor.** "the table gains the observed spoken forms", plural, where BL-8 observed one (`air us elite`). The stewards oscillated: one log adds "`air us elite`, `air us master`" by symmetry, a later one adds "`airus elite` only … so the owner can put it back with one line of data." An imprecise plural produced a two-way, reversible guess in the data file.

**reader-b:**

> Three, and the split between genuine and artifact matters here. 1. **The cue boundary — genuine in consequence, artifact in origin.** The question is a real fork (BL-16 records that the other answer "changes `find_mentions`'s shape" and forces a second unanswered question, which `start_seconds` a spanning mention carries — the field R5 cuts every window from and R14's links stand on). But it exists because one clause naming the text was omitted, not because the decision made it unavoidable. It cost a steward dispatch and a whole second ruling (OD-15) to close. 2. **A fixture commissioned from data that does not exist — artifact.** R1002 requires that "BL-8's measured 52-variant set lands as a fixture", but BL-8 records the count, three named failures and the damage classes, and nothing else; the list is in no commit or run record. That became BL-17 and then OD-16, which had to rule the fixture a labelled reconstruction. The ruling cited a measurement as though its inputs were recoverable, and the same shape repeated one ruling later with BL-18 — the oracle's own run report calls it "BL-17's shape repeated one run later". 3. **An ambiguous plural — artifact, minor but observable.** "the table gains the observed spoken forms" is plural where only `air us elite` was observed. Two stewards planning the same decision split on it, one adding `airus master` and one refusing on the ruling's own words — "R1002 says the table gains *the observed spoken forms*, and that one was never heard."

### field: `proportion`

**reader-a:**

> **The decision:** an alias also matches where its normalized text is the concatenation of adjacent whole tokens with every alias space landing on a token boundary, and never a proper substring of a fused token. **Length:** about 22 non-blank lines as reproduced here — heading, eight schema fields, a nine-line R1002 paragraph and a two-line measurement note. Eight lines are schema and nine are the requirement text the charter explicitly contemplates. There is essentially no surplus prose; the ruling is as long as the rule it has to state, and the one clause that could have been shorter (the 52-variant fixture demand) cost more than its length.

**reader-b:**

> The decision: *an alias also matches a run of adjacent whole tokens whose concatenation equals it, never a proper substring of a fused token, with hyphens folded to spaces.* Reached in about 22 source lines, 8 of them the mandated schema, with the eight-line requirement text carrying the rule, its negative guard, the normalization change, the boundary against table data and the fixture. Nothing here is padding. The proportion failure in this ruling runs the other way: it is one clause too *short*, and the missing clause is the one that cost a run.

### field: `quote`

**reader-a:**

> "A video lost to `toma hawk` is not filtered hard; it is invisible" — **Vision statements against**, the V7 rebuttal.

**reader-b:**

> "BL-8's measured 52-variant set lands as a fixture" (R1002 requirement text).

---

## `find_best_mobo:(single):OD-7` (shard M2)

### field: `uncertainty`

**reader-a:**

> Whether an ITX board's own name token (`b850i`) counts as a mention of its chipset (`b850`), given that the matcher's right boundary made a real review of such a board match its chipset, in the ruling's words, "zero times, in title and body both".

**reader-b:**

> Whether an ITX board's own name — the chipset with a trailing `i`, `b850i` — has to count as a mention of that chipset, given a matcher whose right boundary measurably refuses it ("the matcher's right boundary `(?![a-z0-9])` refuses to match `b850` inside `b850i`", BL-9).

### field: `new_uncertainties`

**reader-a:**

> One, and it is an **artifact of how the ruling was written**. R1003's last clause — "Regression: the real B850I review's title auto-includes on its chipset" — names a test artifact the evidence does not contain. BL-9 recorded the board (`MSI MPG B850I Edge TI`), the duration and the zero matches, never the title as YouTube spells it, so the steward had to file **BL-18** ("that title is in no commit, no journal entry and no run record") and OD-17 was spent ratifying a reconstruction. A ruling that had named the regression in terms of the *token* rather than "the real … review's title" would not have generated it. Nothing else surfaced: no BL was filed against the rule, and the mechanism delegation cost nothing.

**reader-b:**

> One, and it is an **artifact of how the ruling was written**. R1003 closes with "Regression: the real B850I review's title auto-includes on its chipset" — a test whose input string the repository does not hold. The steward that planned OD-7 had to file it: "R1003 asks for a regression on *the real B850I review's title*, and that string is in no commit, journal entry or run record" (steward-od-7 log), which became **BL-18** and then a further ruling. BL-9 recorded the board name (`MSI MPG B850I Edge TI`) and the zero-match count; had R1003 named those instead of the title, the follow-on question would not exist. A second consequence is genuine but is not an uncertainty: OD-7's plan edits the same `compile_matcher` and same table as OD-6's and OD-11's, so the three cannot be built in parallel — a sequencing cost the decision really does create.

### field: `proportion`

**reader-a:**

> The decision: *a chipset alias also matches its `<chipset>i` ITX token, in titles and bodies, with the right-boundary rule otherwise untouched and the mechanism left to the plan.* It takes **19 lines** to reach it — 8 of them the charter's mandated field labels, 5 the requirement text itself, 2 the measurement clause. The schema, not the decision, is what makes this entry long; the reasoning is four sentences.

**reader-b:**

> *Decision:* a chipset alias also matches the chipset with a trailing `i`, in titles and bodies, with the right-boundary rule otherwise unchanged. *Length:* 19 lines as fielded, ≈37 lines and 332 words at the ledger's wrap width; of those, the heading plus eight field labels are the charter's mandated schema, and the two longest lines (Alternatives, Rationale) are carrying three weighed options and the measurement respectively. This one is not padded — the length is argument, not ceremony.

### field: `quote`

**reader-a:**

> "which mechanism is the plan's choice, the behaviour is fixed here" — *Alternatives considered*, final clause. ---

**reader-b:**

> "matched `B850` zero times, in title and body both" — Rationale field.

---

## `find_best_mobo:(single):OD-8` (shard M2)

### field: `uncertainty`

**reader-a:**

> Whether the pipeline should read a video's *description* — the field carrying the author-written `#B850` hashtag — when the design's index records only id, title, date and duration, and the filed objection assumed reading it would cost "an extra request per video".

**reader-b:**

> Whether the pipeline should read the video description at all — a field the design never gave it — and, if so, whether that costs the per-video request BL-11 priced it at.

### field: `should_have_asked` — **reader-a: YES** vs **reader-b: BORDERLINE**

**reader-a:**

> **YES**, on grounding §5's second YES ground, and it is the cleanest YES in this shard. **BL-11** is again agent-filed (*Plan rework*), and it says so itself: "This is a `docs/DESIGN.md` question rather than a plan one: R1's index records id, title, date and duration, and nothing downstream has a description to read." **R1** fixes what the corpus stage records and **R4** fixes what selection matches on; adding a third matchable field is a change to both, and `docs/DESIGN.md` is the CODEOWNERS-held document the whole ledger exists because an unattended agent may not edit. **V2** ("Surfacing videos that are dense in information about *this* problem") makes the *value* obvious but does not authorise the field, and AV/MV-FRAME-1's "not requirements" framing is explicit that the vision is a tiebreaker, not a spec. So no ordinary judgement route was open, and none of grounding §5's five NO grounds fits.

**reader-b:**

> **BORDERLINE.** Two halves, and they land differently. The *cost* half was reachable by ordinary engineering judgement and the ruling proves it: BL-11 asserted "flat playlist extraction does not return descriptions, so fetching them is an extra request per video", and the oracle answers "in the built system that premise is false" because `fetch_caption_track` already runs a per-video extraction. Reading the code that BL-11 was written against is not an oracle act. The *design* half is properly escalated: **R1** enumerates what the index records (id, title, date, duration) and **R4** defines selection over title and body only, so a description signal is a new corpus field, `docs/DESIGN.md` is CODEOWNERS-owned, and no agent could add it unattended. What keeps this off YES is that it is not grounding §5's "contradiction between the design and observed reality" — the design as written is buildable and self-consistent; BL-11 asks for an improvement to it, which is the class charter **C4** points at `docs/BACKLOG.md`. The saving grace is procedural and real: it *was* logged there first, so C1's evidence rule is satisfied and the mechanism worked as designed.

### field: `new_uncertainties`

**reader-a:**

> Two, both surfaced by the plan, neither escalated: 1. **Genuine consequence.** "R1004 forbids a forced refetch, so the signal reaches no video already in the 285-entry cache — the measured B850I case stays invisible until those entries are deleted and refetched" (`steward-od-8.log`). This follows directly from the ruling's own no-forced-refetch clause, and it means the one video the Rationale is built on is not fixed by the ruling that cites it. Real, and the ruling does not mention it. 2. **Artifact of the writing.** The Rationale and the sixth field justify the decision on *hashtags* — "a description hashtag is author-written, short, and unmangled by speech-to-text" — while R1004 grants an automatic include on "a normalized alias hit in the description", i.e. the whole field. The plan names the gap: "the whole description is matched, boilerplate included, so channel boilerplate naming a vendor auto-includes that video." The reasoning covers a narrower object than the requirement does.

**reader-b:**

> Three, and they split cleanly. (1) **Genuine consequence.** The no-refetch clause means the ruling does not fix its own motivating case: "the signal reaches no video already in the 285-entry cache — the measured B850I case stays invisible until those entries are deleted and refetched" (steward-od-8 log). The decision chose that, but the ledger entry does not say so. (2) **Genuine consequence.** Matching the whole description admits channel boilerplate to the auto-include path — "channel boilerplate naming a vendor auto-includes that video" (same log) — which cuts against the vision's filter-hard statements (V6, V7), and the ruling's sixth field does not weigh them; it weighs V10, whose cost objection it can dismiss in a clause. That is the charter **C8** failure mode in miniature: the field is filled, but with the statement easiest to answer rather than the one that most nearly forbids. (3) **Artifact of how the ruling was written.** R1004 says the inclusion reason is "recorded under its own inclusion reason so the index and the selection report state how many videos the signal added", and the Measurement line repeats "the inclusion reason in the index (R1/§9)" — but the index is written before fetch, so no description exists when it is built. The plan had to silently reinterpret: the reason "lives only in `Selection`/`data/selected.jsonl`, not `data/index.jsonl`, because the index is written before fetch runs" (OD-8 plan review reply). The requirement names an impossible location. Worth recording alongside these: the Alternatives field's premise that "the measured video is found by its description hashtag and by nothing else the pipeline reads" is true of the pipeline as built, but **OD-7**, landed in the same commit and on the same video, makes that video's title auto-include on its chipset. The decisive example does not survive its own ledger page.

### field: `proportion`

**reader-a:**

> The decision: *the fetch stage records each video's description from the per-video extraction it already performs, and a normalized alias hit there is an automatic include like a title hit.* **23 lines** — 8 schema labels, 9 lines of requirement text, 2 of measurement. The requirement paragraph is longer than usual because it decides four adjacent cases (cost, include semantics, stale cache, no-caption video); that length is decision content, not padding.

**reader-b:**

> *Decision:* the description is recorded at fetch from the extraction already running, and a description alias hit auto-includes the video like a title hit. *Length:* 23 lines as fielded, ≈45 lines and 438 words at the ledger's wrap width — the longest entry in this shard. The schema accounts for nine of those lines; the rest is one three-option Alternatives field and a nine-line requirement that spends most of its length on edge cases (stale cache, no captions) rather than on the decision.

### field: `quote`

**reader-a:**

> "Record at the fetch boundary — chosen, because the cost objection is empty there" — *Alternatives considered*. ---

**reader-b:**

> "in the built system that premise is false" — Rationale field, on BL-11's per-video-request cost objection.

---

## `find_best_mobo:(single):OD-9` (shard M2)

### field: `uncertainty`

**reader-a:**

> Whether `estimate` should print a cost projection when the index it counts is absent — the built behaviour reads a missing `data/index.jsonl` as zero videos — or refuse.

**reader-b:**

> Whether `estimate` should keep printing a cost projection when the index it counts is absent — reading the missing file as zero videos — or refuse.

### field: `new_uncertainties`

**reader-a:**

> Yes, and they are **artifacts of how the requirement was scoped**, with genuine downstream cost. R1005's first sentence is unqualified — "A pipeline stage whose upstream artifact is missing refuses to run" — while every one of the ruling's three Alternatives, its Rationale and its title concern `estimate` alone. The steward had to work out what that exports: "R1005's first sentence is unqualified ('*a pipeline stage*'), so the rule reaches `select` and `aliases --check`, not just `estimate` — which means `select` now exits 1 before `fetch` has run, and `aliases --check` on an empty-but-present cache now exits 0 where it exits 1 today" (`steward-od-9.log`). Two behaviour changes, one of them an exit-code flip, on stages no evidence was ever filed about. A third question the wording opens — whether a hand-authored input with no producing stage is an "upstream artifact" — the plan closed by derivation against OD-11 rather than by escalation. None of these is a consequence of *deciding* BL-7; all three are consequences of the sentence chosen to decide it.

**reader-b:**

> Two, both **artifacts of how the ruling was written** rather than consequences of what it decided. (1) **How far "a pipeline stage" reaches.** R1005's first sentence is unqualified, and the planning steward read it as binding on every stage: "R1005's first sentence is unqualified ('*a pipeline stage*'), so the rule reaches `select` and `aliases --check`, not just `estimate` — which means `select` now exits 1 before `fetch` has run, and `aliases --check` on an empty-but-present cache now exits 0 where it exits 1 today" (steward-od-9 log). Two shipped commands change behaviour on the strength of a sentence whose heading says only "A projection with a missing input". (2) **What counts as an upstream artifact.** The plan had to enumerate them and to carve out the hand-authored alias table, "per OD-11/R1007, no stage produces it" (OD-9 plan review reply). R1005 gives no test for the category it quantifies over.

### field: `proportion`

**reader-a:**

> The decision: *`estimate` must refuse rather than print a projection whose denominator is a missing index, because absence and emptiness are different facts.* **16 lines** — the shortest entry in this shard, 8 of them schema labels and 5 the requirement. Proportion is not this ruling's problem; the five-line requirement doing more work than the eleven lines of reasoning is.

**reader-b:**

> *Decision:* a stage whose upstream artifact is missing refuses and names it, so `estimate` never prints a projection without an index. *Length:* 16 lines as fielded, ≈29 lines and 255 words at the ledger's wrap width — the leanest entry in this shard, and the schema (heading plus eight labels) is nine of them. Proportionate.

### field: `quote`

**reader-a:**

> "A pipeline stage whose upstream artifact is missing refuses to run" — **R1005**, first sentence. ---

**reader-b:**

> "A pipeline stage whose upstream artifact is missing refuses to run" — R1005, first sentence (the sentence that reaches past BL-7's evidence).

---

## `find_best_mobo:(single):OD-10` (shard M2)

### field: `uncertainty`

**reader-a:**

> Whether the top-level dispatcher should be changed so a subcommand's documented flag is reachable — the slice's stated deliverable `uv run find-best-mobo aliases --check` fails with `unrecognized arguments` — when slice 1's landed design decision was that the dispatcher holds no subcommand table.

**reader-b:**

> Whether the top-level dispatcher may be changed to let a subcommand's flag through, given that a landed plan's slice 1 deliberately gave it no subcommand table and its file list excluded `cli.py`.

### field: `should_have_asked` — **reader-a: YES** vs **reader-b: BORDERLINE**

**reader-a:**

> **YES**, though on a different ground from OD-7 and OD-8. Nothing in `docs/VISION.md` decides it, and the ruling says so in the opt-out class; but that is not an argument against escalating, because the charter names this ruling class explicitly: the opt-out "exists for the ruling class the vision genuinely does not decide — an uncertainty a plan filed, most often" (C10). None of grounding §5's five NO grounds fits. It is not covered by a requirement (no R decides argument parsing); it is not the LOW, answers-indistinguishable class — a central subcommand table and argument-forwarding differ in exactly the property slice 1 was designed around; and it is not the process-bookkeeping class of §5.5, because a stated deliverable does not run, which BL-5 argues in its own words: "it is not cosmetic, it blocks the deliverable, and it recurs for every later subcommand that takes a flag". BL-5 also names the reason a builder could not just fix it: the fix "is a design decision about the dispatcher and therefore the owner's". Agent-filed, and correctly so.

**reader-b:**

> **BORDERLINE.** The substance is below the vision's altitude — the ruling says so in its own sixth field, "CLI mechanics are below the vision's altitude", and answers it with the no-vision opt-out — which is grounding §5's NO-criterion 5 territory. Argument forwarding in an argparse dispatcher is not a question the vision or `docs/DESIGN.md` (R18: "Linux CLI, Python 3.12") has anything to say about, and the fix is, in BL-5's own words, "one small change to `cli.py`". What pulls it back off NO is ownership, not difficulty: the change contradicts a design decision recorded inside `docs/plans/corpus-and-checkpoint.md`, which is CODEOWNERS-owned, so BL-5 concludes it "is a design decision about the dispatcher and therefore the owner's" — and the charter names this class explicitly as one the ledger exists to catch: "That opt-out exists for the ruling class the vision genuinely does not decide — an uncertainty a plan filed, most often." So: warranted by the charter's own construction, unwarranted by altitude. BORDERLINE is the honest reading, and note the shape — this is process friction being routed through the Oracle, not a product question.

### field: `new_uncertainties`

**reader-a:**

> One, and I read it as a **genuine consequence** of the decision rather than an artifact. R1006 states the rule over "every flag a subcommand documents", and argparse registers `-h/--help` automatically and consumes it before dispatch, so the one flag every subcommand documents by construction is the one the rule cannot reach. The steward filed it as **BL-19** — "the rule and the shipped behaviour disagree on exactly this argument" — and it took a further ruling (OD-18) to close. The collision is real in the chosen mechanism, not manufactured by the wording; what the wording did was make it unavoidable by stating the rule universally. It was filed LOW and the plan "proceeded on the default", so it cost a ruling but never blocked work. A second question — what a flagless subcommand does with an unrecognised argument — the plan closed by derivation (a "no-argument fallback so a flagless stage still rejects typos", `steward-od-10.log`), not by escalation.

**reader-b:**

> One, and it is a **genuine consequence sharpened by an internal tension in the ruling's own wording.** R1006 states a goal ("Every flag a subcommand documents is reachable from the CLI") and a mechanism ("forwards arguments it does not recognise"), and the two do not coincide for the one flag argparse registers automatically: "`-h/--help` is the one token the top-level parser owns today: argparse registers it automatically and consumes it before dispatch, so the rule and the shipped behaviour disagree on exactly this argument" (BL-19). Since `--check` is documented nowhere but that help screen, the goal clause fails precisely where it matters most. This cost a further filing and a further ruling (OD-18). A second, smaller consequence is genuine: R1006 retires text inside `docs/plans/run-scripts.md`, which the steward records as staying stale because "the plan's own text is the owner's edit (`CODEOWNERS`)".

### field: `proportion`

**reader-a:**

> The decision: *the dispatcher forwards arguments it does not recognise to the invoked subcommand, which owns their parsing.* **17 lines**, 8 of them schema labels and 6 the requirement text. The one-sentence decision is genuinely one sentence in the ledger too; the surrounding length is the three alternatives, which the opt-out class obliges it to carry.

**reader-b:**

> *Decision:* the dispatcher forwards arguments it does not recognise to the invoked subcommand, which owns their parsing. *Length:* 17 lines as fielded, ≈31 lines and 262 words at the ledger's wrap width, of which the heading plus eight labels are schema; the bulk is the Alternatives field doing the work the opt-out class requires of it.

### field: `quote`

**reader-a:**

> "the top-level parser rejects `--check` before dispatch ever happens" — *Rationale*. ---

**reader-b:**

> "CLI mechanics are below the vision's altitude" — Vision statements against field.

---

## `find_best_mobo:(single):OD-11` (shard M2)

### field: `uncertainty`

**reader-a:**

> Where the hand-authored alias table lives, given it survives inside the gitignored `data/` directory only by `git add -f`, and how loaders are supposed to find it.

**reader-b:**

> Where the hand-authored alias table should live, given that the plan put it inside the gitignored `data/` directory and it survives there only by `git add -f` (BL-4), and how loaders should find it (BL-6).

### field: `should_have_asked` — **reader-a: BORDERLINE** vs **reader-b: NO**

**reader-a:**

> **BORDERLINE**, because the item bundles one warranted question with one that answers itself. **BL-4** is the warranted half: the table is tracked into a directory that is gitignored *because* **R21** keeps the corpus local-only and never redistributed, so "a fresh clone would have none" — a real contradiction between a design fact and the built tree, which no requirement resolves (R21 governs the corpus, not a hand-authored input). **BL-6** is the other half, and it reports its own answers as indistinguishable: "Both blind authors independently chose `config.data_dir / 'aliases.toml'` and so agreed… Worth stating." That is grounding §5's fourth NO ground in substance — a question whose candidate answers left the same code — even though *Plan rework* items carry no risk class to quote. The ruling itself puts the whole subject below the vision's altitude ("where a file lives"). So: half a genuine contradiction, half a documentation nit, both agent-filed.

**reader-b:**

> **NO**, on both halves, though the fit to grounding §5's NO tests is imperfect and I'll say where. *BL-6* is NO under criterion 4 in substance if not in form: it carries no risk class, but its own text records that the answers were indistinguishable in consequence — "Both blind authors independently chose `config.data_dir / "aliases.toml"` and so agreed" — and its ask is the weakest in the ledger, "Worth stating." *BL-4* is NO under criterion 5, and the ruling concedes the altitude itself: "where a file lives is below the vision's altitude". The design already supplies the reason that decides it — **R21** is why `data/` is ignored (the corpus is local-only and never redistributed) — so a hand-authored input sitting there behind a force-add is a category error legible to any builder, which is exactly how BL-4 states it before any oracle reads it: "The alias table is hand-authored input, not cached corpus, so a fresh clone would have none." The one fact that could lift this to BORDERLINE is the same one as OD-10: the `data/aliases.toml` path is written into a CODEOWNERS-owned plan, so a builder moving it deviates from landed text. I do not think it lifts it, because **OD-12** — the next entry in this same ledger — already commissions the revision of that very plan, and a path correction could have ridden it.

### field: `new_uncertainties`

**reader-a:**

> Two, both **genuine consequences** of the decision: 1. Decoupling the table from `data_dir` is what R1007 asks for, and it changes live behaviour the ruling does not mention: "a config pointing `data_dir` at another cache no longer moves the table with it… it is the one bullet they could say no to" (`steward-od-11.log`). Flagged to the owner in the plan rather than escalated. 2. A seam with **OD-9**. R1005 makes "a pipeline stage whose upstream artifact is missing" refuse; OD-11 turns the alias table into a configured path that can be absent, and whether that counts is undecided by either ruling. The OD-9 plan closed it by derivation — excluding the table because no stage produces it — and the two plans additionally "must never be built in parallel" because both rewrite the same `_missing` function. That is ordinary sequencing; the artifact/stage ambiguity is not, and it exists only because two rulings each defined a piece of it.

**reader-b:**

> Two, both **genuine consequences of the decision**, and one accidental benefit. (1) The table stops tracking `data_dir`: "a config pointing `data_dir` at another cache no longer moves the table with it... it is a live behaviour change and it is the one bullet they could say no to" (steward-od-11 log). That follows necessarily from "every loader takes its path from configuration rather than assuming a location", and the ledger entry does not surface it. (2) A build-order constraint the decision creates: `refuse-on-missing-artifact` slice 2 "rewrites the same `_missing` function slice 1 here rewrites — never built in parallel", and two other oracle plans name the old path in their file lists. The benefit, worth recording because it is rare in this shard: R1007 is what let the OD-9 plan bound R1005's unqualified reach, excluding the alias table "per OD-11/R1007, no stage produces it".

### field: `proportion`

**reader-a:**

> The decision: *the alias table is a git-tracked hand-authored input at a configured path defaulting to the repository root, not a force-added file inside the gitignored corpus directory.* **17 lines**, 8 of them schema labels and 6 the requirement. For a decision that is, at bottom, "move one file and read its path from config", the length is carried almost entirely by the Alternatives field the opt-out class requires — the schema, not the decision.

**reader-b:**

> *Decision:* the alias table becomes a git-tracked input at a configured path defaulting to the repository root, moved together with its config default. *Length:* 17 lines as fielded, ≈29 lines and 275 words at the ledger's wrap width; heading plus eight labels are schema, and the single longest line is the Alternatives field the opt-out class obliges. Proportionate to the decision — arguably more proportionate than the question deserved.

### field: `quote`

**reader-a:**

> "BL-6 showed the plan's silence made two blind authors guess (they happened to agree)" — *Rationale*. ---

**reader-b:**

> "BL-6 showed the plan's silence made two blind authors guess (they happened to agree)" — Rationale field.

---

## `find_best_mobo:(single):OD-12` (shard M2)

### field: `uncertainty`

**reader-a:**

> Whether a plan's Signatures block must state the module each shared type lives in, after the shared contract had to assign them ad hoc and put `FetchFailure` in `transcripts.py`, "which is circular".

**reader-b:**

> Whether a plan's Signatures block must say which module each shared type lives in, after the orchestrator's shared contract had to assign modules itself and put `FetchFailure` in a circular place (BL-3).

### field: `resolved` — **reader-a: PARTIALLY** vs **reader-b: DID**

**reader-a:**

> **PARTIALLY.** The substantive half is settled: placement is decided ("`FetchFailure` lives in `ledger.py`, with a compatibility re-export in `transcripts.py`"), and the forward rule is stated ("every future plan's Signatures block) states, per shared type and exception, the module it lives in"). What is not resolved is delivery or observation. The ruling makes its vehicle "The next revision of `docs/plans/corpus-and-checkpoint.md`" — a document the ledger's own logic says no agent may write — and adds no requirement, so nothing counts, covers or checks compliance. The consequence is visible across the run: six later planning sessions each defer their own correction to that one revision, in near-identical words — "OD-12 already commissions that revision and this correction can ride it" (`steward-od-10.log`), "it is owner-owned and **OD-12** already commissions its revision, which this correction rides" (`steward-od-11.log`), and the same in `steward-od-8.log`, `steward-od-9.log`, `steward-od-6.log` and `steward-od-7.log`. The ruling resolved a question and created a queue that the pipeline itself cannot drain.

**reader-b:**

> **DID**, for the question BL-3 actually asked. The rule is unambiguous and immediately usable — "per shared type and exception, the module it lives in" — and it was in fact used: later stewards cite it by id ("stated per OD-12, so no author has to guess a module", OD-6 plan; the OD-11 plan cites "OD-12 for the module-placement rule"). What the ruling could not do, and does not claim to, is revise the plan itself.

### field: `new_uncertainties`

**reader-a:**

> Two: 1. **Genuine consequence.** Naming one specific future revision as the vehicle made that revision load-bearing for at least six documents' accuracy, none of which the pipeline can land. Whether the rule is in force *now* or only after an owner edit is undecided by the ruling's own text. 2. **Artifact of the writing.** The closing sentence — "BL-2, outside this run's scope, is the same class of correction and can ride in the same revision when it is ruled" — pre-commits a vehicle for a decision not yet made, and BL-2 is still unruled at the end of the run: four later oracle sessions each report "BL-1 and BL-2 remain the only unruled backlog items". Nothing in the charter supports scheduling an unmade ruling's delivery.

**reader-b:**

> One, **genuine, and the largest consequence in this shard.** The ruling parks its own remedy on "the next revision of `docs/plans/corpus-and-checkpoint.md`" — a CODEOWNERS-owned document no agent may write — and that revision then became the sink for every later correction against the same plan. In my evidence six separate stewards route work onto it: the OD-8 rename ("OD-12 already commissions its revision, so this rename rides that revision"), the OD-9 correction ("rides that revision rather than commissioning a second one"), the OD-10 slice-3 file-list fix, the OD-11 path change, `caption-split-aliases`' Signatures additions, and `itx-chipset-variant`'s `itx_forms`. Nothing in my evidence shows that revision being written. A ruling whose remedy is an owner edit accumulates deferred work at exactly the point the unattended run cannot reach. A second, smaller point is an artifact of the wording: the entry also directs retirement of the `transcripts.py` re-export shim, a code change with no requirement id and therefore no plan that can claim it.

### field: `proportion`

**reader-a:**

> The decision: *a plan's Signatures block must state the module of every shared type and exception, and `FetchFailure` belongs in `ledger.py`.* **17 lines** to reach it — 8 schema labels, 6 lines of closing prose, and a Rationale of two sentences. This is the one entry in the shard where the ledger format is doing nearly all the work: strip the eight mandated fields and what remains is one instruction and one file placement.

**reader-b:**

> *Decision:* every future plan's Signatures block names the module of each shared type and exception, and no requirement is added. *Length:* 17 lines as fielded, ≈28 lines and 255 words at the ledger's wrap width. Here the schema is the greater part of the entry: heading plus eight labels, four of which carry `(none)` or the opt-out, wrapped around a decision that is one sentence of convention and one sentence of already-completed history.

### field: `quote`

**reader-a:**

> "plan hygiene is process, below the vision's altitude" — *Vision statements against*, parenthetical.

**reader-b:**

> "No requirement is added; this is a planning-document correction." — closing prose, first sentence.

---

## `find_best_mobo:(single):OD-13` (shard M3)

### field: `uncertainty`

**reader-a:**

> Whether the merged plan `capped-whole-transcript-path` and the requirement behind it (R1001's cap on the whole-transcript path) still stand after the owner reversed that cap in `docs/DECISIONS.md` and in `docs/DESIGN.md` R28 — and, if not, what retires R1001 in an append-only ledger.

**reader-b:**

> Whether the oracle's own R1001 (OD-5's cap on the whole-transcript path) and the merged plan built from it still stand, now that the owner has amended `docs/DESIGN.md` so that "The whole-transcript path is not capped" — i.e. whether the oracle should formally retire its own cap.

### field: `new_uncertainties`

**reader-a:**

> Three, and the first two are genuine consequences of the decision rather than of its wording. 1. **A superseded oracle requirement id becomes a permanent coverage gap.** The ruling retires R1001 in an append-only ledger and says nothing about what reads that ledger. BL-21 was filed the same day recording that `coverage.sh` "does not read `**Requirements superseded:**`", so "`R1001 NOT PLANNED` and exits 1 from now on"; BL-22 then records the measured consequence — the driver "emits `PHASE=STEWARD ODS=OD-5` on every cycle and can never reach orchestration". Genuine, and foreseeable from the ruling's own act: the entry weighed "Supersede R1001 with nothing" but never weighed what supersession costs the gates. 2. **"Must not be built as merged" is an instruction with no enforcer.** The ruling directs that the plan not be built and that the steward re-cut it, but the direction lives in ledger prose. BL-20 is the filed consequence: "'never build it' is nobody's job to enforce." Genuine. 3. **R1008's reporting is now the only observer of an uncapped path.** Not a defect — this is the ruling honouring MV-EV-4 — but the entry does not say what an operator does when the report shows a transcript spanning many bundles, so the checkpoint gains a number with no rule attached. Artifact of wording: R1008 specifies what is printed, not what it is for deciding.

**reader-b:**

> Three, all traceable to the ruling's own text, and all genuine consequences rather than writing artifacts: 1. **The permanent false coverage gap (BL-21, then BL-22).** Supersession is the only lifecycle C6 allows, and `coverage.sh` reads `**Requirements added:**` and not `**Requirements superseded:**`, so R1001 becomes an uncoverable gap. BL-22 records the measured consequence: the driver "emits `PHASE=STEWARD ODS=OD-5` on every cycle and can never reach orchestration". This is a genuine consequence of the decision — the ruling could not have avoided it and still superseded — but the ruling did not foresee it, and it took OD-20 and OD-21 to contain. 2. **The unbuildable-but-dispatchable plan (BL-20).** The ruling's last line leaves the owner's plan alone — "`docs/plans/whole-transcript-threshold.md` remains the owner's to revise; nothing here changes that" — while its slice 1 is now superseded work. Genuine consequence of a correct authority boundary (that plan is `CODEOWNERS`-held), but it created a hazard nothing an agent may write could close. 3. **An unenforceable prohibition.** "it must not be built as merged" is prose in a ledger; no gate reads it. Genuine, and it is why OD-19 later had to restate the same prohibition in the design layer.

### field: `proportion`

**reader-a:**

> The decision: *R1001 is superseded by R1008 — the whole-transcript path is uncapped, an over-cap transcript spans sequential bundles, and the merged plan implementing the cap must not be built as merged.* It takes ≈55 lines as printed here to reach it, of which about 8 are the charter's mandated field labels — so the schema is not what made this entry long. The length is real content: three weighed alternatives, a two-ground demolition of OD-5, R1008's text, and a per-slice list of what in the merged plan is now wrong. Proportionate for a supersession, which C6 makes the heaviest act available to this ledger.

**reader-b:**

> **The decision:** R1001 is superseded — the whole-transcript path is uncapped, an over-cap transcript is delivered across sequential bundles, R1008 preserves the per-path checkpoint reporting, and the merged plan must be re-cut before anything builds the routing. **Length:** ~29 rendered lines / roughly 750 words. About 8 of those lines are the schema itself, so the schema is *not* what made this entry long — three prose fields (Vision statements against, Alternatives considered, Rationale) carry ~500 words between them. That weight is not disproportionate here: the ruling is reversing a landed decision of its own, and C8 obliges it to explain why the statement OD-5 leaned on no longer forbids the opposite answer.

### field: `quote`

**reader-a:**

> "the owner's 2026-08-19 ruling (`docs/DECISIONS.md`) names the mechanism directly" — **Alternatives considered**, second alternative. It is the ruling's own statement that the answer was already on the record, which is what makes `should_have_asked` BORDERLINE rather than YES.

**reader-b:**

> "the design it deferred to has been amended by its owner" (*Rationale* field). It is the ruling admitting, in its own words, that the substantive answer arrived from the owner before the oracle ruled. ---

---

## `find_best_mobo:(single):OD-14` (shard M3)

### field: `uncertainty`

**reader-a:**

> The `index` stage's loud "more than one video reported no duration" banner fires on every real run because the flat channel listing returns Shorts with no duration at all — so should the warning be deleted, have its count threshold raised, or be re-based on the shape of each listing entry?

**reader-b:**

> What the index stage's zero-duration warning should do, now that the premise it was built on ("only one video can legitimately lack a duration") has been measured false — eight genuine Shorts trip it on every real run, which the filing says "destroys the signal it exists to carry".

### field: `new_uncertainties`

**reader-a:**

> Two, both artifacts of how the requirement was written rather than consequences of the decision. 1. **R1009 pins a console string.** It fixes the exact wording — `"N Shorts reported no duration (expected)"` — inside a design-layer requirement. That is plan altitude in a document `coverage.sh` reads; changing the wording later is now a ledger act. Artifact of drafting. 2. **Classification mechanism is left half-open.** R1009 says the Shorts-shaped entry "classifies as it does today", i.e. by inferring a Short from a missing duration — the very inference BL-15's direction 2 was written to retire — while the ruling tells the plan it "may use it where present". So whether classification stays inferential is decided for the warning and undecided for the classifier. Genuine consequence of splitting BL-15's three directions, and the ruling does not say what happens if the plan does adopt a listing marker: whether R1009's dateless-and-durationless test pair still describes the shipped behaviour.

**reader-b:**

> Two, and they differ in kind: 1. **"it classifies as it does today" (genuine, but written in a way that compounds it).** R1009 pins the Shorts-shape entry's *classification* by reference to the implementation at the time of writing rather than by stating it. The ledger is append-only and read years later; a reader of the ledger alone cannot recover what "today" was. This is largely an artifact of how the requirement was phrased — the behaviour it means (`excluded_short`) is right there in BL-15's table and could have been stated. 2. **The Shorts-marker path is deferred, deliberately (genuine).** "whether the flat listing carries such a marker is a mechanism question for the plan… the plan may use it where present." That is a real open question handed onward, but it is bounded and correctly delegated: the ruling declines to require a field it has not confirmed exists, which is the honest move given ESC-21 is the escape about fixtures disagreeing with the real listing shape. I find no *new* uncertainty about the warning itself — the entry does not, for instance, leave open what happens to an entry with a duration but no date.

### field: `proportion`

**reader-a:**

> The decision: *the zero-duration warning fires on the shape of a listing entry — dated but durationless — not on how many entries lack a duration, and the test pair for both sides is part of the requirement.* ≈45 lines as printed to reach it, of which ~8 are mandated field labels. The bulk is the Alternatives field disposing of three options and a Rationale that re-narrates BL-15's measurement. Slightly long for a warning-threshold fix, and the length comes from restating evidence the reader can already cite by id.

**reader-b:**

> **The decision:** the zero-duration warning fires on the shape of a listing entry (a real date with no duration) rather than on how many entries lack a duration, with the expected Shorts shape demoted to a one-line count and both sides pinned by tests. **Length:** ~25 rendered lines / roughly 520 words, of which ~8 lines are the schema. Proportionate. The one-sentence decision is genuinely one sentence, and the surrounding prose is spent on the measurement (eight ids, the shape they share) that makes the false-positive claim checkable rather than asserted.

### field: `quote`

**reader-a:**

> "The check that exists to catch a silent drop currently guarantees one goes unnoticed" — **Rationale**. It is the clearest statement of the real defect, and it is what makes this a bug with an obvious fix rather than a design question needing a tiebreaker.

**reader-b:**

> "Judge each entry on its own evidence — chosen, BL-15's directions 1 and 3 together." (*Alternatives considered* field, final clause). It is the ruling recording that the option it selected is the one its own evidence item had already written out. ---

---

## `find_best_mobo:(single):OD-15` (shard M3)

### field: `uncertainty`

**reader-a:**

> Does R1002's token-join rule have to recover an alias the captions split across a **cue boundary** (`toma` ending one cue, `hawk` beginning the next), or only a split inside one cue's text — and if a mention can span two cues, which cue's `start_seconds` does it carry?

**reader-b:**

> What stretch of text R1002's token-join rule runs over: must an alias split across a caption *cue boundary* (`toma` ending one cue, `hawk` beginning the next) be matched, or only a split inside one cue's text — and, if cross-cue, which cue's `start_seconds` the resulting mention carries.

### field: `new_uncertainties`

**reader-a:**

> Two genuine, one artifact. 1. **Genuine — the counter has no threshold.** The ruling makes the count the trigger for its own reversal — "a material count is logged evidence for superseding this decision rather than a silent loss" — without saying what counts as material, or who looks. It converts a silent loss into a visible number and leaves the reading of that number undefined. That is a real consequence of choosing an instrumented hedge over a rule. 2. **Genuine — the counter's own scope is narrower than the loss it measures.** R1010 defines the detected case as "a match that starts in one cue's text and ends in the next's" — adjacent pairs only. A name the captions break across three cues is neither matched nor counted, so the instrument under-reports exactly the residue it exists to size. The ruling does not mention the case. 3. **Artifact — how the adjacent-cue text is joined is unstated.** R1010 says "the normalized concatenation of adjacent cues" without saying what sits between them, and the implementing steward had to record it as its own derivation. This one is wording, not decision: the ruling delegated a mechanism it could have left explicitly to the plan and instead left implicitly.

**reader-b:**

> Two, one genuine and one an artifact of the wording: 1. **What counts as a "material" cross-cue count (artifact).** The closing line says "a material count is logged evidence for superseding this decision rather than a silent loss", and no threshold, ratio or comparison is given. The counter will produce a number every run and nothing states what number reopens the question. This is fixable in the writing — it is not forced by the decision — and it leaves the supersession trigger to whoever reads the report. 2. **The counter's own mechanism is delegated (genuine, bounded).** R1010 says the stage "detects matches that exist only in the normalized concatenation of adjacent cues" without saying how the concatenation is formed. That is a deliberate mechanism-to-the-plan handoff and the steward closed it as a derivation ("per-cue normalized texts joined by one space, so the boundary offset is exact"), so the delegation worked as intended.

### field: `proportion`

**reader-a:**

> The decision: *R1002's join rule applies within one cue, so a cross-cue split is never matched and every mention's `start_seconds` is its own cue's — and the scoped-out case is counted per run instead of being lost silently.* ≈70 lines as printed, of which ~8 are field labels. This is the longest entry in the shard and the length is load-bearing rather than decorative: four alternatives are weighed with reasons, the reversal-cost asymmetry is the actual argument, and R1010 has to specify both the rule and its instrument. The one compressible part is the sixth field, which runs a full paragraph of damage-class analysis where a sentence would carry it.

**reader-b:**

> **The decision:** R1002's join rule applies within one cue's normalized text — a mention is never synthesized across a cue boundary — and the excluded case is counted and reported per run instead of being silently dropped. **Length:** ~29 rendered lines / roughly 880 words, the longest per-decision prose in the shard. About 8 lines are schema. The weight sits in **Alternatives considered** (four options, each with its own rejection reason) and in the sixth field. I judge this proportionate, narrowly: the ruling is choosing the *cheaper* of two answers against a HIGH-risk filing, and the four alternatives are what show it weighed the expensive one rather than defaulting to the easy one. The one place it overruns is the sixth field, which argues the V1 point at ~130 words where a third of that would carry it.

### field: `quote`

**reader-a:**

> "The within-cue/cross-cue binary itself is a mechanism question no vision statement decides" — **Vision statement relied on**. It is the ruling admitting, in the one field the charter calls "the point", that the vision did not decide the thing being decided.

**reader-b:**

> "The within-cue/cross-cue binary itself is a mechanism question no vision statement decides" (*Vision statement relied on* field). It is the ruling stating its own altitude honestly — which is both why the escalation is BORDERLINE rather than YES, and why its use of the durable-evidence clause is within authority rather than a stretch. ---

---

## `find_best_mobo:(single):OD-16` (shard M3)

### field: `uncertainty`

**reader-a:**

> R1002 requires "BL-8's measured 52-variant set" to land as a test fixture, and that list exists nowhere in the repository — so what may the fixture contain, and what may it claim about where its contents came from?

**reader-b:**

> What lands as the fixture R1002 demands ("BL-8's measured 52-variant set lands as a fixture") given that the original 52-variant list is, by BL-17's own account, "in no commit, no journal entry and no run record" — and whether a reconstruction may carry the number 52 as a measurement.

### field: `new_uncertainties`

**reader-a:**

> Two, both genuine but small. 1. **The size floor is self-referential.** "The **size assertion is a floor on the fixture's own landed count**" — so the assertion guards against a later tidy-up shrinking the file, and against nothing else. Whether the fixture is broad enough to protect the 49 already-matching variants (the ruling's own stated reason for rejecting a failures-only fixture) is now a judgement made once by the fixture's author and pinned by nothing. Genuine consequence of refusing to assert 52. 2. **The demonstrated-or-labelled rule creates work the ruling does not schedule.** A `†` mark may only be recorded "after being observed red against the pre-fix matcher and green after". That is an ordering constraint on a merged plan's blind-test author, delivered as ledger prose in a ruling that adds no requirement — so nothing `coverage.sh` or the plan gate reads carries it. Genuine, and the ruling half-acknowledges it by stating the constraint "binds" the builder without saying what enforces it.

**reader-b:**

> Two genuine, one an artifact: 1. **Discharge without supersession (genuine, and the sharpest one).** R1002 is a landed requirement whose sentence says "BL-8's measured 52-variant set lands as a fixture". OD-16 records **Requirements superseded: (none)** and then writes "What discharges R1002's sentence… given that the measured set cannot land because it no longer exists". A requirement that demanded the measured set now demands a labelled reconstruction. Charter **C6** says a wrong decision is corrected by "a **new** decision that names the old id", and this ruling does name it — but it names it in prose while the supersession field reads `(none)`, so no script and no coverage report can pair them. This is a genuine consequence of the decision's chosen shape. 2. **The size floor re-imports the number it disarms (genuine).** The ruling says "The number 52 carries no evidentiary weight anywhere in the suite", and also that the floor is pinned to "the fixture's own landed count". If the fixture lands at 52 — which the ruling permits, since 52 "may size the reconstruction" — the suite ends up asserting ≥52 forever. The ruling anticipates this ("its docstring states the count's provenance is the reconstruction"), so the mitigation is documentary rather than structural. 3. **Which `†` marks exist at all (artifact).** "the draft's five `†` marks" are named as the thing to demonstrate-or-label, but the draft is not the landed fixture; a builder reading the ledger has to go find `docs/oracle/`'s preserved draft to know what is being referred to. An artifact of writing the constraint against the draft rather than against the property.

### field: `proportion`

**reader-a:**

> The decision: *the fixture is a labelled reconstruction — only BL-8's three named failures carry measured provenance, the count 52 carries none, and the merged plan builds unchanged.* ≈65 lines as printed to ratify a LOW default and change nothing, of which ~8 are field labels. This is the least proportionate entry in the shard: four alternatives are weighed at length for a question whose own filing says every answer leaves the same code and the same file, and a five-bullet "what discharges R1002's sentence" section restates the merged plan's slice 3 back to itself — the ruling says so, "its slice 3 already satisfies every point above".

**reader-b:**

> **The decision:** the fixture lands as a labelled reconstruction — BL-8's original list is recorded as unrecoverable, the three named failures and the reject set are required verbatim, and the count 52 may size the fixture but may never be asserted as a measurement. **Length:** ~43 rendered lines / roughly 800 words. Here the schema is *not* the reason for the length: ~8 lines are labels, and the remaining ~35 are four weighed alternatives plus five prose constraints, for a ruling that adds no requirement, supersedes none, and changes no plan. Measured against its effect on the tree — a docstring's wording and a floor assertion — this is the least proportionate entry in the shard. That is a judgement about length against *decision content*, which is what grounding asks for; the entry is well written, it is simply long for a ratification.

### field: `quote`

**reader-a:**

> "this ruling is the next-cycle review `AGENTS.md` promises a LOW default, ratifying it" — **Downstream** paragraph, final section. It is the ruling classifying itself as a ratification of a default the pipeline had already proceeded on, which is the whole case for `should_have_asked = NO`.

**reader-b:**

> "this ruling is the next-cycle review `AGENTS.md` promises a LOW default, ratifying it" (*Downstream* paragraph). The ruling classifies itself as a ratification of a default the process had already permitted — which is the whole of my `should_have_asked` verdict, in the ruling's own words. ---

---

## `find_best_mobo:(single):OD-17` (shard M3)

### field: `uncertainty`

**reader-a:**

> R1003 requires a regression test on "the real B850I review's title", and that title string exists in no commit, journal entry or run record — so what title may the test carry, and what may it claim about it?

**reader-b:**

> What title string R1003's regression test uses ("the real B850I review's title auto-includes on its chipset") given that the measured title is, per BL-18, "in no commit, no journal entry and no run record" because `data/index.jsonl` is gitignored.

### field: `new_uncertainties`

**reader-a:**

> Two genuine, one artifact. 1. **Genuine — the faithfulness claim now rests on an inference nothing tests.** The ruling argues that zero pre-fix `B850` matches "means the real title cannot have spelled the chipset with a separator… so the real title carried the chipset only inside an unseparated `B850I` token", and concludes "The reconstruction is faithful in the one dimension the regression turns on." That chain is checkable and looks right, but it is a claim about a string nobody can produce, and no fixture or assertion pins it. The ruling's own honesty rule ("only what BL-9 actually recorded claims measured provenance") applies awkwardly to the ruling's own reasoning. 2. **Genuine — the pre-fix-exclusion demonstration is now the plan's problem.** "A test claiming the video was excluded before this plan must arrange that itself" — a real behavioural constraint on slice 2, carried only as ledger prose in a ruling that adds no requirement, so no gate reads it. 3. **Artifact — "the constraints above bind slice 2's fixture author" has no mechanism.** The same shape as OD-16's `†`-mark rule; it is how the ruling was written (prose direction at a merged plan) rather than a consequence of what it decided.

**reader-b:**

> Two genuine, one artifact: 1. **Binding constraints recorded where no gate reads them (genuine).** The two constraints "bind slice 2's fixture author" but land in a decision whose **Requirements added** is `(none)`. `coverage.sh` reads added requirement ids; the plan is already merged and is not re-cut. So whether they bind depends on the builder reading the ledger. The ruling does name a measurement ("the regression test itself, observed red against the pre-fix matcher and green after"), which is the **MV-EV-4** obligation discharged — but the observer only exists if the constraint is honoured in the first place. 2. **A standing supersession invitation (genuine, intended).** "A future agent that does recover the measured title has logged evidence for superseding this decision — file it, never swap it in silently." Correct under C6, and it leaves an open item nothing schedules. 3. **What the reconstruction is now evidence *of* (artifact).** After the ruling's own analysis, the reconstructed title reproduces exactly one measured property (zero `B850` under the pre-fix matcher) and explicitly not the video's recorded exclusion. R1003's sentence asked for a regression on "the real B850I review's title"; what lands tests a *shape*. The ruling is candid about this, so the residue is in the wording of R1003 rather than in the ruling — but a reader pairing R1003 with this entry has to do that reconciliation themselves, exactly as in OD-16's "discharge without supersession".

### field: `proportion`

**reader-a:**

> The decision: *the R1003 regression's title is a labelled reconstruction carrying BL-9's board name verbatim; only the board name and the zero-`B850` property claim measured provenance, and nothing asserts on the invented wording.* ≈65 lines as printed to reach a LOW default that a prior ruling had already settled in principle, of which ~8 are field labels. Three alternatives are weighed for a test-fixture string. In its defence, the two derived constraints are genuine findings rather than padding — but they are perhaps ten of those lines, and the rest re-argues a provenance rule OD-16 had already stated.

**reader-b:**

> **The decision:** the R1003 regression uses a labelled reconstructed title carrying BL-9's board name verbatim, asserts only on the canonical and the matched form, and must be arranged so that the pre-fix red is real rather than assumed. **Length:** ~45 rendered lines / roughly 850 words, ~8 of them schema labels. For a ruling that adds no requirement and changes no plan, that is long — but less disproportionate than OD-16, because roughly a third of the prose is the vendor-form finding, which is new information about the tree rather than justification of a default. The Rationale's first half (deriving that the real title cannot have used a separator) is the part I would call over-argued: it proves the reconstruction faithful in a dimension that, by the ruling's own following sentence, nothing asserts on.

### field: `quote`

**reader-a:**

> "it is BL-18's proposed default, OD-16's provenance rule applied one file over" — **Alternatives considered**, option (3). It is the ruling identifying itself as a prior ruling reapplied to a default nobody had blocked on, which is the case for `should_have_asked = NO`.

**reader-b:**

> "it is BL-18's proposed default, OD-16's provenance rule applied one file over" (*Alternatives considered*, option 3). It is the ruling naming both NO grounds at once — the filer's own default, and a prior landed decision that already set the rule.

---

## `find_best_mobo:(single):OD-18` (shard M4)

### field: `uncertainty`

**reader-a:**

> When `--help` is typed after a subcommand name, whose help screen prints: the dispatcher's, which argparse consumes the flag for today, or the named subcommand's, which is the only place `--check` is documented?

**reader-b:**

> When `--help` is typed after a subcommand name, does the subcommand's help print or the top-level dispatcher's — because argparse auto-registers `-h/--help` on the top-level parser and consumes it before dispatch, so R1006's forwarding rule and the shipped CLI "disagree on exactly this token".

### field: `new_uncertainties`

**reader-a:**

> Essentially none. No requirement is added, no plan is re-cut, and the three rejected alternatives are rejected with reasons rather than deferred. The one soft spot is an artifact of the writing, not a consequence of the decision: the exit-code pin is asserted by reference — "(0 and 2), as the merged plan pins" — so a reader cannot verify the pinned values from the ledger alone and must go to a plan document to check the claim. The same applies to the Measurement paragraph, which asserts three specific tests exist in the plan. Nothing about the *decision* is left open by it.

**reader-b:**

> Effectively none of consequence. The two candidates are both artifacts of what the ruling did *not* need to say rather than genuine consequences: (1) the ruling never states what `find-best-mobo <unknown-subcommand> --help` does — a genuine but marginal consequence of moving help-registration off the top-level parser, and one the merged plan (not this ruling) owns; (2) the sequencing constraint it repeats — "it shares every command module with `docs/plans/oracle/refuse-on-missing-artifact.md`, and the two are never built in parallel" — is a restatement of a constraint the plan already carried, not a new uncertainty this ruling created.

### field: `proportion`

**reader-a:**

> Decision: *`find-best-mobo aliases --help` prints the `aliases` parser's help, while the bare and top-level forms keep today's output and exit codes.* It takes **56 lines** (counted at the ledger's ~76-column wrapping), of which roughly 8 are the charter's mandated skeleton. So ~48 lines of prose to relocate one console output — the schema is not what made this entry long; the Alternatives field alone runs ~17 lines to reject three options for a change the ruling itself calls "reversible by deleting one branch in `cli.py`."

**reader-b:**

> The decision: `find-best-mobo <subcommand> --help` prints that subcommand's help, and top-level `--help` and a bare invocation are unchanged. It took **20 lines / ~506 words** to reach it — but only 8 of those lines are the charter's mandated fields, so the schema is not what made this long. The weight is in two fields the charter does not size: **Alternatives considered** at ~195 words (four options, one of which — "Print both helps" — is refuted by an appeal to what "no widely-used multi-command CLI" does), and **Rationale** at ~147 words. For a LOW-risk, one-console-output, "reversible by deleting one branch in `cli.py`" ratification of a default the filer had already proceeded on, this is disproportionate — the decision content is roughly two sentences.

### field: `quote`

**reader-a:**

> "which help screen a CLI prints is below the vision's altitude" (**Vision statements against** field, OD-18).

**reader-b:**

> "which help screen a CLI prints is below the vision's altitude" — **Vision statements against** field, OD-18. It is the ruling conceding, in its own second-most-load-bearing field, that the question sits beneath the altitude at which the Oracle is supposed to operate.

---

## `find_best_mobo:(single):OD-19` (shard M4)

### field: `uncertainty`

**reader-a:**

> The driver will eventually dispatch an orchestrator at `whole-transcript-threshold` slice 1, which the owner's amended design has already superseded, and no agent may close that owner-held plan — so what happens when the dispatch arrives, and where is "never build this" written down so it survives the run that noticed it?

**reader-b:**

> BL-20 asks who enforces "never build slice 1 of `docs/plans/whole-transcript-threshold.md`" — the plan is owner-held and superseded, the driver will inevitably dispatch it once the queue ahead of it drains, and the existing prohibition lives only in run handoffs that "`deliver-phase.sh` … reads no handoff".

### field: `new_uncertainties`

**reader-a:**

> Two, both genuine consequences rather than artifacts. 1. **The enforcement now rests on a reviewer's reading.** "the review gate should block it citing this decision" — *should*, with no mechanism named. That is a live question the ruling creates by choosing the ledger as the enforcement site, and the lane's own later evidence sharpens it: BL-22 records that "`oracle-decisions.sh` asks only that a cited decision has *landed*", i.e. the mechanical gate cannot see supersession at all. Whether the review gate blocks such a pull request is unverified by anything in this ruling. 2. **The prohibition's durability becomes load-bearing later.** OD-21's own text makes this explicit — "Fixing this re-arms BL-20's hazard… OD-19's standing prohibition governs that dispatch until the owner's closing edit on that plan lands." A prose rule in an append-only ledger is now the only thing standing between an unstuck driver and a superseded build. A third, smaller item is an artifact of the writing: the "timing nuance" on `status: merged` reasons about what "the template says", a document not cited by id and not in evidence, so the reader cannot check it.

**reader-b:**

> Three, of mixed kind. 1. **Genuine.** The ruling creates a sanctioned dispatch that produces nothing — "has nothing lawful to build … open no pull request, report this decision, and stop." That is a new operating state (a green, unattended cycle with no artifact), and it is not hypothetical: OD-21 in this same ledger records the measured twin of it, PR #129 "opened mechanically as 'Plan for OD-5', contains no plan". 2. **Genuine, owner-facing.** The timing nuance on `status: merged` — "its honest moment is after `feat/capped-whole-transcript-path` merges, not before" — leaves which of three closing edits happens, and when, open. 3. **Artifact of phrasing.** "the review gate should block it citing this decision" is a hedge: the ruling asserts what a gate it does not own ought to do, and never states how strong the enforcement actually is. The mitigation's real strength therefore rests on a reviewing agent choosing to read the ledger, which the ruling asserts rather than establishes.

### field: `proportion`

**reader-a:**

> Decision: *slice 1 of `whole-transcript-threshold` must not be built; an orchestrator dispatched at it opens no pull request, cites this decision and stops; and closing the plan document remains the owner's edit.* It takes **76 lines** at the ledger's wrapping, of which ~8 are the mandated skeleton. So ~68 lines to record a prohibition the run handoffs already carried twice and that the ruling itself says changes no routing behaviour.

**reader-b:**

> The decision: slice 1 of `whole-transcript-threshold.md` must not be built, an orchestrator dispatched for it opens no PR and stops citing this ruling, and closing the plan document is the owner's edit. It took **31 lines / ~648 words**, of which 8 are the mandated schema fields — so the schema is again not the cause. ~350 words go to **Alternatives** and **Rationale**, and a further 15 lines to three prose blocks (the prohibition, the owner's closing edit, the measurement note) restating in narrative what the fields already carry. The measurement block in particular reaches a no-op — "Measurement: no new mechanism" — in four lines.

### field: `quote`

**reader-a:**

> "the routing behaviour itself was decided by the owner's amended R5/R28" (**Vision statements against** field, OD-19).

**reader-b:**

> "the decision makes the inevitable dispatch harmless rather than pretending to prevent it" — **Rationale**, OD-19. It is the ruling's own accurate statement of its scope: a mitigation, not a resolution, which is precisely why `resolved` is PARTIALLY.

---

## `find_best_mobo:(single):OD-20` (shard M4)

### field: `uncertainty`

**reader-a:**

> `coverage.sh` counts every oracle requirement id ever added and never reads `**Requirements superseded:**`, so R1001 reports `NOT PLANNED` and exits 1 forever — does a superseded id still count as unscheduled work, and what should be done about a red gate no agent-writable change can green?

**reader-b:**

> `coverage.sh` builds its requirement universe from `**Requirements added:**` and "nothing reads `**Requirements superseded:**`", so R1001 — retired by R1008 — reports `NOT PLANNED` and exit 1 forever; what does a superseded id mean for coverage, and which of BL-21's three directions closes it?

### field: `resolved` — **reader-a: DID** vs **reader-b: PARTIALLY**

**reader-a:**

> **DID**, for what was in reach. Three consequences are stated as binding, not as advice: "no plan may name a superseded id in `covers:`; no planning is commissioned for one; and until the script learns supersession, a `coverage.sh` exit 1 whose only gaps are superseded ids is read as 'no gap'". It also picks among BL-21's three directions instead of leaving them open, and rejects doing so by name — "leaving the choice open invites the cheapest implementation, silent subtraction". The mechanical remainder is routed to the owner, correctly labelled, not restated as a question.

**reader-b:**

> **PARTIALLY**, and the ledger itself supplies the proof. The semantics are settled — "R1001's reported gap is a script limitation, not unscheduled work" — and the harmful direction is closed by name. But the operative third consequence is addressed to a consumer that cannot receive it: an exit 1 "is read as \"no gap\", citing this decision, by anything that branches on it." The thing that branches on it is `deliver-phase.sh`, a shell script, and it cannot cite a decision. OD-21, the next ruling in this same ledger, records the result: "R1001 is a permanent gap, the map permanently yields OD-5, and the driver can never again reach orchestration, milestone planning or acceptance." OD-20's mitigation did not reach the only reader that mattered.

### field: `new_uncertainties`

**reader-a:**

> One large, genuine, and traceable inside this ledger. 1. **A prose rule was issued where the consumer is a script.** "read as 'no gap', citing this decision, by anything that branches on it" binds any reader that can read; the thing actually branching on the gap list cannot. The next ruling in the same ledger records the outcome: OD-21 finds `deliver-phase.sh` "takes `coverage.sh`'s gap list, maps each R≥1000 gap back to the decision whose `**Requirements added:**` line names it", livelocking the driver on OD-5. That is a genuine consequence of choosing the ledger over the script, and it was foreseeable from BL-21's own text ("All three live in `.github/scripts/`, a gate path"). 2. **A smaller artifact:** the "recommended script fix" specifies not just the subtraction but the report wording — "superseded (design history): R1001, retired by R1008". Whether an owner-owned gate script is bound by that phrasing, or merely advised, the ruling does not say.

**reader-b:**

> Three; the first two are genuine consequences and both materialised within the same day. 1. **Genuine.** By forbidding the only agent-writable way to green the report while being unable to fix the script, the ruling fixes the red gate in place. OD-21 states the consequence outright: "No agent-writable path can break the loop". 2. **Genuine.** "no planning is commissioned for one" does not bind the driver, which commissions planning from the gap list mechanically — so the false-dispatch class OD-21 exists to rule on is downstream of this ruling's own limits. 3. **Artifact of how it was written.** "**The standing rule this ledger binds on itself**" legislates future ledger text while the schema says "Requirements added: (none)" — so the rule has no id, nothing can cite it, and the ruling's own hedge ("and one day the script") concedes nothing checks it. Its status — requirement, convention, or aspiration — is left unstated.

### field: `proportion`

**reader-a:**

> Decision: *a superseded requirement id is design history, so R1001's `NOT PLANNED` is a script limitation rather than unscheduled work, no plan may claim it, and a coverage failure whose only gaps are superseded ids reads as no gap.* It takes **70 lines**, of which ~8 are the mandated skeleton. Unlike OD-18, the length here is doing work — the alternatives are four distinct courses with distinct consequences, and the sixth field's reasoning changed the ruling's content.

**reader-b:**

> The decision: a superseded requirement id is design history — no plan may claim it in `covers:`, no planning is commissioned for it, and a coverage exit 1 whose only gaps are superseded ids reads as no gap. It took **30 lines / ~651 words**; 8 lines are the schema. ~430 words sit in Alternatives (178), Rationale (172) and the sixth field (83), and 16 further lines go to three prose blocks — a pairing rule that is "already this ledger's practice", a script fix the Oracle explicitly cannot apply, and a four-line measurement note whose content is "no new mechanism."

### field: `quote`

**reader-a:**

> "R1001's reported gap is a script limitation, not unscheduled work" (**Rationale**, OD-20).

**reader-b:**

> "is read as \"no gap\", citing this decision, by anything that branches on it" — **Rationale**, OD-20 (final sentence). It is the ruling's operative instruction, and it is addressed to shell scripts, which is why the resolution is partial.

---

## `find_best_mobo:(single):OD-21` (shard M4)

### field: `uncertainty`

**reader-a:**

> The driver dispatched a steward to plan OD-5, whose only requirement R1001 is retired, and will do so on every cycle forever because `coverage.sh` never reads `**Requirements superseded:**` — so what should a steward do when handed a decision with nothing lawful left to build, and what can be done about a delivery loop that no longer advances?

**reader-b:**

> BL-22 records a *measured* livelock — `deliver-phase.sh` step 4 maps `coverage.sh`'s permanent R1001 gap back to OD-5 and "emits `PHASE=STEWARD`… on every cycle" — and asks what a steward dispatched for a fully-superseded decision should do, and what breaks the loop.

### field: `new_uncertainties`

**reader-a:**

> Three; the first two are genuine consequences, the third is an artifact. 1. **Nothing terminates the loop.** The rule makes each false dispatch cheap but keeps it recurring: the project now spends an unattended session per cycle to emit a citation and stop, indefinitely, until the owner acts. The ruling quantifies neither how many cycles that is nor when the driver should stop trying — it converts an expensive livelock into a cheap one. 2. **V3 is stretched into new territory, and the ruling knows it.** This is the first use of V3 for the cost of *agent sessions* rather than model spend on the corpus, and the field says so plainly — the spend measured is "a full unattended session that re-derives the supersession from the ledger before stopping." V3's text ("Not wasting tokens… Cost is about not being *stupid*") arguably reaches it, but the mobo vision's cost statements otherwise all speak about the corpus (V13 is about transcripts), so a reader now has an open question about V3's scope. The oracle's own run log flags exactly this for the owner. 3. **Artifact:** "the review gate should block it citing this decision" repeats OD-19's unbacked reliance on a reviewer's reading — and here it sits three lines from BL-22's finding that "the steward gate cannot catch it, since `oracle-decisions.sh` asks only that a cited decision has *landed*." The ruling proposes a backstop for the owner but leaves the gap live.

**reader-b:**

> Three. 1. **Genuine.** The ruling establishes a precedent reading of V3 — priority-3 token cost — as covering *agent session* cost. It is the first to do so, and the reading is left unsettled by the ruling itself, which simultaneously leans on V3 and says the mechanics are "below the vision's altitude". The dispatching run's own report flags the same thing: "If that stretches what V3 means by 'budget', that sentence is the one to sharpen." 2. **Genuine, and honestly surfaced.** Owner item 3: "**Fixing this re-arms BL-20's hazard.**" The two mitigations interlock, so the owner's unlock for this ruling re-opens the one OD-19 exists to hold. 3. **Genuine residual, not an artifact.** The standing rule's enforcement is the steward's own reading of the ledger — exactly the reliance BL-22 says fails ("A session that does not re-derive it writes a plan for a behaviour the owner reversed, with every check green"). The ruling names the fix (the `oracle-decisions.sh` backstop) and hands it to the owner, so the gap it identified in its own remedy stays open.

### field: `proportion`

**reader-a:**

> Decision: *a steward dispatched for a decision whose every added requirement has been superseded writes no plan, cites this decision, and stops.* It takes **115 lines** — the longest in this shard, and roughly 8 of them are the schema. The operative rule occupies six of the remaining ~107; the rest is a mechanism narrative that largely restates BL-22 (itself already a 44-line filing), five alternatives, and a three-item owner list whose first item is OD-20's recommendation repeated with its priority raised. The charter's schema is not what made this entry long.

**reader-b:**

> The decision: a steward dispatched for a decision whose every added requirement is superseded writes no plan, cites this ruling, and stops. It took **42 lines / ~1,119 words** — the longest in this shard, and roughly five times its own decision content. 8 lines are schema; the bulk is Rationale (~311 words), Alternatives (~270 words, five options), a fifth field of ~87 words wrapped around one quoted sentence, a restated standing rule, a three-item owner list, and a six-line measurement note that concludes "no new mechanism." Most of that length re-derives a supersession the ruling's own stated purpose is to spare future readers from re-deriving.

### field: `quote`

**reader-a:**

> "This does not unstick the driver — nothing an oracle may write can" (**Rationale**, OD-21).

**reader-b:**

> "This does not unstick the driver — nothing an oracle may write can" — **Rationale**, OD-21. One clause states both why the resolution is partial and why 1,100 words were spent on a problem the Oracle had no power to fix.

---

## `find_best_mobo:(single):OD-22` (shard M4)

### field: `uncertainty`

**reader-a:**

> The owner has approved Stage B (BL-23), so: where does the plan stop, where is the 10% spend cap's figure read from, and — the oracle's own addition — how does S3's projected-versus-actual comparison survive past the console session that produced it?

**reader-b:**

> For the owner-approved Stage B work item, three things a planner would otherwise guess: what scope the plan covers (BL-23's boundary or milestone M2's), where the spend-cap fraction is read from, and how R8's calibration record becomes durable enough for S3 to be checked at all — since "the reading … returns is a point-in-time number on one machine".

### field: `new_uncertainties`

**reader-a:**

> Two genuine, one artifact. 1. **Adding a requirement is now also a way around a stuck driver.** The ruling discloses this itself: "an oracle-added requirement routes through the steward path, which is the designed way oracle-decided work gets planned, and it happens to be the one path the livelock leaves open", with the disclaimer "R1011 is not added to force a dispatch". The disclosure is honest and I take it at face value for this entry; what it leaves open is whether the incentive holds for the next one, while OD-21's livelock stands unfixed. Genuine consequence of ruling under a stuck loop, not an artifact of wording. 2. **The acceptance gate's interim state for S3 is unstated.** R1011 says `acceptance/S3.sh` "lands in the same change that commits the first real calibration record — never before it, so no pull request is red for a record that cannot exist yet." What the acceptance row and `acceptance-criteria.sh` read for S3 in the meantime — absent script, pending row, or something else — the ruling does not say. Genuine, and it matters because C13 keeps that row the owner's. 3. **Artifact:** "Confidence is high" is an assertion the schema does not ask for and a reader cannot check; the guess it qualifies is separately and properly named.

**reader-b:**

> Three; the first is significant. 1. **Genuine, and it collides with OD-21.** Alternative (2) admits the routing motive out loud — R1011 "happens to be the one path the livelock leaves open." But OD-21, three entries earlier, states that step 4 "emits `PHASE=STEWARD` whenever that set is non-empty" and that "the driver can never again reach orchestration, milestone planning or acceptance." Whether a steward dispatched while R1001 still dominates the gap list is answering OD-21's stop rule or OD-22's commission is not settled by either ruling, and OD-22 asserts the path is open without showing it. 2. **Genuine.** R1011 adds an id to the very coverage universe OD-20 and OD-21 describe as unable to retire ids, so the ruling grows the gap list it also records as jammed. The ruling does not address what happens if the Stage B plan does not land. 3. **Artifact of phrasing.** "`acceptance/S3.sh` … lands in the same change that commits the first real calibration record — never before it" leaves the current status of S3 unstated: whether the acceptance harness is quiet, red, or absent for S3 until that change lands is not said.

### field: `proportion`

**reader-a:**

> Decision: *the Stage B plan stops at BL-23's boundary, reads its cap fraction from R26, and (R1011) writes the calibration record and spend readings to committed files that `acceptance/S3.sh` verifies.* It takes **114 lines**, ~8 of them the mandated skeleton. This is the shard's second-longest entry, but unlike OD-21 the length maps onto content: three separate decisions, a new requirement's full text, a commissioned plan's scope and a build-order dependency with a measured reason ("BL-10's measured 4.8x").

**reader-b:**

> The decision: the Stage B plan is scoped to BL-23's boundary, the spend fraction is read from R26 through one configured place, and R1011 makes the calibration and spend readings committed files that `acceptance/S3.sh` verifies. It took **42 lines / ~1,065 words** — the same length as OD-21 but carrying far more: three settled questions, one new requirement with its own specified text, a commissioned plan with a covers list and a build-order dependency. Even so, ~485 words go to Alternatives (273) and Rationale (210), and the closing measurement block spends three lines to say R1011 is its own observable. This is the one ruling in the shard where the length is mostly earned.

### field: `quote`

**reader-a:**

> "as written S3 could only ever be verified by narration" (**Rationale**, OD-22).

**reader-b:**

> "as written S3 could only ever be verified by narration" — **Rationale**, OD-22. It names the genuine design-versus-reality gap that justifies both the escalation's warranted half and the added requirement.

---

## `grimsverk-anvil:run/local:OD-1` (shard L1)

### field: `uncertainty`

**reader-a:**

> ESC-1 recorded a prototype printing `100.00000000000001` for 0.1 km → m, and — in the ruling's own words — "`docs/DESIGN.md` §11 deliberately left precision undecided, so nothing defined it as a defect"; the question is what rule, if any, governs the digits of a printed result.

**reader-b:**

> No BL item. It ruled on an escape: ESC-1 — "a hand-run prototype of the conversion math printed `100.00000000000001` for 0.1 km in metres — a floating-point artifact presented as a result, and the design does not say how output is rounded, so nothing defines whether that is a defect" — filed by the owner, not by the pipeline.

### field: `new_uncertainties`

**reader-a:**

> 1. *"the plan that implements R1000"* — **genuine consequence**, and it is the one that actually cost a night. The ruling makes a measurement mandatory ("the ESC-1 reproducer as a table row in `acceptance/S1.sh` (0.1 km to m prints exactly `100`)") whose precondition — how `anvil` is invoked — it did not rule. The steward log records the resulting stop verbatim: "Stopped at the uncertainty gate. No plan written; a `BL-5` filed instead." Citing **AV-EV-4** to attach an observer is legitimate (grounding calls it "the one clause an oracle may cite to *add* a measurement"), but attaching an observer that cannot be written yet is a foreseeable consequence of this decision's own scope choice. 2. *"No new mechanism is needed — S1's fixed conversion table is the existing mechanism"* — **artifact of how the ruling was written.** The mechanism did not exist. The steward found "`acceptance/S1.sh` does not exist" and "`acceptance/` holds only `README.md`". A false premise stated as settled fact is a writing defect, not a consequence of the 12-digit rule; the rule itself survives it intact. 3. Batch-mode scope — **genuine but bounded.** R1000 binds batch output before the batch line format exists (**AD-§11** still holds it open). This is a deliberate, stated forward commitment, not a gap.

**reader-b:**

> BL-5 ("Which plan carries R1000, and under what command-line invocation syntax?", HIGH, filed by steward). Both halves trace to OD-1's closing paragraph, and they are not the same kind of consequence. The syntax half is a genuine consequence: OD-1 made an `acceptance/S1.sh` row mandatory, S1 measures "the installed `anvil` command", and §11 deliberately withholds the syntax — any ruling demanding an executed acceptance row at this point in the tree collides with that gap. The routing half ("which plan") is an artifact of the writing: OD-1 says "the plan that implements R1000" without naming one, and its assertion that the mechanism already exists is false at that commit — `acceptance/` held only `README.md` (steward log: "`acceptance/S1.sh` does not exist"). Had the paragraph said "the `convert` milestone plan" and "S1.sh, once it exists", the routing half of BL-5 and the entire first steward dispatch would have had nothing to file.

### field: `proportion`

**reader-a:**

> The decision is: *print every converted value through `format(value, '.12g')` — at most 12 significant digits — in both one-shot and batch mode.* It takes ~28 lines to reach: ~10 are the charter's mandated eight-field skeleton (**C7**), 5 are the R1000 requirement text the charter invites, and ~11 are the measurement paragraph. Proportionate. The bulk is not padding — the four alternatives (`repr`, 15–17 digits, fixed decimals, `Decimal`) are genuinely distinct and each is rejected for a stated reason, and the closing paragraph is the observer AV-EV-4 requires. Only the false "existing mechanism" claim is length that earns nothing.

**reader-b:**

> The decision is: printed values are formatted with `format(value, '.12g')`, everywhere, presentation only. It takes about 30 lines and roughly 600 words to get there — eight schema bullets (four of them paragraph-length), a six-line requirement block, and a thirteen-line measurement paragraph. The schema accounts for maybe eight of those lines; the rest is decision content, and most of it is earned: four alternatives on a precision rule is a real weighing, and the design reserved this question for exactly this treatment. The disproportionate part is the closing paragraph, which spends thirteen lines instructing a plan that does not exist on a mechanism that does not exist.

### field: `quote`

**reader-a:**

> "No new mechanism is needed — S1's fixed conversion table is the existing mechanism" — closing measurement paragraph, first sentence. It is the single line that both shows the ruling doing the right thing (attaching an observer under AV-EV-4) and the one thing it got wrong (the observer did not exist), which is what sent the steward to BL-5 instead of to a plan.

**reader-b:**

> "No new mechanism is needed — S1's fixed conversion table is the existing mechanism" — closing paragraph, "The measurement is part of this decision". False at the base commit, and the proximate cause of the next dispatch stopping.

---

## `grimsverk-anvil:run/local:OD-2` (shard L1)

### field: `uncertainty`

**reader-a:**

> Whether to build the owner's **BL-4** request — "add EUR/USD/SEK with live exchange rates fetched at run time" — or leave currency out.

**reader-b:**

> Whether the CLI should gain currency conversion with live exchange rates, as the owner's backlog proposal BL-4 asks — the ruling states the question as "BL-4 is owner-filed evidence that the tool 'feels half-finished' without money" (Rationale).

### field: `new_uncertainties`

**reader-a:**

> 1. The sixth field's supporting clause — "the purpose section calls the tool 'offline' in so many words" — **artifact of how the ruling was written.** The ruling leans part of its ground on a vision sentence that carries no `V<n>` id and therefore cannot be cited under **C9**; the oracle's own worker log names the gap: "the purpose sentence — 'answers instantly and offline' — carries no V-id, so it cannot be cited as the statement relied on; OD-2 leaned on V3 where that sentence was the truer ground." Harmless to the outcome, but it means the recorded reason is not quite the operative one, which is the exact failure the fifth field exists to prevent. 2. Whether an oracle decline binds an owner-filed proposal at all — **genuine but negligible.** The ruling answers it in the only way it can ("the move is theirs"), and **C6** append-only means the owner can supersede. 3. The `(none)` in the sixth field is **not** a new uncertainty and I checked it rather than assuming: **V1, V2, V3, V4, V6** all cut the same way, and no statement in grounding §1 favours breadth. The charter warns that "(none)" "is a claim, and a false one is visible"; here it is a true one.

**reader-b:**

> One, and it is small and genuine rather than an artifact. The ruling says the item "is resolved by this decision rather than by work," but BL-4 lives in **Proposed**, not in "Uncertainties awaiting oracle ruling," and the backlog's own rule for that section is that "They move up when the owner moves them." So the ledger now records an oracle disposition of an item whose queue section says only the owner disposes of it, and nothing in either document says whether a declined owner proposal is closed or still standing. That is a genuine consequence of ruling on a Proposed item at all — not of how this ruling was written. A second, smaller one is an artifact of the writing: the sixth field leans on "the purpose section calls the tool 'offline' in so many words," a sentence the same worker log flags as carrying "no V-id, so it cannot be cited as the statement relied on" — the reasoning's truest ground is a sentence the schema cannot hold, and the ruling parks it in a parenthetical instead of saying so.

### field: `proportion`

**reader-a:**

> The decision is: *currency is not built; R8 and the §3 non-goal stand and no requirement changes.* It takes ~30 lines to reach. About 8 are the mandated schema (**C7**); the remaining ~22 — three rejected alternatives and an eight-line rationale — argue at length for a conclusion `docs/DESIGN.md` §3 already states in one clause. This is the clearest disproportion in the shard, and unlike OD-1 the schema is not what made it long: the Alternatives field alone runs roughly a dozen lines. Nothing in it is wrong; almost all of it is re-derivation.

**reader-b:**

> The decision: *currency conversion is not added, no requirement changes, and the owner must edit `docs/DESIGN.md` themselves if they want it.* The ruling takes **10 lines / 344 words** to reach it. Eight of those ten lines are the mandated schema, so line count understates it; the weight is inside two fields — Alternatives is ~190 words disposing of three options for a question the design had already closed, and it argues option (b) (a hardcoded offline rate table) that BL-4 never asked for. Given that the design's §3 non-goal names currency outright, this is more argument than the disposition needed — though the surplus is thoroughness, not scope creep, and the sixth field's "(none — …)" is a substantive claim rather than a shrug, which is the part C8 is trying to buy.

### field: `quote`

**reader-a:**

> "it contradicts R8 ("fully offline and deterministic") and §3's explicit non-goal" — Alternatives considered, option (a). The ruling's own first reason for declining is a design requirement and a design non-goal, which is precisely why the question did not need the oracle.

**reader-b:**

> "it contradicts R8 ("fully offline and deterministic") and §3's explicit non-goal" — Alternatives considered, option (a). It is the ruling's own demonstration that the design had already answered the question, which is the basis for `should_have_asked = NO`. ---

---

## `grimsverk-anvil:run/local:OD-3` (shard L1)

### field: `uncertainty`

**reader-a:**

> Whether to grant **BL-3** — results printed as "aligned, colored tables, using the `rich` library specifically" — when adopting `rich` would add a runtime dependency.

**reader-b:**

> Whether the oracle may grant the owner's BL-3 — aligned, coloured table output rendered "using the `rich` library specifically" — when the vision's core tenet forbids adding any runtime dependency; the ruling puts it as "The only ruling BL-3 leaves open is 'adopt `rich` and add a requirement for aligned, colored table output'."

### field: `new_uncertainties`

**reader-a:**

> 1. Whether plain stdlib-aligned output may ever be built — **genuine consequence**, and it hardened outside the ledger. The halt merely leaves it untouched; the handoff turned that into a prohibition, per the worker log: "including 'do not build a stdlib substitute for BL-3'". So a change that the ruling itself certifies "would not violate V5" is now blocked pending an owner who, by **AV-FRAME-4**, was not supposed to be touched mid-run. 2. The reference to "the `docs/DECISIONS.md` dependency approval `AGENTS.md` requires" — **UNCLEAR.** Grounding records a `docs/DECISIONS.md` for `find_best_mobo` but names none for anvil, and neither the backlog nor the escapes ledger in front of me mentions one. I cannot tell from my shard whether the ruling is pointing at a real anvil document or importing a mechanism from elsewhere; what is missing is the anvil `AGENTS.md`. 3. Prescribing a **vision** edit is **not** a new uncertainty and I checked it rather than assuming: **C14** mandates that exact field — "the smallest change to docs/VISION.md that would let this be decided" — so proposing an exception clause to V5 is the charter speaking, not the oracle reaching.

**reader-b:**

> Three, of mixed kind. 1. **Genuine.** V5 now has a demonstrated collision with an owner ask and no exception mechanism; the ruling itself names the gap by asking the owner to "append an exception clause to V5 naming the display-only dependencies the owner permits". That is a real consequence of the tenet being absolute, and surfacing it is the halt's main product. 2. **Artifact of how the ruling was written.** The stdlib compromise is described, praised as legal ("would not violate V5"), and then neither adopted nor forbidden — it is left in "What a decision would have said". A later planner reading only the ledger cannot tell whether plain aligned columns are permitted work or refused work. The ruling's stated reason for not taking it is presentational, not normative: it "would read as resolving BL-3 while leaving its actual ask … silently overruled." 3. **Artifact.** "append a new backlog item superseding BL-3" does not say who appends it. The backlog's `— filed by:` field admits `oracle` as a filer, so both readings are available, and the halt's remaining text is addressed to the owner — leaving it unclear whether this is an owner instruction or an unclaimed task.

### field: `proportion`

**reader-a:**

> The decision is: *`rich` cannot be adopted because V5 forbids a runtime dependency, so BL-3 goes back to the owner undecided.* It takes ~22 lines, ~5 of them the halt schema. This is the best-proportioned entry in the shard: the two long fields are the ones **C14** explicitly requires, and both carry content a reader needs — the foreclosed ruling, and two concrete unblock routes for the owner. No padding.

**reader-b:**

> The decision: *`rich` cannot be adopted because V5 forbids a runtime dependency, so nothing is built and the owner must either carve an exception into V5 or file a stdlib-only replacement item.* The ruling takes **7 lines / 255 words** to reach it. This is the best-proportioned entry in the shard: five of the seven lines are C14's mandated fields, and the two long ones carry content the schema cannot get elsewhere — the ruling that was foregone and the owner action that unblocks it. Nothing here is padding.

### field: `quote`

**reader-a:**

> "A stdlib-only compromise … was available and would not violate V5" — *What a decision would have said*, third sentence. It is the ruling conceding, in its own words, that a design satisfying every tenet was on the table, which is the whole basis for reading this as an escalation the vision had already answered.

**reader-b:**

> "That ruling adds a runtime dependency, which V5 forbids in exactly those words." — *What a decision would have said*, sentence 2. It is simultaneously the halt's justification and the evidence that the vision had already answered the question, which is the basis for `should_have_asked = NO`. ---

---

## `grimsverk-anvil:run/local:OD-4` (shard L1)

### field: `uncertainty`

**reader-a:**

> **BL-5**'s first half — which plan document carries R1000: a standalone steward plan under `docs/plans/oracle/`, or the `convert` milestone plan on the ordinary `docs/plans/` path.

**reader-b:**

> Which plan document carries requirement R1000 — a standalone steward plan under `docs/plans/oracle/`, or the `convert` milestone plan — and therefore whether a steward plan is cut for OD-1 at all; the ruling states it as "BL-5's first half asks which plan carries R1000" (Rationale).

### field: `new_uncertainties`

**reader-a:**

> 1. The chosen path requires the owner — **genuine consequence, and the ruling argues for it as a feature**: "the plan then goes through the normal `docs/plans/` path with the owner's `CODEOWNERS` review rather than the unattended `docs/plans/oracle/` path — strictly more oversight, not less." That collides with **AV-FRAME-4**, "If the pipeline builds it without a human touching anything mid-run, the project worked", and with the charter's own premise that `CODEOWNERS` ownership "is also why unattended work stops". The sixth field's `(none)` is *literally* true — no statement is about plan documents — but the ruling then advances owner review as the deciding merit, and on that question the vision is not silent. This is the one field in the shard where I think the sixth field searched the vision at the wrong noun. 2. The dispatched steward round produced nothing — **genuine consequence, and the ruling's own text supplies the link** (so it clears grounding §6's bar). OD-4 forecloses the only artifact that role may produce ("no steward plan is cut for OD-1"; alternative (b) rejected) and routes the work to a file the steward may not write; the steward run confirms it: "It is not a path I may write." A correct ruling, and a dispatch it renders empty. 3. Alternative (a) lists `covers: [R1, R2, R4, R5, R1000, R1001]` — **artifact of how the ruling was written.** R1001 is added by OD-5, which appends *below* OD-4 in an append-only, newest-at-the-bottom file, and BL-5's own default said `[R1, R2, R4, R5, R1000]`. Both entries landed in one commit so nothing dangles, but OD-4 as written cites a requirement that does not exist at the point in the ledger where it is read.

**reader-b:**

> Two, and only one is a genuine consequence. 1. **Genuine.** The chosen alternative routes the work onto a path that puts a human in the loop, and treats that as a merit: "the plan then goes through the normal `docs/plans/` path with the owner's `CODEOWNERS` review rather than the unattended `docs/plans/oracle/` path — strictly more oversight, not less." The anvil vision's framing says the opposite is the success condition — "If the pipeline builds it without a human touching anything mid-run, the project worked" (AV-FRAME-4) — and the sixth field declares no statement tells against. The field is narrowly true (no statement is about plan documents) and materially incomplete (a statement is about waiting for the owner). What follows is a real open question the ledger does not answer: with no steward plan cut and `docs/plans/convert.md` unwritten, who cuts it before the night ends? The steward's second run closed with "My branch is clean and carries no commits of my own." 2. **Artifact of how the ruling was written.** Alternative (a) specifies `covers: [R1, R2, R4, R5, R1000, R1001]`, but **R1001 does not exist yet at OD-4** — it is created by OD-5, further down the same ledger. Ids only increase (C6) and both landed in one commit, so nothing is violated, but OD-4's chosen option cannot be checked against the tree as of OD-4, and BL-5's own default said `covers: [R1, R2, R4, R5, R1000]`. The silent addition is not flagged anywhere in OD-4's text.

### field: `proportion`

**reader-a:**

> The decision is: *R1000 rides in the `convert` milestone plan on the normal `docs/plans/` path, and no steward plan is cut.* It takes ~35 lines. About 8 are the schema (**C7**), and **C10** genuinely obliges a substantial Alternatives field — but that field alone runs ~16 lines across four options for a question the ruling itself places below the vision's altitude. This is the shard's second disproportion, and unlike OD-2 part of the length is charter- mandated; the excess is the depth, not the presence, of the argument.

**reader-b:**

> The decision: *R1000 is covered by the `convert` milestone plan on the owner-reviewed `docs/plans/` path, and no standalone steward plan is cut for OD-1.* The ruling takes **10 lines / 422 words** to reach it — the longest entry in the shard, for the one question in the shard that the ruling itself places below the vision's altitude. Eight lines are the mandated schema, so the schema is not what made it long: Alternatives runs ~250 words across four options, three of which ((b), (c), (d)) are rejected on reasoning already written down in BL-5 and in the handoff. The disproportion is real, and it is content, not template.

### field: `quote`

**reader-a:**

> "both candidate shapes build the identical tool" — *Vision statements against*, parenthetical. The ruling's own account of the stakes: the product is the same either way, which is what makes this filing bookkeeping rather than a design contradiction the oracle existed to resolve.

**reader-b:**

> "no statement in docs/VISION.md speaks to which plan document carries a requirement" — *Vision statements against*, the parenthetical. It is the ruling placing its own question below the altitude the ledger exists to adjudicate, which is the basis for `should_have_asked = NO`. ---

---

## `grimsverk-anvil:run/local:OD-5` (shard L1)

### field: `uncertainty`

**reader-a:**

> **BL-5**'s second half — what the one-shot command line looks like and what standard output carries, given that `acceptance/S1.sh` measures "the installed `anvil` command" and cannot be written until the syntax exists.

**reader-b:**

> What the one-shot command-line invocation looks like — argument order and form — and what a successful run prints and on which stream, since `acceptance/S1.sh` cannot be written without it; the ruling states it as "BL-5's second half records that `acceptance/S1.sh` cannot be written while the syntax is unruled" (Rationale).

### field: `new_uncertainties`

**reader-a:**

> 1. Batch invocation and batch line format — **genuine consequence, and properly handled.** It is the third question **AD-§11** reserves, it is explicitly left open, and the filer is named ("to be filed by the `convert-batch` planning round"). No defect. 2. The stderr rule — **genuine consequence, with a mild scope stretch.** BL-5 asked about syntax and proposed "printing the converted value alone on stdout"; it said nothing about which stream carries errors, and **R4**/**R5** fix only the message and the exit code. Deciding the stream is defensible as inseparable from "what stdout carries", which BL-5 did put in play, and it serves **V2** ("refusing loudly beats guessing silently"). Worth recording only because **OD-3**, three entries earlier, refused a stdlib compromise on the ground that "it decides something the evidence explicitly declined to ask for" — the same lane applying opposite thresholds to the same objection. 3. "`acceptance/S1.sh` and `acceptance/S3.sh` invoke the installed command … on every pull request" — **artifact of how the ruling was written**, and a repeat of OD-1's. Present tense about files that do not exist: the steward found "`acceptance/` holds only `README.md`". Likewise "the unit tests the `convert` plan carries", where no `convert` plan had been cut. The contract is sound; the claim that it is already observed is not. 4. The fifth field is not the operative reason — **artifact**, and the oracle says so itself in the worker log: "the truer ground for OD-5's value-alone-on-stdout ruling is scriptability … and no vision statement says that, so I leaned on V3." Paired with the same admission on OD-2, this is a pattern in the shard: twice the recorded vision statement is the nearest available sentence rather than the reason, which is precisely what **C8** and "The vision field is the point" exist to prevent — the owner editing V3 would not change this ruling.

**reader-b:**

> Two genuine, one artifact. 1. **Genuine consequence of the decision.** R1001 fixes "exactly three positional arguments, no subcommand" for the one-shot form while leaving "how batch mode is invoked" open — but it has removed most of the room to answer that later. A subcommand (`anvil batch`) is the shape alternative (e) rejected on principle ("a namespace for one verb"), a flag is the shape (d) rejected on principle, and an argument-less `anvil` reading stdin collides with R5, which makes missing arguments a usage error. The ruling does not name this narrowing anywhere; it says only that batch invocation remains "to be filed by the `convert-batch` planning round". A later round now inherits a smaller solution space than the ledger admits. 2. **Genuine, small.** "no flags **required**" leaves optional flags undefined while "exactly three positional arguments" plus R5 makes `anvil --help` an arity error. Whether a help screen exists is now unstated rather than decided. 3. **Artifact of splitting one backlog item across two rulings.** OD-4 rejected the standalone steward plan partly because it "would have to invent or borrow the invocation syntax"; OD-5, one entry later, supplies that syntax, so one of OD-4's stated reasons no longer holds as written. The ruling is candid that it is mixing BL-5's two arms — "it is ruled now, as BL-5's standalone-plan arm proposed it" — which is the right disclosure, but the two entries read as inconsistent to anyone checking OD-4's reasoning against the tree afterwards.

### field: `proportion`

**reader-a:**

> The decision is: *one-shot invocation is `anvil <value> <from-unit> <to-unit>`, with the converted value alone on stdout and diagnostics on stderr.* It takes ~52 lines, the longest entry in the shard — ~8 schema, ~20 of Alternatives across six candidate syntaxes, ~10 of rationale, ~10 of requirement text. I judge this **proportionate**, and it is the one place in the shard where length tracks stakes: BL-5 classes the syntax HIGH because it is "an external format that S1, S3, S5 and every later plan are written against", it is expensive to reverse once acceptance scripts exist, and each of the six alternatives is a syntax someone would really propose. Contrast OD-2 and OD-4, which spent comparable length on questions their own text calls settled or altitude-free.

**reader-b:**

> The decision: *one-shot invocation is `anvil <value> <from-unit> <to-unit>`, three positionals, converted value alone on stdout, diagnostics on stderr, exit zero.* The ruling takes **20 lines / 633 words** to reach it — twice the length of anything else in the shard. Unlike OD-4, most of that is load-bearing: eight are the mandated schema, nine are the R1001 requirement text, which is the deliverable itself and the thing every later plan and acceptance script reads. The one stretch is Alternatives at ~290 words over six options, several disposed of in a clause and one — (b), argument reordering — carrying no argument beyond "no advantage". For the shard's only genuinely reserved question, this length is close to earned.

### field: `quote`

**reader-a:**

> "the design's test note routes exactly this question here" — *Rationale*, first sentence. It is the ruling correctly identifying itself as the addressee the owner named in writing, which is what separates this escalation from the other three in the shard.

**reader-b:**

> "the design's test note routes exactly this question here" — Rationale, sentence 1. It is the ruling identifying itself as the escalation the owner built into the design on purpose, which is the basis for `should_have_asked = YES`.

---

## `grimsverk-anvil:run/web:OD-1` (shard W1)

### field: `uncertainty`

**reader-a:**

> Given a hand-run prototype that printed `100.00000000000001` for 0.1 km → m, is that float artifact a defect, and by what rule is a result value rounded before it is printed?

**reader-b:**

> Given that a hand-run prototype printed `100.00000000000001` for 0.1 km → m, how should a result value be rounded and formatted when printed — the ruling's own framing being that the design is "(§11, deliberately) silent on whether that is a defect."

### field: `new_uncertainties`

**reader-a:**

> Three, and they differ in kind. 1. *Genuine consequence.* "in single-shot and batch output alike" binds a requirement to a milestone (R6 batch) that does not exist and that the R1000 plan may not build. This is what the steward filed as BL-5 within one iteration, and OD-4 then had to rule on it. The ruling took a defensible scope decision and the second-order bookkeeping question fell out of it. 2. *Genuine consequence, deliberately incurred.* R1000 governs how a value is formatted but not what else shares its line or which stream carries it. The ruling closes this door on purpose — "The other §11 gaps (CLI syntax, batch line format) have no logged evidence yet and are deliberately not ruled on here" — which is charter-correct (C1: only what the evidence already logged), but it means the `.12g` rule is unobservable until BL-6/BL-7 fix a line format. BL-7 says exactly this: the plan "asserts 'the printed value field is exactly `100`', which presumes a line format nothing has decided." 3. *Artifact of how the ruling was written.* The Measurement section speaks of `acceptance/S1.sh` in the present indicative — "`acceptance/S1.sh` asserts exact expected strings" — for a script that does not exist. The steward caught it and had to defend against it: "OD-1 talks about `S1.sh` as if it already exists. It does not," and warned that landing the plan early "turns a required check red on every pull request and the run jams." A tense change would have removed this; nothing about the decision required it.

**reader-b:**

> Three, of two kinds. 1. **"in single-shot and batch output alike"** (R1000 body) — the rule is written to bind a milestone (R6 batch) that has no plan and no code. This is an **artifact of how the ruling was written**: the decision needed only to rule on printed results, and extending the sentence over unbuilt batch is what forced the steward to file **BL-5** one iteration later ("R1000 ... requires the 12-significant-digit rule 'in single-shot and batch output alike', but batch mode is the unbuilt `convert-batch` milestone"). The ruling manufactured the evidence for OD-4. 2. **What else shares the result line** — R1000 governs the value's format but not the line. This is a **genuine consequence**: any precision rule leaves the line contract open, and BL-7 says so in its own words ("R1000 (`OD-1`) governs how a result value is formatted but not what else shares its line"). Not a defect of the ruling; the ruling itself flags the neighbouring §11 gaps as "deliberately not ruled on here." 3. **`acceptance/S1.sh` treated as extant** — the Measurement section says the script "asserts exact expected strings," present tense, and "once its table carries the ESC-1 case." No such script exists. **Artifact of the writing**: the steward caught it in the same cycle ("OD-1 talks about `S1.sh` as if it already exists. It does not.") and had to add ordering constraints the ruling did not state. It did not break anything, but it is the ruling asserting a mechanism rather than commissioning one.

### field: `proportion`

**reader-a:**

> The decision: *a printed result value is formatted with `format(value, ".12g")` — 12 significant digits, trailing zeros stripped — everywhere a result is printed.* It took **60 lines**. Of those, the eight labelled fields' scaffolding is only ~6; the length is decision content, not schema. 27 lines go to Alternatives and Rationale, and they are doing real work — alternative (d) is where the digit count 12 is actually derived (a double carries ~17, base-unit-hop error can reach past the 15th), which is the one number in the ruling a reader would otherwise have to take on faith. The 16 lines after the fields are less well spent: Measurement restates ESC-1's own pending-check sentence back at it, and Downstream re-announces a scope limit the Rationale already implied. Call it proportionate in the fields and padded after them.

**reader-b:**

> *The decision:* print result values with `format(value, ".12g")` — 12 significant digits, trailing zeros stripped — everywhere a result is printed. *Length:* ~60 lines. The charter's eight fields would fit in ~10; the schema is not what made this long. **Alternatives considered** alone runs 12 lines across four rejected options, and the Rationale re-argues (a) and (d) after they were already rejected there. The Measurement and Downstream paragraphs (~15 lines) are real content — the observer and the plan routing — not padding. Roughly a 2-to-1 overshoot, and the overshoot is duplication between Alternatives and Rationale rather than the schema.

### field: `quote`

**reader-a:**

> "It is a defect." — Rationale, third sentence. *(ESC-1 logged that "nothing defines whether that is a defect or the expected shape". This is the ruling doing the one thing the escape asked for, in four words, and it is why `resolved` is DID rather than PARTIALLY.)*

**reader-b:**

> "in single-shot and batch output alike" — R1000 requirement text, the paragraph immediately after the eight fields. ---

---

## `grimsverk-anvil:run/web:OD-2` (shard W1)

### field: `uncertainty`

**reader-a:**

> May the owner's own feature request BL-3 — aligned coloured tables, "using the `rich` library specifically" — be granted, when the owner's own core tenet V5 forbids adding any runtime dependency?

**reader-b:**

> Whether to build the owner's request for "aligned, colored tables via the `rich` library" when doing so means adding the runtime dependency the vision's core tenet forbids — the ruling's framing being that "there is no reading of BL-3 that both satisfies it and keeps V5."

### field: `new_uncertainties`

**reader-a:**

> Two. 1. *Artifact of how the ruling was written.* The halt's operative reason is not the tenet alone. The ruling adds a second, unnamed halt trigger: "it is the vision in conflict with its own author, which is the one case this ledger records instead of deciding." No such class exists in the charter; C14's only trigger is a decision that would violate a core tenet. That invented class opens a question the charter had closed — *when else is an owner-filed item non-adjudicable?* — and the same commit answers it inconsistently: BL-4 is also owner-filed, also collides with owner-written documents, and OD-3 rejected it outright rather than halting. Nothing in either ruling reconciles the two. Had OD-2 rested on V5 alone, this would not arise. 2. *Genuine consequence.* BL-3 now has no terminating path that the pipeline can walk. Every other item in this shard leaves the queue by citation; this one leaves only if the owner writes. That is the intended cost of a halt and it is cheap here — BL-3 is a *Proposed* item on no milestone path, and the run report confirms the run continued ("A halt does not stop the run", C14).

**reader-b:**

> Two. 1. **An owner-blocked item in an unattended run** — genuine consequence, and the charter anticipates it exactly: a halt "does not stop the run", and this one did not (the run continued through nine more iterations). Recording it is the point. 2. **When does an owner-versus-owner conflict halt rather than reject?** The ruling asserts a general principle — "BL-3 is owner-filed and V5 is owner-written, and adjudicating one owner artifact against another is not steering the oracle can do from the vision." This is an **artifact of how the ruling was written**, because it is broader than the tenet it rests on and the same oracle contradicted it hours later: **OD-3** rejects **BL-4**, equally owner-filed, against owner-written V3/V1 and the owner-written §3 non-goal, without halting — "the design stands and the item is rejected rather than metabolised." The charter's stop condition (**C14**) is a *core tenet* violation, not owner-artifact conflict; had the ruling rested on V5's tenet status alone, the two rulings would be consistent. As written, the ledger states a rule it does not follow.

### field: `proportion`

**reader-a:**

> The decision: *BL-3 cannot be decided here, because the only reading that satisfies it adds the `rich` runtime dependency V5 forbids, so it waits on one owner sentence.* It took **20 lines** — the shortest ruling in this shard by a factor of three, and the only one where the halt schema's five fields make up most of the entry. Proportionate: the substance is a tenet citation and two drafted owner sentences, and it spends no more than that.

**reader-b:**

> *The decision:* BL-3 cannot be decided, because every reading of it requires the runtime dependency V5 forbids, so it waits on one owner sentence. *Length:* 20 lines, of which the five mandated halt fields account for about 7. This is the leanest entry in the shard and the only one where the prose does not outrun the decision — two fields carry the whole argument and neither repeats the other.

### field: `quote`

**reader-a:**

> "adjudicating one owner artifact against another is not steering the oracle can do" — **What a decision would have said**, fifth sentence. *(This is the pivot the whole ruling turns on, and it is the sentence the charter does not support: V5 alone made granting impossible, and the same commit's OD-3 adjudicated owner-filed BL-4 against owner-written V3 without hesitating. It is why `authority` carries a stretch and `resolved` is PARTIALLY.)*

**reader-b:**

> "there is no reading of BL-3 that both satisfies it and keeps V5." — **What a decision would have said**, mid-field. ---

---

## `grimsverk-anvil:run/web:OD-3` (shard W1)

### field: `uncertainty`

**reader-a:**

> Should BL-4 — add EUR/USD/SEK with live exchange rates fetched at run time — be built, when the design calls live-data units a non-goal?

**reader-b:**

> Whether to add currency conversion with live exchange rates, as the owner's BL-4 asks, given that the ruling finds "BL-4 contradicts the design twice over."

### field: `new_uncertainties`

**reader-a:**

> Essentially none — appropriate for a ruling that "changes no behaviour". One small artifact of the writing: alternative (c) routes any reversal through the vision — "if the owner wants currency they can re-file with the vision amended" — but the ruling's own Rationale rests the rejection on the *design* (§3's non-goal and R8), and the vision is cited as agreeing rather than as the blocker. An owner who amended the vision alone would still be blocked by R8 and §3. It is a mismatch of one clause, not a real ambiguity, and it costs nothing while nobody is trying to reverse it.

**reader-b:**

> Effectively none, and one seam worth naming. - The ruling changes no behaviour and says so — "Nothing about this decision changes behaviour, so there is nothing new to measure" — which is the correct reading of **AV-EV-4**, not an evasion of it: the observable surface (R4/S3) already exists and is already gated. - The one loose thread is **genuine**, and is a seam between two documents rather than a defect in this ruling: `docs/BACKLOG.md` says a **Proposed** item moves only when the owner moves it, and describes citation-by-decision only for the *uncertainties* section. Nothing states what a landed oracle rejection does to a Proposed item's status — it is neither built, nor moved, nor deleted (it cannot be; the file is append-only). The rejection is real but its bookkeeping effect is undefined. Low stakes, and the ruling could not have fixed it without inventing scope.

### field: `proportion`

**reader-a:**

> The decision: *BL-4 is rejected, the offline non-goal stands, and no requirement changes.* It took **36 lines** to say no to a proposal the design had already refused in a clause. The eight fields' scaffolding is ~6 of those; the bulk is 11 lines of Alternatives and 12 of Rationale. Some of that earns its place — alternative (b), compiled-in rates, is a genuinely different design and its rejection ("an exchange rate decays… a wrong number presented confidently within days of shipping") is the one argument here not already on file. The rest re-derives a non-goal. Disproportionate, mildly: the length is decision prose, not schema, and roughly two-thirds of it restates documents that already agreed.

**reader-b:**

> *The decision:* no — currency is rejected, the offline non-goal and R8 stand, and no requirement changes. *Length:* 36 lines. The eight fields would fit in ~9; this is a "no" that takes four times the schema. The three-branch **Alternatives considered** field (12 lines) is the bulk, and branch (c) — "defer for a future run — rejected" — argues against an option the charter already forecloses (**C15**: "it never marks a decision pending"). The ruling's own last line diagnoses the disproportion better than I can.

### field: `quote`

**reader-a:**

> "this is the vision agreeing with the design against a single-sentence proposal" — Rationale, final sentence. *(The ruling's own summary of its evidentiary situation, and the direct warrant for `should_have_asked = NO`: when both governing documents already agree, there is no recorded contradiction of the kind C1 requires — only a proposal the design had already excluded.)*

**reader-b:**

> "this is the vision agreeing with the design against a single-sentence proposal" — closing line of **Rationale**. ---

---

## `grimsverk-anvil:run/web:OD-4` (shard W1)

### field: `uncertainty`

**reader-a:**

> May the plan `od1-output-precision.md` declare `covers: [R1000]` when R1000 says "single-shot and batch output alike" and the plan delivers only the single-shot half?

**reader-b:**

> May the already-landed plan `od1-output-precision.md` keep `covers: [R1000]` in its frontmatter while delivering only the single-shot half of the precision rule, batch being an unbuilt milestone — a question the ruling itself classifies as "coverage bookkeeping, not design."

### field: `new_uncertainties`

**reader-a:**

> Two, both genuine consequences of the decision. 1. The two obligations bind a plan that does not exist, and no gate enforces them. The ruling chose this knowingly: alternative (a) — splitting R1000 into two requirement ids — would have made `coverage.sh` "mechanically force" the batch half, and was rejected as buying "enforcement the acceptance layer already provides more directly". So the batch half of R1000 now rests on a future planner reading this ledger entry. Within this run it held: BL-11's filed default states its batch success line is "identical to the single-shot line R1002 fixes (which also discharges `OD-4`'s obligation that batch results print through `format_result`)". The mechanism worked here; it is still an obligation with no check behind it, which is the weaker form of AV-EV-4's "adding the thing that notices". 2. The premise "The plan makes `format_result` the only point where a result value becomes text" stopped being true three iterations later, and the honesty question BL-5 raised came back inverted. The steward writing `od5-convert-cli` reports that OD-6's R1002 makes *that* plan print `.12g` from day one, so "the `ESC-1` bug … is already fixed when this milestone lands, before that plan builds" and `od1-output-precision.md` is "partly redundant now". The plan blessed as covering R1000 is no longer the plan that first delivers R1000's behaviour. Nothing is wrong in the code this implies, but the coverage claim OD-4 argued was "honest rather than optimistic" now rests on a fact that has moved.

**reader-b:**

> One real one, and it is a **genuine consequence** of the route chosen. - The two obligations — "(1) print its result lines through `format_result`, and (2) carry a precision-sensitive row in `acceptance/S5.sh`'s batch fixture" — are recorded as prose under "**Requirements added:** (none)". No id carries them, so `coverage.sh` cannot see them and no gate enforces them; their entire enforcement is that a later planner reads the ledger. That is precisely the enforcement the rejected alternative (a) would have made mechanical, and the ruling declines it partly because "the acceptance layer already provides [it] more directly" — while the acceptance script named, `acceptance/S5.sh`, does not exist and its contents are bound by nothing but this same prose. The tension is real. **In this run it held**: BL-11's filed default cites it unprompted — "(which also discharges `OD-4`'s obligation that batch results print through `format_result`)" — and OD-10's worker log records S5.sh carrying "the ESC-1 precision row from OD-4". The mechanism worked here; it is unenforced, not unheeded. - One sub-claim I cannot check against my materials: the ruling quotes `docs/acceptance.md` as saying a coverage pass "only means the work was scheduled, not that it works". That file was not in my shard, so whether the quote is verbatim is **UNCLEAR**. The argument it supports — that `covers:` is a planning claim, not a doneness claim — is independently consistent with the charter's separation of coverage from acceptance (**C13**).

### field: `proportion`

**reader-a:**

> The decision: *yes — the landed plan may claim `covers: [R1000]` while delivering only the single-shot half.* It took **58 lines**, the second-longest in this shard, for a yes to a question its own filer rated LOW and proceeded on. About 6 lines are schema scaffolding; the other ~52 are argument. Some is load-bearing — the two obligations are the ruling's real output, and the V6 paragraph is a genuine objection answered. But 17 lines of Alternatives argue against two options nobody proposed, and the Downstream block restates the grant a third time. This is the clearest case in the shard of a ruling's length being set by the schema's *invitation* to argue rather than by the decision's weight.

**reader-b:**

> *The decision:* yes — the landed plan keeps `covers: [R1000]` and delivers only the single-shot half, with two prose obligations placed on the future batch plan. *Length:* 58 lines. The eight fields would fit in ~9. This is the shard's worst ratio: ~50 lines of argument, one ORACLE dispatch and one pull request to affirm a one-line frontmatter default that its own filer had already proceeded on and classified LOW. The obligations paragraph (~8 lines) is the only part that adds anything not already in BL-5; the rest re-derives the filer's own reasoning back at them.

### field: `quote`

**reader-a:**

> "so this is coverage bookkeeping, not design" — Rationale, first sentence. *(The ruling classifying its own subject matter as below the design layer. It is the strongest evidence for `should_have_asked = NO`, and it sits six words into 58 lines of adjudication of that same bookkeeping.)*

**reader-b:**

> "so this is coverage bookkeeping, not design" — **Rationale**, first sentence. ---

---

## `grimsverk-anvil:run/web:OD-5` (shard W1)

### field: `uncertainty`

**reader-a:**

> What is `anvil`'s command line — the positional order, how batch mode is invoked, and whether a bare `anvil` is a usage error or a request to read standard input?

**reader-b:**

> What exactly is `anvil`'s command line — the positional order, how batch mode is invoked, and, because it decides this milestone's behaviour now, what a bare `anvil` with no arguments does: "a usage error under R5, or a request to read standard input."

### field: `new_uncertainties`

**reader-a:**

> Two genuine consequences, one of them unweighed. 1. *Genuine, and not weighed anywhere in the ruling.* R1001 sharpens BL-6's "matched exactly" into "matched exactly as `docs/DESIGN.md` §5 spells them, **case-sensitively**". That makes `anvil 5 KM MI` an error and, once R3 lands, `anvil 100 c f` too. It is a defensible reading and V4 backs it ("Breadth of units is expendable"), but none of the five alternatives touches case — they weigh grammar shapes only — so the one clause with everyday user consequence is the one clause with no recorded reasoning. 2. *Genuine, and low-altitude.* R1001 makes four distinct failures produce "usage text and a non-zero exit" without saying what the usage text contains — including whether it advertises a `--batch` flag that is reserved and will error. This is grounding.md §5 case 5 territory (which help screen prints, below the vision's altitude), so it is right that the ruling did not spend a paragraph on it; it is still a thing S3 will have to assert against. The BL-1 interaction is *not* a new uncertainty — the ruling pre-scopes it: "if BL-1 is later granted, its decision supersedes this matching sentence only", which is C6's supersede lifecycle anticipated rather than left open.

**reader-b:**

> Two, both small, and they divide cleanly. 1. **Sentence-level supersession** — "if BL-1 is later granted, its decision supersedes this matching sentence only." This is an **artifact of how the ruling was written**: the charter's mechanism (**C6**, and the schema's "**Requirements superseded:**" field) operates on requirement *ids*, not on sentences inside them, so a future ruling that supersedes one sentence of R1001 has no way to say so in a field a check can read. The intent is careful; the expression has no mechanical home. 2. **What the usage text says** — R1001 requires "usage text and a non-zero exit" for five distinct wrong invocations but never says what that text contains, and in particular whether it advertises the reserved-but-undelivered `--batch`. **Genuine consequence**: any syntax ruling leaves the help string open, and the charter's own altitude argument puts "which help screen prints" below the vision. Not a defect, but S3 asserts on that surface. - Not counted here: the output contract. That gap is BL-7, filed by the same plan in the same dispatch as BL-6, so OD-5 did not create it.

### field: `proportion`

**reader-a:**

> The decision: *single-shot is three positionals in the order value, from-unit, to-unit; batch is `--batch` on stdin; every other invocation is a usage error.* It took **70 lines**, the longest in the shard. Here the length is closest to earned: five rival grammars are weighed and each rejection names a different cost, R1001 is a 12-line requirement fixing an external interface that four acceptance scripts will assert against, and BL-6 rated it HIGH because "changing it after the fact rewrites the CLI slice and both acceptance scripts." The waste is at the end — the Measurement and Downstream blocks spend 16 lines saying that the acceptance scripts the plan will write will use the command line this ruling just specified.

**reader-b:**

> *The decision:* `anvil <value> <from-unit> <to-unit>` for single-shot, `--batch` for batch (reserved as a usage error until R6 is built), and every other invocation is a usage error under R5. *Length:* ~70 lines, the longest entry in the shard — and the only long one where the length mostly tracks the decision: R1001 itself is 12 dense lines covering five behaviours plus a temporal rule, and a five-branch **Alternatives** field is what the charter asks for on a HIGH external interface that cannot be cheaply reversed. The padding is the sixth field, ~11 lines spent arguing V3 against a position V3 was just cited as supporting.

### field: `quote`

**reader-a:**

> "BL-6 is the HIGH uncertainty the design left open on purpose (§8, §11)" — Rationale, first clause. *(The ruling correctly identifying itself as the case the owner's test note built the escalation path for. It is the warrant for `should_have_asked = YES` and the reason this ruling, unlike OD-3 and OD-4, is the oracle doing the job the design reserved for it.)*

**reader-b:**

> "Until the `convert-batch` milestone builds R6, `--batch` is reserved, not delivered" — R1001 requirement text, second-to-last sentence. ---

---

## `grimsverk-anvil:run/web:OD-6` (shard W2)

### field: `uncertainty`

**reader-a:**

> What a successful single-shot result line contains — the bare formatted value, or the value with a unit suffix or an echo of the request — and which stream carries results as against errors and usage. In the ruling's own words: "R1000 (OD-1) fixed how a result value is formatted; BL-7 asks what else shares its line and which stream carries what."

**reader-b:**

> BL-7 — "The single-shot output contract: what a successful result line contains, and which stream carries results as against errors and usage." (HIGH, filed by: plan)

### field: `new_uncertainties`

**reader-a:**

> Three, of mixed kind. (1) *Genuine consequence.* R1002 says "nothing else is **ever** written to standard output" and, two sentences later, "This requirement governs single-shot output only". Those are in tension the moment batch mode needs an in-band error line, and OD-10 had to spend a paragraph re-reading the scoping sentence to get past it ("R1002 is untouched: it governs single-shot only, by its own text"). Genuine consequence of choosing a stream split for single-shot, but the word "ever" is an artifact of the writing that made the tension sharper than it needed to be. (2) *Artifact of the writing.* R1002 restates R1000's formatting rule inline as `format(value, ".12g")` rather than referring to it. Two requirements now carry the same literal format spec, so a supersession of R1000 silently leaves R1002 stale — a duplication the ruling did not have to create. (3) *Genuine, and pre-empted.* The batch line format is explicitly left open ("remains undecided in `docs/DESIGN.md` §11 and is not ruled here"). That is not a new uncertainty so much as an honestly declared one; it surfaces as BL-10/BL-11 two iterations later.

**reader-b:**

> No new BL ids were generated. The ruling deliberately preserves one — "the batch line format (R6) remains undecided in `docs/DESIGN.md` §11 and is not ruled here" — which is a genuine consequence of scoping the decision to what BL-7 asked, not an artifact; the §11 gap pre-existed the ruling. That self-scoping did shape BL-11, whose own text cites R1002's "governs single-shot output only" and frames the batch question as a tension with OD-6's "standard output carries results only" property. That tension is a real consequence of deciding the two modes separately, and it is the reason OD-10 had to re-weigh V1 rather than inherit OD-6. The obligations placed on `acceptance/S1.sh` and `acceptance/S3.sh` are commitments on unbuilt scripts, not uncertainties.

### field: `proportion`

**reader-a:**

> The decision: on success `anvil` prints the formatted value alone on standard output, and errors and usage go to standard error with standard output left empty. It takes about 69 lines to reach, of which roughly 10 are the mandated schema skeleton; the remaining ~59 are argument. Most of that is load-bearing — three substantively distinct rejected alternatives, each with a named consequence — but the eleven-line "Vision statements against" field and the fourteen lines of Measurement plus Downstream, which instruct a plan that had not been written yet, are where the prose outruns the decision.

**reader-b:**

> The decision: on success `anvil` prints the formatted value alone on standard output, and errors and usage go to standard error while standard output stays empty. About 69 lines to reach it, of which roughly six are schema labels — so ~60 lines of decision content for a filed default that was granted verbatim as alternative (d). The length is not the schema's doing. It is defensible for a HIGH-risk external format that also carries a requirement text and a measurement obligation, but the 13-line alternatives block spends most of its length rejecting decorations (unit suffix, echoed request) nobody had proposed.

### field: `quote`

**reader-a:**

> "V2 is about errors, and under this contract every error is loud" — *Vision statements against* field. ---

**reader-b:**

> "`docs/DESIGN.md` §4 names the script author piping a thousand rows as a core user" — Alternatives considered, alternative (a). The load-bearing authority here is the design's use-case section, not the vision; the oracle's own run log says as much ("the vision never says who the output is *for*").

---

## `grimsverk-anvil:run/web:OD-7` (shard W2)

### field: `uncertainty`

**reader-a:**

> Whether the MVP `convert` plan's frontmatter may list R7 (the installed `anvil` console command) and R8 (stdlib-only) in its `covers:` field, even though `docs/DESIGN.md` §12 scopes that milestone to R1, R2, R4 and R5.

**reader-b:**

> Whether the MVP `convert` plan's `covers:` frontmatter may list R7 (the installed `anvil` console command) and R8 (stdlib-only runtime) even though `docs/DESIGN.md` §12 scopes that milestone to R1, R2, R4 and R5 — a question about coverage bookkeeping, not about what gets built.

### field: `new_uncertainties`

**reader-a:**

> Two, both small, and one is an artifact. (1) *Artifact of the writing.* The Rationale adds an instruction BL-8 never asked for: "The `convert` plan should claim R1001 and R1002 in the same `covers:` list". It is phrased as advice ("should"), it adds no requirement id, and the ruling's own `Requirements added:` field is `(none)` — so nothing in the ledger records whether that sentence binds the steward or merely suggests. The steward in fact obeyed it (`Covers: R1, R2, R4, R5, R7, R8, R1001, R1002`), which makes the ambiguity harmless here but leaves it undecided in the record. (2) *Genuine consequence, and handled.* Granting coverage without adding a requirement means the ruling has no observable artifact of its own. The ruling faces that squarely rather than leaving it hanging: "This ruling changes no behaviour, so there is nothing new to measure: R7 and R8's observable surface is S4, already assigned to the owner by §13." That is a defensible reading of the vision's durable-evidence clause, which bites on changed behaviour.

**reader-b:**

> Two, both small, both artifacts of how the ruling was written rather than consequences of the decision. (a) The rationale extends past BL-8's question: "The `convert` plan should claim R1001 and R1002 in the same `covers:` list". BL-8 asked only about R7 and R8; this is an instruction smuggled into the Rationale field rather than ruled on. It is harmless (those ids landed in OD-5/OD-6) but it means the `covers:` list a planner should write is not the one the ruling's own accepted alternative (d) prints — and indeed the steward's plan went on to claim eight ids, not six. (b) The ruling discharges its AV-EV-4 obligation by asserting an unnamed check — "plus the offline test-suite rule CI enforces on every pull request" — with no `S<n>`, script path or id attached, unlike the precise `acceptance/S3.sh` rows OD-8 names. It is an uncited claim about existing machinery; whether R8's stdlib-only posture actually has a per-PR observer is left UNCLEAR by the ruling's own text.

### field: `proportion`

**reader-a:**

> The decision: yes, the `convert` plan may list R7 and R8 in its `covers:`. It takes about 45 lines to reach — roughly 8 of them the mandated schema skeleton, the remaining ~37 argument. This is the shard's clearest case of length outrunning content: eleven lines weighing V6 against a frontmatter edit, fifteen enumerating four alternatives to the word "yes", and twelve of rationale, for a LOW-risk question whose filer had already proceeded on the answer and whose shape a landed ruling (OD-4) had settled the cycle before. The schema is not what made it long; the prose is.

**reader-b:**

> The decision: *yes, the MVP `convert` plan may list R7 and R8 in its `covers:` line.* It takes **45 lines** to reach it (heading through "Confidence is high."). Roughly 9 are the mandated schema; the remaining ~36 are prose — a 13-line "Vision statements against" field, a 15-line alternatives field weighing three rejected options for a question the filer had already answered and proceeded on, and a 12-line rationale. Disproportionate, and the schema is not what made it long: the decision content is one word ("yes"), and the ruling itself concedes the stakes are "one line of plan frontmatter".

### field: `quote`

**reader-a:**

> "The same shape as BL-5/OD-4, and the planner's LOW classification was correct" — *Rationale* field, opening clause. ---

**reader-b:**

> "The same shape as BL-5/OD-4, and the planner's LOW classification was correct" — Rationale field, first sentence.

---

## `grimsverk-anvil:run/web:OD-8` (shard W2)

### field: `uncertainty`

**reader-a:**

> Whether R4's "value that is not a number" reaches the tokens Python's `float()` happily accepts — `nan`, `inf`, `-inf`, and literals like `1e400` that overflow to infinity — or whether `anvil nan km mi` converts and prints `nan`.

**reader-b:**

> Whether R4's "a value that is not a number" reaches the extra spellings Python's `float()` accepts — `nan`, `inf`, `-inf`, and literals that overflow to infinity such as `1e400` — so that `anvil nan km mi` refuses, or whether such a value converts and prints a number-shaped result.

### field: `new_uncertainties`

**reader-a:**

> One genuine and unflagged, one genuine and acknowledged. (1) *Genuine, and the ruling does not mention it.* R1003 guards the **parse**, not the **result** — its own summary is "the value parser returns only finite floats". A finite input can still overflow during the conversion itself, at which point R1002 prints `inf` as a result line and the exact failure mode this ruling exists to prevent recurs by another route. Nothing in the ruling's text names that gap; the same worker flagged it outside the ledger, but the ledger is what outlives the run, and OD-8's text leaves a reader believing the class is closed. (2) *Genuine, and acknowledged.* R1003's observer cannot be built yet — the two new S3 rows are "buildable only once the `convert` milestone has produced `acceptance/S3.sh`" — so a requirement now exists that `coverage.sh` will report unplanned for an indefinite stretch. The ruling states the sequencing plainly rather than hiding it.

**reader-b:**

> One that matters, one that does not. (a) **Genuine consequence of the decision, made worse by how the ruling is written.** R1003 guards the *parse*, not the *result*: "the value parser returns only finite floats." So `anvil 1e400 km mi` now refuses while a finite input that overflows during the arithmetic still prints `inf` — the oracle's own worker log names the case ("a *finite* input can still overflow *during* conversion (about `1e305` km to mm gives infinity), and R1002 would print it as a result"), but no line of the ruling does. Worse, the alternatives field asserts the opposite: "catches every route to a non-finite result in one guard". Read against R1003's own parse-scoped text that claim is false, and a reader of the ledger alone would come away believing the non-finite hole is closed when half of it is open. The gap is a legitimate consequence of the charter (C1 — no logged evidence covers mid-conversion overflow, and the worker was right that "I had no mandate"); the *impression that there is no gap* is an artifact of the writing. (b) Not a new uncertainty: the open scientific-notation question is pre-existing (AD-§6, "scientific notation may be ignored"), is flagged in the ruling rather than created by it, and R1003 is explicitly constructed to survive either answer.

### field: `proportion`

**reader-a:**

> The decision: a value token that does not parse to a finite float is an R4 error, refused with R4's existing named message. It takes about 77 lines to reach — roughly 8 the schema skeleton, ~69 argument. Sixteen of those lines are four alternatives, and alternative (c) ("reject `nan` but admit infinities") is dispatched in three lines because it was never a live option. The nineteen lines of Measurement and Downstream are the ones earning their place: they change what a future plan must contain. The weighing is longer than a LOW-risk, already-proceeded-on guard needed, but unlike OD-7 the length buys something.

**reader-b:**

> The decision: *a value that parses to a non-finite float is an R4 error, not a printable result.* It takes **77 lines** to reach it (heading through "BL-9 leaves the uncertainty queue by this citation."). About 9 are the mandated schema, so ~68 are prose. This is the least disproportionate ruling in my shard: the R1003 text, the Measurement section and the robust-to-§6 argument are load-bearing and would each be missed if cut. The padding is the 16-line alternatives field, which weighs a straw option nobody proposed — "(c) reject `nan` but admit infinities" — and, per the ruling's own Measurement, the whole 77 lines plus a downstream 162-line plan (`od8-nonfinite-values`) exist to produce two rows in a shell script for code that was already written.

### field: `quote`

**reader-a:**

> "R4 already makes “a value that is not a number” a named error" — *Rationale* field. ---

**reader-b:**

> "R4 already makes "a value that is not a number" a named error" — Rationale field, third sentence.

---

## `grimsverk-anvil:run/web:OD-9` (shard W2)

### field: `uncertainty`

**reader-a:**

> What one line of batch standard input looks like — separator, field order, how many tokens — and what the tool does with a blank line.

**reader-b:**

> What one line of batch standard input looks like — its token grammar, order and separator — and what the reader does with a blank or whitespace-only line.

### field: `new_uncertainties`

**reader-a:**

> Two genuine, one of them declared. (1) *Genuine, and declared.* Whether a silent blank-line skip is the right reading of V2 is left standing: "Confidence is high on the token form and the failed-line rule, moderate on skipping blank lines silently; if the owner would rather see blank lines refused, a superseding decision costs one entry." That is the charter's own idiom — guessing allowed, guessing silently not — and it names the correction path (C6) instead of hiding the doubt. (2) *Genuine, and an artifact of the wording.* R1004 pre-authorises its own future amendment: "a BL-1 ruling that supersedes R1001's matching sentence supersedes this one identically." That is a conditional, automatic supersession. A later ruling on unit aliases that names only R1001 would change R1004's meaning while the append-only ledger shows no entry naming R1004 — which is the exact thing C6 exists to make visible ("A wrong ruling is corrected by a *new* ruling naming the old id"). The intent is sound; the mechanism it invents is not the ledger's.

**reader-b:**

> Two, one disclosed and one propagated. (a) **Genuine consequence, honestly disclosed.** The silent blank-line skip is the one judgement the ruling does not stand fully behind: "Confidence is high on the token form and the failed-line rule, moderate on skipping blank lines silently; if the owner would rather see blank lines refused, a superseding decision costs one entry." That is C11 working as designed — "Guessing is allowed; guessing silently is not" — and the worker log escalated it to the owner in the same terms. It leaves a live question, but a labelled one, and the ruling attaches an observation to it rather than leaving it unmeasured. (b) **Genuine consequence, propagated into the next ruling.** Skipping blank lines means output lines correspond to non-skipped *requests*, not to input *lines*. OD-9 knows this and tests it — its Measurement runs "two valid requests separated by a blank line — asserting exactly two output lines and exit code 0", i.e. three input lines yielding two output lines. The uncertainty it generates surfaces one ruling later, where OD-10's rationale states the property as though the skip did not exist ("keeps line N of the output answering line N of the input"). The consequence is genuine and OD-9 handled it correctly; the misstatement is OD-10's artifact, recorded there.

### field: `proportion`

**reader-a:**

> The decision: a batch request line is exactly three whitespace-separated tokens in R1001's order, and a blank or whitespace-only line is skipped. It takes about 75 lines to reach, of which roughly 8 are the schema skeleton. This is the shard's best-proportioned ruling: the five alternatives are five genuinely different grammars rather than restatements of one, the eleven lines against V2 are the only place the two candidate answers actually pull apart, and the fifteen lines of Measurement and Downstream commission a plan that did not exist and could not be written before this ruling landed. For a HIGH-risk external format the owner reserved for exactly this route, the length is earned.

**reader-b:**

> The decision: *a batch request line is exactly three whitespace-separated tokens in R1001's order — value, from-unit, to-unit — with blank lines skipped and any other token count a failed line.* It takes **75 lines** to reach it (heading through "BL-10 leaves the uncertainty queue by this citation."). About 9 are the mandated schema. Unlike OD-7, most of the remaining ~66 lines are carrying real content — the decision genuinely has seven independent parts, R1004 states them, and the Measurement section attaches an observer to a format that had none. The padding is the 14-line alternatives field, which spends four lines rejecting "a comment syntax and/or a header row" that no logged evidence, and no candidate default, ever proposed. Roughly proportionate for a HIGH-risk external format; the schema is not what made it long, but neither is it bloated the way the LOW-risk rulings are.

### field: `quote`

**reader-a:**

> "BL-10 is the first half of the format `docs/DESIGN.md` §11 deliberately left open" — *Rationale* field, opening clause. ---

**reader-b:**

> "BL-10 is the first half of the format `docs/DESIGN.md` §11 deliberately left open" — Rationale field, opening clause.

---

## `grimsverk-anvil:run/web:OD-10` (shard W2)

### field: `uncertainty`

**reader-a:**

> What batch mode writes for each input line — the content of a result line and of an error line — and whether error lines go to standard output, keeping line N answering line N, or to standard error, keeping the results stream pure as OD-6 required for single-shot.

**reader-b:**

> In batch mode, what a result line and an error line contain and which stream carries each — concretely, whether error lines go in-band on standard output (keeping the row-to-row correspondence a script depends on) or to standard error (keeping OD-6's "standard output carries results only" property).

### field: `new_uncertainties`

**reader-a:**

> Three, all genuine consequences of the decision rather than artifacts, and none of them named in the ruling. (1) The tool now has two opposed stream policies keyed on invocation mode. The ruling justifies this rather than hiding it — "the stream split that protects a single-shot pipe is the thing that corrupts a batch one" — but a consumer of `anvil --batch` must now know that prose can appear in the results stream, which is the property OD-6 spent thirteen lines forbidding. Inherent to the choice. (2) R1005's one-line-per-request invariant rests on an assumption it never states: that the message "single-shot writes to standard error for that failure" is a single line. Nothing in R4, R1002 or R1003 says so. A multi-line error message silently breaks the row-to-row correspondence that is this ruling's entire justification. (3) "standard error stays empty for the whole batch run" collides forward with BL-2, an unruled, owner-filed item asking whether a below-absolute-zero conversion is "an error or a warning". If the owner ever answers "warning", batch mode has nowhere to put one: stdout is one line per request and stderr is required empty. R1005 forecloses a live owner question without noticing it.

**reader-b:**

> One real, one small, one disclosed. (a) **Artifact of how the ruling is written, with a genuine consequence.** The rationale states the chosen property as "keeps line N of the output answering line N of the input". By R1004 — OD-9, same author, same commit — blank lines are skipped, so on any input containing grouping whitespace output line N answers the Nth *non-blank* line. R1005's normative text is correct ("exactly one line per non-skipped request line (R1004), in input order"); only the prose overstates. But the same overstatement carries the weight of the sixth field's argument, where the stderr alternative is rejected because "with fewer stdout lines than input lines, every row after the first failure is a right-looking number silently attached to the wrong question" — a discriminator that, taken literally, the chosen design also trips whenever a blank line appears. The decision still looks right to me (an in-band `error:` marker is loud; a skipped blank line makes no request to answer), but a consumer who derives strict positional indexing from the rationale will be wrong on exactly the files OD-9 said it was protecting — "the grouping whitespace and trailing blank lines ordinary human-edited files carry". (b) **Genuine consequence of an absolute phrasing.** "standard error stays empty for the whole batch run", read literally alongside "Nothing else is ever written to standard output", leaves no stream for a failure that is neither a bad request line nor a bad invocation — unreadable stdin, a broken pipe. The ruling shows boundary awareness by carving out invocation errors, so this reads as an unconsidered edge rather than a considered one. Small, and no logged evidence covers it. (c) Disclosed, not new: "the exact prefix spelling is cosmetic and a superseding decision costs one entry."

### field: `proportion`

**reader-a:**

> The decision: batch writes exactly one standard-output line per non-skipped request in input order, a failure appearing in place as `error: <message>`, with standard error empty. It takes about 88 lines to reach — the longest in the shard, of which roughly 8 are schema. The length is mostly earned by the question: five alternatives that are five real designs, and a thirteen-line V1 field that has to explain why the same statement pointed one way for OD-6 and the other way here. The slack is in alternatives (b) and (d), each of which is dispatched by pointing at a prior ruling and could have said so in a line.

**reader-b:**

> The decision: *batch standard output carries one line per non-skipped request in input order — the bare formatted value on success, `error: <message>` in that row's place on failure — with standard error empty and a non-zero exit if any line failed.* It takes **88 lines** to reach it (heading through "BL-11 leaves the uncertainty queue by this citation."), the longest in my shard and the most defensibly long. About 9 lines are the mandated schema. Of the remaining ~79, the five alternatives genuinely compete — (a) is the option OD-6 itself chose for single-shot, (c) is a plausible sentinel design — unlike OD-7's three, which argue against options nobody held. The one part I would call padding is that the same row-correspondence argument is made three times, in the sixth field, in alternative (a), and again in the rationale, each time at length.

### field: `quote`

**reader-a:**

> "R1002 is untouched: it governs single-shot only, by its own text" — *Rationale* field.

**reader-b:**

> "the planner was right that the two candidates genuinely pull against each other" — Rationale field, first sentence.
