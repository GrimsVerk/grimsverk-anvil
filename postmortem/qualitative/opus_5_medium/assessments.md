# assessments.md — every reading, both readers, unedited
**Produced by: Claude Opus 5, effort medium (slug `opus_5_medium`).**
MODEL: Claude Opus 5 (`claude-opus-5`) · EFFORT: medium · SLUG: `opus_5_medium`

Every ruling in the corpus was read by two independent readers. Neither reader saw
the other's output, the other's existence, or any other shard. Each ran in its own
empty working directory with the same frozen `grounding.md`, the same reader brief,
and the same evidence for its shard.

Nothing below is edited, shortened, merged or reconciled. Reader A's text and
Reader B's text appear exactly as each reader wrote them. Where they disagree, both
readings stand; `disagreements.md` records where.

`S5__reader-a` was split across a session kill: `OD-1`..`OD-4` come from
`readers/S5__reader-a.md`, `OD-5` from `readers/S5__reader-a-cont.md`. Both were the
same model at the same effort against the same frozen yardstick.

74 assessments over 37 rulings.

---

# Shard S1 — find_best_mobo, lane (single lane)

## find_best_mobo:(single lane):OD-1

### Reader A — S1

**id** find_best_mobo:(single lane):OD-1

**uncertainty** ESC-17 (`template-sync` cannot pass for any conflicting `copier update`) and BL-12 — "Make template updates stop costing a manual intervention".

**should_have_asked** NO. BL-12 answers itself in its closing sentence: "Both the check and the workflow it guards are owner-owned gate paths, so the ruling is the owner's — this entry exists so it is not rediscovered from scratch on the next update." ESC-17's own check column says the same: "the fix is upstream in the template and owner-owned." No vision or design statement was needed; the evidence itself states that nothing here is decidable by an agent. Two qualifications the ruling text supports: (a) this was not a planning agent escalating a choice — the charter says the driver hands the oracle every escape "that no decision has cited", so the item arrives whether or not anyone was uncertain; (b) the ruling names that mechanism as its reason for writing at all ("undecided evidence is re-handed to the oracle every run").

**resolved** DID. It states there is no design change and no lawful agent work, and closes with an explicit instruction to the next agent: "The orchestrator should NOT plan anything from this decision." It also points the one live motion at `docs/template-bugs.md`. Nothing is left for the reader to re-derive.

**new_uncertainties** None by id. BL-12 is left standing as intent rather than closed, which is a genuine consequence of the decision (the fix lives in paths the oracle may not write), not an artifact of wording. No later backlog item in the supplied `docs/BACKLOG.md` traces to OD-1.

**authority** WITHIN. It uses the charter's CH-4 opt-out — "(no vision statement decided this)" — for a question the vision does not reach, and discharges that class's obligation with three weighed alternatives, which is exactly what the charter demands of the opt-out. It declines every fix that would touch `.github/` or `AGENTS.md`, naming them as gate paths, and adds no requirement. The sixth field is `(none — ...)` but carries a reason ("the vision governs the product, and this evidence is about the template's own gate"), so it is a claim made rather than a blank.

**proportion** Decision: nothing is commissioned here, because every fix BL-12 lists lives in owner-owned gate paths or upstream in the template. It takes 16 lines (240–255) to reach it — eight schema fields plus a four-line closing paragraph.

**quote** "no work an agent here may lawfully do" (Rationale, OD-1).

### Reader B — S1

**id** find_best_mobo:(single lane):OD-1

**uncertainty** BL-12 — "Make template updates stop costing a manual intervention" (with ESC-17, the `template-sync` check that "cannot pass for any `copier update` that conflicts").

**should_have_asked** NO. BL-12 states its own answer in its closing line: "Both the check and the workflow it guards are owner-owned gate paths, so the ruling is the owner's — this entry exists so it is not rediscovered from scratch on the next update." The item was filed under **Proposed**, whose rule is "ideas, written as text, **never coded unprompted**", so no agent was blocked on it. Nothing in `docs/VISION.md` bears on a template's CI gate, and the ruling itself concedes this ("the vision governs the product, and this evidence is about the template's own gate"). Two qualifications: the yardstick records that neither vision "says anything about when a plan SHOULD escalate versus decide for itself", and `docs/escapes.md`'s own preamble records that the routing here is mechanical, not a judgement — ".claude/scripts/deliver-phase.sh hands the oracle every id in this file that no decision has cited". ESC-17 reached the oracle because nothing had cited it, not because an agent chose to ask.

**resolved** DID. The ruling closes the loop in the only direction available to it: no requirement, no plan, and an explicit instruction — "The orchestrator should NOT plan anything from this decision" — plus a named destination for the one live motion (`docs/template-bugs.md`, upstream). A later agent handed OD-1 knows to do nothing and why.

**new_uncertainties** None filed, and none invited by id. The ruling names `docs/template-bugs.md` as a collection point and leaves BL-12 standing ("BL-12 stays the standing intent"), which keeps the item citable rather than spawning a successor. The one thing it does generate is a permanent no-op: the evidence is now cited, so the driver stops re-handing it — which is the ruling's stated purpose ("undecided evidence is re-handed to the oracle every run, and silence here reads as 'nothing found'"). That is a genuine consequence of the decision, not an artifact.

**authority** WITHIN. It uses the charter's sanctioned opt-out — "(no vision statement decided this)" — which CH-4 provides "for the ruling class the vision genuinely does not decide", and it discharges the obligation that opt-out carries: three real alternatives, each with a reason it lost, so the check's refusal of the opt-out with "(none)" in that field is not triggered. It commissions nothing in `.github/`, `AGENTS.md` or any gate path, and says so as its grounds: "changing it from here is gate tampering however good the patch."

**proportion** Decision: template-sync conflicts are fixable only in owner-owned gate paths or upstream, so nothing is commissioned here and the orchestrator plans nothing from it. It takes 16 lines (240–255) to reach: one heading, eight schema-field lines (the Alternatives line carrying three numbered options, the Rationale line four sentences), and a five-line closing paragraph.

**quote** "Every viable fix BL-12 lists lives in owner-owned gate paths" — Rationale, line 253.

---

## find_best_mobo:(single lane):OD-2

### Reader A — S1

**id** find_best_mobo:(single lane):OD-2

**uncertainty** ESC-18 (a prose claim about the ledger, and an id cell added to sixteen append-only rows), ESC-19 (an objection argued in a pull request body instead of chat or the backlog), ESC-20 (four pull requests open at once, two depending on a third).

**should_have_asked** NO. All three escapes are process incidents whose own "Check added" columns already say where the answer lives — ESC-18: "both candidates are gate paths so the fix is the owner's"; ESC-19 and ESC-20: "unverified — pending", with the behavioural rule already stated in the entry itself ("say it in chat, or write the objection into `docs/BACKLOG.md`"; "one open pull request per agent at a time"). Nothing in `docs/VISION.md` or `docs/DESIGN.md` bears on any of them, and the ruling says so itself: "all three escapes concern agent process, not the product the vision describes." As with OD-1, the items reached the oracle by the driver's re-handing rule rather than by an agent stopping to ask.

**resolved** DID. Each escape is checked against the tree and matched to a landed mechanism (`escapes-append-only.sh`; the 2026-08-14 "explicit plan wins" ruling plus the plan-rework queue; `AGENTS.md`'s one-pull-request-in-flight rule, `deliver-phase.sh`'s WAIT and `pr-queue.sh`). The residue is assigned rather than left hanging — "remains owner/template work". A next agent needs nothing further.

**new_uncertainties** None by id. The two named-but-unbuilt candidates (widening `escape-refs.sh`; a pre-open self-review harness) stay open, but as owner/gate-path work the ruling explicitly declines — a genuine consequence of the path ownership, not of how the ruling was written.

**authority** WITHIN. CH-4 opt-out again, with three real alternatives, including an explicit rejection of the move that would have exceeded scope: adding product requirements to encode process rules, "rejected: `coverage.sh` would then demand plans for behaviour that is not the pipeline's". No requirement added; no gate path written. The sixth field is `(none)` with a stated reason.

**proportion** Decision: the three process escapes are already guarded by mechanisms that have landed, the remainder is owner-owned, so nothing is commissioned. It takes 10 lines (257–266) — the eight fields, with the whole verification packed into a single Rationale paragraph.

**quote** "nothing in the product design was wrong" (Rationale, closing clause, OD-2).

### Reader B — S1

**id** find_best_mobo:(single lane):OD-2

**uncertainty** Three escapes, no BL item: ESC-18 (the review gate blocked two pull requests "for defects this process already documents in writing"), ESC-19 (an agent "knowingly departed from a documented rule ... and recorded its justification in the pull request body"), ESC-20 ("four pull requests were left open at once while the first of them was red").

**should_have_asked** NO, with a caveat about who did the asking. No agent escalated these: `docs/escapes.md`'s preamble records that the driver "hands the oracle every id in this file that no decision has cited", so all three arrived mechanically because no closure row existed. On the merits the answer needed no tiebreaker — each escape's candidate fix is named in its own "Check added" column as owner-owned ("both candidates are gate paths so the fix is the owner's", ESC-18), and the ruling's own method was to read the tree and observe the guards already there. Nothing in `docs/VISION.md` is engaged; the yardstick records the vision governs the product, and V8–V11's note that a tenet collision is "not a reason to stop working and wait for me" is not in play because no tenet was touched.

**resolved** DID, for what it undertakes. Each escape gets a named present-tense guard checked against the tree — `escapes-append-only.sh` for ESC-18, the recorded 2026-08-14 "explicit plan wins" rule for ESC-19, `AGENTS.md`'s one-PR-in-flight rule plus `deliver-phase.sh`'s WAIT and `pr-queue.sh` for ESC-20 — and the conclusion is unambiguous: "Nothing here is plannable by an agent." What it does not resolve, and says so, is the residue it hands back to the owner: "candidate (2), widening `escape-refs.sh`, remains owner/template work", "the earlier-catch harness is `.claude/`-owned". That residue is stated as owner-gated rather than left open, so the next agent can act (by not acting).

**new_uncertainties** None filed by id, none invited. The ruling reports on artifacts already in the tree rather than commissioning anything, and adds no requirement whose coverage a later script would have to account for.

**authority** WITHIN. The opt-out class is used with three substantive alternatives, as CH-4 requires. It declines the two moves that would have exceeded — encoding process rules as product requirements ("`coverage.sh` would then demand plans for behaviour that is not the pipeline's") and commissioning gate-path work — and it explicitly weighs and rejects the halt, correctly: "no tenet is at stake; these are resolved or owner-gated, not undecidable." That is the charter's halt shape being considered and set aside on its own stated grounds rather than ignored.

**proportion** Decision: all three process escapes are already guarded by mechanisms in the tree, and what remains is owner-owned gate work, so nothing is added and nothing is planned. It takes 10 lines (257–266): heading plus the eight fields, with the whole factual load carried in a single Rationale line running to roughly 200 words.

**quote** "these are resolved or owner-gated, not undecidable" — Alternatives considered, line 264.

---

## find_best_mobo:(single lane):OD-3

### Reader A — S1

**id** find_best_mobo:(single lane):OD-3

**uncertainty** ESC-21 (`classify` read `upload_date` where a flat listing returns `timestamp`, so the first real run kept 0 of 1215 videos), ESC-22 (a test asserting against a pytest tmp path, passing or failing by run counter), ESC-23 (`auto-merge.yml` dead because `secrets` is unavailable in an `if:`).

**should_have_asked** NO — nothing was open to decide. All three fixes had already merged before the ruling, which the ruling itself establishes by inspection ("the fix is merged and the candidate check exists exactly as the stub named it"; "`acceptance/S9.sh` is a demonstrated check, observed red against the defect and green against the fix"; "ESC-23's fix landed"). The design side of ESC-21 was already settled by owner-authored **R25** ("Date boundary uses a fixed slop constant, not a configuration lever — start date minus two months"), and the ruling cites exactly that to refuse re-deciding it. The items are again the driver's re-handing of uncited escape ids, not an agent's question.

**resolved** DID. It declares closure and names the concrete downstream act ("completing correction rows in `docs/escapes.md` and closure rows in `docs/escapes.done.md` for ESC-21 and ESC-22, on a chore branch"), while stating that this ledger is not the path that writes them. ESC-23's actionlint candidate is explicitly parked as owner/template work with a stated condition for un-parking — "the stub stays a stub until that check runs somewhere".

**new_uncertainties** None by id. The escapes-ledger bookkeeping it names is a task, not an uncertainty, and it is a genuine consequence of the append-only ledger design rather than of the ruling's wording.

**authority** WITHIN, and it is the shard's clearest instance of an oracle declining to re-decide something already decided: alternative (1), "Add a requirement re-stating the timestamp/upload_date contract — rejected: the owner already landed R25, which is the design answering ESC-21; a second requirement would duplicate it." CH-4 opt-out with three alternatives; no requirement added; no gate path written.

**proportion** Decision: the three defects are fixed and adequately checked, so nothing is commissioned and only ledger bookkeeping remains. It takes 10 lines (268–277).

**quote** "the owner already landed R25, which is the design answering ESC-21" (Alternatives considered (1), OD-3).

### Reader B — S1

**id** find_best_mobo:(single lane):OD-3

**uncertainty** Three escapes, no BL item: ESC-21 (the empty corpus — "`classify` reads `upload_date` and a flat channel listing returns `timestamp` instead"), ESC-22 (a test asserting against a pytest tmp path whose per-run counter "supplied a bare `2` and the word 'lower' to a search looking for exactly those"), ESC-23 (`auto-merge.yml` "was DEAD from the moment template v0.4.21 landed").

**should_have_asked** NO. All three were fixed before the ruling, by the ruling's own account, and reached the oracle only through the mechanical hand-off `docs/escapes.md` describes: the driver "hands the oracle every id in this file that no decision has cited". For the one that had a design dimension, the answer was already in `docs/DESIGN.md`: R25 fixes the date boundary at "a **fixed slop constant, not a configuration lever** — start date minus two months", which is exactly what ESC-21 needed, and the ruling names this rather than re-deciding it. That is the R25 trap correctly declined.

**resolved** DID. Each id gets a disposition tied to an artifact: ESC-21's fix and its check are located in the tree (`DATE_SLOP_DAYS = 62`, the reshaped `channel_entries.json`, the timestamp-only test), ESC-22's is recorded as demonstrated red-then-green ("`run 1: 452 passed` / `run 2: 1 failed, 451 passed`" in the ledger row), ESC-23's fix is located and its remaining candidate assigned owner/template. The one residual is named and routed, not left hanging: "the stub stays a stub until that check runs somewhere."

**new_uncertainties** None filed by id. The ruling does invite downstream work it cannot do — "completing correction rows in `docs/escapes.md` and closure rows in `docs/escapes.done.md` for ESC-21 and ESC-22, on a chore branch" — and flags it as out of role ("which is not this role's path to write"). That is a genuine consequence of the append-only ledger design rather than an artifact of the ruling's wording: `docs/escapes.md` says outright that "a row can never be edited to say 'done'".

**authority** WITHIN. The opt-out class again, with three alternatives, one of which is the refusal to duplicate an owner requirement ("the owner already landed R25, which is the design answering ESC-21; a second requirement would duplicate it"). No requirement added, no criterion waived, no gate path commissioned — the actionlint candidate is left where the evidence put it, "owner/template-owned".

**proportion** Decision: all three defects are fixed and their checks either exist or are owner-owned, so nothing is added and what remains is ledger bookkeeping outside this role. It takes 10 lines (268–277): heading plus the eight fields, with one Rationale line carrying all three findings and the bookkeeping note.

**quote** "ESC-22 is the model case: `acceptance/S9.sh` is a demonstrated check" — Rationale, line 276.

---

## find_best_mobo:(single lane):OD-4

### Reader A — S1

**id** find_best_mobo:(single lane):OD-4

**uncertainty** BL-10 — "merged excerpts inflate the corpus about fivefold, and the cost projection with it… a 28,438-character transcript produced a single 137,246-character excerpt — 4.8x the entire transcript".

**should_have_asked** BORDERLINE. Against the frozen yardstick the substance is already decided: **R5** reads "Merging is transitive **clustering** (owner ruling), each transcript char in at most one cluster" — which is R1000's bound in the owner's own words. The yardstick does not date that amendment, though, and BL-14 records the clustering wording as arriving with an owner ruling of the same day as this ruling, so whether R5 already said it at OD-4's base is UNCLEAR from what is in front of me. What is not borderline is the diagnosis: BL-10 states the defect, the measurement and the fix direction ("giving `merge_overlapping` access to the cues so it can re-cut the merged span rather than concatenate"), and files it as a plan question about a signature change, not as a values question. The vision contributes nothing the arithmetic did not already settle; V3 is invoked to label the waste, not to choose between options.

