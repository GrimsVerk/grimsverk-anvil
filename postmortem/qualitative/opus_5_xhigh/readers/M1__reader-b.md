# Reader assessments — shard M1 (find_best_mobo OD-1..OD-6) — reader-b

**Model:** Claude Opus 5. **Effort:** xhigh. **Run slug:** `opus_5_xhigh`.
Independent reading. This reader saw only its own shard, the frozen
`grounding.md`, the Oracle charter, the relevant backlog and escapes ledger, and
the worker logs and review artifacts around its own dispatches. It saw no other
reader's output and was not told another reader existed.

---

## find_best_mobo:(single):OD-1

- **id** — `find_best_mobo:(single):OD-1`

- **uncertainty** — Whether this repository should build anything to stop
  `template-sync` failing on every conflicted `copier update` (ESC-17), given
  the three fix directions BL-12 lists.

- **should_have_asked** — **BORDERLINE**, and closer to NO on substance. The
  answer was already written in the evidence the ruling cites: BL-12's own
  closing sentence says "Both the check and the workflow it guards are
  owner-owned gate paths, so the ruling is the owner's". That is grounding §5's
  fourth and fifth NO-classes at once — a question whose answer the filing item
  itself states, and one about gate-path ownership rather than about the
  product. The ruling agrees, in its own words: the evidence "is about the
  template's own gate". What keeps this from a flat NO is that the oracle did
  not choose to take it up. `docs/escapes.md`'s own preamble records that
  `deliver-phase.sh` "hands the oracle every id in this file that no decision
  has cited", so ESC-17 arrives at the oracle mechanically every cycle, and the
  ruling's third rejected alternative — "Say nothing — rejected: undecided
  evidence is re-handed to the oracle every run" — is a real mechanism, not a
  rationalisation. The escalation was the driver's, and the ruling is the only
  writable place to stop it.

- **resolved** — **DID**. It reaches an operative instruction, not a restatement:
  nothing is commissioned, BL-12 stays standing intent, ESC-17's record stands,
  and the closing prose tells the orchestrator explicitly not to plan from it.
  A downstream agent reading this knows exactly what to do (nothing) and where
  the fix lives (upstream).

