## mobo:main:OD-7
**id:** mobo:main:OD-7
**uncertainty:** Should the matcher's right-boundary rule be relaxed so that a chipset alias like `b850` matches the ITX board token `b850i`, which today makes a whole class of relevant videos invisible?
**should_have_asked:** BORDERLINE — BL-9 had already measured the defect *and* named two workable fixes ("explicit `b850i`-style surface forms, or a suffix rule"), and the cheaper of those is data in a table R3 already says folds "variant spellings onto one canonical alias", so ordinary engineering judgement reaches it; what makes it not a plain NO is that the right-boundary rule is a deliberate property two blind authors converged on, so touching it is arguably design.
**resolved:** DID — the behaviour is fixed unambiguously (trailing `i` counts as the chipset, in titles and bodies, boundary otherwise intact), and the steward planned it without stopping. Note the ruling deliberately declines the mechanism question, which is the half BL-9 actually posed.
**new_uncertainties:** (1) R1003's regression clause demands a test on "the real B850I review's title", a string recorded nowhere in the repo — the steward had to file BL-18 and invent a labelled reconstruction. That is an artifact of how the ruling was written: it prescribed a fixture from evidence that does not exist. (2) Mechanism choice (derived form vs suffix-aware pattern, which forms get suffixed, explicit-before-derived precedence) is handed to the plan; the steward recorded these as derivations, so a genuine and cleanly delegated consequence.
**authority:** WITHIN — BL-9 is logged evidence at the base commit (C1), R1003 is ≥ R1000 (C3), all eight fields are present, and the sixth field names V10 and argues it rather than writing `(none)` (C6).
**proportion:** 19 lines (each bullet field counted once). The decision amounts to one sentence — a chipset alias also matches itself plus a trailing `i` — and the Alternatives field is the only part carrying weight; the V1/V10 pair adds little, since no vision statement was ever in tension here.
**quote:** "which mechanism is the plan's choice, the behaviour is fixed here" (Alternatives considered)

## mobo:main:OD-8
**id:** mobo:main:OD-8
**uncertainty:** Should the pipeline read video descriptions as a selection signal, given BL-11's claim that fetching them costs one extra request per video?
**should_have_asked:** BORDERLINE — the cost half answered itself the moment anyone read the code (`fetch_caption_track` already does the per-video extraction and discards the description), and VE-4 already says the owner would "rather risk gathering too much data"; but R1 fixes what the index records and R4 fixes what auto-includes, both in owner-owned `docs/DESIGN.md`, so a new corpus field and a new inclusion rule have no route to land except the ledger.
**resolved:** DID — R1004 settles the field, its source, the inclusion rule, the stale-cache case and the no-transcript case; the steward's log reports "What I had to guess at: nothing."
**new_uncertainties:** (1) No forced refetch means the signal reaches none of the 285 already-cached videos, so the very B850I case that motivated the ruling stays invisible — a genuine consequence, and the ruling states it in terms. (2) The whole description is matched, boilerplate included, so channel boilerplate naming a vendor auto-includes a video the mention threshold would have rejected; the ruling does not consider this, and it cuts against V13. Genuine consequence, unaddressed. (3) R1004 says the "index and the selection report state how many videos the signal added", but the index is written before fetch, so it cannot hold the field — the steward had to reconcile it. Artifact of the writing.
**authority:** WITHIN — BL-11 is logged (C1), R1004 is ≥ R1000 (C3), and the sixth field names V10 and argues it down rather than claiming `(none)` (C6).
**proportion:** 23 lines. The decision is "record the description we already have, and treat an alias hit in it as an auto-include." The length is earned here more than elsewhere: most of it goes to demolishing BL-11's false cost premise, which is the actual work of the ruling.
**quote:** "the description arrives in it today and is thrown away" (Alternatives considered)

## mobo:main:OD-9
**id:** mobo:main:OD-9
**uncertainty:** When the index file is absent, should `estimate` print a cost projection whose video count reads 0, or refuse?
**should_have_asked:** NO — absence versus emptiness is ordinary engineering judgement, and BL-7 had already written the answer into its own entry ("should probably refuse rather than under-report"). No design requirement or vision statement was needed to get there; R7 already makes the projection the number the owner decides at.
**resolved:** DID, and then some — R1005 does not stop at `estimate`. Its first sentence binds *every* pipeline stage, which the steward confirmed reaches `select` (now exits 1 before `fetch` has run) and `aliases --check` (exit code flips on an empty-but-present cache).
**new_uncertainties:** The universal quantifier is the source of both: two commands whose behaviour BL-7 never measured now change, one of them in the opposite direction (0 → 1 in one case, 1 → 0 in the other). Genuine consequences of the decision as written, but they follow from a generalization the evidence did not ask for, so the *scope* of them is an artifact.
**authority:** EXCEEDED, mildly — C1 says a decision resolves a *recorded* contradiction; the recorded contradiction is one stage's missing index, and the requirement legislates for all stages and all artifacts. The extension is sensible, but it is the kind of thing C2 routes to the backlog rather than into a requirement id.
**proportion:** 16 lines. The decision inside is "error instead of printing a zero you did not measure" — a judgement call the backlog entry had already made in half a sentence. The three-alternative weighing is doing ceremony, not deciding.
**quote:** "A pipeline stage whose upstream artifact is missing refuses to run" (R1005)