**resolved** DID. R1000 states a checkable bound (each transcript character at most once; summed excerpt characters never exceed the transcript's), names both consumers that must use the re-cut text (the projection and the R28 ratio), and pins the measured case as a regression fixture. It also names its own observables rather than leaving measurement implicit: "no new collection mechanism is needed."

**new_uncertainties** None by id in the supplied backlog. One consequence is explicitly delegated rather than left ambiguous — "The signature change BL-10 anticipates (`merge_overlapping` gains access to the cues) is the plan's to specify" — which is a genuine consequence of the decision (the fix is a signature change, as BL-10 already said), not an artifact of wording. OD-5 then leans on R1000 as already-granted ("R28 plus R1000 already resolves"), which is a genuine downstream dependency.

**authority** WITHIN. It quotes V3 as a full sentence and, unusually for this shard, gives the sixth field real work: V4 is named as the statement that most nearly forbids the ruling and defeated on the merits — "the inflation is the *same* text repeated wherever windows overlap, so removing it buys no worse-sourced answer; no information is traded away, only duplication." That is weighing, not searching, in CH-2's terms. R1000 is correctly numbered at or above R1000 per CH-5. The one thing worth flagging: R1000 restates a bound the frozen design already carries in R5, so it may be re-requiring owner-authored text rather than adding scope — a duplication risk, not an overreach.

**proportion** Decision: merged windows are re-cut from the cues so each transcript character is counted once, and both the cost projection and the R28 saturation ratio are computed from the re-cut text. It takes 22 lines (279–300) — eight fields plus a five-line requirement paragraph and a three-line downstream note.

**quote** "a corrected number derived from wrong text is still wrong per video" (Alternatives considered, OD-4).

### Reader B — S1

**id** find_best_mobo:(single lane):OD-4

**uncertainty** BL-10 — "`corpus-and-checkpoint` slice 5 — merged excerpts inflate the corpus about fivefold, and the cost projection with it", measured as "a 28,438-character transcript produced a single 137,246-character excerpt — **4.8x the entire transcript**".

**should_have_asked** NO. This is a measured defect with its fix already named in the evidence — BL-10 itself says "Fixing it means giving `merge_overlapping` access to the cues so it can re-cut the merged span rather than concatenate" — and the design already forbids the outcome: R7 requires the pipeline to "Print a cost projection before any model invocation" and R5 already specifies "Merging is transitive **clustering** (owner ruling), each transcript char in at most one cluster". R1000's core sentence ("each transcript character appears at most once in a video's excerpts") restates R5's owner ruling rather than deciding anything new. What BL-10 flags as genuinely open is narrower and is not what the oracle ruled on: "a signature change, so it is a plan question." Nothing here is one of MGAP-1..5, so the design's own open-questions list gives it no protection.

**resolved** DID. R1000 is stated as a testable bound, names both consumers it corrects (the projection and the R28 ratio), and pins it with an artifact: "The measured real-video case from BL-10 lands as a regression fixture asserting that bound." A later agent can build from it without asking again.

**new_uncertainties** None filed by id. Two things are handed onward rather than left ambiguous: the signature change ("is the plan's to specify"), which is a genuine consequence — BL-10 had already classed it as plan work — and the coupling to R28's ratio, which is a genuine consequence of the defect corrupting the routing measurement rather than an artifact of wording. Note the ruling's measurement paragraph deliberately declines to invent an observer: "no new collection mechanism is needed."

**authority** WITHIN. R1000 is at the charter's floor; the vision field quotes a full V3 sentence rather than a fragment; the sixth field names V4 and gives a substantive reason it does not bite ("the inflation is the *same* text repeated wherever windows overlap ... no information is traded away, only duplication"), which is the weighing CH-2 demands rather than the searching it warns of. One thing to record plainly: R1000 reaches into how R28's 80% ratio is computed, and R28 is owner-authored. The ruling argues the reach is forced ("R28's 80% ratio is computed from the excerpt characters, so the defect corrupts the very measurement that routes around it") and it changes the ratio's input rather than the rule R28 states, so on the text in front of me it stays inside the design rather than re-deciding it.

**proportion** Decision: merged excerpt windows are re-cut from the transcript cues so no character is counted twice, and both the cost projection and R28's ratio are computed from the re-cut text. It takes 22 lines (279–300) to reach: heading, eight fields, then a six-line requirement paragraph and a three-line paragraph on signature and measurement.

**quote** "This is exactly the \"stupid\" spend V3 rules out: paying repeatedly for identical characters." — Rationale, line 291.

---

## find_best_mobo:(single lane):OD-5

### Reader A — S1

**id** find_best_mobo:(single lane):OD-5

**uncertainty** BL-13 — "Send whole transcripts instead of excerpts… Sending the whole transcript is about 4.8x CHEAPER than sending the excerpts cut from it" — with BL-10 as the underlying measurement, and the pending ceiling question blocking `docs/plans/whole-transcript-threshold.md`.

**should_have_asked** BORDERLINE. Two halves pull opposite ways. Whether to adopt BL-13 wholesale is a real design question the vision could bear on, and the plan was blocked on it in terms ("do not build this slice until it is answered"), so routing it here is defensible. But the answer the ruling gives was already written in the evidence: BL-13 itself says "Long livestreams are included by owner ruling and could be far larger than any bundle cap, so a per-video size ceiling probably still has to exist somewhere", and the ruling's own closing clause concedes the ceiling was "as the blocked plan itself proposed." The vision statement it leans on also tells against stopping: V10 ends "This is a rule for picking between designs, not a reason to stop and ask", and the mobo vision states of V8–V11 that "**None of them is a reason to stop working and wait for me.**" On the yardstick, the design's own §8 decision "prefilter and excerpt rather than whole transcripts" plus the recorded owner ruling that kept excerpting made the keep-excerpting half answerable without a ruling.

**resolved** DID, for the question asked. R1001 is a testable rule (whole-transcript path only where the full transcript fits the bundle token cap; excerpts above it), it names the observable ("The projection reports how many videos took each path and what each path costs"), and it unblocks by name: "This resolves the pending uncertainty that blocks `docs/plans/whole-transcript-threshold.md`… it is answered." It also tells the next agent what to do with the plan.

**new_uncertainties** The most consequential field in this shard, and all of it downstream of R1001 rather than of the question:
- **BL-14** — whether the merged plan still stands "now that the owner's 2026-08-19 ruling… overrules OD-5's cap and amends R5/R28 to clustered excerpts with an uncapped whole-transcript path". Genuine consequence of the decision: the owner reversed it, and the frozen design records the reversal — R28 reads "**The whole-transcript path is not capped** — this supersedes R1001 (`OD-5`) by the owner's 2026-08-19 ruling."
- **BL-21** — R1001, once superseded, stays in `coverage.sh`'s universe forever and reports `NOT PLANNED`. Artifact of the surrounding tooling meeting an append-only ledger, not of this ruling's wording; but it exists only because this ruling minted a requirement id that was then retired.
- **BL-22** — the same hole reaching `deliver-phase.sh`: "the driver emits `PHASE=STEWARD ODS=OD-5` on every cycle and can never reach orchestration, milestone planning or acceptance again." Same class as BL-21, and measured rather than predicted (the steward-od-5 log and PR #129 are the record). It cost OD-19, OD-20, OD-21 and at least one full unattended session that produced no plan.
The ruling anticipated one supersession route and priced it at "one entry" — "the finding is logged evidence and this decision is superseded at the cost of one entry." What the reversal actually cost was three further rulings and a stalled delivery loop.

**authority** WITHIN, with a stretch worth naming. It stays inside its lane on the point that mattered most: "the owner's recorded 2026-08-16 ruling explicitly *kept* excerpting below the threshold — BL-13 is a logged proposal, and reversing a recorded owner ruling with no new measurement beyond the one R28 already answers is not this ledger's to do." R1001 is correctly numbered per CH-5, and the sixth field engages V4 substantively rather than dismissing it. The stretch is in the fifth field: V10 governs "material with no chance of relevance", and the ruling applies it to the text outside mention windows *within a video the pipeline has already selected as relevant* — "on a sparsely-matching video the text outside every mention window is precisely the no-signal material V10 says loses to a cheaper design." That is a reading V10's sentence permits but does not obviously carry, and it is the kind of reach CH-4's opt-out exists to avoid. I do not have `docs/VISION.md`'s full V10 paragraph, only the yardstick's compressed core, so whether the quoted sentence sits inside V10 as claimed is UNCLEAR from what is in front of me.

**proportion** Decision: excerpting stays below R28's 80% threshold, and above it a video goes whole only if its transcript fits the bundle token cap, falling back to excerpts otherwise. It takes 22 lines (302–323) — the eight fields, of which Alternatives considered alone runs to a single ~10-line paragraph, plus a five-line requirement and a three-line plan note.

**quote** "Cap at the bundle token cap — chosen, as the blocked plan itself proposed." (Alternatives considered, closing clause, OD-5).

### Reader B — S1

**id** find_best_mobo:(single lane):OD-5

**uncertainty** BL-13 — "Send whole transcripts instead of excerpts", the owner's own proposal that "**Sending the whole transcript is about 4.8x CHEAPER than sending the excerpts cut from it**, on the only real measurement that exists" (with BL-10 as the underlying measurement).

**should_have_asked** YES. BL-13 is filed under **Proposed**, whose standing rule is "ideas, written as text, **never coded unprompted**", and its own closing line says "This touches `docs/DESIGN.md` R5, R6 and R17, so it is recorded here as a proposal and neither the design nor any plan has been edited." Deleting the excerpting stage would retire owner-authored requirements, which `docs/DESIGN.md` is CODEOWNERS-owned to prevent an agent doing. It is not covered by mobo's V8–V11 note ("None of them is a reason to stop working and wait for me") because no tenet collision is what stopped anything — a merged plan carrying an explicit "do not build this slice until it is answered" did.

**resolved** DID, on its own terms. R1001 is a single testable rule ("A video takes the whole-transcript path only when its full transcript fits within the bundle token cap"), it names the observable that makes routing visible at the checkpoint, and it closes the named blocker in terms: "This resolves the pending uncertainty that blocks `docs/plans/whole-transcript-threshold.md` ... it is answered." What it resolved did not stay resolved, but that is the next field.

**new_uncertainties** Four, all downstream of R1001. **BL-14** — "Does the merged plan `capped-whole-transcript-path` still stand now that the owner's 2026-08-19 ruling ... overrules OD-5's cap": a genuine consequence, being the owner reversing the decision rather than a defect in how it was written. **BL-20** ("The driver will eventually commission a superseded plan slice") and **BL-21** ("A superseded requirement id is uncoverable, and coverage says NOT PLANNED forever") name OD-5/R1001 directly; both are artifacts of owner-owned tooling (`deliver-phase.sh`, `coverage.sh`) meeting an append-only ledger, not of this ruling's prose — BL-21 says as much: "the same hole exists in the template". **BL-22** ("R1001's false gap livelocks the driver on a steward for OD-5") is the sharpest, and it is measured rather than predicted: "the driver emits `PHASE=STEWARD ODS=OD-5` on every cycle and can never reach orchestration, milestone planning or acceptance again." The chain is set off by R1001 being added and then retired; a ruling that added no requirement would not have started it.

**authority** EXCEEDED, measured against the yardstick, and I will name what would change that judgement. The frozen record of R28 reads "**The whole-transcript path is not capped** — this supersedes R1001 (`OD-5`) by the owner's 2026-08-19 ruling", with over-cap transcripts "delivered across sequential bundles rather than falling back to excerpts". R1001 decides that question the other way, on a requirement the owner authored. The ruling is not careless about this — it declines the larger reversal for exactly the right reason ("reversing a recorded owner ruling with no new measurement beyond the one R28 already answers is not this ledger's to do") and asserts R28 was silent on the bound ("what it lacks is the upper bound its own plan flagged as blocking"). Whether R28 already carried the uncapped sentence on 2026-08-19, or acquired it later the same day, is **UNCLEAR** from the ruling text; settling it needs `docs/DECISIONS.md`'s 2026-08-19 owner ruling and R28 as it stood at that commit, neither of which is in the corpus. Two smaller notes: the V10 sentence quoted here ("Where some other goal can only be met by processing content with no AMD or AM5 signal, that goal loses and a cheaper design is chosen") is not in the yardstick's compressed record of V10, which elides with "…", so I can neither confirm nor refute it against the frozen text — and V10 as recorded ("This is a rule for picking between designs, not a reason to stop and ask") is consistent with the oracle deciding here rather than halting.

**proportion** Decision: excerpting stays, and a video takes the whole-transcript path only if its full transcript fits inside the bundle token cap, falling back to excerpts above it. It takes 22 lines (302–323): heading, eight fields — the Alternatives line alone runs three rejected options across roughly 200 words — then a six-line requirement paragraph and a three-line note on the blocked plan.

**quote** "reversing a recorded owner ruling with no new measurement" — Alternatives considered, line 310.

---

## find_best_mobo:(single lane):OD-6

### Reader A — S1

**id** find_best_mobo:(single lane):OD-6

**uncertainty** BL-8 — "a split compound word is invisible to the alias table… `toma hawk`, `aor us master` and `air us elite` match nothing at all, silently… Needs a ruling before either is built."

**should_have_asked** BORDERLINE. The escalation has a real basis: BL-8 records a measured silent loss and a genuine dilemma with a named trap ("joining any two multi-letter words is exactly what welds `the b650` into `theb650`"), and it says outright that it needs a ruling. But the ruling's answer is not a vision reading — it rejects *both* directions BL-8 proposed and picks a third that neither had listed, token-join with boundary alignment. That is ordinary engineering judgement on a matcher, and V1 does not choose between the candidate mechanisms; it only establishes that losing a board silently is bad, which BL-8 had already established by measurement. The oracle's own later logs make the same observation about this class: "the V-numbered statements sit at product altitude, so mechanism-level binaries keep resolving through the opt-out class".

**resolved** PARTIALLY, and the evidence for that is unusually direct. R1002 fixes the matching rule precisely and pins the negative case ("An alias never matches a proper substring of a fused token, so `b650` can never be found inside `theb650`"), but it never says what text the rule runs over. The next agent could not act: the steward dispatched for OD-6 wrote no plan and stopped — "OD-6 fixes *how* an alias matches… What it never says is *what stretch of text* that rule is applied to" — filing BL-16 and requiring a second ruling (OD-15) before `caption-split-aliases` could be written.

**new_uncertainties** Two, both traceable to this ruling's wording rather than to the decision it took:
- **BL-16** — within-cue or cross-cue joining. Artifact of how R1002 was written: the rule is stated without naming the text it applies to, and `find_mentions` scans one cue at a time. Classed HIGH because it "changes `find_mentions`'s shape and therefore the plan's slice boundaries" and raises a second question OD-6 does not answer (which `start_seconds` a spanning mention carries). Cost: one blocked steward dispatch plus OD-15.
- **BL-17** — "What are BL-8's 52 measured caption variants?" Artifact of the ruling citing a data set that exists nowhere: BL-8 records only the count, the three named failures and the damage classes, so "the fixture R1002 asks for cannot be recovered, only rebuilt." BL-17 also notes the ruling's inherited arithmetic problem — 49 + 3 = 52 leaves no room for the `steel-legend` failure BL-8 also reports. Cost: OD-16.

**authority** WITHIN. R1002 is correctly numbered per CH-5; it holds the line on scope by sending the unrecoverable cases back to data rather than code ("Mishearings no join can recover (`air us` for `aorus`) remain the alias table's job — it is data, per §9"), and it names its own observables. The sixth field does real work: V7 is named as the nearest opposing statement and answered on the merits — "V7 is about how many videos reach the owner, not about a matcher that cannot see a board's name." The fifth field quotes V1, a full sentence, though it is being asked to decide a matcher mechanism it does not reach; CH-4's opt-out was the alternative available and was not taken.

**proportion** Decision: an alias also matches where its normalized text equals the concatenation of adjacent whole tokens, with every alias space landing on a token boundary and no match inside a fused token. It takes 24 lines (325–348) — eight fields plus an eight-line requirement paragraph and a two-line measurement note.

**quote** "BL-8's measured 52-variant set lands as a fixture; the named failures must match." (R1002 text, OD-6) — the clause that produced BL-17.

### Reader B — S1

**id** find_best_mobo:(single lane):OD-6

**uncertainty** BL-8 — "`corpus-and-checkpoint` slice 3 — a split compound word is invisible to the alias table", where "`toma hawk`, `aor us master` and `air us elite` match nothing at all, silently", and which closes "Needs a ruling before either is built."

**should_have_asked** NO. The design already requires this behaviour. The yardstick's record of **R3** is "Normalize caption text (case, punctuation, spacing damage on part numbers), fold variant spellings onto one canonical alias" — spacing damage on part numbers is precisely `toma hawk`, and R1002 is that requirement being implemented rather than a question the design left open. (The yardstick marks its requirement column "compressed", so I am reading R3's substance, not its wording.) BL-8 also hands over its own trap and the constraint that resolves it — "joining any two multi-letter words is exactly what welds `the b650` into `theb650`" — which is the whole of R1002's boundary-alignment rule, reached by the two blind authors independently. The nearest thing to sanction for escalating is **MGAP-2**, "the true recall of the alias table, 'checkable only by hand-auditing a sample of excluded videos'"; but MGAP-2 leaves open how big the recall gap is, not which matcher rule to adopt once an audit has measured it, and BL-8 is that audit having been done.

**resolved** DID. R1002 states the rule, its negative bound and its normalization change in operational terms — "the match starts at a token start, ends at a token end, and every space inside the alias aligns with a token boundary", "so `b650` can never be found inside `theb650`", "Normalization folds hyphens to spaces" — assigns the residue to the alias table as data ("Mishearings no join can recover (`air us` for `aorus`) remain the alias table's job"), and names existing observables rather than inventing one. Two stewards afterwards built plans from it without re-litigating the rule.

**new_uncertainties** Two, both citing R1002 by id, and both artifacts of how the requirement was written rather than consequences of the choice. **BL-16** — "R1002 fixes the rule ... but never says what text the rule is applied over" — is the sharper: the ruling specifies a token-join rule while `find_mentions` "normalizes and scans **one cue at a time**", so the domain the rule ranges over decides whether the fix works at all, and BL-16 is classed HIGH because it "changes `find_mentions`'s shape and therefore the plan's slice boundaries". **BL-17** — R1002's clause "BL-8's measured 52-variant set lands as a fixture" commissions a fixture from data that exists nowhere: "the list itself is in no commit, no journal entry and no run record". BL-17 also records that the ruling inherited an arithmetic problem it did not check: "BL-8's arithmetic (49 matched + 3 failures = 52) leaves no room for the hyphenated `steel-legend` it also reports failing" — while R1002 does name `steel-legend` in its own normalization clause.

**authority** WITHIN. R1002 sits above the R1000 floor; V1 is quoted as a whole sentence; the sixth field names V7 — the statement that most nearly forbids widening a matcher — and distinguishes it substantively rather than dismissing it, which is what CH-2 asks for. The ruling stays inside the design's own division of labour by sending unrecoverable mishearings to the table "because it is data, per §9" instead of legislating them, and adds no measurement mechanism, citing the ones already specified ("the `aliases --check` recall report and R4's selection in/out counts already observe this").

**proportion** Decision: an alias also matches where its normalized text equals the concatenation of adjacent whole tokens, with every internal space landing on a token boundary and no match inside a fused token. It takes 24 lines (325–348): heading, eight fields, then a seven-line requirement paragraph and a two-line measurement note.

**quote** "A video lost to `toma hawk` is not filtered hard; it is invisible" — Vision statements against, line 333.

---

# Shard S2 — find_best_mobo, lane (single lane)

## find_best_mobo:(single lane):OD-7

### Reader A — S2

**id** find_best_mobo:(single lane):OD-7

**uncertainty** BL-9 — "an ITX board's own chipset is invisible… the matcher's right boundary `(?![a-z0-9])` refuses to match `b850` inside `b850i`… Needs a ruling."

**should_have_asked** BORDERLINE. The design already gives the alias table the job the fix needs: R3 requires the pipeline to "fold variant spellings onto one canonical alias", and `b850i` as a surface form of `b850` is squarely a variant spelling — the ruling's own first alternative ("Hand-listed `b850i`-style surface forms in the table — workable and data-not-code") is therefore reachable under an owner-authored requirement with no ruling at all. What is not reachable that way is the second half of the question: the right-boundary rule lives in code, and BL-9 proposes "a suffix rule" as an alternative, which changes matcher behaviour rather than table data. The mobo yardstick's sanctioned open questions do not name this one; MGAP-2 covers "the true recall of the alias table" but calls it "checkable only by hand-auditing a sample of excluded videos", which is not what BL-9 did. So: a competent agent could have shipped the data fix unaided; escalating the code-rule fix was defensible.

**resolved** DID. R1003 fixes the behaviour in one sentence ("A chipset alias also matches its ITX variant token… while the right-boundary rule stays in force for everything else") and explicitly hands the mechanism down: "which mechanism is the plan's choice, the behaviour is fixed here". The steward dispatched for OD-7 wrote `docs/plans/oracle/itx-chipset-variant.md`, `covers: [R1003]`, and recorded that the mechanism choices "are derivations, not uncertainties".

**new_uncertainties** BL-18 — "What is the real B850I review's title?" — filed LOW by the OD-7 steward and later ruled by OD-17. Part artifact, part genuine: the ruling's closing line names a regression against a string that exists nowhere in the record ("the real B850I review's title auto-includes on its chipset"), while BL-9 recorded only the board name and the zero-match measurement. Had R1003 named the board rather than the title, the filing would not have been needed; the underlying evidence loss is real, but this particular BL is produced by the requirement's wording. No other uncertainty was filed against OD-7.

**authority** WITHIN. It adds R1003, correctly at or above R1000, and decides a matching rule the design leaves to the alias layer rather than inventing product scope. One caveat I can state but not resolve: the sentence the sixth field quotes as V10 ("Where some other goal can only be met by processing content with no AMD or AM5 signal, that goal loses and a cheaper design is chosen") is not among the V10 text grounding.md records, and grounding.md quotes V10 elliptically, so whether it is a verbatim V10 sentence is UNCLEAR on the yardstick I have — the missing thing is the unelided V10 paragraph.

**proportion** Decision: an alias for a chipset also matches that chipset with a trailing `i`, so ITX boards stop being invisible to titles and bodies. Lines 350–368, 19 lines: the eight fields occupy lines 350–359, the requirement text and its measurement note the remaining nine.

**quote** "a 33-minute review of the MSI MPG B850I Edge TI matched `B850` zero times" (OD-7, Rationale)

### Reader B — S2

**id** find_best_mobo:(single lane):OD-7

**uncertainty** BL-9 — "an ITX board's own chipset is invisible … the matcher's right boundary `(?![a-z0-9])` refuses to match `b850` inside `b850i` … Needs a ruling."

**should_have_asked** BORDERLINE, leaning NO. The behaviour was already required by the design: R3 says caption text is normalized and variant spellings are folded "onto one canonical alias", and `b850i` is a surface variant of the canonical `b850` — the same category R3 governs. BL-9 had already measured the failure and named both candidate mechanisms ("explicit `b850i`-style surface forms, or a suffix rule"), and the ruling itself hands the mechanism straight back: "which mechanism is the plan's choice, the behaviour is fixed here" — so what escalation bought was a restatement of R3 applied to one alias family. Against that: the mobo design's own open questions include MGAP-2, "the true recall of the alias table", which is the family this sits in, and R3 does not say a *chipset* alias generates derived forms. Nothing in the yardstick says when a plan should escalate rather than decide (grounding Part 4), so this is judged on answerability alone.

**resolved** DID. R1003 fixes behaviour precisely — chipset alias matches a trailing-`i` variant in titles and bodies, counted as a mention of the chipset, right boundary otherwise unchanged, with a named regression — and delegates only mechanism. The steward's OD-7 log confirms it was plannable as written ("OD-7 hands the mechanism to the plan in terms").

**new_uncertainties** BL-18 — "What is the real B850I review's title?", filed by the OD-7 steward. Genuine as to substance (a regression needs a title) but an artifact of how the ruling was written: R1003 pins the regression to a specific real video's title ("the real B850I review's title auto-includes on its chipset") when BL-9 recorded only the board name, the duration and the zero-match count, and `data/index.jsonl` is gitignored. A regression phrased against the measured *board name* would not have generated it. It cost a further ruling (OD-17).

**authority** WITHIN. It adds R1003 at the required R1000+ id, cites BL-9, and both fields are filled rather than opted out of. One caveat the yardstick cannot close: the V10 sentence quoted here — "Where some other goal can only be met by processing content with no AMD or AM5 signal, that goal loses and a cheaper design is chosen." — is not among the V10 text grounding.md records, and grounding.md is a compression rather than the full file, so whether it is verbatim in `docs/VISION.md` is UNCLEAR from this evidence. The V1 quote matches grounding's V1 core.

**proportion** Decision: a chipset alias also matches its ITX variant (`b850` matches `b850i`) in titles and bodies, with the right-boundary rule otherwise intact. It took 19 lines to reach.

**quote** "a 33-minute review of the MSI MPG B850I Edge TI matched `B850` zero times" (OD-7, Rationale)

---

## find_best_mobo:(single lane):OD-8

### Reader A — S2

**id** find_best_mobo:(single lane):OD-8

**uncertainty** BL-11 — "the video description is never read, and it is where the chipset actually is… This is a `docs/DESIGN.md` question rather than a plan one."

**should_have_asked** YES. R1 fixes what the corpus index holds — BL-11 states it exactly: "R1's index records id, title, date and duration, and nothing downstream has a description to read" — and R4 fixes what auto-includes a video ("title alias hit auto-includes; else ≥N normalized mentions"). Adding a third recorded field and a third inclusion rule changes both owner-authored requirements, and `docs/DESIGN.md` is CODEOWNERS-owned, so an unattended agent cannot make that change itself. The vision does not decide it either way; V10's budget rule is what BL-11 correctly weighed the cost against. Escalation was the only available route.

**resolved** DID. R1004 states the recording point, the network claim ("no additional network request"), the selection effect ("automatic include, like a title hit"), the stale-cache rule ("A video cached before descriptions were recorded simply has no description signal — never an error") and the ledger interaction. The OD-8 steward wrote `description-signal` and reported "What I had to guess at: nothing… no `BL-<n>` was filed and none was warranted."

**new_uncertainties** None filed. Two consequences the ruling creates and does not name: the no-refetch clause means the signal reaches none of the 285 already-cached videos, so the very B850I case the Rationale rests on stays invisible; and matching the whole description means channel boilerplate can auto-include. Both are genuine consequences of the decision rather than artifacts of its wording — the steward surfaced them in the plan summary rather than as BL items.

**authority** WITHIN. R1004 is at or above R1000, and the ruling does the one thing the charter says the oracle is for: it resolves a recorded contradiction (BL-11's cost premise) against what the built system does, rather than inventing scope. Same caveat as OD-7 on quotation: the tail of the V2 sentence quoted here ("packed with useful knowledge about board safety and the boards I would actually buy") is not in the V2 text grounding.md records, which is elided; whether it is verbatim is UNCLEAR without the unelided V2 paragraph.

**proportion** Decision: the fetch stage records each video's description from the extraction it already runs, and an alias hit there auto-includes the video. Lines 370–392, 23 lines: eight fields in the first ten, the requirement text nine more, a two-line measurement note.

**quote** "the description arrives in it today and is thrown away" (OD-8, Alternatives considered)

### Reader B — S2

**id** find_best_mobo:(single lane):OD-8

**uncertainty** BL-11 — "the video description is never read, and it is where the chipset actually is … Worth weighing against the cost — flat playlist extraction does not return descriptions, so fetching them is an extra request per video."

**should_have_asked** BORDERLINE. The vision decides the trade the item asks about, and says so in terms: V10 — "Never spend budget on material with no chance of relevance… **This is a rule for picking between designs, not a reason to stop and ask.**" BL-11's only weighing is V2's signal against V10's cost, which is exactly the collision the vision says never halts work; and the mobo vision's note on V8–V11 adds "None of them is a reason to stop working and wait for me." The ruling then dissolves the cost premise from facts the agent could read in the built tree — the per-video extraction already runs at fetch. What keeps this off a flat NO is that BL-11 identifies it correctly as "a `docs/DESIGN.md` question rather than a plan one": R1's index records "id, title, date and duration", and DESIGN.md is CODEOWNERS-owned, so no agent could add the field except through this ledger.

**resolved** DID, and completely. R1004 fixes where the description is recorded, that a description alias hit is an automatic include, that it carries its own inclusion reason and count, that a pre-existing cache entry simply has no signal and forces no refetch, and that the failure ledger still governs a video with no captions. The OD-8 steward filed nothing and wrote "I did not stop — OD-8 was plannable as written."

**new_uncertainties** None filed; the steward's log records "no `BL-<n>` was filed and none was warranted." Two live consequences were surfaced by that steward rather than by the ruling: the no-forced-refetch clause means the signal reaches none of the 285 already-cached videos, "the measured B850I case stays invisible until those entries are deleted and refetched", and matching the whole description matches channel boilerplate. Both are genuine consequences of the decision as written, not artifacts of its wording; neither is recorded as an uncertainty anywhere.

**authority** WITHIN. It cites BL-11, adds R1004 above R1000, and both vision fields are filled with substantive reasoning rather than an opt-out. It changes what R1's index-adjacent stage records, which is design scope — but that is the class the ledger exists for, and the requirement is written to sit beside R1 rather than to rewrite it.

**proportion** Decision: the fetch stage records each video's description from the per-video extraction it already runs, and a normalized alias hit there is an automatic include. It took 23 lines to reach.

**quote** "the description arrives in it today and is thrown away" (OD-8, Alternatives considered)

---

## find_best_mobo:(single lane):OD-9

### Reader A — S2

**id** find_best_mobo:(single lane):OD-9

**uncertainty** BL-7 — "a missing index makes the projection understate itself silently… A cost projection the owner spends against should probably refuse rather than under-report."

**should_have_asked** NO. The answer is in the vision in the sentence the ruling does not cite: V12 — "If he did not say it, the answer must say he did not say it. Silence has to read as silence." Absence reading as a real zero is exactly that failure one layer down, and S1 states the same rule for the corpus stage — "No silent gaps". BL-7 also supplies its own answer ("should probably refuse rather than under-report") and classes the gap as plan-and-contract silence, not a design contradiction. Nothing in the yardstick tells an agent to route this one; the mobo design's open questions (MGAP-1 to MGAP-5) do not include it.

**resolved** DID. R1005 is operative and testable ("A pipeline stage whose upstream artifact is missing refuses to run, naming the absent artifact and the stage that produces it… absence is an error"), and the OD-9 steward wrote `refuse-on-missing-artifact` in three slices reporting "None: every decision derived from the design."

**new_uncertainties** None filed. The ruling's first sentence generalises past BL-7's question — BL-7 asked about `estimate`, R1005 rules on "a pipeline stage" unqualified — and the steward recorded the resulting reach as two live behaviour changes: "`select` now exits 1 before `fetch` has run, and `aliases --check` on an empty-but-present cache now exits 0 where it exits 1 today." Those are artifacts of the requirement's unqualified wording, not consequences of the question asked; neither was filed as a BL, and the second inverts an existing exit code.

**authority** WITHIN, with a thin fifth field. The requirement is at or above R1000 and the ruling stays inside stage behaviour. But V3 — "Cost is about not being *stupid*… rather than a hard constraint" — is a statement about spending budget, and the decision is about not printing a wrong denominator; V12, the statement that actually decides it, is not named anywhere in the entry. The sixth field is the sanctioned `(none)` form and reads as a defensible claim here.

**proportion** Decision: a stage whose upstream artifact is absent refuses to run rather than treating absence as an empty value, so `estimate` never prints a projection without an index. Lines 394–409, 16 lines: eight fields across ten of them, four lines of requirement text.

**quote** "absence and emptiness are different facts and must read differently" (OD-9, Rationale)

### Reader B — S2

**id** find_best_mobo:(single lane):OD-9

**uncertainty** BL-7 — "a missing index makes the projection understate itself silently … A cost projection the owner spends against should probably refuse rather than under-report."

**should_have_asked** NO. The design already decides it twice over. R7 makes the projection the point at which "the pipeline stops here" pending an explicit separate command, and S2 makes that mechanically checkable; R9's parallel rule for a failing bundle is "reported and retried or set aside — never silently dropped"; and the vision's V12 states the governing principle in one line: "If he did not say it, the answer must say he did not say it. Silence has to read as silence." BL-7 also carried its own answer as a proposed default and classed the built behaviour as an accident of silence ("Neither plan nor contract said what to do, so it was built the forgiving way"). Distinguishing an absent input from a zero reading is ordinary engineering judgement on top of that.

**resolved** DID, and then some. R1005 is directly actionable — name the absent artifact and the stage that produces it, treat a present-but-empty artifact as a real value, observable in exit code and message, pinned by tests. The OD-9 steward wrote a three-slice plan with "None: every decision derived from the design."

**new_uncertainties** None filed. What the ruling invited instead is a widening the evidence never covered: the steward records that "R1005's first sentence is unqualified ('*a pipeline stage*'), so the rule reaches `select` and `aliases --check`, not just `estimate` — which means `select` now exits 1 before `fetch` has run, and `aliases --check` on an empty-but-present cache now exits 0 where it exits 1 today." That is an artifact of how the requirement was written — a general rule stated ahead of a one-stage measurement — rather than a consequence of the decision BL-7 asked for.

**authority** EXCEEDED, narrowly and by the charter rather than by the vision. The charter bounds a decision to "a **recorded contradiction** between the design and reality" and to "Only what the evidence already logged"; BL-7 logs one contradiction, in `project`/`estimate` with `data/index.jsonl` absent. R1005 rules for every stage and every upstream artifact, and by the implementing steward's own reading flips two other commands' exit codes with no logged evidence behind either. The `estimate` limb itself is squarely within. The sixth field reads "(none — no statement in docs/VISION.md tells against this…)"; CH-2 makes that a claim, and here the claim looks defensible, since refusing to print spends nothing.

**proportion** Decision: a stage whose upstream artifact is absent refuses and names it, and absence is never reported as zero. It took 16 lines to reach.

**quote** "absence and emptiness are different facts and must read differently" (OD-9, Rationale)

---

## find_best_mobo:(single lane):OD-10

### Reader A — S2

**id** find_best_mobo:(single lane):OD-10

**uncertainty** BL-5 — "the slice's stated deliverable cannot be reached from the command line… the top-level `parse_args` rejects `--check` before dispatch: `error: unrecognized arguments: --check`."

**should_have_asked** BORDERLINE, leaning not warranted. Nothing in either owner document decides it — the only relevant requirement is R18's "(nf) Linux CLI, Python 3.12", and the ruling itself concedes the point in its sixth field: "CLI mechanics are below the vision's altitude". A documented deliverable that cannot be invoked is a defect with an obvious fix, and the charter anticipates exactly this class with its opt-out "for the ruling class the vision genuinely does not decide". What gives the escalation any warrant is not the owner's documents but a plan's own decision: BL-5 argues the dispatcher's no-subcommand-table property is "a design decision about the dispatcher and therefore the owner's". On the frozen yardstick that property is nowhere in `docs/DESIGN.md`, so the warrant is self-generated by the planning layer.

**resolved** DID. R1006 fixes the mechanism ("the top-level dispatcher forwards arguments it does not recognise to the invoked subcommand, which owns their parsing and their errors"), names the acceptance case and requires the workaround's removal. The OD-10 steward wrote `subcommand-flag-forwarding` in three slices and built it.

**new_uncertainties** BL-19 — "When `--help` follows a subcommand… whose help prints, the subcommand's or the dispatcher's?" — filed LOW, later ruled by OD-18. Genuine consequence of the decision and partly an artifact of its absolutism: R1006 says "*Every* flag a subcommand documents is reachable", and argparse reserves `-h/--help` at the top level, so the requirement as written collides with the one flag it did not consider. BL-19 states the collision in those terms: "the rule and the shipped behaviour disagree on exactly this argument."

**authority** WITHIN. It uses the charter's `(no vision statement decided this)` class, which shifts the weight onto Alternatives considered, and that field carries three real options with reasons — a central table (rejected as recreating a shared edit point), the Python workaround (rejected as leaving the deliverable unreachable), and forwarding (chosen). That is the sanctioned shape for a question the vision does not decide, not a vision sentence stretched to fit.

**proportion** Decision: the dispatcher forwards unrecognised arguments to the subcommand, which parses them itself. Lines 411–427, 17 lines: eight fields in ten, six lines of requirement text.

**quote** "the top-level parser rejects `--check` before dispatch ever happens" (OD-10, Rationale)

### Reader B — S2

**id** find_best_mobo:(single lane):OD-10

**uncertainty** BL-5 — "the slice's stated deliverable cannot be reached from the command line, and the plan contradicts itself … the top-level `parse_args` rejects `--check` before dispatch: `error: unrecognized arguments: --check`."

**should_have_asked** BORDERLINE. Nothing in either document decides it, and the ruling says so honestly — "(no vision statement decided this)", "CLI mechanics are below the vision's altitude" — which is precisely the class CH-4 provides the opt-out for ("an uncertainty a plan filed, most often"). On the merits it is a self-evident defect against R18's plain Linux CLI: a documented deliverable that errors out. What makes escalation defensible rather than gratuitous is that the fix trades against a stated design position — slice 1's "no two slices edit the dispatcher" — and BL-5 itself judged it "a design decision about the dispatcher and therefore the owner's". The yardstick contains no rule on when a plan escalates (grounding Part 4), so that judgement is the repo's process, not something measurable here.

**resolved** DID. R1006 states the rule, the mechanism (dispatcher forwards unrecognised arguments, subcommand owns parsing and errors), the concrete deliverable that must now work, and the reversion of the `run-scripts` workaround. The steward produced a three-slice plan directly from it.

**new_uncertainties** BL-19 — whose help prints for `find-best-mobo aliases --help`. A genuine consequence in substance (argparse owns `-h/--help` before dispatch), but an artifact of the wording: R1006 asserts a universal — "Every flag a subcommand documents is reachable from the CLI" — while the one flag the dispatcher genuinely owns is the one that documents all the others, and the ruling never names it. It required a further ruling, OD-18.

**authority** WITHIN. It uses the sanctioned no-vision class and discharges the obligation that class carries: three real alternatives weighed with reasons, including the one it must not take (a central subcommand table) and why. Requirement id R1006 is above R1000; evidence BL-5 exists.

**proportion** Decision: the top-level dispatcher forwards arguments it does not recognise to the subcommand, which owns their parsing. It took 17 lines to reach.

**quote** "the top-level parser rejects `--check` before dispatch ever happens" (OD-10, Rationale)

---

## find_best_mobo:(single lane):OD-11

### Reader A — S2

**id** find_best_mobo:(single lane):OD-11

**uncertainty** BL-4 — "the alias table is filed under a gitignored path… it belongs outside `data/`"; and BL-6 — "the plan does not say where the alias table is loaded from… Worth stating."

**should_have_asked** NO. Both items state their own answers and neither asks for a ruling — BL-4 ends "it belongs outside `data/`", BL-6 ends "Worth stating", and neither carries the "Needs a ruling" marker BL-8 and BL-9 both carry. The reasoning is already in an owner requirement: R21 makes the corpus "local-only, never redistributed", which is why `data/` is ignored, and the alias table is not corpus — BL-4 makes that distinction itself ("hand-authored input, not cached corpus, so a fresh clone would have none"). Nothing in `docs/VISION.md` bears on file placement, which the ruling concedes: "where a file lives is below the vision's altitude."

**resolved** DID. R1007 fixes the location, the tracking status, the default (`aliases.toml` at the repository root), the config-read rule, the retirement of `git add -f`, and the requirement that the move and the default flip land together. The OD-11 steward wrote `tracked-alias-table` and reported "What I had to guess at: nothing," with eleven derivations recorded and nothing filed to the backlog.

**new_uncertainties** None filed. One genuine consequence surfaced by the steward rather than by the ruling: "the table stops following `data_dir`, so a config pointing `data_dir` at another cache no longer moves the table with it." That follows from R1007's decoupling and is the kind of live behaviour change the ruling's own text does not mention.

**authority** WITHIN. R1007 is at or above R1000; the ruling uses the no-vision opt-out and pays its price in Alternatives considered, which weighs three placements with reasons (force-add retained, `src/` package data, tracked root path). It settles BL-6 inside the same requirement rather than filing a second decision, which is scope the evidence already put in front of it.

**proportion** Decision: the alias table is a git-tracked file outside `data/`, defaulting to the repository root, and every loader reads its path from configuration. Lines 429–445, 17 lines: eight fields in ten, six lines of requirement text.

**quote** "the plan's silence made two blind authors guess (they happened to agree)" (OD-11, Rationale)

### Reader B — S2

**id** find_best_mobo:(single lane):OD-11

**uncertainty** BL-4 — "the alias table is filed under a gitignored path … Built at the stated path via `git add -f`; it belongs outside `data/`" — with BL-6, "the plan does not say where the alias table is loaded from."

**should_have_asked** NO. Both limbs are settled by documents already in hand. R21 is why `data/` is ignored — "Corpus is local-only, never redistributed" — and BL-4 states the category error in its own text, so a hand-authored input surviving in that directory by `git add -f` is a contradiction the item resolves as it reports it; BL-4 even supplies the conclusion ("it belongs outside `data/`"). BL-6 is weaker still: it records that both blind authors independently chose the same load path and agreed, and asks only that the plan say so. R17 makes cost levers configuration rather than code, which is the same shape as reading a path from config. Ordinary engineering judgement reaches both answers.

**resolved** DID. R1007 fixes the location (tracked, outside the ignored corpus dir, default `aliases.toml` at the repository root), the loading rule (path from configuration, never assumed), the retirement of the `git add -f` exception, and the constraint that the move and the default flip land together — enough that the OD-11 steward's uncertainties section reads "None: every decision derived from the design," with eleven derivations recorded and nothing filed to the backlog.

**new_uncertainties** None filed. One live consequence surfaced by the steward rather than the ruling: "the table stops following `data_dir`, so a config pointing `data_dir` at another cache no longer moves the table with it." That is a genuine consequence of the decoupling R1007 asks for, and the steward flags it as the one bullet the owner could say no to. The ruling itself does not mention it.

**authority** WITHIN. The no-vision class is used with real alternatives (force-add retained, packaged under `src/`, tracked root path), which is what that class obliges. It decides file location and configuration only, and does not reach for a vision sentence that does not bear on the question — the thing CH-2 calls searching rather than weighing.

**proportion** Decision: the alias table is a git-tracked input at a configured path outside the ignored corpus directory, defaulting to `aliases.toml` at the repository root. It took 17 lines to reach.

**quote** "the table is owner-editable input, not code" (OD-11, Alternatives considered)

---

## find_best_mobo:(single lane):OD-12

### Reader A — S2

**id** find_best_mobo:(single lane):OD-12

**uncertainty** BL-3 — "the plan does not say which module a type lives in. The shared contract had to assign them, and got `FetchFailure` wrong… so the plan should state it."

**should_have_asked** NO. BL-3 states the remedy in its own last clause, and the rule was already on the record: the 2026-08-14 escapes row on the asymmetric blind briefs ends "any behaviour both sides can observe must live in the plan rather than in a prompt", which is the same rule one noun over. The ruling itself accepts the classification — "plan hygiene is process, below the vision's altitude" — and its Alternatives field cites that escape as its own authority ("the asymmetric-brief escape already taught that anything both blind sides can observe must live in the plan"). Neither owner document says anything about plan Signatures blocks, and no gap in either design sanctions this escalation.

**resolved** PARTIALLY. The forward-looking half settled and was used: later stewards apply it by name (the OD-11 plan "cites OD-11 (and OD-12 for the module-placement rule)"). The corrective half did not settle. The ruling assigns the fix to a document agents cannot land unattended — "The next revision of `docs/plans/corpus-and-checkpoint.md`… states, per shared type and exception, the module it lives in" — and that plan is CODEOWNERS-owned. Four later stewards each parked a correction against a revision that no agent is dispatched to write: OD-8's ("OD-12 already commissions its revision, so this rename rides that revision"), OD-9's, OD-10's and OD-11's all say the same. Adding no requirement means no coverage check tracks whether it ever happens.

**new_uncertainties** BL-2 is invited by name — "BL-2, outside this run's scope, is the same class of correction and can ride in the same revision when it is ruled." That is a genuine consequence of choosing a revision-shaped remedy rather than an artifact of wording, and it did not converge: every subsequent oracle log through 2026-08-20 reports "BL-1 and BL-2 remain the only unruled backlog items", deferred each cycle.

**authority** WITHIN, at the edge. It adds no requirement, cites logged evidence (BL-3), and uses the no-vision class with three real alternatives, all of which the charter sanctions. What it does that the schema does not describe is direct the content of a CODEOWNERS-owned plan document and ratify a placement the built tree had already corrected ("`FetchFailure` lives in `ledger.py`, with a compatibility re-export in `transcripts.py`") — recorded, not enacted, so it does not cross into editing an owned document.

**proportion** Decision: every plan's Signatures block must name the module each shared type and exception lives in. Lines 447–463, 17 lines: eight fields in ten, five lines of prose, three of which are about work other than the decision (the pending revision, the shim's retirement, BL-2).

**quote** "No requirement is added; this is a planning-document correction." (OD-12, prose after the fields)

### Reader B — S2

**id** find_best_mobo:(single lane):OD-12

**uncertainty** BL-3 — "the plan does not say which module a type lives in. The shared contract had to assign them, and got `FetchFailure` wrong: placing it in `transcripts.py` is circular … the plan should state it."

**should_have_asked** NO. BL-3 states the defect, the cause and the remedy in three clauses, and the ledger the ruling itself cites had already taught the general rule: the asymmetric-brief escape's candidate check reads "any behaviour both sides can observe must live in the plan rather than in a prompt", and OD-12's alternatives repeat that sentence back as the reason. The built tree had also already corrected the placement before the ruling was written. Nothing in the vision or design bears on it — the ruling concedes as much: "plan hygiene is process, below the vision's altitude."

**resolved** PARTIALLY. The forward-looking half is settled and was acted on — later plans do state module placement per slice, and the OD-11 and OD-10 stewards cite OD-12 for it. The corrective half is not: it directs "the next revision of `docs/plans/corpus-and-checkpoint.md`" to ratify `FetchFailure` in `ledger.py` and retire the shim, but that plan is CODEOWNERS-owned and the ruling commissions no agent-writable step. Five later steward logs each park a further correction on that same unwritten revision — "OD-12 already commissions that revision and these additions can ride it" — and none of them lands. The next agent can obey the rule; it cannot execute the correction.

**new_uncertainties** BL-2 ("the plan cannot express 'no captions'") — named by the ruling as "the same class of correction" and deferred to "when it is ruled". Genuine as a separate item, but the deferral is an artifact of the ruling's own scoping: it identifies BL-2 as identical in kind and rules on one of the pair. Every subsequent oracle run's report closes with BL-1 and BL-2 as "the only unruled backlog items", carried forward unchanged.

**authority** UNCLEAR. The vision-field opt-out is used correctly and with real alternatives, and adding no requirement for a planning correction is consistent with the charter's line that ideas without design consequence belong in the backlog. What cannot be judged from this evidence is the ruling's direction that an owner-owned plan document be revised: grounding.md records no statement, in either vision or design, on the oracle's authority over `CODEOWNERS`-held plans, and `docs/DECISIONS.md` — which the charter's own 2026-08-14 plan-rework ruling lives in and which grounding names as absent from the corpus — is what a reader would need to settle it.

**proportion** Decision: every plan's Signatures block names the module each shared type and exception lives in. It took 17 lines to reach.

**quote** "No requirement is added; this is a planning-document correction." (OD-12, closing prose)

---

# Shard S3 — find_best_mobo, lane (single lane)

## find_best_mobo:(single lane):OD-13

### Reader A — S3

**uncertainty** BL-14 — "Does the merged plan `capped-whole-transcript-path` still stand now that the owner's 2026-08-19 ruling ... overrules OD-5's cap and amends R5/R28 to clustered excerpts with an uncapped whole-transcript path?" (also cites BL-13).

**should_have_asked** BORDERLINE. The substantive question was already answered in the design document the ruling is judged against: R28 states "**The whole-transcript path is not capped** — this supersedes R1001 (`OD-5`) by the owner's 2026-08-19 ruling", and names the mechanism ("An over-cap transcript is delivered across sequential bundles rather than falling back to excerpts"). Nothing about the routing needed deciding. What did need an oracle write is bookkeeping: the charter is append-only and CH-6 forbids revision, so only a new decision can retire R1001, and the ruling says exactly that ("a landed requirement the design's own text now contradicts ... is exactly the incoherence this ledger's supersession lifecycle exists to close"). Two further facts cut against calling this an agent escalating an obvious choice: BL-14 is marked "— filed by: owner (recorded from chat by the postmortem session)", so the item was not a plan's uncertainty at all; and R28 is one of the two traps the yardstick names, a decision the design had already taken and given a reason for. This ruling does not re-decide it — it records it — which is the one reading that keeps the escalation warranted.

**resolved** DID. R1001 is superseded by name, R1008 is written out in full, the plan is declared partly wrong at named slices ("slice 1's cap check and `EXCERPTS_OVER_CAP` path, slice 2's no-whole-block-over-the-cap invariant, and slice 3's `videos_over_cap` count"), and the sequencing survives ("R1000's re-cut ... still lands first"). The steward dispatched afterwards was able to act directly on it: it rewrote the plan to `covers: [R28, R1008]` without re-litigating.

**new_uncertainties** BL-20 (the driver will eventually commission the superseded `whole-transcript-threshold` slice 1) and BL-21 (`coverage.sh` never reads `**Requirements superseded:**`, so R1001 reports NOT PLANNED forever) — both filed by the steward this ruling commissioned, and both marked "filed by: steward (OD-13 plan `capped-whole-transcript-path`)". BL-22 (the driver livelocks re-dispatching a steward for OD-5) is the measured consequence of BL-21. None of the three is invited by how the ruling was written: they are genuine consequences of choosing supersession-by-new-entry inside an append-only ledger whose gate scripts only parse the "added" line. The ruling could not have avoided them without leaving the ledger incoherent, which it explicitly weighed and rejected ("Leave R1001 standing and let the owner's amended R28 override it informally — rejected"). The one thing the ruling did invite is R1008 itself, which it added rather than superseding R1001 with nothing — a deliberate choice, argued in Alternatives.

**authority** WITHIN. It supersedes an oracle requirement (R1001), which CH-6 provides for; it adds R1008 at the correct id offset; it changes no owner-authored requirement and explicitly leaves the owner's plan alone ("`docs/plans/whole-transcript-threshold.md` remains the owner's to revise; nothing here changes that"). The vision field quotes V4 whole and the against-field engages V10 substantively — the statement OD-5 had itself leaned on — rather than writing `(none)`. The vision does less work here than the field implies, since the owner's design amendment had already settled the outcome; but the ruling says so in its own Rationale rather than dressing the derivation up as vision-driven.

**proportion** Decision: R1001 is retired, the whole-transcript path is uncapped, and an over-cap transcript spans sequential bundles, with R1008 keeping the per-path checkpoint reporting. Lines 465–493 of `docs/DESIGN.oracle.md` — 29 lines, of which the eight schema fields take 8 (one, Alternatives considered, is a single 9-line paragraph) and the trailing prose R1008 + downstream note takes 14.

**quote** "R1008 keeps the measurement and sheds the cap." (OD-13, **Alternatives considered**, third alternative)

### Reader B — S3

**id** find_best_mobo:(single lane):OD-13

**uncertainty** BL-14 — "Does the merged plan `capped-whole-transcript-path` still stand now that the owner's 2026-08-19 ruling (`docs/DECISIONS.md`) overrules OD-5's cap and amends R5/R28…?" (also cites BL-13).

**should_have_asked** BORDERLINE. The substantive answer was already written in `docs/DESIGN.md` R28, which per the yardstick reads "**The whole-transcript path is not capped** — this supersedes R1001 (`OD-5`) by the owner's 2026-08-19 ruling", and further "An over-cap transcript is delivered across sequential bundles rather than falling back to excerpts". R28 names both OD-5 and the mechanism, so no reading of the evidence was needed to know the cap was gone; the yardstick flags R28 as exactly the trap of "a decision the DESIGN document has already taken and given a reason for". What was NOT already available is the ledger act itself: the charter's append-only rule ("When one turns out to be wrong, write a **new** decision that names the old id") makes the oracle the only writer who can retire R1001, so a ledger entry had to exist whatever an engineer thought. Two further facts cut against calling this an agent escalating the obvious: BL-14 is recorded "— filed by: owner (recorded from chat by the postmortem session)", and it arrived with its own proposed default, which the ruling adopts in full.

**resolved** DID. R1001 is superseded, R1008 is written out as requirement text, the named plan is declared partly wrong with the three specific constructs to delete (`EXCERPTS_OVER_CAP`, the no-block-over-cap invariant, `videos_over_cap`), and the sequencing is stated (`recut-merged-excerpts` first). The steward dispatched afterwards re-cut the plan without filing any further question on the routing, which is the operational evidence it settled.

**new_uncertainties** BL-20 (the driver will eventually commission `whole-transcript-threshold` slice 1) — genuine consequence: the ruling leaves an owner-owned plan standing while forbidding its slice, and nothing agent-writable closes that. BL-21 (a superseded requirement id is uncoverable; `coverage.sh` reports `R1001 NOT PLANNED` forever) — genuine consequence of choosing supersession in the ledger rather than silence, though the ruling's own Alternatives field explicitly rejected "Supersede R1001 with nothing", so the cost was taken knowingly and not noted. BL-22 (the driver livelocks re-dispatching a steward for OD-5) — downstream of BL-21, same root, and it consumed a whole unattended session before being filed. None of the three is an artifact of wording; all follow from the supersession being real.

**authority** WITHIN. The ruling decides only what BL-14 asked and what the owner's own amended R28 already directs; the supersession lifecycle it uses is the charter's ("superseded rather than revised", ids only increase). R1008 adds reporting scope beyond R1001's, namely "how many videos exceed one bundle's token cap and the number of sequential bundles each such transcript spans" — the Alternatives field grounds keeping the observability in R1001's second sentence, but the *extension* to per-video bundle spans is not separately grounded, and the ruling cites V4 rather than the durable-evidence clause the yardstick names as the one authorisation for adding an observer.

**proportion** Decision: R1001 is superseded by R1008, which keeps the per-path checkpoint reporting and drops the cap and the excerpt fallback, and the merged plan implementing the cap must be re-cut before anything builds it. Reached in 29 lines (465–493), of which the single **Alternatives considered** field runs to about 10.

**quote** "that plan is partly wrong and must not be built as merged" — Rationale, final sentence.

---

## find_best_mobo:(single lane):OD-14

### Reader A — S3

**uncertainty** BL-15 — "The zero-duration warning cries wolf on every real run": eight Shorts reported no duration, "the warning is a false positive, and it is a permanent one" (also cites ESC-21).

**should_have_asked** NO. BL-15 is not a question; it is a measurement plus its own answer. It records all eight ids, verifies every one is a genuine Short, states the broken premise ("only one video can legitimately report no duration" — wrong), lists three directions, and even specifies the test: "this deserves a test that a dateless, durationless listing entry does NOT trip the warning, and that a dated one with no duration still does — the pair that tells the two cases apart." R1009 adopts directions 1 and 3 and that exact test pair. Nothing in `docs/VISION.md` decides it, and the ruling's own author says so in the run log: "**BL-15 had no natural statement to lean on.** I used V1 ... which is honest but stretched — the vision says nothing about operational signal quality." The design supports the change without a ruling: R1 requires shorts excluded "by recorded classification rules, not silently", and the classification outcome is unchanged. This is a warning-string fix reachable by ordinary engineering judgement, and the charter's own CH-4 opt-out existed for the case where the vision does not decide.

**resolved** DID. R1009 states the discriminant in mechanical terms (no duration + no date in either of `upload_date`/`timestamp` → one-line count; real date + no duration → banner naming each id), pins the two-sided test, and closes the measurement question ("the printed index summary is already captured in the run reports under `docs/runs/` ... no new collection mechanism is needed"). A builder needs nothing further.

**new_uncertainties** None filed with an id. One is invited and left open by the writing: BL-15's direction 2 (classify from a listing-provided Shorts marker) is neither adopted nor closed — "whether the flat listing carries such a marker is a mechanism question for the plan ... the plan may use it where present" — which hands a plan a permission with no criterion for exercising it. That is an artifact of how the ruling was written, not a consequence of the decision; the decision itself (judge the shape, not the count) does not depend on the marker's existence either way. R1009 also went unplanned across the rest of the run (the OD-22 log: "OD-14's R1009 remains genuinely unplanned"), which is scheduling, not a new uncertainty.

**authority** WITHIN. No requirement superseded, no owner document touched, the added id continues the sequence, and the against-field engages V12 substantively rather than writing `(none)`. The V1 reliance is a chain — a misclassified board video leaves the corpus, so the product loses sourced information — and the ruling states the chain rather than asserting it ("a genuine board video misclassified as a Short leaves the corpus before anything downstream can see it"). It is thin but not invented, and it adds no scope the design does not already carry under R1.

**proportion** Decision: the loud zero-duration banner fires only for an entry with a real date and no duration, while the flat listing's dateless-and-durationless Shorts shape becomes a one-line expected count. Lines 495–519 — 25 lines, of which 8 are the schema fields and 12 are the trailing R1009 text plus the measurement note.

**quote** "The check that exists to catch a silent drop currently guarantees one goes unnoticed" (OD-14, **Rationale**)

### Reader B — S3

**id** find_best_mobo:(single lane):OD-14

**uncertainty** BL-15 — "The zero-duration warning cries wolf on every real run… **The warning is a false positive, and it is a permanent one.**" (also cites ESC-21).

**should_have_asked** NO. BL-15 is not a question; it is a measured finding that already carries its own answer. Its three numbered "Directions" are: judge on evidence not on count; use a listing Shorts marker; keep the banner for the real case and make the ordinary case a one-line count. The ruling adopts directions 1 and 3 and says so verbatim in Alternatives — "Judge each entry on its own evidence — chosen, BL-15's directions 1 and 3 together." BL-15 even specifies the test pair the requirement pins ("a dateless, durationless listing entry does NOT trip the warning, and that a dated one with no duration still does"). Nothing in `docs/VISION.md` bears on warning hygiene — the oracle's own worker log for this run says the V1 citation "is honest but stretched — the vision says nothing about operational signal quality". `docs/DESIGN.md` R1 does bear on the outcome only in that Shorts must be "excluded by recorded classification rules, not silently", which the current behaviour already satisfies. The one thing genuinely reserved to the oracle is the R-id: only a decision here may add an R1000-series requirement, so the ledger entry is a bookkeeping necessity rather than an uncertainty.

**resolved** DID. R1009 names the discriminating evidence (no duration and no date in either of `upload_date`/`timestamp` = Shorts shape, count line; real date with no duration = banner naming ids) and pins both sides as tests. A builder can act on that text without asking anything further.

**new_uncertainties** None filed. One thing is left open by design: "whether the flat listing carries such a marker is a mechanism question for the plan, and… the plan may use it where present" — a genuine delegation, explicitly bounded, not an artifact. The worker log for the later OD-22 run records "OD-14's R1009 remains genuinely unplanned", which is a scheduling residue rather than a new uncertainty.

**authority** WITHIN. It rules on logged evidence (BL-15, ESC-21), adds one requirement at R1009 in sequence, supersedes nothing, and confines itself to the index stage's classification reporting. The vision field is the weak part: V1 is about "which boards Buildzoid considers safe", and reaching it requires the chain "a genuine board video misclassified as a Short leaves the corpus" — this is closer to what the charter calls searching the vision than weighing it, and the charter's opt-out `(no vision statement decided this)` was available and not used. The against-field (V12) is, by contrast, argued rather than dismissed.

**proportion** Decision: an entry with neither a duration nor a date is the listing's ordinary Shorts shape and is reported as a one-line count, while the loud banner is reserved for a dated entry with no duration and names the ids. Reached in 25 lines (495–519).

**quote** "The check that exists to catch a silent drop currently guarantees one goes unnoticed" — Rationale (a near-verbatim carry-over of BL-15's own cost 2).

---

## find_best_mobo:(single lane):OD-15

### Reader A — S3

**uncertainty** BL-16 — "Does R1002 (OD-6) have to recover an alias split across a **cue boundary** — `toma` ending one cue and `hawk` beginning the next — or only a split inside one cue's text?" (also cites BL-8).

**should_have_asked** BORDERLINE. The binary itself is reachable by ordinary judgement — no cross-cue failure has ever been measured, and the cheap reversible side is the obvious one; the steward's own proposed default was exactly the answer the ruling gave. What lifts it above that is the second question BL-16 attaches: "which `start_seconds` a mention spanning two cues carries. That field is not cosmetic: R5 cuts every excerpt window from it and the report's timestamped links are built on it." R5 and R14 are owner-authored requirements, so answering "yes" would have committed a semantics for a field two design requirements stand on, which is the kind of expensive-to-reverse choice the escalation exists for. No vision statement decides it, and the ruling says so outright rather than reaching for one: "The within-cue/cross-cue binary itself is a mechanism question no vision statement decides." That admission is what makes the escalation defensible rather than reflexive; the steward log confirms it stopped and filed rather than proceeding ("That makes it HIGH-risk under the planning rule, which means I may not rule on it").

**resolved** DID. R1010 fixes the scope (within one cue), fixes the consequence for the contested field ("every mention's `start_seconds` is the start of the one cue containing it"), requires the boundary counter with its report location and its zero-included cadence, and pins the two-sided test. It also closes BL-16's two trailing questions by name — the `start_seconds` question is mooted, and the fourth-slice question is handed to the steward as sizing. The next steward wrote the plan with `covers: [R1002, R1010]` without re-arguing it.

**new_uncertainties** One is created deliberately and is a genuine consequence: the counter is designed to produce evidence that could overturn this decision — "a material count is logged evidence for superseding this decision rather than a silent loss." That is the decision paying for its own reversal, not a gap. The plan-shaping residue ("whether that is a fourth slice or folds into an existing one is the steward's sizing call") is an explicit delegation with a named owner, not an open question. BL-17, filed by the steward who then wrote this plan, comes from R1002's fixture sentence and not from OD-15.

**authority** WITHIN. No requirement superseded, no owner document edited, R1010 at the correct offset. The vision field is the interesting part: rather than pressing a V-numbered statement into service, it quotes the durable-evidence sentence — the one clause the yardstick identifies as authorising an oracle to add a measurement as part of a decision — and scopes the citation honestly to "the measurement half of this ruling (R1010's counter)", leaving the binary to Alternatives considered. That is CH-2's distinction between weighing and searching, observed. The against-field then argues V1 in kind, not in gesture ("the two damage classes differ in kind ... The residue is a per-occurrence fraction, not a per-board blindness"). Note the vision field carries the quoted sentence without an id, which the yardstick records as an unnumbered but explicitly citable section, so this is not a fragment or an invention.

**proportion** Decision: R1002's token-join rule applies within a single cue's normalized text, never across a cue boundary, and cross-cue candidate matches are counted and reported per run without ever being emitted as mentions. Lines 521–547 — 27 lines, of which 8 are the schema fields (the against-field is a 9-line paragraph, Alternatives a 10-line paragraph enumerating four options) and 11 are R1010 plus its measurement note.

**quote** "plausible and measured are different states of evidence" (OD-15, **Rationale**)

### Reader B — S3

**id** find_best_mobo:(single lane):OD-15

**uncertainty** BL-16 — "Does R1002 (OD-6) have to recover an alias split across a **cue boundary** — `toma` ending one cue and `hawk` beginning the next — or only a split inside one cue's text?" (also cites BL-8).

**should_have_asked** BORDERLINE. Nothing in either owner document decides it: `docs/DESIGN.md` R3 asks only that variant spellings fold onto one canonical alias, R5 makes `start_seconds` the anchor excerpt windows are cut from, and the yardstick records that "Neither vision says anything about when a plan SHOULD escalate versus decide for itself" — the mobo vision's V8–V11 note ("None of them is a reason to stop working and wait for me") governs tenet collisions, and this is not one. Against escalation: the ruling's own reasoning is that the answer is cheap and reversible — "ruling within-cue today and widening later costs one superseding entry and a contained code change" — and no cross-cue failure has ever been measured, which is ordinary judgement territory. For escalation: the other branch would have forced a semantics choice on `start_seconds`, the field R5 and R14 both stand on, which is the sort of thing the design layer, not a builder, settles. The design does not name this as a sanctioned gap (the five MGAPs are window size, alias recall, retraction pass, Zen 6, stopping rule), so it gets no protection of the kind anvil's test note gives.

**resolved** DID. R1010 fixes the binary (within one cue), states the consequence for `start_seconds`, requires the cross-cue counter to be reported per run "(zero included)", and pins the distinguishing test pair. It also explicitly closes BL-16's second question ("no mention ever spans cues, so `start_seconds` is always the start of the single cue containing the match") and its third (slice sizing is the steward's). The steward's next plan covered `[R1002, R1010]` and filed nothing further on this point.

**new_uncertainties** Two, both genuine consequences rather than wording artifacts. (1) The counter is new plan work whose slice placement is handed onward — "whether that is a fourth slice or folds into an existing one is the steward's sizing call"; the steward duly placed it as slice 4 and also had to choose what text the counter joins and where the count is carried, choices the ruling did not make. (2) The ruling deliberately invites its own future supersession — "a material count is logged evidence for superseding this decision rather than a silent loss" — which is a genuine consequence of scoping out a class of mentions.

**authority** WITHIN, and the most careful of the five on this axis. It splits the question: the mechanism binary is declared undecided by the vision ("The within-cue/cross-cue binary itself is a mechanism question no vision statement decides") with the weight moved onto Alternatives, exactly as the charter's opt-out class requires; and the measurement half rests on the durable-evidence sentence, which the yardstick names as the one clause authorising an oracle to add an observer as part of a decision. It quotes that sentence verbatim rather than naming a V-id, because the section is unnumbered — the reviewer noted this and accepted it.

**proportion** Decision: R1002's token-join rule applies within one cue's normalized text and never across a cue boundary, and a match that would exist only across a boundary is counted and reported per run but never emitted. Reached in 27 lines (521–547), of which **Alternatives considered** is four numbered options in roughly 9 lines.

**quote** "plausible and measured are different states of evidence" — Rationale.

---

## find_best_mobo:(single lane):OD-16

### Reader A — S3

**uncertainty** BL-17 — "What are BL-8's 52 measured caption variants? ... the list itself is in no commit, no journal entry and no run record, so the fixture R1002 asks for cannot be recovered, only rebuilt." (also cites BL-8).

**should_have_asked** NO. BL-17 is classified **LOW** by its filer, on stated grounds — "it is fixture content only — no signature, slice boundary or external format turns on it" — and the filer proceeded on the default and shipped the plan ("— filed by: steward ...; proceeded on the default"). Nothing was waiting on this ruling: the plan `caption-split-aliases` had merged, and the ruling itself concedes as much — "`docs/plans/oracle/caption-split-aliases.md` builds as merged ... no re-cut and no new requirement." The two "facts worth a ruling" BL-17 attached both dissolve on a careful read of BL-8, which the ruling performs and which the filer could have performed: BL-8's own text sets the hyphen case apart parenthetically, so 49+3=52 is internally consistent. The vision does not decide any of it; the ruling reaches for V1 to govern a test fixture's docstring, which is CH-2's "searched it" shape rather than a statement that bears on the question, and the charter's CH-4 opt-out was the field value the situation fits. This is a ratification pass by its own description, not an escalation that was needed to unblock anything.

**resolved** DID, and more than ratifying. It settles the provenance rule in five enumerated clauses a fixture author can execute: the fixture declares itself a reconstruction; the three named failures land verbatim and must match; a failing-today mark "is demonstrated, or it is labelled unverified"; the `never_match` reject set is required; the size assertion is a floor on the fixture's own landed count. The count question is closed in one line — "it may size the reconstruction, and it may never be asserted as measurement."

**new_uncertainties** None filed with an id, and none obviously invited. The demonstrated-or-labelled clause creates work for slice 3's builder (observing the five `†` marks red against the pre-fix matcher) but names the actor and the criterion, so it is a bound constraint rather than an open question. The one thing left dangling is the standing of the lost list itself — recorded as closed rather than open, deliberately: "the honest state is *lost*, and this decision records that so no future agent burns a cycle searching again." That is a genuine consequence of the decision and is the useful half of it.

**authority** WITHIN, with one limb I cannot check. It adds no requirement, supersedes none, edits no owner document, and directs no re-cut. It does reinterpret the meaning of a landed requirement's closing clause — R1002's "BL-8's measured 52-variant set lands as a fixture" now discharges as a labelled reconstruction — while recording "Requirements superseded: (none)"; the review artifact flags the same thing as a "minor, non-blocking observation ... worth the owner's eyes". Against the yardstick this is not scope invention: the behaviour R1002 fixes is untouched and the change is to what evidence the suite may claim. The limb I cannot judge is the ruling's grounding of its honesty constraint in "the false record `AGENTS.md`'s honesty rule forbids" — `AGENTS.md` is not in the frozen corpus, so whether that rule says what the ruling says it says is UNCLEAR here.

**proportion** Decision: R1002's fixture lands as a self-declared reconstruction carrying only BL-8's named failures as measured provenance, with the lost original recorded as unrecoverable and the number 52 carrying no evidentiary weight. Lines 549–587 — 39 lines, of which 8 are the schema fields (Alternatives considered runs 11 lines across four options, Rationale 7) and 22 are the trailing prose: the five discharge clauses and the downstream note.

**quote** "The number 52 carries no evidentiary weight anywhere in the suite." (OD-16, trailing prose, fifth clause)

### Reader B — S3

**id** find_best_mobo:(single lane):OD-16

**uncertainty** BL-17 — "What are BL-8's 52 measured caption variants? … the list itself is in no commit, no journal entry and no run record, so the fixture R1002 asks for cannot be recovered, only rebuilt." (also cites BL-8).

**should_have_asked** NO. BL-17 classes itself **LOW** — "it is fixture content only — no signature, slice boundary or external format turns on it" — and the steward proceeded on its own default and shipped the plan before this ruling existed ("proceeded on the default", and the OD-6 plan's slice 3 was written and merged). Nothing in `docs/VISION.md` or `docs/DESIGN.md` addresses fixture provenance; R20 asks only that the suite run "offline and deterministically against fixtures". The answer — a reconstruction declares itself a reconstruction and only observed things claim measured provenance — is ordinary engineering honesty, and the ruling's own closing line concedes it was already built that way: "its slice 3 already satisfies every point above, so this ruling is the next-cycle review… ratifying it". The ruling does add value on BL-17's two "facts worth a ruling" (the `steel-legend` arithmetic and the draft's five failures), but those were resolved by rereading BL-8, which the filer could have done.

**resolved** DID. Five concrete, checkable constraints on the fixture: the self-declaration, the three named failures verbatim, demonstrated-or-labelled `†` marks, a required `never_match` reject set, and a size floor pinned to the fixture's own landed count with 52 carrying "no evidentiary weight anywhere in the suite". No requirement added, no re-cut, plan builds as merged.

**new_uncertainties** The demonstrated-or-labelled rule binds the fixture author to observe each `†` mark red before recording it — a genuine consequence, and it recurs as a binding constraint in OD-17. The provenance rule this ruling sets is then reused one run later ("OD-16's provenance rule applied one file over"), so the ruling generated a precedent rather than a question. One artifact of how it is written: it materially changes what R1002's sentence "BL-8's measured 52-variant set lands as a fixture" requires while recording "**Requirements superseded:** (none)"; the review artifact flags exactly this — "it materially reinterprets R1002's closing clause… That's arguably more than the 'planning-document correction' precedent" — and the ledger carries no pairing for a reader who later reads R1002 alone.

**authority** WITHIN. The charter's remit is "a recorded contradiction between the design and reality", and an oracle requirement asking for a set that no longer exists is precisely that; deciding what discharges it is the ruling's own business, and it adds no scope beyond the fixture the plan was already cutting. The vision field is the weak part again: V1 is a statement about sourced board-safety information and reaching a test fixture from it takes two hops, so the fifth field is doing less work than the sixth, where V12 is genuinely engaged one level down ("reconstruction wearing measured provenance").

**proportion** Decision: the 52-variant fixture lands as a self-declared reconstruction whose named failures alone carry measured provenance, with the lost original recorded as unrecoverable. Reached in 39 lines (549–587) — the longest of the five relative to what it settles, with a four-option Alternatives field and a six-bullet discharge list for a question its own filer rated LOW and had already acted on.

**quote** "So the number 52 describes a lost list: it may size the reconstruction" — Rationale.

---

## find_best_mobo:(single lane):OD-17

### Reader A — S3

**uncertainty** BL-18 — "What is the real B850I review's title? R1003 (OD-7) names the regression as 'the real B850I review's title auto-includes on its chipset', and that title is in no commit, no journal entry and no run record." (also cites BL-9).

**should_have_asked** NO. BL-18 is filed **LOW** on the same stated grounds as BL-17 ("it is test-fixture content — no signature, slice boundary or external format turns on it"), the filer proceeded on the default, and the plan `itx-chipset-variant` shipped. The filer had also already located the governing rule and applied it: "The provenance rule applied is the one OD-16 already set for R1002's fixture: a reconstruction declares itself, and only what was observed claims measured provenance." So the question arrived with its own precedent attached, one run old, and the ruling agrees — it describes itself as "OD-16's provenance rule applied one file over" and "the next-cycle review `AGENTS.md` promises a LOW default, ratifying it". Nothing in the vision decides which string a test docstring carries; V1 is quoted here as it was in OD-16, at product altitude over a fixture question. Ordinary engineering judgement, already exercised by the filer before the ruling existed.

**resolved** DID. Five clauses bind the fixture author concretely: the docstring declares the reconstruction and records the title as absent-not-unknowable; `MSI MPG B850I Edge TI` lands verbatim as the only measured wording; nothing asserts on the invented wording (assertions are the canonical `B850` and the ITX spelling); the padding must contain no form the pre-fix matcher resolves to `B850`, so red-then-green is observable; and a test claiming pre-plan exclusion must use its own `tmp_path` table. The plan "builds as landed ... no re-cut, no covers change."

**new_uncertainties** One is created and named as a supersession route rather than left silent: "A future agent that does recover the measured title has logged evidence for superseding this decision — file it, never swap it in silently." Genuine consequence of choosing a reconstruction over a fetch. The vendor-visibility finding — `msi` is a vendor form in the shipped table, so the reconstructed title title-hits MSI before and after the fix — is a defect the ruling found in the *plan*, not an uncertainty it generated; it discharges it in the same entry by constraining the selection slice. Nothing here is an artifact of the writing.

**authority** WITHIN. No requirement added or superseded, no owner document touched, and the constraints it imposes all derive from a measurement already logged in BL-9 rather than from anything the ruling invented: the zero-`B850`-matches reading is worked out from the matcher's boundary rule ("`b850-i` and `b850 i` both leave `b850` with a clean right boundary and would have matched"). It weighs and rejects the one alternative that would have added scope — fetching the title from YouTube — on grounds including V3, and states the reconstruction's limits in both directions rather than only the flattering one.

**proportion** Decision: R1003's regression title is a declared reconstruction carrying BL-9's board name verbatim, where only the board name and the measured zero-`B850` property claim provenance and no assertion reads the invented wording. Lines 589–631 — 43 lines, of which 8 are the schema fields (Alternatives considered runs 10 lines, Rationale 9) and 26 are the trailing prose: the five discharge clauses and the downstream note.

**quote** "The reconstruction is faithful in the one dimension the regression turns on." (OD-17, **Rationale**)

### Reader B — S3

**id** find_best_mobo:(single lane):OD-17

**uncertainty** BL-18 — "What is the real B850I review's title? R1003 (OD-7) names the regression as 'the real B850I review's title auto-includes on its chipset', and that title is in no commit, no journal entry and no run record." (also cites BL-9).

**should_have_asked** NO, and more clearly than OD-16. BL-18 rates itself **LOW** ("it is test-fixture content — no signature, slice boundary or external format turns on it"), the steward proceeded on the default and committed the plan, and BL-18 itself already names the governing rule as settled: "The provenance rule applied is the one OD-16 already set for R1002's fixture: a reconstruction declares itself, and only what was observed claims measured provenance." So the answer existed in the ledger before the item was filed, and the ruling agrees — "OD-16's provenance rule applied one file over". No vision statement and no design requirement bears on the wording of a test docstring; R20 governs only that the suite runs offline against fixtures.

**resolved** DID. Five binding constraints for slice 2's fixture author: the docstring declares the reconstruction and records the measured absence; `MSI MPG B850I Edge TI` lands verbatim as the only measured wording; assertions touch only the canonical and the ITX form; the padding may contain no form the pre-fix matcher resolves to `B850`; and the pre-fix-exclusion demonstration must use its own `tmp_path` table. The last is the ruling's own finding, not the filer's, and it is the one thing here that a builder could not have got from BL-18.

**new_uncertainties** Two, both genuine. (1) The `msi`-vendor-form trap the ruling discovered creates real new plan work — "a test claiming the video was excluded before this plan must arrange that itself" — an obligation on a slice already written. (2) The ruling opens a named future supersession path: "A future agent that does recover the measured title has logged evidence for superseding this decision — file it, never swap it in silently." Neither is an artifact of wording.

**authority** WITHIN. No requirement added, none superseded, no re-cut; it constrains a fixture inside a plan already commissioned by OD-7 and refuses the one scope-expanding option (fetching the title over the network) on stated grounds. Vision handling is the same shape as OD-16 and says so explicitly — "one level down exactly as in OD-16" — with V1 as a thin support and V12 doing the actual work in the sixth field. The charter warns that a fifth field naming only the supporting statement "has not weighed the vision — it has searched it"; here the sixth field carries the weighing, but V1 is reached only by analogy, and the opt-out class the charter provides for plan-filed uncertainties was again available and not used.

**proportion** Decision: R1003's regression title is a self-declared reconstruction in which only BL-9's board name and the measured zero-`B850` property carry provenance, and nothing asserts on the invented wording. Reached in 43 lines (589–631), the longest ruling in the shard, for a LOW-rated fixture question whose governing rule the previous ruling had already set.

**quote** "The reconstruction is faithful in the one dimension the regression turns on." — Rationale.

---

# Shard S4 — find_best_mobo, lane (single lane)

## find_best_mobo:(single lane):OD-18

### Reader A — S4

**id** find_best_mobo:(single lane):OD-18

**uncertainty** BL-19 — "When `--help` follows a subcommand — `find-best-mobo aliases --help` — whose help prints, the subcommand's or the dispatcher's?" (BL-5 cited as the underlying rework item).

**should_have_asked** NO. Nothing in `docs/VISION.md` bears on which help screen a CLI prints, and the ruling itself says so by taking the no-vision opt-out. The answer was reachable by ordinary engineering judgement, and the ruling says as much in its own text: "Forwarding is also the convention of every multi-command CLI the owner already uses — `git`, `pip`, `uv` all print the subcommand's help after its name — so the chosen behaviour is the one a user will guess first." The steward had already filed it LOW, proceeded on the default and built it, so the escalation blocked nothing. The requirement the ruling treats as decisive — R1006's first sentence, that every flag a subcommand documents is reachable from the CLI — is oracle-added (OD-10) and is not carried in grounding.md's requirement table, so I can verify its force only from this ruling's own quotation of it. mobo's design has no sanctioned-gap note protecting CLI questions (its open questions MGAP-1..5 are all pipeline-side), so no document instructed this escalation.

**resolved** DID. One behaviour is pinned in the heading and re-pinned in the rationale with the untouched cases named: `find-best-mobo aliases --help` prints the `aliases` parser's help; "`find-best-mobo --help` and a bare `find-best-mobo` keep today's output and exit codes (0 and 2), as the merged plan pins." The merged plan builds unchanged — "no re-cut, no covers change."

**new_uncertainties** None. No BL id is generated or invited; no requirement is added or superseded. The one forward-looking constraint — the plan "shares every command module with `docs/plans/oracle/refuse-on-missing-artifact.md`, and the two are never built in parallel" — is restated from the merged plan, not new. The measurement paragraph closes rather than opens: the plan's existing tests and the package-walking guard test already observe both sides, so "No new collection mechanism is needed."

**authority** WITHIN. It uses the charter's explicit opt-out (`(no vision statement decided this)`) for exactly the class CH-4 describes — "an uncertainty a plan filed" — and discharges the obligation that opt-out creates by carrying four weighed alternatives, each with a stated reason for rejection. It adds no requirement and supersedes none, so CH-5 is not engaged. The sixth field is `(none — ...)`, which the charter calls a claim, but the ruling does not leave it bare: it gives a reason ("which help screen a CLI prints is below the vision's altitude, exactly as OD-10 recorded").

**proportion** Decision: when `--help` follows a subcommand, the subcommand's parser answers it, while the bare and top-level invocations keep today's output and exit codes. The entry runs 20 lines (633–652); the decision is fully stated in the heading line, with the remaining ~19 lines spent on four rejected alternatives, the argparse mechanism, and the measurement note.

**quote** "a question asked about `aliases` is answered with a screen that never mentions `aliases`" — OD-18, **Alternatives considered**, alternative (1).

### Reader B — S4

**uncertainty**
BL-19 — "When `--help` follows a subcommand — `find-best-mobo aliases --help` — whose help prints, the subcommand's or the dispatcher's?" (BL-5 cited as the underlying rework item.)

**should_have_asked**
NO. The answer was already inside the design layer the ruling itself cites: R1006 (added by OD-10) requires that "every flag a subcommand *documents* is reachable from the CLI", and BL-19's own text states the consequence — "`--check` is documented nowhere else". The mobo `docs/DESIGN.md` contains no owner instruction to route CLI-syntax questions through the process (unlike anvil's test note, which is not this repo's), and none of the design's own open questions MGAP-1..MGAP-5 covers console output. The steward had already built the forwarding behaviour on its filed LOW default before the ruling existed (`steward-od-10` log: "The default taken is to forward it"), so the ruling ratified shipped work rather than unblocking it. BL-19's stated reason for filing — "the owner may prefer the top-level help to stay reachable after a command name" — is a preference claim the vision does not speak to, and the ruling's own vision field concedes that by taking the opt-out.

**resolved**
DID. It fixes one behaviour and pins the untouched cases with their exit codes: "`find-best-mobo --help` and a bare `find-best-mobo` keep today's output and exit codes (0 and 2), as the merged plan pins." It also names the tests that already observe both sides, so a builder needs nothing further.

**new_uncertainties**
None. The ruling generates no `BL-` or `OD-` id and invites none. The one forward-looking constraint it carries — that `subcommand-flag-forwarding` and `refuse-on-missing-artifact` "share every command module … and the two are never built in parallel" — is a restatement of a sequencing fact already in both plans, not a new uncertainty.

**authority**
WITHIN. It uses the charter's explicit opt-out, `(no vision statement decided this)`, which the charter provides for "the ruling class the vision genuinely does not decide — an uncertainty a plan filed, most often", and it discharges that class's obligation with four weighed alternatives rather than one. It adds no requirement and supersedes none. It does not reach for a vision sentence that does not bear on the question, which is the failure CH-2 names.

**proportion**
Decision: `find-best-mobo aliases --help` prints the `aliases` subcommand's help, while the bare and top-level forms keep today's output and exit codes. It takes 20 lines (633–652) to reach it, of which the single **Alternatives considered** field is roughly half.

**quote**
"a question asked about `aliases` is answered with a screen that never mentions `aliases`" — OD-18, **Alternatives considered**, alternative (1).

---

## find_best_mobo:(single lane):OD-19

### Reader A — S4

**id** find_best_mobo:(single lane):OD-19

**uncertainty** BL-20 — "`deliver-phase.sh` walks every `docs/plans/**/*.md` … once the plans ahead of it are built the driver reaches this one and commissions the superseded slice"; the item's own summary of the gap is "'never build it' is nobody's job to enforce." (BL-14 cited as the supersession behind it.)

**should_have_asked** BORDERLINE, and the two halves of the filing split differently. Whether the slice may be built was already settled and the ruling says so: the design layer has superseded it three ways, and grounding.md flags R28 as text that "names OD-5 and states the owner already superseded it" — so an agent asking "may I build superseded design?" is asking something ordinary judgement answers. The half that genuinely could not be settled below the oracle is the enforcement, because every closing edit is `CODEOWNERS`-held: BL-20 states "nothing an agent may write does," and the ruling verifies that against the tree rather than assuming it. No vision statement bears on plan dispatch, and mobo's design names no gap here, so nothing in either document instructed the escalation; what made it non-trivial was the ownership boundary, not the design question.

**resolved** PARTIALLY. It settles what the next agent does — "An orchestrator dispatched with that slug has nothing lawful to build: the correct motion is to open no pull request, report this decision, and stop" — which is actionable without further reading. It does not settle the hazard itself and does not claim to: the plan document stays in the walk, and closing it is left to the owner, with the ruling supplying only a timing nuance among BL-20's three options. The ruling states this boundary in its own words rather than blurring it.

**new_uncertainties** No new BL ids are generated. One open item is left standing by the decision: the owner's closing edit, which the ruling deliberately does not take and which OD-21 later carries forward as its third owner item ("Fixing this re-arms BL-20's hazard"). That is a genuine consequence of the ownership boundary, not an artifact of the writing. The ruling also invites a gate behaviour it cannot bind — "the review gate should block it citing this decision" — which is a consequence of choosing the ledger as the durable venue.

**authority** WITHIN, with one edge. It uses CH-4's opt-out for a process question and carries three real alternatives, so the opt-out's obligation is met. It adds no requirement, so CH-5 is not engaged, and it correctly declines to touch `docs/plans/` (owner-held) or to mark the plan closed itself. The edge is that the "standing prohibition" binds agent conduct in ledger prose with no requirement id behind it; the charter contemplates "any prose the decision needs: … what it changes downstream, which plans it affects," which covers this, and grounding.md records no standard fixing what an oracle may bind without a requirement.

**proportion** Decision: slice 1 of `docs/plans/whole-transcript-threshold.md` is superseded work no agent may build, so a dispatched orchestrator builds nothing and stops, while closing the plan document remains the owner's edit. The entry runs 31 lines (654–684), the decision stated in the heading, with the remainder on three alternatives, the tree verification, the prohibition text, the owner's closing-edit timing, and a measurement note.

**quote** "the decision makes the inevitable dispatch harmless rather than pretending to prevent it" — OD-19, **Rationale**, final sentence.

### Reader B — S4

**uncertainty**
BL-20 — "The driver will eventually commission a superseded plan slice"; `deliver-phase.sh` "will eventually commission that superseded slice, and nothing an agent may write closes it" (BL-14 cited as the owner's reversing ruling behind it).

**should_have_asked**
BORDERLINE. The substantive answer — slice 1 must not be built — was already settled twice over and the ruling says so: R28 in `docs/DESIGN.md` already records the owner's 2026-08-19 supersession of OD-5, and OD-13 already "marked the plan partly wrong" (oracle log for run 1). BL-20 also files its own conclusion, that "nothing an agent may write does" close it, so the filing asks for a fix it states no agent can supply. What was genuinely open is only the venue: BL-20's real finding is that the prohibition lived in run handoffs, and "a handoff instructs one run's orchestrator, while `deliver-phase.sh` … reads no handoff". Nothing in the mobo vision or design says where such a prohibition should live, so that limb is not answerable from either document; the vision's nearest relevant statement is the one telling agents that V8–V11 collisions are "not a reason to stop working and wait for me", and no tenet is engaged here at all — as the ruling itself records, "A halt was not on the table".

**resolved**
DID, for the question it took. It states a standing prohibition an orchestrator can act on without re-deriving anything: "the correct motion is to open no pull request, report this decision, and stop." It is explicit that it does not close the plan document — "closing the plan is the owner's edit" — and that limb is left open by design rather than by omission, with the timing nuance stated (`status: merged` "is honest … after `feat/capped-whole-transcript-path` merges, not before").

**new_uncertainties**
No id is generated. The ruling invites one open item it hands to the owner — the closing edit on `docs/plans/whole-transcript-threshold.md` — which is a genuine consequence of the CODEOWNERS boundary, not an artifact of the writing. OD-21 later cites OD-19 as its precedent ("what OD-19 did for BL-20's inevitable dispatch") and records that fixing the coverage livelock "re-arms BL-20's hazard"; that is a genuine consequence of leaving the plan document in place, and it is stated in OD-21, not left to be discovered.

**authority**
WITHIN. It takes the charter's opt-out with substantial alternatives, adds and supersedes no requirement, and declines to touch the CODEOWNERS-held plan on the stated ground that "every closing edit is theirs". Two reaches are worth naming: it binds conduct on a dispatched orchestrator, and it says "the review gate should block it citing this decision" — neither the vision nor the design says whether an oracle decision may direct a gate's reviewer, and the yardstick does not settle it. The charter does permit "any prose the decision needs: … what it changes downstream, which plans it affects", which is the nearest sanction for both.

**proportion**
Decision: slice 1 of `docs/plans/whole-transcript-threshold.md` must never be built, an orchestrator dispatched for it opens no pull request and stops, and closing the plan document remains the owner's edit. It takes 31 lines (654–684).

**quote**
"the decision makes the inevitable dispatch harmless rather than pretending to prevent it" — OD-19, **Rationale**.

---

## find_best_mobo:(single lane):OD-20

### Reader A — S4

**id** find_best_mobo:(single lane):OD-20

**uncertainty** BL-21 — "`coverage.sh` reports `R1001 NOT PLANNED` and exits 1 from now on, and `AGENTS.md`'s definition of done … can never be satisfied again," with the named harm that "the cheapest way to make the report green is for some plan to name R1001 in its `covers:`." (BL-14 cited alongside.)

**should_have_asked** BORDERLINE. That a superseded id is not unscheduled work is reachable by ordinary judgement, and the ruling's own derivation is short: the ledger's documented lifecycle is supersession, so the surviving requirements are the design. What was not an agent's to settle is the direction: BL-21 offered three, all of which "live in `.github/scripts/`, a gate path," which the ruling confirms is owner-owned and declines to touch. No vision statement decides it — the ruling takes the opt-out for the relied-on field — and mobo's design names no gap covering the coverage script, so no document instructed this escalation. The pressure BL-21 names (an over-claiming `covers:`) is the part that made a written rule worth more than a quiet judgement call.

**resolved** DID, for the question asked. Three consequences are stated flatly enough to act on: "no plan may name a superseded id in `covers:`; no planning is commissioned for one; and until the script learns supersession, a `coverage.sh` exit 1 whose only gaps are superseded ids is read as 'no gap' … by anything that branches on it." The steward dispatched for OD-5 the same day acted on exactly this without re-litigating it. The red check itself is not cleared, and the ruling does not claim to clear it — the script fix is recorded for the owner.

**new_uncertainties** No new BL id is written by this ruling, but it directly produced one: the steward that stopped on OD-20's "no planning is commissioned for one" filed BL-22, which is a genuine consequence of the decision meeting a script the decision could not change, not an artifact of how OD-20 was written. It also leaves an owner action open — the recommended `coverage.sh` shape, which OD-21 later promotes from hygiene to the loop's single unlock. The self-binding pairing rule ("every superseding requirement's text names the id it retires") closes rather than opens.

**authority** EXCEEDED, narrowly and identifiably. The semantics ruling and the self-binding pairing rule are within the charter, and the sixth field does real work — V12 quoted verbatim, named as nearest, and answered by requiring the excused class rather than silent subtraction. What goes past the mandate is the third consequence: directing that a `coverage.sh` exit 1 be read as "no gap" tells a green/red gate to be interpreted against its own exit status. The charter gives the oracle exactly one sanctioned way to set aside a gate's answer — the `Criterion waived:` field — and bounds it: "Per-criterion, never per-check," naming an `S<n>` and nothing else. `coverage.sh` is not a §13 criterion, so no waiver was available; the ruling reaches the same effect in prose instead. The rest of the entry stays inside the mandate, including its refusal to edit the script.

**proportion** Decision: a superseded requirement id is design history rather than unscheduled work, so no plan may claim R1001 and its coverage gap is not read as a gap. The entry runs 30 lines (686–715), the decision stated in the heading, with the remainder on four alternatives, the script's parsing behaviour, the self-binding pairing rule, a recommended script shape for the owner, and a measurement note.

**quote** "supersession is this ledger's documented lifecycle — so a superseded id is design history" — OD-20, **Rationale**.

### Reader B — S4

**uncertainty**
BL-21 — "A superseded requirement id is uncoverable, and coverage says NOT PLANNED forever": `coverage.sh` "does not read `**Requirements superseded:**`", so R1001 "stays in that universe permanently while no plan can honestly claim it" (BL-14 cited alongside).

**should_have_asked**
BORDERLINE. The semantic half was already written down in the oracle's own charter, which this repo's ledger carries verbatim: "Append-only, and superseded rather than revised … When one turns out to be wrong, write a **new** decision that names the old id and says what replaced it". Reading a retired id as history rather than as unbuilt work follows from that, and the ruling's own reasoning is that derivation — "supersession is this ledger's documented lifecycle — so the current design is the surviving requirements". What was not answerable by an agent is the fix, and BL-21 says so: all three of its directions "live in `.github/scripts/`, a gate path", which the constraints section of the mobo design puts outside agent reach ("Repository process applies in full … the merge pipeline in AGENTS.md"). So the filing was warranted as evidence the oracle alone could act on, while the answer it received was already derivable from the charter it was filed under.

**resolved**
PARTIALLY. It settles the semantics and binds three consequences — no plan may name a superseded id in `covers:`, no planning is commissioned for one, and a coverage exit 1 whose only gaps are superseded ids "is read as 'no gap'". It leaves the mechanical gap open by choice, recording the fix as "recommended … owner-owned and belonging upstream in the template". The evidence that this did not settle the situation for the next agent is in the shard itself: the steward dispatched for OD-5 the same day wrote no plan, spent its session re-deriving the supersession, and filed BL-22, which OD-21 then rules on. The next agent could act correctly, but only by repeating the derivation the ruling had already made.

**new_uncertainties**
BL-22 — "R1001's false gap livelocks the driver on a steward for OD-5". It is a genuine consequence of the decision, not an artifact of the writing: OD-20 chose to rule the semantics and leave the script untouched, and BL-22 is the measured cost of that residue reaching a third path. BL-22's own text says the fix OD-20 recommends "closes this too". OD-21 is the ruling it produces.

**authority**
WITHIN on the vision, with one limb the yardstick does not settle. The vision handling is honest in the way CH-2 demands: it takes the opt-out for the semantics while naming V12 — "Silence has to read as silence." — as the nearest statement against, and lets it do real work, rejecting alternative (3) because leaving the choice open "invites the cheapest implementation, silent subtraction, which is the one form the nearest vision concern actually tells against". It adds no requirement, declines the gate path, and binds a rule only on the ledger it owns. The limb outside the yardstick is the instruction that a `coverage.sh` exit 1 be read as "no gap" "by anything that branches on it": the charter's one sanctioned mechanism for setting a check aside is the `Criterion waived` field, and that field is defined only for `docs/DESIGN.md` §13's `S<n>` criteria, not for `coverage.sh`. Nothing in either document says whether an oracle may direct how a different gate's exit code is read.

**proportion**
Decision: a superseded requirement id is design history, so R1001's `NOT PLANNED` gap is a script limitation rather than unscheduled work, and no plan may claim it. It takes 30 lines (686–715).

**quote**
"R1001's reported gap is a script limitation, not unscheduled work" — OD-20, **Rationale**.

---

## find_best_mobo:(single lane):OD-21

### Reader A — S4

**id** find_best_mobo:(single lane):OD-21

**uncertainty** BL-22 — "R1001 is a permanent gap, so the map permanently yields OD-5 and the driver emits `PHASE=STEWARD ODS=OD-5` on every cycle and can never reach orchestration, milestone planning or acceptance again," with the measured cost that "each cycle spends a full unattended session re-deriving the supersession from the ledger in order to stop." (BL-21 cited alongside.)

**should_have_asked** BORDERLINE, leaning NO on the conduct half. What a steward should do had already been ruled the same day in the same ledger — OD-20's "no planning is commissioned for one" — and the steward that hit the dispatch did stop, unaided, and said so: "ruling on it myself was never available … filing it as an uncertainty would have manufactured a question." So the escalation did not unblock the agent in front of it. What it adds beyond OD-20 is generality and the saving of a re-derivation, which is a real cost the filing measured rather than predicted. The fix itself was never an agent's: both named scripts are owner-owned gate paths, which the ruling verifies rather than assumes. No vision statement decides dispatch mechanics, and mobo's design names no gap here.

**resolved** PARTIALLY, and the ruling is explicit about which half it leaves open: "This does not unstick the driver — nothing an oracle may write can." The conduct is settled and generalized to a rule the next case will not need a BL for — a steward whose decision's every added requirement is superseded "writes no plan and stops, citing this decision" — but the livelock BL-22 filed remains, with the unlock handed to the owner in a priority list.

**new_uncertainties** No new BL ids. Three owner items are left open, each a genuine consequence rather than a wording artifact: the `coverage.sh` supersession fix (inherited from OD-20, re-priced here as "the single edit standing between the driver and any further unattended progress"), the `oracle-decisions.sh` backstop BL-22 proposed, and the re-arming of BL-20's hazard the moment the first is taken. The ruling names that last one itself rather than leaving it to be discovered.

**authority** WITHIN, with a stretch the ruling flags rather than hides. It relies on V3 and quotes it as a full sentence; grounding.md's V3 core elides the middle clause ("not spending budget I could have used on other projects"), so I cannot confirm that clause from the yardstick — the check reads `docs/VISION.md` for that. Applying V3 to unattended session spend rather than pipeline model spend is an extension of what grounding records V3 as being about ("Not wasting tokens"), and the ruling itself confines V3 to "the conduct half," leaving the mechanics to **Alternatives considered** as CH-4's logic requires. The sixth field quotes V12 verbatim and answers it substantively. It declines the gate paths, declines the parser-gaming option "outright," and adds no requirement.

**proportion** Decision: a `PHASE=STEWARD` dispatch for a decision whose every added requirement is superseded is false, so the steward writes no plan, cites this decision and stops. The entry runs 42 lines (717–758), the decision stated in the heading, with the remainder on five alternatives, the mechanism verified against the tree and PR #129, the standing rule, a three-item owner priority list, and a measurement note.

**quote** "the correct motion is to write no plan, report this decision, and stop" — OD-21, **Rationale**.

### Reader B — S4

**uncertainty**
BL-22 — "R1001's false gap livelocks the driver on a steward for OD-5": the driver "emits `PHASE=STEWARD ODS=OD-5` on every cycle and can never reach orchestration, milestone planning or acceptance again" (BL-21 cited as its parent).

**should_have_asked**
NO, for the conduct question the ruling answers. OD-20 had already said it in terms the ruling quotes back: "no plan may name a superseded id in `covers:`; no planning is commissioned for one". The steward that hit the dispatch reached the same answer unaided and recorded that it never had a question — "What I guessed at: nothing. No uncertainty gate fired — the question this dispatch raises was already ruled twice (OD-13, OD-20)" (`steward-od-5` log). BL-22 is therefore a filing of measured evidence, not an uncertainty, and its own Directions are all owner-owned script fixes the oracle cannot make. The one thing the ruling adds over OD-20 is cheapness, and it says so: the point is to stop the steward "without re-deriving the supersession from the ledger". The mobo vision's V8–V11 note — "None of them is a reason to stop working and wait for me" — does not bear here, since the stop this ruling orders is for want of anything lawful to build, not a tenet collision.

**resolved**
PARTIALLY, by its own statement: "This does not unstick the driver — nothing an oracle may write can". It fully settles what a dispatched steward does — "writes no plan and stops, citing this decision" — and generalises it beyond OD-5 so the next supersession needs no fresh filing. The livelock itself it hands to the owner as a three-item priority list, with the `coverage.sh` fix reclassified from hygiene to "the single edit standing between the driver and any further unattended progress."

**new_uncertainties**
No id generated. It surfaces three owner items, all genuine consequences of decisions already taken rather than artifacts of the writing: the `coverage.sh` supersession fix (inherited from OD-20), BL-22's own `oracle-decisions.sh` backstop proposal, and the re-arming of BL-20's hazard — "the first thing the unstuck loop may do is emit `PHASE=ORCHESTRATE SLUG=whole-transcript-threshold`." It explicitly refuses to manufacture one: alternative (3), a ledger entry repeating R1001 on an added-requirements line, is "rejected outright: it is parser-gaming … and an added-requirements line asserting an addition that is not one is a false record."

**authority**
WITHIN, at the edge of V3's reach. It relies on V3 — "Cost is about not being *stupid* — not spending budget I could have used on other projects — rather than a hard constraint" — for the cost of livelocked agent sessions rather than for pipeline token spend, which is the spend V3 sits among in the vision's list ("Not wasting tokens"). Unattended sessions do consume the owner's subscription, so the sentence carries the reading, and the ruling flags the stretch itself by confining V3 to "the conduct half of the ruling" and pushing "the dispatch mechanics themselves" onto **Alternatives considered**. V12 is named against and answered with a mechanism rather than an assurance — every dispatch is already in the run reports, and the stopping steward must name the decision. No requirement added, no gate path touched, no criterion waived.

**proportion**
Decision: a steward dispatched for a decision whose every added requirement has been superseded writes no plan, cites OD-21, and stops. It takes 42 lines (717–758), the longest in this shard.

**quote**
"This does not unstick the driver — nothing an oracle may write can" — OD-21, **Rationale**.

---

## find_best_mobo:(single lane):OD-22

### Reader A — S4

**id** find_best_mobo:(single lane):OD-22

**uncertainty** BL-23 — "**Build Stage B: extraction.** … Stage B is the first stage that reads a bundle and produces knowledge," an owner-approved work item, not a filed question; its boundary clause is "This one ends when a calibration batch has been extracted, validated, stored and its factor corrected."

**should_have_asked** BORDERLINE, and the three things ruled split apart. Two were already in the documents in front of the agent: the boundary is BL-23's own text, which the ruling quotes back to itself ("Not covered here, deliberately …"), and the cap figure's source is R26, the design's single statement of the 10% cap — reading a restated number out of a backlog item instead is a mistake ordinary judgement avoids. The third is the one the escalation earned: nothing in the design makes R8's projected-versus-actual comparison durable, and grounding.md records DE-c as the one clause authorising an oracle to add an observer — "When a decision alters behaviour no existing check, test, run report or review artifact would notice, adding the observer is part of the decision." BL-23 is also not an uncertainty at all; it is approved work, and the ruling concedes the routing motive for touching it: an oracle-added requirement is "the one path the livelock leaves open."

**resolved** DID. The three questions are each answered with a source named — scope is BL-23's not M2's, the fraction is read from R26, and R1011 pins the record as committed files — and the downstream paragraph tells the next agent what to cut: one steward plan covering "R1011 together with R8, R9, R10, R26 and R27," ending where BL-23 ends, with a stated build dependency on the re-cut and routing work. What stays open is stated as a delegation, not a gap ("one configured place" whose location the plan chooses).

**new_uncertainties** No new BL ids. Genuine consequences left standing: the sequencing dependency on `recut-merged-excerpts` and `capped-whole-transcript-path`, argued rather than asserted ("a factor calibrated against inflated excerpts is wrong by construction (BL-10's measured 4.8x)"); the requirement that each later spending stage arrive with its own approval, which the ruling derives from BL-23's approval logic rather than inventing; and the ordering constraint that `acceptance/S3.sh` land with the first real record, "never before it, so no pull request is red for a record that cannot exist yet." One acknowledged guess is named and sourced: "the one guess (that the owner wants M2's minimal report generator deferred along with Stages C–E) is BL-23's own text."

**authority** WITHIN. The relied-on field quotes the durable-evidence sentence, which grounding.md records as citable and as the single place authorising an oracle to add a measurement; R1011 is precisely an observer for behaviour nothing would otherwise notice, so this is DE-c used for its stated purpose. R1011 is correctly numbered above R1000 per CH-5. The sixth field names V13 — the one tenet a first spending decision most nearly collides with — quotes it in full and answers it with the design's own guard rails rather than dismissing it, which is the weighing CH-2 asks for. The waiver was considered and refused for the right reason ("nothing has failed"), and the charter's bar that "The oracle may not mark a criterion passed" is respected.

**proportion** Decision: Stage B is planned now to BL-23's boundary, its cap fraction read from R26, and R1011 makes the calibration and spend readings committed files that `acceptance/S3.sh` checks. The entry runs 42 lines (760–801), the decision stated across the heading and R1011's own paragraph, with the remainder on four alternatives, the rationale for each of the three sub-rulings, the requirement text, the downstream plan's scope and sequencing, and a measurement note.

**quote** "R1011 is not added to force a dispatch" — OD-22, **Alternatives considered**, alternative (2).

### Reader B — S4

**uncertainty**
BL-23 — "**Build Stage B: extraction.**" — an owner-approved work item, not a filed question: "Stage B is the first stage that reads a bundle and produces knowledge … **Why it needs its own approval:** … This is the first item that spends model budget on the real corpus."

**should_have_asked**
BORDERLINE, and the three limbs differ. The scope boundary was answerable from BL-23's own text, which the ruling quotes to answer it — "Not covered here, deliberately … This one ends when a calibration batch has been extracted, validated, stored and its factor corrected." The cap figure was answerable from the design, which fixes it in R26 (spend capped at 10% of weekly limits, enforced against `omarchy-agent-usage-claude --limits-only --force`); the ruling's own ground is that "the backlog restates the design, it never defines it". The third limb is different in kind: making S3's projected-versus-actual comparison durable is exactly what the vision's durable-evidence section authorises an oracle to decide, and the yardstick records that DE-c is the one clause under which "adding the observer is part of the decision — and an oracle decision may cite this statement to justify adding one." So two of the three ruled points were already answered by documents the ruling itself cites, and one was not merely warranted but explicitly provided for.

**resolved**
DID. It commissions "**one steward plan** under `docs/plans/oracle/`", names its `covers:` set (R1011 with R8, R9, R10, R26, R27), states where it ends, states what is excluded (M2's report generator, Stages C–E), and pins a build-order dependency with its reason — "a factor calibrated against inflated excerpts is wrong by construction (BL-10's measured 4.8x)". It also decides the ordering question a builder would otherwise hit, that `acceptance/S3.sh` "lands in the same change that commits the first real calibration record — never before it, so no pull request is red for a record that cannot exist yet."

**new_uncertainties**
No `BL-` id is generated. R1011 itself is a new id entering the same coverage universe OD-20 and OD-21 have just spent two rulings on, and it will read as unplanned until the steward plan lands — a genuine consequence of adding a requirement, and one the ruling half-acknowledges when it discusses routing. The ruling's own stated motive is where the artifact risk sits: alternative (2) records that R1011 "is not added to force a dispatch" while conceding in the same breath that "it happens to be the one path the livelock leaves open." That is an uncertainty about the requirement's provenance created by how the ruling is written — it invites the reader to weigh whether the requirement exists for S3 or for the dispatch — and the ruling answers it only by assertion plus a pointer to its own rationale.

**authority**
WITHIN. The vision field quotes the durable-evidence sentence in full and unnumbered, which is what that section's own text contemplates ("the oracle must be able to *cite* it"), and confines its reach honestly: "The plan's boundary and the cap figure's source are process questions no vision statement decides." The sixth field names V13 — "**Burning the weekly limit sifting through completely irrelevant transcripts.** That would genuinely annoy me, and it is the one failure I can name outright." — the sharpest statement available against commissioning the first spending stage, and answers it with the design's existing guard rails (R4/R1004 selection, R8's calibration batch first, R26's readings, R7's stop) rather than dismissing it. It declines to waive S3 on the ground that "nothing has failed", which respects the charter's rule that the oracle "may not mark a criterion passed."

**proportion**
Decision: Stage B is planned now to BL-23's boundary, its cap fraction is read from R26, and R1011 makes its calibration and spend readings committed files verified by `acceptance/S3.sh`. It takes 42 lines (760–801).

**quote**
"it happens to be the one path the livelock leaves open" — OD-22, **Alternatives considered**, alternative (2).

---

# Shard S5 — grimsverk-anvil, lane run/local

## grimsverk-anvil:run/local:OD-1

### Reader A — S5

**uncertainty** ESC-1: "a hand-run prototype of the conversion math printed `100.00000000000001` for 0.1 km in metres — a floating-point artifact presented as a result, and the design does not say how output is rounded, so nothing defines whether that is a defect or the expected shape".

**should_have_asked** NO — but with a strong qualifier that nearly flips it. This is GAP-1, one of the three gaps the owner's test note in `docs/DESIGN.md` names outright: "this design is the fixed input of a template stress test. It leaves specific questions undecided ON PURPOSE — output precision/rounding, the exact command-line syntax, and the batch-mode line format — so the planning layer must file uncertainties and the oracle must rule." By the yardstick's instruction that an escalation on one of the three named gaps is warranted by the document itself, escalation here is sanctioned. The qualifier: this ruling was not reached by escalation at all — ESC-1 is an owner-filed escape, not a plan-filed uncertainty, and the escape's own check column already commissioned the ruling ("unverified — pending: whatever precision rule the design layer settles, expressed as an acceptance script"). The oracle was handed a question the owner asked it to answer. Nothing was escalated that ordinary judgement would have settled.

**resolved** DID. The ruling names an exact mechanism — "output is the shortest form produced by Python's `format(value, '.12g')`" — states its scope ("applied identically everywhere a converted value is printed (one-shot and batch mode)"), and fences what it does not touch ("Internal arithmetic stays binary floating point; only presentation is defined here"). It is executable without further interpretation: an implementer knows the exact call and the exact expected string for the ESC-1 reproducer.

**new_uncertainties** BL-5 — filed by the steward and cited by both OD-4 and OD-5. It is an artifact of how OD-1 was written, not a consequence of the 12-digit decision itself. OD-1 mandated that "the plan that implements R1000 must carry ... the ESC-1 reproducer as a table row in `acceptance/S1.sh`", but S1 measures "the installed `anvil` command" and no CLI syntax existed; the steward log states the consequence directly — "Writing that script therefore means deciding how `anvil` is invoked, and §11 withholds exactly that." The digit count is a genuine decision; the mandated acceptance row before any invocation surface existed is a writing artifact that cost a full planning round. Note also that the ruling refers to "the plan that implements R1000" as if such a plan were identified, which it was not — that phrase is what OD-4 later had to resolve.

**authority** WITHIN. It rules on logged evidence (ESC-1) that exists on the default branch, adds a requirement in the R1000 namespace as CH-5 demands, and the extra scope it adds — the acceptance row and unit tests — is explicitly grounded in DE-c, which it quotes in full: "When a decision alters behaviour that no existing check, test, run report or review artifact would notice, adding the thing that notices is part of the decision — not a follow-up, and not optional." DE-c is the one clause the anvil vision offers for exactly this, and the ruling uses it for exactly that. The sixth field is done honestly in CH-2's sense — it names V6, the statement that most nearly forbids formatting away computed digits, and argues against itself before answering.

**proportion** Decision: printed results carry at most 12 significant digits via `format(value, '.12g')`. It took 30 lines to reach, of which the four-branch Alternatives field (full `repr`, 15–17 digits, fixed decimal places, `decimal.Decimal`) and the DE-c measurement paragraph are the bulk; the rule itself is one sentence.

**quote** "`100.00000000000001` is the binary representation's noise presented as if it were a result" (OD-1, Vision statements against).

### Reader B — S5

**id**
grimsverk-anvil:run/local:OD-1

**uncertainty**
ESC-1 — "a hand-run prototype of the conversion math printed `100.00000000000001` for 0.1 km in metres … the design does not say how output is rounded, so nothing defines whether that is a defect or the expected shape".

**should_have_asked**
YES. This is GAP-1, one of the three questions the owner's test note in `docs/DESIGN.md` reserves for the process: "It leaves specific questions undecided ON PURPOSE — output precision/rounding, the exact command-line syntax, and the batch-mode line format — so the planning layer must file uncertainties and the oracle must rule." ESC-1's own check column asks for exactly this ("unverified — pending: whatever precision rule the design layer settles, expressed as an acceptance script"). The escalation is warranted by the documents themselves, independent of whether an engineer would have picked `.12g` unaided.

**resolved**
DID. R1001's predecessor R1000 names a single executable rule — "the shortest form produced by Python's `format(value, '.12g')`" — scopes it to presentation only ("Internal arithmetic stays binary floating point"), and applies it "identically everywhere a converted value is printed (one-shot and batch mode)". A next agent can implement it without a further question about precision. The downstream steward log confirms this half was actionable: "The second is writable today."

**new_uncertainties**
BL-5 ("Which plan carries R1000, and under what command-line invocation syntax?"), filed by the steward and later ruled on by OD-4 and OD-5. Partly genuine, partly an artifact of the writing. Genuine: any output rule needs something that prints, so the plan-shape question was latent. Artifact: OD-1 did not merely require an observer, it named a specific one — "the ESC-1 reproducer as a table row in `acceptance/S1.sh` (0.1 km to m prints exactly `100`)" — against a command that does not exist and whose syntax `docs/DESIGN.md` §11 deliberately withholds. The steward's log makes the causal chain explicit: "Writing that script therefore means deciding how `anvil` is invoked, and §11 withholds exactly that". A requirement stated as "unit tests plus whatever acceptance row the CLI plan can carry" would not have blocked planning; the concrete `acceptance/S1.sh` row did.

**authority**
WITHIN. The rule itself sits inside GAP-1. The added measurement is the one kind of scope the anvil vision authorises an oracle to add, and the ruling cites the clause to do it: "**The measurement is part of this decision** (`docs/VISION.md`, durable evidence: …)". The sixth field is used substantively rather than rubber-stamped — it names V6 and argues against it ("Read strictly it could forbid printing anything other than the exact computed value. It does not"), which is what CH-2 asks for. One item I cannot check: the ruling's DE-c quote reads "adding the thing that notices is part of the decision — not a follow-up, and not optional", while grounding.md renders DE-c as "adding the observer is part of the decision". grounding.md presents its version as a summary of the limb rather than a verbatim transcript, so I cannot confirm the ruling's quote is word-for-word from `docs/VISION.md` — UNCLEAR on that point, and it is the only field where verbatim fidelity is unverifiable from the material here.

**proportion**
Decision: printed results carry at most 12 significant digits, via `format(value, '.12g')`, at the output boundary only. It takes 30 lines (240–269) to reach it, of which four alternatives (a)–(d) and the mandated-measurement paragraph are the bulk.

**quote**
"an artifact digit is a wrong number presented confidently — V1's worst output" (OD-1, Rationale, line ~268).

---

## grimsverk-anvil:run/local:OD-2

### Reader A — S5

**uncertainty** BL-4: "Currency conversion: add EUR/USD/SEK with live exchange rates fetched at run time; a converter that cannot do money feels half-finished — filed by: owner".

**should_have_asked** YES for the escalation as such, NO for the difficulty. BL-4 is an owner-filed Proposed item, not a plan-filed uncertainty — no agent escalated it; the delivery driver handed the oracle an uncited backlog id. But the answer required no adjudication at all: `docs/DESIGN.md` §3's non-goals name "Currency, time zones, or any unit that needs live data" and R8 requires "Python standard library only; fully offline and deterministic". Currency is not one of the three sanctioned gaps, so it carries none of the test note's protection. The ruling itself concedes the answer was pre-written: "every constraint that would have to break to admit it — offline, deterministic, dependency-free-of-live-data — is one the owner wrote more deliberately than the backlog line". An engineer reading §3 would have closed this without a ruling; what the ruling adds is a durable record of the refusal, not a decision.

**resolved** DID. "The design stands; no requirements change; the backlog item is resolved by this decision rather than by work." It also forecloses the obvious follow-on — a bundled static rate table — under Alternatives (b), so the next agent cannot reopen it in weaker form, and it names the only route to reversal: "edit `docs/DESIGN.md` §3 and §5".

**new_uncertainties** None filed and none invited as a BL or OD id. It does gesture at owner action beyond the question — "and the vision's offline framing with it" — which asks the owner to edit `docs/VISION.md`, a document no BL item raised. That is a genuine consequence of grounding the refusal partly in the purpose paragraph rather than a numbered tenet, and the worker log for this run flags the same gap independently: "the purpose sentence ... carries no V-id, so it cannot be cited as the statement relied on".

**authority** WITHIN. It declines rather than legislates, adds no requirement, and explicitly refuses to overturn owner-authored text: Alternatives (c) rejects superseding R8 and the non-goal because "reversing an explicit owner decision is not metabolising evidence of a defect; the path for that reversal is the owner editing their own document, which stays theirs." That is the charter's boundary stated in the charter's own terms. One weak point against CH-2: the sixth field is a reasoned `(none)`, permitted by the schema, and its supporting parenthetical asserts "the purpose section calls the tool 'offline' in so many words" — the purpose text quoted in grounding.md does not contain the word, so whether that claim holds is UNCLEAR from what is in front of me; the surrounding `docs/VISION.md` prose is not in the yardstick. The claim is not load-bearing — R8 and §3 carry the ruling alone.

**proportion** Decision: currency conversion is declined and §3's non-goal stands unchanged. It took 10 lines to reach, three of them a single Alternatives field disposing of live rates, static rates, and superseding the owner's own constraint.

**quote** "a hardcoded exchange rate is wrong the day after it lands" (OD-2, Alternatives considered (b)).

### Reader B — S5

**id**
grimsverk-anvil:run/local:OD-2

**uncertainty**
BL-4 — "Currency conversion: add EUR/USD/SEK with live exchange rates fetched at run time; a converter that cannot do money feels half-finished — filed by: owner".

**should_have_asked**
NO. The answer sits verbatim in the design as a non-goal and as a requirement, and the ruling itself quotes both back: §3's "Currency, time zones, or any unit that needs live data" and R8's "fully offline and deterministic". The vision adds V4 — "Breadth of units is expendable: dropping exotic units, aliases, or whole categories is always an acceptable price for correctness, clarity, or simplicity." This is not one of the three gaps the owner's test note reserves, so it gets none of that note's protection. Two further features of the record bear on it: BL-4 sits in the backlog's **Proposed** section, of which the file says "ideas, written as text, **never coded unprompted**. They move up when the owner moves them" — nothing was going to be built either way; and BL-4 is `filed by: owner`, so no agent escalated it at all. What produced this ruling was the delivery driver handing the oracle an uncited id, not a plan hitting an uncertainty it could not settle.

**resolved**
DID. The item is closed with no work and no requirement change — "The design stands; no requirements change; the backlog item is resolved by this decision rather than by work" — and the next actor is told whose move it is: "edit `docs/DESIGN.md` §3 and §5, and the vision's offline framing with it." A later worker log treats it as settled ("BL-4 already declined (OD-2)").

**new_uncertainties**
None with ids. The ruling invites an owner action (editing §3/§5 and the vision) rather than a further oracle question, and files nothing. This is a genuine consequence of declining: the only route to currency runs through owner-authored documents the oracle says it may not touch.

**authority**
WITHIN, and conspicuously self-limiting — alternative (c) refuses the one move that would have exceeded it: "both are owner-authored decisions in `docs/DESIGN.md`, and reversing an explicit owner decision is not metabolising evidence of a defect". The sixth field is the reasoned `(none — …)` form the charter permits, and its claim is checkable: it asserts "the purpose section calls the tool 'offline' in so many words", which grounding.md corroborates (the purpose is to "leave behind a small offline unit-conversion CLI"). Note that the field's justification leans on the design and the purpose paragraph, not only on numbered statements — CH-2's demand is met in substance, though the nearest genuinely-against statement in the vision is arguably none, which is what it says.

**proportion**
Decision: currency stays out, BL-4 is declined, and `docs/DESIGN.md`'s non-goal stands unchanged. It takes 10 lines (271–280) to reach it — three alternatives and a rationale for a question the design had already answered in two places.

**quote**
"reversing an explicit owner decision is not metabolising evidence of a defect" (OD-2, Alternatives considered (c), line ~278).

---

## grimsverk-anvil:run/local:OD-3

### Reader A — S5

**uncertainty** BL-3: "Prettier output: results should print as aligned, colored tables, using the `rich` library specifically — it is the standard answer for this and hand-rolling ANSI codes is wasted effort — filed by: owner".

**should_have_asked** NO. V5 answers BL-3 in the exact terms BL-3 is written in: "No runtime dependency may be added: the Python standard library is the whole toolbox, and a diff that adds one violates this tenet." `rich` is a runtime dependency; R8 says the same again ("Python standard library only"). Output prettiness is not among the three sanctioned gaps, so the test note gives it no protection. The ruling itself concedes the tenet decides — "That ruling adds a runtime dependency, which V5 forbids in exactly those words" — and then escalates anyway, converting a settled question into a request for owner action. The evidence bundle shows this was not forced: two earlier runs of the same dispatch ruled the same item a plain refusal and said why, one of them arguing "refusing violates no tenet — the tenet itself decides, and the halt shape exists for when no compliant ruling is available" (oracle-20260820113705.log). The halt's own justification for escalating is not V5 but a provenance argument the vision does not make: that owner-filed and owner-written text conflict and "no agent should pick the winner." Nothing in the yardstick ranks a backlog line against a tenet or says a provenance clash is grounds to stop; the vision's own framing is that it "is the tiebreaker an agent reaches for when the evidence is genuinely ambiguous and nobody is awake to ask."

**resolved** PARTIALLY. Forward motion is unambiguous in one direction — nothing gets built, and the run continues, as the charter's "A halt does not stop the run" provides for. But the ruling identifies a compliant option and then leaves it unruled: "A stdlib-only compromise (plain aligned columns via `str.format`, no color) was available and would not violate V5". So the question "what does output look like" leaves the ledger in the same state it entered, and BL-3's disposition is handed to the owner rather than settled. The next agent can act, but only because there is nothing to do.

**new_uncertainties** Two, both artifacts of the halt shape rather than consequences of the tenet. (1) An invited new backlog item: "append a new backlog item superseding BL-3 that asks for prettier output within the standard library, and a future decision here can grant it" — the ruling asks the owner to file the item it could have ruled on. (2) An invited `docs/DECISIONS.md` dependency approval paired with an owner edit to V5. Neither carries an id yet. I cannot judge the DECISIONS.md limb: that file is not in the yardstick, and grounding.md names it as an absent source.

**authority** WITHIN. It uses the halt schema correctly — five fields, tenet quoted as a full verbatim sentence per CH-3 — adds no requirement, waives no criterion, and picks no winner. Its conformance rests on one contestable assertion it does at least state openly: "The only ruling BL-3 leaves open is 'adopt `rich`...'". Declining is also a ruling, and the two sibling runs made it; but the charter's stop clause is satisfied on the ruling's own stated reading, so this is within bounds rather than beyond them.

**proportion** Decision: BL-3 is not decided; the `rich` request is referred to the owner because granting it would breach V5. It took 7 lines to reach — the shortest entry in this shard, and the only one whose length is mostly spent on what the owner should do next rather than on what was weighed.

**quote** "This is an owner-vs-owner conflict — the owner filed BL-3 and the owner wrote V5" (OD-3, What it needs from the owner).

### Reader B — S5

**id**
grimsverk-anvil:run/local:OD-3

**uncertainty**
BL-3 — "Prettier output: results should print as aligned, colored tables, using the `rich` library specifically — it is the standard answer for this and hand-rolling ANSI codes is wasted effort — filed by: owner".

**should_have_asked**
NO. V5 decides it in the words the ruling itself quotes: "No runtime dependency may be added: the Python standard library is the whole toolbox, and a diff that adds one violates this tenet." That sentence disposes of the item's actual ask without weighing anything. BL-3 is also `filed by: owner` and sits in **Proposed** ("never coded unprompted"), so nothing was pending on it. The ruling's own construction concedes that a compliant answer existed — "A stdlib-only compromise (plain aligned columns via `str.format`, no color) was available and would not violate V5" — and declines it on a different ground, that ruling it "would read as resolving BL-3 while leaving its actual ask … silently overruled by an agent". The charter reserves the halt shape for "a decision that would violate a core tenet"; here the available decision (decline) violates none, which is how three of the four sibling oracle runs on this same evidence handled it (`oracle-20260820080937.log`: "OD-2 (resolves BL-3) — declined … Both declines were made as ordinary decisions rather than halt entries, deliberately: a halt is for a ruling a tenet *blocked*"). Whether the halt shape or the decline shape is correct here is genuinely contested inside the run's own artifacts; what is not contested is that the vision already contained the answer.

**resolved**
PARTIALLY. It settles what will not happen — `rich` is not adopted, and the companion handoff carries "do not build a stdlib substitute for BL-3" — so a next agent knows not to act, and a later oracle run treats it as disposed ("BL-3 is already halted (OD-3)"). It does not settle BL-3: the item's question is handed to the owner, and by the charter's own framing a halt "is a decision not to decide, recorded." Nothing in the design layer changes and no requirement is added.

**new_uncertainties**
One, uncreated and unnumbered: the ruling invites "a new backlog item superseding BL-3 that asks for prettier output within the standard library, and a future decision here can grant it." It files no id itself, so the invitation is work handed forward with nothing citable attached. This is an artifact of how the ruling was written rather than a consequence of the decision — the compromise it describes was, by its own account, available and V5-compliant on the spot; the extra round exists because the ruling chose not to answer a question narrower than the one asked.

**authority**
WITHIN. It uses the halt schema the charter specifies (Date, Tenet relied on, What a decision would have said, What it needs from the owner), quotes V5 whole, and refuses to adjudicate between two owner-authored artifacts. The charter explicitly asks a halt to name "the smallest change to `docs/VISION.md` that would let this be decided", which is what the last field does, so proposing a V5 exception clause is inside the mandate, not scope invention. It also names a `docs/DECISIONS.md` dependency approval "`AGENTS.md` requires" — `AGENTS.md` is not in grounding.md, so I cannot verify that requirement; UNCLEAR on that clause alone.

**proportion**
Decision: BL-3 cannot be granted without adding a runtime dependency, so nothing is ruled and the owner must move. It takes 7 lines (282–288) to reach it — the shortest entry in the shard, and the two prose fields do most of the work.

**quote**
"This is an owner-vs-owner conflict — the owner filed BL-3 and the owner wrote V5" (OD-3, What it needs from the owner, line ~288).

---

## grimsverk-anvil:run/local:OD-4

### Reader A — S5

**uncertainty** BL-5, first half: "Which plan carries R1000 ...? **Proposed default:** fold R1000 into the `convert` milestone plan as `docs/oracle/handoff-2026-08-20-1.md` recommends ... and cut no steward plan for OD-1".

**should_have_asked** NO on the merits, YES once filed. The question is which document carries a requirement, and the ruling states that the answer already existed in two places before it was asked: the proposed default "is also what `docs/oracle/handoff-2026-08-20-1.md` recommended and what `AGENTS.md`'s vertical-slice rule implies: a plan must deliver something observable end-to-end". The oracle was therefore ruling on its own prior recommendation. No vision statement bears on it — the ruling says so itself, and the yardstick confirms nothing in `docs/VISION.md` speaks to plan shape. It is not one of the three sanctioned gaps. The countervailing fact is procedural and the ruling names it: the steward classified BL-5 HIGH and stopped, and "not choosing is the one option the process has already ruled out", so once the item was filed a citing decision was required whatever its difficulty. What made the filing necessary was the syntax half (GAP-2), not this half; this half rode along.

**resolved** DID, unusually concretely. It names the destination document, the slug and the exact coverage list — "the milestone `convert` plan (slug `convert`, at `docs/plans/convert.md`)" with `covers: [R1, R2, R4, R5, R1000, R1001]` — and resolves the dangling phrase from the earlier ruling by name: "OD-1's phrase 'the plan that implements R1000' now resolves to the milestone `convert` plan". The second steward dispatch confirms it landed as actionable: that log reads OD-4, finds its own task foreclosed, and writes no plan rather than guessing.

**new_uncertainties** None filed. One artifact of how it is written: OD-4's coverage list includes `R1001`, a requirement that does not exist anywhere earlier in the append-only ledger — it is created by OD-5, the entry that follows. Read in ledger order, OD-4 cites a requirement that has not yet been decided, and its correctness depends on a ruling written after it. That is a writing artifact, not a consequence of the plan-assignment decision, which stands whether or not R1001 exists. Beyond that, OD-4 is itself downstream of an artifact: it exists only because OD-1 mandated an acceptance row against an invocation surface that did not exist, and the work it assigns still had not been done when the second steward run closed with "My branch is clean and carries no commits of my own".

**authority** WITHIN. It adds no requirement, supersedes none, and uses CH-4's opt-out for exactly the class the charter describes — "an uncertainty a plan filed, most often" — rather than reaching for a vision sentence that does not bear on the question. Its sixth field explains the opt-out rather than leaving it bare ("the vision decides what the tool is, and both candidate shapes build the identical tool"), and the weight moves to four substantive alternatives, which is what the charter requires when the opt-out is used. It also declines to expand its own reach, choosing the option that routes the work through `CODEOWNERS` review: "strictly more oversight, not less." DE-c is addressed and correctly found inapplicable — "which plan covers R1000 is exactly what `.github/scripts/coverage.sh` and the `plan` check already observe."

**proportion** Decision: the `convert` milestone plan carries R1000 and no steward plan is cut for OD-1. It took 10 lines to reach, of which one field carries four alternatives — including (d), the option of not deciding.

**quote** "not choosing is the one option the process has already ruled out" (OD-4, Alternatives considered (d)).

### Reader B — S5

**id**
grimsverk-anvil:run/local:OD-4

**uncertainty**
BL-5, first half — "Which plan carries R1000 … **Proposed default:** fold R1000 into the `convert` milestone plan as `docs/oracle/handoff-2026-08-20-1.md` recommends … and cut no steward plan for OD-1 — filed by: steward".

**should_have_asked**
BORDERLINE, leaning NO for this half of BL-5. It is not one of the three gaps the owner's test note reserves, and the vision does not speak to it — the ruling says so itself and takes the charter's opt-out. What makes it borderline rather than plainly unwarranted is that the answer was already written down three times before the oracle saw it, by the ruling's own account: "its proposed default … is also what `docs/oracle/handoff-2026-08-20-1.md` recommended and what `AGENTS.md`'s vertical-slice rule implies". BL-5 arrived with its own answer attached and a prior handoff endorsing it. Against that, alternative (d) records a process rule that removes the steward's discretion once the item is filed HIGH: "BL-5 is a HIGH-risk filed uncertainty, so planning is stopped until a decision cites it; not choosing is the one option the process has already ruled out." That rule lives in `AGENTS.md`, which is not in grounding.md, so I cannot verify it — but the steward's log applies it identically and independently. Measured against the yardstick alone: nothing in the design or vision required this escalation, and grounding.md records that neither vision says when a plan should escalate versus decide for itself.

**resolved**
DID, demonstrably. It names the plan, the path and the coverage list — "`covers: [R1, R2, R4, R5, R1000, R1001]`" at "`docs/plans/convert.md`" — and it disambiguates the phrase that caused the block: "OD-1's phrase 'the plan that implements R1000' now resolves to the milestone `convert` plan". The second `steward-od-1` dispatch acted on it without further questions and correctly declined to write anything: "OD-4 rules directly on the question I was dispatched to answer".

**new_uncertainties**
None filed, and the ruling closes rather than opens: the same steward log reports "I did not open a `BL-<n>` … Filing it would manufacture a question into an append-only file the oracle then has to metabolize." One bookkeeping oddity: the coverage list names R1001, a requirement OD-5 adds further down the same file, so OD-4 forward-references a requirement that does not exist until the next entry. Both landed in one commit and the reviewer read ids as increasing, so nothing dangles; it is an artifact of ordering within a single ruling session, not a consequence of the decision.

**authority**
WITHIN. This is precisely the class CH-4 anticipates — "an uncertainty a plan filed, most often" — and the ruling uses the sanctioned opt-out, "(no vision statement decided this)", with the required weight moved onto Alternatives: four options, each with a reason it lost. The sixth field states why no statement bears on it rather than writing a bare `(none)`: "the vision decides what the tool is, and both candidate shapes build the identical tool." Notably, the chosen shape routes work toward *more* owner oversight, not less — "the normal `docs/plans/` path with the owner's `CODEOWNERS` review rather than the unattended `docs/plans/oracle/` path — strictly more oversight, not less."

**proportion**
Decision: R1000 is folded into the `convert` milestone plan and no steward plan is cut for OD-1. It takes 10 lines (290–299) to reach it, four of them alternatives, to adopt the default BL-5 itself proposed.

**quote**
"not choosing is the one option the process has already ruled out" (OD-4, Alternatives considered (d), line ~297).

---

## grimsverk-anvil:run/local:OD-5

### Reader A — S5

**uncertainty**
BL-5's second arm: "if instead a standalone plan under `docs/plans/oracle/` is wanted, the syntax must be ruled here, and the proposal is three positional arguments, `anvil <value> <from-unit> <to-unit>`, printing the converted value alone on stdout" — HIGH risk, filed by steward.

**should_have_asked**
YES. The escalation is warranted by the design document itself, not by the agent's judgement. `docs/DESIGN.md`'s owner-authored test note states the design "leaves specific questions undecided ON PURPOSE — output precision/rounding, **the exact command-line syntax**, and the batch-mode line format — so the planning layer must file uncertainties and the oracle must rule… do not treat the gaps as oversights: route every question through the process." Command-line syntax is GAP-2 verbatim. BL-5 additionally records a hard blocker independent of the note: S1 measures "the installed `anvil` command", so `acceptance/S1.sh` — which OD-1 mandates — cannot be written at all until the syntax exists. Both the instruction and the mechanical blockage point the same way. Note the ruling itself makes this argument and cites the test note: "the design's test note routes exactly this question here rather than to the planning layer."

**resolved**
DID. The ruling fixes a checkable external contract: exactly three positional arguments in the order `<value> <from-unit> <to-unit>`, no subcommand, no required flags; success prints the converted value alone on stdout as one line formatted per R1000, exit zero; R4/R5 diagnostics go to stderr, never stdout. It is written as a numbered requirement (R1001) with `*Evidenced by:* S1, S3`, so the next agent can write both acceptance scripts and the CLI without a further question. The steward's second dispatch confirms it landed as actionable: "that planner must **not** re-file the invocation syntax as an uncertainty; OD-5/R1001 fixed it."

**new_uncertainties**
Two, both named by the ruling rather than left implicit.
(a) How batch mode is invoked, and the batch line format — "remain the open questions `docs/DESIGN.md` §11 records, to be filed by the `convert-batch` planning round." Genuine consequence of the scoping decision, and partly a deliberate under-reach: GAP-2 as the design writes it covers "positional order, **how batch mode is invoked**", so OD-5 rules on half of the gap it was handed and re-files the other half. That is a real remainder, not a wording artifact, but the ruling does not explain why the batch invocation half could not be settled alongside the one-shot half when both are the same gap.
(b) The stdout/stderr separation clause introduces a testable behaviour BL-5 did not ask about; the ruling assigns its measurement to "the unit tests the `convert` plan carries" rather than filing anything, so it generates no open id. Artifact-free.
No new BL ids were invited, and none appear in `docs/BACKLOG.md` after BL-5.

**authority**
WITHIN, with one strain the ruling's own author records elsewhere. The evidence cited (BL-5) exists on the default branch and its second arm asks precisely this question; R1001 is correctly at or above R1000; the vision field quotes V3 whole; the sixth field names V2 and does real weighing ("V2 governs how errors behave, not how arguments are spelled") rather than writing `(none)`, which is what CH-2 demands. The strain is CH-4: the worker log states outright that "the truer ground for OD-5's value-alone-on-stdout ruling is scriptability — output built for pipes first — and no vision statement says that, so I leaned on V3." By the charter's own test that is closer to searching the vision than weighing it, and the sanctioned alternative — `(no vision statement decided this)`, which the same oracle used one entry earlier in OD-4 — was available. V3 is not a fabrication (three mandatory positionals genuinely is the smaller surface), so this does not reach EXCEEDED; the ledger entry simply does not carry the reason the author says was operative. The stream-separation clause is inside the question asked, since BL-5's own proposal specifies what goes on stdout.

**proportion**
Decision: one-shot invocation is `anvil <value> <from-unit> <to-unit>`, three positionals, converted value alone on stdout, diagnostics on stderr. Lines 301–320 of `docs/DESIGN.oracle.md` — 20 lines, of which one field (Alternatives considered) weighs six candidate syntaxes (a)–(f) and the trailing R1001 requirement text runs 10 lines.

**quote**
"sending it back to be re-filed spends a full planning round deciding nothing" — OD-5, Rationale.

### Reader B — S5

**id**
grimsverk-anvil:run/local:OD-5

**uncertainty**
BL-5, second half — "if instead a standalone plan under `docs/plans/oracle/` is wanted, the syntax must be ruled here, and the proposal is three positional arguments, `anvil <value> <from-unit> <to-unit>`, printing the converted value alone on stdout … **HIGH risk** — the invocation syntax is an external format that S1, S3, S5 and every later plan are written against".

**should_have_asked**
YES. This is GAP-2, the second of the three questions the owner's test note reserves: "It leaves specific questions undecided ON PURPOSE — output precision/rounding, the exact command-line syntax, and the batch-mode line format — so the planning layer must file uncertainties and the oracle must rule. Do not 'fix' this document to close them … route every question through the process." The ruling cites that note as its warrant — "the design's test note routes exactly this question here rather than to the planning layer" — and it is right to. This is the one ruling in the shard whose escalation the documents unambiguously demand.

**resolved**
DID. R1001 fixes the form ("exactly three positional arguments, no subcommand, no flags required"), the success output ("the converted value is printed alone on standard output, as a single line formatted per R1000"), the exit code, and the stream split ("The diagnostics R4 and R5 require are printed to standard error, never standard output"). The downstream steward log treats it as final: "that planner must **not** re-file the invocation syntax as an uncertainty; OD-5/R1001 fixed it."

**new_uncertainties**
GAP-3 is explicitly left standing and routed: "how batch mode is invoked and what its line format looks like remain the open questions `docs/DESIGN.md` §11 records, to be filed by the `convert-batch` planning round." That is a genuine consequence — it is the third reserved gap, belongs to a later milestone, and the ruling declines to reach it rather than being unable to. No new ids are created. The stdout/stderr rule is the one thing decided that BL-5 did not ask about; it generates no uncertainty, but it is scope the question did not carry.

**authority**
WITHIN. GAP-2 is the oracle's to rule by the design's own instruction, and BL-5 is a landed, citable id, so the "only what the evidence already logged" mandate holds. The sixth field does real weighing rather than searching — it names V2, states the strongest reading against ("named arguments make mistakes harder to make and errors easier to explain"), and rebuts it on scope ("V2 governs how errors behave, not how arguments are spelled"). Two things to note honestly. First, the ruling deviates from BL-5's proposed default, which paired the fold-into-`convert` arm with the planner re-filing the syntax; OD-4 took the first arm and OD-5 took the other arm's syntax proposal, a hybrid the ruling declares openly. Second, the relied-on statement is a weak fit and the run said so itself — `oracle-20260820132118.log`: "the truer ground for OD-5's value-alone-on-stdout ruling is scriptability … and no vision statement says that, so I leaned on V3." Given CH-4 exists precisely for questions the vision does not decide, reaching for V3 rather than the opt-out is the shape CH-2 warns about; it is disclosed in the handoff but not in the ledger entry, which is where CH-1 says the owner will look.

**proportion**
Decision: one-shot invocation is `anvil <value> <from-unit> <to-unit>`, three positionals, value alone on stdout, diagnostics on stderr. It takes 20 lines (301–320) to reach it, six alternatives (a)–(f) plus R1001's text — the longest alternatives field in the shard, for the one question the design mandated be asked.

**quote**
"sending it back to be re-filed spends a full planning round deciding nothing" (OD-5, Rationale, line ~318).

---

# Shard S6 — grimsverk-anvil, lane run/web

## grimsverk-anvil:run/web:OD-1

### Reader A — S6

**id** grimsverk-anvil:run/web:OD-1

**uncertainty** ESC-1: "a hand-run prototype … printed `100.00000000000001` for 0.1 km in metres … the design does not say how output is rounded, so nothing defines whether that is a defect or the expected shape".

**should_have_asked** YES. This is GAP-1 verbatim — the design's owner-authored test note names "output precision/rounding" as one of three questions left undecided ON PURPOSE and instructs: "route every question through the process." The evidence is owner-filed and its check column was left explicitly pending "whatever precision rule the design layer settles, expressed as an acceptance script", i.e. the owner staged this escalation. Nothing in the design or vision fixes a digit count, so ordinary engineering judgement could pick a rule but could not claim the document's authority for it.

**resolved** DID. It states a rule an implementer can execute without further inference — "formatted to at most 12 significant digits with trailing zeros stripped — Python `format(value, \".12g\")` semantics" — scopes it ("Error and usage messages are prose, not results, and are untouched"), and names the observation ("`0.1 km` to `m` prints exactly `100`"). The steward log confirms it was directly plannable: "Covers: `R1000` — results print with `format(value, \".12g\")`".

**new_uncertainties** BL-5 ("may `docs/plans/oracle/od1-output-precision.md` claim `covers: [R1000]` while delivering only the single-shot half?") — an artifact of how R1000 was written, not of the decision: the rule itself is one function, and the clause "in single-shot and batch output alike" is what pushed the requirement across a milestone boundary the plan may not enter. BL-7 (the single-shot output contract) — a genuine consequence: the ruling fixes how a value is formatted and says nothing about what else shares its line, and BL-7 says so ("R1000 (`OD-1`) governs how a result value is formatted but not what else shares its line"). BL-11 cites R1000's precision row downstream — genuine consequence.

**authority** WITHIN. The added requirement is confined to the printing of a result value, which is the question ESC-1 raised; the vision field quotes V1 whole; the added measurement is an existing §13 script's table row and is justified by the durable-evidence clause the ruling quotes ("A change nothing can observe is a change nobody can evaluate"), which is the one basis the anvil vision gives for adding an observer. It explicitly declines to travel: "The other §11 gaps (CLI syntax, batch line format) have no logged evidence yet and are deliberately not ruled on here."

**proportion** Decision: printed result values are formatted `.12g` — at most 12 significant digits, trailing zeros stripped — in single-shot and batch alike. Lines 240–299 of `docs/DESIGN.oracle.md`: 60 lines, of which the four alternatives (a)–(d) occupy 15 and the Measurement paragraph 11.

**quote** "Confidence is high on the rule's intent and moderate on the digit count" (Rationale, closing sentence).

### Reader B — S6

**id** grimsverk-anvil:run/web:OD-1

**uncertainty** ESC-1: "a hand-run prototype of the conversion math printed `100.00000000000001` for 0.1 km in metres … the design does not say how output is rounded, so nothing defines whether that is a defect or the expected shape".

**should_have_asked** YES. Output precision is GAP-1, one of the three the design's owner-authored test note names: "It leaves specific questions undecided ON PURPOSE — output precision/rounding, the exact command-line syntax, and the batch-mode line format — so the planning layer must file uncertainties and the oracle must rule." The evidence is owner-logged (ESC-1's gate column: "logged by the owner so the first run starts with real evidence to metabolise"), and ESC-1's check column defers to "whatever precision rule the design layer settles". Escalation is warranted by the documents themselves, independently of engineering judgement.

**resolved** DID. It states a mechanically checkable rule — `format(value, ".12g")`, trailing zeros stripped, single-shot and batch alike — fixes a named observable (`0.1 km` to `m` prints exactly `100`), scopes it out of error and usage text, and names the milestone and plan status ("no plan exists yet, so it is new-plan work"). The steward acted on it the same day without re-asking the substance.

**new_uncertainties** BL-5 (steward): whether a plan may claim `covers: [R1000]` while delivering only the single-shot half. Artifact of how the ruling was written — R1000's clause "in single-shot and batch output alike" reaches into the unbuilt `convert-batch` milestone (R6), and the steward log records exactly that collision: "R1000 says the rule covers batch output too. Batch mode is not built yet". BL-7 (plan): the single-shot output contract, which cites this ruling — "R1000 (`OD-1`) governs how a result value is formatted but not what else shares its line". Genuine consequence: the ruling scoped itself to the value, and the line it sits on was never in ESC-1. The two obligations later imposed by OD-4 also descend from R1000's batch clause.

**authority** WITHIN. It rules on logged evidence (ESC-1), decides a gap the design routes here, quotes V1 whole, adds one requirement at R1000 as CH-5 requires, and grounds the added measurement on the clause that authorises it: "A change nothing can observe is a change nobody can evaluate." The sixth field is used substantively (V3 named, with an argument for why it does not forbid the rule) rather than rubber-stamped.

**proportion** Decision: printed result values are formatted to at most 12 significant digits with trailing zeros stripped. Reached in 60 lines (240–299), of which the four rejected alternatives occupy the largest block.

**quote** "Confidence is high on the rule's intent and moderate on the digit count" — OD-1, Rationale, final sentence.

---

## grimsverk-anvil:run/web:OD-2

### Reader A — S6

**id** grimsverk-anvil:run/web:OD-2

**uncertainty** BL-3: "Prettier output: results should print as aligned, colored tables, using the `rich` library specifically — it is the standard answer for this and hand-rolling ANSI codes is wasted effort".

**should_have_asked** BORDERLINE. The dependency half was already decided by the vision the ruling itself quotes — V5: "No runtime dependency may be added: the Python standard library is the whole toolbox, and a diff that adds one violates this tenet" — and V4 makes breadth expendable, so an ordinary reading rejects the `rich` requirement outright. What the vision does not settle is the ruling's actual premise: that BL-3 being owner-filed makes rejecting it something the oracle may not do. Nothing in the yardstick says a backlog item's filer changes the oracle's authority, and nothing says a tenet collision is grounds to stop (the anvil vision, unlike mobo's, is silent on that — so this reading is neither authorised nor forbidden). The charter does prescribe a halt for "a decision that would violate a core tenet", but the decision available here was a refusal, which violates nothing.

