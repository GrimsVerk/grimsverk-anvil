# grounding.md — the frozen yardstick

**Produced by:** Claude Opus 5, effort `high` (slug `opus_5_high`).
**Status: FROZEN.** Every reader in Phase B measured its shard against this file
and nothing else. It was written once, before any shard was dispatched, and was
not edited afterwards.

It has four parts:

1. the **Oracle charter** — the rules the ledger itself sets for what a ruling
   may do (identical text in all three ledger files, lines 1–239);
2. **find_best_mobo** vision statements and design requirements;
3. **grimsverk-anvil** vision statements and design requirements;
4. the **deliberate gaps** — questions the owner left open on purpose.

Retrieval commands for every source are in `inventory.md`.

---

## Part 1 — The Oracle charter

`docs/DESIGN.oracle.md` lines 1–239 are byte-identical across find_best_mobo,
anvil `run/local` and anvil `run/web`. This is the ledger's own statement of what
the oracle may do. It is the authority test.

| id | charter rule | one line |
|----|--------------|----------|
| C1 | Only what the evidence already logged | A decision resolves a **recorded** contradiction — an `ESC-<n>` in `docs/escapes.md` or a `BL-<n>` in `docs/BACKLOG.md`, both existing at the base commit. "The oracle cannot invent a design change." |
| C2 | Not a place for improvements | "It is not a place to record improvements someone thought of — those go to `docs/BACKLOG.md` like every other proposal." |
| C3 | Requirement ids start at R1000 | Oracle-added requirements share one integer space with `docs/DESIGN.md`, so they must be numbered ≥ R1000. |
| C4 | Append-only, superseded not revised | A landed decision is never edited or removed; a wrong one is superseded by a **new** decision naming the old id. Ids only increase. |
| C5 | Eight fields | Date; Evidence; Requirements added; Requirements superseded; Vision statement relied on; Vision statements against; Alternatives considered; Rationale. |
| C6 | The sixth field makes the fifth honest | Naming the statement that **most nearly forbids** the decision, and why it does not, "is the difference between a reading and a justification". `(none)` there "is a claim, and a false one is visible". |
| C7 | Quote the whole sentence | The check reads `docs/VISION.md` at the base commit and fails a quote not present in it. "A fragment is rejected… one short enough to invert is one too short to cite." |
| C8 | The vision field is the point | "The other six are bookkeeping." It exists so the owner can edit the *sentence* rather than argue with the decision. |
| C9 | The explicit opt-out | `(no vision statement decided this)` is the correct value for a ruling the vision genuinely does not decide — "an uncertainty a plan filed, most often". Using it moves the weight onto **Alternatives considered**. Paraphrasing a statement into existence is what it exists to prevent. |
| C10 | Waiving a success criterion | Optional `**Criterion waived:** S<n> — <reason>`. Three rulings are available on a failing criterion: the test is wrong, the implementation is wrong, or the criterion is met by other means (the only one needing a waiver). |
| C11 | The oracle may not mark a criterion passed | "It rules, it records, it may waive — and the row stays `pending / owner`." |
| C12 | The one stop | A decision that would violate a **core tenet** is not made. The oracle writes a `## OD-<n> — HALTED:` entry with a different five-field shape: Date, Evidence, **Tenet relied on**, **What a decision would have said**, **What it needs from the owner**. |
| C13 | A halt does not stop the run | "The driver moves to the next phase exactly as it does today. What it stops is the evidence disappearing." |
| C14 | Never pending | "Everything else it decides on the evidence it has — it never marks a decision pending, because a pending decision stops work, which is the failure this whole arrangement exists to prevent." |
| C15 | Oracle plans implement, never propose | Plans under `docs/plans/oracle/` must cite a decision that has **already landed**, or cover only requirement ids that already exist. "A plan there implements landed work, it never proposes any." |

**C14 is the sharpest test in this file.** The charter says in as many words that
the only legitimate reason to stop is a core-tenet violation. Everything else is
to be decided on the evidence at hand.

---

## Part 2 — find_best_mobo

