id                 find_best_mobo:main:OD-12
uncertainty        BL-3 — "the plan does not say which module a type lives in. The shared contract had to assign them, and got `FetchFailure` wrong"
should_have_asked  YES — a plan-rework item under the 2026-08-14 rule ("the plan is implemented as written and the objection is recorded HERE"); the plan is CODEOWNERS-owned, so no agent could correct it, and neither design doc nor vision addresses plan hygiene. No vision statement made it answerable, which the ruling honestly records with the opt-out class.
resolved           DID — every future plan's Signatures block states the module of every shared type; `FetchFailure` in `ledger.py` is ratified and the re-export shim retired; the next agent knows exactly what the plan revision must say.
new_uncertainties  none generated; it names pre-existing BL-2 as able to "ride in the same revision when it is ruled" — an invitation to a later ruling that BL-2 already warranted on its own, not an artifact.
authority          WITHIN — uses the no-vision opt-out with real alternatives, exactly the class the preamble reserves for "an uncertainty a plan filed"; adds no requirement, invents no product scope, and routes the CODEOWNERS-owned plan revision to its lawful path.
proportion         Plans must name the module of every shared type and exception; 17 lines.
quote              "anything both blind sides can observe must live in the plan, not in prompts" — Alternatives considered.

id                 find_best_mobo:main:OD-13
uncertainty        BL-14 — "Does the merged plan `capped-whole-transcript-path` still stand now that the owner's 2026-08-19 ruling (`docs/DECISIONS.md`) overrules OD-5's cap and amends R5/R28…?" (with BL-13)
should_have_asked  YES — filed HIGH by the owner; superseding a landed requirement (R1001) is something only the oracle's supersession lifecycle can do, and "building the capped path as merged would implement a decision the owner has reversed." The grounding itself records R28 as "NOT capped (supersedes R1001 / OD-5 by owner's 2026-08-19 ruling)" — the direction was owner-decided, but landing it in the ledger required this ruling.
resolved           DID — R1001 superseded, R1008 added keeping the observability, the merged plan marked partly wrong with the exact slices named, and the steward directed to re-cut before anything builds.
new_uncertainties  BL-20, BL-21, BL-22 (all filed by the OD-13 steward) — genuine consequences: the first requirement supersession in an append-only ledger exposed that `deliver-phase.sh` and `coverage.sh` never read `**Requirements superseded:**`. Consequences of the decision meeting owner-owned tooling, not of how the ruling was written.
authority          WITHIN — it implements the owner's own amendment; the V4-over-V10 weighing tracks the grounding's V4 ("take the better-sourced answer over the cheaper run"), and R1008's observability is licensed by the citable durable-evidence section.
proportion         R1001 is superseded, the whole-transcript path is uncapped with over-cap transcripts spanning sequential bundles, and R1008 keeps the routing visible at the checkpoint; 29 lines.
quote              "R1008 keeps the measurement and sheds the cap" — Alternatives considered.

id                 find_best_mobo:main:OD-14
uncertainty        BL-15 — "The zero-duration warning cries wolf on every real run" (with ESC-21)
should_have_asked  BORDERLINE — BL-15 already contained the full solution (its directions 1 and 3 plus the exact test pair the ruling adopts), so ordinary engineering judgement reached the answer; but demoting a loud safety banner is a behaviour change no design text decides, and the oracle's own log admits the V1 anchor is "honest but stretched" — there was no vision statement that made it answerable, and no other lawful path to change shipped observable behaviour.
resolved           DID — R1009 states the evidence rule (dateless+durationless = expected Shorts shape, one-line count; dated+durationless = loud banner naming ids) and pins the distinguishing test pair.
new_uncertainties  none — the listing-provided Shorts marker is expressly left as "a mechanism question for the plan," a deliberate delegation rather than an open question.
authority          WITHIN — V1 reliance (a misclassified board video "leaves the corpus before anything downstream can see it") is a stretch but a defensible one, and V12 is weighed against and answered; the requirement stays inside the index stage the design already owns.
proportion         The warning judges each entry's evidence (date present, duration absent) rather than counting durationless entries; 25 lines.
quote              "The check that exists to catch a silent drop currently guarantees one goes unnoticed" — Rationale.

id                 find_best_mobo:main:OD-15
uncertainty        BL-16 — "Does R1002 (OD-6) have to recover an alias split across a **cue boundary** … or only a split inside one cue's text?" (with BL-8)
should_have_asked  YES — filed HIGH by the steward under the planning rule, and rightly: R1002 "never says what text the rule is applied over," BL-8's failures were all within-cue so the evidence doesn't settle it, and the other answer reshapes `find_mentions` and forces an unmeasured `start_seconds` semantics — the same question that already killed PR #85 when the steward self-ruled it.
resolved           DID — within-cue matching, cross-cue splits counted but never matched (R1010), the second question mooted, the fourth-slice question answered as the steward's sizing call.
new_uncertainties  none filed; R1010 hands the plan two mechanism choices (what text the counter joins, where the count is carried), which the steward resolved as derivations — intended delegation, not open questions.
authority          WITHIN — the measurement half leans on the durable-evidence sentence, which the grounding explicitly makes citable "to justify adding a measurement"; the binary itself is honestly placed below the vision's altitude with the weighing in Alternatives.
proportion         The token-join rule applies within one cue, and cross-cue candidate matches are counted per run so the scoped-out residue is measured rather than assumed; 27 lines.
quote              "plausible and measured are different states of evidence" — Rationale.