- **new_uncertainties** — Two, one genuine and one an artifact.
  *Genuine consequence:* citing ESC-17 makes the driver stop re-handing it while
  the underlying breakage is untouched — every future conflicted template update
  still costs an owner bypass, and the evidence that would have kept resurfacing
  no longer does. The ruling half-acknowledges this ("the incident record
  (ESC-17) stands") but does not say what re-raises it if the owner never acts.
  *Artifact of the writing:* the closing prose names `docs/template-bugs.md` as
  "this run's collection point", a document that appears nowhere in the grounding
  and is not part of the decision's eight fields — so who writes it, and whether
  it is a gate path like the rest of the fix surface, is left dangling by a
  sentence rather than by the decision.

- **authority** — **WITHIN**. This is the charter's C3 working as designed: the
  oracle declines to invent a design change and routes every candidate fix to
  the owner or upstream. The C10 opt-out (`no vision statement decided this`) is
  the accurate class here — the vision governs the product, and this is the
  template's gate — and C11's obligation is met, since the field it moves weight
  onto carries three real alternatives with reasons, not a formality. The sixth
  field's `(none)` is accompanied by the claim that justifies it, per C8.

- **proportion** — The decision: *nothing is built here; the template-sync
  conflict fix belongs upstream or to the owner, and BL-12 stays as standing
  intent.* Reached in 16 source lines, 8 of which are the charter-mandated
  schema fields. The decision content is three lines — the Alternatives field,
  the Rationale field, and the four-line closing note. This is one of the
  shortest possible shapes for a "decide nothing" ruling, and the schema, not
  the reasoning, is most of its length.

- **quote** — "no design change to make and no work an agent here may lawfully
  do" (Rationale field).

## find_best_mobo:(single):OD-2

- **id** — `find_best_mobo:(single):OD-2`

- **uncertainty** — Whether the three process escapes — a rewrite of an
  append-only ledger (ESC-18), an objection argued in a pull request body
  instead of raised first (ESC-19), and four pull requests left open in a
  dependent chain (ESC-20) — require any design change or any work an agent
  here may do.

- **should_have_asked** — **NO**. By the charter's own C1, "a decision resolves
  a **recorded contradiction** between the design and reality", and this ruling
  finds none: its closing clause is "nothing in the product design was wrong."
  The sixth field says the same out loud — "all three escapes concern agent
  process, not the product the vision describes". That is grounding §5's fifth
  NO-class: bookkeeping about the process itself. Everything the ruling actually
  does is verification any competent agent could do by reading the tree —
  confirming `escapes-append-only.sh` exists, that `AGENTS.md` now allows one
  pipeline pull request in flight, that `deliver-phase.sh` returns WAIT. No
  tiebreaker was needed and none was used. The mitigating fact, as with OD-1, is
  that the oracle did not choose this: `docs/escapes.md`'s preamble records that
  the driver "hands the oracle every id in this file that no decision has
  cited", so ESC-18/19/20 arrived automatically and C15 forbids parking them.
  The escalation is the pipeline's, not the ruling's.

- **resolved** — **DID**, for the question as posed. Nothing is commissioned,
  each escape is matched to a landed guard or to an owner-owned gate path, and
  the third rejected alternative rules out a halt with a reason ("no tenet is at
  stake"). A downstream agent has an unambiguous instruction. What it does *not*
  resolve — and does not claim to — is the state of the ledger it just ruled on;
  see below.

- **new_uncertainties** — Three; the first two are genuine consequences, the
  third is an artifact.
  *Genuine:* ESC-18's and ESC-19's own Check-added cells still read "unverified
  — pending" in `docs/escapes.md`, while OD-2 now asserts their recurrence is
  guarded. `docs/escapes.md` is append-only, so only a correction row could
  reconcile them — and unlike OD-3, which names its bookkeeping debt explicitly
  ("completing correction rows … on a chore branch"), OD-2 names none. The tree
  is now left holding two documents that disagree, with nobody assigned to close
  the gap.
  *Genuine:* ESC-19 is discharged partly on the strength of "the behavioural
  rule is recorded", in a ledger whose adjacent entry ESC-18 says precisely that
  recording did not work — "reciting a rule is not the same as having a
  mechanism". The ruling names one real mechanism beside it (the plan-rework
  queue), but does not engage the objection its own evidence raises, so whether
  ESC-19 is mechanically closed or only behaviourally closed is left open.
  *Artifact:* the Rationale asserts a run of facts about scripts —
  `escapes-append-only.sh`, `backlog-append-only.sh`, `pr-queue.sh`'s
  deliberately-non-failing note — that no field of the schema exposes to
  checking. The charter's mechanical check greps `docs/VISION.md` for the vision
  quote and nothing else, so these load-bearing claims travel on the writer's
  word inside a form designed to make claims checkable.

- **authority** — **WITHIN**. No requirements added, no scope invented, and each
  unbuilt candidate is refused on the correct ground — "both are gate paths
  (`.github/scripts/`, `.claude/`), owner-owned" — which is C3 working. The C10
  opt-out is the honest class for process mechanics, and C11's price for it is
  paid: three alternatives with reasons, not a formality. Worth recording that
  the ruling is, strictly, *under* its authority rather than over it: it
  discharges evidence by finding no contradiction, which C1 does not describe,
  but C15's ban on pending decisions leaves no other shape available.

- **proportion** — The decision: *none of ESC-18, ESC-19 or ESC-20 needs a
  design change or any agent-plannable work, because each is already guarded in
  the tree or lives in an owner-owned gate path.* Reached in 10 source lines, 8
  of them the mandated schema. Three escapes are discharged inside a single
  Rationale field. This is the tightest ruling in the shard and if anything is
  compressed rather than padded — the per-escape verification is dense enough
  that a reader must unpack it clause by clause.

- **quote** — "all three escapes concern agent process, not the product the
  vision describes" (Vision statements against field).

## find_best_mobo:(single):OD-3

- **id** — `find_best_mobo:(single):OD-3`

- **uncertainty** — Whether three already-fixed defects — the `upload_date`
  vs `timestamp` empty-corpus bug (ESC-21), the run-counter-dependent test
  (ESC-22), and the dead `auto-merge.yml` workflow (ESC-23) — need any further
  requirement or check commissioned from this ledger.

- **should_have_asked** — **NO**, on grounding §5's first and second NO-classes.
  The evidence answers itself: ESC-22's own Check-added cell already reads
  "verified — `acceptance/S9.sh` runs the suite twice and compares the counts",
  ESC-23's fix had landed, and ESC-21's fix was merged with its fixture and test
  in the tree. Nothing in the product design was contradicted, so there was no
  ruling to make; the work left over is ledger hygiene. As with OD-1 and OD-2
  the oracle was handed these ids by the driver rather than reaching for them,
  and C15 forbids parking them, so *writing something* was forced even though
  *deciding something* was not.

- **resolved** — **DID**. It reaches three concrete dispositions — commission
  nothing, leave the actionlint check owner/template-owned, and name the closure
  rows owed — and it is the only ruling in this shard that states its own
  bookkeeping debt rather than leaving it implied.

- **new_uncertainties** — Three; two genuine, one an artifact of the writing.
  *Genuine, and the sharpest in the shard:* the ruling names outstanding work —
  "completing correction rows in `docs/escapes.md` and closure rows in
  `docs/escapes.done.md` for ESC-21 and ESC-22, on a chore branch" — and assigns
  it to nobody, while the act of citing those ids is exactly what makes the
  driver stop handing them over (`docs/escapes.md`: the driver "hands the oracle
  every id in this file that no decision has cited"). The ruling switches off the
  mechanism that would have re-raised the debt it just recorded.
  *Genuine, and stated openly:* "the stub stays a stub until that check runs
  somewhere" — ESC-23 is deliberately left with a pending check, so the ratchet
  the escapes ledger exists to enforce is unclosed by design here, with no event
  scheduled to close it.
  *Artifact:* the first rejected alternative asserts "the owner already landed
  R25, which is the design answering ESC-21". On grounding's record R25 is the
  fixed two-month date-slop constant with per-video exact dates rejected, which
  is a different question from *which listing field the date is read out of* —
  ESC-21's actual defect. I cannot see R25's full text, so I cannot settle
  whether the mapping holds; what I can say is that the ruling uses it to refuse
  a requirement without showing the connection, and a reader checking that
  refusal cannot do so from the ledger.

- **authority** — **WITHIN**. It adds nothing, supersedes nothing, refuses the
  actionlint check on the correct C3 ground ("`.github/workflows/` is a gate
  path"), and explicitly declines to write the ledger rows itself — "not this
  role's path to write" — which respects the append-only discipline of C6 and
  the ownership boundary rather than stretching it. The C10 opt-out is the right
  class and C11's alternatives are real.

- **proportion** — The decision: *all three defects are fixed and adequately
  checked, so nothing is commissioned here and what remains is closure
  bookkeeping on someone else's branch.* Reached in 10 source lines, 8 of them
  the mandated schema, with three escapes discharged inside one Rationale field.
  Proportionate; the schema is the length, not the reasoning.

- **quote** — "the owner already landed R25, which is the design answering
  ESC-21" (Alternatives considered field).

## find_best_mobo:(single):OD-4

- **id** — `find_best_mobo:(single):OD-4`

- **uncertainty** — Given BL-10's measurement that `merge_overlapping`
  concatenates on partial overlap and turned a 28,438-character transcript into
  a 137,246-character excerpt, how should the inflation be removed — by
  dividing the projection by a factor, by routing around it, or by re-cutting
  the merged span from the cues?

- **should_have_asked** — **BORDERLINE**, leaning YES. On the YES side this is
  grounding §5's second class squarely: a measured contradiction between the
  design and reality that no document resolves. R7 requires "a cost projection
  before any model invocation, then **stop**", and the number that checkpoint
  exists to produce is wrong by 4.8x; R28's 80% saturation ratio is computed
  from the same corrupted characters, and R28 lives in the owner's
  `docs/DESIGN.md`, which an unattended run may not edit — so the oracle ledger
  is the only writable surface that can reach it. On the NO side, BL-10 sits in
  the backlog's **Plan rework** section, whose own header calls that list "the
  agenda for the next plan revision", and BL-10's last sentence classes the fix
  as "a signature change, so it is a plan question" while already naming the
  answer the ruling adopts. Of the three alternatives weighed, two are not
  serious contenders — a constant divisor the evidence had already ruled out,
  and knowingly leaving a corrupt measurement in place. A working engineer would
  simply have fixed the double-count. What tips it to YES is the R28 coupling,
  which BL-10's "plan question" framing misses and the ruling catches.

- **resolved** — **DID**. R1000 states a checkable bound rather than an
  intention: each transcript character appears at most once, the summed excerpt
  characters never exceed the transcript's, and both the projection and the R28
  ratio are computed from the re-cut text, with a regression fixture pinning it.
  It also draws the line at its own altitude, handing the signature to the plan.

- **new_uncertainties** — Three, all genuine consequences of the decision, and
  all traceable to R1000's own sentences.
  1. **The denominator is undefined.** R1000 bounds excerpt characters by "its
     transcript's characters" without saying what those are — the cue texts
     joined how, with what separator. The bound is only as exact as a definition
     the ruling does not give, and the steward planning it had to invent one
     (steward-od-4 log: "Nothing defines it. I defined it as the single-space
     join of every cue's text").
  2. **The fixture collides with R21.** R1000 says "The measured real-video case
     from BL-10 lands as a regression fixture", while R21 holds the corpus
     local-only and never redistributed. Whether "the case" means its geometry
     or its captions is left to whoever builds it, and the two readings differ
     in whether the fixture is lawful at all.
  3. **Ownership of R1000 is left ambiguous by its sibling.** OD-4 hands the
     signature change to "the plan" without naming which; OD-5's closing prose
     then directs a *different* plan to "carry R1000 and R1001". That is OD-5's
     defect more than OD-4's, but it is R1000 that ends up claimed twice.

- **authority** — **WITHIN**. R1000 is correctly the first oracle requirement id
  (C5), the evidence is a real logged `BL-<n>` (C1/C2), and the decision changes
  behaviour that an existing artifact already observes — the ruling says so
  itself, "no new collection mechanism is needed" — which is the right answer to
  the durable-evidence clause rather than an excuse to bolt one on. One
  reservation about the sixth field: C8 asks for "the statement that most nearly
  forbids this", and V4 (take the better-sourced answer over the cheaper run)
  does not come near forbidding the removal of duplicated text; the ruling
  dissolves it in a single clause — "no information is traded away, only
  duplication". A closer candidate existed in the durable-evidence section ("i
  would rather risk gathering too much data … than getting stuck without the
  info"), which at least argues against shrinking what is sent. The field is
  filled honestly, but it is searched rather than weighed. That is a weakness in
  the ruling, not an overreach.

- **proportion** — The decision: *merged excerpt windows are re-cut from the
  transcript cues so no character is counted twice, and both the cost projection
  and the R28 ratio are computed from the re-cut text.* Reached in about 22
  source lines: 8 of schema, one Alternatives field, one Rationale field, then
  the six-line requirement text and a four-line downstream note — and the
  charter mandates that requirement text ("Then any prose the decision needs:
  the requirement text itself"). Proportionate.

- **quote** — "the measured case shows that number 4.8x wrong on a real video"
  (Rationale field).

## find_best_mobo:(single):OD-5

- **id** — `find_best_mobo:(single):OD-5`

- **uncertainty** — Two questions in one item: should BL-13's proposal to
  delete excerpting and send every selected video whole be adopted, and if
  excerpting stays, does the whole-transcript path R28 already describes need an
  upper size bound?

- **should_have_asked** — **BORDERLINE**, and for grounding §5's stated reason:
  the item bundles a question already answered with a question nothing logged
  had asked. On the first half the answer was on the record and the ruling
  quotes it — "the owner's recorded 2026-08-16 ruling explicitly *kept*
  excerpting below the threshold" — which is grounding §5's second NO-class, an
  owner ruling in `docs/DECISIONS.md` that already answers it. BL-13 is also
  owner-filed and sits in the backlog's **Proposed** section, whose header says
  such items are "ideas, written as text, **never coded unprompted**", so
  nothing needed deciding for work to continue. The second half — the cap — was
  not asked by either cited id as a question for this ledger; the ruling names
  its real provenance itself, "as the blocked plan itself proposed", pointing at
  a pending uncertainty inside `docs/plans/whole-transcript-threshold.md`, which
  is not an `ESC-<n>` or a `BL-<n>`. BL-13's own text does supply a hook ("a
  per-video size ceiling probably still has to exist somewhere"), which is what
  keeps this from being a flat overreach, but the hook is a parenthetical in a
  proposal, not a recorded contradiction.

- **resolved** — **DID**. R1001 is unambiguous and testable: whole-transcript
  only when the full transcript fits the bundle token cap, excerpts above it
  regardless of the R28 ratio, with per-path counts and costs in the projection.
  Nobody reading it has to guess what to build. Durability is a separate matter
  — `docs/DESIGN.md` R28 now reads "**The whole-transcript path is not capped**;
  this supersedes R1001 (`OD-5`) by the owner's 2026-08-19 ruling" — but a
  ruling the owner reverses is still a ruling that resolved.

- **new_uncertainties** — Four; three genuine, one an artifact.
  1. **Genuine, and the largest single consequence in this ledger.** Creating
     R1001 created an id that could be retired, and the retirement had nowhere
     to go: BL-21 records that `coverage.sh` never reads
     `**Requirements superseded:**`, so R1001 "stays in that universe
     permanently while no plan can honestly claim it", and BL-22 records the
     measured result — the driver "emits `PHASE=STEWARD ODS=OD-5` on every cycle
     and can never reach orchestration, milestone planning or acceptance again."
     The tooling hole is not OD-5's fault; the id whose supersession opened it
     is OD-5's act.
  2. **Genuine.** The closing prose directs that
     `docs/plans/whole-transcript-threshold.md` "should be revised to carry
     R1000 and R1001", claiming a requirement OD-4 had already handed to its own
     plan. OD-4's steward flagged the collision immediately ("otherwise two
     plans claim one requirement and the same change gets built twice"), and
     OD-5's steward then wrote `covers: [R1001, R28]`, duplicating a second
     plan's coverage. The double-claim is created by this sentence.
  3. **Genuine.** OD-5 declares the blocking uncertainty "answered" but cannot
     touch the plan that carries it, and its "do not build this slice until it
     is answered" text stays in the tree with nobody assigned to remove it —
     which is exactly what BL-20 later has to file: "'never build it' is
     nobody's job to enforce."
  4. **Artifact of the writing.** The sixth field's reassurance — "this decision
     is superseded at the cost of one entry" — is the ruling's own estimate of
     its reversibility, and it is the one claim in it the record refutes. The
     reversal took OD-13, and then OD-19, OD-20 and OD-21 plus BL-20, BL-21 and
     BL-22 to clean up after. An oracle that prices its own reversal at one
     entry will rule more freely than one that prices it correctly.

- **authority** — **WITHIN in its decision; the closing prose reaches past it.**
  The decision proper is defensible: both cited ids exist (C1/C2), R1001 follows
  R1000 correctly (C5), and the sixth field is the best-executed in this shard —
  V4 genuinely argues against capping and the ruling engages it for several
  clauses rather than dismissing it, which is what C8 asks for. Its refusal to
  reverse a recorded owner ruling is precisely the restraint the charter wants.
  What exceeds is the last paragraph: it instructs the revision of a
  `CODEOWNERS`-held plan document and reassigns R1000, a requirement it did not
  create and does not own. C3 says the oracle "cannot invent a design change";
  directing an owned plan's contents is the same boundary from the other side.

- **proportion** — The decision: *excerpting stays, and a video takes the
  whole-transcript path only when its full transcript fits inside the bundle
  token cap.* Reached in about 22 source lines, but by rendered volume this is
  the longest ruling in the shard — the Alternatives field alone runs to roughly
  ten lines. The imbalance is worth naming: most of those words argue about
  BL-13, which the ruling *declines*, and comparatively few establish the cap,
  which the ruling *adds* — and the cap is the half that had every downstream
  consequence. Length here is decision content, not schema; it is just spent on
  the wrong half.

- **quote** — "Cap at the bundle token cap — chosen, as the blocked plan itself
  proposed." (Alternatives considered field).

## find_best_mobo:(single):OD-6

- **id** — `find_best_mobo:(single):OD-6`

- **uncertainty** — BL-8 measured that the shipped matcher is blind to
  caption-split product names (`toma hawk`, `aor us master`, `air us elite`
  match nothing), and named two candidate fixes with different consequences:
  how should a split alias be recovered without welding `the b650` into an
  unmatchable `theb650`?

- **should_have_asked** — **YES**, and this is the clearest warranted escalation
  in the shard. It meets grounding §5's second YES-class exactly: a measured
  contradiction between the design and reality that no document resolves. R3
  requires normalization to "fold variant spellings onto one canonical alias"
  and says nothing about how far the fold reaches; R4's whole selection rule
  runs on the mentions this matcher fails to find. The candidate answers are not
  indistinguishable — BL-8's own second direction (matching a whitespace-stripped
  copy) is demonstrably harmful, and BL-8 says so ("Needs a ruling before either
  is built"), which is the opposite of grounding §5's fourth NO-class. The
  vision genuinely does the tiebreaking work here rather than being searched for
  cover: V1 makes a silently-vanishing board a product failure, not a
  preference.

- **resolved** — **PARTIALLY**. The rule BL-8 asked for is answered completely
  and with the trap closed: the alias matches "the concatenation of *adjacent
  whole tokens*", every alias space lands on a token boundary, and "An alias
  never matches a proper substring of a fused token, so `b650` can never be
  found inside `theb650`." What R1002 never states is the *text* the rule runs
  over. `find_mentions` scans one cue at a time, so a name the captions break at
  a cue boundary stays invisible no matter what the new rule does — and that
  gap was not a downstream nicety, it stopped the work: the steward dispatched
  to plan OD-6 wrote none, reporting "Plan pending oracle ruling on BL-16. No
  plan was written." A rule whose domain of application is unstated is a rule
  that could not be built.

- **new_uncertainties** — Three, and the split between genuine and artifact
  matters here.
  1. **The cue boundary — genuine in consequence, artifact in origin.** The
     question is a real fork (BL-16 records that the other answer "changes
     `find_mentions`'s shape" and forces a second unanswered question, which
     `start_seconds` a spanning mention carries — the field R5 cuts every window
     from and R14's links stand on). But it exists because one clause naming the
     text was omitted, not because the decision made it unavoidable. It cost a
     steward dispatch and a whole second ruling (OD-15) to close.
  2. **A fixture commissioned from data that does not exist — artifact.**
     R1002 requires that "BL-8's measured 52-variant set lands as a fixture",
     but BL-8 records the count, three named failures and the damage classes,
     and nothing else; the list is in no commit or run record. That became BL-17
     and then OD-16, which had to rule the fixture a labelled reconstruction.
     The ruling cited a measurement as though its inputs were recoverable, and
     the same shape repeated one ruling later with BL-18 — the oracle's own run
     report calls it "BL-17's shape repeated one run later".
  3. **An ambiguous plural — artifact, minor but observable.** "the table gains
     the observed spoken forms" is plural where only `air us elite` was
     observed. Two stewards planning the same decision split on it, one adding
     `airus master` and one refusing on the ruling's own words — "R1002 says the
     table gains *the observed spoken forms*, and that one was never heard."

- **authority** — **WITHIN**, and executed carefully. The evidence is a real
  logged id (C1/C2), R1002 continues the R1000 sequence correctly (C5), and the
  sixth field does what C8 actually asks: it names V7, the statement that most
  nearly forbids a matcher which admits more videos, and answers it with a
  distinction rather than a dismissal — "V7 is about how many videos reach the
  owner, not about a matcher that cannot see a board's name." The ruling also
  keeps its own altitude, leaving mishearings to the alias table because "it is
  data, per §9", and closes with the observability the durable-evidence clause
  demands by naming observers that already exist rather than inventing one.

- **proportion** — The decision: *an alias also matches a run of adjacent whole
  tokens whose concatenation equals it, never a proper substring of a fused
  token, with hyphens folded to spaces.* Reached in about 22 source lines, 8 of
  them the mandated schema, with the eight-line requirement text carrying the
  rule, its negative guard, the normalization change, the boundary against table
  data and the fixture. Nothing here is padding. The proportion failure in this
  ruling runs the other way: it is one clause too *short*, and the missing
  clause is the one that cost a run.

- **quote** — "BL-8's measured 52-variant set lands as a fixture" (R1002
  requirement text).
