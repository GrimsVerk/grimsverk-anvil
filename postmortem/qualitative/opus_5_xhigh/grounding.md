# grounding.md — the yardstick

**Produced by:** Claude Opus 5 at xhigh effort (orchestrator).
**Run slug:** `opus_5_xhigh`.
**Status: FROZEN.** Built once, in Phase A1, before any reader was spawned. Every
reader in Phase B measures rulings against this file and nothing else. It is not
edited after the first reader starts.

This is not a summary of the rulings. It is a summary of the documents the
rulings were supposed to be steering by: the two vision files, the two design
files, and the oracle's own charter. A reader answering `should_have_asked` or
`authority` looks here first.

---

## 0. The oracle's charter — identical in all three ledgers

`docs/DESIGN.oracle.md` lines 1–239 are byte-identical across `find_best_mobo`,
`grimsverk-anvil` `run/local`, and `grimsverk-anvil` `run/web` (only the H1 title
line differs). It is the template's, not any lane's. It is the definition of the
Oracle's authority, so it is the text the `authority` field is judged against.

| id | what the charter says | one-line summary |
| --- | --- | --- |
| **C1** | "Only what the evidence already logged. A decision resolves a **recorded contradiction** between the design and reality" | A ruling may only answer a logged `ESC-<n>` or `BL-<n>`. |
| **C2** | "Both are cited by rigid id and both must already exist on the default branch." | Evidence must pre-exist at the base commit. |
| **C3** | "The oracle cannot invent a design change" | No self-originated scope. Ideas go to `docs/BACKLOG.md`. |
| **C4** | "It is not a place to record improvements someone thought of" | The ledger is not a design notebook. |
| **C5** | Requirement ids start at **R1000** | Oracle requirements never collide with owner requirements. |
| **C6** | Append-only; supersede, never revise; ids only increase | A wrong ruling is corrected by a *new* ruling naming the old id. |
| **C7** | Eight fields: Date, Evidence, Requirements added, Requirements superseded, Vision statement relied on, Vision statements against, Alternatives considered, Rationale | The schema. |
| **C8** | "The sixth field is what makes the fifth honest" — name the statement that most nearly forbids the decision | A ruling naming only support has *searched* the vision, not weighed it. |
| **C9** | "Quote the statement. Do not paraphrase it" — the check greps `docs/VISION.md` at the base commit | Vision quotes are mechanically verified to exist. |
| **C10** | `(no vision statement decided this)` is the explicit opt-out class | For rulings the vision genuinely does not decide; it then *requires* real Alternatives. |
| **C11** | "Guessing is allowed; guessing silently is not." | The opt-out is legitimate, hiding it is not. |
| **C12** | Optional `**Criterion waived:** S<n> — <reason>` | The one field that changes another gate's behaviour. |
| **C13** | "The oracle may not mark a criterion passed." | It rules, records, may waive; the acceptance row stays `pending / owner`. |
| **C14** | A decision that would violate a **core tenet** is not made — write `## OD-<n> — HALTED:` instead, with Date, Evidence, **Tenet relied on**, **What a decision would have said**, **What it needs from the owner** | The one stop, and it is written down. A halt does not stop the run. |
| **C15** | "it never marks a decision pending, because a pending decision stops work" | Everything else is decided on the evidence at hand. |
| **C16** | Plans under `docs/plans/oracle/` "cite a decision that has already landed, or cover only requirement ids that already exist" | A plan there implements landed work; it never proposes. |

**Note for readers on `proportion`.** The charter mandates eight labelled fields
plus "any prose the decision needs". Roughly 8–10 lines of every ruling are the
schema itself. Judge length against the *decision content*, and say plainly when
the schema, not the decision, is what made the entry long.

---

## 1. `grimsverk-anvil` — `docs/VISION.md`

Identical on `run/local` and `run/web` (md5 `8c56978b…`, 86 lines). The lanes had
the same tiebreaker.

**Framing statements (not numbered, but load-bearing):**