id                 find_best_mobo:main:OD-16
uncertainty        BL-17 — "What are BL-8's 52 measured caption variants? … the list itself is in no commit, no journal entry and no run record" (with BL-8)
should_have_asked  BORDERLINE — filed LOW, and the steward correctly proceeded on the default, so this is the next-cycle ratification the process promises rather than a blocking escalation; BL-17's own text says "it is fixture content only". But its two "facts worth a ruling anyway" are provenance-honesty questions (a fixture asserting a count the evidence "does not quite support") that ordinary judgement should not settle silently, and R1002's literal sentence ("BL-8's measured 52-variant set lands as a fixture") could not be discharged as written.
resolved           DID — reconstruction declared, the three named failures verbatim, demonstrated-or-labelled marks, reject set required, size floor pinned, "52" stripped of evidentiary weight, and the merged plan ratified with no re-cut.
new_uncertainties  none — recovering the original list is framed as future logged evidence for supersession, an escape hatch written into the ruling, not a live question.
authority          WITHIN — V1 relied on, V12 weighed as the shape "one level down"; it adds no requirement and ratifies a LOW default.
proportion         The variant fixture lands as a labelled reconstruction with the lost original recorded as unrecoverable; 39 lines — heavy for fixture content the filing itself classed as turning on no signature or boundary.
quote              "The number 52 carries no evidentiary weight anywhere in the suite." — discharge conditions.

