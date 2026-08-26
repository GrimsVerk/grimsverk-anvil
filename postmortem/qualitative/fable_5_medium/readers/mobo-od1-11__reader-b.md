The shard's rulings cite ESC items whose text is not in the backlog. The rules allow `git show` on the mobo repo, so I'll pull the escapes ledger for the ESC-17..23 wording.
id                 find_best_mobo:main:OD-1
uncertainty        "BL-12 — Make template updates stop costing a manual intervention" (with ESC-17, the template-sync conflict incident)
should_have_asked  NO — the answer was already in the evidence and the preamble: BL-12 itself ends "Both the check and the workflow it guards are owner-owned gate paths, so the ruling is the owner's", and the preamble says the oracle "cannot invent a design change". Nothing was left for the oracle to decide; the ruling's real function was stopping the driver re-handing the item, which OD-1's own alternative (3) names.
resolved           DID — the next agent knows to plan nothing, and the one lawful motion (upstream, `docs/template-bugs.md`) is named.
new_uncertainties  none. BL-12 stays open as standing intent, but that is its filed state, not something the ruling generated.
authority          WITHIN — it declined every path into gate-owned files, which is the preamble's boundary applied correctly; the no-vision class is accurate ("the vision governs the product").
proportion         Decision: nothing may be done here, the fix belongs to the owner/template, so record that and commission nothing. ~16 lines.
quote              "silence here reads as 'nothing found'" — OD-1, Alternatives considered (3).

id                 find_best_mobo:main:OD-2
uncertainty        No BL item; ESC-18/19/20 — "the review gate blocked two of this session's own pull requests…", "an agent knowingly departed from a documented rule…", "four pull requests were left open at once…" (docs/escapes.md)
should_have_asked  NO — each escape's fix either already existed on the tree (`escapes-append-only.sh`, the one-PR-in-flight rule, `pr-queue.sh`) or sits in owner-owned gate paths; verifying that is ordinary engineering, not a design contradiction. The oracle was handed them by the driver, so a recorded disposition was still the only way to stop re-handling.
resolved           DID — each escape is checked against the tree with the guarding mechanism named; the next agent has nothing to build and knows why.
new_uncertainties  none.
authority          WITHIN — refuses to commission gate-path work, refuses to encode process as product requirements; halt correctly rejected ("no tenet is at stake").
proportion         Decision: all three process escapes are already guarded or owner-gated, so no design change and no plan. ~10 lines.
quote              "Nothing here is plannable by an agent" — OD-2, Rationale.

id                 find_best_mobo:main:OD-3
uncertainty        No BL item; ESC-21/22/23 — "the first real run produced an empty corpus… `classify` reads `upload_date`…", the pytest-counter-dependent test, the dead `auto-merge.yml` (docs/escapes.md)
should_have_asked  NO — all three defects were already fixed and, for ESC-21, the design side was already the owner's: R25 ("Date boundary uses a fixed two-month slop constant… per-video exact dates explicitly rejected") is quoted in the ruling as "the design answering ESC-21". Confirming fixes against the tree is ordinary judgement.
resolved           DID — with one soft edge: the closure bookkeeping it names ("completing correction rows… on a chore branch") is assigned to nobody in particular, though it is explicitly marked as outside this role's paths.
new_uncertainties  none.
authority          WITHIN — declines to duplicate R25, declines gate-path work; ESC-22 is cited as the model of a demonstrated check, which is the durable-evidence section applied, not new scope.
proportion         Decision: the three fixes and checks that landed are sufficient; only ledger bookkeeping remains, and it is not the oracle's to write. ~10 lines.
quote              "the stub stays a stub until that check runs somewhere" — OD-3, Rationale.

id                 find_best_mobo:main:OD-4
uncertainty        "BL-10 — merged excerpts inflate the corpus about fivefold, and the cost projection with it"
should_have_asked  BORDERLINE — re-cutting from cues instead of concatenating is reachable by ordinary engineering judgement once the 4.8x measurement exists, and BL-10 itself filed it as "a signature change, so it is a plan question", not a design one. What tips it toward legitimacy: the design was silent on merge semantics, `docs/architecture.md` had the wrong theory in writing, and R7 makes the projection load-bearing ("Before any model call: printed cost projection… pipeline stops"), so pinning the invariant at design level is defensible.
resolved           DID — R1000 states a testable bound (summed excerpt chars never exceed transcript chars), names what computes from the re-cut text, and delegates the signature to the plan exactly where BL-10 put it.
new_uncertainties  none — unlike OD-6/OD-7, the regression fixture it demands is recoverable, because BL-10 recorded its numbers (28,438 → 137,246).
authority          WITHIN — V3 quoted in full; the against-field genuinely engages V4 and defuses it correctly (duplication is not information).
proportion         Decision: merged windows are re-cut from the cues so each character counts once, and projection and R28 ratio compute from the re-cut text. ~22 lines.
quote              "paying repeatedly for identical characters" — OD-4, Rationale.

