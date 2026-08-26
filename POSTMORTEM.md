# Post-mortem — the grimsverk-anvil delivery experiment

This branch carries a **mechanical event skeleton** of the experiment: what
happened, when, on which lane, from which file. It does not say what any of it
*means*. Interpretation is a later pass; this one is evidence.

Branched from `main` (`b366d62`), so it carries no lane scaffold — only the
extraction and the kit `main` already had.

## The files

| file | what it answers |
| --- | --- |
| `events.jsonl` | 1034 events, one JSON object per line. Both lanes, every round the ledgers cover (2.0–3.6) plus the final round the `run/*` branches carry. |
| `coverage.md` | Per lane and per round: event count by class, by phase, by evidence tier. The worker-log/table reconciliation. Every null emitted for an expected field. What was left unparsed, and what was deliberately not converted. |
| `id-map.md` | Every `OD-<n>` and `BL-<n>` defined on each lane, side by side, headlines verbatim. Cross-lane and cross-round id collisions, both texts printed, neither resolved. A lookup table for the glossing pass. |
| `extract/` | The three scripts that generate the above, plus `summary.json` (intermediate counters `coverage.md` reads). |

## Regenerating

The outputs are generated, not hand-written. From a clone with the experiment
branches fetched:

```sh
git fetch origin 'refs/heads/*:refs/remotes/origin/*' --prune
python3 extract/01-events.py     # -> events.jsonl, extract/summary.json
python3 extract/02-coverage.py   # -> coverage.md
python3 extract/03-id-map.py     # -> id-map.md
```

They read the four experiment branches through `git archive` into
`.postmortem-work/` (gitignored) and never touch the repository. Verified
byte-identical on a clean re-run. Override paths with `ANVIL_REPO`,
`ANVIL_WORK`, `ANVIL_OUT` if you want the outputs elsewhere.

## Where the evidence lives

Nothing below is copied onto this branch; the scripts read it in place.

| branch | what it holds |
| --- | --- |
| `run/local` | the final round's machine `run.md`, 3 worker logs, 3 review payloads, `DESIGN.oracle.md`, `BACKLOG.md` |
| `run/web` | the final round's prose run report, 12 worker logs, 11 `MISSING.md` tombstones, `DESIGN.oracle.md`, `BACKLOG.md` |
| `chore/test-report-local` | the local ledger (3240 lines), 10 driver logs, the rescued round-2.2 and round-3.2 evidence, the round-2.0 oracle document, wait logs, setup transcripts |
| `chore/test-report-web` | the web ledger (3343 lines), the salvage of six orphaned branches including two round-scoped `DESIGN.oracle.md` copies |

**The lane branches alone are about a sixth of the experiment.** Rounds 2.0
through 3.6 exist only on the ledger branches. They are primary sources here,
not annotation.

## What the extraction found

Mechanical readings, not conclusions.

**Volume.** 1034 events — local 633, web 401. By evidence tier: A 360
(machine driver output), B 36 (worker-log headers), C 489 (ledger tables and
prose, review indexes, design documents), D 149 (commit metadata).

**The web lane's reconciliation does not close.** 12 worker logs, 11 summary
rows. The twelfth, `oracle-20260820134915.log`, produced no commit, no pull
request and no row — its whole engine body is one line about the session limit.
It is invisible to a git-only walk, and it accounts for the run's 1h31m pause
(1h34m46s measured header-to-header).

**Neither does the local lane's.** 5 dispatches, 4 worker-log headers: one
dispatch died in `spawn-worker.sh` before the header was written.

**Rulings.** 21 oracle decisions across all preserved copies — 17 decisions,
4 halts, classified by field set exactly as the gate does it. None matched
both variants; none matched neither.

**Ids are not unique on a bare number, in two directions.** Across lanes:
`run/local` defines `OD-1`…`OD-5`, `run/web` defines `OD-1`…`OD-10`, and they
are different rulings. *Within* one lane too: local `OD-1`/`OD-2`/`OD-3` are
defined in round 2.0 and redefined in round 3.6; web `OD-1`/`OD-2`/`OD-3` are
defined in rounds 3, 3.1 and 3.6. No two headlines for the same id match.
Every record therefore carries both `id_key` (`<lane>:<family>-<n>`) and
`id_key_scoped` (`<lane>:<round>:<family>-<n>`); only the second is unique.

**Most rounds cannot be checked for that.** Only 2 of 9 local ledger rounds and
3 of 8 web ledger rounds preserved a copy of `DESIGN.oracle.md`. `id-map.md`
names every round it cannot check rather than guessing.

**Review evidence is thin by design and thinner in fact.** Both review indexes
report more reviews than were collected — web final 11 of 42, local final
3 of 27. All 11 web payloads for the final round are `MISSING.md` tombstones.

## Assumptions and limits, stated

- **The schema is this pass's own.** The brief specified a schema "identical to
  the find_best_mobo pass". That pass is not in this repository — `TESTPLAN.md`
  only cites the name. `coverage.md` §0 sets out every field and why. Remapping
  to the original, if it turns up, is a rename.
- **Verdicts are verbatim.** Local reads `PASS`, web reads `success`. Not
  normalised.
- **Times are UTC.** `run/local` commits carry `+02:00`, `run/web` `+00:00`;
  every record's `notes` states the original offset so the conversion is
  checkable. No web time is invented — where the prose report gives no instant,
  `ts_source` names the worker log or commit it came from.
- **Duplicated content is flagged, never merged.** Including the F36 case where
  two agents wrote the web ledger from the same parent within five minutes.
- **Nulls are explicit.** 493 of 1034 records have no `ts_utc`, because the
  source has none. `coverage.md` §4 lists every expected field that came back
  null and why.
- **Known unrecoverables are recorded, not chased.**
  `.claude/orchestration-logs/` is gitignored and that machine is gone; the web
  review payloads cannot be reached from a hosted session.

## Provenance of this branch

The extraction was run read-only against the four experiment branches. Their
tips at the time:

| branch | tip |
| --- | --- |
| `run/local` | `8210f60` |
| `run/web` | `d831332` |
| `chore/test-report-local` | `41fbfab` |
| `chore/test-report-web` | `64e21bc` |

None was modified.
