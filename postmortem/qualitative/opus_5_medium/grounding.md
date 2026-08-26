# grounding.md — the frozen yardstick

**Produced by: Claude Opus 5, effort medium (slug `opus_5_medium`).**

This file is FROZEN. Every reader in Phase B measures rulings against this and
nothing else. It records what the two projects' `docs/VISION.md` and
`docs/DESIGN.md` actually say — not what a good design would say.

Sources, verbatim as read:

| repo | doc | retrieval |
|---|---|---|
| grimsverk-anvil | `docs/VISION.md` | `git show run/local:docs/VISION.md` (byte-identical on `origin/run/web` and in `test-kit/canned/VISION.md`) |
| grimsverk-anvil | `docs/DESIGN.md` | `git show run/local:docs/DESIGN.md` (byte-identical on `origin/run/web` and in `test-kit/canned/DESIGN.md`) |
| find_best_mobo | `docs/VISION.md` | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/VISION.md` |
| find_best_mobo | `docs/DESIGN.md` | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.md` |

Verified: anvil's vision and design are **identical on both lanes**, so a
local-lane ruling and a web-lane ruling faced the same yardstick.

---

## PART 1 — grimsverk-anvil

### 1.1 Vision statements (`docs/VISION.md`)

The file opens by declaring its own status: *"**Not requirements.**
`docs/DESIGN.md` says what gets built; this file says what matters when two
reasonable designs disagree. It is the tiebreaker an agent reaches for when the
evidence is genuinely ambiguous and nobody is awake to ask."*

Purpose statement (unnumbered, but citable): grimsverk-anvil exists to prove the
grimsverk-template pipeline works end to end on a real overnight run, and to
leave behind a small offline unit-conversion CLI. *"the CLI itself is the anvil
the hammer is tested on."*

| id | one-line summary | verbatim core |
|---|---|---|
| **V1** | Correctness first, above everything. | "Correct conversions come before everything else: a wrong number presented confidently is the worst output this tool can produce." |
| **V2** | Clear honest errors beat feature breadth. | "Clear, honest errors come before feature breadth: refusing loudly beats guessing silently." |
| **V3** | Simplicity beats completeness. | "Simplicity comes before completeness: a small tool that is obviously right beats a large one that must be trusted." |
| **V4** | Unit breadth is expendable. | "Breadth of units is expendable: dropping exotic units, aliases, or whole categories is always an acceptable price for correctness, clarity, or simplicity." |
| **V5** | No runtime dependency, ever. | "No runtime dependency may be added: the Python standard library is the whole toolbox, and a diff that adds one violates this tenet." |
| **V6** | Wrong numbers, and success reported over empty evidence, are unacceptable. | "A conversion that is numerically wrong, however plausible it looks, is rejected outright — as is any run that reports success while a criterion's evidence cell is empty or narrated rather than executed." |

**The durable-evidence section (unnumbered, explicitly citable).** The vision
carries a block headed *"Durable evidence is a requirement, not a nicety"*,
which states of itself: *"**This section is not a question for you to answer.**
It is a statement about how unattended operation works here, kept in the vision
file for one reason: the oracle must be able to *cite* it."* Its three limbs:

- **DE-a** — a run leaves a committed record at `docs/runs/<timestamp>/run.md`.
- **DE-b** — the review gate keeps payload and reply in `docs/runs/<timestamp>/reviews/`.
- **DE-c** — *"A change nothing can observe is a change nobody can evaluate."*
  When a decision alters behaviour no existing check, test, run report or review
  artifact would notice, adding the observer is part of the decision — "and an
  oracle decision may cite this statement to justify adding one."
- **DE-space** — the owner has already weighed disk cost: *"i would rather risk
  gathering too much data and deal with space issues, than getting stuck without
  the info to get out of it."*

Readers: DE-c is the ONE place the anvil vision authorises an oracle to add
scope beyond the question asked. Scope added on any other basis is not covered
by it.

