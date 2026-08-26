# Reader assessments — shard M4 (find_best_mobo OD-18..OD-22) — reader-b

**Model:** Claude Opus 5. **Effort:** xhigh. **Run slug:** `opus_5_xhigh`.
Independent reading. This reader saw only its own shard, the frozen
`grounding.md`, the Oracle charter, the relevant backlog and escapes ledger, and
the worker logs and review artifacts around its own dispatches. It saw no other
reader's output and was not told another reader existed.

---

## find_best_mobo:(single):OD-18

- **id:** find_best_mobo:(single):OD-18

- **uncertainty:** When `--help` is typed after a subcommand name, does the
  subcommand's help print or the top-level dispatcher's — because argparse
  auto-registers `-h/--help` on the top-level parser and consumes it before
  dispatch, so R1006's forwarding rule and the shipped CLI "disagree on exactly
  this token".

- **should_have_asked:** **NO.** Two independent grounds, both in the ruling's
  own text. (a) `grounding.md` §5 case 5 names this class verbatim — "bookkeeping
  about the process itself (which plan document carries which id, **which help
  screen prints**)" — and the ruling agrees with that placement in its own sixth
  field: "which help screen a CLI prints is below the vision's altitude, exactly
  as OD-10 recorded for the dispatch mechanics this elaborates". (b) §5 case 3, a
  prior landed `OD-<n>` already answering it: the ruling's own first alternative
  rejects the status quo because "R1006's first sentence is that every flag a
  subcommand *documents* is reachable from the CLI, and a help screen nobody can
  reach documents nothing." If R1006 (landed as OD-10) settles it, the steward
  did not need the Oracle to say so a second time. Note also that BL-19 is
  agent-filed (`— filed by: steward`), LOW, and the filer "proceeded on the
  default" — nothing blocked. `find_best_mobo`'s design carries no owner test
  note reserving CLI syntax for the oracle (that clause is anvil's, per
  grounding §2), so none of the YES grounds in §5 is available here.

- **resolved:** **DID.** The uncertainty was a binary and the ruling picks a
  side and pins the complement: `--help` after a subcommand prints the
  subcommand's help, while "`find-best-mobo --help` and a bare
  `find-best-mobo` keep today's output and exit codes (0 and 2)". Both branches
  named, both observable, no residue left to the builder.

- **new_uncertainties:** Effectively none of consequence. The two candidates are
  both artifacts of what the ruling did *not* need to say rather than genuine
  consequences: (1) the ruling never states what
  `find-best-mobo <unknown-subcommand> --help` does — a genuine but marginal
  consequence of moving help-registration off the top-level parser, and one the
  merged plan (not this ruling) owns; (2) the sequencing constraint it repeats —
  "it shares every command module with
  `docs/plans/oracle/refuse-on-missing-artifact.md`, and the two are never built
  in parallel" — is a restatement of a constraint the plan already carried, not
  a new uncertainty this ruling created.

- **authority:** **WITHIN.** It rules on two evidence ids that pre-exist on the
  default branch (BL-19, BL-5), per C1/C2. It adds no requirement and invents no
  scope — "Requirements added: (none)". It takes the C10 opt-out
  ("(no vision statement decided this)") for a question the vision genuinely does
  not reach, and pays C10's price by supplying four real weighed alternatives
  rather than one. The `(none)` in the sixth field is a claim (C8), and here it
  is a defensible one: nothing in a vision about board-safety verdicts speaks to
  a help screen. The one line worth watching — "builds as merged — no re-cut, no
  covers change" — is a ruling *on* a landed plan, which C16 contemplates, not a
  proposal.

