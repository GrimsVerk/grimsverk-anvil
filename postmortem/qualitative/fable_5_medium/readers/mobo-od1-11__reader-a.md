id                 find_best_mobo:main:OD-1
uncertainty        BL-12 — "Make template updates stop costing a manual intervention" (with ESC-17 as the incident record)
should_have_asked  NO — BL-12 itself already contains the answer: "Both the check and the workflow it guards are owner-owned gate paths, so the ruling is the owner's." Nothing in the vision or design was needed; the ruling was warranted only because "undecided evidence is re-handed to the oracle every run", i.e. to mark the item processed, not to decide anything open.
resolved           DID — it settles that no agent work is lawful here ("The orchestrator should NOT plan anything from this decision") and routes the one useful motion upstream to docs/template-bugs.md; the next agent knows exactly what not to do.
new_uncertainties  none filed; BL-12 explicitly "stays the standing intent", which is a deliberate carry-forward, not a new uncertainty.
authority          WITHIN — it declines to act on owner-owned gate paths and uses the no-vision class accurately ("the vision governs the product, and this evidence is about the template's own gate").
proportion         Decision: template-sync conflicts are the template's to fix and nothing is commissioned in this repo. ~15 lines.
quote              "changing it from here is gate tampering however good the patch" — Alternatives considered, alt (1).