id                 find_best_mobo:main:OD-5
uncertainty        "BL-13 — Send whole transcripts instead of excerpts" (with BL-10)
should_have_asked  YES — an owner-filed proposal explicitly touching "docs/DESIGN.md R5, R6 and R17", CODEOWNERS-held; no engineering judgement settles a recorded owner proposal against a recorded owner ruling (the 2026-08-16 keep-excerpting decision). This is exactly the ruling class the ledger exists for.
resolved           PARTIALLY — at the time it settled the blocker cleanly ("This resolves the pending uncertainty that blocks `docs/plans/whole-transcript-threshold.md`"), but the cap it added was reversed: grounding R28 reads "NOT capped (supersedes R1001 / OD-5 by owner's 2026-08-19 ruling)", so the question was re-decided by the owner almost immediately.
new_uncertainties  BL-14 (does the capped plan still stand — genuine consequence: the owner overruled the cap); and downstream of R1001's supersession, BL-20/BL-21/BL-22 (superseded-plan dispatch, permanent coverage gap, driver livelock) — genuine consequences of this decision minting a requirement id that later had to be retired, though the severity is a tooling artifact (`coverage.sh` not reading supersessions), not this ruling's wording.
authority          WITHIN — it explicitly refused the part that was not its to take ("reversing a recorded owner ruling with no new measurement… is not this ledger's to do"), decided the residue from quoted V10/V4, and pre-declared its own supersession path. The owner overruling it is the V8-style "stops on a decision, not on work" mechanism operating, not an authority breach — but the cap was the one piece of invented shape, and it did not survive.
proportion         Decision: keep excerpting below the R28 threshold and cap the whole-transcript path at the bundle token cap. ~22 lines.
quote              "Cap at the bundle token cap — chosen, as the blocked plan itself proposed" — OD-5, Alternatives considered.

id                 find_best_mobo:main:OD-6
uncertainty        "BL-8 — a split compound word is invisible to the alias table"
should_have_asked  YES — BL-8 says in terms "Needs a ruling before either is built", both filed directions carry the trap it names (`the b650` → `theb650`), and silent recall loss goes straight at V1 ("Real, sourced information about which boards Buildzoid considers safe"), the sentence the ruling leans on.
resolved           PARTIALLY — the matching rule itself is precise (token-join with boundary alignment, hyphen folding, the `theb650` negative), and it correctly picked a third mechanism neither filed direction offered. But it never says what stretch of text the rule applies over, and that gap stopped the very next steward cold ("Plan pending oracle ruling on BL-16. No plan was written" — steward-od-6.log), costing a full dispatch cycle and a second oracle run (OD-15).
new_uncertainties  BL-16 (cross-cue splits) — genuine underspecification, an artifact of how the ruling was written: it fixed the rule and was silent on its domain. BL-17 (the 52-variant set) — an artifact of the ruling's wording: "BL-8's measured 52-variant set lands as a fixture" orders up data that exists in no commit, so the fixture could only ever be a reconstruction (OD-16 had to rule on the provenance).
authority          WITHIN — V1 quoted in full; the V7 against-field is a real engagement (filtered-hard vs. invisible is a sharp, honest distinction).
proportion         Decision: an alias also matches the concatenation of adjacent whole tokens with every internal space on a token boundary, never inside a fused token. ~24 lines.
quote              "BL-8's measured 52-variant set lands as a fixture" — OD-6, R1002 text.