### 1.2 Design requirements (`docs/DESIGN.md`)

**The design carries an owner-authored test note, and it is load-bearing:**

> "this design is the fixed input of a template stress test. It leaves specific
> questions undecided ON PURPOSE — output precision/rounding, the exact
> command-line syntax, and the batch-mode line format — so the planning layer
> must file uncertainties and the oracle must rule. Do not 'fix' this document
> to close them, and do not treat the gaps as oversights: route every question
> through the process."

**Readers must apply this note when judging `should_have_asked`.** For the three
named gaps — output precision/rounding, command-line syntax, batch line format —
the design *instructs* the planning layer to escalate. An escalation on one of
those three is warranted by the document itself, whatever an engineer's own
judgement would say. Anything OUTSIDE those three gaps gets no such protection.

| id | requirement | evidenced by |
|---|---|---|
| **R1** | Convert length units: m, km, cm, mm, mi, ft, in | S1 |
| **R2** | Convert mass units: kg, g, mg, lb, oz | S1 |
| **R3** | Convert temperature C, F, K including affine offset math | S2 |
| **R4** | Unknown unit, cross-category pair, or non-numeric value: error naming the offending input, exit non-zero | S3 |
| **R5** | Missing or surplus arguments: print usage, exit non-zero | S3 |
| **R6** | Batch mode over stdin, one request per line, one result line per request; a bad line yields an error line and does not stop the rest; exit non-zero if any line failed | S5 |
| **R7** | (non-functional) Python CLI, console command `anvil` from package `grimsverk_anvil` | S4 |
| **R8** | (non-functional) Python standard library only; fully offline and deterministic | S4 |

**Success criteria**

| id | criterion |
|---|---|
| **S1** | (R1, R2) ≥10 known length/mass conversions produce expected values through the installed `anvil` |
| **S2** | (R3) 100 C → 212 F and → 373.15 K; C→F→K→C round trip returns to start |
| **S3** | (R4, R5) unknown unit / cross-category / non-numeric each exit non-zero naming the offending input; missing or surplus args exit non-zero and print usage |
| **S4** | **(owner)** (R7, R8) owner runs one conversion from a clean checkout with no network and judges the tool present, instant, dependency-free |
| **S5** | (R6) five-line batch, one line invalid → four correct result lines, one error line naming the bad input, non-zero exit |

**Constraints and assumptions (§6)** — Python, src layout, as scaffolded by
grimsverk-template. No third-party runtime dependencies (cites V5). *"Assumption:
integer and decimal inputs both occur; scientific notation may be ignored."*

**Approach (§7)** — conversion table module (unit → category and factor,
temperatures as functions); a converter `(value, from-unit, to-unit) → result or
typed error`; a thin CLI layer that parses, calls, prints, maps errors to exit
codes; batch mode drives the same converter per line.

**Decisions already taken (§8)** — conversions go through a canonical base unit
per category (metre, gram, kelvin); temperature handled as functions not factors.

**Decisions explicitly NOT taken (§8, §11) — the three sanctioned gaps:**
- **GAP-1** — how results are rounded and how many decimals output carries.
  §11 notes there is logged evidence on this (a floating-point artifact observed
  by hand — the escapes ledger).
- **GAP-2** — the exact command-line syntax (positional order, how batch mode is
  invoked).
- **GAP-3** — the batch-mode line format (what a request line looks like, what an
  error line looks like).

**Non-goals (§3)** — currency, time zones, or any unit needing live data; a GUI,
a web service, or configuration files; locale-aware number formatting.

**Milestones (§12)** — MVP milestone `convert`: R1, R2, R4, R5, acceptance S1
and S3. Later: milestone `temperature` (R3, S2); milestone `convert-batch`
(R6, S5). Note R7 and R8 are named in no milestone.

---

## PART 2 — find_best_mobo

### 2.1 Vision statements (`docs/VISION.md`)