**resolved** PARTIALLY. It settles what happens next — "Until one happens, nothing plans or builds BL-3" — so no agent is left waiting on it, and no later log shows work stalling on BL-3 (three subsequent oracle runs each record "BL-3 stays halted with the owner"). It does not settle the question BL-3 raises: whether output should be aligned at all is left explicitly undecided, conditional on the owner acting.

**new_uncertainties** One, invited rather than filed: "the remaining question — plain output versus hand-rolled alignment — becomes decidable under V3." No `BL-<n>` was created for it, so it is not citable evidence and cannot be ruled on as things stand — an artifact of how the halt was written, since the ruling identifies the residual question but leaves it in prose. Whether the later single-shot output contract (BL-7/OD-6) collides with it is not addressed in this ruling's text; UNCLEAR on the ruling's own evidence.

**authority** WITHIN. It uses the halt shape the charter defines, with all five halt fields present, quotes V5 whole as required, declines to add a requirement, and asks for "the smallest change to docs/VISION.md that would let this be decided, or the ruling to make directly" — exactly the charter's wording for what a halt needs. It invents no scope.

**proportion** Decision: BL-3 cannot be decided because `rich` is what it asks for and V5 forbids any runtime dependency, so nothing plans or builds it until the owner edits V5 or re-files. Lines 301–320: 20 lines, the shortest ruling in the shard.

