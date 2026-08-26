# Reader assessments — shard M2 (find_best_mobo OD-7..OD-12) — reader-b

**Model:** Claude Opus 5. **Effort:** xhigh. **Run slug:** `opus_5_xhigh`.
Independent reading. This reader saw only its own shard, the frozen
`grounding.md`, the Oracle charter, the relevant backlog and escapes ledger, and
the worker logs and review artifacts around its own dispatches. It saw no other
reader's output and was not told another reader existed.

---

## find_best_mobo:(single):OD-7

- **id:** find_best_mobo:(single):OD-7

- **uncertainty:** Whether an ITX board's own name — the chipset with a trailing
  `i`, `b850i` — has to count as a mention of that chipset, given a matcher
  whose right boundary measurably refuses it ("the matcher's right boundary
  `(?![a-z0-9])` refuses to match `b850` inside `b850i`", BL-9).

- **should_have_asked:** **YES.** This is grounding §5's second YES class — a
  contradiction between the design and observed reality that no document
  resolves. The design's selection rule (**R4**: a title alias hit auto-includes,
  otherwise ≥N body mentions) presupposes that a video about a B850 board
  produces `b850` hits; the measurement says otherwise, and totally: BL-9 records
  `B850` matching **zero** times in a 33-minute review of exactly that board, in
  title and body both. Nothing in VISION.md, DESIGN.md §5, or `docs/DECISIONS.md`
  says whether a chipset alias reaches its ITX token, and no prior OD-1..OD-6
  covers it. The one counterweight, and the ruling names it itself, is that
  **R3** ("fold variant spellings onto one canonical alias") plus the alias
  table already offered a no-ruling path — hand-listing `b850i`, which the
  Alternatives field concedes is "workable and data-not-code". That makes the
  *narrow* fix reachable by ordinary judgement; it does not make the choice
  between a hand-listed form and a general rule reachable, because the two differ
  in consequence for every future chipset. Escalation warranted; BL-9's own
  closing words are "Needs a ruling."

- **resolved:** **DID.** The behaviour is pinned in one sentence of R1003 —
  chipset-plus-trailing-`i` counts as a mention of the chipset, in titles and
  bodies alike, right-boundary rule otherwise untouched — and the mechanism is
  handed on deliberately and in the open: "which mechanism is the plan's choice,
  the behaviour is fixed here". The steward planned it without stopping, which is
  the practical test.

- **new_uncertainties:** One, and it is an **artifact of how the ruling was
  written**. R1003 closes with "Regression: the real B850I review's title
  auto-includes on its chipset" — a test whose input string the repository does
  not hold. The steward that planned OD-7 had to file it: "R1003 asks for a
  regression on *the real B850I review's title*, and that string is in no commit,
  journal entry or run record" (steward-od-7 log), which became **BL-18** and
  then a further ruling. BL-9 recorded the board name (`MSI MPG B850I Edge TI`)
  and the zero-match count; had R1003 named those instead of the title, the
  follow-on question would not exist. A second consequence is genuine but is not
  an uncertainty: OD-7's plan edits the same `compile_matcher` and same table as
  OD-6's and OD-11's, so the three cannot be built in parallel — a sequencing
  cost the decision really does create.

- **authority:** **WITHIN.** It rules on a logged `BL-<n>` that pre-exists
  (charter C1/C2), adds one requirement at R1003 (C5), supersedes nothing, and
  fills the sixth field with a statement that genuinely bites — V10's budget
  guard is the nearest thing to a prohibition on widening what the matcher
  admits — rather than writing `(none)` (C8). One thing I cannot verify from the
  material I was given: whether both quoted sentences are verbatim in
  `docs/VISION.md` at the base commit (C9). `grounding.md` carries only one-line
  summaries of V1 and V10, and no review artifact for the 2026-08-19 commit is in
  my evidence, so the mechanical vision-grep result for this entry is UNCLEAR.
  Nothing else in the entry reaches outside the evidence.

