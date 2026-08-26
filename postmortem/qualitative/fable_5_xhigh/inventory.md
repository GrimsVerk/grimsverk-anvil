# Inventory — qualitative pass corpus

**Produced by: Claude Fable 5 at xhigh effort (run slug: fable_5_xhigh).**

## Sources of record

- mobo: `git -C /home/loke/code/GrimsVerk/find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md`
- anvil local: `git show origin/run/local:docs/DESIGN.oracle.md` (origin/run/local = 8210f609; the doc is identical on local branch run/local b32736d6)
- anvil web: `git show origin/run/web:docs/DESIGN.oracle.md`

Verbatim copies of every document readers need are in `corpus/` next to this
file. Lines 1–239 of all three oracle docs are the shared template preamble
(schema, check rules, waiver rules, the one stop); rulings start at line 240.

## Rulings — 37 total

### find_best_mobo (22 rulings) — `corpus/mobo-DESIGN.oracle.md`

| id | lines | line count | bytes | BL ids mentioned |
|------|---------|----|------|------------------|
| OD-1 | 240–256 | 17 | 1726 | BL-12 |
| OD-2 | 257–267 | 11 | 2090 | (none; process escapes) |
| OD-3 | 268–278 | 11 | 1943 | (none; fixed defects) |
| OD-4 | 279–301 | 23 | 2411 | BL-10 |
| OD-5 | 302–324 | 23 | 3149 | BL-13, BL-10 |
| OD-6 | 325–349 | 25 | 2496 | BL-8 |
| OD-7 | 350–369 | 20 | 2064 | BL-9 |
| OD-8 | 370–393 | 24 | 2774 | BL-11 |
| OD-9 | 394–410 | 17 | 1628 | BL-7 |
| OD-10 | 411–428 | 18 | 1784 | BL-5 |
| OD-11 | 429–446 | 18 | 1780 | BL-4, BL-6 |
| OD-12 | 447–464 | 18 | 1714 | BL-3, BL-2 |
| OD-13 | 465–494 | 30 | 4321 | BL-14, BL-13 |
| OD-14 | 495–520 | 26 | 3689 | BL-15 |
| OD-15 | 521–548 | 28 | 5303 | BL-16, BL-8 |
| OD-16 | 549–588 | 40 | 5156 | BL-17, BL-8 |
| OD-17 | 589–632 | 44 | 5467 | BL-18, BL-9 |
| OD-18 | 633–653 | 21 | 3286 | BL-19, BL-5 |
| OD-19 | 654–685 | 32 | 4197 | BL-20, BL-14 |
| OD-20 | 686–716 | 31 | 4199 | BL-21, BL-14 |
| OD-21 | 717–759 | 43 | 7006 | BL-22, BL-21, BL-20 |
| OD-22 | 760–801 | 42 | 6673 | BL-23, BL-10 |

Commit history of the doc (newest last where relevant): OD-1..OD-12 landed in
one commit `c9fda54` "Rule on all eighteen logged evidence ids" (2026-08-18/19
era, dispatched from the manual runs); OD-13/14 in `797e839`; OD-15 in
`d6c5485`; OD-16 in `4108f1f`; OD-17 in `b7a6d6e`; OD-18 in `e86c395`;
OD-19/20 in `6db1c6a`; OD-21 in `721f1e9`; OD-22 in `7a58b07` (all
2026-08-20). The brief's "~14 rulings added on 2026-08-20" ≈ OD-13..OD-22 plus
re-work; this pass assesses all 22 in the doc at sha 89351d7.

### grimsverk-anvil, lane run/local (5 rulings) — `corpus/anvil-local-DESIGN.oracle.md`

| id | lines | line count | bytes | BL ids mentioned |
|------|---------|----|------|-----------|
| OD-1 | 240–270 | 31 | 3512 | (BL-1/BL-2 era: output precision) |
| OD-2 | 271–281 | 11 | 2219 | BL-4 |
| OD-3 | 282–289 | 8 | 1565 | BL-3 (HALTED) |
| OD-4 | 290–300 | 11 | 2764 | BL-5 |
| OD-5 | 301–320 | 20 | 3946 | BL-5 |