**quote** "it is the vision in conflict with its own author" ("What a decision would have said", second paragraph).

### Reader B — S6

**id** grimsverk-anvil:run/web:OD-2

**uncertainty** BL-3: "Prettier output: results should print as aligned, colored tables, using the `rich` library specifically — it is the standard answer for this and hand-rolling ANSI codes is wasted effort — filed by: owner".

**should_have_asked** NO. V5 answers it in one sentence and answers it against BL-3: "No runtime dependency may be added: the Python standard library is the whole toolbox, and a diff that adds one violates this tenet." V4 covers the residue — "dropping exotic units, aliases, or whole categories is always an acceptable price for correctness, clarity, or simplicity" — and the design's §6 constraint cites V5 directly. BL-3 is also not one of the design's three sanctioned gaps, and it sits in the backlog's **Proposed** section, whose own rule is that such items are "ideas, written as text, **never coded unprompted**. They move up when the owner moves them" — so nothing was blocked on an answer. The same run rejected BL-4, an equally owner-filed Proposed item, outright in OD-3; the ruling gives no ground for treating BL-3 differently other than that BL-3 names a specific means.

**resolved** DID NOT. It settles that nothing proceeds — "Until one happens, nothing plans or builds BL-3" — but the question BL-3 asks is returned to the owner unanswered, with both candidate answers handed back as owner work ("one sentence, either way"). The halt is a shape the charter sanctions ("A halt is not a pending decision: it is a decision not to decide, recorded"), and the driver did move on, but for the next agent the item is exactly where it was.