- **proportion:** *Decision:* a chipset alias also matches the chipset with a
  trailing `i`, in titles and bodies, with the right-boundary rule otherwise
  unchanged. *Length:* 19 lines as fielded, ≈37 lines and 332 words at the
  ledger's wrap width; of those, the heading plus eight field labels are the
  charter's mandated schema, and the two longest lines (Alternatives, Rationale)
  are carrying three weighed options and the measurement respectively. This one
  is not padded — the length is argument, not ceremony.

- **quote:** "matched `B850` zero times, in title and body both" — Rationale
  field.

## find_best_mobo:(single):OD-8

- **id:** find_best_mobo:(single):OD-8

- **uncertainty:** Whether the pipeline should read the video description at all
  — a field the design never gave it — and, if so, whether that costs the
  per-video request BL-11 priced it at.

- **should_have_asked:** **BORDERLINE.** Two halves, and they land differently.
  The *cost* half was reachable by ordinary engineering judgement and the ruling
  proves it: BL-11 asserted "flat playlist extraction does not return
  descriptions, so fetching them is an extra request per video", and the oracle
  answers "in the built system that premise is false" because
  `fetch_caption_track` already runs a per-video extraction. Reading the code
  that BL-11 was written against is not an oracle act. The *design* half is
  properly escalated: **R1** enumerates what the index records (id, title, date,
  duration) and **R4** defines selection over title and body only, so a
  description signal is a new corpus field, `docs/DESIGN.md` is CODEOWNERS-owned,
  and no agent could add it unattended. What keeps this off YES is that it is
  not grounding §5's "contradiction between the design and observed reality" —
  the design as written is buildable and self-consistent; BL-11 asks for an
  improvement to it, which is the class charter **C4** points at
  `docs/BACKLOG.md`. The saving grace is procedural and real: it *was* logged
  there first, so C1's evidence rule is satisfied and the mechanism worked as
  designed.

- **resolved:** **DID.** R1004 decides every operative question at once: recorded
  at fetch from the extraction already running, a description alias hit
  auto-includes like a title hit, under its own inclusion reason, with no forced
  refetch of already-cached videos and no error for them, and the failure ledger
  still governing a video with a description hit but no captions. The steward
  built a plan from it with nothing filed: "The Uncertainties section reads
  'None: every decision derived from the design'" (steward-od-8 log).

- **new_uncertainties:** Three, and they split cleanly.
  (1) **Genuine consequence.** The no-refetch clause means the ruling does not
  fix its own motivating case: "the signal reaches no video already in the
  285-entry cache — the measured B850I case stays invisible until those entries
  are deleted and refetched" (steward-od-8 log). The decision chose that, but the
  ledger entry does not say so.
  (2) **Genuine consequence.** Matching the whole description admits channel
  boilerplate to the auto-include path — "channel boilerplate naming a vendor
  auto-includes that video" (same log) — which cuts against the vision's
  filter-hard statements (V6, V7), and the ruling's sixth field does not weigh
  them; it weighs V10, whose cost objection it can dismiss in a clause. That is
  the charter **C8** failure mode in miniature: the field is filled, but with the
  statement easiest to answer rather than the one that most nearly forbids.
  (3) **Artifact of how the ruling was written.** R1004 says the inclusion reason
  is "recorded under its own inclusion reason so the index and the selection
  report state how many videos the signal added", and the Measurement line repeats
  "the inclusion reason in the index (R1/§9)" — but the index is written before
  fetch, so no description exists when it is built. The plan had to silently
  reinterpret: the reason "lives only in `Selection`/`data/selected.jsonl`, not
  `data/index.jsonl`, because the index is written before fetch runs" (OD-8 plan
  review reply). The requirement names an impossible location.
  Worth recording alongside these: the Alternatives field's premise that "the
  measured video is found by its description hashtag and by nothing else the
  pipeline reads" is true of the pipeline as built, but **OD-7**, landed in the
  same commit and on the same video, makes that video's title auto-include on its
  chipset. The decisive example does not survive its own ledger page.

