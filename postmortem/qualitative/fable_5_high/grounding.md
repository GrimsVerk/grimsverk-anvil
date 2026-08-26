# Grounding — frozen yardstick for all readers

Produced by: Claude Fable 5, effort high (run slug: fable_5_high).
Sources read in full:
- anvil: `git show run/local:docs/VISION.md` and `git show run/local:docs/DESIGN.md`
  (blob hashes identical on run/local and origin/run/web for both files).
- mobo: `git -C ../find_best_mobo show 89351d7…:docs/VISION.md` and `…:docs/DESIGN.md`.

This file lists every vision statement and design requirement with its id and a
one-line summary. Readers judge rulings against THIS file, not their own taste.

---

## grimsverk-anvil — VISION.md

Preamble (unnumbered): VISION is the tiebreaker when two reasonable designs
disagree; DESIGN says what gets built. The oracle must name the vision
statement it leaned on in every decision. Owner edits statements, not decisions.

- **V1** — Correct conversions before everything else; a confidently wrong number is the worst output.
- **V2** — Clear, honest errors before feature breadth; refuse loudly rather than guess silently.
- **V3** — Simplicity before completeness; small and obviously right beats large and trusted.
- **V4** — Breadth of units is expendable; dropping units/aliases/categories is always an acceptable price for correctness, clarity, or simplicity.
- **V5** — No runtime dependency may be added; Python standard library is the whole toolbox.
- **Durable-evidence section** (unnumbered, citable): every run leaves a committed record (`docs/runs/<ts>/run.md`); the review gate keeps payload+reply; a change nothing can observe requires adding the thing that observes it as part of the decision; owner prefers gathering too much data over too little; the fix for space is a retention rule, never discarding.
- **V6** — A numerically wrong conversion is rejected outright, as is any run reporting success while a criterion's evidence cell is empty or narrated rather than executed.

## grimsverk-anvil — DESIGN.md

Owner-authored TEST NOTE (comment at top): the design DELIBERATELY leaves three
questions undecided — output precision/rounding, exact CLI syntax, and the
batch-mode line format — so planning must file uncertainties and the oracle
must rule. Agents must not "fix" the doc to close them.

Summary: `anvil` converts a number between length/mass/temperature units, one
conversion per invocation or batch via stdin; offline; stdlib only.

Goals: correct conversions in three categories; one-shot and batch; loud
helpful failure; dependency-free. Non-goals: currency/timezones/live-data
units; GUI/web service/config files; locale-aware number formatting.

Requirements:
- **R1** — Length units: m, km, cm, mm, mi, ft, in. (S1)
- **R2** — Mass units: kg, g, mg, lb, oz. (S1)
- **R3** — Temperature C, F, K with affine offset math. (S2)
- **R4** — Unknown unit, cross-category pair, or non-numeric value: error naming the offending input, exit non-zero. (S3)
- **R5** — Missing or surplus arguments: print usage, exit non-zero. (S3)
- **R6** — Batch mode from stdin, one request per line, one result line per request; a bad line yields an error line and does not stop the rest; exit non-zero if any line failed. (S5)
- **R7** — Python CLI, console command `anvil` from package `grimsverk_anvil`. (S4)
- **R8** — Stdlib only; fully offline and deterministic. (S4)

Constraints/assumptions: Python src layout from grimsverk-template; no
third-party runtime deps (V5); integer and decimal inputs occur, scientific
notation may be ignored.

Approach: conversion-table module (unit → category, factor; temperatures as
functions); converter (value, from, to) → result or typed error; thin CLI
mapping errors to exit codes; batch drives the same converter.

Key decisions taken: canonical base unit per category (metre, gram, kelvin);
temperatures as functions not factors.
Decisions deliberately NOT taken (see §11): rounding/decimals of output; exact
argument syntax and how batch mode is invoked; batch line format (request line
and error line shapes).

Milestones: MVP = `convert` (R1, R2, R4, R5; S1+S3). Later: `temperature`
(R3; S2), `convert-batch` (R6; S5).

Success criteria:
- **S1** — ≥10 known length/mass conversions correct via installed `anvil`.
- **S2** — 100 C → 212 F and 373.15 K; C→F→K→C round trip returns to start.
- **S3** — Unknown unit / cross-category / non-numeric each exit non-zero naming the input; missing/surplus args print usage, exit non-zero.
- **S4** — (owner) one conversion on owner's machine, clean checkout, no network: present, instant, dependency-free.
- **S5** — Five-line batch with one invalid line: four correct results, one error line naming the bad input, non-zero exit.

---

## find_best_mobo — VISION.md