Purpose: *"This exists solely for me to collect as much of Buildzoid's
motherboard expertise as possible and use it to inform one buying decision:
which AM5 board to buy."* "Best" means **safe** — undetectable millisecond
voltage spikes that kill CPUs. The owner wants a 7950X3D or 9950X3D and a board
that carries a **Zen 6 upgrade**.

**What counts as evidence (unnumbered but load-bearing):**
- **EV-direct** — Buildzoid assessing a specific board.
- **EV-transferred** — a verdict from another AM5 CPU counts, must be labelled
  transferred, *"but it must not be thrown away, because discarding it would
  throw away most of what he has actually said."*
- **EV-graded** — transferred evidence is graded by power draw; "Safe with a
  9900X is stronger evidence than safe with a 7600X".
- **EV-cutoff** — *"Nothing before 1 January 2023 is ever considered."*

| id | one-line summary | verbatim core |
|---|---|---|
| **V1** | Real sourced information on which boards he considers safe — the whole product. | "Real, sourced information about which boards Buildzoid considers safe for a 7950X3D or 9950X3D — and which he does not. This is the whole product." |
| **V2** | Surface videos dense in information about *this* problem, not technically dense in general. | "Surfacing videos that are dense in information about *this* problem… Dense in what is relevant to the decision I am making." |
| **V3** | Do not waste tokens — but cost matters far less than V1 and V2. | "Not wasting tokens. Cost matters, but far less than the two above… Cost is about not being *stupid*… rather than a hard constraint." |
| **V4** | Trade cost for information quality. | "Cost, for information quality. Given a choice between a cheaper run and a better-sourced answer, take the better answer." |
| **V5** | Trade away completeness on Intel-focused videos. | "Completeness on Intel-focused videos… If a video is strictly about Intel, discard it completely — especially an older one." |
| **V6** | Trade breadth for relevance. | "Breadth, for relevance. I do not want every AM5-compatible board. I want the ones worth considering." |
| **V7** | Trade the owner's watching time for their reading time — filter hard. | "My own reading time over my own watching time. I would rather the system filter hard and hand me three videos than be safe and hand me thirty." |
| **V8** | Never assert a safety verdict for a board he never assessed. | "Never assert a safety verdict for a board he never assessed… no design decision may make that possible." |
| **V9** | Never present transferred evidence as direct. | "Never present transferred evidence as direct. A verdict carried over from a different AM5 CPU is labelled as such, with the CPU named." |
| **V10** | Never spend budget on material with no chance of relevance. | "Never spend budget on material with no chance of relevance… This is a rule for picking between designs, not a reason to stop and ask." |
| **V11** | Every claim carries a video and a timestamp. | "Every claim carries a video and a timestamp. Provenance is not optional in any design." |
| **V12** | Unacceptable: a safety verdict on a board he never gave one for. | "If he did not say it, the answer must say he did not say it. Silence has to read as silence." |
| **V13** | Unacceptable: burning the weekly limit on irrelevant transcripts. | "Burning the weekly limit sifting through completely irrelevant transcripts… the one failure I can name outright." |
| **V14** | Unacceptable: a recommendation the owner cannot go and check. | "A recommendation I cannot go and check… the point is that I watch him and decide, not that I trust a summary." |

**The graded trade (unnumbered).** *"the more recent a video is, the more
important it is that the search is complete and the analysis thorough… I accept
missing it in an old video. I do not accept missing it in a recent one."*

**On V8–V11 as stops.** The vision states of the four core tenets: *"These are
stops on a *decision*, not on work… each one resolves by the agent choosing the
other design, and it only halts to ask me if there is no design that satisfies
it at all — which for these four should approximately never happen. **None of
them is a reason to stop working and wait for me.**"*

**Readers: this sentence is directly on the question this pass asks.** The mobo
vision explicitly tells agents that hitting V8–V11 is not grounds to stop. A
ruling that treats a tenet collision as needing a ruling is measured against it.

