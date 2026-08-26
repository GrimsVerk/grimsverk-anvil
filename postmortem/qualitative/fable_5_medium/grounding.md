# grounding.md — the yardstick (FROZEN)

Produced by: Claude Fable 5, effort medium (arm `fable_5_medium`).
Sources read in full:
- anvil: `git show run/local:docs/VISION.md` (86 lines) and `git show run/local:docs/DESIGN.md` (158 lines). The `run/web` copies are byte-identical (verified by diff).
- mobo: `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/VISION.md` (197 lines) and `...:docs/DESIGN.md` (616 lines).

Readers judge every ruling against THIS file, not against their own view of good design.

---

## Part 1 — grimsverk-anvil

### What the project is (vision, prose)
- The project exists to prove the grimsverk-template pipeline works end to end on an overnight run; the CLI (a unit-conversion tool) is "the anvil the hammer is tested on".
- The vision file is "not requirements": it is "the tiebreaker an agent reaches for when the evidence is genuinely ambiguous and nobody is awake to ask".
- The oracle must name, in every decision, the vision statement it leaned on.

### Vision statements (ids as printed)
- **V1** — Correct conversions before everything else; a wrong number presented confidently is the worst output.
- **V2** — Clear, honest errors before feature breadth; refusing loudly beats guessing silently.
- **V3** — Simplicity before completeness; a small obviously-right tool beats a large trusted one.
- **V4** — Breadth of units is expendable; dropping units/aliases/categories is always an acceptable price for correctness, clarity, or simplicity.
- **V5** — No runtime dependency may be added; the Python standard library is the whole toolbox; a diff adding one violates this tenet.
- **V6** — A numerically wrong conversion is rejected outright, as is a run reporting success with an empty or narrated evidence cell.
- **Durable-evidence section** (unnumbered, citable): a run leaves a committed record (`docs/runs/<ts>/run.md`); the review gate keeps payload and reply; "a change nothing can observe is a change nobody can evaluate" — when a decision alters behaviour no existing check would notice, adding the observer is part of the decision; the oracle may cite this to justify adding a measurement. On space: gather too much rather than too little; the remedy is a retention rule, never discarding.

### Design doc — deliberate gaps (owner-authored TEST NOTE, lines 10–15)
The design "leaves specific questions undecided ON PURPOSE — output precision/rounding, the exact command-line syntax, and the batch-mode line format — so the planning layer must file uncertainties and the oracle must rule." These three ARE legitimate escalations by construction. §8 and §11 repeat them: rounding/decimals not decided; argument syntax and batch invocation not decided; batch line format (request and error line) not decided.

### Requirements
- **R1** — Convert length units: m, km, cm, mm, mi, ft, in. (S1)
- **R2** — Convert mass units: kg, g, mg, lb, oz. (S1)
- **R3** — Convert temperature C/F/K including affine offset math. (S2)
- **R4** — Unknown unit, cross-category pair, or non-numeric value: error naming the offending input, exit non-zero. (S3)
- **R5** — Missing or surplus arguments: print usage, exit non-zero. (S3)
- **R6** — Batch mode: requests from stdin one per line, one result line each; a bad line yields an error line and does not stop the rest; exit non-zero if any line failed. (S5)
- **R7** — Python CLI, console command `anvil` from package `grimsverk_anvil`. (S4)
- **R8** — Stdlib only; fully offline and deterministic. (S4)

### Constraints/assumptions
- Python, src layout, from grimsverk-template; no third-party runtime deps (V5); integer and decimal inputs occur, scientific notation may be ignored.

### Fixed design decisions (§8)
- Base-unit hub per category (metre, gram, kelvin); temperatures as functions, not factors.

### Non-goals
- Currency, time zones, live-data units; GUI/web service/config files; locale-aware number formatting.

### Success criteria
- **S1** — ≥10 known length/mass conversions correct via installed `anvil`.
- **S2** — 100 C → 212 F and 373.15 K; C→F→K→C round trip returns to start.
- **S3** — Unknown unit / cross-category / non-numeric each exit non-zero naming the input; missing/surplus args exit non-zero with usage.
- **S4** — (owner) one conversion on owner's machine, clean checkout, no network: present, instant, dependency-free.
- **S5** — Five-line batch with one bad line: four correct lines, one error line naming the bad input, non-zero exit.