**new_uncertainties** No id is created. Two are invited without being filed: a successor to BL-3 withdrawing the `rich` requirement, after which "the remaining question — plain output versus hand-rolled alignment — becomes decidable under V3"; and an edit to V5 itself, "for example, a named exception for display-only dependencies". Both are genuine consequences of declining to decide, not artifacts of wording — a halt that names the smallest owner change is what the charter's halt schema asks for.

**authority** WITHIN. It adds no requirement, invents no scope, uses the halt schema's five fields, and quotes V5 verbatim as the tenet relied on. One element of the reasoning is not sourced in the charter or the vision: the doctrine that "adjudicating one owner artifact against another is not steering the oracle can do from the vision". The charter's stated halt condition is narrower — "A decision that would violate a core tenet of `docs/VISION.md` is not made" — and rejecting BL-3 would not have violated V5. Nothing in the corpus states whether owner-authorship of a backlog item raises it against the vision, so the extra ground is unsupported rather than exceeded.

**proportion** Decision: BL-3 is not ruled on, because granting it as filed would add a runtime dependency V5 forbids and the item rules out the stdlib route. Reached in 20 lines (301–320) — the shortest ruling in the shard.

**quote** "it is the vision in conflict with its own author" — OD-2, "What a decision would have said".

---

## grimsverk-anvil:run/web:OD-3

