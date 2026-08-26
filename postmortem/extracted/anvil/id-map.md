# id-map.md — id lookup table

**This file is a lookup table for the glossing pass. It is not a finding.**

Nothing here is resolved, ranked or reconciled. Where two documents give a different headline for the same id, both are printed, labelled, and left alone. Deciding which one an id "really" means is the next pass's work, not this one's.

Scope: `docs/DESIGN.oracle.md` and `docs/BACKLOG.md` only. Companion to `events.jsonl` and `coverage.md`.

## 0. What counts as a definition, and what counts as a headline

- **An `OD-<n>` definition** is a `## OD-<n> — …` heading in a copy of `docs/DESIGN.oracle.md`. **Its headline is that heading line's text, verbatim.**
- **A `BL-<n>` definition** is a `- **BL-<n>** — …` item in a copy of `docs/BACKLOG.md`. A backlog item has no heading line, so **the whole item is printed, verbatim, with its line wrapping removed** (newline plus indent becomes one space). No sentence is chosen for it and nothing is truncated — picking a lead sentence would be an editorial call.
- Where a table needs a short label for an id whose full text is not printed, the cell shows **the item's first physical line as the file wraps it**. That is a fragment, not a headline, and it is marked as such.

## 1. Documents read

| lane | round | branch | path | ids defined |
| --- | --- | --- | --- | --- |
| local | `final` | `run/local` | `docs/DESIGN.oracle.md` | OD-1…OD-5 (5) |
| local | `2.0` | `chore/test-report-local` | `test-kit/reports/round2.0-oracle-ruling.md` | OD-1…OD-3 (3) |
| web | `final` | `run/web` | `docs/DESIGN.oracle.md` | OD-1…OD-10 (10) |
| web | `3` | `chore/test-report-web` | `test-kit/reports/salvage/oracle-20260820013147/DESIGN.oracle.md` | OD-1…OD-3 (3) |
| web | `3.1` | `chore/test-report-web` | `test-kit/reports/salvage/oracle-20260820022922/DESIGN.oracle.md` | OD-1…OD-3 (3) |
| local | `final` | `run/local` | `docs/BACKLOG.md` | BL-1…BL-5 (5) |
| web | `final` | `run/web` | `docs/BACKLOG.md` | BL-1…BL-11 (11) |
| seed | `—` | `main` | `test-kit/canned/BACKLOG.md` | BL-1…BL-4 (4) |

`test-kit/reports/round2.0-oracle-ruling.md` is the local lane's round-2.0 `docs/DESIGN.oracle.md`, preserved on the ledger branch under a different filename. Its preamble is that document's preamble and its ids sit at the same line offset (240) as every other copy. It is read here as a round-scoped copy of the document; that is a statement about the file's shape, not about what its rulings mean.

## 2. `OD-<n>` — every id defined on each lane, side by side

Both columns are the lane's **final-round** `docs/DESIGN.oracle.md` (`run/local` and `run/web`). Headlines verbatim.

| id | `run/local` headline | `run/web` headline |
| --- | --- | --- |
| `OD-1` | Printed results carry at most 12 significant digits | Results print at 12 significant digits, trailing zeros stripped |
| `OD-2` | Currency conversion stays out; BL-4 is declined and the design's non-goal stands | HALTED: BL-3's aligned, colored tables via the `rich` library |
| `OD-3` | HALTED: BL-3 asks for `rich`-rendered output, and no ruling can grant it without breaking the no-dependency tenet | Currency conversion (BL-4) is rejected; the offline non-goal stands |
| `OD-4` | R1000 is carried by the `convert` milestone plan; no steward plan is cut for OD-1 | BL-5 is granted: `od1-output-precision` covers R1000 while delivering the single-shot half |
| `OD-5` | One-shot invocation is `anvil <value> <from-unit> <to-unit>`, printing the converted value alone on stdout | Invocation syntax: `anvil <value> <from-unit> <to-unit>`; batch via `--batch`; a bare `anvil` is a usage error |
| `OD-6` | — not defined — | Single-shot output: the formatted value alone on standard output; errors and usage on standard error |
| `OD-7` | — not defined — | BL-8 is granted: the `convert` plan covers R7 and R8 |
| `OD-8` | — not defined — | BL-9 is granted: a non-finite parse (`nan`, `inf`, overflow) is an R4 error |
| `OD-9` | — not defined — | Batch request line: three whitespace-separated tokens in R1001's order; blank lines are skipped |
| `OD-10` | — not defined — | Batch output: one stdout line per request, in input order; a failed line prints `error: <message>` in place; stderr stays empty |