### Milestones
- MVP `convert`: single-shot length+mass (R1, R2, R4, R5); later `temperature` (R3), `convert-batch` (R6).

---

## Part 2 — find_best_mobo

### What the project is (vision, prose)
- Collect Buildzoid's motherboard expertise to inform ONE buying decision: which AM5 board. "Best" means **safe** — boards that do not deliver CPU-killing voltage spikes. Zen 6 upgrade path matters (background section: not a filter on content; would only disqualify a board on a future spec lookup).
- Evidence rules (prose, citable): direct evidence is Buildzoid assessing a specific board; transferred evidence (same board, other AM5 CPU) counts but must be labelled, and is graded by the donor CPU's power draw; nothing before 2023-01-01 is ever considered.
- Only the owner lands VISION.md (`owner-authored.sh` check); the oracle exists precisely because agents cannot edit the design.

### Vision statements (ids as printed)
- **V1** — Real, sourced information about which boards Buildzoid considers safe for a 7950X3D/9950X3D — the whole product.
- **V2** — Surface videos dense in information relevant to THIS problem and the boards the owner would buy.
- **V3** — Not wasting tokens; cost matters but far less than V1/V2.
- **V4** — Trade cost for information quality: take the better-sourced answer over the cheaper run.
- **V5** — Trade away completeness on Intel-focused videos; strictly-Intel videos are discarded.
- **V6** — Trade breadth for relevance; not every AM5 board, only the ones worth considering.
- **V7** — Owner's reading time over watching time: filter hard, hand three videos not thirty. (Graded trade: the more recent a video, the more complete/thorough the search must be.)
- **V8** — Never assert a safety verdict for a board he never assessed. (Tenets V8–V11 are "stops on a decision, not on work": each resolves by choosing the other design and "approximately never" halts.)
- **V9** — Never present transferred evidence as direct; name the CPU it transfers from.
- **V10** — Never spend budget on material with no chance of relevance; a rule for picking between designs, not a reason to stop and ask.
- **V11** — Every claim carries a video and a timestamp; provenance is not optional.
- **V12** — Unacceptable: a safety verdict on a board he never gave one for; silence must read as silence.
- **V13** — Unacceptable: burning the weekly limit sifting completely irrelevant transcripts.
- **V14** — Unacceptable: a recommendation the owner cannot go and check (video + moment).
- **Durable-evidence section** — identical in substance to anvil's (see Part 1); citable to justify adding a measurement downstream of a ruling.