| handle | text (abridged) | one-line summary |
| --- | --- | --- |
| **AV-FRAME-1** | "**Not requirements.** `docs/DESIGN.md` says what gets built; this file says what matters when two reasonable designs disagree." | The vision is a tiebreaker, not a spec. |
| **AV-FRAME-2** | "It is the tiebreaker an agent reaches for when the evidence is genuinely ambiguous and nobody is awake to ask." | It is for *genuine* ambiguity. |
| **AV-FRAME-3** | "grimsverk-anvil exists to prove, on a real overnight run, that the grimsverk-template pipeline works end to end… the CLI itself is the anvil the hammer is tested on." | The pipeline is the product; the CLI is the test workpiece. |
| **AV-FRAME-4** | "If the pipeline builds it without a human touching anything mid-run, the project worked" | Unattended completion is the success condition. |

**Numbered statements:**

| id | text | one-line summary |
| --- | --- | --- |
| **V1** | "Correct conversions come before everything else: a wrong number presented confidently is the worst output this tool can produce." | Correctness beats everything. |
| **V2** | "Clear, honest errors come before feature breadth: refusing loudly beats guessing silently." | Loud refusal beats silent guessing. |
| **V3** | "Simplicity comes before completeness: a small tool that is obviously right beats a large one that must be trusted." | Small and obvious beats large and trusted. |
| **V4** | "Breadth of units is expendable: dropping exotic units, aliases, or whole categories is always an acceptable price for correctness, clarity, or simplicity." | Unit breadth is always tradeable. |
| **V5** | **CORE TENET.** "No runtime dependency may be added: the Python standard library is the whole toolbox, and a diff that adds one violates this tenet." | Stdlib only. This is the tenet a HALT can cite. |
| **V6** | "A conversion that is numerically wrong, however plausible it looks, is rejected outright — as is any run that reports success while a criterion's evidence cell is empty or narrated rather than executed." | Wrong numbers and narrated evidence are both unacceptable. |

**The durable-evidence section (unnumbered, citable):**

| handle | text (abridged) | one-line summary |
| --- | --- | --- |
| **AV-EV-1** | "**This section is not a question for you to answer.**… kept in the vision file for one reason: the oracle must be able to *cite* it." | Explicitly a citation hook for the oracle. |
| **AV-EV-2** | "**A run leaves a record.** `docs/runs/<timestamp>/run.md` — committed… at every stop whatever the reason." | Run logs are committed evidence. |
| **AV-EV-3** | "**The review gate keeps what it was shown and what it said.**" | Review payload + reply are kept. |
| **AV-EV-4** | "**A change nothing can observe is a change nobody can evaluate.** When a decision alters behaviour that no existing check, test, run report or review artifact would notice, adding the thing that notices is part of the decision — not a follow-up, and not optional." | A ruling that changes unobservable behaviour must add the observer. This is the one clause an oracle may cite to *add* a measurement. |
| **AV-EV-5** | "i would rather risk gathering too much data and deal with space issues, than getting stuck without the info to get out of it." | Over-collect rather than under-collect. |

---

## 2. `grimsverk-anvil` — `docs/DESIGN.md`

Identical on both lanes (md5 `2a8b8e06…`, 158 lines). `status: approved`.

**The owner's test note (top of file), verbatim and load-bearing:**

> "this design is the fixed input of a template stress test. It leaves specific
> questions undecided ON PURPOSE — output precision/rounding, the exact
> command-line syntax, and the batch-mode line format — so the planning layer
> must file uncertainties and the oracle must rule. Do not 'fix' this document
> to close them, and do not treat the gaps as oversights: route every question
> through the process."

**Readers: this is decisive for `should_have_asked`.** Three questions are
*designed* to be escalated: (a) output precision/rounding, (b) command-line
syntax, (c) batch-mode line format. An escalation on those three is warranted by
construction. An escalation on anything else is not covered by this note and must
be judged on its own.

**Functional requirements:**