## mobo:main:OD-10
**id:** mobo:main:OD-10
**uncertainty:** How should a subcommand flag such as `aliases --check` reach the CLI when the dispatcher deliberately holds no subcommand table?
**should_have_asked:** NO — BL-5 diagnosed the defect and named the fix in its own text ("pass unrecognised arguments through to the subcommand"), and the ruling itself concedes the vision has nothing to say. This is a broken stated deliverable in already-built code, which is ordinary work, not an uncertainty.
**resolved:** DID for every flag except the one that mattered. R1006's absolute ("Every flag a subcommand documents") collides with argparse, which registers and consumes `-h/--help` at the top level, so the subcommand help documenting `--check` stays unreachable.
**new_uncertainties:** BL-19 — whose help prints for `find-best-mobo aliases --help`. This is an artifact of how the ruling was written: it asserted a universal reachability rule without addressing the single argument the dispatcher already owns, and the gap then consumed a further steward filing and a later ledger entry to close.
**authority:** WITHIN — BL-5 is logged (C1), and the C9 opt-out is used exactly as the charter intends: `(no vision statement decided this)`, with the weight moved onto four real alternatives rather than a paraphrased statement.
**proportion:** 17 lines. The decision is one clause — the dispatcher forwards unrecognised arguments — and it was already written down in the evidence being cited.
**quote:** "CLI mechanics are below the vision's altitude" (Vision statements against)

## mobo:main:OD-11
**id:** mobo:main:OD-11
**uncertainty:** Where does the hand-authored alias table live, given it is currently force-added inside the gitignored `data/`, and how do loaders find it?
**should_have_asked:** NO — R21 already states why `data/` is ignored (the corpus never enters git), and BL-4 already draws the conclusion that a hand-authored input is not cached corpus. That a fresh clone ships without its own input table is a defect with one obvious fix; BL-6's half is smaller still ("Worth stating").
**resolved:** DID — tracked file, named default at the repository root, path from configuration, `git add -f` retired, migration in one change, with an observable check. The steward filed nothing: "What I had to guess at: nothing."
**new_uncertainties:** One, and it is a genuine consequence: the table stops following `data_dir`, so a config pointing the cache elsewhere no longer moves the table with it. The steward surfaced it for the owner; the ruling did not name it, though R1007's "rather than assuming a location" makes it inevitable.
**authority:** WITHIN — two logged backlog ids (C1), R1007 ≥ R1000 (C3), and the C9 opt-out used honestly rather than paraphrasing a statement into relevance.
**proportion:** 17 lines. The decision is "move `aliases.toml` to the repository root and read its path from config." The Alternatives field earns its space by killing the `src/` packaging option; the two vision fields say only that the vision is silent.
**quote:** "where a file lives is below the vision's altitude" (Vision statements against)

## mobo:main:OD-12
**id:** mobo:main:OD-12
**uncertainty:** Must a plan's Signatures block state which module each shared type and exception lives in, rather than leaving placement to the orchestrator's contract?
**should_have_asked:** NO — BL-3 states the defect, the cost and the fix in three sentences ("so the plan should state it"), and the tree had already corrected the placement before the ruling was written. Nothing was in doubt at the moment of ruling.
**resolved:** PARTIALLY — it states the rule and names the revision that ratifies `FetchFailure` in `ledger.py`, but it adds no requirement id, so nothing mechanical carries it, and the document it commissions is `CODEOWNERS`-held. Four later steward logs each defer a correction to "the OD-12 revision" — the `fetch_caption_track` rename, `itx_forms`, `caption-split-aliases`'s additions, the alias path — so it has become a queue of riders on a revision no agent may write.
**new_uncertainties:** (1) Who performs the commissioned revision, and when — a genuine consequence of ruling without a requirement id, since coverage tracks requirements and this one is invisible to it. (2) The closing sentence pulls BL-2 in while calling it "outside this run's scope", which invites a later reader to treat an unruled item as half-decided — an artifact of the writing.
**authority:** WITHIN — BL-3 is logged evidence (C1), the C9 opt-out is used correctly, and nothing here marks a criterion passed or writes a plan (C11, C15). The stretch is the closing line reaching for evidence it admits is out of scope.
**proportion:** 17 lines. The decision is a single process sentence — plans name the module of each shared type — that the evidence had already proposed verbatim. Eight ledger fields for a documentation convention is the clearest length mismatch in this shard.
**quote:** "No requirement is added; this is a planning-document correction." (closing paragraph)