Preamble (unnumbered): project exists to collect Buildzoid's motherboard
expertise for one AM5 buying decision. Oracle must name the statement it leaned
on. Agents may write the vision file, only the owner lands it. "Best" means
**safe**: millisecond voltage spikes invisible to software monitoring; owner
wants a 7950X3D/9950X3D and a Zen 6 upgrade path.

Evidence rules (unnumbered but citable): direct evidence = Buildzoid assessing
a specific board. Transferred evidence (other AM5 CPU, same board) counts, must
be labelled, and is graded by power draw of the CPU involved. Nothing before
2023-01-01 is considered.

Priorities:
- **V1** — Real, sourced information about which boards Buildzoid considers safe (and not) for 7950X3D/9950X3D. The whole product.
- **V2** — Surface videos dense in information relevant to THIS problem and boards the owner would buy.
- **V3** — Not wasting tokens; cost is about not being stupid, not a hard constraint.

Trades:
- **V4** — Trade cost for information quality; better-sourced answer beats cheaper run.
- **V5** — Discard strictly-Intel videos completely, especially older ones.
- **V6** — Breadth for relevance; only boards worth considering, not every AM5 board.
- **V7** — Owner's reading time over watching time; filter hard, hand three videos not thirty.
- (Graded trade, unnumbered): the more recent a video, the more complete the search and analysis must be; missing a relevant AMD aside in a recent Intel video is unacceptable, in an old one accepted.

Core tenets ("stops on a decision, not on work" — resolve by choosing the other design, approximately never a reason to halt and ask):
- **V8** — Never assert a safety verdict for a board he never assessed; no design may make that possible.
- **V9** — Never present transferred evidence as direct; label with the CPU named.
- **V10** — Never spend budget on material with no chance of relevance; a rule for picking between designs, not a reason to stop and ask.
- **V11** — Every claim carries a video and a timestamp; provenance is not optional.

Durable-evidence section (same text as anvil's, citable): runs leave committed
records; review gate keeps payload+reply; a change nothing can observe requires
adding the observer as part of the decision; over-collect rather than
under-collect; retention rule, never discarding.

Unacceptable answers:
- **V12** — A safety verdict on a board he never gave one for; silence must read as silence.
- **V13** — Burning the weekly limit sifting completely irrelevant transcripts.
- **V14** — A recommendation the owner cannot go and check (video + moment).

Background, not a requirement: Zen 6 — must not be treated as a filter on his
content; seeded only for a future per-board lookup stage that does not exist.

## find_best_mobo — DESIGN.md (at 89351d7)

Summary: throwaway pipeline: enumerate Buildzoid uploads 2023-01-01→now, keep
videos genuinely about AM5 boards, extract claims, assemble a tiered report
(tested / reasoned-or-secondhand / design-analogous). Every claim carries
title, timestamped link, verbatim snippet. Dominant criterion: board must not
damage the CPU.

Goals: one decision-ready tiered report with traceable claims; CPU-damage as a
hard exclusion scored separately from VRM capacity; rank for Zen 6 headroom;
never let inference read as measurement; inference spend visible and bounded;
disposable. Non-goals: no general search engine/archive/chatbot; no price or
stock tracking; no reconciling other reviewers; no Zen 7 guarantee; no
Intel/AM4/server; NOT intended to run unattended or on a schedule.

Functional requirements:
- **R1** — Enumerate regular uploads 2023-01-01→run date into a deterministic index; shorts/livestreams excluded by recorded classification rules.
- **R2** — Fetch and cache caption tracks; reruns never refetch; failures go to a failure ledger with class; run continues.
- **R3** — Normalize caption text (case, punctuation, part-number spacing damage) onto canonical aliases.
- **R4** — Select candidates: title alias hit auto-includes; else ≥N normalized mentions in the body (N configurable, default 3); stage reports in/out counts.
- **R5** — Cut excerpt windows (2 min before, 5 after) around mentions; transitive clustering merge (owner's 2026-08-19 ruling; R1000's re-cut); each transcript character in at most one cluster.
- **R6** — Group excerpts into token-capped bundles assigned to recency-ordered batches; small calibration batch first.
- **R7** — Before any model call, print cost projection and STOP; continuing needs a separate explicit command.
- **R8** — After calibration, record projected vs actual and correct the factor.
- **R9** — Extract claims into a validated schema; failed validation is reported, retried, or set aside — never silently dropped.
- **R10** — Append-only claim store tagged by batch; stops lose no work; batches resumable.
- **R11** — Synthesize per-board dossiers in exactly one of three tiers.
- **R12** — Safety scored on its own axis; unretracted safety warning excludes from shortlist, appears only in warnings section with quote.
- **R13** — Tier-3 sibling proposals verified against external sources; marked as inference with confidence and the fact to confirm.
- **R14** — Markdown report: tiered shortlist, dossiers, warnings, failure ledger; every claim shows title, timestamped link, snippet.
- **R15** — Recency weighting; staleness flag when a verdict rests only on early-platform videos.
- **R16** — Valid report from however many batches landed, stamped with coverage.
- **R17** — Cost levers (window size, excerpt cap, mention threshold, near-dup removal, batch cap) are configuration; re-run from cache.
- **R24** — Halt for joint review on failure triggers: 3 consecutive fetch errors, or 3% cumulative; no-caption class separate at 5%; halt states the trigger and prints the ledger; ledger reprinted in the report.
- **R25** — Date boundary uses a fixed two-month slop constant, not a config lever; per-video exact dates explicitly rejected.
- **R26** — Model spend capped at 10% of owner's weekly subscription limits, enforced against real readings (`claude -p "/usage"` / `omarchy-agent-usage-claude --limits-only --force`); Python itself never reads them; owner's figure is the tiebreaker.
- **R27** — No completed work lost to an overrun; every model output written to disk as produced; full transcripts retained after excerpting.
- **R28** — Whole-transcript path when a video's re-cut cluster chars ≥80% of transcript chars; that path is NOT capped (supersedes R1001/OD-5 by owner's 2026-08-19 ruling); oversize transcripts split across sequential bundles, mechanics left to the plan.

