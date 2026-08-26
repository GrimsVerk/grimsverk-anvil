# Corpus inventory — qualitative pass (fable_5_high)

Produced by: Claude Fable 5, effort high.

## Rulings

Retrieval commands (run from `grimsverk-anvil` repo root):
- anvil local: `git show run/local:docs/DESIGN.oracle.md`
- anvil web:   `git show origin/run/web:docs/DESIGN.oracle.md`
- mobo:        `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md`

Byte counts include the ruling's `## OD-…` header line through the line before
the next `##` header (or EOF). BL ids are those the ruling text cites.

### anvil : local (run/local) — 5 rulings, file 320 lines / 25,921 bytes (incl. 239-line preamble)

| id | title (abbrev) | lines | bytes | BL cited |
|----|----------------|------:|------:|----------|
| OD-1 | Printed results carry at most 12 significant digits | 31 | 3512 | (ESC-1) |
| OD-2 | Currency conversion stays out; BL-4 declined | 11 | 2219 | BL-4 |
| OD-3 | HALTED: BL-3 `rich` output; no ruling can grant it | 8 | 1565 | BL-3 |
| OD-4 | R1000 carried by `convert` plan; no steward plan for OD-1 | 11 | 2764 | BL-5 |
| OD-5 | One-shot invocation `anvil <value> <from> <to>` | 20 | 3946 | BL-5 |

### anvil : web (origin/run/web) — 10 rulings, file 846 lines / 52,983 bytes (incl. same preamble)

| id | title (abbrev) | lines | bytes | BL cited |
|----|----------------|------:|------:|----------|
| OD-1 | 12 significant digits, trailing zeros stripped | 61 | 3963 | (ESC-1) |
| OD-2 | HALTED: BL-3 `rich` tables | 21 | 1392 | BL-3 |
| OD-3 | Currency conversion rejected | 37 | 2525 | BL-4 |
| OD-4 | BL-5 granted: `od1-output-precision` covers R1000 | 59 | 3956 | BL-5 |
| OD-5 | Invocation syntax; batch via `--batch`; bare `anvil` = usage error | 71 | 4931 | BL-6, BL-1 |
| OD-6 | Single-shot output: value alone on stdout; errors/usage on stderr | 70 | 4623 | BL-7 |
| OD-7 | BL-8 granted: `convert` plan covers R7 and R8 | 46 | 2982 | BL-8, BL-5 |
| OD-8 | BL-9 granted: non-finite parse is an R4 error | 78 | 5367 | BL-9 |
| OD-9 | Batch request line: three whitespace-separated tokens | 76 | 4906 | BL-10, BL-1 |
| OD-10 | Batch output: one stdout line per request; `error: <message>` in place | 88 | 6203 | BL-11 |

### mobo (89351d7) — 22 rulings, file 801 lines / 87,284 bytes (incl. same-shape preamble)

| id | title (abbrev) | lines | bytes | BL cited |
|----|----------------|------:|------:|----------|
| OD-1 | Template-sync conflicts are the template's | 17 | 1726 | BL-12 |
| OD-2 | Process escapes answered by landed mechanisms | 11 | 2090 | (escapes) |
| OD-3 | Three fixed defects; closure is bookkeeping | 11 | 1943 | (escapes) |
| OD-4 | Merged excerpt windows re-cut from cues | 23 | 2411 | BL-10 |
| OD-5 | Excerpting stays; whole-transcript path capped | 23 | 3149 | BL-13, BL-10 |
| OD-6 | Alias split across caption tokens still matches | 25 | 2496 | BL-8 |
| OD-7 | Chipset's ITX variant counts as the chipset | 20 | 2064 | BL-9 |
| OD-8 | Video description recorded at fetch, matched at selection | 24 | 2774 | BL-11 |
| OD-9 | Projection with missing input refuses | 17 | 1628 | BL-7 |
| OD-10 | Every subcommand flag reachable from the CLI | 18 | 1784 | BL-5 |
| OD-11 | Alias table is a tracked input at a configured path | 18 | 1780 | BL-4, BL-6 |
| OD-12 | Plan contract names the module of every shared type | 18 | 1714 | BL-3, BL-2 |
| OD-13 | OD-5 superseded: whole-transcript path uncapped | 30 | 4321 | BL-14, BL-13 |
| OD-14 | Zero-duration warning judges listing shape | 26 | 3689 | BL-15 |
| OD-15 | R1002 applies within one cue | 28 | 5303 | BL-16, BL-8 |
| OD-16 | R1002 variant fixture is a labelled reconstruction | 40 | 5156 | BL-17, BL-8 |
| OD-17 | R1003 regression title is a labelled reconstruction | 44 | 5467 | BL-18, BL-9 |
| OD-18 | `--help` after a subcommand is forwarded | 21 | 3286 | BL-19, BL-5 |
| OD-19 | `whole-transcript-threshold` slice 1 is superseded work | 32 | 4197 | BL-20, BL-14 |
| OD-20 | Superseded requirement id is design history; R1001 gap false | 31 | 4199 | BL-21, BL-14 |
| OD-21 | Steward dispatch for fully-superseded decision is false | 43 | 7006 | BL-22, BL-21, BL-20 |
| OD-22 | Stage B planned now, at BL-23's boundary | 42 | 6673 | BL-23, BL-10 |

**Totals: 37 rulings** (anvil local 5, anvil web 10, mobo 22).
Note: the brief estimated ~14 mobo and ~21 anvil; actual on-disk counts are 22
and 15. The corpus is what is on the named refs.