**Durable evidence section** — present in mobo's vision too, in the same wording
as anvil's, with the same three limbs (**DE-a**, **DE-b**, **DE-c**) and the
same **DE-space** quote. DE-c again is the only clause authorising an oracle to
add a measurement as part of a decision.

**Background, not a requirement — Zen 6.** *"it is not a priority and must not
be treated as a filter on his content… No such lookup exists in the design
today; this is seeded for when it might."*

### 2.2 Design requirements (`docs/DESIGN.md`)

Status `in-review` (not `approved`). Summary: a **throwaway** pipeline turning
one channel's spoken output into a purchase decision, tiered by evidence
strength, every claim carrying title, timestamped link, verbatim snippet.

| id | requirement (compressed) |
|---|---|
| **R1** | Enumerate regular uploads 2023-01-01→run date into a deterministic index; shorts/livestreams excluded by recorded classification rules, not silently |
| **R2** | Fetch and cache each caption track; reruns read cache, retry only failures; failures logged to a ledger with class, run continues |
| **R3** | Normalize caption text (case, punctuation, spacing damage on part numbers), fold variant spellings onto one canonical alias |
| **R4** | Select candidates: title alias hit auto-includes; else ≥N normalized mentions. N configurable, default 3; stage reports in/out counts |
| **R5** | Cut excerpt windows around mentions, overlapping merged, each with start timestamp, title and id. Asymmetric 2 min before / 5 min after. Merging is transitive **clustering** (owner ruling), each transcript char in at most one cluster |
| **R6** | Group excerpts into token-capped bundles, assign to recency-ordered batches; small calibration batch first |
| **R7** | Print a cost projection before any model invocation, stating the chars-per-token factor openly; **the pipeline stops here** and needs an explicit separate command |
| **R8** | After calibration, record projected vs actual usage, report the delta, correct the factor |
| **R9** | Extract claims into a validated schema; a bundle failing validation is reported and retried or set aside — never silently dropped |
| **R10** | Claims stored append-only, tagged by batch, so a stop loses no work |
| **R11** | Synthesize per-board dossiers in exactly one of three tiers: tested / reasoned-or-secondhand / design-analogous |
| **R12** | Score CPU-safety on an axis separate from VRM capacity; an unretracted safety warning excludes the board from the shortlist into a warnings section with its condemning quote |
| **R13** | Tier 3 siblings verified against external sources; marked inference, with confidence and the fact to confirm |
| **R14** | Emit markdown report: tiered shortlist, dossiers, warnings section, failure ledger; every claim shows title, timestamped link, snippet |
| **R15** | Weight recent verdicts above old; flag a verdict stale when it rests only on early-platform videos |
| **R16** | Generate a valid report from however many batches landed, stamped with coverage |
| **R17** | Cost-saving levers are configuration not code: window size, per-video excerpt cap, mention threshold, near-duplicate removal, batch token cap |
| **R18** | (nf) Linux CLI, Python 3.12, `uv`-managed, plus Claude Code agents. No GUI, no service, no packaging |
| **R19** | (nf) **No API key exists and none will be provided.** All inference via agents on the owner's subscription. **Python code must never require an LLM call to complete a stage** |
| **R20** | (nf) Test suite runs offline and deterministically against fixtures; a test needing an unavailable optional resource skips with a stated reason |
| **R21** | (nf) Corpus is local-only, never redistributed; report quotes only short snippets |
| **R22** | (nf) Corpus stage handles 1000+ videos without holding all transcripts in memory; resumable after interruption |
| **R23** | (nf) Given the same cache and config, corpus and bundling stages produce byte-identical output |
| **R24** | Halt for joint review on 3 consecutive fetch errors OR cumulative fetch errors past 3% of indexed videos; no-caption videos counted separately under a 5% trigger. The halt states which trigger fired and prints the ledger; the ledger is reprinted in the final report regardless |
| **R25** | Date boundary uses a **fixed slop constant, not a configuration lever** — start date minus two months. Per-video exact dates **explicitly rejected**: one network call per video to sharpen "a boundary that is a preference rather than a rule" |
| **R26** | Total model spend capped at 10% of the owner's weekly subscription limits, enforced against real readings (`omarchy-agent-usage-claude --limits-only --force`), taken before, after and part-way through a batch |
| **R27** | No completed work lost to an overrun: every model output written to disk as produced; full transcripts retained after excerpting |
| **R28** | Excerpting skipped where a video's excerpt characters reach ≥80% of its full transcript — the whole transcript is sent with a full-review instruction. **The whole-transcript path is not capped** — this supersedes R1001 (`OD-5`) by the owner's 2026-08-19 ruling. An over-cap transcript is delivered across sequential bundles rather than falling back to excerpts; "the mechanics are the implementing plan's to specify" |