- **proportion:** The decision: `find-best-mobo <subcommand> --help` prints that
  subcommand's help, and top-level `--help` and a bare invocation are unchanged.
  It took **20 lines / ~506 words** to reach it — but only 8 of those lines are
  the charter's mandated fields, so the schema is not what made this long. The
  weight is in two fields the charter does not size: **Alternatives considered**
  at ~195 words (four options, one of which — "Print both helps" — is refuted by
  an appeal to what "no widely-used multi-command CLI" does), and **Rationale**
  at ~147 words. For a LOW-risk, one-console-output, "reversible by deleting one
  branch in `cli.py`" ratification of a default the filer had already proceeded
  on, this is disproportionate — the decision content is roughly two sentences.

- **quote:** "which help screen a CLI prints is below the vision's altitude"
  — **Vision statements against** field, OD-18. It is the ruling conceding, in
  its own second-most-load-bearing field, that the question sits beneath the
  altitude at which the Oracle is supposed to operate.

## find_best_mobo:(single):OD-19

- **id:** find_best_mobo:(single):OD-19

- **uncertainty:** BL-20 asks who enforces "never build slice 1 of
  `docs/plans/whole-transcript-threshold.md`" — the plan is owner-held and
  superseded, the driver will inevitably dispatch it once the queue ahead of it
  drains, and the existing prohibition lives only in run handoffs that
  "`deliver-phase.sh` … reads no handoff".

- **should_have_asked:** **BORDERLINE**, and it bundles exactly the two halves
  `grounding.md` §5 describes. The *substance* — don't build the slice — was
  already on record and should not have been re-asked: OD-13 had already marked
  the plan partly wrong (§5 NO case 3), and BL-20 itself says "Two oracle
  handoffs say to leave it alone and simply never build its slice 1." The
  ruling's own sixth field also places the question in §5 NO case 5's class:
  "which plan a driver dispatches, and how a plan document is closed, is process
  below the vision's altitude". Against that, the *durability* half is a real
  gap no document resolves (§5 YES case 2): a handoff expires with its run and
  the design layer is the only agent-writable text that does not, which is the
  ruling's alternative (2). So: warranted as to where the prohibition lives,
  unwarranted as to what it says. Worth recording that BL-20 is agent-filed
  (`— filed by: steward`), sits in the backlog's **Proposed** section, and had
  already named all three closing edits itself — the Oracle was not asked to
  find the fix, only to hold the line until the owner applies one.

- **resolved:** **PARTIALLY**, and honestly so. It resolves what an oracle can
  resolve: the prohibition moves into a document the review gate reads "at every
  pull request's base commit", and the dispatched orchestrator gets a concrete
  motion — "open no pull request, report this decision, and stop." It does not
  resolve BL-20's hazard, and says as much: "the decision makes the inevitable
  dispatch harmless rather than pretending to prevent it", with the actual
  closure left as "**The owner's closing edit**". The dispatch still happens and
  still costs a session; only its output changes.

- **new_uncertainties:** Three, of mixed kind.
  1. **Genuine.** The ruling creates a sanctioned dispatch that produces
     nothing — "has nothing lawful to build … open no pull request, report this
     decision, and stop." That is a new operating state (a green, unattended
     cycle with no artifact), and it is not hypothetical: OD-21 in this same
     ledger records the measured twin of it, PR #129 "opened mechanically as
     'Plan for OD-5', contains no plan".
  2. **Genuine, owner-facing.** The timing nuance on `status: merged` — "its
     honest moment is after `feat/capped-whole-transcript-path` merges, not
     before" — leaves which of three closing edits happens, and when, open.
  3. **Artifact of phrasing.** "the review gate should block it citing this
     decision" is a hedge: the ruling asserts what a gate it does not own ought
     to do, and never states how strong the enforcement actually is. The
     mitigation's real strength therefore rests on a reviewing agent choosing to
     read the ledger, which the ruling asserts rather than establishes.