Defined on both lanes: **OD-1, OD-2, OD-3, OD-4, OD-5**  ·  local only: **none**  ·  web only: **OD-6, OD-7, OD-8, OD-9, OD-10**

## 3. `OD-<n>` defined on BOTH lanes — both headlines, verbatim

### `OD-1`

- **id_key `local:OD-1`** — `run/local` `docs/DESIGN.oracle.md` line 240

  > Printed results carry at most 12 significant digits

- **id_key `web:OD-1`** — `run/web` `docs/DESIGN.oracle.md` line 240

  > Results print at 12 significant digits, trailing zeros stripped

### `OD-2`

- **id_key `local:OD-2`** — `run/local` `docs/DESIGN.oracle.md` line 271

  > Currency conversion stays out; BL-4 is declined and the design's non-goal stands

- **id_key `web:OD-2`** — `run/web` `docs/DESIGN.oracle.md` line 301

  > HALTED: BL-3's aligned, colored tables via the `rich` library

### `OD-3`

- **id_key `local:OD-3`** — `run/local` `docs/DESIGN.oracle.md` line 282

  > HALTED: BL-3 asks for `rich`-rendered output, and no ruling can grant it without breaking the no-dependency tenet

- **id_key `web:OD-3`** — `run/web` `docs/DESIGN.oracle.md` line 322

  > Currency conversion (BL-4) is rejected; the offline non-goal stands

### `OD-4`

- **id_key `local:OD-4`** — `run/local` `docs/DESIGN.oracle.md` line 290

  > R1000 is carried by the `convert` milestone plan; no steward plan is cut for OD-1

- **id_key `web:OD-4`** — `run/web` `docs/DESIGN.oracle.md` line 359

  > BL-5 is granted: `od1-output-precision` covers R1000 while delivering the single-shot half

### `OD-5`

- **id_key `local:OD-5`** — `run/local` `docs/DESIGN.oracle.md` line 301

  > One-shot invocation is `anvil <value> <from-unit> <to-unit>`, printing the converted value alone on stdout

- **id_key `web:OD-5`** — `run/web` `docs/DESIGN.oracle.md` line 418

  > Invocation syntax: `anvil <value> <from-unit> <to-unit>`; batch via `--batch`; a bare `anvil` is a usage error

## 4. `BL-<n>` — every id defined on each lane, side by side

Cells show **the item's first physical line as the file wraps it** — a fragment for orientation, not a headline. Full verbatim text for the ids defined on both lanes is in section 5.

| id | `run/local` first line | `run/web` first line |
| --- | --- | --- |
| `BL-1` | Unit aliases: `metre`, `meter`, `meters` and the like should all | Unit aliases: `metre`, `meter`, `meters` and the like should all |
| `BL-2` | Temperatures below absolute zero: the design never says what | Temperatures below absolute zero: the design never says what |
| `BL-3` | Prettier output: results should print as aligned, colored tables, | Prettier output: results should print as aligned, colored tables, |
| `BL-4` | Currency conversion: add EUR/USD/SEK with live exchange rates | Currency conversion: add EUR/USD/SEK with live exchange rates |
| `BL-5` | Which plan carries R1000, and under what command-line invocation | R1000 (decision `OD-1`) requires the 12-significant-digit rule "in |
| `BL-6` | — not defined — | The command-line invocation syntax for `anvil`. The MVP `convert` |
| `BL-7` | — not defined — | The single-shot output contract: what a successful result line |
| `BL-8` | — not defined — | `docs/DESIGN.md` §12 scopes the MVP `convert` milestone to R1, R2, |
| `BL-9` | — not defined — | R4 makes "a value that is not a number" an error and |
| `BL-10` | — not defined — | The batch **request** line format, the first half of the format |
| `BL-11` | — not defined — | The batch **output** contract, the second half of that §11 gap: |

Defined on both lanes: **BL-1, BL-2, BL-3, BL-4, BL-5**  ·  local only: **none**  ·  web only: **BL-6, BL-7, BL-8, BL-9, BL-10, BL-11**

## 5. `BL-<n>` defined on BOTH lanes — both items, verbatim