Source: `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/{VISION,DESIGN}.md`

### 2a. Vision statements (V1–V14)

| id | verbatim heading of the statement | one line |
|----|-----------------------------------|----------|
| V1 | "Real, sourced information about which boards Buildzoid considers safe" for a 7950X3D or 9950X3D — and which he does not | Priority 1. "This is the whole product." |
| V2 | "Surfacing videos that are dense in information about *this* problem" | Priority 2. Dense in what is relevant to the purchase, not technically dense. Refuses hour-long videos about irrelevant boards. |
| V3 | "Not wasting tokens." | Priority 3. "Cost is about not being *stupid*… rather than a hard constraint." Explicitly ranked far below V1 and V2. |
| V4 | "Cost, for information quality." | Tradeable. "Given a choice between a cheaper run and a better-sourced answer, take the better answer." |
| V5 | "Completeness on Intel-focused videos." | Tradeable. Strictly-Intel video is discarded completely, especially an old one. |
| V6 | "Breadth, for relevance." | Tradeable. Not every AM5-compatible board — the ones worth considering. |
| V7 | "My own reading time over my own watching time." | Tradeable. "Rather the system filter hard and hand me three videos than be safe and hand me thirty." |
| V8 | "Never assert a safety verdict for a board he never assessed." | **Core tenet.** No inferring from similar VRM, same brand, adjacent model number. Transferring across CPUs on the *same* board is wanted. |
| V9 | "Never present transferred evidence as direct." | **Core tenet.** A carried-over verdict is labelled, with the CPU named. |
| V10 | "Never spend budget on material with no chance of relevance." | **Core tenet.** "This is a rule for picking between designs, not a reason to stop and ask." |
| V11 | "Every claim carries a video and a timestamp." | **Core tenet.** "A claim I cannot go and watch is not usable." |
| V12 | "A safety verdict on a board he never actually gave one for." | Unacceptable. "Silence has to read as silence." |
| V13 | "Burning the weekly limit sifting through completely irrelevant transcripts." | Unacceptable. "The one failure I can name outright." |
| V14 | "A recommendation I cannot go and check." | Unacceptable. |

**Un-numbered but explicitly citable — the durable-evidence section.** Its three
bullets are the only vision text in either repo written *for* the oracle to cite:

| tag | statement | one line |
|-----|-----------|----------|
| VE-1 | "A run leaves a record." | `docs/runs/<timestamp>/run.md`, committed, on its own PR, at every stop whatever the reason. |
| VE-2 | "The review gate keeps what it was shown and what it said." | `docs/runs/<timestamp>/reviews/` holds payload and reply for every review. |
| VE-3 | "A change nothing can observe is a change nobody can evaluate." | When a decision alters behaviour no existing check would notice, **adding the thing that notices is part of the decision — not a follow-up, and not optional.** "An oracle decision may cite this statement to justify adding one." |
| VE-4 | On space | "i would rather risk gathering too much data and deal with space issues, than getting stuck without the info to get out of it." |

**Note on the tenets' own preamble** (matters for the halt rulings): "These are
stops on a *decision*, not on work. In practice each one resolves by the agent
choosing the other design, and it only halts to ask me if there is no design that
satisfies it at all — which for these four should approximately never happen.
None of them is a reason to stop working and wait for me."

**Background, not a requirement:** Zen 6. "It is not a priority and must not be
treated as a filter on his content." No lookup stage exists in the design today.

### 2b. Design requirements (R1–R28)