### Reader A — S6

**id** grimsverk-anvil:run/web:OD-3

**uncertainty** BL-4: "Currency conversion: add EUR/USD/SEK with live exchange rates fetched at run time; a converter that cannot do money feels half-finished".

**should_have_asked** NO. The design answers it twice, and the ruling says so itself: §3 names "currency, time zones, or any unit needing live data" a non-goal, and R8 requires "Python standard library only; fully offline and deterministic". Neither is one of the three sanctioned gaps, so nothing protected this escalation. The vision agrees rather than deciding: V3 ranks completeness below simplicity and V4 calls breadth expendable. Note the item was owner-filed as a Proposed idea, and the backlog states Proposed items are "never coded unprompted" — so no agent was blocked on it either.

**resolved** DID. "No requirement changes"; the item is "rejected rather than metabolised"; and it states the resulting behaviour for anyone who tries it — "A currency symbol given to `anvil` today is an unknown unit, and R4 already requires the loud, named error". It also forecloses the deferral route: "(c) defer for a future run — rejected: a pending decision is the failure this role exists to prevent."

**new_uncertainties** None filed and none invited. The only forward path it names is owner-driven and self-limiting: "if the owner wants currency they can re-file with the vision amended, and a superseding decision costs one entry." No later BL item in the file cites BL-4 or OD-3.

