Reader: Claude Opus 5, effort medium. Shard: S3.

## find_best_mobo:(single lane):OD-13

**id** find_best_mobo:(single lane):OD-13

**uncertainty** BL-14 — "Does the merged plan `capped-whole-transcript-path` still stand now that the owner's 2026-08-19 ruling (`docs/DECISIONS.md`) overrules OD-5's cap and amends R5/R28…?" (also cites BL-13).

**should_have_asked** BORDERLINE. The substantive answer was already written in `docs/DESIGN.md` R28, which per the yardstick reads "**The whole-transcript path is not capped** — this supersedes R1001 (`OD-5`) by the owner's 2026-08-19 ruling", and further "An over-cap transcript is delivered across sequential bundles rather than falling back to excerpts". R28 names both OD-5 and the mechanism, so no reading of the evidence was needed to know the cap was gone; the yardstick flags R28 as exactly the trap of "a decision the DESIGN document has already taken and given a reason for". What was NOT already available is the ledger act itself: the charter's append-only rule ("When one turns out to be wrong, write a **new** decision that names the old id") makes the oracle the only writer who can retire R1001, so a ledger entry had to exist whatever an engineer thought. Two further facts cut against calling this an agent escalating the obvious: BL-14 is recorded "— filed by: owner (recorded from chat by the postmortem session)", and it arrived with its own proposed default, which the ruling adopts in full.

**resolved** DID. R1001 is superseded, R1008 is written out as requirement text, the named plan is declared partly wrong with the three specific constructs to delete (`EXCERPTS_OVER_CAP`, the no-block-over-cap invariant, `videos_over_cap`), and the sequencing is stated (`recut-merged-excerpts` first). The steward dispatched afterwards re-cut the plan without filing any further question on the routing, which is the operational evidence it settled.

**new_uncertainties** BL-20 (the driver will eventually commission `whole-transcript-threshold` slice 1) — genuine consequence: the ruling leaves an owner-owned plan standing while forbidding its slice, and nothing agent-writable closes that. BL-21 (a superseded requirement id is uncoverable; `coverage.sh` reports `R1001 NOT PLANNED` forever) — genuine consequence of choosing supersession in the ledger rather than silence, though the ruling's own Alternatives field explicitly rejected "Supersede R1001 with nothing", so the cost was taken knowingly and not noted. BL-22 (the driver livelocks re-dispatching a steward for OD-5) — downstream of BL-21, same root, and it consumed a whole unattended session before being filed. None of the three is an artifact of wording; all follow from the supersession being real.

**authority** WITHIN. The ruling decides only what BL-14 asked and what the owner's own amended R28 already directs; the supersession lifecycle it uses is the charter's ("superseded rather than revised", ids only increase). R1008 adds reporting scope beyond R1001's, namely "how many videos exceed one bundle's token cap and the number of sequential bundles each such transcript spans" — the Alternatives field grounds keeping the observability in R1001's second sentence, but the *extension* to per-video bundle spans is not separately grounded, and the ruling cites V4 rather than the durable-evidence clause the yardstick names as the one authorisation for adding an observer.

**proportion** Decision: R1001 is superseded by R1008, which keeps the per-path checkpoint reporting and drops the cap and the excerpt fallback, and the merged plan implementing the cap must be re-cut before anything builds it. Reached in 29 lines (465–493), of which the single **Alternatives considered** field runs to about 10.

**quote** "that plan is partly wrong and must not be built as merged" — Rationale, final sentence.

## find_best_mobo:(single lane):OD-14

**id** find_best_mobo:(single lane):OD-14

**uncertainty** BL-15 — "The zero-duration warning cries wolf on every real run… **The warning is a false positive, and it is a permanent one.**" (also cites ESC-21).

**should_have_asked** NO. BL-15 is not a question; it is a measured finding that already carries its own answer. Its three numbered "Directions" are: judge on evidence not on count; use a listing Shorts marker; keep the banner for the real case and make the ordinary case a one-line count. The ruling adopts directions 1 and 3 and says so verbatim in Alternatives — "Judge each entry on its own evidence — chosen, BL-15's directions 1 and 3 together." BL-15 even specifies the test pair the requirement pins ("a dateless, durationless listing entry does NOT trip the warning, and that a dated one with no duration still does"). Nothing in `docs/VISION.md` bears on warning hygiene — the oracle's own worker log for this run says the V1 citation "is honest but stretched — the vision says nothing about operational signal quality". `docs/DESIGN.md` R1 does bear on the outcome only in that Shorts must be "excluded by recorded classification rules, not silently", which the current behaviour already satisfies. The one thing genuinely reserved to the oracle is the R-id: only a decision here may add an R1000-series requirement, so the ledger entry is a bookkeeping necessity rather than an uncertainty.

**resolved** DID. R1009 names the discriminating evidence (no duration and no date in either of `upload_date`/`timestamp` = Shorts shape, count line; real date with no duration = banner naming ids) and pins both sides as tests. A builder can act on that text without asking anything further.