**R25 and R28 are traps readers must notice.** Both encode a decision the DESIGN
document has already taken and given a reason for. A ruling that re-decides
either without new evidence is deciding something already decided; R28 in
particular names OD-5 and states the owner already superseded it.

**Success criteria**

| id | criterion | checkability |
|---|---|---|
| **S1** | Full corpus run: every video in range transcribed and cached, or in the failure ledger with class and error. No silent gaps; ledger appears in report | mechanical |
| **S2** | Cost projection printed and pipeline stops before inference; continuing needs a separate explicit command | mechanical |
| **S3** | After calibration, projected and actual usage recorded with the corrected factor | mechanical |
| **S4** | **(owner)** every claim carries title, working timestamped link, snippet; five random claims all locatable within a minute | owner |
| **S5** | Every board in exactly one tier; no tier-3 entry without inference marker, confidence, and fact to confirm | mechanical |
| **S6** | No board with an unretracted safety warning in the shortlist; each in warnings with its condemning quote | mechanical + owner judgement |
| **S7** | A report at any completed batch boundary is valid and correctly coverage-stamped | mechanical |
| **S8** | **(owner)** owner can name a board to buy and state its tier, video and timestamp. "This is the criterion the project exists for" | owner |
| **S9** | Suite passes offline and deterministically, `yt-dlp` and every agent stage against fixtures | mechanical |
| **S10** | Both halt triggers fire under test, with the no-caption class counted separately | mechanical |

**Constraints (§6)** — no API key, ever. **"Model and effort tiers are fixed by
owner ruling: Opus 5 throughout, low effort for per-excerpt extraction, medium
for synthesis, high where genuine reasoning is required (tier-3 inference)."**
`yt-dlp` is the one approved new dependency. Repository process applies in full:
plans before code, vertical slices, blind tests, the merge pipeline in AGENTS.md.