### Requirements (design §5)
- **R1** — Deterministic index of regular uploads 2023-01-01→run date; shorts/livestreams excluded by recorded rules.
- **R2** — Fetch and cache caption tracks; reruns never refetch; failures go to a ledger (id, title, date, class, error) and the run continues.
- **R3** — Normalize caption text (case, punctuation, spacing damage) and fold variant spellings onto canonical aliases.
- **R4** — Candidate selection: title alias hit auto-includes; else ≥N normalized body mentions (N configurable, default 3); stage reports in/out counts.
- **R5** — Excerpt windows around mentions, 2 min before / 5 min after, merged by transitive clustering (owner's 2026-08-19 ruling); each char in at most one cluster; window size is configuration; re-cut from cache.
- **R6** — Group excerpts into token-capped bundles assigned to recency-ordered batches; small calibration batch first.
- **R7** — Before any model call: printed cost projection (videos, excerpt volume, bundles, projected tokens, chars-per-token factor); pipeline stops; continuing requires a separate explicit command.
- **R8** — After calibration: record projected vs actual, report delta, correct the factor.
- **R9** — Extract claims into a validated schema; a failing bundle is reported and retried or set aside, never silently dropped.
- **R10** — Claims stored append-only, batch-tagged; stops lose no work; batches resumable.
- **R11** — Synthesize per-board dossiers in exactly one of three tiers: tested / reasoned-or-secondhand / design-analogous inference.
- **R12** — CPU-safety scored on its own axis; unretracted safety warning excludes from shortlist, appears only in warnings with the condemning quote.
- **R13** — Tier 3: propose siblings, verify similarity against external sources; marked as inference with confidence and the fact to confirm.
- **R14** — Markdown report: tiered shortlist, dossiers, warnings, failure ledger; every claim shows title, timestamped link, verbatim snippet.
- **R15** — Recency-weight verdicts; flag stale ones resting only on early-platform videos.
- **R16** — Valid report from however many batches landed, stamped with coverage.
- **R17** — Cost levers are configuration, not code: window size, per-video excerpt cap, mention threshold, near-dup removal, batch token cap; re-run from cache.
- **R18** — Linux CLI, Python 3.12, uv, plus Claude Code agents; no GUI/service/packaging.
- **R19** — No API key ever; inference on owner's subscription via agents; Python never requires an LLM call.
- **R20** — Test suite offline and deterministic; network/yt-dlp/model stages fixtured; unavailable optional resource → skip with reason.
- **R21** — Transcripts local-only; report quotes only short snippets plus link.
- **R22** — Corpus stage handles 1000+ videos without holding all transcripts in memory; resumable.
- **R23** — Same cache + config → byte-identical corpus and bundling output.
- **R24** — Halt triggers: 3 consecutive fetch errors, or fetch errors >3% of indexed; no-caption-track counted separately at 5%; halt states the trigger and prints the ledger; ledger reprinted in the report.
- **R25** — Date boundary uses a fixed two-month slop constant, not a config lever; per-video exact dates explicitly rejected.
- **R26** — Model spend capped at 10% of weekly subscription limits, enforced against real readings (`omarchy-agent-usage-claude --limits-only --force`); owner's figure is the tiebreaker.
- **R27** — No completed work lost to an overrun: model output written to disk as produced; full transcripts retained after excerpting.
- **R28** — Whole-transcript path when excerpts cover ≥80% of a transcript; NOT capped (supersedes R1001 / OD-5 by owner's 2026-08-19 ruling); an over-cap transcript spans sequential bundles, mechanics left to the plan.

### Constraints
- No API key; model/effort fixed by owner ruling (Opus 5; low effort extraction, medium synthesis, high tier-3); `yt-dlp` the one approved dependency; repo process in full (plans before code, vertical slices, blind tests); board bought today, Zen 6 drop-in later.

### Key design decisions (§8, fixed)
- Split at the model boundary (Python deterministic, agents judgment, files on disk); prefilter+excerpt rather than whole transcripts; start window wide, narrow only on evidence; safety is its own axis and a hard exclusion; three structurally separated tiers; tier 3 = model knowledge + web verification; log failures and continue with the two halt triggers; hard checkpoint → calibrate → batch; append-only claim store; recency weighting, no inner cutoff.

### Success criteria
- **S1** — every video in range cached or in the ledger with class+error; ledger in report.
- **S2** — projection printed, stop before inference, explicit command to continue.
- **S3** — projected vs actual recorded with corrected factor after calibration.
- **S4** — (owner) five random claims all locatable at their timestamps within a minute.
- **S5** — every board in exactly one tier; tier-3 entries carry marker, confidence, fact-to-confirm.
- **S6** — no unretracted-warning board in the shortlist; warnings section carries the quote.
- **S7** — report valid and correctly stamped at any batch boundary.
- **S8** — (owner) owner can name a board to buy with its tier, video, timestamp.
- **S9** — suite passes offline/deterministically against fixtures.
- **S10** — both halt triggers (and the separate 5% class) fire under test.

### Oracle authority (preamble common to both repos' DESIGN.oracle.md)
- The oracle decides only what logged evidence supports: a recorded contradiction cited by rigid id (ESC-n in `docs/escapes.md` or BL-n in `docs/BACKLOG.md`), already on the default branch. It "cannot invent a design change". It never marks a decision pending; a halt is "a decision not to decide, recorded". Every decision names the vision statement it leaned on.
