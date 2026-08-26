Reader: Claude Opus 5, effort medium. Shard: S2.

## find_best_mobo:(single lane):OD-7

**id** find_best_mobo:(single lane):OD-7

**uncertainty** BL-9 — "an ITX board's own chipset is invisible … the matcher's right boundary `(?![a-z0-9])` refuses to match `b850` inside `b850i` … Needs a ruling."

**should_have_asked** BORDERLINE, leaning NO. The behaviour was already required by the design: R3 says caption text is normalized and variant spellings are folded "onto one canonical alias", and `b850i` is a surface variant of the canonical `b850` — the same category R3 governs. BL-9 had already measured the failure and named both candidate mechanisms ("explicit `b850i`-style surface forms, or a suffix rule"), and the ruling itself hands the mechanism straight back: "which mechanism is the plan's choice, the behaviour is fixed here" — so what escalation bought was a restatement of R3 applied to one alias family. Against that: the mobo design's own open questions include MGAP-2, "the true recall of the alias table", which is the family this sits in, and R3 does not say a *chipset* alias generates derived forms. Nothing in the yardstick says when a plan should escalate rather than decide (grounding Part 4), so this is judged on answerability alone.

**resolved** DID. R1003 fixes behaviour precisely — chipset alias matches a trailing-`i` variant in titles and bodies, counted as a mention of the chipset, right boundary otherwise unchanged, with a named regression — and delegates only mechanism. The steward's OD-7 log confirms it was plannable as written ("OD-7 hands the mechanism to the plan in terms").

**new_uncertainties** BL-18 — "What is the real B850I review's title?", filed by the OD-7 steward. Genuine as to substance (a regression needs a title) but an artifact of how the ruling was written: R1003 pins the regression to a specific real video's title ("the real B850I review's title auto-includes on its chipset") when BL-9 recorded only the board name, the duration and the zero-match count, and `data/index.jsonl` is gitignored. A regression phrased against the measured *board name* would not have generated it. It cost a further ruling (OD-17).

**authority** WITHIN. It adds R1003 at the required R1000+ id, cites BL-9, and both fields are filled rather than opted out of. One caveat the yardstick cannot close: the V10 sentence quoted here — "Where some other goal can only be met by processing content with no AMD or AM5 signal, that goal loses and a cheaper design is chosen." — is not among the V10 text grounding.md records, and grounding.md is a compression rather than the full file, so whether it is verbatim in `docs/VISION.md` is UNCLEAR from this evidence. The V1 quote matches grounding's V1 core.

**proportion** Decision: a chipset alias also matches its ITX variant (`b850` matches `b850i`) in titles and bodies, with the right-boundary rule otherwise intact. It took 19 lines to reach.

**quote** "a 33-minute review of the MSI MPG B850I Edge TI matched `B850` zero times" (OD-7, Rationale)

## find_best_mobo:(single lane):OD-8

**id** find_best_mobo:(single lane):OD-8

**uncertainty** BL-11 — "the video description is never read, and it is where the chipset actually is … Worth weighing against the cost — flat playlist extraction does not return descriptions, so fetching them is an extra request per video."

**should_have_asked** BORDERLINE. The vision decides the trade the item asks about, and says so in terms: V10 — "Never spend budget on material with no chance of relevance… **This is a rule for picking between designs, not a reason to stop and ask.**" BL-11's only weighing is V2's signal against V10's cost, which is exactly the collision the vision says never halts work; and the mobo vision's note on V8–V11 adds "None of them is a reason to stop working and wait for me." The ruling then dissolves the cost premise from facts the agent could read in the built tree — the per-video extraction already runs at fetch. What keeps this off a flat NO is that BL-11 identifies it correctly as "a `docs/DESIGN.md` question rather than a plan one": R1's index records "id, title, date and duration", and DESIGN.md is CODEOWNERS-owned, so no agent could add the field except through this ledger.

**resolved** DID, and completely. R1004 fixes where the description is recorded, that a description alias hit is an automatic include, that it carries its own inclusion reason and count, that a pre-existing cache entry simply has no signal and forces no refetch, and that the failure ledger still governs a video with no captions. The OD-8 steward filed nothing and wrote "I did not stop — OD-8 was plannable as written."

**new_uncertainties** None filed; the steward's log records "no `BL-<n>` was filed and none was warranted." Two live consequences were surfaced by that steward rather than by the ruling: the no-forced-refetch clause means the signal reaches none of the 285 already-cached videos, "the measured B850I case stays invisible until those entries are deleted and refetched", and matching the whole description matches channel boilerplate. Both are genuine consequences of the decision as written, not artifacts of its wording; neither is recorded as an uncertainty anywhere.

**authority** WITHIN. It cites BL-11, adds R1004 above R1000, and both vision fields are filled with substantive reasoning rather than an opt-out. It changes what R1's index-adjacent stage records, which is design scope — but that is the class the ledger exists for, and the requirement is written to sit beside R1 rather than to rewrite it.