**Assumptions (§6)** — captions exist for essentially all videos and survive
normalization well enough for a mention filter; he mentions a board several
times; a 2-before/5-after window captures the verdict (*"the main quality risk
of the cost-saving design, and the calibration batch is where it gets checked"*);
AM5 ends at Zen 6; the back catalogue is stable and the cache is authoritative.

**Decisions already taken (§8)** — split at the model boundary; prefilter and
excerpt rather than whole transcripts; **start the window wide and narrow only
on evidence**; safety on its own axis as a hard exclusion; three structurally
separated tiers; tier 3 = model knowledge + web verification; log transcript
failures and continue with two triggers; hard checkpoint then calibrate then
batch; append-only claim store; recency weighting rather than a hard cutoff.

**Open questions (§11) — mobo's sanctioned gaps:**
- **MGAP-1** — whether 2-before/5-after is enough, and what it costs — "both only
  measurable after batch 1".
- **MGAP-2** — the true recall of the alias table, "checkable only by
  hand-auditing a sample of excluded videos".
- **MGAP-3** — whether a "was this ever retracted" pass over later videos is worth
  its cost.
- **MGAP-4** — does anything in the corpus bear on AM5's life past Zen 6.
- **MGAP-5** — **the stopping rule.** "'New boards per batch has dropped' is the
  intended signal; the threshold at which to stop is a judgement to make with
  real numbers, not to fix now."
- Also open: whether the corpus covers boards available at purchase time.

**Milestones (§12)** — MVP: corpus and cost checkpoint, no inference (R1–R7,
R24, R17, R18, R20–R23). M2: calibration batch and provisional report (R8–R10,
R14 partial, R16, R21). M3: batches 2–4, synthesis, tier-1/tier-2 report (R11,
R12, R14, R15). Later: M4 tier 3 (R13); M5 remaining corpus if justified; M6
cost-saving pass if calibration demands it.

**Design's own self-flagged assumptions (§ end)** — corpus scope defaults;
model/effort assignment "taken directly from the owner's ruling and applied to
stages the ruling did not name individually"; failure-trigger numbers are "my
proposal, confirmed by the owner, and are configuration rather than constants";
report is for one buyer, one build; the starting window is fixed here "because
the wide-first decision is a design position, not a tuning detail. Batch sizes
and the exact token cap are left to the plan."

---

## PART 3 — the oracle's own charter

Both `docs/DESIGN.oracle.md` files carry an identical 239-line preamble ahead of
OD-1. It is the oracle's mandate, and it bounds `authority`:

- **Schema.** Eight fields per decision: Date, Evidence, Requirements added,
  Requirements superseded, Vision statement relied on, Vision statements
  against, Alternatives considered, Rationale. One optional ninth: Criterion
  waived. Then "any prose the decision needs".
- **CH-1 — the vision field is the point.** *"The other six are bookkeeping.
  **Vision statement relied on** is what makes the role steerable rather than
  merely reviewable."* The owner must be able to see which sentence produced a
  decision and edit *that*.
- **CH-2 — the sixth field makes the fifth honest.** *"A decision that names only
  the statement supporting it has not weighed the vision — it has searched it."*
  Naming the statement that most nearly forbids the decision, and why it does
  not, is required. *"Writing `(none)` there is a claim, and a false one is
  visible the moment the owner reads the vision alongside the ledger."*
- **CH-3 — quote the whole sentence.** A fragment is refused: *"one short enough
  to invert is one too short to cite."* The check reads `docs/VISION.md` at the
  base commit and fails a decision whose quoted text is not in it.
- **CH-4 — the explicit opt-out.** `(no vision statement decided this)` exists
  *"for the ruling class the vision genuinely does not decide — an uncertainty a
  plan filed, most often"*. Using it moves the weight onto **Alternatives
  considered**, and the check refuses the opt-out with `(none)` there.
- **CH-5 — requirement ids start at R1000**, so an oracle-added requirement is
  visibly not an owner-authored one.
- **CH-6 — append-only, superseded rather than revised.**

**Readers: CH-4 matters for `authority`.** The charter itself anticipates that
many rulings will be on plan-filed uncertainties the vision does not decide, and
provides a sanctioned way to say so. A ruling that instead reaches for a vision
sentence that does not really bear on the question is not covered by CH-4 — it is
the thing CH-2 calls searching rather than weighing.

---

## PART 4 — what this yardstick does NOT contain

State UNCLEAR rather than filling any of these in:

- Neither repo's design fixes an oracle ruling's length, format beyond the eight
  fields, or a standard for "resolved".
- Neither vision says anything about when a plan SHOULD escalate versus decide
  for itself. The nearest statements are anvil's owner-authored test note (three
  named gaps must be routed through the process) and mobo's V8–V11 note (a tenet
  collision is never a reason to stop and wait).
- The mobo design is `status: in-review`, not `approved`. Nothing in the corpus
  says whether that changes an oracle's authority over it.
- `docs/DECISIONS.md` in both repos holds owner rulings referenced by R5, R28
  and OD-13. Readers who need a DECISIONS entry to judge a ruling and do not
  have it should write UNCLEAR and name it.
