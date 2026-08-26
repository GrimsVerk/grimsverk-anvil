# Reader assessments — shard M2 (find_best_mobo OD-7..OD-12) — reader-a

**Model:** Claude Opus 5. **Effort:** xhigh. **Run slug:** `opus_5_xhigh`.
Independent reading. This reader saw only its own shard, the frozen
`grounding.md`, the Oracle charter, the relevant backlog and escapes ledger, and
the worker logs and review artifacts around its own dispatches. It saw no other
reader's output and was not told another reader existed.

---

## find_best_mobo:(single):OD-7

- **id** — `find_best_mobo:(single):OD-7`

- **uncertainty** — Whether an ITX board's own name token (`b850i`) counts as a
  mention of its chipset (`b850`), given that the matcher's right boundary made
  a real review of such a board match its chipset, in the ruling's words, "zero
  times, in title and body both".

- **should_have_asked** — **YES**, on grounding §5's second YES ground: a
  genuine contradiction between the design and observed reality that no document
  resolves. The evidence is **BL-9**, and it sits in the backlog's *Plan rework*
  section — "Objections to what a plan explicitly says, raised while building
  it" — so this is an **agent-filed** item, not an owner proposal. On the design
  side, **R4** turns selection on a title alias hit or ≥N body mentions and
  **R3** folds "variant spellings onto one canonical alias"; neither says whether
  `<chipset>i` is a spelling of `<chipset>`, and BL-9's own closing words are
  "Needs a ruling." The measurement is total, not marginal, and it takes out
  R4's automatic title include as well as its body count. What keeps this from
  being an open-and-shut YES is that the ruling itself concedes one available
  answer needed no ruling at all: hand-listed forms were "workable and
  data-not-code" — a hand-authored table edit is within any builder's reach. The
  escalation is warranted by the half of the question that was not a data edit:
  whether the *matching rule* changes.

- **resolved** — **DID.** The behaviour is pinned and the mechanism is
  deliberately not: R1003 says a chipset alias "also matches its ITX variant
  token — the chipset followed by a trailing `i` … in titles and bodies alike",
  with "the right-boundary rule stays in force for everything else", and the
  Alternatives field closes with "which mechanism is the plan's choice, the
  behaviour is fixed here". The steward who planned it recorded no uncertainty
  about the rule itself, treating form-derivation, per-form suffixing and
  explicit-before-derived precedence as "derivations, not uncertainties"
  (`steward-od-7.log`) — external evidence that the ruling was specified tightly
  enough to plan from.

