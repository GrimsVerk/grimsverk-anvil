Reader: Claude Opus 5, effort medium. Shard: S2.

## find_best_mobo:(single lane):OD-7

**id** find_best_mobo:(single lane):OD-7

**uncertainty** BL-9 — "an ITX board's own chipset is invisible… the matcher's right boundary `(?![a-z0-9])` refuses to match `b850` inside `b850i`… Needs a ruling."

**should_have_asked** BORDERLINE. The design already gives the alias table the job the fix needs: R3 requires the pipeline to "fold variant spellings onto one canonical alias", and `b850i` as a surface form of `b850` is squarely a variant spelling — the ruling's own first alternative ("Hand-listed `b850i`-style surface forms in the table — workable and data-not-code") is therefore reachable under an owner-authored requirement with no ruling at all. What is not reachable that way is the second half of the question: the right-boundary rule lives in code, and BL-9 proposes "a suffix rule" as an alternative, which changes matcher behaviour rather than table data. The mobo yardstick's sanctioned open questions do not name this one; MGAP-2 covers "the true recall of the alias table" but calls it "checkable only by hand-auditing a sample of excluded videos", which is not what BL-9 did. So: a competent agent could have shipped the data fix unaided; escalating the code-rule fix was defensible.

**resolved** DID. R1003 fixes the behaviour in one sentence ("A chipset alias also matches its ITX variant token… while the right-boundary rule stays in force for everything else") and explicitly hands the mechanism down: "which mechanism is the plan's choice, the behaviour is fixed here". The steward dispatched for OD-7 wrote `docs/plans/oracle/itx-chipset-variant.md`, `covers: [R1003]`, and recorded that the mechanism choices "are derivations, not uncertainties".

**new_uncertainties** BL-18 — "What is the real B850I review's title?" — filed LOW by the OD-7 steward and later ruled by OD-17. Part artifact, part genuine: the ruling's closing line names a regression against a string that exists nowhere in the record ("the real B850I review's title auto-includes on its chipset"), while BL-9 recorded only the board name and the zero-match measurement. Had R1003 named the board rather than the title, the filing would not have been needed; the underlying evidence loss is real, but this particular BL is produced by the requirement's wording. No other uncertainty was filed against OD-7.

**authority** WITHIN. It adds R1003, correctly at or above R1000, and decides a matching rule the design leaves to the alias layer rather than inventing product scope. One caveat I can state but not resolve: the sentence the sixth field quotes as V10 ("Where some other goal can only be met by processing content with no AMD or AM5 signal, that goal loses and a cheaper design is chosen") is not among the V10 text grounding.md records, and grounding.md quotes V10 elliptically, so whether it is a verbatim V10 sentence is UNCLEAR on the yardstick I have — the missing thing is the unelided V10 paragraph.

**proportion** Decision: an alias for a chipset also matches that chipset with a trailing `i`, so ITX boards stop being invisible to titles and bodies. Lines 350–368, 19 lines: the eight fields occupy lines 350–359, the requirement text and its measurement note the remaining nine.

**quote** "a 33-minute review of the MSI MPG B850I Edge TI matched `B850` zero times" (OD-7, Rationale)

## find_best_mobo:(single lane):OD-8

**id** find_best_mobo:(single lane):OD-8

**uncertainty** BL-11 — "the video description is never read, and it is where the chipset actually is… This is a `docs/DESIGN.md` question rather than a plan one."

**should_have_asked** YES. R1 fixes what the corpus index holds — BL-11 states it exactly: "R1's index records id, title, date and duration, and nothing downstream has a description to read" — and R4 fixes what auto-includes a video ("title alias hit auto-includes; else ≥N normalized mentions"). Adding a third recorded field and a third inclusion rule changes both owner-authored requirements, and `docs/DESIGN.md` is CODEOWNERS-owned, so an unattended agent cannot make that change itself. The vision does not decide it either way; V10's budget rule is what BL-11 correctly weighed the cost against. Escalation was the only available route.

**resolved** DID. R1004 states the recording point, the network claim ("no additional network request"), the selection effect ("automatic include, like a title hit"), the stale-cache rule ("A video cached before descriptions were recorded simply has no description signal — never an error") and the ledger interaction. The OD-8 steward wrote `description-signal` and reported "What I had to guess at: nothing… no `BL-<n>` was filed and none was warranted."

**new_uncertainties** None filed. Two consequences the ruling creates and does not name: the no-refetch clause means the signal reaches none of the 285 already-cached videos, so the very B850I case the Rationale rests on stays invisible; and matching the whole description means channel boilerplate can auto-include. Both are genuine consequences of the decision rather than artifacts of its wording — the steward surfaced them in the plan summary rather than as BL items.

