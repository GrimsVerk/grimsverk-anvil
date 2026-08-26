# findings.md — patterns across 37 rulings, read twice each

**Produced by: Claude Opus 5, effort medium (slug `opus_5_medium`).**

MODEL: Claude Opus 5 (`claude-opus-5`) · EFFORT: medium · SLUG: `opus_5_medium`

Corpus: 37 oracle rulings — 22 in `find_best_mobo` (single lane), 5 in
`grimsverk-anvil` `run/local`, 10 in `grimsverk-anvil` `run/web`. Each was read by
two independent readers, giving **74 assessments** and **111 paired categorical
judgements** (37 rulings x 3 categorical fields).

Every reading is in `assessments.md`, unedited. Every place the readers differ is in
`disagreements.md`, unresolved. This file records only what recurs, with counts.

**This file contains no recommendations.** It describes what the rulings do. It does
not say what the oracle, the template or the process should become.

Line counts here are measured from the ruling body as it sits in the ledger
(`corpus/*-DESIGN.oracle.md`), heading line included. Corpus total: **1179 lines**.

---

## F1 — Most escalations were not warranted

Across all 74 readings of `should_have_asked`:

| verdict | readings | share |
|---|---|---|
| NO — the answer was already available | 36 | 49% |
| BORDERLINE | 23 | 31% |
| YES — escalation warranted | 13 | 18% |
| split within one reading | 2 | 3% |

Both readers independently said **NO** on 15 of 37 rulings: `mobo:OD-1`, `OD-2`,
`OD-3`, `OD-9`, `OD-11`, `OD-12`, `OD-14`, `OD-16`, `OD-17`, `OD-18`;
`anvil:run/local:OD-3`; `anvil:run/web:OD-3`, `OD-4`, `OD-7`, `OD-8`.

Both readers independently said **YES** on 5: `anvil:run/local:OD-5`;
`anvil:run/web:OD-1`, `OD-5`, `OD-9`, `OD-10`. Four of those five are in one lane.

Both said **BORDERLINE** on 8: `mobo:OD-7`, `OD-10`, `OD-13`, `OD-15`, `OD-19`,
`OD-20`, `OD-22`; `anvil:run/web:OD-6`.