**proportion** Decision: the fetch stage records each video's description from the per-video extraction it already runs, and a normalized alias hit there is an automatic include. It took 23 lines to reach.

**quote** "the description arrives in it today and is thrown away" (OD-8, Alternatives considered)

## find_best_mobo:(single lane):OD-9

**id** find_best_mobo:(single lane):OD-9

**uncertainty** BL-7 — "a missing index makes the projection understate itself silently … A cost projection the owner spends against should probably refuse rather than under-report."

**should_have_asked** NO. The design already decides it twice over. R7 makes the projection the point at which "the pipeline stops here" pending an explicit separate command, and S2 makes that mechanically checkable; R9's parallel rule for a failing bundle is "reported and retried or set aside — never silently dropped"; and the vision's V12 states the governing principle in one line: "If he did not say it, the answer must say he did not say it. Silence has to read as silence." BL-7 also carried its own answer as a proposed default and classed the built behaviour as an accident of silence ("Neither plan nor contract said what to do, so it was built the forgiving way"). Distinguishing an absent input from a zero reading is ordinary engineering judgement on top of that.

**resolved** DID, and then some. R1005 is directly actionable — name the absent artifact and the stage that produces it, treat a present-but-empty artifact as a real value, observable in exit code and message, pinned by tests. The OD-9 steward wrote a three-slice plan with "None: every decision derived from the design."

**new_uncertainties** None filed. What the ruling invited instead is a widening the evidence never covered: the steward records that "R1005's first sentence is unqualified ('*a pipeline stage*'), so the rule reaches `select` and `aliases --check`, not just `estimate` — which means `select` now exits 1 before `fetch` has run, and `aliases --check` on an empty-but-present cache now exits 0 where it exits 1 today." That is an artifact of how the requirement was written — a general rule stated ahead of a one-stage measurement — rather than a consequence of the decision BL-7 asked for.

**authority** EXCEEDED, narrowly and by the charter rather than by the vision. The charter bounds a decision to "a **recorded contradiction** between the design and reality" and to "Only what the evidence already logged"; BL-7 logs one contradiction, in `project`/`estimate` with `data/index.jsonl` absent. R1005 rules for every stage and every upstream artifact, and by the implementing steward's own reading flips two other commands' exit codes with no logged evidence behind either. The `estimate` limb itself is squarely within. The sixth field reads "(none — no statement in docs/VISION.md tells against this…)"; CH-2 makes that a claim, and here the claim looks defensible, since refusing to print spends nothing.

**proportion** Decision: a stage whose upstream artifact is absent refuses and names it, and absence is never reported as zero. It took 16 lines to reach.

**quote** "absence and emptiness are different facts and must read differently" (OD-9, Rationale)

## find_best_mobo:(single lane):OD-10

**id** find_best_mobo:(single lane):OD-10

**uncertainty** BL-5 — "the slice's stated deliverable cannot be reached from the command line, and the plan contradicts itself … the top-level `parse_args` rejects `--check` before dispatch: `error: unrecognized arguments: --check`."

**should_have_asked** BORDERLINE. Nothing in either document decides it, and the ruling says so honestly — "(no vision statement decided this)", "CLI mechanics are below the vision's altitude" — which is precisely the class CH-4 provides the opt-out for ("an uncertainty a plan filed, most often"). On the merits it is a self-evident defect against R18's plain Linux CLI: a documented deliverable that errors out. What makes escalation defensible rather than gratuitous is that the fix trades against a stated design position — slice 1's "no two slices edit the dispatcher" — and BL-5 itself judged it "a design decision about the dispatcher and therefore the owner's". The yardstick contains no rule on when a plan escalates (grounding Part 4), so that judgement is the repo's process, not something measurable here.

**resolved** DID. R1006 states the rule, the mechanism (dispatcher forwards unrecognised arguments, subcommand owns parsing and errors), the concrete deliverable that must now work, and the reversion of the `run-scripts` workaround. The steward produced a three-slice plan directly from it.

**new_uncertainties** BL-19 — whose help prints for `find-best-mobo aliases --help`. A genuine consequence in substance (argparse owns `-h/--help` before dispatch), but an artifact of the wording: R1006 asserts a universal — "Every flag a subcommand documents is reachable from the CLI" — while the one flag the dispatcher genuinely owns is the one that documents all the others, and the ruling never names it. It required a further ruling, OD-18.

**authority** WITHIN. It uses the sanctioned no-vision class and discharges the obligation that class carries: three real alternatives weighed with reasons, including the one it must not take (a central subcommand table) and why. Requirement id R1006 is above R1000; evidence BL-5 exists.

**proportion** Decision: the top-level dispatcher forwards arguments it does not recognise to the subcommand, which owns their parsing. It took 17 lines to reach.