### grimsverk-anvil, lane run/web (10 rulings) — `corpus/anvil-web-DESIGN.oracle.md`

| id | lines | line count | bytes | BL ids mentioned |
|------|---------|----|------|-----------|
| OD-1 | 240–300 | 61 | 3963 | (precision; BL-2 era) |
| OD-2 | 301–321 | 21 | 1392 | BL-3 (HALTED) |
| OD-3 | 322–358 | 37 | 2525 | BL-4 |
| OD-4 | 359–417 | 59 | 3956 | BL-5 |
| OD-5 | 418–488 | 71 | 4931 | BL-6, BL-1 |
| OD-6 | 489–558 | 70 | 4623 | BL-7 |
| OD-7 | 559–604 | 46 | 2982 | BL-8, BL-5 |
| OD-8 | 605–682 | 78 | 5367 | BL-9 |
| OD-9 | 683–758 | 76 | 4906 | BL-10, BL-1 |
| OD-10 | 759–846 | 88 | 6203 | BL-11 |

**Id collisions are real and load-bearing:** anvil local OD-n, anvil web OD-n,
and mobo OD-n are three different id spaces. Same for BL ids: each repo/lane
has its own BACKLOG numbering.

## Backlogs (the uncertainties)

- `corpus/mobo-BACKLOG.md` (507 lines, BL-1..BL-23)
- `corpus/anvil-local-BACKLOG.md` (110 lines)
- `corpus/anvil-web-BACKLOG.md` (193 lines)

Append-only; each item ends with "— filed by: <who>".

## Worker logs and review artifacts

### mobo (working-tree paths, readable directly)

`postmortem/imported/docs/runs/`:

- `manual-20260819/worker-logs/`: `oracle-20260818222643.log` … `oracle-20260818222706.log`
  (8 files, all 9746 bytes — near-identical failed/repeated dispatches),
  `oracle-20260818225129.log` (the dispatch behind OD-1..OD-12),
  `steward-od-4.log`, `steward-od-5.log`, `steward-od-6.log` (433 lines),
  `cac-1-zerodur-tests.log`, `corpus-and-checkpoint-1.log`,
  `corpus-and-checkpoint-1-tests.log`, `dft-1.log`, `dft-1-tests.log`;
  `driver-logs/run{1,2,3}-*.log`.
- `20260820T085531Z/workers/`: `oracle-20260820085541.log` (→OD-13/14),
  `oracle-20260820090923.log` (→OD-15), `steward-od-6.log`.
- `20260820T102917Z/workers/`: `oracle-20260820104007.log` (→OD-16),
  `oracle-20260820110210.log` (→OD-17), `steward-od-6.log`, `steward-od-7.log`.
- `20260820T112543Z/workers/`: `oracle-20260820120730.log` (→OD-18),
  `oracle-20260820124249.log` (→OD-19/20), `oracle-20260820125535.log`
  (→OD-21), `oracle-20260820130552.log` (→OD-22), `steward-od-5.log`,
  `steward-od-8.log`, `steward-od-9.log`, `steward-od-10.log`,
  `steward-od-11.log`, `steward-od-13.log`.

Review artifacts (payload/reply/verdict/meta per review) under the same runs'
`reviews/` dirs: 16 review sets with content on the 2026-08-20 runs; the
2026-08-18/19 runs have `MISSING.md` tombstones for 6 review dirs. Payload
files are large (the full doc under review); replies and verdicts are short.

### anvil (extracted into `corpus/logs/`, originals on the lane branches)

- `corpus/logs/anvil-local/`: `oracle-20260820130342.log`,
  `oracle-20260820132118.log`, `steward-od-1.log`, `run.md`,
  `setup-github-20260820T130307Z.log`, plus reply/verdict/meta for the three
  reviews of that run.
