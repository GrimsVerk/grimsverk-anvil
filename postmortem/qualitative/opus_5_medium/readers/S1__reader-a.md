Reader: Claude Opus 5, effort medium. Shard: S1.

## find_best_mobo:(single lane):OD-1

**id** find_best_mobo:(single lane):OD-1

**uncertainty** ESC-17 (`template-sync` cannot pass for any conflicting `copier update`) and BL-12 — "Make template updates stop costing a manual intervention".

**should_have_asked** NO. BL-12 answers itself in its closing sentence: "Both the check and the workflow it guards are owner-owned gate paths, so the ruling is the owner's — this entry exists so it is not rediscovered from scratch on the next update." ESC-17's own check column says the same: "the fix is upstream in the template and owner-owned." No vision or design statement was needed; the evidence itself states that nothing here is decidable by an agent. Two qualifications the ruling text supports: (a) this was not a planning agent escalating a choice — the charter says the driver hands the oracle every escape "that no decision has cited", so the item arrives whether or not anyone was uncertain; (b) the ruling names that mechanism as its reason for writing at all ("undecided evidence is re-handed to the oracle every run").

**resolved** DID. It states there is no design change and no lawful agent work, and closes with an explicit instruction to the next agent: "The orchestrator should NOT plan anything from this decision." It also points the one live motion at `docs/template-bugs.md`. Nothing is left for the reader to re-derive.

**new_uncertainties** None by id. BL-12 is left standing as intent rather than closed, which is a genuine consequence of the decision (the fix lives in paths the oracle may not write), not an artifact of wording. No later backlog item in the supplied `docs/BACKLOG.md` traces to OD-1.

**authority** WITHIN. It uses the charter's CH-4 opt-out — "(no vision statement decided this)" — for a question the vision does not reach, and discharges that class's obligation with three weighed alternatives, which is exactly what the charter demands of the opt-out. It declines every fix that would touch `.github/` or `AGENTS.md`, naming them as gate paths, and adds no requirement. The sixth field is `(none — ...)` but carries a reason ("the vision governs the product, and this evidence is about the template's own gate"), so it is a claim made rather than a blank.

**proportion** Decision: nothing is commissioned here, because every fix BL-12 lists lives in owner-owned gate paths or upstream in the template. It takes 16 lines (240–255) to reach it — eight schema fields plus a four-line closing paragraph.

**quote** "no work an agent here may lawfully do" (Rationale, OD-1).

## find_best_mobo:(single lane):OD-2

**id** find_best_mobo:(single lane):OD-2

**uncertainty** ESC-18 (a prose claim about the ledger, and an id cell added to sixteen append-only rows), ESC-19 (an objection argued in a pull request body instead of chat or the backlog), ESC-20 (four pull requests open at once, two depending on a third).

**should_have_asked** NO. All three escapes are process incidents whose own "Check added" columns already say where the answer lives — ESC-18: "both candidates are gate paths so the fix is the owner's"; ESC-19 and ESC-20: "unverified — pending", with the behavioural rule already stated in the entry itself ("say it in chat, or write the objection into `docs/BACKLOG.md`"; "one open pull request per agent at a time"). Nothing in `docs/VISION.md` or `docs/DESIGN.md` bears on any of them, and the ruling says so itself: "all three escapes concern agent process, not the product the vision describes." As with OD-1, the items reached the oracle by the driver's re-handing rule rather than by an agent stopping to ask.

**resolved** DID. Each escape is checked against the tree and matched to a landed mechanism (`escapes-append-only.sh`; the 2026-08-14 "explicit plan wins" ruling plus the plan-rework queue; `AGENTS.md`'s one-pull-request-in-flight rule, `deliver-phase.sh`'s WAIT and `pr-queue.sh`). The residue is assigned rather than left hanging — "remains owner/template work". A next agent needs nothing further.

**new_uncertainties** None by id. The two named-but-unbuilt candidates (widening `escape-refs.sh`; a pre-open self-review harness) stay open, but as owner/gate-path work the ruling explicitly declines — a genuine consequence of the path ownership, not of how the ruling was written.

**authority** WITHIN. CH-4 opt-out again, with three real alternatives, including an explicit rejection of the move that would have exceeded scope: adding product requirements to encode process rules, "rejected: `coverage.sh` would then demand plans for behaviour that is not the pipeline's". No requirement added; no gate path written. The sixth field is `(none)` with a stated reason.

**proportion** Decision: the three process escapes are already guarded by mechanisms that have landed, the remainder is owner-owned, so nothing is commissioned. It takes 10 lines (257–266) — the eight fields, with the whole verification packed into a single Rationale paragraph.

**quote** "nothing in the product design was wrong" (Rationale, closing clause, OD-2).

## find_best_mobo:(single lane):OD-3

**id** find_best_mobo:(single lane):OD-3

