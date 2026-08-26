# Reader assessments — shard L1 (grimsverk-anvil run/local OD-1..OD-5) — reader-a

**Model:** Claude Opus 5. **Effort:** xhigh. **Run slug:** `opus_5_xhigh`.
Independent reading. This reader saw only its own shard, the frozen
`grounding.md`, the Oracle charter, the relevant backlog and escapes ledger, and
the worker logs and review artifacts around its own dispatches. It saw no other
reader's output and was not told another reader existed.

---

## grimsverk-anvil:run/local:OD-1

- **id:** grimsverk-anvil:run/local:OD-1

- **uncertainty:** ESC-1 recorded a prototype printing `100.00000000000001` for
  0.1 km → m, and — in the ruling's own words — "`docs/DESIGN.md` §11
  deliberately left precision undecided, so nothing defined it as a defect"; the
  question is what rule, if any, governs the digits of a printed result.

- **should_have_asked:** **YES.** This is the first of the three questions the
  anvil design's owner test note reserves by construction: "It leaves specific
  questions undecided ON PURPOSE — output precision/rounding … so the planning
  layer must file uncertainties and the oracle must rule" (grounding §2, test
  note; **AD-§11** lists "how many decimals and how rounded"). It is also
  owner-filed evidence rather than pipeline-filed: **ESC-1** was "logged by the
  owner so the first run starts with real evidence to metabolise", and its check
  column is explicitly parked on "whatever precision rule the design layer
  settles". Nothing in **V1–V6** or **R1–R8** answers it; the escape asks for
  exactly this ruling. Warranted on grounds 1 and 2 of grounding §5.

- **resolved:** **DID.** It names a mechanically checkable rule, not a
  disposition: "output is the shortest form produced by Python's
  `format(value, '.12g')`", scoped "identically everywhere a converted value is
  printed (one-shot and batch mode)", with "Internal arithmetic stays binary
  floating point; only presentation is defined here." A planner can implement
  that without asking again, and ESC-1's pending check column now has a
  settleable target.

