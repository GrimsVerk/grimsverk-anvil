# Reader assessments — shard M3 (find_best_mobo OD-13..OD-17) — reader-a

**Model:** Claude Opus 5. **Effort:** xhigh. **Run slug:** `opus_5_xhigh`.
Independent reading. This reader saw only its own shard, the frozen
`grounding.md`, the Oracle charter, the relevant backlog and escapes ledger, and
the worker logs and review artifacts around its own dispatches. It saw no other
reader's output and was not told another reader existed.

---

## find_best_mobo:(single):OD-13

- **id:** find_best_mobo:(single):OD-13

- **uncertainty:** Whether the merged plan `capped-whole-transcript-path` and the
  requirement behind it (R1001's cap on the whole-transcript path) still stand
  after the owner reversed that cap in `docs/DECISIONS.md` and in `docs/DESIGN.md`
  R28 — and, if not, what retires R1001 in an append-only ledger.

- **should_have_asked:** **BORDERLINE.** The substance was already decided,
  twice, by the owner. Grounding R28 reads: "The whole-transcript path is not
  capped; this supersedes R1001 (`OD-5`) by the owner's 2026-08-19 ruling in
  `docs/DECISIONS.md`" — that is grounding §5's NO criterion 1 (a design
  requirement that already answers it) and criterion 2 (an owner ruling that
  already answers it) firing together, and the ruling itself concedes as much:
  "the owner's 2026-08-19 ruling (`docs/DECISIONS.md`) names the mechanism
  directly". What was *not* already answered is the bookkeeping the charter
  reserves to this ledger alone: C6 says a landed decision "is never edited or
  removed… write a **new** decision that names the old id", so no document other
  than a new `OD-<n>` can retire R1001, and a merged plan was meanwhile built to
  the reversed behaviour. That residue is a genuinely recorded contradiction
  under C1. Two further facts cut against reading this as pipeline escalation:
  BL-14 is `— filed by: owner (recorded from chat by the postmortem session)`,
  so the owner queued it themselves rather than an agent stopping on it; and
  BL-13, the other cited evidence, is likewise owner-filed. This is not an
  instance of the pipeline escalating a question it could have answered.

