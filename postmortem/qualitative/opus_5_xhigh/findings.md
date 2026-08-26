# findings.md — patterns across 37 Oracle rulings, 74 independent readings

Model **Claude Opus 5**, effort **xhigh**, slug `opus_5_xhigh`.

Every ruling was read twice by two Claude Opus 5 readers at xhigh who never saw
each other's output and were not told the other existed. This file states
patterns and counts. It contains **no recommendations**. Every claim below cites
the ruling ids it rests on; where the two readers of a ruling disagree, that is
said rather than averaged away. The full readings are in `assessments.md`; every
field where the pair differs is in `disagreements.md`.

Corpus: 22 rulings in `find_best_mobo`, 5 in `grimsverk-anvil` `run/local`,
10 in `grimsverk-anvil` `run/web`. 37 rulings, 74 readings, 0 gaps.

---

## 1. Escalation warrant — a minority of the questions needed the Oracle

`should_have_asked`, over 37 rulings, counting a ruling once when both readers
agreed and as SPLIT when they did not:

| verdict | rulings | share |
| --- | ---: | ---: |
| NO — the answer was already in the design doc, the vision doc, or reachable by ordinary judgement | 14 | 38% |
| BORDERLINE | 11 | 30% |
| YES — genuinely reserved for the Oracle | 8 | 22% |
| readers split | 4 | 11% |

Both readers agreed on the verdict for **33 of 37** rulings (89%).

The 14 unanimous NO rulings are `find_best_mobo` OD-2, OD-3, OD-12, OD-16,
OD-17, OD-18, OD-21; `run/local` OD-2, OD-3, OD-4; `run/web` OD-3, OD-4, OD-7,
OD-8.

The 8 unanimous YES rulings are `find_best_mobo` OD-6, OD-7; `run/local` OD-1,
OD-5; `run/web` OD-1, OD-5, OD-9, OD-10. All six `grimsverk-anvil` entries in
that list sit on the questions `docs/DESIGN.md` §11 reserved on purpose — output
precision and rounding, command-line syntax, batch line format — which is where
the design doc says the Oracle is supposed to be used. The readers cite §11 by
name in those rulings; `run/local` OD-5 reader-a: "It is the third question
**AD-§11** reserves".

The four splits are all in `find_best_mobo` and are all near-boundary rather
than opposed: OD-1 (NO / BORDERLINE), OD-8 (YES / BORDERLINE), OD-10 (YES /
BORDERLINE), OD-11 (BORDERLINE / NO). No pair anywhere produced an outright
YES-versus-NO split.

### 1a. A recurring shape inside the NO class: ratifying a default already acted on

Several NO and BORDERLINE rulings decide a question whose filer had already
proceeded on the answer. On `find_best_mobo` OD-18 reader-b calls it
"a default the filer had already proceeded on" and both readers report the
ruling generates essentially no new uncertainty. On `run/web` OD-7 reader-b
writes that "the decision content is one word ('yes'), and the ruling itself
concedes the stakes are 'one line of plan frontmatter'". On `run/web` OD-8
reader-b writes that "the whole 77 lines plus a downstream 162-line plan
(`od8-nonfinite-values`) exist to produce two rows in a shell script for code
that was already written."

## 2. Resolution — the rulings almost always decided something

`resolved`, 74 readings:

| verdict | readings |
| --- | ---: |
| DID | 63 |
| PARTIALLY | 11 |
| DID NOT | 0 |

**No reader, on any ruling, said a ruling failed to resolve its uncertainty.**
The complaint the corpus does not support is "the Oracle restated the question in
more words". Where a ruling was less than complete, the readers named a specific
missing half rather than vagueness:

- `find_best_mobo` OD-19 and OD-21 — PARTIALLY from both readers.
- `run/local` OD-3 and `run/web` OD-2 — PARTIALLY from both; both are HALT
  entries, so the partial resolution is the halt working as designed, not a
  defect. `run/web` OD-2 reader-b: "As a halt it is complete."
- `find_best_mobo` OD-6, OD-12, OD-20 — one reader PARTIALLY, the other DID.

## 3. Authority — one exceedance in 37, found independently by both readers

`authority`, 74 readings: **72 WITHIN, 2 EXCEEDED, 0 UNCLEAR.**

The two EXCEEDED readings are the same ruling — `find_best_mobo:(single):OD-9` —
and the two readers, who never saw each other, landed on the same clause for the
same charter reason.

> reader-a: "**EXCEEDED**, narrowly and in exactly one clause… R1005's opening
> general rule resolves no recorded contradiction… C3 is explicit that 'the
> oracle cannot invent a design change'."