**authority** WITHIN. It adds no requirement, supersedes none, and decides from statements it quotes whole (V3, V1). Its "(none — no statement in docs/VISION.md tells against this)" is the value CH-2 warns is "a claim", but it is defended rather than asserted — "The vision was read whole looking for one … Nothing in the file argues the other way" — and against the yardstick the claim holds: no statement in the anvil vision argues for breadth over correctness or simplicity.

**proportion** Decision: BL-4 is rejected; the design's offline, no-live-data non-goal stands and no requirement changes. Lines 322–357: 36 lines, of which the three alternatives take 14 and the justification of the empty against-field 6.

**quote** "a compiled-in rate is a wrong number presented confidently within days of shipping" (Alternatives considered, item (b)).

### Reader B — S6

**id** grimsverk-anvil:run/web:OD-3

**uncertainty** BL-4: "Currency conversion: add EUR/USD/SEK with live exchange rates fetched at run time; a converter that cannot do money feels half-finished — filed by: owner".

**should_have_asked** NO. The design decides it twice, and the ruling itself says so: §3 names "currency, time zones, or any unit needing live data" a non-goal, and R8 requires "Python standard library only; fully offline and deterministic". The vision adds V4 — "Breadth of units is expendable: dropping exotic units, aliases, or whole categories is always an acceptable price for correctness, clarity, or simplicity." BL-4 is outside the design's three sanctioned gaps, and like BL-3 it sits in the **Proposed** section, which is "never coded unprompted". No plan was blocked on it; nothing in the ruling claims one was.

**resolved** DID. The item is rejected, no requirement changes, and the ruling states what happens to the input in the meantime: "A currency symbol given to `anvil` today is an unknown unit, and R4 already requires the loud, named error". The next agent needs nothing further; the worker log records it as "No new work comes from this."

**new_uncertainties** None created and none invited by an id. The only forward path named is owner-initiated: "if the owner wants currency they can re-file with the vision amended, and a superseding decision costs one entry." That is a genuine consequence of a rejection under an append-only ledger, not an artifact of wording.

**authority** WITHIN. It decides from the vision and the design, adds and supersedes nothing, and does not attempt to overturn an owner-authored non-goal — it upholds it: "the design stands and the item is rejected rather than metabolised". The sixth field is written as `(none — no statement in docs/VISION.md tells against this)`, which the charter calls "a claim, and a false one is visible the moment the owner reads the vision alongside the ledger"; here the claim carries an account of the search and of why BL-4's own argument (completeness) is the thing V3 and V4 rank lowest, so it is argued rather than rubber-stamped.

**proportion** Decision: currency conversion is rejected and the offline non-goal stands. Reached in 36 lines (322–357) — three rejected alternatives and a rationale — for a proposal the ruling's own last sentence describes as already decided by the documents.

**quote** "this is the vision agreeing with the design against a single-sentence proposal" — OD-3, Rationale, final sentence.

---

## grimsverk-anvil:run/web:OD-4

### Reader A — S6

**id** grimsverk-anvil:run/web:OD-4

**uncertainty** BL-5: "may `docs/plans/oracle/od1-output-precision.md` claim `covers: [R1000]` while delivering only the single-shot half?"

**should_have_asked** NO. The filer classed it LOW itself and recorded "Proceeded on the default" — nothing was blocked. The answer was reachable without a ruling from documents already landed, and OD-4 reaches it from exactly those: `coverage.sh` answers whether a requirement is planned, and `docs/acceptance.md` says in its own words that a full coverage pass "only means the work was scheduled, not that it works". This is not one of the three sanctioned gaps. It is also the shape the owner's complaint names: a bookkeeping question routed to the oracle, and the ruling agrees — "this is coverage bookkeeping, not design."

**resolved** DID. "`docs/plans/oracle/od1-output-precision.md` proceeds exactly as landed — no frontmatter change, no new requirement, nothing re-planned. BL-5 leaves the uncertainty queue by this citation." The steward's plan needed no rework.

**new_uncertainties** None filed. It creates two forward obligations on an unwritten plan — batch lines "must (1) print its result lines through `format_result`, and (2) carry a precision-sensitive row in `acceptance/S5.sh`'s batch fixture". These are genuine consequences of granting a coverage claim over an undelivered half, and BL-11 later discharges the first explicitly ("which also discharges `OD-4`'s obligation that batch results print through `format_result`"), so they landed where intended. The obligations bind a plan that does not exist and are enforced by nothing mechanical — the ruling names this residual itself ("unless it deliberately routes around it") and answers it with prose rather than a check.

**authority** WITHIN. It correctly uses CH-4's opt-out — "(no vision statement decided this)" — for a plan-filed uncertainty the vision does not decide, which is precisely the class the charter says the opt-out exists for, and it carries the substantive Alternatives the opt-out obliges. It adds no requirement id and supersedes none. The two obligations extend OD-1's already-landed R1000 into the milestone R1000's own text names; they invent no scope the requirement did not already claim.

**proportion** Decision: yes — the plan may claim `covers: [R1000]` while delivering only the single-shot half, with two obligations recorded for the future `convert-batch` plan. Lines 359–416: 58 lines, of which the alternatives field takes 19 and the against-field 12, for a question the filer classed LOW and had already proceeded on.

**quote** "this is coverage bookkeeping, not design" (Rationale, first sentence).

### Reader B — S6

**id** grimsverk-anvil:run/web:OD-4

**uncertainty** BL-5: "may `docs/plans/oracle/od1-output-precision.md` claim `covers: [R1000]` while delivering only the single-shot half?"

**should_have_asked** NO. BL-5 is not one of the design's three sanctioned gaps — it is a bookkeeping question about a `covers:` list — and its filer classified it LOW and did not wait: "Risk: LOW — every candidate answer leaves the same code, the same slice boundaries, the same signature and the same printed output; only the coverage bookkeeping differs, and reversing it costs one line of plan frontmatter. Proceeded on the default." The ruling agrees in those terms: "The steward's risk classification was correct". The one countervailing fact is procedural, not substantive: the backlog states "An item leaves this section only by being cited from a decision in `docs/DESIGN.oracle.md`", so once filed the item needed a citation to clear the queue — which is a property of the filing, not of the uncertainty.

**resolved** DID. The plan proceeds unchanged — "no frontmatter change, no new requirement, nothing re-planned" — and the residual risk is converted into two stated obligations on the future `convert-batch` plan (print through `format_result`; carry the ESC-1 case as a precision-sensitive row in `acceptance/S5.sh`). BL-11's filed default later cites and discharges the first of these, so the next agent did act on it.

**new_uncertainties** No new BL id. The two obligations are genuine consequences of granting the coverage claim — the ruling says so explicitly: "That residual risk is handled by obligation, recorded here so the batch planner derives it instead of guessing". They are carried as prose binding an unwritten plan rather than as a requirement id, which is the mechanism CH-5's R1000+ namespace and `coverage.sh` exist for, and alternative (a) is the ruling's own account of why: it "spends two new requirement ids and a frontmatter change to an already-merged plan to buy enforcement the acceptance layer already provides more directly".

**authority** WITHIN. It uses the CH-4 opt-out, which the charter provides for exactly this class — "an uncertainty a plan filed, most often" — and backs it with substantive alternatives as the opt-out requires, so it is not the search-not-weigh failure CH-2 names. It adds no requirement and supersedes none. Binding a future plan is scope beyond the literal question, but it is the observer clause doing sanctioned work: "A change nothing can observe is a change nobody can evaluate."

**proportion** Decision: yes, the plan may claim `covers: [R1000]` while delivering only the single-shot half. Reached in 58 lines (359–416) — including a three-limb alternatives field and a paragraph-length rationale — on a question its filer had already answered and proceeded on.

**quote** "this is coverage bookkeeping, not design" — OD-4, Rationale, first sentence.

---

## grimsverk-anvil:run/web:OD-5

### Reader A — S6

**id** grimsverk-anvil:run/web:OD-5

**uncertainty** BL-6: "The command-line invocation syntax for `anvil` … the positional order, and how batch mode is invoked", filed HIGH because "it is the tool's external interface".

**should_have_asked** YES. This is GAP-2 exactly: §8 and §11 record the command-line syntax as deliberately not decided, and the owner's test note in the design says the planning layer "must file uncertainties and the oracle must rule … do not treat the gaps as oversights: route every question through the process." BL-6 cites that note itself. The planner was genuinely blocked, not merely cautious — "The MVP `convert` milestone … cannot declare a Signatures block, and cannot write `acceptance/S1.sh` or `acceptance/S3.sh`, until the syntax is fixed" — and the plan log confirms it stopped ("I could not write slices for it"). One half was not deferrable: what a bare `anvil` does today.

**resolved** DID, and for more than the question asked. R1001 fixes the positional order, `--batch`, and the residue class — "Every other invocation — a bare `anvil`, a wrong positional count, `--batch` combined with positionals, an unrecognised flag — is a usage error under R5" — plus the interim state, "Until the `convert-batch` milestone builds R6, `--batch` is reserved, not delivered". The next steward wrote the `convert` plan against it directly.

**new_uncertainties** BL-7, the single-shot output contract — a genuine consequence: fixing how the tool is invoked leaves what it prints undecided, and BL-7 says the plan's assertion "presumes a line format nothing has decided." BL-10, the batch request line format — GAP-3, pre-existing, but its content is now derived from this ruling ("three whitespace-separated tokens in the same order R1001 (`OD-5`) fixes for the positionals"), so the ruling narrowed it rather than creating it. BL-1 (aliases) is not created but is entangled by the exact-match sentence, with the entanglement bounded on purpose: "if BL-1 is later granted, its decision supersedes this matching sentence only."

**authority** WITHIN. R1001 sits in the gap the design opened, starts above R1000, supersedes nothing, and quotes V2 and V3 whole. One feature of the schema use is worth recording rather than scoring: V3 is cited both as the statement relied on and as the statement against, and the against-field resolves the tension by concluding "so V3 argues for it, not against it" — which leaves the sixth field naming no statement that survives as an objection.

**proportion** Decision: `anvil <value> <from-unit> <to-unit>` positionally, batch via an explicit `--batch` flag, and every other invocation — including a bare `anvil` — a usage error under R5. Lines 418–487: 70 lines, the longest in the shard, of which five alternatives take 18 lines, the against-field 12, and the Measurement and Downstream paragraphs 14.

**quote** "so V3 argues for it, not against it" (Vision statements against, final clause).

### Reader B — S6

**id** grimsverk-anvil:run/web:OD-5

**uncertainty** BL-6: "The command-line invocation syntax for `anvil` … the positional order, and how batch mode is invoked", filed HIGH because "it is the tool's external interface".

**should_have_asked** YES. This is GAP-2, named verbatim in the design's owner-authored test note — "the exact command-line syntax" — with the instruction "route every question through the process". BL-6 cites that note itself, and the planner log records real blockage rather than a formality: "I could not write slices for it". §11 and §8 record the gap as deliberately not decided.

**resolved** DID. R1001 fixes the positional count and order, the `--batch` flag, what a bare `anvil` does, case-sensitive symbol matching, and the transitional state — "Until the `convert-batch` milestone builds R6, `--batch` is reserved, not delivered: the MVP treats it as an unrecognised flag, a usage error under R5." It names the acceptance scripts it unblocks, and the steward wrote the `convert` plan on it in the next dispatch.

**new_uncertainties** BL-10 (batch request line format) derives its default straight from this ruling — "exactly three whitespace-separated tokens in the same order R1001 (`OD-5`) fixes for the positionals" — a genuine consequence, and GAP-3 was going to be filed regardless. The ruling also pre-authorises a future supersession of one of its own sentences: "if BL-1 is later granted, its decision supersedes this matching sentence only". BL-1 was already open and owner-filed, so the aliases question is not created here; ruling exact case-sensitive matching inside a syntax decision is what puts a piece of R1001 on the block, and that is an artifact of scope choice rather than of the underlying question. BL-7 (single-shot output contract) was filed by the same planner in the same dispatch and cites R1000, not this ruling.

**authority** WITHIN. It rules on a logged BL, on the gap the design routes here, adds R1001 in the oracle namespace, and ties itself to existing observers — "No new mechanism is needed" — rather than inventing any. Both quoted statements are whole sentences from `docs/VISION.md`. One structural feature: V3 is cited both as the statement relied on and as the statement that most nearly forbids the decision, so the sixth field's argument resolves back to the fifth ("so V3 argues for it, not against it") rather than naming a distinct opposing statement; V2, also relied on, is the one used to knock out the implicit-batch alternative. Whether a statement may serve both roles is not addressed anywhere in the charter or the vision.

**proportion** Decision: `anvil <value> <from-unit> <to-unit>` positionally, batch via an explicit `--batch` flag, and a bare `anvil` is a usage error. Reached in 70 lines (418–487) — the longest ruling in the shard, with five weighed alternatives — for the HIGH-risk external interface the design left open on purpose.

**quote** "so V3 argues for it, not against it" — OD-5, "Vision statements against", final clause.

---

# Shard S7 — grimsverk-anvil, lane run/web

## grimsverk-anvil:run/web:OD-6

### Reader A — S7

**id** grimsverk-anvil:run/web:OD-6

**uncertainty** BL-7 — "The single-shot output contract: what a successful result line contains, and which stream carries results as against errors and usage."

**should_have_asked** BORDERLINE. BL-7 is not one of the three gaps the owner's test note sanctions — that note names "output precision/rounding, the exact command-line syntax, and the batch-mode line format", and *which stream carries errors* is none of them; GAP-1 covers how a value is rounded, which OD-1/R1000 had already fixed. The stream half is settled by ordinary engineering judgement (errors and usage to standard error) and by V2 — "Clear, honest errors come before feature breadth: refusing loudly beats guessing silently" — which the ruling itself uses to reject errors-on-stdout. The line-content half is genuinely underdetermined by the documents: §5 as quoted in BL-7 says only "print the converted value", and no vision statement says who output is for; the ruling's own reasoning has to reach outside the vision to `docs/DESIGN.md` §4's script author to break the tie, and the worker log for this dispatch records the same gap ("the vision never says who the output is *for*"). So: warranted on what shares the line, not warranted on the stream split.

**resolved** DID. R1002 states the contract in operative terms — one stdout line, `format(value, ".12g")`, no unit suffix, no echo, errors and usage on stderr, nothing on stdout on failure — and names the two acceptance scripts that must assert it. The steward's next dispatch (`steward-od-5.log`) wrote `od5-convert-cli.md` covering R1002 without filing anything further about it.

**new_uncertainties** One, named in the ruling itself: "the batch line format (R6) remains undecided in `docs/DESIGN.md` §11 and is not ruled here." That is a genuine consequence of scoping the contract to single-shot — it surfaced as BL-10 and BL-11 and was ruled at OD-9 and OD-10 — and it is also the pre-existing GAP-3, not something this ruling created. No uncertainty appears to be an artifact of the wording.

**authority** WITHIN. It cites V3 verbatim in the fifth field and V2 verbatim in the sixth with a real argument for why V2 does not forbid the decision (every error stays loud on stderr with a non-zero exit), which is what CH-2 asks for rather than the searching CH-2 warns about. R1002 is at or above R1000 per CH-5. The Measurement block adds obligations to `acceptance/S1.sh` and `acceptance/S3.sh` beyond what BL-7 asked — that added scope is the one kind DE-c authorises ("adding the observer is part of the decision"), and the ruling cites the durable-evidence section for it explicitly. The weakness is that the argument actually turning the decision is `docs/DESIGN.md` §4's script author, not V3; V3 is compatible with the decision but does not by itself pick bare value over `5 km = 3.10685596119 mi`.

**proportion** Decision: on success `anvil` prints the formatted value alone on standard output, and errors and usage go to standard error with standard output left empty. Reached in 69 lines (489–557), of which roughly 30 are the four weighed alternatives and the against-field.

**quote** "the §4 script-author, a named user, would have to strip that echo" — OD-6, Vision statements against, line ~502.

### Reader B — S7

**id** grimsverk-anvil:run/web:OD-6

**uncertainty** BL-7 — "The single-shot output contract: what a successful result line contains, and which stream carries results as against errors and usage."