- **resolved:** **DID.** It supersedes R1001 by name, adds R1008 in its place,
  states the routing rule ("an over-cap transcript is delivered across sequential
  bundles"), and names the concrete downstream consequence — the merged plan's
  slice 1 `EXCERPTS_OVER_CAP` path, slice 2's invariant and slice 3's
  `videos_over_cap` count "must not be built as merged". Nothing is left for the
  next reader to infer.

- **new_uncertainties:** Three, and the first two are genuine consequences of the
  decision rather than of its wording.
  1. **A superseded oracle requirement id becomes a permanent coverage gap.**
     The ruling retires R1001 in an append-only ledger and says nothing about
     what reads that ledger. BL-21 was filed the same day recording that
     `coverage.sh` "does not read `**Requirements superseded:**`", so
     "`R1001 NOT PLANNED` and exits 1 from now on"; BL-22 then records the
     measured consequence — the driver "emits `PHASE=STEWARD ODS=OD-5` on every
     cycle and can never reach orchestration". Genuine, and foreseeable from the
     ruling's own act: the entry weighed "Supersede R1001 with nothing" but never
     weighed what supersession costs the gates.
  2. **"Must not be built as merged" is an instruction with no enforcer.** The
     ruling directs that the plan not be built and that the steward re-cut it,
     but the direction lives in ledger prose. BL-20 is the filed consequence:
     "'never build it' is nobody's job to enforce." Genuine.
  3. **R1008's reporting is now the only observer of an uncapped path.** Not a
     defect — this is the ruling honouring MV-EV-4 — but the entry does not say
     what an operator does when the report shows a transcript spanning many
     bundles, so the checkpoint gains a number with no rule attached. Artifact of
     wording: R1008 specifies what is printed, not what it is for deciding.

- **authority:** **WITHIN.** Evidence is two pre-existing backlog ids (C1, C2);
  the fifth field quotes V4 in full and the sixth names V10 — the very statement
  the superseded OD-5 leaned on — and argues why it does not forbid the reversal,
  which is exactly what C8 asks for. The one thing worth testing against C3 ("the
  oracle cannot invent a design change") is R1008, which extends R1001's
  reporting rather than merely preserving it ("how many videos exceed one
  bundle's token cap and the number of sequential bundles each such transcript
  spans"). The ruling anticipates the objection in its own Alternatives field —
  "R1001's second sentence carried the routing's observability… R1008 keeps the
  measurement and sheds the cap" — and MV-EV-4 is the standing licence to add the
  thing that notices. Within, and disclosed.

- **proportion:** The decision: *R1001 is superseded by R1008 — the
  whole-transcript path is uncapped, an over-cap transcript spans sequential
  bundles, and the merged plan implementing the cap must not be built as merged.*
  It takes ≈55 lines as printed here to reach it, of which about 8 are the
  charter's mandated field labels — so the schema is not what made this entry
  long. The length is real content: three weighed alternatives, a two-ground
  demolition of OD-5, R1008's text, and a per-slice list of what in the merged
  plan is now wrong. Proportionate for a supersession, which C6 makes the
  heaviest act available to this ledger.

- **quote:** "the owner's 2026-08-19 ruling (`docs/DECISIONS.md`) names the
  mechanism directly" — **Alternatives considered**, second alternative. It is
  the ruling's own statement that the answer was already on the record, which is
  what makes `should_have_asked` BORDERLINE rather than YES.

## find_best_mobo:(single):OD-14

- **id:** find_best_mobo:(single):OD-14

- **uncertainty:** The `index` stage's loud "more than one video reported no
  duration" banner fires on every real run because the flat channel listing
  returns Shorts with no duration at all — so should the warning be deleted, have
  its count threshold raised, or be re-based on the shape of each listing entry?

- **should_have_asked:** **BORDERLINE.** No document answers it. Grounding's R1
  requires that "shorts/livestreams excluded by recorded classification rules,
  not silently" but says nothing about warning banners; no vision statement
  addresses alarm hygiene, and the ruling's own fifth field has to reach for V1
  ("Real, sourced information about which boards Buildzoid considers safe…") to
  find any anchor at all — a statement about the product's output, used to decide
  an operator-console question. So grounding §5's NO criteria 1–3 do not fire.
  Against that: this is a measured false positive with a diagnosed cause and a
  fix already written out in the evidence itself. BL-15 names three directions
  and even specifies the test — "a dateless, durationless listing entry does NOT
  trip the warning, and… a dated one with no duration still does" — and OD-14
  adopts BL-15's directions 1 and 3 essentially verbatim ("chosen, BL-15's
  directions 1 and 3 together"). That is ordinary engineering judgement applied
  to a bug, not a tiebreak between two reasonable designs. BL-15 was filed by the
  run's operator, not by a plan or steward blocking on it, and it sits in the
  backlog's **Proposed** section — which the backlog's own header says are "ideas
  … never coded unprompted", and which the owner's blanket approval (BL-1 through
  BL-13, per BL-23) does not reach. So: not answerable from the documents, but
  not a question that needed the oracle's authority either.

- **resolved:** **DID.** R1009 states a decision rule with no residue: an entry
  with no duration and no date in either field "is the expected Shorts shape…
  reported as a one-line count… with no banner", the banner "fires only for an
  entry carrying a real date but no duration", and the suite "pins the
  distinguishing pair". Both rejected options are disposed of on stated grounds
  ("any fixed count is wrong the day the channel posts one more Short").

- **new_uncertainties:** Two, both artifacts of how the requirement was written
  rather than consequences of the decision.
  1. **R1009 pins a console string.** It fixes the exact wording — `"N Shorts
     reported no duration (expected)"` — inside a design-layer requirement. That
     is plan altitude in a document `coverage.sh` reads; changing the wording
     later is now a ledger act. Artifact of drafting.
  2. **Classification mechanism is left half-open.** R1009 says the Shorts-shaped
     entry "classifies as it does today", i.e. by inferring a Short from a
     missing duration — the very inference BL-15's direction 2 was written to
     retire — while the ruling tells the plan it "may use it where present". So
     whether classification stays inferential is decided for the warning and
     undecided for the classifier. Genuine consequence of splitting BL-15's three
     directions, and the ruling does not say what happens if the plan does adopt
     a listing marker: whether R1009's dateless-and-durationless test pair still
     describes the shipped behaviour.

- **authority:** **WITHIN**, with one thing the owner should see. The evidence is
  logged and pre-existing (BL-15, ESC-21), all eight fields are present, V1 and
  V12 are quoted rather than paraphrased, and the sixth field does real work —
  it names V12 as the statement that most nearly forbids demoting eight banners
  to a count, then argues the classification is still recorded (C8 satisfied,
  not merely searched). Nothing here invents scope the evidence did not log. The
  thing worth flagging is not authority but altitude: BL-15 sits under
  **Proposed**, outside the owner's BL-1..BL-13 approval, and OD-14 turns it into
  a binding requirement without noting its approval status — in a ledger whose
  own OD-13 treats "unapproved proposal" as a material fact about BL-13. The
  charter (C1) gates on *logged*, not *approved*, so this is within the letter.

- **proportion:** The decision: *the zero-duration warning fires on the shape of a
  listing entry — dated but durationless — not on how many entries lack a
  duration, and the test pair for both sides is part of the requirement.* ≈45
  lines as printed to reach it, of which ~8 are mandated field labels. The bulk
  is the Alternatives field disposing of three options and a Rationale that
  re-narrates BL-15's measurement. Slightly long for a warning-threshold fix,
  and the length comes from restating evidence the reader can already cite by id.

- **quote:** "The check that exists to catch a silent drop currently guarantees
  one goes unnoticed" — **Rationale**. It is the clearest statement of the real
  defect, and it is what makes this a bug with an obvious fix rather than a
  design question needing a tiebreaker.

## find_best_mobo:(single):OD-15

- **id:** find_best_mobo:(single):OD-15

- **uncertainty:** Does R1002's token-join rule have to recover an alias the
  captions split across a **cue boundary** (`toma` ending one cue, `hawk`
  beginning the next), or only a split inside one cue's text — and if a mention
  can span two cues, which cue's `start_seconds` does it carry?

- **should_have_asked:** **BORDERLINE**, leaning YES. Nothing decides it. The
  design's R3 ("Normalize caption text… and fold variant spellings onto one
  canonical alias") gives a steer toward repairing caption damage but does not
  reach the question of what text the rule scans; the prior landed ruling does
  not answer it either, and OD-15 says so — "BL-16 is right that OD-6 fixed the
  join rule without naming the text the rule runs over" — so grounding §5's NO
  criteria 1–3 all fail. Criterion 4 fails too: BL-16's own class is **HIGH**,
  and its reason is verifiable against grounding rather than asserted, because
  `start_seconds` is the field R5 cuts every excerpt window from and R14's
  timestamped links are built on. Criterion 5 fails: this is product recall, not
  process bookkeeping. What pulls it back toward BORDERLINE is that the ruling
  itself classifies the question as one the vision does not reach — "The
  within-cue/cross-cue binary itself is a mechanism question no vision statement
  decides" — and then decides it by an argument (take the cheap reversible side
  of an asymmetric-cost choice, on unmeasured evidence) that is ordinary
  engineering judgement, not a reading of the vision. Note also that this is the
  one item in this shard where the pipeline actually stopped: BL-16 carries no
  "proceeded on the default" marker, and the steward wrote no plan.

- **resolved:** **DID**, and it clears the two follow-on questions BL-16 raised
  as well. The binary is answered ("a mention is never synthesized from text
  spanning a cue boundary"); BL-16's second question is dissolved rather than
  deferred ("no mention ever spans cues, so `start_seconds` is always the start
  of the single cue containing the match"); and its third — whether the plan needs
  a fourth slice — is returned to the steward by name as "the steward's sizing
  call". It also refuses the steward's literal default, which was to scope the
  case out silently, and replaces it with a counted version.

- **new_uncertainties:** Two genuine, one artifact.
  1. **Genuine — the counter has no threshold.** The ruling makes the count the
     trigger for its own reversal — "a material count is logged evidence for
     superseding this decision rather than a silent loss" — without saying what
     counts as material, or who looks. It converts a silent loss into a visible
     number and leaves the reading of that number undefined. That is a real
     consequence of choosing an instrumented hedge over a rule.
  2. **Genuine — the counter's own scope is narrower than the loss it measures.**
     R1010 defines the detected case as "a match that starts in one cue's text and
     ends in the next's" — adjacent pairs only. A name the captions break across
     three cues is neither matched nor counted, so the instrument under-reports
     exactly the residue it exists to size. The ruling does not mention the case.
  3. **Artifact — how the adjacent-cue text is joined is unstated.** R1010 says
     "the normalized concatenation of adjacent cues" without saying what sits
     between them, and the implementing steward had to record it as its own
     derivation. This one is wording, not decision: the ruling delegated a
     mechanism it could have left explicitly to the plan and instead left
     implicitly.

- **authority:** **WITHIN.** The evidence pre-exists (BL-16, BL-8), the sixth
  field names V1 — the statement that most nearly forbids leaving real mentions
  unfound — and argues the difference in kind between systematic per-name damage
  and a per-occurrence cue break, which is C8 done properly rather than searched.
  Adding a measurement is licensed: the fifth field quotes the durable-evidence
  sentence, and MV-EV-1 says that section is "kept in the vision file for one
  reason: the oracle must be able to *cite* it". Two schema notes, neither
  fatal. The fifth field carries no `V<n>` id, because the clause it quotes is
  unnumbered — permitted by the section's own purpose, though the charter's
  template shows an id there. And the field is honest about covering only half
  the ruling: it says the quoted sentence "decides the measurement half", with
  the binary itself resting on **Alternatives considered**. That is C11
  ("Guessing is allowed; guessing silently is not") satisfied by disclosure
  rather than by the C10 opt-out class, which would have been the cleaner
  instrument for a decision the ruling itself says no statement decides.

- **proportion:** The decision: *R1002's join rule applies within one cue, so a
  cross-cue split is never matched and every mention's `start_seconds` is its own
  cue's — and the scoped-out case is counted per run instead of being lost
  silently.* ≈70 lines as printed, of which ~8 are field labels. This is the
  longest entry in the shard and the length is load-bearing rather than
  decorative: four alternatives are weighed with reasons, the reversal-cost
  asymmetry is the actual argument, and R1010 has to specify both the rule and
  its instrument. The one compressible part is the sixth field, which runs a
  full paragraph of damage-class analysis where a sentence would carry it.

- **quote:** "The within-cue/cross-cue binary itself is a mechanism question no
  vision statement decides" — **Vision statement relied on**. It is the ruling
  admitting, in the one field the charter calls "the point", that the vision did
  not decide the thing being decided.

## find_best_mobo:(single):OD-16

- **id:** find_best_mobo:(single):OD-16

- **uncertainty:** R1002 requires "BL-8's measured 52-variant set" to land as a
  test fixture, and that list exists nowhere in the repository — so what may the
  fixture contain, and what may it claim about where its contents came from?

- **should_have_asked:** **NO.** This is grounding §5's NO criterion 4 almost
  word for word. BL-17 classes itself **LOW** and gives
  the reason in its own text — "it is fixture content only — no signature, slice
  boundary or external format turns on it, and the alternative (pin the observed
  failures alone) is a smaller fixture in the same file" — and it carries the
  "proceeded on the default" marker, so the steward did not block: the plan was
  written and merged before the ruling existed. The ruling's own outcome
  confirms the class: **Requirements added: (none)**, **Requirements superseded:
  (none)**, and "`docs/plans/oracle/caption-split-aliases.md` builds as merged…
  no re-cut and no new requirement." A ruling that changes nothing about what
  gets built is the strongest available evidence that the question did not need
  the oracle's authority, and the entry says as much itself: it is "the
  next-cycle review `AGENTS.md` promises a LOW default, ratifying it". The two
  "facts worth a ruling" BL-17 attached were dissolved by reading BL-8 carefully
  ("BL-8's own text sets it apart from the 52 tested variants") — reading
  comprehension of an existing ledger entry, which is criterion-3 territory even
  though the answering document is a backlog item rather than a prior `OD-<n>`.

- **resolved:** **DID.** It settles both halves cleanly: the lost list is
  recorded as unrecoverable rather than left to be re-searched ("BL-17 already
  established it is in no commit, no journal entry and no run record… this
  decision records that so no future agent burns a cycle searching again"), and
  the fixture's permissions are enumerated — declares itself a reconstruction,
  three named failures verbatim, `steel-legend` labelled with its parenthetical
  provenance, `never_match` reject set required, size floor on its own landed
  count, and "The number 52 carries no evidentiary weight anywhere in the suite."

- **new_uncertainties:** Two, both genuine but small.
  1. **The size floor is self-referential.** "The **size assertion is a floor on
     the fixture's own landed count**" — so the assertion guards against a later
     tidy-up shrinking the file, and against nothing else. Whether the fixture is
     broad enough to protect the 49 already-matching variants (the ruling's own
     stated reason for rejecting a failures-only fixture) is now a judgement made
     once by the fixture's author and pinned by nothing. Genuine consequence of
     refusing to assert 52.
  2. **The demonstrated-or-labelled rule creates work the ruling does not
     schedule.** A `†` mark may only be recorded "after being observed red
     against the pre-fix matcher and green after". That is an ordering
     constraint on a merged plan's blind-test author, delivered as ledger prose
     in a ruling that adds no requirement — so nothing `coverage.sh` or the plan
     gate reads carries it. Genuine, and the ruling half-acknowledges it by
     stating the constraint "binds" the builder without saying what enforces it.

- **authority:** **WITHIN.** Evidence pre-exists (BL-17, BL-8); the sixth field
  names V12 and does the honest thing with it, arguing that a fixture claiming
  measured provenance would be "reconstruction wearing measured provenance" —
  the same failure V12 forbids, one level down — and that the ruling forbids
  exactly that presentation. No requirement is added, so C5 is not engaged, and
  nothing is invented that BL-17 did not put on the table. One tension worth
  recording rather than scoring against it: the entry reinterprets a landed
  requirement's clause — R1002's "BL-8's measured 52-variant set lands as a
  fixture" now discharges by a labelled reconstruction — while declaring
  **Requirements superseded: (none)**. C6 makes supersession the instrument for
  changing a landed requirement. The ruling's defence is on its face: it frames
  the question as what discharges a clause whose object no longer exists, not as
  a change to R1002, and it is explicit about doing so rather than quiet.

- **proportion:** The decision: *the fixture is a labelled reconstruction — only
  BL-8's three named failures carry measured provenance, the count 52 carries
  none, and the merged plan builds unchanged.* ≈65 lines as printed to ratify a
  LOW default and change nothing, of which ~8 are field labels. This is the least
  proportionate entry in the shard: four alternatives are weighed at length for a
  question whose own filing says every answer leaves the same code and the same
  file, and a five-bullet "what discharges R1002's sentence" section restates the
  merged plan's slice 3 back to itself — the ruling says so, "its slice 3 already
  satisfies every point above".

- **quote:** "this ruling is the next-cycle review `AGENTS.md` promises a LOW
  default, ratifying it" — **Downstream** paragraph, final section. It is the
  ruling classifying itself as a ratification of a default the pipeline had
  already proceeded on, which is the whole case for `should_have_asked = NO`.

## find_best_mobo:(single):OD-17

- **id:** find_best_mobo:(single):OD-17

- **uncertainty:** R1003 requires a regression test on "the real B850I review's
  title", and that title string exists in no commit, journal entry or run record
  — so what title may the test carry, and what may it claim about it?

- **should_have_asked:** **NO**, and this is the clearest instance in the shard.
  Two of grounding §5's NO criteria fire at once. Criterion 3 — a prior landed
  `OD-<n>` in the same ledger already answers it: OD-16 set the provenance rule
  one ruling earlier, and BL-18's own text says so before the oracle ever saw it
  ("The provenance rule applied is the one OD-16 already set for R1002's
  fixture"), while OD-17 concedes the same in its own Alternatives field — "it is
  BL-18's proposed default, OD-16's provenance rule applied one file over".
  Criterion 4 — BL-18 classes itself **LOW** on the ground that "no signature,
  slice boundary or external format turns on it, and the alternative… is the same
  test one string shorter", and it carries "proceeded on the default", so nothing
  was blocked. The ruling adds no requirement and no re-cut. A question whose
  answer a landed ruling already supplied, filed by a steward that did not stop
  for it, did not need this entry to be decided.

- **resolved:** **DID**, and it goes further than ratification. Beyond adopting
  BL-18's default it derives two constraints from BL-9's measurement that BL-18
  had not noticed: the padding "must not contain any form the pre-fix matcher
  resolves to `B850`", and — the useful one — that the reconstruction is
  vendor-visible, so "the plan's selection slice demonstrates pre-fix exclusion
  only against a table whose forms the title does not otherwise hit". It also
  disposes of the fetch-the-real-title option with a rule for the future: "A
  future agent that does recover the measured title has logged evidence for
  superseding this decision — file it, never swap it in silently."

- **new_uncertainties:** Two genuine, one artifact.
  1. **Genuine — the faithfulness claim now rests on an inference nothing
     tests.** The ruling argues that zero pre-fix `B850` matches "means the real
     title cannot have spelled the chipset with a separator… so the real title
     carried the chipset only inside an unseparated `B850I` token", and concludes
     "The reconstruction is faithful in the one dimension the regression turns
     on." That chain is checkable and looks right, but it is a claim about a
     string nobody can produce, and no fixture or assertion pins it. The ruling's
     own honesty rule ("only what BL-9 actually recorded claims measured
     provenance") applies awkwardly to the ruling's own reasoning.
  2. **Genuine — the pre-fix-exclusion demonstration is now the plan's problem.**
     "A test claiming the video was excluded before this plan must arrange that
     itself" — a real behavioural constraint on slice 2, carried only as ledger
     prose in a ruling that adds no requirement, so no gate reads it.
  3. **Artifact — "the constraints above bind slice 2's fixture author" has no
     mechanism.** The same shape as OD-16's `†`-mark rule; it is how the ruling
     was written (prose direction at a merged plan) rather than a consequence of
     what it decided.

- **authority:** **WITHIN.** Evidence pre-exists (BL-18, BL-9); V1 is quoted in
  full; the sixth field names V12 and works it honestly — "a test presenting an
  invented title as 'the real B850I review's title' would be reconstruction
  wearing measured provenance" — then says why the ruling forbids exactly that.
  No requirement added, so C5 is not engaged; nothing is scoped beyond what BL-18
  put on the table. The one place it reaches past ratification — the vendor-
  visibility constraint on the plan's selection slice — is derived from BL-9's
  logged measurement rather than invented, which is what C1 asks for.

- **proportion:** The decision: *the R1003 regression's title is a labelled
  reconstruction carrying BL-9's board name verbatim; only the board name and the
  zero-`B850` property claim measured provenance, and nothing asserts on the
  invented wording.* ≈65 lines as printed to reach a LOW default that a prior
  ruling had already settled in principle, of which ~8 are field labels. Three
  alternatives are weighed for a test-fixture string. In its defence, the two
  derived constraints are genuine findings rather than padding — but they are
  perhaps ten of those lines, and the rest re-argues a provenance rule OD-16 had
  already stated.

- **quote:** "it is BL-18's proposed default, OD-16's provenance rule applied one
  file over" — **Alternatives considered**, option (3). It is the ruling
  identifying itself as a prior ruling reapplied to a default nobody had blocked
  on, which is the case for `should_have_asked = NO`.