The two split readings are Reader A on `anvil:run/local:OD-2` ("YES for the
escalation as such, NO for the difficulty") and Reader A on `anvil:run/local:OD-4`
("NO on the merits, YES once filed"). Both split the verdict the same way: the
question was easy, but the process still required a citing decision once the item
existed.

## F2 — The ruling's own opt-out marks the unnecessary escalations

Twelve of the 37 rulings decline to name a vision statement, writing
`(no vision statement decided this)` in the field the charter reserves for it:
`mobo:OD-1`, `OD-2`, `OD-3`, `OD-10`, `OD-11`, `OD-12`, `OD-18`, `OD-19`, `OD-20`;
`anvil:run/local:OD-4`; `anvil:run/web:OD-4`, `OD-7`.

Verdicts on those 12 rulings, 24 readings:

| verdict | readings |
|---|---|
| NO | 16 |
| BORDERLINE | 7 |
| split | 1 |
| **YES** | **0** |

**All 13 YES verdicts in the corpus fall on the 25 rulings that did cite a vision
statement.** No reader, on either side of the pairing, judged escalation warranted
for any ruling whose own author recorded that the vision did not decide it.

## F3 — The rulings almost always resolved the question

Across all 74 readings of `resolved`: **DID 63 (85%)**, PARTIALLY 10 (14%),
DID NOT 1 (1%).

The 11 non-DID readings sit on only 7 rulings: `mobo:OD-6`, `OD-12`, `OD-19`,
`OD-20`, `OD-21`; `anvil:run/local:OD-3`; `anvil:run/web:OD-2`. Both readers said
PARTIALLY on three of them — `mobo:OD-12`, `mobo:OD-21`, `anvil:run/local:OD-3`.
The single **DID NOT** in the corpus is Reader B on `anvil:run/web:OD-2`.

Restating rather than resolving is therefore rare, and where it occurs the ruling
usually says so in its own text — `mobo:OD-21` states "This does not unstick the
driver — nothing an oracle may write can", and both readers cite that sentence.

## F4 — Authority was almost never judged exceeded

Across all 74 readings of `authority`: **WITHIN 70 (95%)**, EXCEEDED 3, UNCLEAR 1.

The four dissenting readings are Reader B on `mobo:OD-5` (EXCEEDED), Reader B on
`mobo:OD-9` (EXCEEDED), Reader B on `mobo:OD-12` (UNCLEAR), and Reader A on
`mobo:OD-20` (EXCEEDED). **No ruling was called EXCEEDED by both readers**, and all
four fall in one repo.

## F5 — Two rulings refuse to decide, and both are the same uncertainty

`anvil:run/local:OD-3` and `anvil:run/web:OD-2` are the only rulings in the corpus
whose headings begin `HALTED`. Both rule on `BL-3` — the request for `rich`-rendered
tables. Both quote the same tenet verbatim: V5, "No runtime dependency may be added:
the Python standard library is the whole toolbox, and a diff that adds one violates
this tenet."

Both abandon the eight-field schema for a three-field one: `Tenet relied on`,
`What a decision would have said`, `What it needs from the owner`.

Both name the same reason for not deciding — the conflict is owner against owner.
`run/local:OD-3`: "This is an owner-vs-owner conflict — the owner filed BL-3 and the
owner wrote V5". `run/web:OD-2`: "it is the vision in conflict with its own author,
which is the one case this ledger records instead of deciding."

The two lanes had byte-identical vision and design documents. They reached the same
halt independently. These two rulings also carry three of the corpus's eleven
non-DID readings.

## F6 — Ruling length is not stable, and grows inside a single run

| lane | rulings | total lines | mean lines |
|---|---|---|---|
| `find_best_mobo` (single lane) | 22 | 519 | 23.6 |
| `anvil` `run/local` | 5 | 72 | 14.4 |
| `anvil` `run/web` | 10 | 588 | 58.8 |

The two anvil lanes ran against identical vision and design documents and produced
rulings four times apart in mean length.

Within the mobo ledger the growth is monotone by half: `OD-1`..`OD-12` mean **16.8**
lines; `OD-13`..`OD-22` mean **31.8** lines. The shortest rulings in the corpus are
`anvil:run/local:OD-3` (6), then `mobo:OD-2`, `mobo:OD-3` and
`anvil:run/local:OD-2` at 9 each. The three longest are `anvil:run/web:OD-10` (87),
`OD-8` (76) and `OD-9` (74).

## F7 — Length tracks how badly the escalation was needed

Grouping the 37 rulings by the verdict both readers agreed on:

| both readers said | rulings | mean lines |
|---|---|---|
| NO | 15 | 28.1 |
| BORDERLINE | 8 | 32.0 |
| YES | 5 | 61.6 |

Lane is a confound: four of the five both-YES rulings are in `run/web`, the longest
lane. Inside `run/web` alone the order survives but the gap narrows — both-NO
(`OD-3` 35, `OD-4` 57, `OD-7` 44, `OD-8` 76) mean **53.0**; both-YES (`OD-1` 59,
`OD-5` 69, `OD-9` 74, `OD-10` 87) mean **72.25**.

The relation is not clean. `mobo:OD-17` runs 42 lines on a question both readers
called NO, and `anvil:run/local:OD-5` settles a question both called YES in 19.

## F8 — Twenty requirements added, one superseded, and the one supersession
consumes the end of a ledger

Twenty of the 37 rulings add a requirement: `R1000`..`R1011` in mobo (12 rulings),
`R1000`..`R1001` in `run/local` (2), `R1000`..`R1005` in `run/web` (6).

**Exactly one ruling in the whole corpus supersedes a requirement**: `mobo:OD-13`,
which supersedes `R1001`.

That single supersession is the subject of the last four mobo rulings. `mobo:OD-20`
records the mechanism: "`coverage.sh`'s `ids_from()` reads `docs/DESIGN.md` §5 and
column-anchored `**Requirements added:**` lines from this ledger, and nothing reads
`**Requirements superseded:**`; this ledger is append-only, so R1001 sits in the
requirement universe permanently". `mobo:OD-22` records the consequence: "the map
permanently yields OD-5, and the driver can never again reach orchestration,
milestone planning or acceptance."

`OD-19`, `OD-20`, `OD-21` and `OD-22` are 141 of the mobo ledger's 519 lines — **27%
of that ledger, and 12% of the whole corpus, spent on the consequences of one
supersession**. All four are among the rulings the readers judged BORDERLINE or NO;
none was judged YES by either reader.

## F9 — Vision use concentrates on a handful of statements

Of the 25 rulings that cite a statement:

- mobo cites `V1` five times (`OD-6`, `OD-7`, `OD-14`, `OD-16`, `OD-17`), `V3` three
  times (`OD-4`, `OD-9`, `OD-21`), and `V2`, `V4`, `V10` once each. `V5`–`V9` and
  `V11`–`V14` are never relied on by any ruling.
- anvil cites `V3` five times, `V2` three, `V1` two, `V5` two, across both lanes.

Two mobo rulings — `OD-15` and `OD-22` — rely not on a numbered vision statement but
on the durable-evidence sentence, "When a decision alters behaviour that no existing
check, test, run report or review artifact would notice, adding the thing that
notices is part of the decision." `grounding.md` identified that clause as the one
place the vision authorises an oracle to add scope beyond the question asked. Both
readers judged both rulings WITHIN authority.

The `Vision statements against` field — the sixth field, which the charter says makes
the fifth honest — is filled with `(none)` on the same 12 rulings that take the
opt-out, and with a real counter-statement on the other 25.

## F10 — The readers agreed on verdicts and disagreed on consequences

| field | paired judgements | disagreements | agreement |
|---|---|---|---|
| `should_have_asked` | 37 | 9 | 76% |
| `resolved` | 37 | 4 | 89% |
| `authority` | 37 | 4 | 89% |
| **all three** | **111** | **17** | **85%** |

The two non-categorical fields diverge far more. The readers named **different sets
of downstream ids** in `new_uncertainties` for **24 of 37** rulings, and chose **a
different passage** as the most revealing one for **18 of 37**.

On `mobo:OD-1` Reader A's quote is "no work an agent here may lawfully do" while
Reader B's is "every viable fix BL-12 lists lives in owner-owned gate paths". On
`anvil:run/local:OD-1` Reader A quotes "`100.00000000000001` is the binary
representation's noise presented as if it were a result" and Reader B quotes "an
artifact digit is a wrong number presented confidently — V1's worst output". The
pairs describe the same ruling and select different sentences as its point.

## F11 — Disagreement concentrates on thirteen rulings

Thirteen of 37 rulings carry at least one categorical disagreement. Four carry two:
`mobo:OD-5` (`should_have_asked` and `authority`), `mobo:OD-6`
(`should_have_asked` and `resolved`), `mobo:OD-20` (`resolved` and `authority`),
`anvil:run/web:OD-2` (`should_have_asked` and `resolved`). No ruling drew three.

The remaining 24 rulings drew identical categorical verdicts from both readers.

Nine of the thirteen are in `find_best_mobo`; three in `run/local`; one in
`run/web`. `run/web` produced the corpus's longest rulings and its most consistent
pairings — nine of its ten rulings drew identical verdicts on all three fields.