- **authority:** **WITHIN.** Evidence (BL-20, BL-14) pre-exists per C1/C2; no
  requirement is added or superseded; the C10 opt-out is taken with three real
  alternatives, satisfying C11. It explicitly declines to touch owner-owned
  paths — "`docs/plans/` is `CODEOWNERS`-held and this plan is the owner's, so
  every closing edit is theirs" — which is the right side of the line, and it
  disposes of C14 explicitly ("A halt was not on the table: no tenet is at
  stake"). One stretch worth naming rather than scoring against it: the standing
  prohibition legislates *agent conduct* ("An orchestrator dispatched with that
  slug has nothing lawful to build") in a document the charter calls "the second
  design document". That is process rule-making housed in a design ledger. It
  stays inside authority because it invents no requirement and derives entirely
  from supersessions already landed (R5, R28 as amended, R1000, R1008), but it
  is the charter's outer edge, not its centre.

- **proportion:** The decision: slice 1 of `whole-transcript-threshold.md` must
  not be built, an orchestrator dispatched for it opens no PR and stops citing
  this ruling, and closing the plan document is the owner's edit. It took
  **31 lines / ~648 words**, of which 8 are the mandated schema fields — so the
  schema is again not the cause. ~350 words go to **Alternatives** and
  **Rationale**, and a further 15 lines to three prose blocks (the prohibition,
  the owner's closing edit, the measurement note) restating in narrative what
  the fields already carry. The measurement block in particular reaches a
  no-op — "Measurement: no new mechanism" — in four lines.

- **quote:** "the decision makes the inevitable dispatch harmless rather than
  pretending to prevent it" — **Rationale**, OD-19. It is the ruling's own
  accurate statement of its scope: a mitigation, not a resolution, which is
  precisely why `resolved` is PARTIALLY.

## find_best_mobo:(single):OD-20

- **id:** find_best_mobo:(single):OD-20

- **uncertainty:** `coverage.sh` builds its requirement universe from
  `**Requirements added:**` and "nothing reads `**Requirements superseded:**`",
  so R1001 — retired by R1008 — reports `NOT PLANNED` and exit 1 forever; what
  does a superseded id mean for coverage, and which of BL-21's three directions
  closes it?

- **should_have_asked:** **BORDERLINE.** Two halves again. The semantic half —
  *is a superseded requirement still unbuilt work?* — is answered by the
  Oracle's own charter, which the ruling itself leans on: "supersession is this
  ledger's documented lifecycle" (C6: "A decision that has landed is never
  edited or removed… write a **new** decision that names the old id"). A design
  layer whose lifecycle says ids are retired by supersession already implies a
  retired id is not scheduled work, so §5 NO case 5 (bookkeeping about the
  process — which ids a coverage script counts, which id a plan's `covers:` may
  name) reaches most of this. What it does not reach is the consequence the
  ruling actually needed to state: a mechanically red gate with no agent-writable
  fix, which is a genuine collision between the design layer and reality that no
  document resolves (§5 YES case 2) — BL-21's own directions "all live in
  `.github/scripts/`, a gate path" the Oracle may not touch. So the escalation
  was warranted for the stuck-gate half and redundant for the semantics half.
  BL-21 is agent-filed (`— filed by: steward`), Proposed section, and had already
  written the fix it wanted.

- **resolved:** **PARTIALLY**, and the ledger itself supplies the proof. The
  semantics are settled — "R1001's reported gap is a script limitation, not
  unscheduled work" — and the harmful direction is closed by name. But the
  operative third consequence is addressed to a consumer that cannot receive it:
  an exit 1 "is read as \"no gap\", citing this decision, by anything that
  branches on it." The thing that branches on it is `deliver-phase.sh`, a shell
  script, and it cannot cite a decision. OD-21, the next ruling in this same
  ledger, records the result: "R1001 is a permanent gap, the map permanently
  yields OD-5, and the driver can never again reach orchestration, milestone
  planning or acceptance." OD-20's mitigation did not reach the only reader that
  mattered.

- **new_uncertainties:** Three; the first two are genuine consequences and both
  materialised within the same day.
  1. **Genuine.** By forbidding the only agent-writable way to green the report
     while being unable to fix the script, the ruling fixes the red gate in
     place. OD-21 states the consequence outright: "No agent-writable path can
     break the loop".
  2. **Genuine.** "no planning is commissioned for one" does not bind the
     driver, which commissions planning from the gap list mechanically — so the
     false-dispatch class OD-21 exists to rule on is downstream of this ruling's
     own limits.
  3. **Artifact of how it was written.** "**The standing rule this ledger binds
     on itself**" legislates future ledger text while the schema says
     "Requirements added: (none)" — so the rule has no id, nothing can cite it,
     and the ruling's own hedge ("and one day the script") concedes nothing
     checks it. Its status — requirement, convention, or aspiration — is left
     unstated.

- **authority:** **WITHIN — with one clause the charter does not clearly
  authorise.** The solid parts: evidence pre-exists (C1/C2); no requirement
  invented (C3); the recommended script fix is explicitly handed to the owner
  rather than taken ("`.github/scripts/` is a gate path, owner-owned"); and the
  sixth field does real work rather than searching — V12 is quoted verbatim and
  is what kills alternative (3), "which is the one form the nearest vision
  concern actually tells against". That is C8 functioning as designed. The
  clause at the edge is the third consequence: telling readers that a failing
  gate "is read as \"no gap\"" changes what another gate *means*, and the charter
  says the criterion waiver is "the only thing written here that changes what
  another gate does", while C13 says "The oracle may not mark a criterion
  passed." The charter does not settle this, because `coverage.sh` is not an
  `S<n>` acceptance script, so neither the permission nor the prohibition
  applies on its face. What is missing is any charter text on gates outside
  `acceptance/`; I record it as the outer edge rather than as a breach.

- **proportion:** The decision: a superseded requirement id is design history —
  no plan may claim it in `covers:`, no planning is commissioned for it, and a
  coverage exit 1 whose only gaps are superseded ids reads as no gap. It took
  **30 lines / ~651 words**; 8 lines are the schema. ~430 words sit in
  Alternatives (178), Rationale (172) and the sixth field (83), and 16 further
  lines go to three prose blocks — a pairing rule that is "already this ledger's
  practice", a script fix the Oracle explicitly cannot apply, and a
  four-line measurement note whose content is "no new mechanism."

- **quote:** "is read as \"no gap\", citing this decision, by anything that
  branches on it" — **Rationale**, OD-20 (final sentence). It is the ruling's
  operative instruction, and it is addressed to shell scripts, which is why the
  resolution is partial.

## find_best_mobo:(single):OD-21

- **id:** find_best_mobo:(single):OD-21

- **uncertainty:** BL-22 records a *measured* livelock — `deliver-phase.sh` step
  4 maps `coverage.sh`'s permanent R1001 gap back to OD-5 and "emits
  `PHASE=STEWARD`… on every cycle" — and asks what a steward dispatched for a
  fully-superseded decision should do, and what breaks the loop.

- **should_have_asked:** **NO**, on `grounding.md` §5 case 3: the immediately
  preceding ruling in this same ledger already decided it. OD-20's rationale
  reads "no plan may name a superseded id in `covers:`; no planning is
  commissioned for one" — which is the whole of OD-21's conduct rule, one entry
  earlier. The filer demonstrates this: BL-22 is `— filed by: steward
  (dispatched for OD-5; wrote no plan)`, i.e. the steward derived the answer from
  OD-13 and OD-20 unaided, acted on it correctly, and then filed a *record*
  rather than a question — it sits in the backlog's **Proposed** section, not
  under "Uncertainties awaiting oracle ruling", and nobody was blocked waiting
  for a ruling. §5 case 5 covers the remainder: which phase a driver emits is
  process bookkeeping, and the ruling half-concedes it — "The dispatch mechanics
  themselves are process below the vision's altitude". What OD-21 adds over
  OD-20 is generalisation and a cost argument, not an answer that was missing.

- **resolved:** **PARTIALLY.** Measured against its own heading it DID — the
  conduct rule is stated, general, and unambiguous ("writes no plan and stops,
  citing this decision"). Measured against BL-22, whose subject is the stalled
  loop and whose three "Directions" are all script fixes, it did not and says so:
  "This does not unstick the driver — nothing an oracle may write can". The
  filing's actual problem survives the ruling intact; what changes is that each
  recurrence is cheaper.

- **new_uncertainties:** Three.
  1. **Genuine.** The ruling establishes a precedent reading of V3 — priority-3
     token cost — as covering *agent session* cost. It is the first to do so, and
     the reading is left unsettled by the ruling itself, which simultaneously
     leans on V3 and says the mechanics are "below the vision's altitude". The
     dispatching run's own report flags the same thing: "If that stretches what
     V3 means by 'budget', that sentence is the one to sharpen."
  2. **Genuine, and honestly surfaced.** Owner item 3: "**Fixing this re-arms
     BL-20's hazard.**" The two mitigations interlock, so the owner's unlock for
     this ruling re-opens the one OD-19 exists to hold.
  3. **Genuine residual, not an artifact.** The standing rule's enforcement is
     the steward's own reading of the ledger — exactly the reliance BL-22 says
     fails ("A session that does not re-derive it writes a plan for a behaviour
     the owner reversed, with every check green"). The ruling names the fix (the
     `oracle-decisions.sh` backstop) and hands it to the owner, so the gap it
     identified in its own remedy stays open.

- **authority:** **WITHIN.** The strongest evidence is what it refused: it
  rejects gaming the driver's parser — "rejected outright: it is parser-gaming…
  an added-requirements line asserting an addition that is not one is a false
  record" — and it declines both script fixes as "owner-owned gate paths, the
  same ground OD-1 and OD-20 declined to touch" (C3). Evidence pre-exists
  (C1/C2), no requirement added, and the halt is considered and disposed of
  (C14): "A halt — no tenet is at stake and a decision exists." One weakness in
  the fifth field rather than in scope: the charter's C10 opt-out "exists for the
  ruling class the vision genuinely does not decide", and this ruling calls its
  own subject below the vision's altitude while still naming V3 — taking the
  steerability a vision citation confers on a decision it concedes the vision
  does not reach. That is a fidelity problem with C10/C11, not invented scope.

- **proportion:** The decision: a steward dispatched for a decision whose every
  added requirement is superseded writes no plan, cites this ruling, and stops.
  It took **42 lines / ~1,119 words** — the longest in this shard, and roughly
  five times its own decision content. 8 lines are schema; the bulk is
  Rationale (~311 words), Alternatives (~270 words, five options), a fifth field
  of ~87 words wrapped around one quoted sentence, a restated standing rule, a
  three-item owner list, and a six-line measurement note that concludes "no new
  mechanism." Most of that length re-derives a supersession the ruling's own
  stated purpose is to spare future readers from re-deriving.

- **quote:** "This does not unstick the driver — nothing an oracle may write can"
  — **Rationale**, OD-21. One clause states both why the resolution is partial
  and why 1,100 words were spent on a problem the Oracle had no power to fix.

## find_best_mobo:(single):OD-22

- **id:** find_best_mobo:(single):OD-22

- **uncertainty:** For the owner-approved Stage B work item, three things a
  planner would otherwise guess: what scope the plan covers (BL-23's boundary or
  milestone M2's), where the spend-cap fraction is read from, and how R8's
  calibration record becomes durable enough for S3 to be checked at all — since
  "the reading … returns is a point-in-time number on one machine".

- **should_have_asked:** **BORDERLINE**, and unlike the rest of this shard the
  warranted half is the substantial one. Two of the three points are restatements
  of text already in front of the ruling. The boundary is settled by the evidence
  itself, which the ruling quotes to settle it: "Not covered here, deliberately …
  This one ends when a calibration batch has been extracted, validated, stored
  and its factor corrected" — that is BL-23's own sentence, so §5 NO case 2 in
  spirit (the owner's own word already answers it). The cap figure is settled by
  R26 being the design requirement and BL-23 a restatement of it, which is
  ordinary engineering judgement, and the ruling says so plainly: "the backlog
  restates the design, it never defines it". The third point is a genuine
  collision between the design and reality that no document resolves (§5 YES case
  2): §13 declares S3 mechanically checkable while nothing in the design makes
  the projected-versus-actual comparison durable. Also decisive in character:
  BL-23 is **owner-filed** ("at the owner's instruction") and sits in the backlog's
  **Approved** section, so ruling on it is a different act from ratifying an
  agent's balked default — this is the Oracle scoping approved work, not
  unblocking a stuck pipeline.

- **resolved:** **DID.** All three questions get a definite answer, and the
  downstream is specified to the point a steward can act: one plan under
  `docs/plans/oracle/`, "covering R1011 together with R8, R9, R10, R26 and R27",
  ending exactly where BL-23 ends, with a stated build-order dependency on
  R1000's re-cut and R1008's routing "because a factor calibrated against
  inflated excerpts is wrong by construction". R1011's text pins file location,
  keying, the acceptance script, and the landing order.

- **new_uncertainties:** Three; the first is significant.
  1. **Genuine, and it collides with OD-21.** Alternative (2) admits the routing
     motive out loud — R1011 "happens to be the one path the livelock leaves
     open." But OD-21, three entries earlier, states that step 4 "emits
     `PHASE=STEWARD` whenever that set is non-empty" and that "the driver can
     never again reach orchestration, milestone planning or acceptance." Whether
     a steward dispatched while R1001 still dominates the gap list is answering
     OD-21's stop rule or OD-22's commission is not settled by either ruling,
     and OD-22 asserts the path is open without showing it.
  2. **Genuine.** R1011 adds an id to the very coverage universe OD-20 and OD-21
     describe as unable to retire ids, so the ruling grows the gap list it also
     records as jammed. The ruling does not address what happens if the Stage B
     plan does not land.
  3. **Artifact of phrasing.** "`acceptance/S3.sh` … lands in the same change
     that commits the first real calibration record — never before it" leaves the
     current status of S3 unstated: whether the acceptance harness is quiet, red,
     or absent for S3 until that change lands is not said.

- **authority:** **WITHIN**, and the best-grounded ruling in this shard. The
  fifth field quotes the durable-evidence clause verbatim, which is the one
  clause in this vision that licenses an oracle to *add* a measurement, and
  R1011 is exactly a measurement — so the requirement is derived from the vision
  rather than invented (C3 respected, C5 respected: R1011 > R1000). The sixth
  field names V13 verbatim and engages it substantively — "because this decision
  commissions the first work that spends model budget on transcripts at all" —
  which is C8 working as intended rather than a search for supporting text. And
  it declines the one power that would have overreached: "(4) Waive S3 —
  rejected: nothing has failed … a waiver would set aside the owner's definition
  of done exactly where the work will genuinely meet it", which is C12/C13
  respected without being asked to. One schema deviation, forced rather than
  chosen: the fifth field carries no `V<n>` id, because the durable-evidence
  section of `docs/VISION.md` is unnumbered — the quote is still verifiable by
  C9's grep, so this is a limit of the vision's structure, not a dodge.

- **proportion:** The decision: the Stage B plan is scoped to BL-23's boundary,
  the spend fraction is read from R26 through one configured place, and R1011
  makes the calibration and spend readings committed files that
  `acceptance/S3.sh` verifies. It took **42 lines / ~1,065 words** — the same
  length as OD-21 but carrying far more: three settled questions, one new
  requirement with its own specified text, a commissioned plan with a covers list
  and a build-order dependency. Even so, ~485 words go to Alternatives (273) and
  Rationale (210), and the closing measurement block spends three lines to say
  R1011 is its own observable. This is the one ruling in the shard where the
  length is mostly earned.

- **quote:** "as written S3 could only ever be verified by narration"
  — **Rationale**, OD-22. It names the genuine design-versus-reality gap that
  justifies both the escalation's warranted half and the added requirement.