**uncertainty** ESC-21 (`classify` read `upload_date` where a flat listing returns `timestamp`, so the first real run kept 0 of 1215 videos), ESC-22 (a test asserting against a pytest tmp path, passing or failing by run counter), ESC-23 (`auto-merge.yml` dead because `secrets` is unavailable in an `if:`).

**should_have_asked** NO — nothing was open to decide. All three fixes had already merged before the ruling, which the ruling itself establishes by inspection ("the fix is merged and the candidate check exists exactly as the stub named it"; "`acceptance/S9.sh` is a demonstrated check, observed red against the defect and green against the fix"; "ESC-23's fix landed"). The design side of ESC-21 was already settled by owner-authored **R25** ("Date boundary uses a fixed slop constant, not a configuration lever — start date minus two months"), and the ruling cites exactly that to refuse re-deciding it. The items are again the driver's re-handing of uncited escape ids, not an agent's question.

**resolved** DID. It declares closure and names the concrete downstream act ("completing correction rows in `docs/escapes.md` and closure rows in `docs/escapes.done.md` for ESC-21 and ESC-22, on a chore branch"), while stating that this ledger is not the path that writes them. ESC-23's actionlint candidate is explicitly parked as owner/template work with a stated condition for un-parking — "the stub stays a stub until that check runs somewhere".

**new_uncertainties** None by id. The escapes-ledger bookkeeping it names is a task, not an uncertainty, and it is a genuine consequence of the append-only ledger design rather than of the ruling's wording.

**authority** WITHIN, and it is the shard's clearest instance of an oracle declining to re-decide something already decided: alternative (1), "Add a requirement re-stating the timestamp/upload_date contract — rejected: the owner already landed R25, which is the design answering ESC-21; a second requirement would duplicate it." CH-4 opt-out with three alternatives; no requirement added; no gate path written.

**proportion** Decision: the three defects are fixed and adequately checked, so nothing is commissioned and only ledger bookkeeping remains. It takes 10 lines (268–277).

**quote** "the owner already landed R25, which is the design answering ESC-21" (Alternatives considered (1), OD-3).

## find_best_mobo:(single lane):OD-4

**id** find_best_mobo:(single lane):OD-4

**uncertainty** BL-10 — "merged excerpts inflate the corpus about fivefold, and the cost projection with it… a 28,438-character transcript produced a single 137,246-character excerpt — 4.8x the entire transcript".

**should_have_asked** BORDERLINE. Against the frozen yardstick the substance is already decided: **R5** reads "Merging is transitive **clustering** (owner ruling), each transcript char in at most one cluster" — which is R1000's bound in the owner's own words. The yardstick does not date that amendment, though, and BL-14 records the clustering wording as arriving with an owner ruling of the same day as this ruling, so whether R5 already said it at OD-4's base is UNCLEAR from what is in front of me. What is not borderline is the diagnosis: BL-10 states the defect, the measurement and the fix direction ("giving `merge_overlapping` access to the cues so it can re-cut the merged span rather than concatenate"), and files it as a plan question about a signature change, not as a values question. The vision contributes nothing the arithmetic did not already settle; V3 is invoked to label the waste, not to choose between options.

**resolved** DID. R1000 states a checkable bound (each transcript character at most once; summed excerpt characters never exceed the transcript's), names both consumers that must use the re-cut text (the projection and the R28 ratio), and pins the measured case as a regression fixture. It also names its own observables rather than leaving measurement implicit: "no new collection mechanism is needed."

**new_uncertainties** None by id in the supplied backlog. One consequence is explicitly delegated rather than left ambiguous — "The signature change BL-10 anticipates (`merge_overlapping` gains access to the cues) is the plan's to specify" — which is a genuine consequence of the decision (the fix is a signature change, as BL-10 already said), not an artifact of wording. OD-5 then leans on R1000 as already-granted ("R28 plus R1000 already resolves"), which is a genuine downstream dependency.

**authority** WITHIN. It quotes V3 as a full sentence and, unusually for this shard, gives the sixth field real work: V4 is named as the statement that most nearly forbids the ruling and defeated on the merits — "the inflation is the *same* text repeated wherever windows overlap, so removing it buys no worse-sourced answer; no information is traded away, only duplication." That is weighing, not searching, in CH-2's terms. R1000 is correctly numbered at or above R1000 per CH-5. The one thing worth flagging: R1000 restates a bound the frozen design already carries in R5, so it may be re-requiring owner-authored text rather than adding scope — a duplication risk, not an overreach.

**proportion** Decision: merged windows are re-cut from the cues so each transcript character is counted once, and both the cost projection and the R28 saturation ratio are computed from the re-cut text. It takes 22 lines (279–300) — eight fields plus a five-line requirement paragraph and a three-line downstream note.

**quote** "a corrected number derived from wrong text is still wrong per video" (Alternatives considered, OD-4).

## find_best_mobo:(single lane):OD-5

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

## find_best_mobo:(single lane):OD-6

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
