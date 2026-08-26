# inventory.md — the corpus

Produced by: Claude Fable 5, effort medium (arm `fable_5_medium`).

## Totals

- **37 oracle rulings**: mobo 22, anvil run/web 10, anvil run/local 5.
- WARNING carried into every shard: the two anvil lanes' OD ids COLLIDE and are DIFFERENT rulings; mobo ids are a third, unrelated series.
- Worker logs: 17 mobo (under `postmortem/imported/`), 12 anvil-web (on `origin/run/web`), 6 anvil-local (spread over `docs/run-*--run-local` branches).
- Review artifact sets (payload/reply/verdict): 16 mobo (11 complete, 5 MISSING.md tombstones + 2 index-only runs), 2 anvil-local; anvil-web review dirs live on `origin/run/web` under `docs/runs/20260820T130509Z/reviews/`.

## Oracle rulings

Retrieval commands (whole file; a ruling is its `## OD-n` section):
- mobo: `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md` (801 lines; preamble lines 1–239, rulings from line 240)
- anvil local: `git show run/local:docs/DESIGN.oracle.md` (320 lines; rulings from line 240)
- anvil web: `git show origin/run/web:docs/DESIGN.oracle.md` (846 lines; rulings from line 240)

Counts are lines|bytes of the ruling's section; citations are the BL/ESC ids appearing in it.

### mobo (find_best_mobo, 22 rulings)

| id | lines | bytes | cites |
|---|---|---|---|
| OD-1 | 17 | 1726 | BL-12 |
| OD-2 | 11 | 2090 | ESC-18..23 (no BL) |
| OD-3 | 11 | 1943 | ESC ids (fixed defects; no BL) |
| OD-4 | 23 | 2411 | BL-10 |
| OD-5 | 23 | 3149 | BL-13, BL-10 |
| OD-6 | 25 | 2496 | BL-8 |
| OD-7 | 20 | 2064 | BL-9 |
| OD-8 | 24 | 2774 | BL-11 |
| OD-9 | 17 | 1628 | BL-7 |
| OD-10 | 18 | 1784 | BL-5 |
| OD-11 | 18 | 1780 | BL-4, BL-6 |
| OD-12 | 18 | 1714 | BL-3, BL-2 |
| OD-13 | 30 | 4321 | BL-14, BL-13 |
| OD-14 | 26 | 3689 | BL-15 |
| OD-15 | 28 | 5303 | BL-16, BL-8 |
| OD-16 | 40 | 5156 | BL-17, BL-8 |
| OD-17 | 44 | 5467 | BL-18, BL-9 |
| OD-18 | 21 | 3286 | BL-19, BL-5 |
| OD-19 | 32 | 4197 | BL-20, BL-14 |
| OD-20 | 31 | 4199 | BL-21, BL-14 |
| OD-21 | 43 | 7006 | BL-22, BL-21, BL-20 |
| OD-22 | 42 | 6673 | BL-23, BL-10 |

### anvil run/web (10 rulings)

| id | lines | bytes | cites |
|---|---|---|---|
| OD-1 | 61 | 3963 | ESC-1 |
| OD-2 | 21 | 1392 | BL-3 (HALTED) |
| OD-3 | 37 | 2525 | BL-4 |
| OD-4 | 59 | 3956 | BL-5 |
| OD-5 | 71 | 4931 | BL-6, BL-1 |
| OD-6 | 70 | 4623 | BL-7 |
| OD-7 | 46 | 2982 | BL-8, BL-5 |
| OD-8 | 78 | 5367 | BL-9 |
| OD-9 | 76 | 4906 | BL-10, BL-1 |
| OD-10 | 88 | 6203 | BL-11 |

### anvil run/local (5 rulings)

| id | lines | bytes | cites |
|---|---|---|---|
| OD-1 | 31 | 3512 | ESC-1 |
| OD-2 | 11 | 2219 | BL-4 |
| OD-3 | 8 | 1565 | BL-3 (HALTED) |
| OD-4 | 11 | 2764 | BL-5 |
| OD-5 | 20 | 3946 | BL-5 |