- **authority:** **WITHIN.** Evidence is a `BL-<n>` that pre-exists (C1/C2), the
  requirement id is R1004 (C5), nothing is superseded, and the vision fields are
  filled rather than opted out of. As with OD-7 I cannot verify the V2 and V10
  quotes are verbatim in `docs/VISION.md` at the base commit (C9) — `grounding.md`
  gives me summaries only, and no review artifact for the 2026-08-19 commit is in
  my evidence; that check is UNCLEAR. The C8 weakness noted above is a defect in
  the sixth field's honesty, not a reach beyond authority.

- **proportion:** *Decision:* the description is recorded at fetch from the
  extraction already running, and a description alias hit auto-includes the video
  like a title hit. *Length:* 23 lines as fielded, ≈45 lines and 438 words at the
  ledger's wrap width — the longest entry in this shard. The schema accounts for
  nine of those lines; the rest is one three-option Alternatives field and a
  nine-line requirement that spends most of its length on edge cases (stale cache,
  no captions) rather than on the decision.

- **quote:** "in the built system that premise is false" — Rationale field, on
  BL-11's per-video-request cost objection.

## find_best_mobo:(single):OD-9

- **id:** find_best_mobo:(single):OD-9

- **uncertainty:** Whether `estimate` should keep printing a cost projection when
  the index it counts is absent — reading the missing file as zero videos — or
  refuse.

- **should_have_asked:** **BORDERLINE**, leaning to "did not need the Oracle".
  Nothing in `docs/VISION.md`, `docs/DESIGN.md` or `docs/DECISIONS.md` literally
  answers it — **R7** makes the projection the stop the owner decides at but says
  nothing about a missing input — so it is not a clean NO under grounding §5.
  But the steer is very strong and the filer had already followed it: BL-7's own
  last sentence is "A cost projection the owner spends against should probably
  refuse rather than under-report", and **V12**'s "Silence has to read as silence"
  is the same principle one level down, applied that way elsewhere in this very
  ledger (OD-20 "ruling out the cheap silent form", per its worker log). A
  missing-input read as `0` is a defect on any reading of R7, not a genuine
  ambiguity between two reasonable designs. This is grounding §5's BORDERLINE
  definition exactly: a strong steer, not an answer.

- **resolved:** **DID**, and then some — see `authority`. The operative question
  (print vs refuse) is decided, and the distinction the defect turned on is
  stated sharply: "A present-but-empty artifact is a real value and is reported as
  what it is; absence is an error."

- **new_uncertainties:** Two, both **artifacts of how the ruling was written**
  rather than consequences of what it decided.
  (1) **How far "a pipeline stage" reaches.** R1005's first sentence is
  unqualified, and the planning steward read it as binding on every stage: "R1005's
  first sentence is unqualified ('*a pipeline stage*'), so the rule reaches
  `select` and `aliases --check`, not just `estimate` — which means `select` now
  exits 1 before `fetch` has run, and `aliases --check` on an empty-but-present
  cache now exits 0 where it exits 1 today" (steward-od-9 log). Two shipped
  commands change behaviour on the strength of a sentence whose heading says only
  "A projection with a missing input".
  (2) **What counts as an upstream artifact.** The plan had to enumerate them and
  to carve out the hand-authored alias table, "per OD-11/R1007, no stage produces
  it" (OD-9 plan review reply). R1005 gives no test for the category it quantifies
  over.

- **authority:** **EXCEEDED** — narrowly, and in the requirement's wording rather
  than in any claimed mandate. The evidence is properly logged and pre-existing
  (BL-7, C1/C2) and the id is R1005 (C5), but BL-7 records exactly one measured
  behaviour — `project` reading an absent `data/index.jsonl` as zero — and R1005
  legislates for every stage, changing `select` and `aliases --check` in ways
  nothing in `docs/escapes.md` or `docs/BACKLOG.md` observes. Charter **C1** is
  "Only what the evidence already logged", and **C3** is "The oracle cannot invent
  a design change"; a general rule inferred from one instance is the seam between
  them. In the ruling's favour: the sixth field's `(none)` reads honest here,
  unlike OD-8's — the statements that most nearly tell against refusing to run are
  design requirements (R2's "run continues", R16's "however many batches landed"),
  not vision statements, and the sixth field asks only for the vision. As
  elsewhere in this shard I cannot mechanically verify the V3 quote against
  `docs/VISION.md` at the base commit (C9); that check is UNCLEAR.