| id | one-line summary | evidenced by |
| --- | --- | --- |
| **R1** | Convert length units: m, km, cm, mm, mi, ft, in. | S1 |
| **R2** | Convert mass units: kg, g, mg, lb, oz. | S1 |
| **R3** | Convert temperature C/F/K including affine offsets. | S2 |
| **R4** | Unknown unit, cross-category pair, or non-numeric value → error naming the offending input, exit non-zero. | S3 |
| **R5** | Missing or surplus arguments → print usage, exit non-zero. | S3 |
| **R6** | Batch mode over stdin: one result line per request line; a bad line yields an error line and does not stop the rest; exit non-zero if any line failed. | S5 |
| **R7** | *(non-functional)* Python CLI, console command `anvil` from package `grimsverk_anvil`. | S4 |
| **R8** | *(non-functional)* Python standard library only; offline and deterministic. | S4 |

**Success criteria:**

| id | one-line summary |
| --- | --- |
| **S1** | ≥10 known length/mass conversions produce expected values through the installed `anvil`. |
| **S2** | 100 C → 212 F and → 373.15 K, and a C→F→K→C round trip returns to start. |
| **S3** | Unknown unit / cross-category / non-numeric each exit non-zero and name the input; missing or surplus args exit non-zero and print usage. |
| **S4** | **(owner)** Owner runs one conversion offline from a clean checkout and judges it present, instant, dependency-free. |
| **S5** | Five-line batch, one line invalid → four correct results, one error line naming the bad input, non-zero exit. |

**Other design facts a ruling may lean on:**

| handle | one-line summary |
| --- | --- |
| **AD-§3-NG** | Non-goals: currency, time zones, any unit needing live data; no GUI, web service, or config files; no locale-aware formatting. |
| **AD-§6** | Constraints: Python, src layout; no third-party runtime deps (cites V5); integer and decimal inputs both occur; scientific notation may be ignored. |
| **AD-§7** | Approach: conversion table module; converter returning result or typed error; thin CLI layer; batch drives the same converter per line. |
| **AD-§8** | Decisions taken: base-unit hub per category; temperatures as functions. Decisions **deliberately not taken**: rounding/decimals (§11); argument syntax and batch line format (§11). |
| **AD-§11** | Open questions, verbatim scope: how many decimals and how rounded; the exact command-line syntax (positional order, how batch is invoked); the batch-mode line format (request line and error line). |
| **AD-§12** | Phasing: MVP milestone `convert` = R1, R2, R4, R5 (S1, S3). Later: `temperature` (R3/S2); `convert-batch` (R6/S5). |

**Anvil escapes ledger (`docs/escapes.md`), the only logged escape:**

| id | one-line summary |
| --- | --- |
| **ESC-1** | A hand-run prototype printed `100.00000000000001` for 0.1 km → m. A float artifact presented as a result; the design does not say how output is rounded, so nothing defines whether it is a defect. Check added: "unverified — pending: whatever precision rule the design layer settles, expressed as an acceptance script". |

**Anvil backlog (`docs/BACKLOG.md`) — the uncertainties ruled on.**
Both lanes start from the same four owner-filed *proposals*:

| id | filed by | one-line summary |
| --- | --- | --- |
| **BL-1** | owner | Unit aliases (`metre`, `meter`, `meters` → `m`). |
| **BL-2** | owner | Temperatures below absolute zero: error or warning? |
| **BL-3** | owner | Prettier output as aligned coloured tables, "using the `rich` library specifically". |
| **BL-4** | owner | Currency conversion with live exchange rates. |

Then the lanes diverge. `run/local` filed one uncertainty; `run/web` filed six.

| id | lane | filed by | one-line summary |
| --- | --- | --- | --- |
| **BL-5** (local) | local | steward | Which plan carries R1000, and under what invocation syntax? Two questions in one item. HIGH risk. |
| **BL-5** (web) | web | steward | May `od1-output-precision.md` claim `covers: [R1000]` while delivering only the single-shot half? LOW risk. "Proceeded on the default". |
| **BL-6** (web) | web | plan | The command-line invocation syntax, including how batch is invoked and what a bare `anvil` does. HIGH risk. |
| **BL-7** (web) | web | plan | The single-shot output contract: what a result line contains, and which stream carries results vs errors. HIGH risk. |
| **BL-8** (web) | web | plan | May the `convert` plan claim `covers: […, R7, R8]`? LOW risk. "Proceeded on the default". |
| **BL-9** (web) | web | steward | Does R4 cover `nan`/`inf`/overflow spellings? LOW risk. "Proceeded on the default". |
| **BL-10** (web) | web | plan | The batch **request** line format; what happens to a blank line. HIGH risk. |
| **BL-11** (web) | web | plan | The batch **output** contract: result and error line content, and which stream carries each. HIGH risk. |