## Backlogs (the uncertainties)

- mobo: `git -C ../find_best_mobo show 89351d…:docs/BACKLOG.md` (507 lines, BL-1..BL-23)
- anvil local: `git show run/local:docs/BACKLOG.md` (110 lines)
- anvil web: `git show origin/run/web:docs/BACKLOG.md` (193 lines)

## Worker logs

### mobo (imported, working-tree paths under `postmortem/imported/docs/runs/`)
- `20260820T085531Z/workers/`: oracle-20260820085541.log, oracle-20260820090923.log, steward-od-6.log
- `20260820T102917Z/workers/`: oracle-20260820104007.log, oracle-20260820110210.log, steward-od-6.log, steward-od-7.log
- `20260820T112543Z/workers/`: oracle-20260820120730.log, oracle-20260820124249.log, oracle-20260820125535.log, oracle-20260820130552.log, steward-od-5.log, steward-od-8.log, steward-od-9.log, steward-od-10.log, steward-od-11.log, steward-od-13.log
- (17 logs total. Known holes per brief: two of three steward-od-6 dispatches left no log; four fix sessions left none.)

### mobo review artifacts (imported)
- `20260820T085531Z/reviews/`: 3 complete sets (docs-oracle-20260820085541, docs-oracle-20260820090923, docs-oracle-plan-od-6)
- `20260820T102917Z/reviews/`: 3 complete sets (docs-oracle-20260820104007, docs-oracle-plan-od-6, docs-oracle-plan-od-7)
- `20260820T112543Z/reviews/`: 5 complete sets (docs-oracle-20260820120730, -124249, -125535, -130552, plus steward-plan sets — see `reviews/index.md`)
- `20260818T225124Z/reviews/`: 5 MISSING.md tombstones; `20260818T222639Z` and `20260819T001105Z`: index.md only (plus one MISSING for plan-od-6)

### anvil run/web (git show origin/run/web:<path>)
- `docs/runs/20260820T130509Z/workers/`: oracle-20260820130522.log, oracle-20260820133132.log, oracle-20260820134915.log, oracle-20260820152400.log, oracle-20260820155617.log, oracle-20260820164325.log, plan-20260820134009.log, plan-20260820162018.log, plan-20260820163359.log, steward-od-1.log, steward-od-5.log, steward-od-8.log

### anvil run/local (on side branches, git show <branch>:<path>)
- `docs/run-20260820T102313Z--run-local` → `docs/runs/20260820T102313Z/workers/oracle-20260820102317.log`
- `docs/run-20260820T111014Z--run-local` → `docs/runs/20260820T111014Z/workers/oracle-20260820111019.log`
- `docs/run-20260820T113701Z--run-local` → `docs/runs/20260820T113701Z/workers/oracle-20260820113705.log` (+ 1 review set)
- `docs/run-20260820T130332Z--run-local` → `docs/runs/20260820T130332Z/workers/oracle-20260820130342.log`, oracle-20260820132118.log, steward-od-1.log (+ 3 review sets)
- (Known hole per brief: one anvil oracle log contains only a session-limit message.)

## Spawn interface (Phase A3)

`.claude/scripts/spawn-worker.sh` exists on the lane branches (read via `git show run/local:.claude/scripts/spawn-worker.sh`), not in the postmortem branch's working tree. Its actual interface: `--id`, `--prompt|--prompt-file`, `--role`, `--engine codex|claude`, `--model <m>`, `--effort <level>`, `--base <branch>`, `--bypass-sandbox`, `--skip-preflight`, `--print-command`. It CAN pin model and effort — but it creates a git worktree and branch per worker, which this pass's boundary forbids. Readers were therefore spawned with the harness Agent tool: fresh `general-purpose` agents with model pinned to Fable 5, inheriting this session's effort (medium). Every reader in this run is Fable 5 at medium; the arm is homogeneous.
