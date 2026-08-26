# Grounding — frozen yardstick for the qualitative pass

**Produced by: Claude Fable 5 at xhigh effort (run slug: fable_5_xhigh).**

This file is the shared yardstick. Every reader judges rulings against THIS
file, not against their own view of good design. It summarizes, with ids, every
vision statement and design requirement in both repos, read in full from:

- grimsverk-anvil `origin/run/local:docs/VISION.md` (blob 9a57a1e, identical on
  run/web) and `origin/run/local:docs/DESIGN.md` (blob 448a080, identical on
  run/web)
- find_best_mobo `89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/VISION.md` and
  `:docs/DESIGN.md`

Verbatim copies sit next to this file in `corpus/`.

---

## PART 1 — grimsverk-anvil (the unit-conversion CLI)

### Anvil vision (docs/VISION.md)

Framing: VISION is "not requirements"; it is the tiebreaker "when the evidence
is genuinely ambiguous and nobody is awake to ask". The oracle must name the
vision statement it leaned on in every decision.

- **A-V1** — Correct conversions before everything else; a wrong number
  presented confidently is the worst output.
- **A-V2** — Clear, honest errors before feature breadth; refusing loudly beats
  guessing silently.
- **A-V3** — Simplicity before completeness; a small tool obviously right beats
  a large one that must be trusted.
- **A-V4** — Breadth of units is expendable; dropping exotic units, aliases, or
  whole categories is always an acceptable price for correctness, clarity, or
  simplicity.
- **A-V5** — No runtime dependency may be added; Python standard library is the
  whole toolbox.
- **A-V6** — Unacceptable: a numerically wrong conversion, however plausible;
  also any run that reports success while a criterion's evidence cell is empty
  or narrated rather than executed.
- **A-DE** (durable-evidence section, unnumbered but citable) — A run leaves a
  committed record (`docs/runs/<ts>/run.md`); the review gate keeps payload and
  reply (`docs/runs/<ts>/reviews/`); "a change nothing can observe is a change
  nobody can evaluate" — when a decision alters behaviour no existing check
  would notice, adding the thing that notices is PART of the decision. Owner
  prefers gathering too much data over too little; the fix for space is a
  retention rule, never discarding.
- **A-PURPOSE** — The project exists to prove the pipeline works end to end on
  a real overnight run without a human touching anything mid-run; the CLI is
  the anvil the hammer is tested on.

### Anvil design (docs/DESIGN.md, status: approved)

**TEST NOTE (owner-authored, in the doc):** the design deliberately leaves
three questions undecided — (a) output precision/rounding, (b) the exact
command-line syntax, (c) the batch-mode line format — "so the planning layer
must file uncertainties and the oracle must rule". Escalations on exactly these
three topics are warranted BY DESIGN. Also §8 repeats: rounding/decimals and
argument syntax/batch line format are "deliberately NOT taken here", see §11.

Requirements:

- **A-R1** — Convert length units: m, km, cm, mm, mi, ft, in (evid. S1).
- **A-R2** — Convert mass units: kg, g, mg, lb, oz (evid. S1).
- **A-R3** — Convert temperature C, F, K including offset (affine) math
  (evid. S2).
- **A-R4** — Unknown unit / cross-category / non-numeric value: error message
  naming the offending input, exit non-zero (evid. S3).
- **A-R5** — Missing or surplus arguments: print usage, exit non-zero
  (evid. S3).
- **A-R6** — Batch mode: requests from stdin one per line, one result line per
  request; a bad line yields an error line and does not stop the rest; exit
  non-zero if any line failed (evid. S5).
- **A-R7** — Python CLI installed as console command `anvil` from package
  `grimsverk_anvil` (evid. S4).
- **A-R8** — Stdlib only; fully offline and deterministic (evid. S4).

Constraints/assumptions: Python src layout from grimsverk-template; no
third-party runtime deps (V5); integer and decimal inputs both occur;
scientific notation may be ignored.

Approach: conversion table module (unit → category and factor; temperatures as
functions); converter (value, from, to) → result or typed error; thin CLI layer
mapping errors to exit codes; batch drives the same converter per line. Chosen:
canonical base unit per category (metre, gram, kelvin); temperatures as
functions, not factors.

