# Reader assessment — shard m2 (mobo OD-9..OD-16), reader A
Produced by: Claude Fable 5 at xhigh effort.

Corpus: `QUAL/corpus/mobo-DESIGN.oracle.md` lines 394–588. Judged against
`QUAL/grounding.md` (mobo = PART 2). Line references are to the oracle corpus
file unless noted. Dispatch log for OD-9..OD-12:
`postmortem/imported/docs/runs/manual-20260819/worker-logs/oracle-20260818225129.log`
("the 0818 oracle log" below).

### ASSESSMENT mobo:main:OD-9
- **id:** mobo:main:OD-9
- **uncertainty:** BL-7 — "`corpus-and-checkpoint` slice 5 — a missing index makes the projection understate itself silently."
- **should_have_asked:** BORDERLINE. The substance was reachable by ordinary
  engineering judgement, and the filer reached it: BL-7 itself proposes "A cost
  projection the owner spends against should probably refuse rather than
  under-report" (mobo-BACKLOG.md lines 117–122). M-R7 ("Before any model call,
  print a cost projection …; STOP; continuing requires an explicit separate
  command") makes the projection load-bearing, from which refusal on a missing
  input follows. What keeps this off a flat NO: the built behaviour was a
  plan-gap guess ("Neither plan nor contract said what to do"), the repo's
  plan-fidelity rule forbids a builder changing shipped behaviour without a
  ruling, and there was a real alternative set (forgiving zero / warn-and-print
  / refuse) on the one number the checkpoint exists to make trustworthy.
- **resolved:** DID. R1005 (lines 406–409) is directly actionable: refuse to
  run, name the absent artifact and the stage that produces it; "A present-but-
  empty artifact is a real value … absence is an error"; observable in exit and
  message, pinned by tests. Nothing is restated.
- **new_uncertainties:** None filed — no BL item cites OD-9. One latent seam:
  R1005 generalizes from BL-7's single case (`estimate` with a missing index)
  to "A pipeline stage whose upstream artifact is missing refuses to run",
  which could raise what counts as an upstream artifact per stage; nothing
  downstream surfaced it. That widening is a writing choice (evidence covered
  one stage), not a consequence of the refusal decision itself.
- **authority:** WITHIN, with a self-admitted stretch. The quoted anchor is V3
  ("Cost is about not being *stupid* …"), and the 0818 oracle log (line 34)
  concedes it: "OD-4 and OD-9 both stretched V3's 'not being stupid' sentence",
  recommending the owner add a checkpoint-integrity sentence. The decision
  itself sits squarely on R7's purpose and spends nothing; the against-field
  "(none — … refusing to print a wrong number stops no work and spends
  nothing)" honestly pre-answers the tenets' halting concern. The all-stages
  generalization is mild scope beyond the cited evidence, unopposed by any
  vision statement.
- **proportion:** `estimate` (and any stage whose upstream artifact is missing)
  refuses to run, naming the absent artifact, instead of printing a projection
  built on silent zeros — reached in 16 lines (394–409).
- **quote:** "absence and emptiness are different facts and must read
  differently" — Rationale, line 403.

### ASSESSMENT mobo:main:OD-10
- **id:** mobo:main:OD-10
- **uncertainty:** BL-5 — "`corpus-and-checkpoint` slice 3 — the slice's stated deliverable cannot be reached from the command line, and the plan contradicts itself."
- **should_have_asked:** BORDERLINE. The winning fix was named in the filing
  itself — BL-5: "one small change to `cli.py` (pass unrecognised arguments
  through to the subcommand)" — and is ordinary argparse practice, which argues
  NO. But the fix overrides slice 1's recorded design decision ("the dispatcher
  holds no subcommand table so no two slices edit it"), and BL-5 explicitly
  says that is "a design decision about the dispatcher and therefore the
  owner's" — outside any blind builder's authority, so routing it to a ruling
  was structurally necessary, and there was a real binary (central table vs
  forwarding) to weigh. No design or vision statement decides CLI dispatch;
  the ruling's opt-out ("CLI mechanics are below the vision's altitude", line
  418) is accurate against grounding.
- **resolved:** DID. R1006 (lines 422–427) is concrete: dispatcher forwards
  unrecognised arguments, each subcommand owns its parsing and errors, the
  named deliverable (`aliases --check`) works, the `run-scripts` workaround
  reverts, and no future flagged subcommand needs a dispatcher edit.