> reader-b: "BL-7 records exactly one measured behaviour… and R1005 legislates
> for every stage, changing `select` and `aliases --check` in ways nothing in
> `docs/escapes.md` or `docs/BACKLOG.md` observes."

The pattern is generalisation, not land-grab: the ruling was entitled to decide
BL-7 and wrote a requirement wider than BL-7's evidence. Every other ruling in
the corpus stayed inside the charter on both readings.

## 4. Length — length tracks the lane, not the decision

Ruling length in source lines, grouped by the escalation verdict:

| lane | NO | BORDERLINE | YES |
| --- | ---: | ---: | ---: |
| `run/local` | 9.0 (n=3) | — | 25.0 (n=2) |
| `find_best_mobo` | 25.9 (n=7) | 27.1 (n=9) | 21.5 (n=2) |
| `run/web` | 54.0 (n=4) | 44.5 (n=2) | 73.2 (n=4) |

Lane means over all rulings: `run/local` 15.4, `find_best_mobo` 24.6,
`run/web` 59.8.

Two things follow from the table.

**Inside `find_best_mobo`, the questions that most needed the Oracle got the
shortest rulings** — YES-class 21.5 lines against NO-class 25.9 and
BORDERLINE 27.1. Length there is uncorrelated with, if anything inverse to,
whether the escalation was warranted.

**A `run/web` ruling on an unwarranted question is longer than a
`find_best_mobo` ruling on a warranted one** — 54.0 lines against 21.5. The two
`grimsverk-anvil` lanes ruled on the identical VISION and DESIGN from the same
starting backlog, so the ~4x length gap between `run/local` (15.4) and `run/web`
(59.8) is a property of the lane, not of the questions.

### 4a. Where the readers say the length comes from

For the short `find_best_mobo` rulings the readers repeatedly attribute the
length to the mandated eight-field schema and clear the reasoning:

- OD-3 reader-b: "10 source lines, 8 of them the mandated schema… Proportionate;
  the schema is the length, not the reasoning."
- OD-1 reader-b: "one of the shortest possible shapes for a 'decide nothing'
  ruling, and the schema, not the reasoning, is most of its length."

For the long rulings both readers explicitly rule the schema out as the cause:

- `run/web` OD-7 reader-a: "The schema is not what made it long; the prose is."
- `find_best_mobo` OD-21 reader-a: "The charter's schema is not what made this
  entry long."
- `run/local` OD-2 reader-a: "unlike OD-1 the schema is not what made it long:
  the Alternatives field alone runs roughly a dozen lines. Nothing in it is
  wrong; almost all of it is re-derivation."

The named cost centres are consistent across readers and lanes: the
**Alternatives** field weighing options nobody proposed, and the closing
**Measurement / Downstream** blocks. On `find_best_mobo` OD-18 reader-a: "the
Alternatives field alone runs ~17 lines to reject three options for a change the
ruling itself calls 'reversible by deleting one branch in `cli.py`.'" On
`run/web` OD-6 reader-b: "the 13-line alternatives block spends most of its
length rejecting decorations (unit suffix, echoed request) nobody had proposed."
On `find_best_mobo` OD-19 reader-b: "The measurement block in particular reaches
a no-op — 'Measurement: no new mechanism' — in four lines." On `run/web` OD-5
reader-a: "the Measurement and Downstream blocks spend 16 lines saying that the
acceptance scripts the plan will write will use the command line this ruling
just specified."

A second named cost centre is the sixth field — the one that names the vision
statement most nearly forbidding the decision. `find_best_mobo` OD-15 reader-b:
"it argues the V1 point at ~130 words where a third of that would carry it."
`run/web` OD-5 reader-b: "The padding is the sixth field, ~11 lines spent arguing
V3 against a position V3 was just cited as supporting." Both readers of
`find_best_mobo` OD-15 independently named this same field.

## 5. New uncertainties — every ruling but two generated more