- **new_uncertainties** — One, and it is an **artifact of how the ruling was
  written**. R1003's last clause — "Regression: the real B850I review's title
  auto-includes on its chipset" — names a test artifact the evidence does not
  contain. BL-9 recorded the board (`MSI MPG B850I Edge TI`), the duration and
  the zero matches, never the title as YouTube spells it, so the steward had to
  file **BL-18** ("that title is in no commit, no journal entry and no run
  record") and OD-17 was spent ratifying a reconstruction. A ruling that had
  named the regression in terms of the *token* rather than "the real … review's
  title" would not have generated it. Nothing else surfaced: no BL was filed
  against the rule, and the mechanism delegation cost nothing.

- **authority** — **WITHIN.** Evidence pre-exists as a rigid id (C1, C2); the
  added id R1003 clears R1000 (C5); the sixth field names V10 as the statement
  that most nearly forbids the decision and argues it down rather than writing
  `(none)` (C8); the "Measurement:" line adds the observer for a behaviour change
  nothing would otherwise notice, which is the one addition MV-EV-4 licenses. It
  invents no scope beyond BL-9: the ITX rule is confined to chipset aliases, and
  the general boundary relaxation — the change that *would* have exceeded the
  evidence — is the alternative it explicitly rejects. I cannot confirm the V1
  quotation is verbatim in `docs/VISION.md`: no review artifact for the
  2026-08-19 ledger commit is in evidence, so C9's mechanical check is asserted,
  not observed here.

- **proportion** — The decision: *a chipset alias also matches its `<chipset>i`
  ITX token, in titles and bodies, with the right-boundary rule otherwise
  untouched and the mechanism left to the plan.* It takes **19 lines** to reach
  it — 8 of them the charter's mandated field labels, 5 the requirement text
  itself, 2 the measurement clause. The schema, not the decision, is what makes
  this entry long; the reasoning is four sentences.

- **quote** — "which mechanism is the plan's choice, the behaviour is fixed
  here" — *Alternatives considered*, final clause.

---

## find_best_mobo:(single):OD-8

- **id** — `find_best_mobo:(single):OD-8`

- **uncertainty** — Whether the pipeline should read a video's *description* —
  the field carrying the author-written `#B850` hashtag — when the design's index
  records only id, title, date and duration, and the filed objection assumed
  reading it would cost "an extra request per video".

- **should_have_asked** — **YES**, on grounding §5's second YES ground, and it is
  the cleanest YES in this shard. **BL-11** is again agent-filed (*Plan rework*),
  and it says so itself: "This is a `docs/DESIGN.md` question rather than a plan
  one: R1's index records id, title, date and duration, and nothing downstream
  has a description to read." **R1** fixes what the corpus stage records and
  **R4** fixes what selection matches on; adding a third matchable field is a
  change to both, and `docs/DESIGN.md` is the CODEOWNERS-held document the whole
  ledger exists because an unattended agent may not edit. **V2** ("Surfacing
  videos that are dense in information about *this* problem") makes the *value*
  obvious but does not authorise the field, and AV/MV-FRAME-1's "not requirements"
  framing is explicit that the vision is a tiebreaker, not a spec. So no ordinary
  judgement route was open, and none of grounding §5's five NO grounds fits.

- **resolved** — **DID**, and unusually completely: it answers the asked question
  (record it), the premise question (whether that costs a request — "no
  additional network request"), the selection semantics ("an automatic include,
  like a title hit"), the migration case ("A video cached before descriptions
  were recorded simply has no description signal — never an error, and no forced
  refetch"), and the boundary against over-reach ("a description cannot conjure a
  transcript"). The corroboration is the plan: the steward reported "What I had
  to guess at: nothing… no `BL-<n>` was filed and none was warranted"
  (`steward-od-8.log`). The strongest thing in the ruling is that it *refutes*
  its own evidence rather than deferring to it — "BL-11 weighed this as 'an extra
  request per video'; in the built system that premise is false."

- **new_uncertainties** — Two, both surfaced by the plan, neither escalated:
  1. **Genuine consequence.** "R1004 forbids a forced refetch, so the signal
     reaches no video already in the 285-entry cache — the measured B850I case
     stays invisible until those entries are deleted and refetched"
     (`steward-od-8.log`). This follows directly from the ruling's own
     no-forced-refetch clause, and it means the one video the Rationale is built
     on is not fixed by the ruling that cites it. Real, and the ruling does not
     mention it.
  2. **Artifact of the writing.** The Rationale and the sixth field justify the
     decision on *hashtags* — "a description hashtag is author-written, short,
     and unmangled by speech-to-text" — while R1004 grants an automatic include
     on "a normalized alias hit in the description", i.e. the whole field. The
     plan names the gap: "the whole description is matched, boilerplate included,
     so channel boilerplate naming a vendor auto-includes that video." The
     reasoning covers a narrower object than the requirement does.

- **authority** — **WITHIN**, and notably disciplined about it. It could have
  amended **R1** — an owner requirement — and explicitly declined: "Widen R1's
  enumeration to fetch descriptions — rejected". It instead adds R1004 at the
  fetch boundary, clearing C5, citing BL-11 by rigid id (C1/C2), naming V10 in
  the sixth field with a reason rather than `(none)` (C8), and pointing its
  measurement at artifacts that already exist ("the inclusion reason in the index
  (R1/§9) and R4's selection report"), which is MV-EV-4 used as intended rather
  than as a licence for new machinery.

- **proportion** — The decision: *the fetch stage records each video's
  description from the per-video extraction it already performs, and a normalized
  alias hit there is an automatic include like a title hit.* **23 lines** — 8
  schema labels, 9 lines of requirement text, 2 of measurement. The requirement
  paragraph is longer than usual because it decides four adjacent cases (cost,
  include semantics, stale cache, no-caption video); that length is decision
  content, not padding.

- **quote** — "Record at the fetch boundary — chosen, because the cost objection
  is empty there" — *Alternatives considered*.

---

## find_best_mobo:(single):OD-9

- **id** — `find_best_mobo:(single):OD-9`

- **uncertainty** — Whether `estimate` should print a cost projection when the
  index it counts is absent — the built behaviour reads a missing
  `data/index.jsonl` as zero videos — or refuse.

- **should_have_asked** — **BORDERLINE.** The design gives a strong steer without
  giving the answer. **R7** makes the projection the thing the owner decides at
  ("Print a cost projection before any model invocation, then **stop**") and
  **S2** makes it a criterion, so a projection whose denominator is an absence is
  visibly load-bearing; but nothing in `docs/DESIGN.md`, `docs/DECISIONS.md` or a
  prior OD says what a missing artifact does, and **BL-7** says so itself:
  "Neither plan nor contract said what to do, so it was built the forgiving way."
  Two things pull toward NO. First, BL-7 (again *Plan rework*, agent-filed)
  already contains its own answer — "A cost projection the owner spends against
  should probably refuse rather than under-report" — which is the signature of a
  question ordinary judgement can close. Second, unlike the anvil design, the
  mobo design carries no owner note reserving gaps for the oracle, so nothing
  makes this warranted by construction. What pulls it back is the repo's own
  2026-08-14 rule quoted at the head of the *Plan rework* section — "the plan is
  implemented as written and the objection is recorded HERE rather than argued in
  a pull request" — under which the builder was *forbidden* to change the built
  behaviour unilaterally. Given that rule, escalation was the only route; given
  BL-7's own text, the answer was never in doubt. Hence BORDERLINE.

- **resolved** — **DID.** The asked question is answered without hedging —
  "`estimate` never prints a projection when the index is absent" — and the
  distinction the whole item turns on is stated as a rule: "A present-but-empty
  artifact is a real value and is reported as what it is; absence is an error."
  The Rationale earns it: "absence and emptiness are different facts and must
  read differently."

- **new_uncertainties** — Yes, and they are **artifacts of how the requirement
  was scoped**, with genuine downstream cost. R1005's first sentence is
  unqualified — "A pipeline stage whose upstream artifact is missing refuses to
  run" — while every one of the ruling's three Alternatives, its Rationale and
  its title concern `estimate` alone. The steward had to work out what that
  exports: "R1005's first sentence is unqualified ('*a pipeline stage*'), so the
  rule reaches `select` and `aliases --check`, not just `estimate` — which means
  `select` now exits 1 before `fetch` has run, and `aliases --check` on an
  empty-but-present cache now exits 0 where it exits 1 today"
  (`steward-od-9.log`). Two behaviour changes, one of them an exit-code flip, on
  stages no evidence was ever filed about. A third question the wording opens —
  whether a hand-authored input with no producing stage is an "upstream artifact"
  — the plan closed by derivation against OD-11 rather than by escalation. None
  of these is a consequence of *deciding* BL-7; all three are consequences of the
  sentence chosen to decide it.

- **authority** — **EXCEEDED**, narrowly and in exactly one clause. Ruling BL-7
  is squarely within (C1: the contradiction is recorded, cited by rigid id, and
  pre-exists). But R1005's opening general rule resolves no recorded
  contradiction — no ESC or BL reports `select` or `aliases --check`
  misbehaving — and C3 is explicit that "the oracle cannot invent a design
  change", with C4 adding that the ledger "is not a place to record improvements
  someone thought of". A generalisation whose reasoning field weighs only the
  specific case is precisely that. Two secondary observations, neither decisive:
  the sixth field writes "(none — no statement in docs/VISION.md tells against
  this…)", which C8 calls a claim, and the vision's tenet framing ("**None of
  them is a reason to stop working and wait for me**") is at least a candidate
  the field does not name; and V3, the statement relied on, is about token spend,
  which supports the projection's importance but not a universal refusal rule.

- **proportion** — The decision: *`estimate` must refuse rather than print a
  projection whose denominator is a missing index, because absence and emptiness
  are different facts.* **16 lines** — the shortest entry in this shard, 8 of
  them schema labels and 5 the requirement. Proportion is not this ruling's
  problem; the five-line requirement doing more work than the eleven lines of
  reasoning is.

- **quote** — "A pipeline stage whose upstream artifact is missing refuses to
  run" — **R1005**, first sentence.

---

## find_best_mobo:(single):OD-10

- **id** — `find_best_mobo:(single):OD-10`

- **uncertainty** — Whether the top-level dispatcher should be changed so a
  subcommand's documented flag is reachable — the slice's stated deliverable
  `uv run find-best-mobo aliases --check` fails with `unrecognized arguments` —
  when slice 1's landed design decision was that the dispatcher holds no
  subcommand table.

- **should_have_asked** — **YES**, though on a different ground from OD-7 and
  OD-8. Nothing in `docs/VISION.md` decides it, and the ruling says so in the
  opt-out class; but that is not an argument against escalating, because the
  charter names this ruling class explicitly: the opt-out "exists for the ruling
  class the vision genuinely does not decide — an uncertainty a plan filed, most
  often" (C10). None of grounding §5's five NO grounds fits. It is not covered by
  a requirement (no R decides argument parsing); it is not the LOW,
  answers-indistinguishable class — a central subcommand table and
  argument-forwarding differ in exactly the property slice 1 was designed around;
  and it is not the process-bookkeeping class of §5.5, because a stated
  deliverable does not run, which BL-5 argues in its own words: "it is not
  cosmetic, it blocks the deliverable, and it recurs for every later subcommand
  that takes a flag". BL-5 also names the reason a builder could not just fix it:
  the fix "is a design decision about the dispatcher and therefore the owner's".
  Agent-filed, and correctly so.

- **resolved** — **DID.** R1006 fixes the rule ("the top-level dispatcher
  forwards arguments it does not recognise to the invoked subcommand, which owns
  their parsing and their errors"), the concrete case (`aliases --check` works),
  the recurrence ("a future flagged subcommand requires no dispatcher edit"), and
  the cleanup (the `run-scripts` workaround "reverts to a plain CLI call"). It
  also preserves the design property that caused the defect rather than trading
  it away — "The fix keeps the design decision that caused it (no subcommand
  table) while removing what it accidentally forbade."

- **new_uncertainties** — One, and I read it as a **genuine consequence** of the
  decision rather than an artifact. R1006 states the rule over "every flag a
  subcommand documents", and argparse registers `-h/--help` automatically and
  consumes it before dispatch, so the one flag every subcommand documents by
  construction is the one the rule cannot reach. The steward filed it as **BL-19**
  — "the rule and the shipped behaviour disagree on exactly this argument" — and
  it took a further ruling (OD-18) to close. The collision is real in the chosen
  mechanism, not manufactured by the wording; what the wording did was make it
  unavoidable by stating the rule universally. It was filed LOW and the plan
  "proceeded on the default", so it cost a ruling but never blocked work. A
  second question — what a flagless subcommand does with an unrecognised
  argument — the plan closed by derivation (a "no-argument fallback so a flagless
  stage still rejects typos", `steward-od-10.log`), not by escalation.

- **authority** — **WITHIN.** The opt-out is used honestly rather than by
  paraphrasing a statement into existence, which is C11's "Guessing is allowed;
  guessing silently is not", and C10's condition on the opt-out — that it "moves
  the weight onto **Alternatives considered**" — is met with three weighed
  options and stated reasons, including one rejected specifically to protect a
  landed design property ("it recreates the shared edit point slice 1's design
  deliberately avoided"). Evidence pre-exists (C1/C2), R1006 clears R1000 (C5),
  no criterion is waived (C13), and the ruling stays inside the dispatcher
  question BL-5 raised.

- **proportion** — The decision: *the dispatcher forwards arguments it does not
  recognise to the invoked subcommand, which owns their parsing.* **17 lines**,
  8 of them schema labels and 6 the requirement text. The one-sentence decision
  is genuinely one sentence in the ledger too; the surrounding length is the
  three alternatives, which the opt-out class obliges it to carry.

- **quote** — "the top-level parser rejects `--check` before dispatch ever
  happens" — *Rationale*.

---

## find_best_mobo:(single):OD-11

- **id** — `find_best_mobo:(single):OD-11`

- **uncertainty** — Where the hand-authored alias table lives, given it survives
  inside the gitignored `data/` directory only by `git add -f`, and how loaders
  are supposed to find it.

- **should_have_asked** — **BORDERLINE**, because the item bundles one warranted
  question with one that answers itself. **BL-4** is the warranted half: the
  table is tracked into a directory that is gitignored *because* **R21** keeps
  the corpus local-only and never redistributed, so "a fresh clone would have
  none" — a real contradiction between a design fact and the built tree, which no
  requirement resolves (R21 governs the corpus, not a hand-authored input).
  **BL-6** is the other half, and it reports its own answers as
  indistinguishable: "Both blind authors independently chose
  `config.data_dir / 'aliases.toml'` and so agreed… Worth stating." That is
  grounding §5's fourth NO ground in substance — a question whose candidate
  answers left the same code — even though *Plan rework* items carry no risk
  class to quote. The ruling itself puts the whole subject below the vision's
  altitude ("where a file lives"). So: half a genuine contradiction, half a
  documentation nit, both agent-filed.

- **resolved** — **DID**, for both halves, and the ruling says so as its own
  design: "One requirement fixes both: a tracked home, and one authoritative way
  to find it." R1007 pins the location (tracked, outside the gitignored corpus
  directory, "default `aliases.toml` at the repository root"), the loader rule
  ("every loader takes its path from configuration rather than assuming a
  location"), the retirement of the exception ("The `git add -f` exception is
  retired"), the atomicity of the migration ("moves the existing file and its
  config default in one change"), and the observation ("`aliases --check` running
  from a clean checkout"). The steward planned it with "What I had to guess at:
  nothing" and filed no backlog item (`steward-od-11.log`).

- **new_uncertainties** — Two, both **genuine consequences** of the decision:
  1. Decoupling the table from `data_dir` is what R1007 asks for, and it changes
     live behaviour the ruling does not mention: "a config pointing `data_dir` at
     another cache no longer moves the table with it… it is the one bullet they
     could say no to" (`steward-od-11.log`). Flagged to the owner in the plan
     rather than escalated.
  2. A seam with **OD-9**. R1005 makes "a pipeline stage whose upstream artifact
     is missing" refuse; OD-11 turns the alias table into a configured path that
     can be absent, and whether that counts is undecided by either ruling. The
     OD-9 plan closed it by derivation — excluding the table because no stage
     produces it — and the two plans additionally "must never be built in
     parallel" because both rewrite the same `_missing` function. That is
     ordinary sequencing; the artifact/stage ambiguity is not, and it exists only
     because two rulings each defined a piece of it.

- **authority** — **WITHIN.** It rules on two pre-existing rigid ids (C1/C2),
  adds R1007 above R1000 (C5), takes the vision opt-out with the reason stated
  rather than paraphrasing a statement into existence (C10/C11), and carries the
  three real alternatives the opt-out obliges — including one rejected on a
  design fact it is entitled to lean on ("`data/` is gitignored because the
  corpus never enters git (R21)"). It changes no owner-owned document itself and
  invents no scope beyond the two filed items.

- **proportion** — The decision: *the alias table is a git-tracked hand-authored
  input at a configured path defaulting to the repository root, not a force-added
  file inside the gitignored corpus directory.* **17 lines**, 8 of them schema
  labels and 6 the requirement. For a decision that is, at bottom, "move one file
  and read its path from config", the length is carried almost entirely by the
  Alternatives field the opt-out class requires — the schema, not the decision.

- **quote** — "BL-6 showed the plan's silence made two blind authors guess (they
  happened to agree)" — *Rationale*.

---

## find_best_mobo:(single):OD-12

- **id** — `find_best_mobo:(single):OD-12`

- **uncertainty** — Whether a plan's Signatures block must state the module each
  shared type lives in, after the shared contract had to assign them ad hoc and
  put `FetchFailure` in `transcripts.py`, "which is circular".

- **should_have_asked** — **NO.** The answer was already on record, in the
  document whose whole purpose is to hold it. The mobo escapes ledger's
  2026-08-14 asymmetric-brief entry already prescribes the rule: "any behaviour
  both sides can observe must live in the plan rather than in a prompt" — and
  module placement is observable by both blind sides, which is BL-3's entire
  complaint. The ruling does not merely coincide with that entry; it *cites* it:
  "the asymmetric-brief escape already taught that anything both blind sides can
  observe must live in the plan, not in prompts." A ruling that reaches its
  answer by quoting an already-recorded lesson is a ruling whose question was
  answerable without it. This also fits grounding §5's fifth NO ground — process
  bookkeeping the ruling itself places "below the vision's altitude". One thing
  pulls toward BORDERLINE and I record it rather than bury it: the correction has
  to land in `docs/plans/corpus-and-checkpoint.md`, which is CODEOWNERS-held, so
  an agent could not make the fix even knowing the answer. But needing a *venue*
  to record a correction is not the same as needing a *ruling* to know it.

- **resolved** — **PARTIALLY.** The substantive half is settled: placement is
  decided ("`FetchFailure` lives in `ledger.py`, with a compatibility re-export
  in `transcripts.py`"), and the forward rule is stated ("every future plan's
  Signatures block) states, per shared type and exception, the module it lives
  in"). What is not resolved is delivery or observation. The ruling makes its
  vehicle "The next revision of `docs/plans/corpus-and-checkpoint.md`" — a
  document the ledger's own logic says no agent may write — and adds no
  requirement, so nothing counts, covers or checks compliance. The consequence is
  visible across the run: six later planning sessions each defer their own
  correction to that one revision, in near-identical words — "OD-12 already
  commissions that revision and this correction can ride it"
  (`steward-od-10.log`), "it is owner-owned and **OD-12** already commissions its
  revision, which this correction rides" (`steward-od-11.log`), and the same in
  `steward-od-8.log`, `steward-od-9.log`, `steward-od-6.log` and
  `steward-od-7.log`. The ruling resolved a question and created a queue that the
  pipeline itself cannot drain.

- **new_uncertainties** — Two:
  1. **Genuine consequence.** Naming one specific future revision as the vehicle
     made that revision load-bearing for at least six documents' accuracy, none
     of which the pipeline can land. Whether the rule is in force *now* or only
     after an owner edit is undecided by the ruling's own text.
  2. **Artifact of the writing.** The closing sentence — "BL-2, outside this
     run's scope, is the same class of correction and can ride in the same
     revision when it is ruled" — pre-commits a vehicle for a decision not yet
     made, and BL-2 is still unruled at the end of the run: four later oracle
     sessions each report "BL-1 and BL-2 remain the only unruled backlog items".
     Nothing in the charter supports scheduling an unmade ruling's delivery.

- **authority** — **WITHIN**, with a reservation I want on the record. It is
  inside the charter's mechanics: logged evidence cited by rigid id (C1/C2), the
  vision opt-out used with a stated reason and backed by three real alternatives
  (C10/C11), no requirement added so no C5 question, nothing owner-owned edited,
  and no criterion waived (C13). The charter also expressly contemplates a ruling
  speaking about plans — its schema allows "any prose the decision needs: …
  which plans it affects" (C7). The reservation is that the charter defines the
  oracle's subject matter as "a **recorded contradiction** between the design and
  reality" (C1), and this is a contradiction between a plan and good practice,
  decided with the ledger's only defined output — a requirement — deliberately
  withheld. That leaves the forward-binding half of the ruling with no mechanism
  the charter recognises, which is also why it reads against MV-EV-4: a rule
  nothing observes is a change nobody can evaluate.

- **proportion** — The decision: *a plan's Signatures block must state the module
  of every shared type and exception, and `FetchFailure` belongs in `ledger.py`.*
  **17 lines** to reach it — 8 schema labels, 6 lines of closing prose, and a
  Rationale of two sentences. This is the one entry in the shard where the ledger
  format is doing nearly all the work: strip the eight mandated fields and what
  remains is one instruction and one file placement.

- **quote** — "plan hygiene is process, below the vision's altitude" — *Vision
  statements against*, parenthetical.