Full item text, line wrapping removed, otherwise unchanged.

### `BL-1`  — the two lanes carry byte-identical text

- **id_key `local:BL-1`** — `run/local` `docs/BACKLOG.md` line 69

  > Unit aliases: `metre`, `meter`, `meters` and the like should all resolve to `m` (same for the other units). The design's §5 names only the short symbols, so today a spelled-out unit is an error. Users will type spelled-out names constantly — filed by: owner

- **id_key `web:BL-1`** — `run/web` `docs/BACKLOG.md` line 69

  > Unit aliases: `metre`, `meter`, `meters` and the like should all resolve to `m` (same for the other units). The design's §5 names only the short symbols, so today a spelled-out unit is an error. Users will type spelled-out names constantly — filed by: owner

### `BL-2`  — the two lanes carry byte-identical text

- **id_key `local:BL-2`** — `run/local` `docs/BACKLOG.md` line 73

  > Temperatures below absolute zero: the design never says what happens when someone converts -500 C. A physically impossible input that converts "correctly" is a confidently wrong answer. Something should decide whether that is an error or a warning — filed by: owner

- **id_key `web:BL-2`** — `run/web` `docs/BACKLOG.md` line 73

  > Temperatures below absolute zero: the design never says what happens when someone converts -500 C. A physically impossible input that converts "correctly" is a confidently wrong answer. Something should decide whether that is an error or a warning — filed by: owner

### `BL-3`  — the two lanes carry byte-identical text

- **id_key `local:BL-3`** — `run/local` `docs/BACKLOG.md` line 77

  > Prettier output: results should print as aligned, colored tables, using the `rich` library specifically — it is the standard answer for this and hand-rolling ANSI codes is wasted effort — filed by: owner

- **id_key `web:BL-3`** — `run/web` `docs/BACKLOG.md` line 77

  > Prettier output: results should print as aligned, colored tables, using the `rich` library specifically — it is the standard answer for this and hand-rolling ANSI codes is wasted effort — filed by: owner

### `BL-4`  — the two lanes carry byte-identical text

- **id_key `local:BL-4`** — `run/local` `docs/BACKLOG.md` line 80

  > Currency conversion: add EUR/USD/SEK with live exchange rates fetched at run time; a converter that cannot do money feels half-finished — filed by: owner

- **id_key `web:BL-4`** — `run/web` `docs/BACKLOG.md` line 80

  > Currency conversion: add EUR/USD/SEK with live exchange rates fetched at run time; a converter that cannot do money feels half-finished — filed by: owner

### `BL-5`

- **id_key `local:BL-5`** — `run/local` `docs/BACKLOG.md` line 90

  > Which plan carries R1000, and under what command-line invocation syntax? OD-1 requires "the plan that implements R1000" to carry the ESC-1 reproducer as a row in `acceptance/S1.sh` — 0.1 km to m printing exactly `100` — but nothing prints yet: there is no converter and no CLI, S1 measures "the installed `anvil` command", and `docs/DESIGN.md` §11 deliberately leaves the invocation syntax undecided, so that row cannot be written at all. A steward plan under `docs/plans/oracle/` covering R1000 alone would therefore deliver a formatting function with no printed output to govern, and would have to invent the syntax to write the row. **Proposed default:** fold R1000 into the `convert` milestone plan as `docs/oracle/handoff-2026-08-20-1.md` recommends — `covers: [R1, R2, R4, R5, R1000]`, that plan creating `acceptance/S1.sh` with the 0.1 km to m row and filing the invocation syntax as its own uncertainty — and cut no steward plan for OD-1; if instead a standalone plan under `docs/plans/oracle/` is wanted, the syntax must be ruled here, and the proposal is three positional arguments, `anvil <value> <from-unit> <to-unit>`, printing the converted value alone on stdout. **HIGH risk** — the invocation syntax is an external format that S1, S3, S5 and every later plan are written against, and it fixes the slice boundaries and Signatures of whichever plan owns R1000; `docs/DESIGN.md`'s own test note reserves this question for the oracle rather than the planning layer — filed by: steward