**authority** WITHIN. R1004 is at or above R1000, and the ruling does the one thing the charter says the oracle is for: it resolves a recorded contradiction (BL-11's cost premise) against what the built system does, rather than inventing scope. Same caveat as OD-7 on quotation: the tail of the V2 sentence quoted here ("packed with useful knowledge about board safety and the boards I would actually buy") is not in the V2 text grounding.md records, which is elided; whether it is verbatim is UNCLEAR without the unelided V2 paragraph.

**proportion** Decision: the fetch stage records each video's description from the extraction it already runs, and an alias hit there auto-includes the video. Lines 370–392, 23 lines: eight fields in the first ten, the requirement text nine more, a two-line measurement note.

**quote** "the description arrives in it today and is thrown away" (OD-8, Alternatives considered)

## find_best_mobo:(single lane):OD-9

**id** find_best_mobo:(single lane):OD-9

**uncertainty** BL-7 — "a missing index makes the projection understate itself silently… A cost projection the owner spends against should probably refuse rather than under-report."

**should_have_asked** NO. The answer is in the vision in the sentence the ruling does not cite: V12 — "If he did not say it, the answer must say he did not say it. Silence has to read as silence." Absence reading as a real zero is exactly that failure one layer down, and S1 states the same rule for the corpus stage — "No silent gaps". BL-7 also supplies its own answer ("should probably refuse rather than under-report") and classes the gap as plan-and-contract silence, not a design contradiction. Nothing in the yardstick tells an agent to route this one; the mobo design's open questions (MGAP-1 to MGAP-5) do not include it.

**resolved** DID. R1005 is operative and testable ("A pipeline stage whose upstream artifact is missing refuses to run, naming the absent artifact and the stage that produces it… absence is an error"), and the OD-9 steward wrote `refuse-on-missing-artifact` in three slices reporting "None: every decision derived from the design."

**new_uncertainties** None filed. The ruling's first sentence generalises past BL-7's question — BL-7 asked about `estimate`, R1005 rules on "a pipeline stage" unqualified — and the steward recorded the resulting reach as two live behaviour changes: "`select` now exits 1 before `fetch` has run, and `aliases --check` on an empty-but-present cache now exits 0 where it exits 1 today." Those are artifacts of the requirement's unqualified wording, not consequences of the question asked; neither was filed as a BL, and the second inverts an existing exit code.

**authority** WITHIN, with a thin fifth field. The requirement is at or above R1000 and the ruling stays inside stage behaviour. But V3 — "Cost is about not being *stupid*… rather than a hard constraint" — is a statement about spending budget, and the decision is about not printing a wrong denominator; V12, the statement that actually decides it, is not named anywhere in the entry. The sixth field is the sanctioned `(none)` form and reads as a defensible claim here.

**proportion** Decision: a stage whose upstream artifact is absent refuses to run rather than treating absence as an empty value, so `estimate` never prints a projection without an index. Lines 394–409, 16 lines: eight fields across ten of them, four lines of requirement text.

**quote** "absence and emptiness are different facts and must read differently" (OD-9, Rationale)

## find_best_mobo:(single lane):OD-10

**id** find_best_mobo:(single lane):OD-10

**uncertainty** BL-5 — "the slice's stated deliverable cannot be reached from the command line… the top-level `parse_args` rejects `--check` before dispatch: `error: unrecognized arguments: --check`."

**should_have_asked** BORDERLINE, leaning not warranted. Nothing in either owner document decides it — the only relevant requirement is R18's "(nf) Linux CLI, Python 3.12", and the ruling itself concedes the point in its sixth field: "CLI mechanics are below the vision's altitude". A documented deliverable that cannot be invoked is a defect with an obvious fix, and the charter anticipates exactly this class with its opt-out "for the ruling class the vision genuinely does not decide". What gives the escalation any warrant is not the owner's documents but a plan's own decision: BL-5 argues the dispatcher's no-subcommand-table property is "a design decision about the dispatcher and therefore the owner's". On the frozen yardstick that property is nowhere in `docs/DESIGN.md`, so the warrant is self-generated by the planning layer.

**resolved** DID. R1006 fixes the mechanism ("the top-level dispatcher forwards arguments it does not recognise to the invoked subcommand, which owns their parsing and their errors"), names the acceptance case and requires the workaround's removal. The OD-10 steward wrote `subcommand-flag-forwarding` in three slices and built it.

**new_uncertainties** BL-19 — "When `--help` follows a subcommand… whose help prints, the subcommand's or the dispatcher's?" — filed LOW, later ruled by OD-18. Genuine consequence of the decision and partly an artifact of its absolutism: R1006 says "*Every* flag a subcommand documents is reachable", and argparse reserves `-h/--help` at the top level, so the requirement as written collides with the one flag it did not consider. BL-19 states the collision in those terms: "the rule and the shipped behaviour disagree on exactly this argument."

**authority** WITHIN. It uses the charter's `(no vision statement decided this)` class, which shifts the weight onto Alternatives considered, and that field carries three real options with reasons — a central table (rejected as recreating a shared edit point), the Python workaround (rejected as leaving the deliverable unreachable), and forwarding (chosen). That is the sanctioned shape for a question the vision does not decide, not a vision sentence stretched to fit.

**proportion** Decision: the dispatcher forwards unrecognised arguments to the subcommand, which parses them itself. Lines 411–427, 17 lines: eight fields in ten, six lines of requirement text.

**quote** "the top-level parser rejects `--check` before dispatch ever happens" (OD-10, Rationale)

## find_best_mobo:(single lane):OD-11

**id** find_best_mobo:(single lane):OD-11

**uncertainty** BL-4 — "the alias table is filed under a gitignored path… it belongs outside `data/`"; and BL-6 — "the plan does not say where the alias table is loaded from… Worth stating."

**should_have_asked** NO. Both items state their own answers and neither asks for a ruling — BL-4 ends "it belongs outside `data/`", BL-6 ends "Worth stating", and neither carries the "Needs a ruling" marker BL-8 and BL-9 both carry. The reasoning is already in an owner requirement: R21 makes the corpus "local-only, never redistributed", which is why `data/` is ignored, and the alias table is not corpus — BL-4 makes that distinction itself ("hand-authored input, not cached corpus, so a fresh clone would have none"). Nothing in `docs/VISION.md` bears on file placement, which the ruling concedes: "where a file lives is below the vision's altitude."

**resolved** DID. R1007 fixes the location, the tracking status, the default (`aliases.toml` at the repository root), the config-read rule, the retirement of `git add -f`, and the requirement that the move and the default flip land together. The OD-11 steward wrote `tracked-alias-table` and reported "What I had to guess at: nothing," with eleven derivations recorded and nothing filed to the backlog.

**new_uncertainties** None filed. One genuine consequence surfaced by the steward rather than by the ruling: "the table stops following `data_dir`, so a config pointing `data_dir` at another cache no longer moves the table with it." That follows from R1007's decoupling and is the kind of live behaviour change the ruling's own text does not mention.

**authority** WITHIN. R1007 is at or above R1000; the ruling uses the no-vision opt-out and pays its price in Alternatives considered, which weighs three placements with reasons (force-add retained, `src/` package data, tracked root path). It settles BL-6 inside the same requirement rather than filing a second decision, which is scope the evidence already put in front of it.

**proportion** Decision: the alias table is a git-tracked file outside `data/`, defaulting to the repository root, and every loader reads its path from configuration. Lines 429–445, 17 lines: eight fields in ten, six lines of requirement text.

**quote** "the plan's silence made two blind authors guess (they happened to agree)" (OD-11, Rationale)

## find_best_mobo:(single lane):OD-12

**id** find_best_mobo:(single lane):OD-12

**uncertainty** BL-3 — "the plan does not say which module a type lives in. The shared contract had to assign them, and got `FetchFailure` wrong… so the plan should state it."

**should_have_asked** NO. BL-3 states the remedy in its own last clause, and the rule was already on the record: the 2026-08-14 escapes row on the asymmetric blind briefs ends "any behaviour both sides can observe must live in the plan rather than in a prompt", which is the same rule one noun over. The ruling itself accepts the classification — "plan hygiene is process, below the vision's altitude" — and its Alternatives field cites that escape as its own authority ("the asymmetric-brief escape already taught that anything both blind sides can observe must live in the plan"). Neither owner document says anything about plan Signatures blocks, and no gap in either design sanctions this escalation.

**resolved** PARTIALLY. The forward-looking half settled and was used: later stewards apply it by name (the OD-11 plan "cites OD-11 (and OD-12 for the module-placement rule)"). The corrective half did not settle. The ruling assigns the fix to a document agents cannot land unattended — "The next revision of `docs/plans/corpus-and-checkpoint.md`… states, per shared type and exception, the module it lives in" — and that plan is CODEOWNERS-owned. Four later stewards each parked a correction against a revision that no agent is dispatched to write: OD-8's ("OD-12 already commissions its revision, so this rename rides that revision"), OD-9's, OD-10's and OD-11's all say the same. Adding no requirement means no coverage check tracks whether it ever happens.

**new_uncertainties** BL-2 is invited by name — "BL-2, outside this run's scope, is the same class of correction and can ride in the same revision when it is ruled." That is a genuine consequence of choosing a revision-shaped remedy rather than an artifact of wording, and it did not converge: every subsequent oracle log through 2026-08-20 reports "BL-1 and BL-2 remain the only unruled backlog items", deferred each cycle.

**authority** WITHIN, at the edge. It adds no requirement, cites logged evidence (BL-3), and uses the no-vision class with three real alternatives, all of which the charter sanctions. What it does that the schema does not describe is direct the content of a CODEOWNERS-owned plan document and ratify a placement the built tree had already corrected ("`FetchFailure` lives in `ledger.py`, with a compatibility re-export in `transcripts.py`") — recorded, not enacted, so it does not cross into editing an owned document.

**proportion** Decision: every plan's Signatures block must name the module each shared type and exception lives in. Lines 447–463, 17 lines: eight fields in ten, five lines of prose, three of which are about work other than the decision (the pending revision, the shim's retirement, BL-2).

**quote** "No requirement is added; this is a planning-document correction." (OD-12, prose after the fields)