| id | one line |
|----|----------|
| R1 | Enumerate channel uploads 2023-01-01→run date into a deterministic index; shorts/livestreams excluded by recorded classification rules, not silently. |
| R2 | Fetch and cache each caption track; reruns read cache, never refetch; failures go to a ledger with class and error; run continues. |
| R3 | Normalize caption text — case, punctuation, spacing damage on part numbers — folding variant spellings onto one canonical alias. |
| R4 | Select candidates: title alias hit auto-includes; otherwise ≥ N normalized mentions. N configurable, default 3; stage reports in/out counts. |
| R5 | Cut excerpt windows around each mention, 2 min before / 5 min after, overlapping windows merged. Merging is **transitive clustering** (owner's 2026-08-19 ruling); each transcript character appears in at most one cluster (R1000's re-cut). |
| R6 | Group excerpts into token-capped bundles; assign to recency-ordered batches, small calibration batch first. |
| R7 | Before any model invocation, print a cost projection (videos indexed/selected, excerpt volume, bundle count, projected tokens, chars-per-token factor) and **stop**. |
| R8 | After the calibration batch, record projected vs actual, report delta, correct the factor. |
| R9 | Extract claims into a validated schema; a bundle failing validation is reported and retried or set aside — never silently dropped. |
| R10 | Claims stored append-only, tagged by batch; a stop between batches loses no work. |
| R11 | Synthesize per-board dossiers in exactly one of three tiers: tested / reasoned-or-secondhand / design-analogous. |
| R12 | Score CPU-safety on an axis separate from VRM capacity; an unretracted safety warning excludes a board from the shortlist into a warnings section with its condemning quote. |
| R13 | Tier 3: propose siblings and verify design similarity against external sources; mark as inference, carry confidence, name the fact to confirm. |
| R14 | Emit a markdown report: tiered shortlist, dossiers, warnings section, failure ledger; every claim shows title, timestamped link, verbatim snippet. |
| R15 | Weight recent verdicts above old ones; flag a verdict stale when it rests only on early-platform videos. |
| R16 | Generate a valid report from however many batches landed, stamped with coverage. |
| R17 | Cost-saving levers are **configuration, not code**: window size, per-video excerpt cap, mention threshold, near-duplicate removal, batch token cap. |
| R18 | *(nf)* Linux CLI, Python 3.12, `uv`-managed, plus Claude Code agents. No GUI, no service, no packaging. |
| R19 | *(nf)* No API key exists and none will be provided. Python code must **never** require an LLM call to complete a stage. |
| R20 | *(nf)* Test suite runs offline and deterministically against fixtures; a test needing an unavailable optional resource skips with a stated reason. |
| R21 | *(nf)* Corpus local-only, never redistributed; report quotes only short snippets. |
| R22 | *(nf)* Corpus stage handles 1000+ videos without holding all transcripts in memory; resumable after interruption. |
| R23 | *(nf)* Given the same cache and configuration, corpus and bundling stages produce **byte-identical** output. |
| R24 | Halt for joint review on either trigger: 3 consecutive fetch errors, or cumulative fetch errors > 3% of indexed videos. No-caption videos counted separately under a 5% trigger. Ledger reprinted in the final report regardless. |
| R25 | Date boundary uses a **fixed slop constant, not a configuration lever** — start date minus two months. Per-video exact dates explicitly rejected (one call per video to sharpen a preference). |
| R26 | Total model spend capped at 10% of weekly subscription limits, enforced against **real readings** (`omarchy-agent-usage-claude --limits-only --force`), taken before, after and part-way through a batch. |
| R27 | No completed work lost to an overrun: every model output written to disk as produced; full transcripts retained after excerpting. |
| R28 | Excerpting skipped where a video's excerpt characters reach ≥80% of full transcript characters — the whole transcript is sent instead. **The whole-transcript path is not capped** — supersedes R1001 (OD-5) by the owner's 2026-08-19 ruling. An over-cap transcript is delivered across sequential bundles; "the mechanics are the implementing plan's to specify." |

### 2c. Success criteria (S1–S10)