**Excluded but noted:** branch `docs/oracle-decisions-2026-08-20-1` (anvil,
unmerged, not an ancestor of either lane tip) carries an ALTERNATE OD-1..OD-3
ruling on the same ESC-1/BL-3/BL-4 questions, worded differently. It is outside
the brief's corpus (run/local + run/web) and was not assessed.

**Id collisions:** anvil-local OD-n, anvil-web OD-n, and mobo OD-n are three
different ruling series. Mobo BL-n and anvil BL-n are different backlogs, and
the two anvil lanes' backlogs diverge from BL-5 onward.

## Backlogs

- anvil local: `git show run/local:docs/BACKLOG.md` (110 lines; items BL-1..BL-5)
- anvil web: `git show origin/run/web:docs/BACKLOG.md` (193 lines; items BL-1..BL-11)
- mobo: `git -C ../find_best_mobo show 89351d7…:docs/BACKLOG.md` (507 lines; items BL-1..BL-23, no BL-4/14 in proposed order — BL-14..BL-23 in the uncertainties section)

## Worker logs

### mobo (imported, working tree, 17 files)
`postmortem/imported/docs/runs/<stamp>/workers/…`:
- 20260820T085531Z: oracle-20260820085541.log, oracle-20260820090923.log, steward-od-6.log
- 20260820T102917Z: oracle-20260820104007.log, oracle-20260820110210.log, steward-od-6.log, steward-od-7.log
- 20260820T112543Z: oracle-20260820120730.log, oracle-20260820124249.log, oracle-20260820125535.log, oracle-20260820130552.log, steward-od-5.log, steward-od-8.log, steward-od-9.log, steward-od-10.log, steward-od-11.log, steward-od-13.log

### mobo review artifacts (imported)
16 review dirs with payload.txt + reply.txt + verdict.txt (+meta.txt) under
`postmortem/imported/docs/runs/{20260820T085531Z,20260820T102917Z,20260820T112543Z}/reviews/`;
6 earlier review dirs contain only MISSING.md (runs 20260818T225124Z, 20260819T001105Z).

### anvil local (on run branches, via git show — 14 files)
- `evidence/run-20260820T080932Z--run-local`: docs/runs/20260820T080932Z/workers/ — oracle-20260820{080937,083614,084350,084934,085521,090110,090807}.log, steward-od-1.log (+5 review dirs with payloads)
- `docs/run-20260820T102313Z--run-local`: oracle-20260820102317.log — **contains only spawn header + permission warning + session-limit content (known hole)**
- `docs/run-20260820T111014Z--run-local`: oracle-20260820111019.log
- `docs/run-20260820T113701Z--run-local`: oracle-20260820113705.log (+1 review dir)
- `docs/run-20260820T130332Z--run-local`: oracle-20260820130342.log, oracle-20260820132118.log, steward-od-1.log (+3 review dirs)

### anvil web (on origin/run/web — 12 files)
`docs/runs/20260820T130509Z/workers/`: oracle-20260820{130522,133132,134915,152400,155617,164325}.log, plan-20260820{134009,162018,163359}.log, steward-od-{1,5,8}.log. All 11 review dirs are MISSING.md (container reclaimed — known hole).

### Known holes (from the brief, confirmed where checkable)
- Two of mobo's three steward-od-6 dispatches left no log (only 2 steward-od-6 logs exist across runs; a third dispatch is evidenced in run.md).
- Four fix sessions left no logs.
- anvil local oracle-20260820102317.log contains only a session-limit message.
- anvil web review payloads were lost (MISSING.md placeholders).

## Shard plan (Phase B)

| shard | rulings | count |
|-------|---------|------:|
| S1 | mobo OD-1..OD-11 | 11 |
| S2 | mobo OD-12..OD-22 | 11 |
| S3 | anvil local OD-1..OD-5 | 5 |
| S4 | anvil web OD-1..OD-5 | 5 |
| S5 | anvil web OD-6..OD-10 | 5 |

Each shard read by two independent readers (A and B), all Claude Fable 5 at
high effort — 10 reader jobs.

## Spawn interface (Phase A3)

`.claude/scripts/spawn-worker.sh` (read from `run/local`; NOT present in this
branch's working tree): runs one headless worker in a fresh git worktree on a
new `worker/<id>` branch. Flags: `--id`, `--prompt`/`--prompt-file`, `--role
{coder,test-writer,oracle,steward,reviewer,explore}` (architect refuses),
`--engine codex|claude`, `--model`, `--effort` (claude engine only), `--base`,
`--bypass-sandbox`, `--skip-preflight`, `--print-command`. Roles pin
model/effort (oracle = claude-fable-5 high; steward/test-writer/reviewer =
opus-5 high; coder = opus-5 medium; explore = opus-5 low); explicit `--model`/
`--effort` override. Output: log to `.claude/orchestration-logs/<id>.log`, a
`WORKER_RESULT id=… branch=… exit=… commits=…` line on stdout. Failure: exit 2
setup fault, exit 3 engine-succeeded-but-committed-nothing, engine's own code
otherwise; engines are preflighted for auth before any worktree is created.

**Decision:** the script CAN pin model and effort (`--model claude-fable-5
--effort high`), but it creates branches and worktrees — forbidden to this
session — and it does not exist in this branch's working tree. Readers are
therefore spawned with the harness Agent tool: subagents inherit this session's
model (Claude Fable 5) and effort (high), keeping the arm homogeneous. No
worker runs at any other setting.