- `corpus/logs/anvil-web/`: `oracle-20260820130522.log`,
  `oracle-20260820133132.log`, `oracle-20260820134915.log` (6 lines —
  session-limit only), `oracle-20260820152400.log`, `oracle-20260820155617.log`,
  `oracle-20260820164325.log`, `plan-20260820134009.log`,
  `plan-20260820162018.log`, `plan-20260820163359.log`, `steward-od-1.log`,
  `steward-od-5.log`, `steward-od-8.log`, `run.md`. All 11 web review payload
  dirs for run 20260820T130509Z hold only `MISSING.md` tombstones.

### Oracle handoffs (extracted into `corpus/handoffs/`)

mobo: `handoff-1..8.md` + `od-6-plan-draft.md`. anvil local: `handoff-1..2.md`.
anvil web: `handoff-1..5.md`.

## Known holes (what the evidence cannot support)

- One anvil web oracle log (`oracle-20260820134915.log`) contains only a
  session-limit message; the dispatch left no other trace
  (`dispatch_without_outcome`).
- All 11 anvil web review payloads for the final round are `MISSING.md`
  tombstones — the reviews ran, their payloads are unrecoverable.
- mobo iteration-8 dispatch left no `WORKER_RESULT` line and no log file
  (per `postmortem/extracted/mobo/coverage.md:296`); the brief also records
  that two of mobo's three steward-od-6 dispatches and four fix sessions left
  no logs. Three files NAMED steward-od-6.log exist across three run dirs;
  where a judgement depends on a dispatch with no log, readers were told to
  write UNCLEAR rather than fill the gap.

## Totals

- Rulings: 22 (mobo) + 5 (anvil local) + 10 (anvil web) = **37**
- Worker logs: 20 mobo (2026-08-18/19 manual, incl. 3 driver logs) + 17 mobo
  (2026-08-20 runs) + 3 anvil local + 12 anvil web = **52** (plus 2 mobo and
  1 anvil setup logs)
- Review sets with content: 16 mobo + 3 anvil local = **19**; tombstoned: 6
  mobo-era + 11 anvil web = **17**

## Phase A3 — spawn script interface (read, not assumed)

Read from `origin/run/local:.claude/scripts/spawn-worker.sh` (identical file
listed on run/web; **not present** on the postmortem_anvil working tree).

Actual interface:

- `spawn-worker.sh --id <name> (--prompt <string> | --prompt-file <path>)
  [--role <role>] [--engine codex|claude] [--model <m>] [--effort <level>]
  [--base <branch>] [--bypass-sandbox] [--skip-preflight] [--print-command]`
- Model selection: `--role` sets defaults (oracle = claude-fable-5 high;
  steward/test-writer/reviewer = claude-opus-5 high; coder = claude-opus-5
  medium; explore = claude-opus-5 low; architect = not spawnable by design).
  An explicit `--model`/`--effort` always overrides the role default, so the
  script CAN pin both model and effort (`--engine claude --model
  claude-fable-5 --effort xhigh`). `--effort` is passed to the claude engine
  only; for codex it is deliberately not translated.
- Output path: creates branch `worker/<id>` and worktree `.worktrees/<id>`,
  runs `claude -p --allowed-tools … --permission-mode … --model … --effort …
  -- <prompt>` inside it, appends stdout+stderr to
  `.claude/orchestration-logs/<id>.log`, prints one `WORKER_RESULT id=…
  branch=… worktree=… engine=… exit=… commits=…` line.
- Failure behaviour: exit 2 = setup fault (own worktree/branch cleaned up);
  exit 3 = engine exited 0 but committed nothing (empty branch fails loudly);
  otherwise the engine's own exit code. Engines are preflighted
  (`claude auth status`), not just located.

**Decision for this run:** the script can pin MODEL and EFFORT, so the STOP
condition does not apply. But invoking it would create branches and worktrees
in a repo where branch creation is forbidden to this session and other
sessions are live. Readers were therefore spawned through the harness's own
Agent tool, which runs each worker as the parent's model and effort — Claude
Fable 5 at xhigh, inherited, no override passed — keeping the arm homogeneous
without touching the branch namespace. No worker was spawned at any other
setting.