id                 find_best_mobo:main:OD-2
uncertainty        No BL item; Evidence line reads "ESC-18, ESC-19, ESC-20" (escape texts not among the supplied inputs).
should_have_asked  UNCLEAR — the escape texts are not in the supplied material, so whether they posed a live question or were already closed cannot be independently checked; the ruling's own claim is that each recurrence "is already guarded" by landed mechanisms, which if true makes this closure bookkeeping rather than escalation.
resolved           DID — for each escape it names the concrete guard already in the tree (escapes-append-only.sh, the "explicit plan wins" ruling, deliver-phase.sh's WAIT) and concludes "Nothing here is plannable by an agent", which is actionable.
new_uncertainties  none; the residual candidates (widening escape-refs.sh, the pre-open harness) are explicitly left as owner/template work, a genuine boundary statement rather than a dangling question.
authority          WITHIN — no requirement added, no scope invented; the no-vision class is used with a stated reason ("all three escapes concern agent process, not the product the vision describes").
proportion         Decision: the three process escapes are already answered by landed mechanisms and the rest is owner-gated. ~10 lines.
quote              "no tenet is at stake; these are resolved or owner-gated, not undecidable" — Alternatives considered, alt (3).

id                 find_best_mobo:main:OD-3
uncertainty        No BL item; Evidence line reads "ESC-21, ESC-22, ESC-23" (escape texts not among the supplied inputs; grounding's R25 confirms ESC-21's design side was owner-settled).
should_have_asked  NO — by the ruling's own account all three defects were already fixed and, for ESC-21, "the owner already landed R25, which is the design answering ESC-21" (grounding R25: per-video exact dates explicitly rejected, fixed slop constant). Nothing was open; this is closure verification.
resolved           DID — each escape is checked against the tree with file-level specifics, and the remaining motion is named precisely: "completing correction rows … on a chore branch", flagged as not this role's path to write.
new_uncertainties  none; the actionlint candidate is left as an owner/template stub, explicitly ("the stub stays a stub until that check runs somewhere") — a boundary, not a question.
authority          WITHIN — it verifies rather than commissions, and declines to duplicate R25 or touch .github/workflows/.
proportion         Decision: the three fixed defects need nothing beyond ledger bookkeeping that belongs to another role. ~10 lines.
quote              "the stub stays a stub until that check runs somewhere" — Rationale, ESC-23 clause.

id                 find_best_mobo:main:OD-4
uncertainty        BL-10 — "merged excerpts inflate the corpus about fivefold, and the cost projection with it."
should_have_asked  YES — BL-10 closes with "a signature change, so it is a plan question", and no design text decides how merging must count characters; the design's checkpoint (R7, grounding: "printed cost projection … pipeline stops") is contradicted by the measured 4.8x, which is exactly the recorded-contradiction class the oracle exists for.
resolved           DID — R1000 states a testable invariant ("each transcript character appears at most once", summed excerpts never exceed the transcript), names what both downstream consumers compute from, and pins the measured case as a regression fixture; the signature change is correctly left "the plan's to specify".
new_uncertainties  none directly. (BL-13's whole-transcript proposal cites the same measurement, but predates/parallels this ruling rather than flowing from it.)
authority          WITHIN — resolves logged evidence, quotes V3 in full, and the against-field genuinely engages V4 ("no information is traded away, only duplication") rather than searching for support.
proportion         Decision: merged excerpt windows are re-cut from the cues so no transcript character is ever counted twice. ~22 lines.
quote              "paying repeatedly for identical characters" — Rationale, final sentence.

id                 find_best_mobo:main:OD-5
uncertainty        BL-13 — "Send whole transcripts instead of excerpts" (with BL-10 as the shared measurement).
should_have_asked  YES — the ruling was answering a filed blocker ("the pending uncertainty that blocks docs/plans/whole-transcript-threshold.md — 'do not build this slice until it is answered'"), and the design as then written left the ceiling genuinely open; neither vision statement decides a cap figure.
resolved           DID — at the time: R1001 gives a crisp routing rule, declares "it is answered", and directs the plan revision. The settlement did not survive the owner: grounding R28 records the whole-transcript path "NOT capped (supersedes R1001 / OD-5 by owner's 2026-08-19 ruling)".
new_uncertainties  BL-14 (does the capped plan still stand — genuine consequence of the ruling colliding with the owner's same-day ruling); downstream BL-20, BL-21, BL-22 (superseded-plan dispatch, uncoverable R1001, steward livelock) are genuine consequences of R1001 having existed and then being retired, though their mechanics are gate-script artifacts rather than faults of this ruling's wording.
authority          BORDERLINE — procedurally clean: it refused to reverse a recorded owner ruling ("reversing a recorded owner ruling with no new measurement … is not this ledger's to do") and adopted the cap the blocked plan itself proposed. But judged against the frozen yardstick, the cap it added is the one piece the owner's design does not support: R28 in grounding is explicitly uncapped, with over-cap transcripts spanning sequential bundles — the vision's V4 side won where OD-5 gave V10 the residual.
proportion         Decision: keep excerpting below the 80% threshold and cap the whole-transcript path at the bundle token cap. ~22 lines.
quote              "one video's submission always fits in one bundle" — R1001 requirement text (the clause the owner reversed).

id                 find_best_mobo:main:OD-6
uncertainty        BL-8 — "a split compound word is invisible to the alias table. … Needs a ruling before either is built."
should_have_asked  YES — BL-8 says so in terms ("Needs a ruling before either is built"), both blind authors had independently avoided the naive fix, and nothing in the design decides between the two proposed directions; V1 (grounding: "Real, sourced information … the whole product") makes silent board loss a product defect, which the ruling correctly leans on.
resolved           PARTIALLY — the filed binary is settled (a third option, token-join with boundary alignment, well specified down to `b650`-in-`theb650` and hyphen folding), but the rule never says what text it is applied over, so the steward could not build without filing BL-16 (HIGH) first.
new_uncertainties  BL-16 — genuine consequence: the ruling fixes the join rule but is silent on cue boundaries, and today's matcher scans one cue at a time. BL-17 — artifact of how it was written: "BL-8's measured 52-variant set lands as a fixture" cites data that exists in no commit or record, so the demanded fixture could only ever be a reconstruction.
authority          WITHIN — resolves logged evidence with a quoted V1, and the V7 against-field does real work ("A video lost to `toma hawk` is not filtered hard; it is invisible").
proportion         Decision: an alias matches across caption-split tokens when its spaces align with token boundaries, never inside a fused token. ~24 lines.
quote              "BL-8's measured 52-variant set lands as a fixture; the named failures must match" — R1002 text, final sentence (the clause that spawned BL-17).

id                 find_best_mobo:main:OD-7
uncertainty        BL-9 — "an ITX board's own chipset is invisible. … Needs a ruling."
should_have_asked  YES — BL-9 asks for one, and the choice (surface forms vs suffix rule vs boundary relaxation) is a design trade the plan could not make under this repo's process; V1 again makes the silent loss ("`B850` matched zero times" on a video "about nothing else") a product-level defect.
resolved           DID — the behaviour is fixed precisely (chipset + trailing `i`, boundary rule intact elsewhere) while "which mechanism is the plan's choice, the behaviour is fixed here" keeps the altitude right.
new_uncertainties  BL-18 — artifact of how it was written: "the real B850I review's title auto-includes on its chipset" names a regression against a title recorded nowhere (the index that held it is gitignored), the same unrecorded-measurement pattern as BL-17.
authority          WITHIN — logged evidence, quoted V1, and an against-field (V10) that engages honestly: "an ITX review of an AM5 board is AM5 signal of the strongest kind".
proportion         Decision: a chipset alias also matches its ITX `<chipset>i` variant, counted as a mention of that chipset. ~19 lines.
quote              "Regression: the real B850I review's title auto-includes on its chipset" — R1003 text (the sentence that spawned BL-18).

id                 find_best_mobo:main:OD-8
uncertainty        BL-11 — "the video description is never read, and it is where the chipset actually is. … a docs/DESIGN.md question rather than a plan one."
should_have_asked  YES — BL-11 correctly classifies itself as a design question (R1's index records no description; nothing downstream can read one), and the cost trade it asks to be weighed is not answered anywhere in the design. The ruling's best move is factual, not doctrinal: it checked the built fetch path and found "in the built system that premise is false" — the description arrives free in the extraction already performed.
resolved           DID — R1004 covers the mechanism, its own inclusion-reason accounting, the cached-before-descriptions case ("never an error, and no forced refetch"), and the no-caption edge ("a description cannot conjure a transcript").
new_uncertainties  none; the edge cases that would otherwise become filings are pre-answered inside the requirement text.
authority          WITHIN — it extends the design, but exactly along BL-11's logged evidence, with V2 quoted (grounding V2: surface videos dense in information about this problem) and a working V10 against-field.
proportion         Decision: record the description at fetch (free) and treat a normalized alias hit in it as an automatic include with its own inclusion reason. ~23 lines.
quote              "in the built system that premise is false" — Rationale, first sentence.

id                 find_best_mobo:main:OD-9
uncertainty        BL-7 — "a missing index makes the projection understate itself silently."
should_have_asked  BORDERLINE — BL-7 itself already carries the answer's direction ("A cost projection the owner spends against should probably refuse rather than under-report"), and ordinary engineering judgement reaches refuse-on-missing-input; but neither plan nor contract had said it ("it was built the forgiving way"), and under this repo's rules changing built behaviour needs a ruling, so the escalation is process-required rather than intellectually necessary.
resolved           DID — R1005 generalizes cleanly (any stage with a missing upstream artifact refuses, naming it), and the absence-vs-emptiness distinction ("A present-but-empty artifact is a real value … absence is an error") is exactly the line the next builder needs.
new_uncertainties  none.
authority          WITHIN — modest generalization of logged evidence; V3 quoted; the against-field's "(none)" claim is defensible ("refusing to print a wrong number stops no work and spends nothing").
proportion         Decision: a stage whose upstream artifact is missing refuses to run rather than printing an understated number. ~16 lines.
quote              "absence and emptiness are different facts and must read differently" — Rationale, final sentence.

id                 find_best_mobo:main:OD-10
uncertainty        BL-5 — "the slice's stated deliverable cannot be reached from the command line, and the plan contradicts itself. … This is the first item worth ruling on."
should_have_asked  YES — BL-5 says the fix "is a design decision about the dispatcher and therefore the owner's", it blocks a stated deliverable, and it recurs for every flagged subcommand; no design or vision text decides dispatcher mechanics, which the ruling's no-vision class states accurately ("CLI mechanics are below the vision's altitude").
resolved           DID — forwarding is chosen with the reasoning laid out against both alternatives, and R1006 names the observable outcome (`aliases --check` works, no dispatcher edit for future flags, workaround reverted).
new_uncertainties  BL-19 — genuine consequence with an artifact edge: "forward arguments the dispatcher does not recognise" collides with the one token argparse consumes before dispatch, and the ruling's sweeping "Every flag a subcommand documents is reachable" made `--help` a case where the rule and the shipped behaviour disagree, forcing the steward's filing.
authority          WITHIN — it removes what a prior design decision "accidentally forbade" while explicitly preserving that decision (no subcommand table).
proportion         Decision: the top-level dispatcher forwards unrecognised arguments to the subcommand, which owns their parsing. ~17 lines.
quote              "Every flag a subcommand documents is reachable from the CLI" — R1006 text, first sentence (the rule BL-19 stress-tests).

id                 find_best_mobo:main:OD-11
uncertainty        BL-4 — "the alias table is filed under a gitignored path" and BL-6 — "the plan does not say where the alias table is loaded from."
should_have_asked  BORDERLINE — the design already implies the answer: R21 (grounding: "Transcripts local-only") is why `data/` is gitignored, and a hand-authored input plainly is not corpus, so ordinary judgement reaches "tracked path outside data/"; but the plan stated `data/aliases.toml`, plans are implemented as written, and BL-6 showed two blind authors already guessing — so a citable settlement was the process's only way to change it.
resolved           DID — one requirement fixes both items: a tracked default at the repo root, path always read from configuration, `git add -f` retired, migration observable from a clean checkout.
new_uncertainties  none.
authority          WITHIN — the no-vision class is used accurately ("where a file lives is below the vision's altitude") and the ruling stays inside the two logged items.
proportion         Decision: the alias table becomes a git-tracked input at a configured path outside the gitignored corpus directory. ~17 lines.
quote              "the alias table is hand-authored input, not cached corpus" — Rationale, first sentence.