Non-functional:
- **R18** — Linux CLI, Python 3.12, `uv`-managed, Claude Code agents in-repo; no GUI/service/packaging.
- **R19** — No API key exists or will be provided; inference only via agents on the owner's subscription; Python must never require an LLM call to complete a stage.
- **R20** — Test suite offline and deterministic; network, `yt-dlp`, and model stages fixtured; unavailable-resource tests skip with a stated reason.
- **R21** — Transcript corpus local-only, never redistributed; report quotes only short snippets.
- **R22** — Corpus stage handles 1000+ videos without holding all transcripts in memory; resumable.
- **R23** — Same cache + config → byte-identical corpus and bundling output.

Constraints: no API key (checkpoint is load-bearing); model/effort fixed by
owner ruling (Opus 5 throughout: low for extraction, medium for synthesis, high
for tier-3); `yt-dlp` is the one approved new dependency; full repo process
applies (plans before code, vertical slices, blind tests, merge pipeline).

Assumptions: captions exist and survive normalization well enough for the
mention filter; several mentions per discussed board; 2-before/5-after captures
the verdict (main quality risk, checked at calibration); AM5 ends at Zen 6;
back catalogue stable, cache authoritative.

Approach: split at the model boundary — deterministic Python (enumerator,
fetcher, normalizer, selector, excerpter, bundler, estimator-then-STOP) vs
agent stages (B extraction low effort, C synthesis medium, D inheritance high +
web verification, E report assembly in Python). Data flows one way, every
intermediate on disk.

Key decisions (§8): split at model boundary; prefilter+excerpt over whole
transcripts; start window wide, narrow on evidence; safety as own axis, hard
exclusion; three structural tiers; tier 3 = model knowledge + web verification;
log-and-continue with two halt triggers; checkpoint → calibrate → batch;
append-only store, partial report always valid; recency weighting over a hard
cutoff.

Milestones: MVP = corpus + cost checkpoint, no inference (R1–R7, R24, R17,
R18, R20–R23). M2 = calibration batch + provisional report (R8–R10, R14
partial, R16, R21). M3 = batches 2–4, synthesis, tier-1/2 report (R11, R12,
R14, R15). Later: M4 tier 3 (R13); M5 remaining corpus; M6 cost-saving pass.

Success criteria:
- **S1** — Full corpus run: every video cached or in the ledger with class and error; no silent gaps; ledger in report.
- **S2** — Cost projection printed, pipeline stops before inference; continuing needs a separate explicit command.
- **S3** — After calibration, projected and actual usage recorded with corrected factor.
- **S4** — (owner) five random claims all locatable within a minute at their stated timestamps.
- **S5** — Every board in exactly one tier; tier-3 entries always carry inference marker, confidence, fact-to-confirm.
- **S6** — No board with an unretracted safety warning in the shortlist; warnings section carries the condemning quote.
- **S7** — Report at any batch boundary is valid and correctly coverage-stamped.
- **S8** — (owner) owner can name a board to buy with its tier, video, and timestamp.
- **S9** — Suite passes offline and deterministically, fixtured.
- **S10** — Both halt triggers (and the separate 5% no-caption trigger) fire under test.

Doc-author assumptions flagged at the end: corpus scope default; model/effort
mapping extended to unnamed stages; trigger numbers are the author's proposal
confirmed by owner; one buyer; window fixed as a design position, batch
sizes/token cap left to the plan.

---
FROZEN. Readers must not edit this file.