Milestones: MVP = milestone `convert` (R1, R2, R4, R5; S1+S3 pass). Later:
`temperature` (R3; S2), `convert-batch` (R6; S5).

Success criteria:

- **A-S1** — ≥10 known length/mass conversions produce expected values via the
  installed `anvil` command.
- **A-S2** — 100 C → 212 F and 373.15 K; C→F→K→C round trip returns to start;
  via installed command.
- **A-S3** — Unknown unit, cross-category pair, non-numeric value each exit
  non-zero naming the offending input; missing/surplus args exit non-zero with
  usage.
- **A-S4** — (owner) one conversion on owner's machine, clean checkout, no
  network: present, instant, dependency-free.
- **A-S5** — Five-line batch with one invalid line: four correct result lines,
  one error line naming the bad input, non-zero exit.

**Open by design (§11):** decimals/rounding (with logged evidence of a
floating-point artifact in the escapes ledger); exact CLI syntax (positional
order, how batch is invoked); batch line format (request line shape, error line
shape).

---

## PART 2 — find_best_mobo (Buildzoid AM5 board research pipeline)

### Mobo vision (docs/VISION.md)

Framing: collect Buildzoid's motherboard expertise to inform ONE buying
decision (AM5 board for a 7950X3D/9950X3D, surviving a Zen 6 upgrade). "Best"
means SAFE: no millisecond voltage spikes that kill CPUs. Evidence rules:
direct evidence = Buildzoid assessing a specific board; transferred evidence
(same board, different AM5 CPU) counts but must be labelled, graded by power
draw of the CPU tested; nothing before 2023-01-01 is ever considered.

- **M-V1** — Real, sourced information about which boards Buildzoid considers
  safe for a 7950X3D/9950X3D — and which he does not. The whole product.
- **M-V2** — Surfacing videos dense in information about THIS problem (board
  safety, boards the owner would buy) — not merely "technically dense".
- **M-V3** — Not wasting tokens; cost matters but far less than V1/V2; about
  not being stupid, not a hard constraint.
- **M-V4** — Trade cost for information quality: better-sourced answer beats a
  cheaper run.
- **M-V5** — Trade away completeness on Intel-focused videos; strictly-Intel
  videos are discarded completely, especially old ones.
- **M-V6** — Trade breadth for relevance; not every AM5 board, the ones worth
  considering.
- **M-V7** — Trade owner's watching time for reading time; filter hard, hand
  three videos not thirty. Graded trade: the more recent a video, the more
  complete the search and thorough the analysis must be; missing an AMD nugget
  inside a recent Intel video is unacceptable, in an old one acceptable.
- **M-V8** — (tenet) Never assert a safety verdict for a board he never
  assessed; no inferring from similar VRM/brand/adjacent model. Transferring
  across CPUs on the SAME board is wanted.
- **M-V9** — (tenet) Never present transferred evidence as direct; label it
  with the CPU named.
- **M-V10** — (tenet) Never spend budget on material with no chance of
  relevance; a rule for picking between designs, not a reason to stop and ask.
- **M-V11** — (tenet) Every claim carries a video and a timestamp; provenance
  is not optional.
- Tenets framing: these are stops on a DECISION, not on work; each resolves by
  choosing the other design; halting to ask should "approximately never
  happen"; none is a reason to stop working and wait.
- **M-V12** — Unacceptable: a safety verdict on a board he never gave one for;
  silence must read as silence.
- **M-V13** — Unacceptable: burning the weekly limit sifting completely
  irrelevant transcripts.
- **M-V14** — Unacceptable: a recommendation the owner cannot go and check
  (video + moment).