- **new_uncertainties:** BL-19 (filed by the OD-10 steward, LOW, proceeded on
  default): whose `--help` prints after a subcommand name — "the rule and the
  shipped behaviour disagree on exactly this argument." A genuine consequence
  of the forwarding mechanism, but sharpened into a contradiction by the
  ruling's wording: R1006 promises every flag a subcommand *documents* is
  reachable and that the dispatcher forwards what it "does not recognise",
  without noticing `-h/--help` is the one token argparse makes the top level
  recognise. Partly an artifact of how it was written.
- **authority:** WITHIN. Opt-out class used honestly; alternatives are real
  (central table rejected for recreating the shared edit point; workaround
  rejected for recurring); the ruling deliberately preserves the purpose of
  the design decision it modifies ("the no-table property is preserved").
- **proportion:** The top-level dispatcher forwards arguments it does not
  recognise to the invoked subcommand, making every documented flag reachable
  without a central table — reached in 17 lines (411–427).
- **quote:** "keeps the design decision that caused it … while removing what it
  accidentally forbade" — Rationale, line 420.

### ASSESSMENT mobo:main:OD-11
- **id:** mobo:main:OD-11
- **uncertainty:** BL-4 — "the alias table is filed under a gitignored path"; BL-6 — "the plan does not say where the alias table is loaded from."
- **should_have_asked:** NO. Both answers were in the filings and in ordinary
  judgement. BL-4: "The alias table is hand-authored input, not cached corpus
  … it belongs outside `data/`" — the category error follows directly from
  M-R21's stated meaning of `data/` (corpus never enters git). BL-6 is a
  one-line plan clarification both blind authors had already converged on
  ("Both blind authors independently chose `config.data_dir / "aliases.toml"`
  and so agreed"). The escalation existed because plan-fidelity forbade the
  builders fixing it in place, not because the question was open.
- **resolved:** DID. R1007 (lines 440–445) settles both items in one motion:
  tracked home at a configured path (default repo root), `git add -f` retired,
  loaders read the path from config, migration in one change, observable by
  `aliases --check` from a clean checkout.
- **new_uncertainties:** None filed citing OD-11. Steward logs record a
  managed coordination hazard, not an uncertainty: moving the table moves the
  `SHIPPED_TABLE` constant the `caption-split-aliases` fixture uses, so
  whichever plan lands second rebases (manual-20260819 steward-od-6.log,
  lines 401, 431) — a genuine consequence of the decision, correctly handled
  as sequencing.
- **authority:** WITHIN. Opt-out class ("where a file lives is below the
  vision's altitude") is accurate; alternatives real (force-add contradicts
  the directory's stated meaning; `src/` rejected because the table is
  owner-editable input, not code); nothing decided beyond what the two
  filings raised.
- **proportion:** The alias table becomes a git-tracked hand-authored input at
  a configured path, default repository root, retiring the `git add -f`
  exception — reached in 17 lines (429–445).
- **quote:** "One requirement fixes both: a tracked home, and one authoritative
  way to find it." — Rationale, line 438.

### ASSESSMENT mobo:main:OD-12
- **id:** mobo:main:OD-12
- **uncertainty:** BL-3 — "the plan does not say which module a type lives in."
- **should_have_asked:** NO. The answer is the filing's own last clause ("so
  the plan should state it"), the built tree had already corrected the one
  wrong placement (`FetchFailure` moved to `ledger.py`), and no design or
  vision statement bears on plan hygiene — the ruling's opt-out ("plan hygiene
  is process, below the vision's altitude", line 454) is accurate. Nothing
  here needed design authority; the ruling ratifies and schedules.
- **resolved:** DID. No requirement added; the ruling directs the next
  revision of `corpus-and-checkpoint` (and "every future plan's Signatures
  block") to state each shared type's module, ratifies `FetchFailure` in
  `ledger.py`, and retires the re-export shim. Downstream agents acted on it
  without waiting for the owner-gated revision: the second OD-6 steward folded
  "OD-12 compliance — the Signatures blocks now name the module of every
  shared type" into its plan (manual-20260819 steward-od-6.log, line 416), and
  the re-cut plan states modules "per OD-12" (same log, line 241).
- **new_uncertainties:** None. The careful non-ruling on BL-2 ("outside this
  run's scope … can ride in the same revision when it is ruled", line 463)
  avoids inviting one.
- **authority:** WITHIN, at the jurisdiction's edge. "Every future plan's
  Signatures block" legislates a standing authoring convention from one
  incident — process territory the gated documents normally own, and OD-1/OD-2
  declined exactly such commissions because their vehicles were gate paths.
  Here the vehicle (plan prose convention, carried in ledger prose) is
  ungated, the evidence (two blind authors diverging at real cost) supports
  it, and no vision statement tells against it.
- **proportion:** Plans' Signatures blocks must name the module of every
  shared type and exception, ratifying `FetchFailure`'s home in `ledger.py`,
  with no requirement added — reached in 17 lines (447–463).
- **quote:** "Two blind authors can agree on behaviour while disagreeing on
  placement" — Rationale, line 456.

### ASSESSMENT mobo:main:OD-13
- **id:** mobo:main:OD-13
- **uncertainty:** BL-14 — "Does the merged plan `capped-whole-transcript-path` still stand now that the owner's 2026-08-19 ruling … overrules OD-5's cap and amends R5/R28 …?" (BL-13 also cited).
- **should_have_asked:** YES. The core answer was already in the design doc —
  grounding M-R28: the whole-transcript path is "NOT capped — supersedes R1001
  (DESIGN.oracle.md OD-5) by owner's 2026-08-19 ruling" — but the escalation
  was still warranted, because only this ledger can retire R1001 (nothing else
  writes there; the design saying so leaves `coverage.sh` unioning a
  contradicted requirement), and BL-14's real question — whether a merged plan
  implementing the reversed behaviour still stands — is answered nowhere in
  the design. The owner filed the item themselves and marked it HIGH; without
  the ruling the driver builds `EXCERPTS_OVER_CAP` unattended with every check
  green.
- **resolved:** DID. R1001 superseded; R1008 added, deliberately preserving
  the routing observability R1001's second sentence carried ("the
  observability is kept, the cap and the excerpt-fallback above it are not",
  lines 482–483); the wrong plan's specific dead parts named per slice (lines
  485–491); sequencing preserved (R1000's re-cut still lands first). The
  steward re-cut and merged the plan (BL-22: "already re-cut to OD-13 and
  merged"). The oracle log (oracle-20260820085541.log, line 12) confirms the
  supersede-with-nothing rejection was a deliberate judgement, and the
  reviewer verified it "closes that gap rather than inventing new scope"
  (reply.txt, line 12).
- **new_uncertainties:** Three, the most of any ruling in this shard, all
  filed by downstream stewards: BL-20 (the driver will eventually commission
  the owner-owned superseded slice — a genuine consequence of the ruling
  correctly refusing to touch a CODEOWNERS plan, leaving "never build it"
  nobody's job to enforce); BL-21 (a superseded id is uncoverable —
  `coverage.sh` never reads "Requirements superseded", so R1001 reads NOT
  PLANNED forever); BL-22 (measured: the driver livelocked dispatching a
  steward for OD-5 every cycle). All three are genuine consequences of
  performing the repo's first supersession through toolchain holes, not
  artifacts of the ruling's wording — though BL-21/22 were partly foreseeable
  from a fact the ruling itself argued from ("`coverage.sh` unions them", line
  473): it cited the union to justify recording the supersession without
  noticing the same script cannot see supersessions. The fixes live in
  owner-gated gate paths either way.
- **authority:** WITHIN. It executes recorded owner decisions (BL-14 filed by
  owner; R5/R28 amended by owner; blanket approval of BL-1..13), quotes V4
  exactly per grounding, and gives V10 — the statement OD-5 capped with — a
  substantive against-field answer (density is now measured, so "removing the
  cap spends nothing on no-signal material"). R1008 is grounded in M-DE:
  dropping R1001 silently would land an unobservable behaviour change.
- **proportion:** R1001's cap on the whole-transcript path is retired per the
  owner's amended R28, with R1008 preserving per-path checkpoint observability
  and the merged capped plan marked partly wrong — reached in 29 lines
  (465–493), proportionate to the shard's only supersession of a landed
  requirement.
- **quote:** "OD-5's two grounds are both gone." — Rationale, line 474.

### ASSESSMENT mobo:main:OD-14
- **id:** mobo:main:OD-14
- **uncertainty:** BL-15 — "The zero-duration warning cries wolf on every real run" (ESC-21 cited as supporting evidence).
- **should_have_asked:** NO. The filing contained the answer whole: the ruling
  adopts "BL-15's directions 1 and 3 together" (line 503) — "Judge on
  evidence, not on count … Warn on the second only" and "Keep the loud banner
  for the real case and make the ordinary case a count" — and R1009's test
  pair is BL-15's own closing paragraph ("a dateless, durationless listing
  entry does NOT trip the warning … a dated one with no duration still does")
  restated as requirement text. Ordinary engineering judgement covers a
  warning whose premise was measured false on the first real run. The one
  real judgement added — refusing direction 2 (a listing Shorts marker) as
  the requirement while leaving it to the plan — is modest.
- **resolved:** DID. R1009 (lines 507–515) pins exact, testable behaviour for
  both shapes plus the distinguishing test pair; the reviewer confirmed it
  "pins concrete, testable behavior … rather than leaving mechanism vague"
  (docs-oracle-20260820085541 reply.txt, line 13).
- **new_uncertainties:** None filed citing OD-14. Whether the flat listing
  carries a Shorts marker is explicitly delegated to the plan ("a mechanism
  question for the plan", line 503) — a contained delegation, not an invited
  uncertainty.
- **authority:** WITHIN, on a half-covering anchor the oracle itself flagged:
  V1 genuinely supports the silent-drop half ("a genuine board video
  misclassified as a Short leaves the corpus before anything downstream can
  see it", line 504), but the demote-the-noise half has no vision sentence,
  and the worker log says so — "BL-15 had no natural statement to lean on. I
  used V1 … honest but stretched — the vision says nothing about operational
  signal quality" (oracle-20260820085541.log, line 28), recommending the owner
  add one. The V12 against-field engagement is substantive (quieter pipeline
  vs. restored alarm meaning), and scope tracks BL-15 exactly.
- **proportion:** The loud warning fires only for a dated-but-durationless
  entry — the real silent-drop shape — while the dateless-durationless Shorts
  shape becomes a one-line expected count — reached in 25 lines (495–519).
- **quote:** "The check that exists to catch a silent drop currently
  guarantees one goes unnoticed" — Rationale, line 504.

### ASSESSMENT mobo:main:OD-15
- **id:** mobo:main:OD-15
- **uncertainty:** BL-16 — "Does R1002 (OD-6) have to recover an alias split across a cue boundary … or only a split inside one cue's text?"
- **should_have_asked:** YES — the shard's paradigm warranted escalation.
  OD-6/R1002 "never says what text the rule is applied over"; no design or
  vision statement decides the binary (the ruling says so in terms, line 527);
  the measured evidence (BL-8's three failures, all within-cue) does not
  settle it; and the two answers produce structurally different plans plus an
  unforced timestamp semantics that R5's excerpt windows and R14/V11's
  timestamped links are built on — expensive to reverse. The warrant was
  independently established three times: PR #85 was blocked for self-ruling
  exactly this question, two manual-20260819 steward reports flagged it as "a
  second decision — not a steward's to take" / "deserves a `BL-<n>`", and the
  0820 steward stopped its dispatch to file BL-16 as HIGH (steward-od-6.log,
  20260820T085531Z, lines 19–21).
- **resolved:** DID. R1010 (lines 532–542) fixes the rule (within one cue,
  never synthesized across a boundary), moots BL-16's second question
  (`start_seconds` is always the containing cue's start), mandates the
  cross-cue counter with the distinguishing test pair, and answers the
  fourth-slice question (steward's sizing call). The re-dispatched steward
  planned directly from it — `covers: [R1002, R1010]`, the HIGH question
  "recorded in the plan as ruled by OD-15/R1010, not re-argued"
  (20260820T102917Z steward-od-6.log, lines 12, 18).
- **new_uncertainties:** None filed. The ruling deliberately converts its own
  residual risk into a future evidence channel instead of an uncertainty: the
  counter makes "the residue is small" a per-run measurement, "so if V1 is in
  fact being shortchanged, the evidence to say so arrives by design instead of
  never" (line 528) — a genuine consequence, intended. Two mechanism choices
  are handed to the plan (what text the counter joins; where the count is
  carried), which the steward recorded as derivations, not uncertainties.
- **authority:** WITHIN, and the shard's cleanest use of the vision machinery:
  the relied-on field quotes the durable-evidence sentence for the counter
  half and openly states "The within-cue/cross-cue binary itself is a
  mechanism question no vision statement decides" with the weighing carried in
  Alternatives (line 527) — the honest split rather than a searched
  justification. The V1 against-field draws a real distinction (per-board
  blindness vs. per-occurrence fraction). Reviewer verified both quotes
  verbatim and called the sixth field "substantive (not searched-for)"
  (docs-oracle-20260820090923 reply.txt, line 11).
- **proportion:** R1002's token-join rule applies only within one cue's
  normalized text, and a match existing only across adjacent cues is counted
  per run but never emitted — reached in 27 lines (521–547), most of it one
  dense four-option Alternatives paragraph that is genuinely load-bearing for
  a HIGH binary fixing timestamp semantics.
- **quote:** "plausible and measured are different states of evidence" —
  Rationale, line 530.

### ASSESSMENT mobo:main:OD-16
- **id:** mobo:main:OD-16
- **uncertainty:** BL-17 — "What are BL-8's 52 measured caption variants?"
- **should_have_asked:** BORDERLINE. The fixture-content half was reachable —
  BL-17's LOW default (labelled reconstruction, named failures verbatim,
  reject set, declared provenance) is what the ruling ratifies, the steward
  had already proceeded on it so no work waited, and AGENTS.md's honesty rule
  plus V12 ("silence must read as silence") point there by ordinary
  judgement. But a residue genuinely needed the ledger: R1002's own sentence
  — "BL-8's measured 52-variant set lands as a fixture" — demands a lost
  artifact and cannot be satisfied as written, and no plan may quietly
  redefine a landed requirement's words; ruling what discharges that sentence
  was the oracle's alone. Worth noting the risk class drifted en route: the
  manual-20260819 stewards rated this same question HIGH ("it is the fixture
  the blind test author writes assertions from"), the final steward filed it
  LOW.
- **resolved:** DID. Five concrete bullets (lines 560–580) discharge R1002's
  sentence — declared reconstruction, the three named failures verbatim with
  `steel-legend` labelled parenthetical, the demonstrated-or-labelled rule for
  failing-today marks, the required `never_match` set, and a size floor with
  "The number 52 carries no evidentiary weight anywhere in the suite." Both of
  BL-17's "facts worth a ruling" are dissolved on a careful re-read of BL-8
  (49+3=52 is consistent; the draft's five failures are the reconstruction's
  property, not the original's). Terminal: the plan builds as merged, no
  re-cut, no new requirement.
- **new_uncertainties:** None filed citing OD-16, and its provenance rule was
  immediately reused as precedent (BL-18 applies "the provenance rule OD-16
  already set"; OD-17 applies it "one level down exactly as in OD-16"). One
  latent item, flagged by the reviewer and left unfiled: with "Requirements
  superseded: (none)", OD-16 "materially reinterprets R1002's closing clause …
  from a claim of measured provenance to a labelled reconstruction"
  (docs-oracle-20260820104007 reply.txt, line 11) — R1002's text now means
  something its words do not say, discoverable only by reading OD-16. That is
  an artifact of the ruling's bookkeeping choice, not of the decision's
  substance.
- **authority:** WITHIN, with that flagged edge. The decision rests on V1 plus
  a genuine V12 against-field (a fixture claiming measured provenance would be
  "reconstruction wearing measured provenance" — the ruling forbids exactly
  that presentation), and the reviewer found it "directly upholds AGENTS.md's
  honesty rule." The gloss-without-supersession of R1002's sentence is the one
  arguable overreach; the reviewer judged it "a defensible call … but worth
  the owner's eyes rather than something to block on", and the matching
  behaviour R1002 fixes is untouched.
- **proportion:** R1002's variant fixture lands as a self-declared
  reconstruction — named failures verbatim, failing-today marks demonstrated
  or labelled unverified, reject set and size floor required, the number 52
  carrying no evidentiary weight — reached in 39 lines (549–587), the shard's
  longest ruling for its smallest object (a LOW test-fixture question),
  partly redeemed by the provenance rule becoming immediate precedent for
  OD-17 and BL-18.
- **quote:** "reconstruction wearing measured provenance" — Vision statements
  against, line 556.