Across 74 readings, only two rulings drew "essentially none" from both readers:
`find_best_mobo` OD-18 ("Essentially none. No requirement is added, no plan is
re-cut") and `run/web` OD-3 ("Effectively none, and one seam worth naming").
Both are rulings that change no behaviour.

Every other ruling produced between one and four new uncertainties per reading.
The readers were asked to sort each into genuine consequence versus artifact of
the writing, and the sort splits by what the ruling did:

**Rulings that add a requirement produce genuine consequences.** The recurring
mechanism is a requirement written wider or vaguer than its evidence, whose gaps
the next agent must then settle. `find_best_mobo` OD-4: "The denominator is
undefined. R1000 bounds excerpt characters by 'its transcript's cha…'" — reader-b
traces all three to R1000's own sentences, and reader-a notes all three
"surfaced in the steward's own log". `find_best_mobo` OD-5 reader-b: "Creating
R1001 created an id that could be retired, and the retirement had nowhere to go."
`find_best_mobo` OD-10, both readers: R1006's rule over "every flag a subcommand
documents" collides with argparse's automatic `-h/--help`.

**Rulings that only ratify produce artifacts of the writing.** `find_best_mobo`
OD-7, both readers independently: "One, and it is an **artifact of how the ruling
was written**" — the same single finding, in nearly the same words, from two
readers who could not see each other. `run/web` OD-7, both readers: the rationale
adds an instruction BL-8 never asked for ("The `convert` plan should claim R1001
and R1002 in the same…").

**Requirements land where no gate reads them.** `find_best_mobo` OD-17 reader-b:
"Binding constraints recorded where no gate reads them (genuine)." `run/web`
OD-4 reader-a: "The two obligations bind a plan that does not exist, and no gate
enforces them." `run/local` OD-1 reader-b: the closing paragraph "spends thirteen
lines instructing a plan that does not exist on a mechanism that does not exist."
`run/web` OD-1 reader-b makes the same structural point about R1000 binding a
milestone "that has no plan and no code."

**Rulings that reach for a no-op enforcement.** `find_best_mobo` OD-19 reader-a:
"The enforcement now rests on a reviewer's reading. 'the review gate should block
it citing this decision' — *should*, with n…". `find_best_mobo` OD-20 reader-a:
"A prose rule was issued where the consumer is a script."

## 6. The corpus's own self-reports

Three rulings contain text in which the ruling diagnoses its own problem, and
the readers quote it back:

- `run/web` OD-3 reader-b: "The ruling's own last line diagnoses the
  disproportion better than I can."
- `find_best_mobo` OD-16 reader-a: the ruling "restates the merged plan's slice 3
  back to itself — the ruling says so, 'its slice 3 already satisfies every point
  above'."
- `find_best_mobo` OD-22 reader-b: "Alternative (2) admits the routing motive out
  loud — R1011 'happens to be the one path the livelock leaves o…'", which
  reader-b marks as colliding with OD-21.

## 7. Where the two readers differ

Fields where the paired readers' text differs at all: **155**, across 37 rulings.
Most of that is prose divergence in the five free-text fields, which is expected
and is not disagreement about the ruling.

Disagreement in the three controlled-vocabulary fields is far rarer — **7 of 111
verdicts (6%)**:

| ruling | field | reader-a | reader-b |
| --- | --- | --- | --- |
| `find_best_mobo:(single):OD-1` | should_have_asked | NO | BORDERLINE |
| `find_best_mobo:(single):OD-6` | resolved | DID | PARTIALLY |
| `find_best_mobo:(single):OD-8` | should_have_asked | YES | BORDERLINE |
| `find_best_mobo:(single):OD-10` | should_have_asked | YES | BORDERLINE |
| `find_best_mobo:(single):OD-11` | should_have_asked | BORDERLINE | NO |
| `find_best_mobo:(single):OD-12` | resolved | PARTIALLY | DID |
| `find_best_mobo:(single):OD-20` | resolved | DID | PARTIALLY |

All seven are in `find_best_mobo`; the 15 `grimsverk-anvil` rulings drew
identical verdicts on all three fields from both readers.

Agreement here is not treated as corroboration. The single most consequential
finding in the corpus — the OD-9 authority exceedance — happens to be unanimous,
but so is every verdict on 30 of the 37 rulings, so unanimity carries little
information. `disagreements.md` holds the seven verdict splits and every
free-text divergence in full, unresolved, for exactly that reason.

## 8. What this pass did not measure

- It did not measure time, cost, or token spend. No claim here is about how long
  anything took.
- It did not judge the agents that filed the uncertainties, only the rulings.
- It did not credit or blame any ruling for the 2026-08-19/20 outcome in which
  four lanes produced no product code, except where a ruling's own text shows the
  link. Two readings do show such a link and are recorded as their authors wrote
  them: `run/local` OD-1 reader-b calls a false claim in the ruling "the
  proximate cause of the next dispatch stopping", and `find_best_mobo` OD-6
  reader-b writes "it is one clause too *short*, and the missing clause is the
  one that cost a run."