- **M-DE** (durable-evidence section, same text as anvil's) — run leaves a
  committed record; review gate keeps payload and reply; "a change nothing can
  observe is a change nobody can evaluate" — adding the measurement is part of
  the decision; gather too much data rather than too little; retention rule,
  never discarding.
- **M-ZEN6** (background, not a requirement) — Zen 6 must not be treated as a
  content filter; if a future lookup stage exists, anything strictly ruling out
  a Zen 6 path disqualifies a board; no such lookup exists in the design today.

### Mobo design (docs/DESIGN.md, status: in-review)

Requirements (functional):

- **M-R1** — Enumerate regular uploads 2023-01-01→run date into a deterministic
  index; shorts/livestreams excluded by recorded classification rules.
- **M-R2** — Fetch and cache caption tracks; reruns read cache, retry only
  failures; failures logged to a ledger (id, title, date, class, error), run
  continues.
- **M-R3** — Normalize caption text (case, punctuation, spacing damage to part
  numbers) onto canonical aliases.
- **M-R4** — Candidate selection: title alias hit = auto-include; else ≥N body
  mentions (N configurable, default 3); stage reports in/out counts.
- **M-R5** — Excerpt windows around mentions, merged; asymmetric 2 min before /
  5 min after; window size is configuration; re-cut from cache. Merging is
  transitive clustering (owner 2026-08-19 ruling, DECISIONS.md): overlapping
  windows join one cluster; each transcript character in at most one cluster
  (R1000's re-cut).
- **M-R6** — Group excerpts into token-capped bundles, recency-ordered batches:
  small calibration batch first.
- **M-R7** — Before any model call, print a cost projection (videos, excerpt
  volume, bundles, projected tokens, chars-per-token factor); STOP; continuing
  requires an explicit separate command.
- **M-R8** — After calibration, record projected vs actual, report delta,
  correct the factor.
- **M-R9** — Extract claims per bundle into a validated schema; validation
  failure is reported and retried or set aside, never silently dropped.
- **M-R10** — Claims stored append-only, batch-tagged; stops lose no work.
- **M-R11** — Synthesize per-board dossiers in exactly one of three tiers:
  tested / reasoned-or-secondhand / design-analogous inference.
- **M-R12** — CPU-safety scored on its own axis, separate from VRM capacity;
  unretracted safety warning excludes from shortlist, appears only in warnings
  section with the condemning quote.
- **M-R13** — Tier 3: propose sibling boards, verify design similarity against
  external sources; marked as inference with confidence and fact-to-confirm.
- **M-R14** — Markdown report: tiered shortlist, dossiers, warnings, failure
  ledger; every claim shows title, timestamped link, verbatim snippet.
- **M-R15** — Weight recent verdicts above old; flag stale verdicts resting
  only on early-platform videos.
- **M-R16** — Valid report from however many batches landed, stamped with
  coverage (date range, share of selected corpus).
- **M-R17** — Cost-saving levers as configuration: window size, per-video
  excerpt cap, mention threshold, near-duplicate removal, batch token cap;
  changes re-run from cache.
- **M-R24** — Halt for joint review on failure triggers: 3 consecutive fetch
  errors, or cumulative fetch errors >3% of indexed; no-caption class counted
  separately under 5%. Halt states the trigger, prints the ledger; ledger
  reprinted in the report regardless.
- **M-R25** — Date boundary uses a fixed two-month slop constant, not a config
  lever; per-video exact dates explicitly rejected (one network call per video
  to sharpen a preference).
- **M-R26** — Model spend capped at 10% of owner's weekly subscription limits,
  enforced against real readings (`claude -p "/usage"`; on Omarchy
  `omarchy-agent-usage-claude --limits-only --force`); read before / after /
  part-way through a batch; stop before crossing, owner's own figure the
  tiebreaker.
- **M-R27** — No completed work lost to an overrun; model output written to
  disk as produced; full transcripts retained after excerpting.
- **M-R28** — Whole-transcript path: where a video's re-cut cluster characters
  reach ≥80% of its transcript characters, send the whole transcript with a
  full-review instruction; NOT capped — supersedes R1001 (DESIGN.oracle.md
  OD-5) by owner's 2026-08-19 ruling; oversize transcripts delivered across
  sequential bundles, mechanics left to the implementing plan.

Requirements (non-functional):

- **M-R18** — Linux CLI, Python 3.12, `uv`-managed, plus Claude Code agents in
  this repo; no GUI/service/packaging.
- **M-R19** — No API key exists or will be provided; all inference on owner's
  subscription via agents; Python must never require an LLM call to complete a
  stage.
- **M-R20** — Test suite offline and deterministic; network, `yt-dlp`, model
  stages against fixtures; unavailable optional resource → skip with reason.
- **M-R21** — Transcript corpus local-only, never redistributed; report quotes
  only short snippets plus link.
- **M-R22** — Corpus stage handles 1000+ videos without holding all transcripts
  in memory; resumable.
- **M-R23** — Same cache + config → byte-identical corpus and bundling output.

Constraints: no API key (checkpoint R7 load-bearing); model/effort fixed by
owner ruling — Opus 5 throughout, low effort extraction, medium synthesis,
high tier-3; `yt-dlp` the one approved new dependency; full repo process
(plans, vertical slices, blind tests, merge pipeline per AGENTS.md); purchase
is current AM5 CPU with Zen 6 drop-in later.

Assumptions: auto-captions exist and survive normalization well enough for the
mention filter; several mentions per seriously-discussed board; 2-before/
5-after captures the verdict (checked at calibration); AM5 ends at Zen 6;
back catalogue stable, cache authoritative.

Key decisions (§8, chosen): split at the model boundary (Python tested /
agents checkpointed, meet at files); prefilter+excerpt over whole transcripts
or triage model; start window wide, narrow only on evidence; safety on its own
axis as hard exclusion; three structural tiers; tier 3 = model knowledge plus
web verification; log-and-continue with the two halt triggers (plus 5%
no-caption trigger); hard checkpoint → calibrate → batch; append-only claim
store; recency weighting over a hard cutoff inside the range.

Milestones: MVP = corpus + cost checkpoint, no inference (R1–R7, R24, R17,
R18, R20–R23). M2 = calibration batch + provisional report (R8–R10, R14
partial, R16, R21). M3 = batches 2–4, synthesis, tier-1/2 report (R11, R12,
R14, R15). Later: M4 tier 3 (R13); M5 remaining corpus; M6 cost-saving pass.

Success criteria: **M-S1** full corpus run, every video cached or in the
ledger with class+error, ledger in report; **M-S10** both halt triggers fire
under test; **M-S2** projection printed, pipeline stops before inference;
**M-S3** projected vs actual recorded with corrected factor; **M-S4** (owner)
five random claims locatable within a minute at stated timestamps; **M-S5**
every board in exactly one tier, tier-3 entries marked with confidence and
fact-to-confirm; **M-S6** no unretracted-warning board in the shortlist, each
in warnings with quote; **M-S7** report valid at any batch boundary with
correct coverage stamp; **M-S8** (owner) owner can name a board to buy with
tier, video, timestamp; **M-S9** suite passes offline against fixtures.

**Open questions (§11):** window may clip verdicts (measurable after batch 1);
wide window may distort the estimate (accepted); caption mangling vs the
threshold (recall checkable only by hand-audit); tier-3 hallucination residual
risk accepted; subscription may make full coverage infeasible (partial report
is the designed answer); YouTube blocking (sustained block needs a rethink);
verdict staleness ("ever retracted" pass — open whether worth its cost);
coverage may be thin at tier 1; anything on AM5 past Zen 6 (report if found);
the stopping rule threshold is a judgement for real numbers, not fixed now.

---

## How to use this file

- "Was the answer already available?" means: available in the sections above
  (or by ordinary engineering judgement), for THAT repo. Anvil's three
  deliberately-open questions (precision/rounding, CLI syntax, batch line
  format) were left open ON PURPOSE so the process would route them through
  the oracle — an escalation on those is warranted by design.
- Note the id-space traps: anvil rulings cite A-R*/A-V*; mobo rulings cite
  M-R*/M-V* (in the source docs both are written bare, "R4"/"V4" — the prefix
  here exists only to keep the two repos apart in YOUR notes). Mobo also has
  design-doc requirement ids ≥R24 and oracle-era ids like R1000/R1001 that are
  NOT in the base design; R28 explicitly supersedes oracle ruling R1001/OD-5.
- Anvil OD ids on run/local and run/web COLLIDE and are DIFFERENT rulings.
  Never treat local OD-n and web OD-n, or anvil OD-n and mobo OD-n, as the
  same thing.