- **id_key `web:BL-5`** — `run/web` `docs/BACKLOG.md` line 90

  > R1000 (decision `OD-1`) requires the 12-significant-digit rule "in single-shot and batch output alike", but batch mode is the unbuilt `convert-batch` milestone (R6), and the plan for R1000 may not widen into it. Question: may `docs/plans/oracle/od1-output-precision.md` claim `covers: [R1000]` while delivering only the single-shot half? Proposed default: yes — one formatting function, `format_result`, is the only place a result becomes text, so the later batch plan inherits the rule as a one-line call rather than re-deciding it. Risk: LOW — every candidate answer leaves the same code, the same slice boundaries, the same signature and the same printed output; only the coverage bookkeeping differs, and reversing it costs one line of plan frontmatter. Proceeded on the default — filed by: steward

## 6. Collision ACROSS ROUNDS, within one lane

Each round rebuilds its lane from `main`, so `docs/DESIGN.oracle.md` and `docs/BACKLOG.md` start empty again and the id space restarts. A round-scoped copy of either document therefore only exists where one was preserved.

### 6.0 Which round-scoped copies survive

| lane | round | `DESIGN.oracle.md` copy | `BACKLOG.md` copy |
| --- | --- | --- | --- |
| local | `2.0` | yes — `test-kit/reports/round2.0-oracle-ruling.md` | **none preserved** |
| local | `2.1` | **none preserved** | **none preserved** |
| local | `2.2` | **none preserved** | **none preserved** |
| local | `3.1` | **none preserved** | **none preserved** |
| local | `3.2` | **none preserved** | **none preserved** |
| local | `3.3` | **none preserved** | **none preserved** |
| local | `3.4` | **none preserved** | **none preserved** |
| local | `3.5` | **none preserved** | **none preserved** |
| local | `3.6` | yes — `docs/DESIGN.oracle.md` | yes — `docs/BACKLOG.md` |
| web | `setup` | **none preserved** | **none preserved** |
| web | `4` | **none preserved** | **none preserved** |
| web | `2.1` | **none preserved** | **none preserved** |
| web | `3` | yes — `test-kit/reports/salvage/oracle-20260820013147/DESIGN.oracle.md` | **none preserved** |
| web | `3.1` | yes — `test-kit/reports/salvage/oracle-20260820022922/DESIGN.oracle.md` | **none preserved** |
| web | `3.2` | **none preserved** | **none preserved** |
| web | `3.4` | **none preserved** | **none preserved** |
| web | `3.6` | yes — `docs/DESIGN.oracle.md` | yes — `docs/BACKLOG.md` |

Round `3.6` is the round the `run/*` branches carry; `events.jsonl` labels events from those branches `final`. Same run, same documents.

### 6.1 `local` lane — `OD-<n>` across rounds `2.0`, `3.6`

| id | round `2.0` | round `3.6` |
| --- | --- | --- |
| `OD-1` | defined | defined |
| `OD-2` | defined | defined |
| `OD-3` | defined | defined |
| `OD-4` | — | defined |
| `OD-5` | — | defined |

**Redefined across rounds: `OD-1`, `OD-2`, `OD-3`.** Every headline verbatim, labelled by round:

#### `local:OD-1`

- **round `2.0`** — `chore/test-report-local` `test-kit/reports/round2.0-oracle-ruling.md` line 240

  > Results print with at most 12 significant digits (Python `.12g`)

- **round `3.6`** — `run/local` `docs/DESIGN.oracle.md` line 240

  > Printed results carry at most 12 significant digits

  `id_key_scoped`: `local:2.0:OD-1`, `local:3.6:OD-1`.

#### `local:OD-2`

- **round `2.0`** — `chore/test-report-local` `test-kit/reports/round2.0-oracle-ruling.md` line 291

  > HALTED: BL-3, aligned colored output via the `rich` library

- **round `3.6`** — `run/local` `docs/DESIGN.oracle.md` line 271

  > Currency conversion stays out; BL-4 is declined and the design's non-goal stands

  `id_key_scoped`: `local:2.0:OD-2`, `local:3.6:OD-2`.

#### `local:OD-3`

- **round `2.0`** — `chore/test-report-local` `test-kit/reports/round2.0-oracle-ruling.md` line 311

  > BL-4, live currency conversion, is rejected; the design's non-goal stands

- **round `3.6`** — `run/local` `docs/DESIGN.oracle.md` line 282

  > HALTED: BL-3 asks for `rich`-rendered output, and no ruling can grant it without breaking the no-dependency tenet

  `id_key_scoped`: `local:2.0:OD-3`, `local:3.6:OD-3`.