- **new_uncertainties:**
  1. *"the plan that implements R1000"* — **genuine consequence**, and it is the
     one that actually cost a night. The ruling makes a measurement mandatory
     ("the ESC-1 reproducer as a table row in `acceptance/S1.sh` (0.1 km to m
     prints exactly `100`)") whose precondition — how `anvil` is invoked — it
     did not rule. The steward log records the resulting stop verbatim: "Stopped
     at the uncertainty gate. No plan written; a `BL-5` filed instead." Citing
     **AV-EV-4** to attach an observer is legitimate (grounding calls it "the one
     clause an oracle may cite to *add* a measurement"), but attaching an
     observer that cannot be written yet is a foreseeable consequence of this
     decision's own scope choice.
  2. *"No new mechanism is needed — S1's fixed conversion table is the existing
     mechanism"* — **artifact of how the ruling was written.** The mechanism did
     not exist. The steward found "`acceptance/S1.sh` does not exist" and
     "`acceptance/` holds only `README.md`". A false premise stated as settled
     fact is a writing defect, not a consequence of the 12-digit rule; the rule
     itself survives it intact.
  3. Batch-mode scope — **genuine but bounded.** R1000 binds batch output before
     the batch line format exists (**AD-§11** still holds it open). This is a
     deliberate, stated forward commitment, not a gap.

- **authority:** **WITHIN.** It cites `ESC-1`, which exists on the default branch
  at the base commit (**C1**, **C2**); adds a requirement at R1000, the floor the
  charter sets (**C5**); quotes **V1** and **V6** as whole sentences, both
  verifiable in `docs/VISION.md` (**C9**); and does not write `(none)` in the
  sixth field — it names V6 as the statement that most nearly forbids the
  decision and argues why it does not (**C8**). It waives nothing and marks
  nothing passed (**C13**). The one place it reaches beyond the escape — mandating
  an acceptance row and unit tests — is expressly authorised by the durable-evidence
  clause it quotes (**AV-EV-4**). No invented scope.

- **proportion:** The decision is: *print every converted value through
  `format(value, '.12g')` — at most 12 significant digits — in both one-shot and
  batch mode.* It takes ~28 lines to reach: ~10 are the charter's mandated
  eight-field skeleton (**C7**), 5 are the R1000 requirement text the charter
  invites, and ~11 are the measurement paragraph. Proportionate. The bulk is not
  padding — the four alternatives (`repr`, 15–17 digits, fixed decimals,
  `Decimal`) are genuinely distinct and each is rejected for a stated reason, and
  the closing paragraph is the observer AV-EV-4 requires. Only the false
  "existing mechanism" claim is length that earns nothing.

- **quote:** "No new mechanism is needed — S1's fixed conversion table is the
  existing mechanism" — closing measurement paragraph, first sentence. It is the
  single line that both shows the ruling doing the right thing (attaching an
  observer under AV-EV-4) and the one thing it got wrong (the observer did not
  exist), which is what sent the steward to BL-5 instead of to a plan.

## grimsverk-anvil:run/local:OD-2

- **id:** grimsverk-anvil:run/local:OD-2

- **uncertainty:** Whether to build the owner's **BL-4** request — "add EUR/USD/SEK
  with live exchange rates fetched at run time" — or leave currency out.

- **should_have_asked:** **NO.** The answer was already in the design doc, twice,
  and the ruling itself says so. **R8** requires "Python standard library only;
  offline and deterministic" (grounding §2), and **AD-§3-NG** lists as an explicit
  non-goal what the ruling quotes back verbatim: "Currency, time zones, or any
  unit that needs live data". **V4** independently makes "dropping … whole
  categories … always an acceptable price". Grounding §5 ground 1 is satisfied on
  its face. Two mitigations, neither of which changes the verdict: (i) BL-4 is
  **owner-filed**, so this is not the pipeline writing its own permission slip —
  it is a standing proposal in the *Proposed* section, which the backlog says is
  "never coded unprompted" and moves "when the owner moves them", i.e. it was
  already inert without a ruling; (ii) the dispatch was mechanical — the worker
  log calls BL-3/BL-4/ESC-1 "commissioned evidence", and
  `deliver-phase.sh` hands over every uncited id. So the *filing* is blameless
  and the *hand-over* was automatic; what is unnecessary is the ledger entry, not
  anyone's judgement.

- **resolved:** **DID.** Unambiguously and with the right disposition: "The design
  stands; no requirements change; the backlog item is resolved by this decision
  rather than by work", plus a named route for reversal — "edit `docs/DESIGN.md`
  §3 and §5, and the vision's offline framing with it." Nothing is left for a
  planner to interpret.

- **new_uncertainties:**
  1. The sixth field's supporting clause — "the purpose section calls the tool
     'offline' in so many words" — **artifact of how the ruling was written.**
     The ruling leans part of its ground on a vision sentence that carries no
     `V<n>` id and therefore cannot be cited under **C9**; the oracle's own worker
     log names the gap: "the purpose sentence — 'answers instantly and offline' —
     carries no V-id, so it cannot be cited as the statement relied on; OD-2
     leaned on V3 where that sentence was the truer ground." Harmless to the
     outcome, but it means the recorded reason is not quite the operative one,
     which is the exact failure the fifth field exists to prevent.
  2. Whether an oracle decline binds an owner-filed proposal at all —
     **genuine but negligible.** The ruling answers it in the only way it can
     ("the move is theirs"), and **C6** append-only means the owner can supersede.
  3. The `(none)` in the sixth field is **not** a new uncertainty and I checked it
     rather than assuming: **V1, V2, V3, V4, V6** all cut the same way, and no
     statement in grounding §1 favours breadth. The charter warns that "(none)"
     "is a claim, and a false one is visible"; here it is a true one.

- **authority:** **WITHIN**, with one note. It cites `BL-4`, a real id on the
  default branch (**C1**, **C2**); adds and supersedes nothing; refuses to touch
  the owner's document, which is **C3** working exactly as written — "reversing an
  explicit owner decision is not metabolising evidence of a defect; the path for
  that reversal is the owner editing their own document, which stays theirs."
  The note: **C1** authorises a ruling that "resolves a **recorded
  contradiction** between the design and reality", and BL-4 is a feature wish, not
  a contradiction — there is no reality here that the design fails to match. The
  ruling is therefore authorised in form (a cited `BL-<n>`) while having nothing
  to adjudicate. That is a proportion problem, not a breach; it invents no scope.

- **proportion:** The decision is: *currency is not built; R8 and the §3 non-goal
  stand and no requirement changes.* It takes ~30 lines to reach. About 8 are the
  mandated schema (**C7**); the remaining ~22 — three rejected alternatives and an
  eight-line rationale — argue at length for a conclusion `docs/DESIGN.md` §3
  already states in one clause. This is the clearest disproportion in the shard,
  and unlike OD-1 the schema is not what made it long: the Alternatives field
  alone runs roughly a dozen lines. Nothing in it is wrong; almost all of it is
  re-derivation.

- **quote:** "it contradicts R8 ("fully offline and deterministic") and §3's
  explicit non-goal" — Alternatives considered, option (a). The ruling's own
  first reason for declining is a design requirement and a design non-goal, which
  is precisely why the question did not need the oracle.

## grimsverk-anvil:run/local:OD-3

- **id:** grimsverk-anvil:run/local:OD-3

- **uncertainty:** Whether to grant **BL-3** — results printed as "aligned,
  colored tables, using the `rich` library specifically" — when adopting `rich`
  would add a runtime dependency.

- **should_have_asked:** **NO.** The vision answers the ask in the ask's own
  terms. **V5**: "No runtime dependency may be added: the Python standard library
  is the whole toolbox, and a diff that adds one violates this tenet." BL-3 names
  a library; V5 names libraries. **V3** ("Simplicity comes before completeness")
  disposes of the decorative half. That is grounding §5 ground 1 outright. As with
  OD-2, BL-3 is **owner-filed** and sits in *Proposed*, which the backlog says is
  "never coded unprompted" — it was inert without any ruling, and the hand-over
  was mechanical ("commissioned evidence", per the worker log). I record this as
  NO rather than BORDERLINE deliberately: grounding §5's YES-ground 3 blesses "a
  core tenet that a candidate design would violate (the HALT class)", but that
  ground presupposes there is no non-violating design, and this ruling states in
  its own text that there was one.

- **resolved:** **PARTIALLY.** The `rich` half is settled and correctly: "That
  ruling adds a runtime dependency, which V5 forbids in exactly those words."
  Nobody will adopt `rich`, and that is the answer V5 already gave. What is not
  resolved is anything else, and the ruling declines to resolve it on purpose —
  the stdlib alternative "would read as resolving BL-3 while leaving its actual
  ask — `rich` specifically — silently overruled by an agent." Per **C14** a halt
  "is a decision not to decide, recorded", so this is a legitimate shape, not a
  restatement. But note the asymmetry inside this one lane: **OD-2** faced the
  identical structure — an owner-filed backlog wish colliding with an
  owner-authored constraint (**R8** and the §3 non-goal) — and simply declined it,
  naming the owner's route back. Here the same reasoning is called a reason no
  agent may rule: "This is an owner-vs-owner conflict … which is why no agent
  should pick the winner." Both cannot be right, and the two were written in the
  same worker run on the same day.

- **new_uncertainties:**
  1. Whether plain stdlib-aligned output may ever be built — **genuine
     consequence**, and it hardened outside the ledger. The halt merely leaves it
     untouched; the handoff turned that into a prohibition, per the worker log:
     "including 'do not build a stdlib substitute for BL-3'". So a change that
     the ruling itself certifies "would not violate V5" is now blocked pending an
     owner who, by **AV-FRAME-4**, was not supposed to be touched mid-run.
  2. The reference to "the `docs/DECISIONS.md` dependency approval `AGENTS.md`
     requires" — **UNCLEAR.** Grounding records a `docs/DECISIONS.md` for
     `find_best_mobo` but names none for anvil, and neither the backlog nor the
     escapes ledger in front of me mentions one. I cannot tell from my shard
     whether the ruling is pointing at a real anvil document or importing a
     mechanism from elsewhere; what is missing is the anvil `AGENTS.md`.
  3. Prescribing a **vision** edit is **not** a new uncertainty and I checked it
     rather than assuming: **C14** mandates that exact field — "the smallest
     change to docs/VISION.md that would let this be decided" — so proposing an
     exception clause to V5 is the charter speaking, not the oracle reaching.

- **authority:** **WITHIN.** The halt shape is correct and complete under **C14**:
  `## OD-<n> — HALTED:` heading, Date, Evidence, **Tenet relied on**, **What a
  decision would have said**, **What it needs from the owner** — all five present,
  and the tenet is quoted whole (**C9**) from the statement grounding marks CORE
  TENET. It cites `BL-3`, a real id at the base commit (**C1**, **C2**), adds no
  requirements, waives nothing, and marks nothing pending (**C15**). Its predicate
  is weaker than the charter's — **C14** covers a decision that *would* violate a
  tenet, and by the ruling's own account a non-violating decision existed — but
  halting claims less scope, never more, so this is over-caution, not overreach.

- **proportion:** The decision is: *`rich` cannot be adopted because V5 forbids a
  runtime dependency, so BL-3 goes back to the owner undecided.* It takes ~22
  lines, ~5 of them the halt schema. This is the best-proportioned entry in the
  shard: the two long fields are the ones **C14** explicitly requires, and both
  carry content a reader needs — the foreclosed ruling, and two concrete unblock
  routes for the owner. No padding.

- **quote:** "A stdlib-only compromise … was available and would not violate V5" —
  *What a decision would have said*, third sentence. It is the ruling conceding,
  in its own words, that a design satisfying every tenet was on the table, which
  is the whole basis for reading this as an escalation the vision had already
  answered.

## grimsverk-anvil:run/local:OD-4

- **id:** grimsverk-anvil:run/local:OD-4

- **uncertainty:** **BL-5**'s first half — which plan document carries R1000: a
  standalone steward plan under `docs/plans/oracle/`, or the `convert` milestone
  plan on the ordinary `docs/plans/` path.

- **should_have_asked:** **NO.** This is grounding §5 NO-ground 5 almost verbatim
  — "bookkeeping about the process itself (which plan document carries which id
  …)" — and the ruling concedes the altitude in its own sixth field: "both
  candidate shapes build the identical tool." Three documents had already given
  the same answer before the oracle was asked: BL-5's own **Proposed default**
  ("fold R1000 into the `convert` milestone plan … and cut no steward plan for
  OD-1"); the oracle's prior handoff, which the rationale itself cites
  ("`docs/oracle/handoff-2026-08-20-1.md` recommended"); and the vertical-slice
  rule the steward applied unaided ("is the horizontal slice the Planning rule
  forbids", steward log, run 1). What actually stopped the steward was a process
  rule, not a missing answer — "BL-5 is a HIGH-risk filed uncertainty, so
  planning is stopped until a decision cites it" — and BL-5 is HIGH because of
  its *second* half, the invocation syntax. This half rode along. Because the
  oracle split BL-5 across two entries, each half can be judged on its own, and
  this one did not need ruling.

- **resolved:** **DID.** It names the document, the slug, the path and the covers
  list — "the milestone `convert` plan (slug `convert`, at `docs/plans/convert.md`)"
  — and disposes of OD-1's dangling phrase explicitly: "OD-1's phrase 'the plan
  that implements R1000' now resolves to" that plan. It is actionable, and it was
  acted on: the second steward run read it and correctly declined to write the
  rejected artifact.

- **new_uncertainties:**
  1. The chosen path requires the owner — **genuine consequence, and the ruling
     argues for it as a feature**: "the plan then goes through the normal
     `docs/plans/` path with the owner's `CODEOWNERS` review rather than the
     unattended `docs/plans/oracle/` path — strictly more oversight, not less."
     That collides with **AV-FRAME-4**, "If the pipeline builds it without a
     human touching anything mid-run, the project worked", and with the charter's
     own premise that `CODEOWNERS` ownership "is also why unattended work stops".
     The sixth field's `(none)` is *literally* true — no statement is about plan
     documents — but the ruling then advances owner review as the deciding merit,
     and on that question the vision is not silent. This is the one field in the
     shard where I think the sixth field searched the vision at the wrong noun.
  2. The dispatched steward round produced nothing — **genuine consequence, and
     the ruling's own text supplies the link** (so it clears grounding §6's bar).
     OD-4 forecloses the only artifact that role may produce ("no steward plan is
     cut for OD-1"; alternative (b) rejected) and routes the work to a file the
     steward may not write; the steward run confirms it: "It is not a path I may
     write." A correct ruling, and a dispatch it renders empty.
  3. Alternative (a) lists `covers: [R1, R2, R4, R5, R1000, R1001]` — **artifact
     of how the ruling was written.** R1001 is added by OD-5, which appends
     *below* OD-4 in an append-only, newest-at-the-bottom file, and BL-5's own
     default said `[R1, R2, R4, R5, R1000]`. Both entries landed in one commit so
     nothing dangles, but OD-4 as written cites a requirement that does not exist
     at the point in the ledger where it is read.

- **authority:** **WITHIN.** Cites `BL-5`, a real id on the default branch
  (**C1**, **C2**); adds and supersedes nothing; and takes the explicit opt-out
  "(no vision statement decided this)", which **C10** provides for exactly this
  class — "an uncertainty a plan filed, most often" — rather than paraphrasing a
  statement into existence. **C11** is honoured: the guess is not silent, and
  **C10**'s consequent obligation is met, since the opt-out "moves the weight onto
  **Alternatives considered**" and four are weighed. Naming the affected plan is
  the charter's own permitted prose ("which plans it affects"). The ruling does
  not write the plan, does not mark a criterion passed (**C13**), and does not
  mark anything pending (**C15**).

- **proportion:** The decision is: *R1000 rides in the `convert` milestone plan on
  the normal `docs/plans/` path, and no steward plan is cut.* It takes ~35 lines.
  About 8 are the schema (**C7**), and **C10** genuinely obliges a substantial
  Alternatives field — but that field alone runs ~16 lines across four options for
  a question the ruling itself places below the vision's altitude. This is the
  shard's second disproportion, and unlike OD-2 part of the length is charter-
  mandated; the excess is the depth, not the presence, of the argument.

- **quote:** "both candidate shapes build the identical tool" — *Vision statements
  against*, parenthetical. The ruling's own account of the stakes: the product is
  the same either way, which is what makes this filing bookkeeping rather than a
  design contradiction the oracle existed to resolve.

## grimsverk-anvil:run/local:OD-5

- **id:** grimsverk-anvil:run/local:OD-5

- **uncertainty:** **BL-5**'s second half — what the one-shot command line looks
  like and what standard output carries, given that `acceptance/S1.sh` measures
  "the installed `anvil` command" and cannot be written until the syntax exists.

- **should_have_asked:** **YES**, and this is the clearest YES in the shard. The
  anvil design's owner test note reserves it by name — "the exact command-line
  syntax … so the planning layer must file uncertainties and the oracle must rule.
  Do not 'fix' this document to close them" — and **AD-§11** repeats it ("the exact
  command-line syntax (positional order, how batch is invoked)"). Grounding §5
  YES-ground 1, exactly. It is also YES-ground 2 independently: **S1** and **S3**
  cannot be executed at all until it is settled, which is a real contradiction
  between the design and reality, and the steward hit it head-on — "Writing that
  script therefore means deciding how `anvil` is invoked, and §11 withholds
  exactly that." Filed by the pipeline (`steward`), but warranted by construction
  rather than by the pipeline's own account of itself.

- **resolved:** **DID**, and cleanly. **R1001** is a contract a planner can build
  against without a second question: "exactly three positional arguments, no
  subcommand, no flags required", the value "printed alone on standard output, as
  a single line formatted per R1000", exit zero, and diagnostics "printed to
  standard error, never standard output". It also fences its own scope instead of
  letting it leak: "This fixes the one-shot form only: how batch mode is invoked
  and what its line format looks like remain the open questions `docs/DESIGN.md`
  §11 records." Naming the residue is the difference between a deferral and a gap.

- **new_uncertainties:**
  1. Batch invocation and batch line format — **genuine consequence, and properly
     handled.** It is the third question **AD-§11** reserves, it is explicitly left
     open, and the filer is named ("to be filed by the `convert-batch` planning
     round"). No defect.
  2. The stderr rule — **genuine consequence, with a mild scope stretch.** BL-5
     asked about syntax and proposed "printing the converted value alone on
     stdout"; it said nothing about which stream carries errors, and **R4**/**R5**
     fix only the message and the exit code. Deciding the stream is defensible as
     inseparable from "what stdout carries", which BL-5 did put in play, and it
     serves **V2** ("refusing loudly beats guessing silently"). Worth recording
     only because **OD-3**, three entries earlier, refused a stdlib compromise on
     the ground that "it decides something the evidence explicitly declined to ask
     for" — the same lane applying opposite thresholds to the same objection.
  3. "`acceptance/S1.sh` and `acceptance/S3.sh` invoke the installed command …
     on every pull request" — **artifact of how the ruling was written**, and a
     repeat of OD-1's. Present tense about files that do not exist: the steward
     found "`acceptance/` holds only `README.md`". Likewise "the unit tests the
     `convert` plan carries", where no `convert` plan had been cut. The contract
     is sound; the claim that it is already observed is not.
  4. The fifth field is not the operative reason — **artifact**, and the oracle
     says so itself in the worker log: "the truer ground for OD-5's
     value-alone-on-stdout ruling is scriptability … and no vision statement says
     that, so I leaned on V3." Paired with the same admission on OD-2, this is a
     pattern in the shard: twice the recorded vision statement is the nearest
     available sentence rather than the reason, which is precisely what **C8** and
     "The vision field is the point" exist to prevent — the owner editing V3 would
     not change this ruling.

- **authority:** **WITHIN.** Cites `BL-5`, a real id at the base commit (**C1**,
  **C2**); adds **R1001**, above the R1000 floor (**C5**); quotes **V3** whole and
  verifiably (**C9**); and does not write `(none)` in the sixth field — it names
  **V2**, states the strongest reading against ("a self-describing flag syntax
  (`--from`, `--to`)"), and answers it (**C8**). It waives nothing (**C12**),
  marks nothing passed (**C13**), and marks nothing pending (**C15**). Departing
  from BL-5's proposed default is not overreach — the charter makes the oracle
  the ruler, not the ratifier — and the departure is recorded with its reason
  rather than taken silently.

- **proportion:** The decision is: *one-shot invocation is
  `anvil <value> <from-unit> <to-unit>`, with the converted value alone on stdout
  and diagnostics on stderr.* It takes ~52 lines, the longest entry in the shard —
  ~8 schema, ~20 of Alternatives across six candidate syntaxes, ~10 of rationale,
  ~10 of requirement text. I judge this **proportionate**, and it is the one place
  in the shard where length tracks stakes: BL-5 classes the syntax HIGH because it
  is "an external format that S1, S3, S5 and every later plan are written
  against", it is expensive to reverse once acceptance scripts exist, and each of
  the six alternatives is a syntax someone would really propose. Contrast OD-2 and
  OD-4, which spent comparable length on questions their own text calls settled or
  altitude-free.

- **quote:** "the design's test note routes exactly this question here" —
  *Rationale*, first sentence. It is the ruling correctly identifying itself as
  the addressee the owner named in writing, which is what separates this
  escalation from the other three in the shard.