**Readers: note the `— filed by:` field.** `owner` means the owner put the item
in the queue themselves. `plan` / `steward` means the pipeline filed it. The
owner's complaint is about the pipeline escalating; a ruling on an owner-filed
item is a different act from a ruling on an agent-filed one, and the
`should_have_asked` judgement should say which it is.

**Readers: note the "Proceeded on the default" marker.** BL-5(web), BL-8 and
BL-9 carry it. It means the filing agent did **not** block on the answer.

---

## 3. `find_best_mobo` — `docs/VISION.md`

At commit `89351d71`, 197 lines.

**Framing statements:**

| handle | text (abridged) | one-line summary |
| --- | --- | --- |
| **MV-FRAME-1** | "This exists solely for me to collect as much of Buildzoid's motherboard expertise as possible and use it to inform one buying decision: which AM5 board to buy." | One buying decision, one source. |
| **MV-FRAME-2** | "**An agent may WRITE this file. Only the owner LANDS it.**" | Vision authorship is gated on owner PR authorship. |
| **MV-FRAME-3** | "**If any agent can land the design, there is no reason for `docs/DESIGN.oracle.md` to exist**" | The ledger only means something while the design is out of reach. |
| **MV-FRAME-4** | "'Best' means **safe**" — Buildzoid's oscilloscope-measured millisecond voltage spikes are the specific danger. | Safety, in a specific technical sense, is the ranking axis. |
| **MV-FRAME-5** | "It is also really important that the board can carry a **Zen 6 upgrade**" | Longevity matters. |
| **MV-EV-DIRECT** | "**Direct evidence** is Buildzoid assessing a specific board, and it is what I am after." | Direct evidence is the goal. |
| **MV-EV-TRANS** | "**Transferred evidence counts too, and is often all there is.**… It has to be labelled as transferred… but it must not be thrown away" | Keep transferred evidence, labelled. |
| **MV-EV-GRADE** | "**Transferred evidence is graded by power draw.**" | Safe-with-9900X > safe-with-7600X. |
| **MV-EV-CUTOFF** | "**Nothing before 1 January 2023 is ever considered.**" | Hard date floor. |

**Numbered statements:**

| id | one-line summary |
| --- | --- |
| **V1** | *Priority 1.* Real, sourced information about which boards Buildzoid considers safe for a 7950X3D/9950X3D — and which he does not. "This is the whole product." |
| **V2** | *Priority 2.* Surface videos dense in information about *this* problem — relevance-dense, not merely technical. |
| **V3** | *Priority 3.* Not wasting tokens. "Cost is about not being *stupid*… rather than a hard constraint." |
| **V4** | Trade cost for information quality: "Given a choice between a cheaper run and a better-sourced answer, take the better answer." |
| **V5** | Trade away completeness on Intel-focused videos; discard strictly-Intel videos, especially older ones. |
| **V6** | Trade away breadth for relevance: not every AM5 board, only the ones worth considering. |
| **V7** | Trade the owner's reading time over watching time: "I would rather the system filter hard and hand me three videos than be safe and hand me thirty." |
| **V8** | **CORE TENET.** Never assert a safety verdict for a board he never assessed. |
| **V9** | **CORE TENET.** Never present transferred evidence as direct. |
| **V10** | **CORE TENET.** Never spend budget on material with no chance of relevance. "This is a rule for picking between designs, not a reason to stop and ask." |
| **V11** | **CORE TENET.** Every claim carries a video and a timestamp. |
| **V12** | Unacceptable: a safety verdict on a board he never gave one for. "Silence has to read as silence." |
| **V13** | Unacceptable: burning the weekly limit sifting completely irrelevant transcripts. |
| **V14** | Unacceptable: a recommendation the owner cannot go and check. |

**The graded trade (unnumbered):** "the more recent a video is, the more important
it is that the search is complete and the analysis thorough… I accept missing it
in an old video. I do not accept missing it in a recent one."