- **proportion:** *Decision:* a stage whose upstream artifact is missing refuses
  and names it, so `estimate` never prints a projection without an index.
  *Length:* 16 lines as fielded, ≈29 lines and 255 words at the ledger's wrap
  width — the leanest entry in this shard, and the schema (heading plus eight
  labels) is nine of them. Proportionate.

- **quote:** "A pipeline stage whose upstream artifact is missing refuses to run"
  — R1005, first sentence (the sentence that reaches past BL-7's evidence).

## find_best_mobo:(single):OD-10

- **id:** find_best_mobo:(single):OD-10

- **uncertainty:** Whether the top-level dispatcher may be changed to let a
  subcommand's flag through, given that a landed plan's slice 1 deliberately gave
  it no subcommand table and its file list excluded `cli.py`.

- **should_have_asked:** **BORDERLINE.** The substance is below the vision's
  altitude — the ruling says so in its own sixth field, "CLI mechanics are below
  the vision's altitude", and answers it with the no-vision opt-out — which is
  grounding §5's NO-criterion 5 territory. Argument forwarding in an argparse
  dispatcher is not a question the vision or `docs/DESIGN.md` (R18: "Linux CLI,
  Python 3.12") has anything to say about, and the fix is, in BL-5's own words,
  "one small change to `cli.py`". What pulls it back off NO is ownership, not
  difficulty: the change contradicts a design decision recorded inside
  `docs/plans/corpus-and-checkpoint.md`, which is CODEOWNERS-owned, so BL-5
  concludes it "is a design decision about the dispatcher and therefore the
  owner's" — and the charter names this class explicitly as one the ledger exists
  to catch: "That opt-out exists for the ruling class the vision genuinely does
  not decide — an uncertainty a plan filed, most often." So: warranted by the
  charter's own construction, unwarranted by altitude. BORDERLINE is the honest
  reading, and note the shape — this is process friction being routed through the
  Oracle, not a product question.

- **resolved:** **DID.** One mechanism, stated and justified against two rejected
  ones: unrecognised arguments are forwarded, the subcommand owns its parsing and
  its errors, no dispatcher table appears, and the `run-scripts` Python workaround
  reverts. The steward turned it into three slices with one LOW item filed and
  nothing blocked.

- **new_uncertainties:** One, and it is a **genuine consequence sharpened by an
  internal tension in the ruling's own wording.** R1006 states a goal ("Every flag
  a subcommand documents is reachable from the CLI") and a mechanism ("forwards
  arguments it does not recognise"), and the two do not coincide for the one flag
  argparse registers automatically: "`-h/--help` is the one token the top-level
  parser owns today: argparse registers it automatically and consumes it before
  dispatch, so the rule and the shipped behaviour disagree on exactly this
  argument" (BL-19). Since `--check` is documented nowhere but that help screen,
  the goal clause fails precisely where it matters most. This cost a further
  filing and a further ruling (OD-18). A second, smaller consequence is genuine:
  R1006 retires text inside `docs/plans/run-scripts.md`, which the steward records
  as staying stale because "the plan's own text is the owner's edit
  (`CODEOWNERS`)".

- **authority:** **WITHIN.** BL-5 pre-exists as logged evidence (C1/C2), the id is
  R1006 (C5), and the vision field uses the exact opt-out string the charter
  defines — "(no vision statement decided this)" — which C10 reserves for the
  class the vision genuinely does not decide, and C11's price is paid: the
  Alternatives field weighs three real options and says why two lost, so the
  guess is not silent. Unlike OD-9 the requirement stays inside its evidence: it
  legislates the dispatcher and nothing else.

- **proportion:** *Decision:* the dispatcher forwards arguments it does not
  recognise to the invoked subcommand, which owns their parsing. *Length:* 17
  lines as fielded, ≈31 lines and 262 words at the ledger's wrap width, of which
  the heading plus eight labels are schema; the bulk is the Alternatives field
  doing the work the opt-out class requires of it.

- **quote:** "CLI mechanics are below the vision's altitude" — Vision statements
  against field.

## find_best_mobo:(single):OD-11

- **id:** find_best_mobo:(single):OD-11

- **uncertainty:** Where the hand-authored alias table should live, given that the
  plan put it inside the gitignored `data/` directory and it survives there only
  by `git add -f` (BL-4), and how loaders should find it (BL-6).

- **should_have_asked:** **NO**, on both halves, though the fit to grounding §5's
  NO tests is imperfect and I'll say where.
  *BL-6* is NO under criterion 4 in substance if not in form: it carries no risk
  class, but its own text records that the answers were indistinguishable in
  consequence — "Both blind authors independently chose `config.data_dir /
  "aliases.toml"` and so agreed" — and its ask is the weakest in the ledger,
  "Worth stating."
  *BL-4* is NO under criterion 5, and the ruling concedes the altitude itself:
  "where a file lives is below the vision's altitude". The design already supplies
  the reason that decides it — **R21** is why `data/` is ignored (the corpus is
  local-only and never redistributed) — so a hand-authored input sitting there
  behind a force-add is a category error legible to any builder, which is exactly
  how BL-4 states it before any oracle reads it: "The alias table is
  hand-authored input, not cached corpus, so a fresh clone would have none."
  The one fact that could lift this to BORDERLINE is the same one as OD-10: the
  `data/aliases.toml` path is written into a CODEOWNERS-owned plan, so a builder
  moving it deviates from landed text. I do not think it lifts it, because
  **OD-12** — the next entry in this same ledger — already commissions the
  revision of that very plan, and a path correction could have ridden it.

- **resolved:** **DID**, and completely: tracked, outside the gitignored
  directory, default `aliases.toml` at the repository root, every loader taking
  the path from configuration, the `git add -f` exception retired, and the move
  and the config default required to land "in one change". The steward reported
  "What I had to guess at: **nothing**" and filed no backlog item — the cleanest
  downstream result in this shard.

- **new_uncertainties:** Two, both **genuine consequences of the decision**, and
  one accidental benefit.
  (1) The table stops tracking `data_dir`: "a config pointing `data_dir` at
  another cache no longer moves the table with it... it is a live behaviour change
  and it is the one bullet they could say no to" (steward-od-11 log). That follows
  necessarily from "every loader takes its path from configuration rather than
  assuming a location", and the ledger entry does not surface it.
  (2) A build-order constraint the decision creates: `refuse-on-missing-artifact`
  slice 2 "rewrites the same `_missing` function slice 1 here rewrites — never
  built in parallel", and two other oracle plans name the old path in their file
  lists.
  The benefit, worth recording because it is rare in this shard: R1007 is what let
  the OD-9 plan bound R1005's unqualified reach, excluding the alias table "per
  OD-11/R1007, no stage produces it".

- **authority:** **WITHIN.** Two logged, pre-existing `BL-<n>` ids as evidence
  (C1/C2), one requirement at R1007 (C5), nothing superseded, and the no-vision
  class used with the price C11 attaches to it paid in full — three alternatives
  weighed, each with the reason it lost, including one (`src/` package data)
  rejected on a substantive ground rather than dismissed. Bundling BL-4 and BL-6
  into a single requirement is within the schema, and the entry says plainly that
  it is doing so: "it settles BL-6's ambiguity in the same motion".

- **proportion:** *Decision:* the alias table becomes a git-tracked input at a
  configured path defaulting to the repository root, moved together with its
  config default. *Length:* 17 lines as fielded, ≈29 lines and 275 words at the
  ledger's wrap width; heading plus eight labels are schema, and the single
  longest line is the Alternatives field the opt-out class obliges. Proportionate
  to the decision — arguably more proportionate than the question deserved.

- **quote:** "BL-6 showed the plan's silence made two blind authors guess (they
  happened to agree)" — Rationale field.

## find_best_mobo:(single):OD-12

- **id:** find_best_mobo:(single):OD-12

- **uncertainty:** Whether a plan's Signatures block must say which module each
  shared type lives in, after the orchestrator's shared contract had to assign
  modules itself and put `FetchFailure` in a circular place (BL-3).

- **should_have_asked:** **NO.** Grounding §5's NO-criterion 5 — bookkeeping
  about the process itself, which the ruling's own sixth field places below the
  vision: "plan hygiene is process, below the vision's altitude". Two further
  facts inside the ruling settle it. First, the substantive defect had already
  been fixed by ordinary engineering before the oracle read it: "The built tree
  has since corrected the placement — `FetchFailure` lives in `ledger.py`". Second,
  what remains is a document-authoring convention that adds no requirement:
  "No requirement is added; this is a planning-document correction." A convention
  about how plans are written belongs, on the evidence of every other gate path in
  this repository, in the plan template or `AGENTS.md` — owner-owned paths — and
  its absence from those is a process gap, not a design contradiction the ledger
  exists to resolve.

- **resolved:** **DID**, for the question BL-3 actually asked. The rule is
  unambiguous and immediately usable — "per shared type and exception, the module
  it lives in" — and it was in fact used: later stewards cite it by id ("stated
  per OD-12, so no author has to guess a module", OD-6 plan; the OD-11 plan cites
  "OD-12 for the module-placement rule"). What the ruling could not do, and does
  not claim to, is revise the plan itself.

- **new_uncertainties:** One, **genuine, and the largest consequence in this
  shard.** The ruling parks its own remedy on "the next revision of
  `docs/plans/corpus-and-checkpoint.md`" — a CODEOWNERS-owned document no agent
  may write — and that revision then became the sink for every later correction
  against the same plan. In my evidence six separate stewards route work onto it:
  the OD-8 rename ("OD-12 already commissions its revision, so this rename rides
  that revision"), the OD-9 correction ("rides that revision rather than
  commissioning a second one"), the OD-10 slice-3 file-list fix, the OD-11 path
  change, `caption-split-aliases`' Signatures additions, and `itx-chipset-variant`'s
  `itx_forms`. Nothing in my evidence shows that revision being written. A ruling
  whose remedy is an owner edit accumulates deferred work at exactly the point the
  unattended run cannot reach. A second, smaller point is an artifact of the
  wording: the entry also directs retirement of the `transcripts.py` re-export
  shim, a code change with no requirement id and therefore no plan that can claim
  it.

- **authority:** **WITHIN**, with one flag. It cites a logged, pre-existing BL-3
  (C1/C2), supersedes nothing, adds no id so C5 is not engaged, and uses the
  no-vision opt-out with three genuine alternatives, paying C11's price. The
  generalization from one plan to "every future plan's Signatures block" is the
  evidence's own — BL-3 already states it as a general fact ("Two blind authors
  can disagree on placement while agreeing on behaviour, so the plan should state
  it"). The flag: because no requirement id exists, `coverage.sh` never sees this
  rule and no gate enforces it; compliance was voluntary. The vision clause that
  would have obliged an observer — MV-EV-4, "A change nothing can observe is a
  change nobody can evaluate" — is neither cited nor answered, and the sixth field
  instead reports that no statement tells against the decision.

- **proportion:** *Decision:* every future plan's Signatures block names the
  module of each shared type and exception, and no requirement is added.
  *Length:* 17 lines as fielded, ≈28 lines and 255 words at the ledger's wrap
  width. Here the schema is the greater part of the entry: heading plus eight
  labels, four of which carry `(none)` or the opt-out, wrapped around a decision
  that is one sentence of convention and one sentence of already-completed
  history.

- **quote:** "No requirement is added; this is a planning-document correction." —
  closing prose, first sentence.