id                 find_best_mobo:main:OD-17
uncertainty        BL-18 — "What is the real B850I review's title? … that title is in no commit, no journal entry and no run record" (with BL-9)
should_have_asked  BORDERLINE — same class as BL-17: LOW, test-fixture content, steward proceeded on a default that was OD-16's own rule "applied one file over," and the filing says the alternative is "the same test one string shorter." The ruling is a promised ratification more than a needed escalation; what could not be reached by ordinary judgement was only whether R1003's literal "the real B850I review's title" sentence could be discharged by an invented string.
resolved           DID — and it adds real content beyond ratifying: the separator deduction (the real title must carry an unseparated `B850I`) and the vendor-form trap (the reconstructed title title-hits `msi`, so pre-fix exclusion may only be demonstrated against the test's own table).
new_uncertainties  none — recovering the measured title is again framed as supersession evidence, "file it, never swap it in silently."
authority          WITHIN — V1 relied on, V12 weighed; no requirement added, constraints bind only the plan's fixture author.
proportion         The regression title is a labelled reconstruction in which only the board name and the zero-`B850` property carry measured provenance; 43 lines — the shard's longest ruling, for LOW fixture content.
quote              "The reconstruction is faithful in the one dimension the regression turns on." — Rationale.

id                 find_best_mobo:main:OD-18
uncertainty        BL-19 — "When `--help` follows a subcommand … whose help prints, the subcommand's or the dispatcher's?" (with BL-5)
should_have_asked  BORDERLINE, leaning NO — R1006's own first sentence ("every flag a subcommand documents is reachable from the CLI") plus the convention of every multi-command CLI the owner uses already reach the answer, and the filing itself rates it LOW with reversal "deleting one branch in `cli.py`." The steward filed it only because it is a deliberate divergence from shipped behaviour — a defensible caution, but the answer was reachable by ordinary engineering judgement from an existing requirement.
resolved           DID — forward it; top-level `--help` and bare invocation keep today's output and exit codes; the plan builds as merged and its tests pin both sides.
new_uncertainties  none.
authority          WITHIN — no-vision opt-out, explicitly consistent with OD-10's altitude call; no requirement added.
resolved_note      (none)
proportion         `--help` after a subcommand is forwarded so the subcommand's help prints; 20 lines.
quote              "a help screen nobody can reach documents nothing" — Alternatives considered.

id                 find_best_mobo:main:OD-19
uncertainty        BL-20 — "The driver will eventually commission a superseded plan slice … nothing an agent may write does [close it], which is why this is filed rather than fixed" (with BL-14)
should_have_asked  YES — by BL-20's own verified mechanics no agent-writable path closes the hazard, the plan is CODEOWNERS-held, and the prior mitigation (handoff notes) "expires exactly when … the dispatch happens"; only the ledger, which the review gate reads at every base commit, could hold a durable prohibition. Nothing in the design or vision answers it.
resolved           DID — within reachable authority: a dispatched orchestrator now has an exact motion (open no PR, report OD-19, stop), the gate has a citable block, and the owner's closing edit is specified down to the timing nuance on `status: merged`. The document itself stays open, but that is the owner's by design, and the ruling says so rather than pretending otherwise.
new_uncertainties  none with ids — the outstanding owner edit is BL-20's own residue, a genuine consequence of the oracle's bounded authority, not of the drafting.
authority          WITHIN — it declines to touch the CODEOWNERS plan and the scripts, and puts the prohibition in the one oracle-writable design-layer text; instructing the review gate to block is the ledger doing what the preamble says landed decisions do at base commits.
proportion         Slice 1 of `whole-transcript-threshold` must never be built, a dispatched orchestrator stops citing this decision, and closing the plan is the owner's edit; 31 lines.
quote              "the decision makes the inevitable dispatch harmless rather than pretending to prevent it" — Rationale.

id                 find_best_mobo:main:OD-20
uncertainty        BL-21 — "A superseded requirement id is uncoverable, and coverage says NOT PLANNED forever" (with BL-14)
should_have_asked  YES — the contradiction is between the ledger's documented supersession lifecycle and `AGENTS.md`'s definition of done, both scripts are owner-owned gate paths, and the "cheapest way to make the report green" is an over-claim only a ruling could forbid by name. No design or vision text decides what a superseded id means to coverage.
resolved           PARTIALLY — it fully settles the semantics (superseded ids are design history; no plan may claim one; an exit 1 whose only gaps are superseded ids reads as "no gap") and binds the pairing rule, but the reading "by anything that branches on it" is a rule scripts cannot read: `deliver-phase.sh` kept branching on the raw gap list, and the same hole resurfaced within hours as the measured BL-22 livelock the ruling did not anticipate.
new_uncertainties  BL-22 — genuine consequence: by forbidding the over-claim and declining the script fix, the ruling left the dispatch path with a permanent gap it could only interpret, not remove.
authority          WITHIN — rules semantics and its own ledger's practice, routes the script fix to the owner and upstream, and uses V12 precisely to reject the silent-subtraction form.
proportion         R1001's coverage gap is false, no plan may claim a superseded id, and the script fix is recommended to the owner; 30 lines.
quote              "R1001's reported gap is a script limitation, not unscheduled work" — Rationale.

id                 find_best_mobo:main:OD-21
uncertainty        BL-22 — "R1001's false gap livelocks the driver on a steward for OD-5. Measured, not predicted" (with BL-21)
should_have_asked  YES — measured against PR #129, no agent-writable path can break the loop (append-only ledger, owner-owned scripts, the one greening write forbidden by OD-20), and the recurring cost was "a full unattended session … re-deriving the supersession" per cycle. Only a standing ledger rule every future steward reads could convert that.
resolved           DID — for every agent that can act: a steward on such a dispatch writes no plan, cites OD-21, and stops, stated generally so "the next supersession does not need a BL-22 of its own." The driver itself stays stuck, and the ruling says so plainly rather than restating the problem, naming the owner's single unlock in priority order.
new_uncertainties  re-armed BL-20 — genuine consequence, and named as such: the moment the owner's fix lands, the first unstuck dispatch may be the one OD-19 prohibits.
authority          WITHIN — conduct rules for dispatched agents follow OD-19's precedent, and it refuses both script edits and the parser-gaming ledger entry. The V3 reliance (agent-session cost as "budget") is a stretch the oracle itself flagged to the owner in its run report; the quoted sentence bears the reading.
proportion         A steward dispatched for a decision whose every added requirement is superseded writes no plan, cites this decision, and stops; 42 lines.
quote              "This does not unstick the driver — nothing an oracle may write can" — Rationale.

id                 find_best_mobo:main:OD-22
uncertainty        BL-23 — "**Build Stage B: extraction.** … This is the first item that spends model budget on the real corpus, so it is approved as its own decision"
should_have_asked  BORDERLINE — BL-23 records no contradiction ("BL-23 contradicts nothing," the ruling's own words), and two of its three decided points were already answered: the boundary by BL-23's own text ("Not covered here, deliberately") and the cap figure by R26 ("owner's figure is the tiebreaker") — ordinary judgement reaches both. Only the third genuinely needed a ruling: §13 calls S3 mechanically checkable while nothing makes the projected-versus-actual record durable, a real internal gap in the design.
resolved           DID — scope, cap-figure source, and R1011 all fixed; one steward plan commissioned with its covers set, its endpoint, and its calibration-after-re-cut sequencing stated.
new_uncertainties  none with ids — it establishes that Stages C, D and E each arrive with their own approval, future filings by BL-23's own logic; genuine consequence, not drafting artifact.
authority          WITHIN, but the closest call in the shard — BL-23 is cited evidence with an id on the default branch, and R1011 is independently grounded in the S3 gap and the durable-evidence sentence the grounding makes citable; yet the ruling openly adds the requirement "knowing the consequence" that the steward path is the one route the livelock leaves open, using the oracle mechanism to move an approved work item past a stuck driver. The candour ("Alternatives" weighs and rejects doing it for that reason) is what keeps it within rather than exceeded.
proportion         Stage B is planned now at BL-23's boundary, with the cap figure read from R26 and its calibration and spend readings made committed evidence (R1011); 42 lines.
quote              "R1011 is not added to force a dispatch" — Alternatives considered.