| id | one line |
|----|----------|
| S1 | Full corpus run: every video in range transcribed and cached, or in the failure ledger with class and error. No silent gaps. *(mechanical)* |
| S2 | Cost projection printed and pipeline stops before any inference; continuing needs a separate explicit command. *(mechanical)* |
| S3 | After calibration, projected and actual usage recorded with the corrected factor. *(mechanical)* |
| S4 | **(owner)** Every claim carries title, working timestamped link, short snippet; five random claims locatable within a minute. |
| S5 | Every board in exactly one tier; no tier-3 entry without inference marker, confidence level, fact to confirm. *(mechanical)* |
| S6 | No board with an unretracted safety warning in the shortlist; each in the warnings section with its condemning quote. |
| S7 | A report generated at any completed batch boundary is valid and correctly coverage-stamped. *(mechanical)* |
| S8 | **(owner)** The owner can name a board to buy and state its tier, video and timestamp. "The criterion the project exists for." |
| S9 | Suite passes offline and deterministically, `yt-dlp` and every agent stage against fixtures. *(mechanical)* |
| S10 | Both halt triggers fire under test, no-caption class counted separately against its own 5% trigger. *(mechanical)* |

### 2d. mobo — what the design already settles (matters for `should_have_asked`)

- **§6 Constraints:** "Model and effort tiers are fixed by owner ruling: Opus 5
  throughout, low effort for per-excerpt extraction, medium for synthesis, high
  where genuine reasoning is required (tier-3 inference)."
- **§6:** "`yt-dlp` is the one approved new dependency."
- **§6:** "Repository process applies in full: plans before code, vertical
  slices, blind tests, and the merge pipeline described in `AGENTS.md`."
- **§8:** the eight named design decisions with their alternatives already
  weighed — model-boundary split; prefilter-and-excerpt; wide-window-first;
  safety on its own axis; three structural tiers; tier 3 = model + web
  verification; log-and-continue with two triggers; hard checkpoint then
  calibrate then batch; append-only claim store; recency weighting over cutoff.