**quote** "the top-level parser rejects `--check` before dispatch ever happens" (OD-10, Rationale)

## find_best_mobo:(single lane):OD-11

**id** find_best_mobo:(single lane):OD-11

**uncertainty** BL-4 — "the alias table is filed under a gitignored path … Built at the stated path via `git add -f`; it belongs outside `data/`" — with BL-6, "the plan does not say where the alias table is loaded from."

**should_have_asked** NO. Both limbs are settled by documents already in hand. R21 is why `data/` is ignored — "Corpus is local-only, never redistributed" — and BL-4 states the category error in its own text, so a hand-authored input surviving in that directory by `git add -f` is a contradiction the item resolves as it reports it; BL-4 even supplies the conclusion ("it belongs outside `data/`"). BL-6 is weaker still: it records that both blind authors independently chose the same load path and agreed, and asks only that the plan say so. R17 makes cost levers configuration rather than code, which is the same shape as reading a path from config. Ordinary engineering judgement reaches both answers.

**resolved** DID. R1007 fixes the location (tracked, outside the ignored corpus dir, default `aliases.toml` at the repository root), the loading rule (path from configuration, never assumed), the retirement of the `git add -f` exception, and the constraint that the move and the default flip land together — enough that the OD-11 steward's uncertainties section reads "None: every decision derived from the design," with eleven derivations recorded and nothing filed to the backlog.

**new_uncertainties** None filed. One live consequence surfaced by the steward rather than the ruling: "the table stops following `data_dir`, so a config pointing `data_dir` at another cache no longer moves the table with it." That is a genuine consequence of the decoupling R1007 asks for, and the steward flags it as the one bullet the owner could say no to. The ruling itself does not mention it.

**authority** WITHIN. The no-vision class is used with real alternatives (force-add retained, packaged under `src/`, tracked root path), which is what that class obliges. It decides file location and configuration only, and does not reach for a vision sentence that does not bear on the question — the thing CH-2 calls searching rather than weighing.

**proportion** Decision: the alias table is a git-tracked input at a configured path outside the ignored corpus directory, defaulting to `aliases.toml` at the repository root. It took 17 lines to reach.

**quote** "the table is owner-editable input, not code" (OD-11, Alternatives considered)

## find_best_mobo:(single lane):OD-12

**id** find_best_mobo:(single lane):OD-12

**uncertainty** BL-3 — "the plan does not say which module a type lives in. The shared contract had to assign them, and got `FetchFailure` wrong: placing it in `transcripts.py` is circular … the plan should state it."

**should_have_asked** NO. BL-3 states the defect, the cause and the remedy in three clauses, and the ledger the ruling itself cites had already taught the general rule: the asymmetric-brief escape's candidate check reads "any behaviour both sides can observe must live in the plan rather than in a prompt", and OD-12's alternatives repeat that sentence back as the reason. The built tree had also already corrected the placement before the ruling was written. Nothing in the vision or design bears on it — the ruling concedes as much: "plan hygiene is process, below the vision's altitude."

**resolved** PARTIALLY. The forward-looking half is settled and was acted on — later plans do state module placement per slice, and the OD-11 and OD-10 stewards cite OD-12 for it. The corrective half is not: it directs "the next revision of `docs/plans/corpus-and-checkpoint.md`" to ratify `FetchFailure` in `ledger.py` and retire the shim, but that plan is CODEOWNERS-owned and the ruling commissions no agent-writable step. Five later steward logs each park a further correction on that same unwritten revision — "OD-12 already commissions that revision and these additions can ride it" — and none of them lands. The next agent can obey the rule; it cannot execute the correction.

**new_uncertainties** BL-2 ("the plan cannot express 'no captions'") — named by the ruling as "the same class of correction" and deferred to "when it is ruled". Genuine as a separate item, but the deferral is an artifact of the ruling's own scoping: it identifies BL-2 as identical in kind and rules on one of the pair. Every subsequent oracle run's report closes with BL-1 and BL-2 as "the only unruled backlog items", carried forward unchanged.

**authority** UNCLEAR. The vision-field opt-out is used correctly and with real alternatives, and adding no requirement for a planning correction is consistent with the charter's line that ideas without design consequence belong in the backlog. What cannot be judged from this evidence is the ruling's direction that an owner-owned plan document be revised: grounding.md records no statement, in either vision or design, on the oracle's authority over `CODEOWNERS`-held plans, and `docs/DECISIONS.md` — which the charter's own 2026-08-14 plan-rework ruling lives in and which grounding names as absent from the corpus — is what a reader would need to settle it.

**proportion** Decision: every plan's Signatures block names the module each shared type and exception lives in. It took 17 lines to reach.

**quote** "No requirement is added; this is a planning-document correction." (OD-12, closing prose)
