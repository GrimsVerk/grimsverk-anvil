# Synthesis — what the 2026-08-20 post-mortem says, and what the template should do about it

Written 2026-08-27 from two inputs:

- `qualitative/` — six independent runs (Claude Fable 5 and Claude Opus 5, each at medium / high / xhigh effort) of the same reader brief over the same 37 oracle rulings, two readers per ruling.
- `analysis/results.md` — the number-based pass: 40 hypotheses, 4 confirmed, 11 falsified, 23 inconclusive, 2 not run.

This file makes recommendations. The files it draws on deliberately do not.

---

## 1. Did the six qualitative runs agree?

Partly.

### 1.1 The headline number did not agree

The brief's main question was `should_have_asked` — was the escalation warranted? Counted over all 74 reader verdicts per run (37 rulings × 2 readers):

| run | YES | BORDERLINE | NO | finished Phase C |
|---|---:|---:|---:|---|
| fable_5_medium | **37** | 23 | 13 | yes |
| fable_5_xhigh | 18 | 25 | 31 | yes |
| opus_5_xhigh | 18 | 26 | 30 | **no** — no `findings.md` |
| opus_5_medium | 15 | 23 | 36 | yes |
| opus_5_high | 13 | 19 | 42 | yes |
| fable_5_high | **1** | 8 | 65 | yes |

Same rulings, same brief, same two-reader design. The answer to "how many escalations were needed" ranges from about half to about none.

**Cause: the brief never defined "escalation".** Two readings are possible — "was it right to file this to the oracle?" and "was it right to send this to a human?" `fable_5_high` took the second reading and therefore said NO on the three gaps the owner's TEST NOTE reserved *on purpose* — "the owner routed this exact question to the oracle in advance" (`fable_5_high/readers/S3__reader-b.md`, anvil:local:OD-1). Five other runs cite the same TEST NOTE to say YES. `fable_5_high/findings.md` §1 noticed the split itself and called it "a field-definition split, not a factual one".

**Second cause: the yardstick was not shared.** Each run built its own `grounding.md` (135 to 349 lines). The three Opus runs added an "oracle charter" section (rules C1–C16) and `opus_5_high` judges rulings against it; the Fable runs have no charter at all. "Frozen" held inside a run, not across runs.

**Observation:** inside a run the two readers agree on ~85% of categorical fields. Across runs the headline flips. Paired readers measure reader noise; they do not measure orchestrator framing, which is where the real variance was.

### 1.2 What every run found anyway

- **Rulings resolved things.** DID = 61–68 of 74 in every run; DID NOT = 0–3 in every run. The owner's fear that rulings "restate the question" is not supported by any run.
- **Authority stayed inside the vision.** WITHIN ≥ 65 of 74 in every run. Only `opus_5_high` has two both-reader EXCEEDED (`anvil:local:OD-3` — the halt; `mobo:OD-9` — one incident generalised to "every pipeline stage").
- **The same rulings are NO everywhere:** mobo OD-2, OD-3, OD-12, OD-16, OD-17, OD-18; anvil web OD-3, OD-7. These are the "why are you even asking" cases.
- **The same rulings are YES in five of six runs:** anvil local OD-1, OD-5; anvil web OD-1, OD-5, OD-9, OD-10 — exactly the three gaps (precision, CLI syntax, batch format) the TEST NOTE left open.
- **The same four stories, in all five reports:**
  1. `BL-3` (`rich` tables) was HALTED in both anvil lanes: the owner filed it and the owner wrote V5 (no runtime deps). Owner vs owner.
  2. `mobo:OD-13` retired R1001. `coverage.sh` reads `Requirements added` and nothing reads `Requirements superseded`, so R1001 sits in the requirement universe forever, the map yields OD-5 every cycle, and OD-19..OD-22 (27% of the mobo ledger) exist only to make a stuck driver harmless. OD-21: *"This does not unstick the driver — nothing an oracle may write can."*
  3. `mobo:OD-6` ordered a fixture from "BL-8's measured 52-variant set" (in no commit); `mobo:OD-7` pinned a regression to "the real B850I review's title" (in a gitignored file). Result: BL-17, BL-18, and the two longest rulings in the shard (OD-16, OD-17) to declare reconstructions. `anvil:local:OD-1` did the milder version — it named `acceptance/S1.sh` before it existed, which BL-5 then had to untangle.
  4. Same design, same question, ~4× the text on the web lane: anvil local mean ~15 lines, anvil web mean ~59. Mobo rulings double in length in the second half of the ledger (OD-1..12 ≈ 17 lines, OD-13..22 ≈ 32).

### 1.3 Run-quality notes worth keeping

- All six sessions were killed by the session quota at least once. All six resumed cleanly from `state.json` + `resume-audit.md`. The write-through-per-ruling rule did its job: no reader file ended mid-block.
- `opus_5_xhigh` also hit `/usr/bin/timeout: Argument list too long` (M-shard prompts were 152–163 KB, over the ~128 KB single-argv cap). Fix was to feed the prompt on stdin. It never reached Phase C.
- Opus reports are longer, tabular, and cite per claim. `opus_5_medium` found two correlations nobody else did: rulings that write `(no vision statement decided this)` got zero YES verdicts (F2), and length tracks how needed the ruling was (F7). Fable reports are terser; `fable_5_medium`'s cross-cutting point — the unneeded rulings were forced by the *process*, not by confused agents — is the most useful single sentence in the six folders.
- Opus was stable across effort (three runs within a few counts of each other). Fable was not (medium and high are the two extremes; xhigh matches Opus).