**new_uncertainties** None filed. One thing is left open by design: "whether the flat listing carries such a marker is a mechanism question for the plan, and… the plan may use it where present" — a genuine delegation, explicitly bounded, not an artifact. The worker log for the later OD-22 run records "OD-14's R1009 remains genuinely unplanned", which is a scheduling residue rather than a new uncertainty.

**authority** WITHIN. It rules on logged evidence (BL-15, ESC-21), adds one requirement at R1009 in sequence, supersedes nothing, and confines itself to the index stage's classification reporting. The vision field is the weak part: V1 is about "which boards Buildzoid considers safe", and reaching it requires the chain "a genuine board video misclassified as a Short leaves the corpus" — this is closer to what the charter calls searching the vision than weighing it, and the charter's opt-out `(no vision statement decided this)` was available and not used. The against-field (V12) is, by contrast, argued rather than dismissed.

**proportion** Decision: an entry with neither a duration nor a date is the listing's ordinary Shorts shape and is reported as a one-line count, while the loud banner is reserved for a dated entry with no duration and names the ids. Reached in 25 lines (495–519).

**quote** "The check that exists to catch a silent drop currently guarantees one goes unnoticed" — Rationale (a near-verbatim carry-over of BL-15's own cost 2).

## find_best_mobo:(single lane):OD-15

**id** find_best_mobo:(single lane):OD-15

**uncertainty** BL-16 — "Does R1002 (OD-6) have to recover an alias split across a **cue boundary** — `toma` ending one cue and `hawk` beginning the next — or only a split inside one cue's text?" (also cites BL-8).

**should_have_asked** BORDERLINE. Nothing in either owner document decides it: `docs/DESIGN.md` R3 asks only that variant spellings fold onto one canonical alias, R5 makes `start_seconds` the anchor excerpt windows are cut from, and the yardstick records that "Neither vision says anything about when a plan SHOULD escalate versus decide for itself" — the mobo vision's V8–V11 note ("None of them is a reason to stop working and wait for me") governs tenet collisions, and this is not one. Against escalation: the ruling's own reasoning is that the answer is cheap and reversible — "ruling within-cue today and widening later costs one superseding entry and a contained code change" — and no cross-cue failure has ever been measured, which is ordinary judgement territory. For escalation: the other branch would have forced a semantics choice on `start_seconds`, the field R5 and R14 both stand on, which is the sort of thing the design layer, not a builder, settles. The design does not name this as a sanctioned gap (the five MGAPs are window size, alias recall, retraction pass, Zen 6, stopping rule), so it gets no protection of the kind anvil's test note gives.

**resolved** DID. R1010 fixes the binary (within one cue), states the consequence for `start_seconds`, requires the cross-cue counter to be reported per run "(zero included)", and pins the distinguishing test pair. It also explicitly closes BL-16's second question ("no mention ever spans cues, so `start_seconds` is always the start of the single cue containing the match") and its third (slice sizing is the steward's). The steward's next plan covered `[R1002, R1010]` and filed nothing further on this point.

**new_uncertainties** Two, both genuine consequences rather than wording artifacts. (1) The counter is new plan work whose slice placement is handed onward — "whether that is a fourth slice or folds into an existing one is the steward's sizing call"; the steward duly placed it as slice 4 and also had to choose what text the counter joins and where the count is carried, choices the ruling did not make. (2) The ruling deliberately invites its own future supersession — "a material count is logged evidence for superseding this decision rather than a silent loss" — which is a genuine consequence of scoping out a class of mentions.

**authority** WITHIN, and the most careful of the five on this axis. It splits the question: the mechanism binary is declared undecided by the vision ("The within-cue/cross-cue binary itself is a mechanism question no vision statement decides") with the weight moved onto Alternatives, exactly as the charter's opt-out class requires; and the measurement half rests on the durable-evidence sentence, which the yardstick names as the one clause authorising an oracle to add an observer as part of a decision. It quotes that sentence verbatim rather than naming a V-id, because the section is unnumbered — the reviewer noted this and accepted it.

**proportion** Decision: R1002's token-join rule applies within one cue's normalized text and never across a cue boundary, and a match that would exist only across a boundary is counted and reported per run but never emitted. Reached in 27 lines (521–547), of which **Alternatives considered** is four numbered options in roughly 9 lines.

**quote** "plausible and measured are different states of evidence" — Rationale.

## find_best_mobo:(single lane):OD-16

**id** find_best_mobo:(single lane):OD-16

**uncertainty** BL-17 — "What are BL-8's 52 measured caption variants? … the list itself is in no commit, no journal entry and no run record, so the fixture R1002 asks for cannot be recovered, only rebuilt." (also cites BL-8).

**should_have_asked** NO. BL-17 classes itself **LOW** — "it is fixture content only — no signature, slice boundary or external format turns on it" — and the steward proceeded on its own default and shipped the plan before this ruling existed ("proceeded on the default", and the OD-6 plan's slice 3 was written and merged). Nothing in `docs/VISION.md` or `docs/DESIGN.md` addresses fixture provenance; R20 asks only that the suite run "offline and deterministically against fixtures". The answer — a reconstruction declares itself a reconstruction and only observed things claim measured provenance — is ordinary engineering honesty, and the ruling's own closing line concedes it was already built that way: "its slice 3 already satisfies every point above, so this ruling is the next-cycle review… ratifying it". The ruling does add value on BL-17's two "facts worth a ruling" (the `steel-legend` arithmetic and the draft's five failures), but those were resolved by rereading BL-8, which the filer could have done.