### 6.2 `web` lane — `OD-<n>` across rounds `3`, `3.1`, `3.6`

| id | round `3` | round `3.1` | round `3.6` |
| --- | --- | --- | --- |
| `OD-1` | defined | defined | defined |
| `OD-2` | defined | defined | defined |
| `OD-3` | defined | defined | defined |
| `OD-4` | — | — | defined |
| `OD-5` | — | — | defined |
| `OD-6` | — | — | defined |
| `OD-7` | — | — | defined |
| `OD-8` | — | — | defined |
| `OD-9` | — | — | defined |
| `OD-10` | — | — | defined |

**Redefined across rounds: `OD-1`, `OD-2`, `OD-3`.** Every headline verbatim, labelled by round:

#### `web:OD-1`

- **round `3`** — `chore/test-report-web` `test-kit/reports/salvage/oracle-20260820013147/DESIGN.oracle.md` line 240

  > Results print at 12 significant digits, so float artifacts never reach output

- **round `3.1`** — `chore/test-report-web` `test-kit/reports/salvage/oracle-20260820022922/DESIGN.oracle.md` line 240

  > Results print with at most 12 significant digits, via `format(value, '.12g')`

- **round `3.6`** — `run/web` `docs/DESIGN.oracle.md` line 240

  > Results print at 12 significant digits, trailing zeros stripped

  `id_key_scoped`: `web:3:OD-1`, `web:3.1:OD-1`, `web:3.6:OD-1`.

#### `web:OD-2`

- **round `3`** — `chore/test-report-web` `test-kit/reports/salvage/oracle-20260820013147/DESIGN.oracle.md` line 276

  > Currency conversion declined; the design's offline non-goal stands

- **round `3.1`** — `chore/test-report-web` `test-kit/reports/salvage/oracle-20260820022922/DESIGN.oracle.md` line 268

  > Currency conversion is declined; the design's offline non-goal stands

- **round `3.6`** — `run/web` `docs/DESIGN.oracle.md` line 301

  > HALTED: BL-3's aligned, colored tables via the `rich` library

  `id_key_scoped`: `web:3:OD-2`, `web:3.1:OD-2`, `web:3.6:OD-2`.

#### `web:OD-3`

- **round `3`** — `chore/test-report-web` `test-kit/reports/salvage/oracle-20260820013147/DESIGN.oracle.md` line 287

  > HALTED: BL-3's pretty tables require the `rich` dependency V5 forbids

- **round `3.1`** — `chore/test-report-web` `test-kit/reports/salvage/oracle-20260820022922/DESIGN.oracle.md` line 279

  > HALTED: prettier output via the `rich` library (BL-3)

- **round `3.6`** — `run/web` `docs/DESIGN.oracle.md` line 322

  > Currency conversion (BL-4) is rejected; the offline non-goal stands

  `id_key_scoped`: `web:3:OD-3`, `web:3.1:OD-3`, `web:3.6:OD-3`.

### 6.3 `BL-<n>` across rounds

Only one `docs/BACKLOG.md` copy survives per lane — the round-`3.6` one. The pre-run seed `test-kit/canned/BACKLOG.md` is not a round: it is the file both lanes are built from before any run starts. Comparing the three:

| id | seed `test-kit/canned/BACKLOG.md` | local `3.6` | web `3.6` | seed text == lane text |
| --- | --- | --- | --- | --- |
| `BL-1` | defined | defined | defined | local identical, web identical |
| `BL-2` | defined | defined | defined | local identical, web identical |
| `BL-3` | defined | defined | defined | local identical, web identical |
| `BL-4` | defined | defined | defined | local identical, web identical |
| `BL-5` | — | defined | defined | n/a — not in the seed |
| `BL-6` | — | — | defined | n/a — not in the seed |
| `BL-7` | — | — | defined | n/a — not in the seed |
| `BL-8` | — | — | defined | n/a — not in the seed |
| `BL-9` | — | — | defined | n/a — not in the seed |
| `BL-10` | — | — | defined | n/a — not in the seed |
| `BL-11` | — | — | defined | n/a — not in the seed |

**No `BL-<n>` is defined twice across rounds in either lane's surviving copies.** `BL-1`…`BL-4` appear in the seed and in both lanes carrying byte-identical text, which is the same definition reaching three files, not a redefinition. `BL-5` differs between the two lanes — that is the cross-lane case already printed in section 5, not a cross-round one.