---

## 2. What actually happened on the night

Short version: the oracle worked. The loop around it did not.

| # | finding | evidence |
|---|---|---|
| 1 | The oracle answered well. | 85–90% DID in every qualitative run; authority within vision. |
| 2 | Rulings did not turn into plans. | H012 falsified: the count of rulings with no plan was *never* zero at any phase-selection point; 58 OD keys, 35 never planned. |
| 3 | Rulings bound to things that did not exist. | mobo OD-6, OD-7; anvil local OD-1 (see §1.2 story 3). Each cost a full unattended session plus a new ruling. |
| 4 | One correct decision stopped the loop. | OD-13 → R1001 superseded → `coverage.sh` livelock → OD-19..22. |
| 5 | Product code was made, then lost. | H024 confirmed: anvil PR #30 (`cli.py`, `convert.py`, `units.py`, +541/−5) merged as `9ae8471b`, now reachable from **zero refs**. Nothing reported it. |
| 6 | Waiting was not the cost. | H003 confirmed: 83 WAIT gaps, median 0 s, p90 3 s, max 554 s. The hours went into design-layer work. |
| 7 | Most unneeded rulings were process-forced. | Queue rule "an item leaves only by being cited from a decision"; driver re-hands escapes until a ruling closes them; LOW items the filer had already "proceeded on the default" still got 45–78-line rulings (anvil web OD-4, OD-7, OD-8). |
| 8 | The evidence was not good enough to measure the loop. | 23/40 hypotheses inconclusive. `pr_number` null on all 18 D1 dispatch rows; `ids_referenced` empty on 0/53 rows; 0/21 anvil rulings carry a byte count. |
| 9 | The same OD dispatched twice gave two different outcomes. | H034 confirmed: mobo:web:OD-6 → PR #110 (backlog only) then #113 (plan), 957 s apart. |

---

## 3. What the template should focus on

Ranked. First is most important.

### 3.1 Close the loop from ruling to code

A ruling is not done until a plan cites it and a slice exists. The driver should pick "ruling with no plan" *before* it picks "file a new uncertainty". Show the number of unplanned rulings in every `run.md`. This is the single largest leak (finding 2).

### 3.2 Give every ruling a "does it exist?" check

A ruling may only bind a requirement to a path, fixture, or string that is in a commit at ruling time. If it is not, the ruling either creates it or says "file X first" and stops there. This removes three of the seven costed cascades (finding 3).

### 3.3 Make LOW items self-clearing

If the filer writes "Risk: LOW … proceeded on the default", the queue closes the item with a one-line citation. No ruling, no eight fields. This removes most of the NO set in §1.2 (finding 7).

### 3.4 Let the oracle stop the driver — and make the driver read supersessions

The oracle knew the loop was stuck and had no way to act. Give it one: a halt file the driver checks each cycle. Separately, `coverage.sh` (and any `ids_from()`-style reader) must honour `Requirements superseded` (finding 4).

### 3.5 Never lose a merge

Every merged PR must appear in `docs/runs/<ts>/run.md` with its SHA and file list. The vision already says "a change nothing can observe is a change nobody can evaluate"; apply it to the factory's own output (finding 5).

### 3.6 Log what you want to measure, before the run

On every dispatch and every result event: `pr_number`, `ids_referenced`, plan path, bytes written, exit code, iteration. Half of the hypothesis pass could not run because these were null (finding 8).

### 3.7 Freeze the words in the prompts

Define "escalation", "resolved", "artifact" in the brief. Ship one shared yardstick across sessions, not one per session. Six runs of the same brief gave 1% to 50% on the headline question (§1.1). Agents in the factory read the template's prompts the same way readers read this one.

### 3.8 Dispatch hygiene

Pass long prompts on stdin, never argv. Write through after every unit of work. Keep `state.json` honest (`opus_5_xhigh`'s was stale on resume; the filesystem had to win).

---

## 4. What to leave alone

- **The ruling schema.** It produces good decisions. Just stop forcing it on LOW items.
- **The two-lane split.** Both anvil lanes reached the same decisions against identical docs; the difference was verbosity, not substance.
- **Checkpoint-and-resume.** Six kills, six clean resumes.
- **The reserved-gap pattern (TEST NOTE).** Every escalation five of six runs called necessary was one the owner had reserved in writing, and all of them resolved.

---

## 5. If only one thing

Do §3.1. The oracle already answers. Make the factory use the answers.

---

## Appendix — how the counts in §1.1 were made

`qualitative/*/readers/*.md` parsed per ruling block; first verdict token after each of `should_have_asked`, `resolved`, `authority`. Ruling ids normalised to `<repo>:<lane>:OD-n`. Both readers counted, continuation files included. Script kept out of the repo; the per-run `findings.md` files report the same totals within ±2 where they report totals at all.