**resolved** DID. Five concrete, checkable constraints on the fixture: the self-declaration, the three named failures verbatim, demonstrated-or-labelled `†` marks, a required `never_match` reject set, and a size floor pinned to the fixture's own landed count with 52 carrying "no evidentiary weight anywhere in the suite". No requirement added, no re-cut, plan builds as merged.

**new_uncertainties** The demonstrated-or-labelled rule binds the fixture author to observe each `†` mark red before recording it — a genuine consequence, and it recurs as a binding constraint in OD-17. The provenance rule this ruling sets is then reused one run later ("OD-16's provenance rule applied one file over"), so the ruling generated a precedent rather than a question. One artifact of how it is written: it materially changes what R1002's sentence "BL-8's measured 52-variant set lands as a fixture" requires while recording "**Requirements superseded:** (none)"; the review artifact flags exactly this — "it materially reinterprets R1002's closing clause… That's arguably more than the 'planning-document correction' precedent" — and the ledger carries no pairing for a reader who later reads R1002 alone.

**authority** WITHIN. The charter's remit is "a recorded contradiction between the design and reality", and an oracle requirement asking for a set that no longer exists is precisely that; deciding what discharges it is the ruling's own business, and it adds no scope beyond the fixture the plan was already cutting. The vision field is the weak part again: V1 is a statement about sourced board-safety information and reaching a test fixture from it takes two hops, so the fifth field is doing less work than the sixth, where V12 is genuinely engaged one level down ("reconstruction wearing measured provenance").

**proportion** Decision: the 52-variant fixture lands as a self-declared reconstruction whose named failures alone carry measured provenance, with the lost original recorded as unrecoverable. Reached in 39 lines (549–587) — the longest of the five relative to what it settles, with a four-option Alternatives field and a six-bullet discharge list for a question its own filer rated LOW and had already acted on.

**quote** "So the number 52 describes a lost list: it may size the reconstruction" — Rationale.

## find_best_mobo:(single lane):OD-17

**id** find_best_mobo:(single lane):OD-17

**uncertainty** BL-18 — "What is the real B850I review's title? R1003 (OD-7) names the regression as 'the real B850I review's title auto-includes on its chipset', and that title is in no commit, no journal entry and no run record." (also cites BL-9).

**should_have_asked** NO, and more clearly than OD-16. BL-18 rates itself **LOW** ("it is test-fixture content — no signature, slice boundary or external format turns on it"), the steward proceeded on the default and committed the plan, and BL-18 itself already names the governing rule as settled: "The provenance rule applied is the one OD-16 already set for R1002's fixture: a reconstruction declares itself, and only what was observed claims measured provenance." So the answer existed in the ledger before the item was filed, and the ruling agrees — "OD-16's provenance rule applied one file over". No vision statement and no design requirement bears on the wording of a test docstring; R20 governs only that the suite runs offline against fixtures.

**resolved** DID. Five binding constraints for slice 2's fixture author: the docstring declares the reconstruction and records the measured absence; `MSI MPG B850I Edge TI` lands verbatim as the only measured wording; assertions touch only the canonical and the ITX form; the padding may contain no form the pre-fix matcher resolves to `B850`; and the pre-fix-exclusion demonstration must use its own `tmp_path` table. The last is the ruling's own finding, not the filer's, and it is the one thing here that a builder could not have got from BL-18.

**new_uncertainties** Two, both genuine. (1) The `msi`-vendor-form trap the ruling discovered creates real new plan work — "a test claiming the video was excluded before this plan must arrange that itself" — an obligation on a slice already written. (2) The ruling opens a named future supersession path: "A future agent that does recover the measured title has logged evidence for superseding this decision — file it, never swap it in silently." Neither is an artifact of wording.

**authority** WITHIN. No requirement added, none superseded, no re-cut; it constrains a fixture inside a plan already commissioned by OD-7 and refuses the one scope-expanding option (fetching the title over the network) on stated grounds. Vision handling is the same shape as OD-16 and says so explicitly — "one level down exactly as in OD-16" — with V1 as a thin support and V12 doing the actual work in the sixth field. The charter warns that a fifth field naming only the supporting statement "has not weighed the vision — it has searched it"; here the sixth field carries the weighing, but V1 is reached only by analogy, and the opt-out class the charter provides for plan-filed uncertainties was again available and not used.

**proportion** Decision: R1003's regression title is a self-declared reconstruction in which only BL-9's board name and the measured zero-`B850` property carry provenance, and nothing asserts on the invented wording. Reached in 43 lines (589–631), the longest ruling in the shard, for a LOW-rated fixture question whose governing rule the previous ruling had already set.

**quote** "The reconstruction is faithful in the one dimension the regression turns on." — Rationale.