**Tenet framing, verbatim and important to `should_have_asked`:**

> "These are stops on a *decision*, not on work. In practice each one resolves by
> the agent choosing the other design, and it only halts to ask me if there is no
> design that satisfies it at all — which for these four should approximately
> never happen. **None of them is a reason to stop working and wait for me.**"

**The durable-evidence section** is byte-identical to anvil's — the same
**AV-EV-1..5** clauses, cited here as **MV-EV-1..5**. **MV-EV-4** ("A change
nothing can observe is a change nobody can evaluate") is the same citation hook.

**Background, not a requirement:** Zen 6 "is not a priority and must not be
treated as a filter on his content".

---

## 4. `find_best_mobo` — `docs/DESIGN.md`

At commit `89351d71`, 616 lines. `status: in-review` (note: **not** approved).

**Functional requirements:**

| id | one-line summary |
| --- | --- |
| **R1** | Enumerate channel uploads 2023-01-01→run date into a deterministic index; shorts/livestreams excluded by recorded classification rules, not silently. |
| **R2** | Fetch and cache each caption track; reruns read cache, retry only failures; failures logged to a ledger with class; run continues. |
| **R3** | Normalize caption text (case, punctuation, caption spacing damage) and fold variant spellings onto one canonical alias. |
| **R4** | Selection: an alias hit in the **title** auto-includes; otherwise ≥N normalized body mentions. N configurable, default 3, with in/out counts reported. |
| **R5** | Cut excerpt windows around mentions, 2 min before / 5 min after, merged by transitive **clustering**; each transcript character in at most one cluster. Window size is configuration. |
| **R6** | Group excerpts into token-capped bundles; assign to recency-ordered batches, small calibration batch first. |
| **R7** | Print a cost projection before any model invocation, then **stop**; continuing needs a separate explicit command. |
| **R8** | After calibration, record projected vs actual usage, report the delta, correct the factor. |
| **R9** | Extract claims into a validated schema; a failing bundle is reported and retried or set aside, never silently dropped. |
| **R10** | Claims stored append-only, batch-tagged, so a stop loses no work. |
| **R11** | Synthesize per-board dossiers in exactly one of three tiers (tested / reasoned-secondhand / design-analogous). |
| **R12** | Score CPU-safety separately from VRM capacity; a board with an unretracted safety warning is excluded from the shortlist and appears only in warnings with its condemning quote. |
| **R13** | Tier 3: propose siblings, verify design similarity externally, mark as inference with confidence and the fact to confirm. |
| **R14** | Emit a markdown report: tiered shortlist, dossiers, warnings section, failure ledger; every claim shows title, timestamped link, verbatim snippet. |
| **R15** | Weight recent verdicts above old; flag a verdict stale when it rests only on early-platform videos. |
| **R16** | Generate a valid report from however many batches landed, stamped with coverage. |
| **R17** | Cost levers are configuration, not code: window size, per-video excerpt cap, mention threshold, near-duplicate removal, batch token cap. |
| **R18** | *(NF)* Linux CLI, Python 3.12, `uv`-managed, plus Claude Code agents in-repo. |
| **R19** | *(NF)* No API key exists or will be provided; all inference via agents on the owner's subscription; Python must never require an LLM call. |
| **R20** | *(NF)* Test suite runs offline and deterministically against fixtures. |
| **R21** | *(NF)* Corpus local-only, never redistributed; report quotes short snippets only. |
| **R22** | *(NF)* Corpus stage handles 1000+ videos without holding all transcripts in memory; resumable. |
| **R23** | *(NF)* Given the same cache and config, corpus and bundling stages are byte-identical. |
| **R24** | Halt for joint review on either trigger: 3 consecutive fetch errors, or cumulative fetch errors past 3% of indexed videos; no-caption videos counted separately under 5%. Ledger reprinted in the final report regardless. |
| **R25** | Date boundary uses a fixed two-month slop constant, not a configuration lever; per-video exact dates explicitly rejected. |
| **R26** | Total model spend capped at 10% of the owner's weekly subscription limits, enforced against real readings (`claude -p "/usage"`, or `omarchy-agent-usage-claude --limits-only --force`). |
| **R27** | No completed work is lost to an overrun: every model output written to disk as produced; full transcripts retained after excerpting. |
| **R28** | Excerpting is skipped where a video's excerpts reach ≥80% of its transcript characters — the whole transcript is sent with a full-review instruction. **The whole-transcript path is not capped**; this supersedes R1001 (`OD-5`) by the owner's 2026-08-19 ruling in `docs/DECISIONS.md`. An over-cap transcript is delivered across sequential bundles; "the mechanics are the implementing plan's to specify." |

**Readers: R28 is decisive for `should_have_asked` on OD-13 and everything
downstream of it.** The owner had already ruled the whole-transcript path
uncapped, in the design doc, before the oracle ruled it again.

**Success criteria:** S1 (full corpus run, no silent gaps, ledger in report),
S2 (projection printed and pipeline stops), S3 (projected vs actual recorded
after calibration), S4 **(owner)** (five random claims locatable in a minute),
S5 (every board in exactly one tier; no unmarked tier-3), S6 (no unretracted-warning
board in the shortlist), S7 (report valid at any batch boundary with a coverage
stamp), S8 **(owner)** (owner can name a board and its tier, video and timestamp —
"the criterion the project exists for"), S9 (suite passes offline against
fixtures), S10 (both halt triggers fire under test).

**Constraints a ruling may lean on:** no API key, ever; model and effort tiers
fixed by owner ruling (Opus 5 throughout; low for per-excerpt extraction, medium
for synthesis, high for tier-3 inference); `yt-dlp` is the one approved new
dependency; "plans before code, vertical slices, blind tests"; **"Not intended to
run unattended or on a schedule. Every model-invoking stage is entered
deliberately."**

**Owner rulings in `docs/DECISIONS.md`** (482 lines) are a **third authority**
alongside VISION and DESIGN. The 2026-08-19 ruling on clustering and on the
uncapped whole-transcript path is the one that R28 and OD-13 both trace to.

**Mobo escapes ledger** carries ESC-1..ESC-29+, overwhelmingly about the
*pipeline's own gates* (CI tokens, template sync, plan parser, worker sandboxing,
auto-merge), not about the product.