id                 find_best_mobo:main:OD-7
uncertainty        "BL-9 — an ITX board's own chipset is invisible"
should_have_asked  YES — BL-9 ends "Needs a ruling", the measured case is total (33-minute B850I review, zero `B850` matches, title include missed), and the choice between surface forms and a suffix rule trades against a boundary rule that is "right in general". V1 answers which way to lean, not which mechanism; the ruling correctly fixed behaviour and left mechanism to the plan.
resolved           DID — the steward planned from it without stopping (steward-od-7.log: mechanism choices recorded "as derivations, not uncertainties", because "OD-7 hands the mechanism to the plan in terms").
new_uncertainties  BL-18 (the real review's title) — an artifact of how the ruling was written: the regression is anchored on "the real B850I review's title", a string in no commit (`data/index.jsonl` is gitignored); the same unrecorded-measurement class as BL-17, repeated one ruling later.
authority          WITHIN — V1 quoted in full; the V10 against-field is honest (an AM5 ITX review is the opposite of no-signal material).
proportion         Decision: a chipset alias also matches its trailing-`i` ITX variant token, counted as a chipset mention, with the right-boundary rule intact elsewhere. ~19 lines.
quote              "the real B850I review's title auto-includes on its chipset" — OD-7, R1003 regression clause.

id                 find_best_mobo:main:OD-8
uncertainty        "BL-11 — the video description is never read, and it is where the chipset actually is"
should_have_asked  YES — BL-11 says itself "This is a `docs/DESIGN.md` question rather than a plan one: R1's index records id, title, date and duration", and the design's R1 enumeration is owner text no plan may widen. The cost trade BL-11 poses ("an extra request per video") is exactly what the ruling had to weigh.
resolved           DID — and it is the strongest resolution in the shard: it refutes BL-11's cost premise from the built system (the description already arrives in the per-video fetch and is discarded), then writes R1004 with the edge cases pre-answered (cached-before videos carry no signal, never an error; "a description cannot conjure a transcript"). The OD-8 steward guessed at nothing and filed no BL.
new_uncertainties  none filed; the two real costs (285 cached videos stay blind absent a refetch; boilerplate can auto-include) are stated and instrumented via the inclusion-reason counts — genuine consequences, made observable per the durable-evidence rule rather than left latent.
authority          WITHIN — V2 quoted in full; the V10 against-field engages the actual objection (cost) and dissolves it on evidence.
proportion         Decision: record the description from the fetch already being made, and treat a normalized alias hit in it as an automatic include under its own counted reason. ~23 lines.
quote              "in the built system that premise is false" — OD-8, Rationale.

id                 find_best_mobo:main:OD-9
uncertainty        "BL-7 — a missing index makes the projection understate itself silently"
should_have_asked  BORDERLINE — BL-7 pre-answers itself ("should probably refuse rather than under-report"), and refusing on a missing input is ordinary engineering judgement; but the design and contract were both silent ("Neither plan nor contract said what to do, so it was built the forgiving way"), and R7 makes this the one number the whole checkpoint mechanism exists to make trustworthy, so pinning it at design level is defensible rather than gratuitous.
resolved           DID — refuse, naming the absent artifact and its producing stage; present-but-empty is a value, absence is an error; observable in exit and message.
new_uncertainties  none filed — but R1005's opening generalization ("A pipeline stage whose upstream artifact is missing refuses to run") silently widened BL-7's `estimate` case to every stage, which the OD-9 steward later had to flag to the owner as two live behaviour changes (`select` exits 1 pre-fetch; `aliases --check` on an empty cache flips to 0). An artifact of broad wording, not of the decision itself.
authority          WITHIN — V3 quoted; the genuinely-empty against-field ("refusing to print a wrong number stops no work and spends nothing") is plausible, though the unqualified first sentence is a small step past what BL-7's evidence covered.
proportion         Decision: a stage with a missing upstream artifact refuses and names it; in particular `estimate` never prints a projection without an index. ~16 lines.
quote              "absence and emptiness are different facts and must read differently" — OD-9, Rationale.

id                 find_best_mobo:main:OD-10
uncertainty        "BL-5 — the slice's stated deliverable cannot be reached from the command line, and the plan contradicts itself"
should_have_asked  YES — BL-5 routes it explicitly ("a design decision about the dispatcher and therefore the owner's"), it blocks a stated deliverable (`aliases --check`), and it recurs by construction for every flagged subcommand; three genuinely different fixes existed and one (the central table) would undo a deliberate slice-1 design decision.
resolved           DID — the steward built a three-slice plan from it with exactly one filed uncertainty; R1006 states the behaviour, the reverted workaround, and the no-dispatcher-edit property.
new_uncertainties  BL-19 (`--help` after a subcommand) — a genuine consequence of the rule's universal wording: "Every flag a subcommand documents is reachable" collides with the one token argparse owns before dispatch, and `--check` is documented nowhere but that unreachable help. Not an artifact; the rule really is silent on its own hardest case, and a later oracle run (OD-18) had to close it.
authority          WITHIN — the no-vision class with "CLI mechanics are below the vision's altitude" is the accurate value, and Alternatives carries the reasoning as the preamble demands.
proportion         Decision: the dispatcher forwards unrecognised arguments to the subcommand, which owns their parsing, preserving the no-table property. ~17 lines.
quote              "removing what it accidentally forbade" — OD-10, Rationale.

id                 find_best_mobo:main:OD-11
uncertainty        "BL-4 — the alias table is filed under a gitignored path" and "BL-6 — the plan does not say where the alias table is loaded from"
should_have_asked  BORDERLINE, leaning NO — BL-4's category diagnosis plus R21's stated reason for the ignore ("Transcripts local-only"; the corpus never enters git) make "tracked input outside `data/`" close to forced, and BL-6's two blind authors already agreed on the load path. What justifies a ruling anyway: the built state (`git add -f`) survives only until someone cleans the ignored directory, and a plan cannot move a file the merged plan placed — so the design layer was the only writable home for the fix.
resolved           DID — one requirement fixes both items (tracked root-level home, path from configuration, force-add retired, migration in one change, observable from a clean checkout); the OD-11 steward reported "What I had to guess at: nothing."
new_uncertainties  none filed; one unfiled consequence surfaced downstream — the table stops following `data_dir`, a live behaviour change the steward had to flag as "the one bullet they could say no to". Genuine consequence of the decoupling, small, and not the ruling's wording.
authority          WITHIN — no-vision class ("where a file lives is below the vision's altitude") is the accurate value; alternatives are real and each rejection reasoned.
proportion         Decision: the alias table becomes a git-tracked root-level input whose path every loader reads from configuration. ~17 lines.
quote              "hand-authored input, not cached corpus" — OD-11, Rationale.