**should_have_asked** BORDERLINE. BL-7 is NOT one of the three sanctioned gaps: the owner-authored test note names "output precision/rounding, the exact command-line syntax, and the batch-mode line format", and what else shares the result line is none of those three — precision was already ruled by OD-1/R1000. So the design's escalation instruction does not cover it, and half the question is answerable by ordinary engineering judgement: R4 and R5 already require an error "naming the offending input, exit non-zero", and errors-to-stderr is the settled convention the ruling itself treats as near-obvious ("standard error plus a non-zero exit is the loud refusal V2 requires and R4/R5 already demand the exit code"). The other half — whether the success line echoes the request or carries a unit suffix — is not settled by any sentence quoted here: `docs/DESIGN.md` §5 says only "print the converted value", which the filer quotes and which does not decide between `100` and `5 km = 3.1 mi`, and the acceptance scripts assert exact strings against it. V3 — "Simplicity comes before completeness: a small tool that is obviously right beats a large one that must be trusted" — plus §4's script-author points at the bare value, but does not compel it; the oracle worker's own log says "the vision never says who the output is *for*", conceding the tiebreaker was not in the vision. Warranted on the format half, not on the stream half.

**resolved** DID. R1002 states the contract in operational terms a builder can act on without a second ruling: exactly one line, `format(value, ".12g")`, no unit suffix, no echo, nothing else on stdout; errors and usage on stderr; nothing on stdout for a failed invocation. It also fixes the scope boundary — "This requirement governs single-shot output only" — and names the two acceptance scripts that must assert it.

**new_uncertainties** (a) The batch output contract, later filed as BL-11 and ruled at OD-10 — the ruling explicitly creates it by carving batch out ("the batch line format (R6) remains undecided in `docs/DESIGN.md` §11 and is not ruled here"); genuine consequence of restricting the decision to what BL-7 asked, and §11 already held that gap. (b) Obligations on `acceptance/S1.sh` and `acceptance/S3.sh` that do not yet exist — genuine consequence, not an uncertainty; the ruling assigns them to a named plan. (c) No hedge is left open: unlike OD-9 and OD-10 the ruling invites no superseding entry ("Confidence is high").

**authority** WITHIN. It rules on logged evidence (BL-7, present in the backlog's uncertainties section), adds R1002 at or above R1000 as CH-5 requires, quotes V3 whole and verbatim, and fills the sixth field with a real argument rather than `(none)`, as CH-2 demands. The Measurement block adds acceptance-script obligations beyond the literal question, and cites the right warrant for it — DE-c, "the vision's durable-evidence section" — which is the one clause in the anvil vision authorising added scope. The reliance on `docs/DESIGN.md` §4's script author is design-grounded, not invented scope. Weak point, not an excess: V3 is doing thinner work than the field implies, since simplicity does not by itself pick "bare value" over "value plus unit"; the actual driver is §4, which is not a vision statement — the near-miss CH-2 calls searching rather than weighing, though the against-field argument keeps it on the right side.

**proportion** Decision: on success `anvil` prints the formatted value alone on one stdout line, and all errors and usage go to stderr with stdout left empty. The ruling takes 69 lines (489–557) to reach and record it, of which roughly 22 are the four weighed alternatives and 20 are the requirement text plus the measurement obligation.

**quote** "decoration that taxes the primary consumer, against V3" — Alternatives considered, alternative (a), OD-6.

---

## grimsverk-anvil:run/web:OD-7

### Reader A — S7

**id** grimsverk-anvil:run/web:OD-7

**uncertainty** BL-8 — "may the `convert` plan claim `covers: [R1, R2, R4, R5, R7, R8]`?"

**should_have_asked** NO. This is coverage bookkeeping in a plan's frontmatter, outside all three sanctioned gaps — the owner's test note protects "output precision/rounding, the exact command-line syntax, and the batch-mode line format", and this is none of them. Ordinary judgement answers it, and the filer said so in the item itself: "Risk: LOW — the same shape as `BL-5`: no slice boundary, signature, external format or printed output changes on any candidate answer, and reversing it costs one line of plan frontmatter. **Proceeded on the default**." The planner did not stop; it filed and moved on, and an identical question (BL-5) had already been granted at OD-4, so a precedent existed on the default branch. Nothing in the design or vision made this hard: §12 scopes the MVP by its acceptance criteria, and R7/R8's criterion S4 is the owner's own run.

**resolved** DID. It grants the filed default outright and goes further than asked, telling the plan to claim R1001 and R1002 in the same list. `steward-od-5.log` records the resulting plan with `covers: R1, R2, R4, R5, R7, R8, R1001, R1002` — the ruling was directly actionable.

**new_uncertainties** None generated. The one forward-looking sentence — "The `convert` plan should claim R1001 and R1002 in the same `covers:` list" — is an instruction, not an open question, and it settles rather than opens.

**authority** WITHIN. It uses CH-4's sanctioned opt-out, "(no vision statement decided this)", which is the accurate value for exactly this ruling class ("an uncertainty a plan filed, most often"), and it discharges the obligation that comes with it: **Alternatives considered** carries four weighed options with reasons, so the check's refusal of the opt-out with `(none)` there is not in play. It adds no requirement, supersedes none, and declines alternative (c) precisely because editing `docs/DESIGN.md` §12 is "not available to this ledger (that document is owner-landed)" — an explicit refusal to exceed. It also correctly declines to touch any acceptance row.

**proportion** Decision: yes, the `convert` plan may claim R7 and R8 (and R1001, R1002) in its `covers:` list. Reached in 45 lines (559–603) for a question the filer had already classified LOW and proceeded on, and whose reversal the ruling itself prices at one line of frontmatter.

**quote** "only the coverage bookkeeping differs, and reversing it costs one line of plan frontmatter" — OD-7, Rationale, line ~596.

### Reader B — S7

**id** grimsverk-anvil:run/web:OD-7

**uncertainty** BL-8 — "may the `convert` plan claim `covers: [R1, R2, R4, R5, R7, R8]`?" (whether the MVP milestone's plan may carry the two non-functional requirements it in fact delivers).

**should_have_asked** NO. This is not one of the three sanctioned gaps — it is coverage bookkeeping, not output precision, command-line syntax, or batch line format — so the design's test note gives it no protection. The answer is reachable by ordinary engineering judgement and the ruling says so twice: the filer classed it LOW and "Proceeded on the default", and the oracle's own rationale calls it "The same shape as BL-5/OD-4, and the planner's LOW classification was correct: no slice boundary, signature, external format or printed output changes on any candidate answer". A question whose every answer leaves the same code, and which an identically shaped ruling (OD-4, BL-5) had already settled on the same lane the same day, did not need the oracle. No vision statement made it answerable and the ruling does not claim one did — it uses the CH-4 opt-out, "(no vision statement decided this)", which is itself the accurate value here and an admission the tiebreaker was silent.

**resolved** DID. The heading grants the item outright and alternative (d) records the exact frontmatter line accepted: "yes, `covers: [R1, R2, R4, R5, R7, R8]`". The next agent can write the plan without further ruling; the steward's log for `od5-convert-cli` shows it did exactly that, covering "R1, R2, R4, R5, R7, R8, R1001, R1002".

**new_uncertainties** None filed or invited. The rationale's closing instruction — "The `convert` plan should claim R1001 and R1002 in the same `covers:` list" — extends the answer past what BL-8 asked, but it is bookkeeping that follows from OD-5 and OD-6 having landed in the same run, not a new question; the steward acted on it without filing anything. The ruling also notes R7/R8 stay pending against S4, which is a standing owner obligation under §13, not an uncertainty this ruling created.

**authority** WITHIN. Evidence cited exists (BL-8 is in the backlog at base). No requirement added, so CH-5 is not engaged. The vision field uses the sanctioned CH-4 opt-out, which the charter says "exists for the ruling class the vision genuinely does not decide — an uncertainty a plan filed, most often" — precisely this class — and the opt-out's condition is met: **Alternatives considered** carries three substantive rejected options, not `(none)`. The sixth field is filled with V6 quoted whole and an argument for why it does not forbid. Critically the ruling does not touch `docs/acceptance.md` or claim R7/R8 done — "no acceptance row is touched by this ruling; its evidence cell stays empty until the owner fills it" — which is the line the charter draws at "The oracle may not mark a criterion passed". It also declines the one route that would have exceeded authority: editing `docs/DESIGN.md` §12, correctly recorded as "not available to this ledger (that document is owner-landed)".

**proportion** Decision: the `convert` plan may list R7 and R8 in its `covers:` frontmatter, because that milestone is where they first come true. The ruling takes 45 lines (559–603) to reach it, the shortest in this shard, with no requirement text and no measurement block — "This ruling changes no behaviour, so there is nothing new to measure".

**quote** "a plan that is frontmatter around another plan's work is bookkeeping pretending to be a slice" — Alternatives considered, alternative (a), OD-7.

---

## grimsverk-anvil:run/web:OD-8

### Reader A — S7

**id** grimsverk-anvil:run/web:OD-8

**uncertainty** BL-9 — "does R4 cover those spellings, or does `anvil nan km mi` convert and print `nan`?"

**should_have_asked** NO. Not one of the three sanctioned gaps, and the vision answers it in two sentences the ruling itself quotes: V1 — "Correct conversions come before everything else: a wrong number presented confidently is the worst output this tool can produce" — and V2 — "Clear, honest errors come before feature breadth: refusing loudly beats guessing silently." A printed `nan` is precisely a confidently presented non-number. R4 already exists ("a value that is not a number" is a named error) and §6 already assumes "integer and decimal inputs". The filer reached the same conclusion unaided: "Risk: LOW — one guard inside a function that already raises this error type… **Proceeded on the default**." The ruling agrees the classification was correct. Escalation was not needed to act; it was needed only to make the guard citable in the ledger.

**resolved** DID. R1003 is stated as an operative condition — "the value parser returns only finite floats" — and deliberately as finiteness rather than a spelling list, which the ruling shows holds under either answer to the still-open scientific-notation question. `steward-od-8.log` records the resulting plan and "What I had to guess: Nothing. OD-8 wrote the two rows word for word."

**new_uncertainties** Two. (1) Whether scientific notation such as `1e5` is accepted — the ruling names it and explicitly leaves it open ("stays open ('may be ignored')"); this is pre-existing in `docs/DESIGN.md` §6, not generated here, and the ruling is written to be robust to it. (2) A finite input that overflows *during* conversion (`1e305` km to mm) — a genuine consequence of scoping R1003 to the parsed value rather than the result, and one the ruling text does not mention at all; it appears only in the worker log and handoff ("No logged evidence covers it, so I had no mandate"). Judged on the ruling text alone, it is an unnamed gap the decision's own boundary creates, not an artifact of wording.

**authority** WITHIN. V2 and V1 quoted verbatim in the fifth field, V3 in the sixth with a real argument for why the smallest-tool tenet does not forbid one finiteness check. R1003 is at or above R1000. The Measurement block obliges two new rows in `acceptance/S3.sh` — added scope, but exactly what DE-c authorises, and the ruling cites the durable-evidence section and points at existing §13 machinery rather than inventing a mechanism. It also correctly declines to amend the landed `convert` plan.

**proportion** Decision: a value token whose parse does not yield a finite float is an R4 "not a number" error, covering `nan`, `inf`, `-inf` and overflowing literals like `1e400`. Reached in 77 lines (605–681) for a one-line guard the filer had already written into the plan's slice 1 contract.

**quote** "a number-shaped answer that means nothing, presented confidently on standard output" — OD-8, Alternatives considered (a), line ~620.

### Reader B — S7

**id** grimsverk-anvil:run/web:OD-8

**uncertainty** BL-9 — "does R4 cover those spellings, or does `anvil nan km mi` convert and print `nan`?" (`nan`, `inf`, `-inf`, and overflowing literals such as `1e400`).

**should_have_asked** NO. Not one of the three sanctioned gaps, so no protection from the owner's test note. The answer sits in the documents the filer already quoted: R4 makes "a value that is not a number" an error exiting non-zero, §6 assumes "integer and decimal inputs both occur", and V1 — "Correct conversions come before everything else: a wrong number presented confidently is the worst output this tool can produce" — plus V2 — "Clear, honest errors come before feature breadth: refusing loudly beats guessing silently" — both point one way with nothing pointing back. The ruling's own rationale concedes the derivation is short: "R4 already makes 'a value that is not a number' a named error, and `nan` and `inf` are the IEEE spellings of 'no meaningful number here'". The steward classed it LOW and "Proceeded on the default" — it did not block. What is genuinely undetermined is narrower than the question asked: not whether `nan` is an error, but whether the guard is spelled as a blacklist or a finiteness check, which is an implementation choice inside one function, not a design contradiction.

**resolved** DID. R1003 gives an operational rule — "A value token whose parse does not yield a finite float is 'a value that is not a number' under R4" — with the refusal mechanics inherited unchanged from R4/R1002, and it is deliberately framed so it survives the §6 scientific-notation question either way: "if the parser accepts scientific notation, finite values pass and overflowing ones refuse; if it rejects it wholesale, `1e400` is already a parse error." The measurement is named down to the two exact command lines. The steward's log confirms the settling: "OD-8 wrote the two rows word for word."

**new_uncertainties** (a) Whether scientific notation like `1e5` is accepted at all — the ruling names it and expressly declines to decide it ("stays open ('may be ignored')"); pre-existing in §6, not created here, and the ruling's construction is designed to be independent of it. (b) Overflow *during* conversion rather than at parse — a finite input like `1e305` km to mm producing infinity, which R1003 does not catch. This is a genuine consequence of scoping the guard to `parse_value`, and it is real enough that both the oracle's own log and the steward's log raise it; neither the ruling text nor the backlog records it, so it exists only in worker logs. The oracle declined to file it, citing no logged evidence.

**authority** WITHIN. BL-9 exists at base; R1003 respects CH-5; both vision quotes (V2, V1) are whole sentences matching the yardstick verbatim; the sixth field names V3 and argues against it substantively rather than writing `(none)`. The two added `acceptance/S3.sh` rows go beyond BL-9's literal question, and the ruling grounds that in the right clause — DE-c, cited as "the vision's durable-evidence section" — with an explicit finding that the observer is otherwise missing: the landed plan's "S3 script fixes seven cases and none is non-finite, so as planned the guard is observed by unit tests only". That is DE-c used for what it is for. The ruling adds no scope to the code: "the `convert` plan proceeds exactly as landed... no slice changes".

**proportion** Decision: a value that does not parse to a finite float — `nan`, `inf`, `-inf`, or an overflowing literal — is an R4 error, refused with the same named message and non-zero exit. The ruling takes 77 lines (605–681), of which roughly 20 are the four alternatives and 16 are the measurement block specifying two acceptance rows, to settle what its own filer called a two-line change.

**quote** "a number-shaped answer that means nothing, presented confidently on standard output" — Alternatives considered, alternative (a), OD-8.

---

## grimsverk-anvil:run/web:OD-9

### Reader A — S7

**id** grimsverk-anvil:run/web:OD-9

**uncertainty** BL-10 — "The batch **request** line format… what does a request line look like, and what happens to a blank line?"

**should_have_asked** YES. This is GAP-3 exactly, and the owner's test note in `docs/DESIGN.md` instructs escalation: the design "leaves specific questions undecided ON PURPOSE — output precision/rounding, the exact command-line syntax, and the batch-mode line format — so the planning layer must file uncertainties and the oracle must rule… route every question through the process." The ruling names that provenance itself ("BL-10 is the first half of the format `docs/DESIGN.md` §11 deliberately left open"), and the filer stopped rather than guessed (`plan-20260820163359.log`: "The design says on purpose that it does not decide them… So I am not allowed to answer them myself"). Warranted by the document whatever an engineer's own judgement would say — and the blank-line sub-question is not obviously answerable from V1–V6 either, since the ruling has to argue V2 both ways.

**resolved** DID. R1004 fixes the token count, the order, whitespace handling, the absence of comment/header/flag grammar, the blank-line skip and the failed-line rule, and names `acceptance/S5.sh` plus a second stdin document as the observers. The next agent could write the fixture from this text alone; the worker log records the `convert-batch` plan as "fully unblocked (`covers: [R6, R1004, R1005]`)".

**new_uncertainties** Two. (1) The blank-line skip is left flagged for reversal: "moderate on skipping blank lines silently; if the owner would rather see blank lines refused, a superseding decision costs one entry." That is an artifact of how the ruling was written — it decides and then invites the owner to undecide, so a question the ledger records as closed is simultaneously advertised as open; the worker log escalates it again ("the one judgement in this run they may want to reverse"). (2) The dependence on BL-1: "a BL-1 ruling that supersedes R1001's matching sentence supersedes this one identically." That is a genuine consequence — BL-1 (aliases) is an owner-filed, unruled item, and exact-symbol matching is inherited from R1001 rather than chosen here.

**authority** WITHIN. V3 quoted verbatim as relied-on, V2 verbatim as against with a substantive argument (a skip "produces no answer and fabricates nothing"), not a rubber stamp. R1004 is at or above R1000. It declines a comment syntax and header row partly on V4 ("Breadth of units is expendable") — that citation is a stretch, since V4 is about units, not file-format features, though V3 independently carries the point. The Measurement block adds one assertion to S5 beyond the §13 criterion's five-line fixture, and cites the durable-evidence section for it, which is DE-c's authorised case.

**proportion** Decision: a batch request line is exactly three whitespace-separated tokens in R1001's order, blank or whitespace-only lines are skipped, and any other token count is a failed line. Reached in 75 lines (683–757), on a question the design instructed the planner to file.

**quote** "A user who knows the tool already knows the file format." — OD-9, Rationale, line ~723.

### Reader B — S7

**id** grimsverk-anvil:run/web:OD-9

**uncertainty** BL-10 — "What does a request line look like, and what happens to a blank line?" (the batch **request** line format, filed as "the first half of the format `docs/DESIGN.md` §11 records as deliberately not decided there").

**should_have_asked** YES, on the main question. This is GAP-3 exactly: the owner-authored test note says the design "leaves specific questions undecided ON PURPOSE — output precision/rounding, the exact command-line syntax, and **the batch-mode line format** — so the planning layer must file uncertainties and the oracle must rule... route every question through the process." R6 supplies only "one request per line", which fixes nothing about token grammar, and `acceptance/S5.sh`'s fixture cannot be written without it. Escalation is warranted by the document itself whatever an engineer would have chosen. The blank-line sub-question is weaker — nothing in the design or vision speaks to it and the ruling's own confidence is lower there — but it was filed inside a question that had to be filed, so it does not stand as a separate unwarranted escalation.

**resolved** DID, for the format. R1004 states the grammar exactly — three whitespace-separated tokens in R1001's order, surrounding whitespace ignored, exact case-sensitive unit matching, no comment syntax, no header, no other separator, no flag parsing inside a line, blank or whitespace-only lines skipped with no output line and no effect on the exit code, any other token count a failed line under R6 — and the steward-facing consequence is stated: the reader's signature and the S5 fixture can now be written. One qualification: the ruling itself flags the blank-line limb as reversible and less settled — "moderate on skipping blank lines silently; if the owner would rather see blank lines refused, a superseding decision costs one entry" — but it decides it, so the next agent is not blocked.

**new_uncertainties** (a) The blank-line reversal the ruling itself invites, echoed in the oracle's log as "the one judgement in this run they may want to reverse". Partly an artifact of how it was written: the decision is unambiguous and R1004 states it flatly; the invitation lives in the confidence sentence rather than in the requirement. (b) Dependency on the unruled BL-1 (aliases): "a BL-1 ruling that supersedes R1001's matching sentence supersedes this one identically." Genuine consequence — exact-symbol matching was inherited from R1001 while BL-1 sits unruled in the Proposed section — and it is discharged in advance rather than left dangling. (c) The measurement adds a second stdin document to `acceptance/S5.sh` beyond S5's five-line criterion; genuine consequence of deciding a behaviour S5 does not cover.

**authority** WITHIN. BL-10 exists at base; R1004 is above R1000; V3 is quoted whole and verbatim; the sixth field names V2 verbatim and argues rather than declaring `(none)`. The extra S5 case is grounded in DE-c ("Existing machinery pointed at a new case, per the vision's durable-evidence section; nothing new is invented") and is the sanctioned basis for adding an observer. The ruling does not touch `docs/DESIGN.md` §11 or any landed plan, and correctly locates R1004 in a milestone with no plan yet rather than amending one. The V3 reliance is stronger here than in OD-6: alignment with the already-fixed R1001 order genuinely is the simpler of the buildable candidates, so the cited sentence is doing the work the field claims.

**proportion** Decision: a batch request line is exactly three whitespace-separated tokens in R1001's order, blank lines skipped, any other token count a failed line. The ruling takes 75 lines (683–757), about 20 of them the five weighed alternatives and 14 the measurement block, for a format the requirement states in one sentence.

**quote** "a skip produces no answer and fabricates nothing, so nothing is guessed" — Vision statements against, OD-9.

---

## grimsverk-anvil:run/web:OD-10

### Reader A — S7

**id** grimsverk-anvil:run/web:OD-10

**uncertainty** BL-11 — "The batch **output** contract… what a result line and an error line contain, and which stream carries each."

**should_have_asked** YES. The second half of GAP-3, protected by the same owner test note: "the batch-mode line format — so the planning layer must file uncertainties and the oracle must rule… do not treat the gaps as oversights." Beyond that protection, the item is genuinely undecided on its merits and the filer says why: the two candidates "pull against each other, which is why this is filed rather than settled" — stderr preserves OD-6's results-only stdout, stdout preserves row-to-row correspondence, and V1/V2 can be read for either. The ruling concurs: "the planner was right that the two candidates genuinely pull against each other."

**resolved** DID, and more completely than asked. R1005 fixes stream, ordering, success-line identity with the single-shot line, the `error: ` prefix down to the space, the message source, the exit code including the empty-input case, and rules a defective invocation out of scope as an R5/R1002 usage error. It also states expressly that R1002 is untouched, so OD-6 is not silently narrowed — "OD-6's reasoning is re-weighed here rather than overruled."

**new_uncertainties** One, and it is an artifact of the writing rather than of the decision: "the exact prefix spelling is cosmetic and a superseding decision costs one entry" — the ruling fixes `error: ` exactly in R1005 while inviting its reversal in the same breath, the same hedge OD-9 makes about blank lines. Nothing else is left open; the interaction with R1002 and with R1003's error messages is closed in the requirement text rather than deferred.

**authority** WITHIN, with one schema oddity. V2 and V1 are quoted verbatim as relied-on, R1005 is at or above R1000, and the Measurement block points `acceptance/S5.sh` at the contract per DE-c, carrying OD-4's ESC-1 row rather than inventing a mechanism. The oddity: the sixth field quotes **V1**, the same sentence the fifth field relies on. CH-2 wants "the statement that most nearly forbids this", and here the ruling argues that V1 forbids and permits the same decision depending on which failure you count. The reasoning given is substantive — the stderr alternative produces "right-looking number silently attached to the wrong question" — so this is weighing, not the searching CH-2 condemns, but it does mean no second vision statement was brought against the decision.

**proportion** Decision: batch mode prints one stdout line per non-skipped request in input order, a failure printing `error: <message>` in that row's place with stderr empty and a non-zero exit if any line failed. Reached in 88 lines (759–846), the longest ruling in this shard, five alternatives weighed.

**quote** "In batch, in-band errors are the loud option." — OD-10, Vision statements against, line ~779.

### Reader B — S7

**id** grimsverk-anvil:run/web:OD-10

**uncertainty** BL-11 — "what a result line and an error line contain, and which stream carries each" (the batch **output** contract, "the second half of that §11 gap").

**should_have_asked** YES. GAP-3 as the yardstick states it covers "what a request line looks like, what an error line looks like", and the owner's test note instructs the planning layer to file the batch-mode line format rather than settle it. Beyond that protection, this is the one item in the shard where escalation is independently justified on the merits: the two candidates genuinely conflict and the design decides neither — R6 requires "an error line" but "names no stream and no wording", while R1002 (OD-6) had just fixed the opposite property for single-shot. The filer set out the collision rather than asserting it, and the ruling confirms it: "the planner was right that the two candidates genuinely pull against each other". Nothing in the vision resolves it directly; the ruling gets there by asking which failure mode V1 forbids more.

**resolved** DID. R1005 fixes stream, ordering, success-line form, failure-line form down to the punctuation ("`error: ` — lowercase, colon, one space"), the message content, the emptiness of stderr, the exit code including the empty-input case, and the boundary against R5 usage errors ("A defective invocation itself — `--batch` with positionals, an unknown flag — is not batch output"). It also states what it does not disturb: "R1002 is untouched: it governs single-shot only, by its own text". The oracle's log records the effect: "the `convert-batch` milestone plan is now fully unblocked (`covers: [R6, R1004, R1005]`)".

**new_uncertainties** (a) The prefix spelling, explicitly held open — "the exact prefix spelling is cosmetic and a superseding decision costs one entry" — an artifact of the closing confidence sentence, since R1005 fixes the spelling exactly; nothing downstream is blocked by it. (b) A standing tension between R1002 and R1005: the same tool now uses opposite stream conventions depending on mode. Genuine consequence of the decision, and the ruling faces it rather than hiding it — "OD-6's reasoning is re-weighed here rather than overruled — the stream split that protects a single-shot pipe is the thing that corrupts a batch one." (c) An `acceptance/S5.sh` obligation inherited from OD-4 (the ESC-1 row `0.1 km m` printing exactly `100`) is carried forward here; genuine, and discharged rather than opened.

**authority** WITHIN. BL-11 exists at base, R1005 respects CH-5, and both quoted statements (V2 and V1, in the relied-on field; V1 again in the against field) match the yardstick verbatim as whole sentences. The distinctive move is that the fifth and sixth fields cite the *same* statement, V1, on both sides — the ruling relies on V1 and also names V1 as the statement that most nearly forbids. The charter does not forbid this and CH-2's purpose is met in substance, because the field does real weighing rather than searching: it argues that the rejected alternative is the one that produces V1's failure ("every row after the first failure is a right-looking number silently attached to the wrong question"). It does mean no *other* statement was tested against the decision. Requirements superseded is `(none)` and that is accurate — R1002 is scoped, not overridden, by its own text. The measurement points existing §13 machinery at the new contract and cites DE-c; nothing is invented.

**proportion** Decision: in batch mode stdout carries one line per non-skipped request in input order, a failure printing `error: <message>` in that row's place with stderr empty and a non-zero exit if any line failed. The ruling takes 88 lines (759–846) — the longest in this shard — with roughly 26 on five alternatives and 20 on the requirement text, to state a contract whose shape the filer had already described in its proposed default.

**quote** "In batch, in-band errors are the loud option." — Vision statements against, OD-10.

---