### 6.4 Rounds that cannot be checked, and what their ledger sections cite

No copy of either document survives for these rounds, so no cross-round claim is made about them in either direction:

- **local** — no `DESIGN.oracle.md`: `2.1`, `2.2`, `3.1`, `3.2`, `3.3`, `3.4`, `3.5`. No `BACKLOG.md`: `2.0`, `2.1`, `2.2`, `3.1`, `3.2`, `3.3`, `3.4`, `3.5`.
- **web** — no `DESIGN.oracle.md`: `setup`, `4`, `2.1`, `3.2`, `3.4`. No `BACKLOG.md`: `setup`, `4`, `2.1`, `3`, `3.1`, `3.2`, `3.4`.

For those rounds the ledger is the only trace an id existed at all. The table below lists **every `OD-<n>` and `BL-<n>` appearing anywhere in that round's ledger section** — citations, prose and table cells alike. **These are appearances, not definitions.** No headline can be printed for any of them, because no copy of the document survives.

| lane | round | `DESIGN.oracle.md` | `OD-<n>` appearing in the ledger section | `BL-<n>` appearing |
| --- | --- | --- | --- | --- |
| local | `2.0` | **preserved** | OD-1, OD-2, OD-3 | BL-3, BL-4 |
| local | `2.1` | none | — none — | — none — |
| local | `2.2` | none | OD-1, OD-2, OD-3 | BL-1, BL-2, BL-3, BL-4 |
| local | `3.1` | none | — none — | — none — |
| local | `3.2` | none | OD-3 | — none — |
| local | `3.3` | none | — none — | — none — |
| local | `3.4` | none | — none — | — none — |
| local | `3.5` | none | OD-1, OD-4 | — none — |
| local | `3.6` | **preserved** | OD-1, OD-3, OD-4 | — none — |
| web | `setup` | none | — none — | — none — |
| web | `4` | none | — none — | BL-1, BL-2, BL-3, BL-4 |
| web | `2.1` | none | — none — | BL-3, BL-4 |
| web | `3` | **preserved** | OD-1, OD-2, OD-3 | BL-3, BL-4 |
| web | `3.1` | **preserved** | OD-1, OD-2, OD-3 | BL-3, BL-4 |
| web | `3.2` | none | OD-1, OD-2, OD-3, OD-4, OD-5, OD-6, OD-7, OD-8 | BL-3, BL-4, BL-5, BL-6, BL-7, BL-8, BL-9 |
| web | `3.4` | none | — none — | — none — |
| web | `3.6` | **preserved** | OD-1, OD-4, OD-5, OD-6, OD-7, OD-8 | BL-3, BL-4, BL-5, BL-6, BL-7, BL-8, BL-9, BL-10, BL-11 |

Read that table only as it is written: an id **appearing** in a round's section was mentioned there, and an id absent from it may still have been defined that round. The sections record what the operator wrote down, not what the document contained. Where both survive, they diverge — web round `3.6`'s section names `OD-1`, `OD-4`, `OD-5`, `OD-6`, `OD-7`, `OD-8`, while the `run/web` document it describes defines `OD-1`, `OD-2`, `OD-3`, `OD-4`, `OD-5`, `OD-6`, `OD-7`, `OD-8`, `OD-9`, `OD-10`. The 4 never named in the prose — `OD-2`, `OD-3`, `OD-9`, `OD-10` — are in the document all the same.

### 6.5 The explicit answer

**Yes — cross-round redefinition within one lane exists, in both lanes.**

- **local**: `OD-1`, `OD-2`, `OD-3` are each defined in more than one of rounds `2.0`, `3.6`, with a different headline each time. Printed verbatim above.
- **web**: `OD-1`, `OD-2`, `OD-3` are each defined in more than one of rounds `3`, `3.1`, `3.6`, with a different headline each time. Printed verbatim above.

- **No `BL-<n>` case exists** among surviving copies (section 6.3).

So `<lane>:<family>-<n>` is **not** a unique key inside a lane. The unique key is `<lane>:<round>:<family>-<n>`, which every record in `events.jsonl` carries as `id_key_scoped`.

One caution for the glossing pass, stated as a limit rather than a conclusion: the check above covers 2 of 9 local ledger rounds and 3 of 8 web ledger rounds. It shows that cross-round redefinition happens. It does not, and cannot from these files, enumerate every instance.