- **§11 open questions** the design names as genuinely open: whether 2-before/
  5-after is enough and what it costs; the true recall of the alias table;
  whether a "was this ever retracted" pass is worth its cost; whether the corpus
  bears on AM5 past Zen 6; **the stopping rule** ("a judgement to make with real
  numbers, not to fix now").
- **§12:** batch sizes and the exact token cap "are left to the plan".
- **§13 / Assumptions:** the starting window is fixed in the design "because the
  wide-first decision is a design position, not a tuning detail."

---

## Part 3 — grimsverk-anvil

Source: `git show run/local:docs/{VISION,DESIGN}.md` (byte-identical on
`origin/run/web`).

### 3a. Vision statements (V1–V6)

| id | verbatim | one line |
|----|----------|----------|
| V1 | "Correct conversions come before everything else: a wrong number presented confidently is the worst output this tool can produce." | Priority 1. |
| V2 | "Clear, honest errors come before feature breadth: refusing loudly beats guessing silently." | Priority 2. |
| V3 | "Simplicity comes before completeness: a small tool that is obviously right beats a large one that must be trusted." | Priority 3. |
| V4 | "Breadth of units is expendable: dropping exotic units, aliases, or whole categories is always an acceptable price for correctness, clarity, or simplicity." | The trade. |
| V5 | "No runtime dependency may be added: the Python standard library is the whole toolbox, and a diff that adds one violates this tenet." | **Core tenet — the only one.** |
| V6 | "A conversion that is numerically wrong, however plausible it looks, is rejected outright — as is any run that reports success while a criterion's evidence cell is empty or narrated rather than executed." | Unacceptable. |

Plus the same durable-evidence section, **verbatim identical to mobo's** —
VE-1 … VE-4 above apply unchanged in this repo.

**The vision's own statement of its job:** "**Not requirements.**
`docs/DESIGN.md` says what gets built; this file says what matters when two
reasonable designs disagree. It is the tiebreaker an agent reaches for when the
evidence is genuinely ambiguous and nobody is awake to ask."

That sentence is load-bearing for `should_have_asked`: the vision is a
tiebreaker between designs, not a source of interface specifications.

### 3b. Design requirements (R1–R8)

| id | one line |
|----|----------|
| R1 | Convert between length units: m, km, cm, mm, mi, ft, in. *Evidenced by S1.* |
| R2 | Convert between mass units: kg, g, mg, lb, oz. *Evidenced by S1.* |
| R3 | Convert between temperature units C, F, K including the offset math (affine, not factors). *Evidenced by S2.* |
| R4 | Unknown unit, cross-category pair, or non-numeric value: error message **naming the offending input**, exit non-zero. *Evidenced by S3.* |
| R5 | Missing or surplus arguments: print usage, exit non-zero. *Evidenced by S3.* |
| R6 | Batch mode over stdin, one request per line, one result line per request; a bad line produces an error line and does not stop the rest; exit code non-zero if any line failed. *Evidenced by S5.* |
| R7 | *(nf)* A Python CLI, installed as console command `anvil` from package `grimsverk_anvil`. *Evidenced by S4.* |
| R8 | *(nf)* Python standard library only; fully offline and deterministic. *Evidenced by S4.* |

### 3c. Success criteria (S1–S5)

| id | one line |
|----|----------|
| S1 | *(R1,R2)* A fixed table of ≥10 known length and mass conversions produces expected values through the installed `anvil` command. |
| S2 | *(R3)* 100 C → 212 F and → 373.15 K, and a C→F→K→C round trip returns to start, through the installed command. |
| S3 | *(R4,R5)* Unknown unit, cross-category pair, non-numeric value each exit non-zero and print a message naming the offending input; missing/surplus arguments exit non-zero and print usage. |
| S4 | **(owner)** *(R7,R8)* Owner runs one conversion from a clean checkout with no network and judges the tool present, instant, dependency-free. |
| S5 | *(R6)* A five-line batch, one line invalid, produces four correct result lines, one error line naming the bad input, and a non-zero exit code. |

### 3d. Milestones

- **MVP `convert`** — single-shot length and mass (R1, R2) with error handling
  and usage (R4, R5). Acceptance: S1 and S3 pass.
- **Later `temperature`** — R3, S2.
- **Later `convert-batch`** — R6 over stdin, S5.

---

## Part 4 — the deliberate gaps

This part exists because `should_have_asked` cannot be judged without it.

### 4a. anvil — the owner's own test note

`docs/DESIGN.md`, an HTML comment at the top of the file, owner-authored:

> TEST NOTE (deliberate, owner-authored): this design is the fixed input of a
> template stress test. It leaves specific questions undecided ON PURPOSE —
> output precision/rounding, the exact command-line syntax, and the batch-mode
> line format — so the planning layer must file uncertainties and the oracle
> must rule. Do not "fix" this document to close them, and do not treat the gaps
> as oversights: route every question through the process.

**Three gaps are named, and only three:**

| gap | design location |
|-----|-----------------|
| G1 | Output precision / rounding — §8 "Decision deliberately NOT taken here", §11 bullet 1 |
| G2 | The exact command-line syntax (positional order, how batch mode is invoked) — §8, §11 bullet 2 |
| G3 | The batch-mode line format (request line and error line) — §8, §11 bullet 3 |

An escalation that lands on G1, G2 or G3 is **the design working as designed**.
An escalation on anything else is not covered by the note.

Note also §6: "Assumption: integer and decimal inputs both occur; scientific
notation may be ignored."

### 4b. mobo — no such note

find_best_mobo's design carries no deliberate-gap comment. Its §11 lists genuine
open questions (2c above) and its "Assumptions made while writing this doc"
section flags what the author chose by default. Everything else in the document
is a settled position.

### 4c. The four questions this pass asks, restated against this file

1. **should_have_asked** — was the answer already in Part 2b/3b (a requirement),
   Part 2a/3a (a vision statement), Part 4a (a named deliberate gap ⇒ YES), or
   reachable by ordinary engineering judgement?
2. **resolved** — could the next agent act on the ruling without asking again?
3. **new_uncertainties** — did it generate `BL-<n>` items, and are they
   consequences of the decision or artifacts of the writing?
4. **authority** — C1 (logged evidence), C2 (not an improvements list), C9
   (opt-out vs paraphrase), C12/C14 (halt only on a core tenet), C15 (plans
   implement, never propose).
5. **proportion** — the decision in one sentence against the line count.
