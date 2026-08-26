# Reader assessments — shard M1 (find_best_mobo OD-1..OD-6) — reader-a

**Model:** Claude Opus 5. **Effort:** xhigh. **Run slug:** `opus_5_xhigh`.
Independent reading. This reader saw only its own shard, the frozen
`grounding.md`, the Oracle charter, the relevant backlog and escapes ledger, and
the worker logs and review artifacts around its own dispatches. It saw no other
reader's output and was not told another reader existed.

---

## find_best_mobo:(single):OD-1

- **id:** find_best_mobo:(single):OD-1

- **uncertainty:** Whether anything in *this* repository should be built or
  changed in response to `template-sync` failing on every conflicting `copier
  update` (ESC-17's second occurrence, BL-12's standing intent to stop paying
  for it).

- **should_have_asked:** **NO** — the answer was already in the evidence item's
  own last paragraph. BL-12 closes with "Both the check and the workflow it
  guards are owner-owned gate paths, so the ruling is the owner's — this entry
  exists so it is not rediscovered from scratch on the next update." ESC-17's
  Check-added cell says the same thing twice over ("the fix is upstream in the
  template and owner-owned"). Under grounding §5 this is class (5): bookkeeping
  about the process itself, and class (1) in the weak sense that the document
  supplying the evidence already states the conclusion. Two mitigating facts, and
  I record them rather than let them flip the verdict. First, nobody *escalated*
  this: `docs/escapes.md`'s own header says the driver "hands the oracle every id
  in this file that no decision has cited", so the oracle was handed ESC-17
  mechanically, not asked. Second, BL-12 carries no `— filed by:` line at all, so
  I cannot say on this evidence whether an agent or the owner queued it — which
  matters, because grounding tells readers to distinguish those two acts and here
  the field is simply absent. The ruling itself supplies the one argument for
  YES, in its third alternative: "undecided evidence is re-handed to the oracle
  every run, and silence here reads as 'nothing found'." That is a real cost, but
  it is a cost of the *driver's* design, not evidence that the question was
  genuinely open.

- **resolved:** **DID.** It is a null ruling, but a null ruling is a resolution:
  "Requirements added: (none)", plus an explicit instruction not to plan. The
  three alternatives are each disposed of by a stated reason (gate tampering,
  gate tampering, silence-reads-as-nothing-found), and citing the ids stops the
  driver re-handing them. Nothing is restated in more words; the ruling is
  shorter than the evidence it rules on.

- **new_uncertainties:** Two, both small.
  (a) **Genuine consequence.** Citing ESC-17 makes the driver stop handing it
  over, while its Check-added cell is still `unverified — pending` and its own
  header says "A stub that stays pending is visible here precisely so it can be
  asked about." The ruling ends the one automatic mechanism that was asking. The
  ruling does not acknowledge this; it says only "the incident record (ESC-17)
  stands."
  (b) **Artifact of the writing.** The closing paragraph asserts
  "`docs/template-bugs.md` is this run's collection point for exactly that."
  Nothing in my materials — the charter, the escapes ledger, the backlog, or any
  worker log in Part 6 — establishes that this file exists or that anyone
  writes to it. It reads as a pointer that may or may not have a referent; the
  ruling names a destination without commissioning anyone to use it, which is
  the very thing its own first sentence forbids.

- **authority:** **WITHIN**, and conspicuously so. This is the charter's C3
  ("The oracle cannot invent a design change") applied to itself: every path
  that would have produced work is refused on the ground that it is owner-owned
  (`.github/`, `AGENTS.md`). It takes the explicit opt-out class C10 rather than
  paraphrasing a vision sentence into existence, and C10's price — real
  Alternatives — is paid with three, each with a reason. The `(none)` in the
  sixth field is a claim under C8, but a defensible one: the mobo VISION.md
  statements in grounding are all about the product's answers, and none of V1–V14
  reaches a template's CI check.

- **proportion:** **The decision:** nothing here is commissioned, because every
  fix BL-12 lists lives in an owner-owned gate path or upstream in the template,
  so the item stays standing intent and the orchestrator plans nothing from it.
  **Length:** about 14 non-blank lines as reproduced in this shard — one heading,
  eight mandated schema fields (of which Alternatives and Rationale are long
  wrapped bullets), and a five-line closing paragraph. Eight of those fourteen
  lines are the schema, not the decision. That is close to the floor: the charter
  will not let a ruling be shorter than its own eight fields, and this one adds
  roughly two paragraphs on top. Proportionate.

- **quote:** "no design change to make and no work an agent here may lawfully
  do" — **Rationale**, second sentence.

## find_best_mobo:(single):OD-2

- **id:** find_best_mobo:(single):OD-2

- **uncertainty:** Whether the three agent-process escapes — rewriting an
  append-only ledger and citing an unmerged entry (ESC-18), arguing an objection
  in a pull request body instead of raising it (ESC-19), and leaving four
  interdependent pull requests open at once (ESC-20) — require any change to this
  product's design or any work an agent here may do.

- **should_have_asked:** **NO**, on the same ground as OD-1 and with the same
  caveat about who did the asking. Each escape's own Check-added cell already
  states where its fix lives: ESC-18 — "both candidates are gate paths so the fix
  is the owner's"; ESC-19 — a pre-open self-review harness, i.e. `.claude/`;
  ESC-20 — "any mechanical form is a gate path so it is the owner's." That is
  grounding §5 class (5), process bookkeeping, with the answer written into the
  evidence itself. And as with OD-1 no agent escalated anything: the escapes
  ledger's header says the driver hands the oracle every uncited id, so these
  three arrived by mechanism. What separates OD-2 from OD-1 is that the escapes
  did *not* state the one thing this ruling adds — that the guards have since
  landed — so there was a genuinely open sub-question ("is this still live?").
  That sub-question is answerable by looking at the tree, which is ordinary
  engineering judgement, not a vision tiebreak.

- **resolved:** **DID**, and more concretely than OD-1. Each id is disposed of by
  name against a named artifact: ESC-18 → `.github/scripts/escapes-append-only.sh`
  and `backlog-append-only.sh`; ESC-19 → the 2026-08-14 "explicit plan wins"
  ruling plus the plan-rework queue; ESC-20 → `AGENTS.md`'s one-PR-in-flight rule,
  `deliver-phase.sh` returning WAIT, `pr-queue.sh` reporting the author's queue.
  I can corroborate two of these from my own materials — the plan-rework queue is
  the first section of `docs/BACKLOG.md` in Part 4, and `deliver-phase.sh`'s
  behaviour is described independently in BL-20 and BL-22 — and I cannot
  corroborate `pr-queue.sh` or the `AGENTS.md` sentence from anything I was given.
  I do not call those false; I record that the ruling's central factual claim is
  only partly checkable from the evidence a reader of the ledger has.

- **new_uncertainties:** Two.
  (a) **Genuine consequence, and the sharper of the two.** ESC-18, ESC-19 and
  ESC-20 are all `unverified — pending` stubs. Their file's header says a
  correction row with the same id records the demonstrated check, and closure
  goes to `escapes.done.md`. OD-2 declares ESC-18's candidate (1) landed and
  enforced but commissions nobody to write that correction row — and the ruling
  is what stops the driver handing the id over again. OD-3, one entry later, does
  exactly the opposite for ESC-21/ESC-22: it names the bookkeeping explicitly
  ("Downstream bookkeeping, which is not this role's path to write"). OD-2 is
  silent on the same duty for three ids. The two rulings are inconsistent on this
  point and OD-2 is the one that leaves the loose end.
  (b) **Artifact of the writing.** "the behavioural rule is recorded" for ESC-19
  is an assertion about `AGENTS.md`/`docs/DECISIONS.md` with no id or quote
  attached, in a ledger whose own charter demands quoted, verbatim citation for
  the one field it cares about. A later reader cannot check it the way they can
  check `escapes-append-only.sh`.

- **authority:** **WITHIN.** It adds no requirement, supersedes none, writes to no
  gate path, and rejects halting on the correct ground under C14 ("no tenet is at
  stake"). It uses C10's opt-out and pays C10's price with three real
  alternatives. Its first rejected alternative is itself a clean statement of C3
  and C5's purpose — encoding process rules as product requirements would make
  `coverage.sh` "demand plans for behaviour that is not the pipeline's." The
  `(none)` sixth field is a claim under C8; for three escapes about agent
  process, none of V1–V14 in grounding reaches them, so it holds.

- **proportion:** **The decision:** all three process escapes are already guarded
  by mechanisms that have landed or are owner-owned gate work, so nothing here is
  plannable and the product design is unchanged. **Length:** about 10 non-blank
  lines as reproduced in this shard — a heading and the eight mandated fields,
  with no prose section after them. Eight of ten lines are the schema; the whole
  decision rides in one long Rationale bullet of roughly 220 words. This is the
  most compressed ruling in my shard, and the density is earned: nearly every
  clause names a file, a script or a dated ruling rather than characterising one.

- **quote:** "Checked against the tree, each escape's recurrence is already
  guarded." — **Rationale**, first sentence.

## find_best_mobo:(single):OD-3

- **id:** find_best_mobo:(single):OD-3

- **uncertainty:** Whether three already-fixed defects — the empty corpus caused
  by reading `upload_date` instead of `timestamp` (ESC-21), the test that passed
  or failed according to pytest's run counter (ESC-22), and the auto-merge
  workflow that had been dead since template v0.4.21 (ESC-23) — need any further
  requirement, check or work in this repository.

- **should_have_asked:** **NO**, and this is the clearest NO of the three
  process rulings. ESC-21's design question was already answered by the owner in
  `docs/DESIGN.md`: grounding records **R25** — "Date boundary uses a fixed
  two-month slop constant, not a configuration lever; per-video exact dates
  explicitly rejected" — which is grounding §5 class (1), a design requirement
  that already answers. ESC-22's own Check-added cell reads `verified`, naming
  `acceptance/S9.sh` observed red then green; there is nothing left in it to rule
  on. ESC-23's fix had landed and its only residual candidate (actionlint) sits
  in `.github/workflows/`, a gate path, which is class (5). As with OD-1 and
  OD-2, no agent escalated: the driver hands over every uncited id. The ruling
  itself concedes the point in its heading — "closure is bookkeeping."

- **resolved:** **DID.** All three ids are disposed of individually and the
  residual for each is placed: ESC-21's fix merged and its design side owned by
  R25; ESC-22 closed by a demonstrated check; ESC-23's fix landed with the
  actionlint candidate left "owner/template-owned". It also states the honest
  limit rather than papering it — "the stub stays a stub until that check runs
  somewhere." Nothing is restated in more words.

- **new_uncertainties:** Two, and the first is the sharpest thing I found in this
  shard.
  (a) **Genuine consequence, unacknowledged.** `docs/escapes.md`'s header
  describes two ways an escape stops being handed to the oracle. The designed
  way is a closure row in `escapes.done.md`, and that route is deliberately
  guarded: "because it makes the oracle look away, it must name a check that
  exists. The check refuses one that does not." The other way is simply being
  cited by a decision — "hands the oracle every id in this file that no decision
  has cited." OD-3 cites ESC-23 while stating in the same breath that its check
  does not exist. So the ruling achieves the look-away that the closure route was
  built to refuse in exactly this case. Whether that is a defect in the ruling or
  in the driver, I cannot settle from the evidence I have; what is certain is
  that after OD-3 nothing in the mechanism will raise ESC-23 again.
  (b) **Genuine, and named but unassigned.** The closing sentence identifies real
  outstanding work — "completing correction rows in `docs/escapes.md` and closure
  rows in `docs/escapes.done.md` for ESC-21 and ESC-22, on a chore branch" — and
  attaches it to nobody, on the correct ground that it is "not this role's path
  to write." It is better than OD-2, which leaves the same duty unmentioned for
  three ids, but it still ends with a task and no owner.

- **authority:** **WITHIN.** Its first alternative is C3 and C5 working as
  designed: it refuses to add a requirement restating the timestamp contract
  because "the owner already landed R25 … a second requirement would duplicate
  it." That is an oracle declining to write into the owner's integer space over
  ground the owner has already taken. It refuses `.github/workflows/` as a gate
  path. It adds no requirement and waives no criterion, so C13 is not engaged.
  The opt-out class carries three real alternatives, satisfying C10 and C11.

- **proportion:** **The decision:** the three defects are fixed and their checks
  either exist or are owner/template work, so nothing is commissioned here and
  what remains is ledger closure someone else must write. **Length:** about 10
  non-blank lines as reproduced in this shard — heading plus the eight mandated
  fields, no prose section. Eight of those ten lines are the schema. The single
  Rationale bullet (~200 words) carries three separate incident dispositions,
  each naming the file or script that makes it checkable. Proportionate; the
  schema, not the decision, is what gives it its bulk.

- **quote:** "the owner already landed R25, which is the design answering
  ESC-21" — **Alternatives considered**, alternative (1).

## find_best_mobo:(single):OD-4

- **id:** find_best_mobo:(single):OD-4

- **uncertainty:** Whether the cost projection's measured ~4.8x inflation — a
  28,438-character transcript yielding a 137,246-character merged excerpt,
  because `merge_overlapping` concatenates on partial overlap — should be fixed
  by re-cutting merged spans from the transcript cues, corrected for by an
  empirical factor, or routed around.

- **should_have_asked:** **BORDERLINE**, and I want to be precise about why,
  because the frozen yardstick points two ways here.
  Against escalation: grounding's `docs/DESIGN.md` **R5** reads "Cut excerpt
  windows around mentions … merged by transitive **clustering**; each transcript
  character in at most one cluster." That is R1000's bound almost word for word,
  which would make this grounding §5 class (1) — a design requirement that
  already answers. **But I cannot date that clause to the ruling's base commit,
  and that is the missing evidence.** Grounding's DESIGN.md snapshot is
  demonstrably later than OD-4: its R28 entry cites `OD-5` and "the owner's
  2026-08-19 ruling in `docs/DECISIONS.md`", and BL-14 describes that ruling as
  one that "amends R5/R28 to clustered excerpts". So the clustering language in
  R5 may well have arrived with, or after, the very rulings I am reading. To
  settle this field I would need R5's text at commit `89351d71`'s parent, or the
  date `docs/DECISIONS.md` acquired the clustering ruling.
  For escalation: BL-10 is grounding §5-YES class (2) on its face — a measured
  contradiction between the design (R7's projection is "one number the owner
  spends against") and observed reality, which BL-10 says no document then
  described correctly: `docs/architecture.md` "described this as a slight
  over-estimate; that description was written from theory and is corrected in the
  same commit as this entry." The three candidate answers are not equivalent in
  consequence, which is what keeps this out of the LOW/indistinguishable class.
  BORDERLINE, resolving toward warranted on the evidence I actually hold.

- **resolved:** **DID**, and this is the first ruling in my shard that resolves
  by *building* rather than by declining. R1000 states a checkable bound ("The
  summed excerpt characters of a video never exceed its transcript's
  characters"), names what the bound governs downstream (the projection and the
  R28 ratio), and pins it with a regression fixture. It also draws the line
  between decision and mechanism explicitly: "The signature change BL-10
  anticipates … is the plan's to specify."

- **new_uncertainties:** Three, all genuine consequences of the decision rather
  than artifacts, and all three surfaced in the steward's own log (Part 6,
  `steward-od-4.log`).
  (a) **The bound's denominator is undefined.** R1000 says excerpt characters
  never exceed "its transcript's characters", and the steward reports: "**What
  'its transcript's characters' means.** Nothing defines it. I defined it as the
  single-space join of every cue's text, exposed as `transcript_characters()`."
  The ruling states an inequality and leaves one of its two sides for a plan to
  invent. That is a direct consequence of how R1000 was written.
  (b) **The regression fixture collides with R21.** R1000 requires "The measured
  real-video case from BL-10 lands as a regression fixture." Grounding's **R21**
  holds the corpus "local-only, never redistributed". The steward resolved it by
  reading the requirement as the case's geometry rather than its text, at a
  stated cost: "the test pins the bound, not the literal 28,438 / 137,246
  figures." The ruling did not see this tension; nothing in it mentions R21.
  (c) **R1000 straddles two plans.** Its clause about the R28 saturation ratio
  describes a path that did not exist — steward: "that path doesn't exist yet and
  belongs to OD-5/R1001" — and OD-5's closing prose then told a *second* plan to
  carry R1000, producing the double-claim the steward flagged: "otherwise two
  plans claim one requirement and the same change gets built twice." The seam is
  OD-5's making, but R1000's forward-reaching clause is what opened it.

- **authority:** **WITHIN.** The evidence is a real logged `BL-<n>` (C1, C2), the
  new id is R1000, the first legal oracle id (C5), and both vision fields quote
  whole sentences that match grounding's V3 and V4 verbatim (C9). The sixth field
  does the work C8 asks of it rather than reciting `(none)`: it names V4, the
  statement that most nearly forbids a cost-cutting change, and defeats it on the
  merits — "the inflation is the *same* text repeated wherever windows overlap,
  so removing it buys no worse-sourced answer." It also declines to invent a new
  observer, on the ground that the existing checkpoint already shows the change —
  which is the right reading of MV-EV-4, whose clause only bites where nothing
  existing would notice.

- **proportion:** **The decision:** merged excerpt windows are re-cut from the
  transcript cues so no character is counted twice, and both the cost projection
  and R28's saturation ratio are computed from the re-cut text. **Length:** about
  20 non-blank lines as reproduced here — heading, eight schema fields, a
  six-line R1000 requirement paragraph and a four-line closing note. Eight lines
  are schema; the requirement text is mandated by the charter's "then any prose
  the decision needs: the requirement text itself". The only arguably surplus
  content is the closing measurement note, and it is four lines. Proportionate.

- **quote:** "each transcript character appears at most once in a video's
  excerpts" — **R1000**, requirement text, first sentence.

## find_best_mobo:(single):OD-5

- **id:** find_best_mobo:(single):OD-5

- **uncertainty:** Two questions in one item — whether to adopt BL-13's proposal
  to delete excerpting and send every selected video's whole transcript, and, if
  excerpting stays, whether R28's whole-transcript path needs an upper size bound
  before the blocked slice may be built.

- **should_have_asked:** **BORDERLINE**, because the item bundles one question
  already answered with one genuinely open — which is exactly grounding's
  definition of the class.
  The **first half was already decided**, by grounding §5 class (2), an owner
  ruling: the ledger itself says "the owner's recorded 2026-08-16 ruling
  explicitly *kept* excerpting below the threshold", and R28 in `docs/DESIGN.md`
  is that hybrid written down. BL-13 is also owner-filed ("Owner's proposal,
  after the real-transcript run") and sat under **Proposed**, which the backlog's
  own header defines as "ideas … **never coded unprompted**." So on the wholesale
  question the oracle was being handed a proposal the owner had already ruled
  against and had not yet moved up.
  The **second half was warranted** under grounding §5-YES class (2). BL-13's own
  text raises it and leaves it open — "Long livestreams are included by owner
  ruling and could be far larger than any bundle cap, so a per-video size ceiling
  probably still has to exist somewhere" — and a plan was hard-blocked on it
  ("do not build this slice until it is answered"). No document resolved it.
  Note the ordering, because it matters and is easy to get backwards: grounding's
  R28 says "not capped … supersedes R1001 (`OD-5`)", but that clause *names* OD-5
  and so postdates it, and BL-14 (owner-filed) asks the question as "**now that**
  the owner's 2026-08-19 ruling … overrules OD-5's cap". OD-5 did not contradict
  a standing owner ruling; the owner reversed it afterwards.

- **resolved:** **DID.** R1001 is a decision, not a restatement: one routing rule
  ("only when its full transcript fits within the bundle token cap"), one stated
  fallback ("Above the cap it falls back to excerpts regardless of its R28
  ratio"), one reason the bound exists ("so one video's submission always fits in
  one bundle"), and one observability clause. It also names what it unblocks in
  terms — "This resolves the pending uncertainty that blocks
  `docs/plans/whole-transcript-threshold.md` … it is answered."

- **new_uncertainties:** Three.
  (a) **Genuine consequence.** R1001's phrase "how many videos took each path"
  does not say how many paths there are. The steward had to decide, and logged it
  as HIGH: "R1001 says 'how many videos took each path'; I read the cap-forced
  fallback as its own path and put it in the `Projection` dataclass, since
  otherwise nothing observes OD-5 at all" (Part 6, `steward-od-5.log`). The
  clause that exists to make the decision observable is itself under-specified.
  (b) **Artifact of the writing, and a costly one.** The closing sentence — "That
  plan should be revised to carry R1000 and R1001" — directs work into
  `docs/plans/whole-transcript-threshold.md`, a `CODEOWNERS`-held document no
  unattended agent may edit. The steward hit the wall directly: "A steward may
  not write outside `docs/plans/oracle/`, and that plan's own text still reads
  *'do not build this slice until it is answered'* — nothing will lift that while
  nobody is awake." The same sentence also double-assigns R1000, which OD-4 had
  already handed to `recut-merged-excerpts`; OD-4's steward caught it: "that
  revision should carry **R1001 only** — otherwise two plans claim one
  requirement and the same change gets built twice." Both are products of one
  closing sentence, not of the decision.
  (c) **Genuine, downstream, and not the ruling's fault.** R1001 was superseded
  by R1008 the next day, and because `coverage.sh` reads only
  `**Requirements added:**`, the retired id became a permanent `NOT PLANNED` gap
  (BL-21) and then a driver livelock that re-dispatched a steward for OD-5 every
  cycle (BL-22). BL-21 locates the fault where I do — in the script, not the
  ruling — but the id that exposed the hole came from here, and OD-5 is the entry
  a reader will land on when tracing it.

- **authority:** **WITHIN**, at the edge, and I want to mark the edge. In favour:
  both evidence ids are logged (C1, C2); R1001 continues the id sequence (C5);
  the sixth field does real work under C8, naming V4 as the nearest statement
  against, defeating it on the merits, *and* naming the instrument that could
  falsify the ruling (R8's calibration batch); and it invokes V10, a core tenet,
  the way the vision's own tenet framing says tenets are used — "each one
  resolves by the agent choosing the other design" — rather than as a HALT under
  C14. The edge: R1001 narrows the routing of **R28**, an owner-authored
  requirement, by addition rather than by supersession, and the owner's reversal
  within a day is evidence the owner considered that theirs to set. The charter
  does not forbid it, and BL-13's logged text raised the ceiling question, so I
  do not call it EXCEEDED. One verification limit: I can check V4's quote against
  grounding verbatim, but grounding gives V10 only as a one-line summary, so I
  can confirm the V10 quote is consistent with it and cannot confirm it
  character-for-character; no review artifact for OD-5 appears in my materials.

- **proportion:** **The decision:** excerpting stays, and a video takes R28's
  whole-transcript path only if its full transcript fits inside the bundle token
  cap, falling back to excerpts above it. **Length:** about 22 non-blank lines as
  reproduced here — heading, eight schema fields, a six-line R1001 paragraph and
  a four-line closing note. The Alternatives field alone runs ~180 words, the
  longest in my shard, and it is the one place where length is clearly earned:
  that field is where the ruling declines to reverse the owner and says why.
  Proportionate.

- **quote:** "If it shows that, the finding is logged evidence and this decision
  is superseded" — **Vision statements against**, closing clause.

## find_best_mobo:(single):OD-6

- **id:** find_best_mobo:(single):OD-6

- **uncertainty:** How an alias whose name auto-captions split across tokens
  (`toma hawk`, `aor us master`, `air us elite`) can be made to match, without
  the naive fix — joining any two multi-letter words — welding `the b650` into
  `theb650` and making the chipset unmatchable.

- **should_have_asked:** **YES**, under grounding §5-YES class (2): a genuine
  contradiction between the design and observed reality that no document
  resolves. The measurement is real and pre-existing — BL-8 records "of 52
  mangled variants tested against the shipped table, 49 matched and these were
  the real failures" — and the consequence is silent, which is what lifts it out
  of ordinary bug-fixing: a board drops out of the corpus with nothing reporting
  it. The one document that steers is **R3** ("Normalize caption text … caption
  spacing damage … fold variant spellings onto one canonical alias"), and I
  record it because it cuts against me: R3 already says the damage must be
  folded, so *whether* to fix was never open. What R3 does not decide, and what
  no other document decides, is the behavioural contract — which strings must
  match and which must never — and here that is not a mechanism detail, because
  the three candidate answers differ in whether the matcher keeps its boundary
  guarantee at all. BL-8 says so in terms: "Not a simple fix, which is why it is
  here rather than done … Needs a ruling before either is built." A behavioural
  contract belongs in a design document, and `docs/DESIGN.md` is
  `CODEOWNERS`-held, so this ledger is the only place it can be written while
  nobody is awake. That is the case the oracle exists for.

- **resolved:** **DID**, and this is the most precisely written requirement in my
  shard. R1002 states the positive rule ("the concatenation of *adjacent whole
  tokens* — the match starts at a token start, ends at a token end, and every
  space inside the alias aligns with a token boundary"), states the negative that
  makes it safe ("so `b650` can never be found inside `theb650`"), disposes of
  the hyphen case, assigns the unrecoverable mishearings to the table as data
  "per §9", and names both the fixture and the existing observables. It does not
  restate BL-8; it answers it.

- **new_uncertainties:** Three, and the split between genuine and artifact is
  unusually clean here.
  (a) **Genuine consequence, and it blocked the next stage.** A token-join rule
  necessarily raises "joined over what span?", and R1002 does not say. BL-16
  states it exactly: "R1002 fixes the rule … but never says what text the rule is
  applied over, and today `find_mentions` normalizes and scans **one cue at a
  time**." The steward wrote no plan and stopped (Part 6, `steward-od-6.log`:
  "**Plan pending oracle ruling on BL-16.** No plan was written."), and it took a
  second ruling, OD-15/R1010, to unblock. It also drags a second question behind
  it — which cue's `start_seconds` a spanning mention carries — which R5's excerpt
  windows and R14's timestamped links both stand on. Unavoidable given the
  decision; not signalled by it.
  (b) **Artifact of the writing.** "BL-8's measured 52-variant set lands as a
  fixture" treats a number in a backlog entry as if it were a committed artifact.
  It is not: BL-17 records that "the list itself is in no commit, no journal entry
  and no run record, so the fixture R1002 asks for cannot be recovered, only
  rebuilt", and OD-16 later had to rule that the count "52" carries no
  evidentiary weight. Every steward that touched this plan burned effort on it —
  three separate logs in Part 6 report reconstructing the set and disagreeing
  about the arithmetic. One clause of one sentence caused that.
  (c) **Artifact, minor.** "the table gains the observed spoken forms", plural,
  where BL-8 observed one (`air us elite`). The stewards oscillated: one log adds
  "`air us elite`, `air us master`" by symmetry, a later one adds "`airus elite`
  only … so the owner can put it back with one line of data." An imprecise plural
  produced a two-way, reversible guess in the data file.

- **authority:** **WITHIN.** Logged evidence (C1, C2), an id continuing the
  sequence (C5), no supersession, no waiver. The sixth field is the best in my
  shard and is worth naming as such: it picks V7 — the statement that really is
  nearest, since V7 is the one that pushes toward matching *less* — and defeats
  it on a distinction rather than by assertion: "V7 is about how many videos
  reach the owner, not about a matcher that cannot see a board's name." That is
  what C8 asks for and what C8 says an agent "cannot produce without having read
  the whole file." Verification limit, stated plainly: grounding gives V1 and V7
  as one-line summaries, so I can confirm both quotes are consistent with it and
  cannot confirm V1 character-for-character; no review artifact for OD-6 itself
  appears in my materials.

- **proportion:** **The decision:** an alias also matches where its normalized
  text is the concatenation of adjacent whole tokens with every alias space
  landing on a token boundary, and never a proper substring of a fused token.
  **Length:** about 22 non-blank lines as reproduced here — heading, eight schema
  fields, a nine-line R1002 paragraph and a two-line measurement note. Eight
  lines are schema and nine are the requirement text the charter explicitly
  contemplates. There is essentially no surplus prose; the ruling is as long as
  the rule it has to state, and the one clause that could have been shorter (the
  52-variant fixture demand) cost more than its length.

- **quote:** "A video lost to `toma hawk` is not filtered hard; it is invisible"
  — **Vision statements against**, the V7 rebuttal.