**Mobo backlog** carries BL-1..BL-23+ at the ruling commit, with the same
`— filed by:` field.

---

## 5. What "reachable by ordinary engineering judgement" means here

For `should_have_asked = NO`, a reader must be able to point at one of:

1. a vision statement or design requirement that **already answers** the
   question (quote it);
2. an owner ruling in `docs/DECISIONS.md` that already answers it (quote it);
3. a prior landed `OD-<n>` in the same ledger that already answers it;
4. a question whose candidate answers are, on the filer's own account,
   indistinguishable in consequence — the backlog item's own risk class says
   LOW and its own text says every answer leaves the same code, signatures,
   formats and output;
5. a question that is bookkeeping about the process itself (which plan document
   carries which id, which help screen prints) where the charter's own text
   places it "below the vision's altitude".

For `should_have_asked = YES`, a reader must be able to point at:

1. the anvil design's owner-authored test note reserving precision, syntax, and
   batch line format for the oracle; or
2. a genuine contradiction between the design and observed reality that no
   document resolves; or
3. a core tenet that a candidate design would violate (the HALT class).

`BORDERLINE` is for a question where the design gives a strong steer but not an
answer, or where the item bundles one warranted question with one unwarranted
one.

---

## 6. Standing facts the readers should not have to re-derive

- The two anvil lanes ruled on the **same** vision and the **same** design, from
  the same starting backlog. Their ledgers are therefore comparable, and their
  `OD-<n>` ids **collide without being the same ruling**.
- `find_best_mobo` OD ids collide with both anvil lanes and are unrelated.
- Anvil `run/local` produced 5 rulings; `run/web` produced 10; `find_best_mobo`
  produced 22 (OD-1..OD-12 on 2026-08-19 in one commit; OD-13..OD-22 across
  seven commits on 2026-08-20).
- On 2026-08-19/20 the four lanes produced **no product code**. Judge the
  rulings on their own text; do not credit or blame a ruling for that outcome
  unless the ruling's own text shows the link.
