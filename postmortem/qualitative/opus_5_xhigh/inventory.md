# inventory.md — the corpus, counted

**Produced by:** Claude Opus 5 at xhigh effort (orchestrator). Run slug `opus_5_xhigh`.
Phase A2. Every count below was produced mechanically from the repository, not estimated.

## 1. Totals

| thing | count |
| --- | ---: |
| Oracle rulings assessed | **37** |
| — `find_best_mobo`, single ledger | 22 (OD-1..OD-22) |
| — `grimsverk-anvil` `run/local` | 5 (OD-1..OD-5) |
| — `grimsverk-anvil` `run/web` | 10 (OD-1..OD-10) |
| Worker logs, `find_best_mobo` (imported) | 20 oracle/steward + 5 build/test + 3 driver + 2 setup = 30 `.log` files |
| Worker logs, `grimsverk-anvil` `run/web` (on branch) | 12 |
| Worker logs, `grimsverk-anvil` `run/local` | 3 (local-only, `.claude/orchestration-logs/`, gitignored) + 1 setup log on branch |
| Review artifact directories, `find_best_mobo` | 22 (16 complete, 6 `MISSING.md` only) |
| Review artifact directories, `grimsverk-anvil` `run/web` | 11 — **all 11 are `MISSING.md` only** |
| Review artifact directories, `grimsverk-anvil` `run/local` | 0 |

**Correction to the brief's figures.** The brief estimated "~14 rulings" for
`find_best_mobo` and "~21" for `grimsverk-anvil`. The actual counts are 22 and 15.
For `find_best_mobo`, OD-1..OD-12 landed in a single commit on 2026-08-19
(`c9fda54`) and OD-13..OD-22 landed across seven commits on 2026-08-20; the
"~14" figure matches neither slice. All 37 are assessed.

## 2. Every ruling

Line and byte counts cover the ruling block only — from its `## OD-<n>` heading to
the line before the next heading, trailing blank lines stripped. Line numbers in
the retrieve command are 1-indexed into the whole ledger file.

| id | heading (first 70 ch) | lines | bytes | Date | Evidence cited | Reqs added | Reqs superseded | retrieve |
| --- | --- | ---: | ---: | --- | --- | --- | --- | --- |
| `find_best_mobo:(single):OD-1` | Template-sync conflicts are the template's to fix; nothing is commissi | 16 | 1724 | 2026-08-19 | ESC-17, BL-12 | (none) | (none) | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md \| sed -n '240,255p'` |
| `find_best_mobo:(single):OD-2` | The process escapes are answered by mechanisms that have since landed; | 10 | 2088 | 2026-08-19 | ESC-18, ESC-19, ESC-20 | (none) | (none) | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md \| sed -n '257,266p'` |
| `find_best_mobo:(single):OD-3` | Three fixed defects: the fixes and checks that exist are enough, and c | 10 | 1941 | 2026-08-19 | ESC-21, ESC-22, ESC-23 | (none) | (none) | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md \| sed -n '268,277p'` |
| `find_best_mobo:(single):OD-4` | Merged excerpt windows are re-cut from the cues, never concatenated | 22 | 2409 | 2026-08-19 | BL-10 | R1000 | (none) | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md \| sed -n '279,300p'` |
| `find_best_mobo:(single):OD-5` | Excerpting stays; the whole-transcript path is capped at the bundle to | 22 | 3147 | 2026-08-19 | BL-13, BL-10 | R1001 | (none) | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md \| sed -n '302,323p'` |
| `find_best_mobo:(single):OD-6` | An alias split across caption tokens still matches | 24 | 2494 | 2026-08-19 | BL-8 | R1002 | (none) | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md \| sed -n '325,348p'` |
| `find_best_mobo:(single):OD-7` | A chipset's ITX variant counts as the chipset | 19 | 2062 | 2026-08-19 | BL-9 | R1003 | (none) | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md \| sed -n '350,368p'` |
| `find_best_mobo:(single):OD-8` | The video description is recorded at fetch and matched at selection | 23 | 2772 | 2026-08-19 | BL-11 | R1004 | (none) | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md \| sed -n '370,392p'` |
| `find_best_mobo:(single):OD-9` | A projection with a missing input refuses instead of understating | 16 | 1626 | 2026-08-19 | BL-7 | R1005 | (none) | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md \| sed -n '394,409p'` |
| `find_best_mobo:(single):OD-10` | Every subcommand flag is reachable from the CLI | 17 | 1782 | 2026-08-19 | BL-5 | R1006 | (none) | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md \| sed -n '411,427p'` |
| `find_best_mobo:(single):OD-11` | The alias table is a tracked input at a configured path | 17 | 1778 | 2026-08-19 | BL-4, BL-6 | R1007 | (none) | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md \| sed -n '429,445p'` |
| `find_best_mobo:(single):OD-12` | A plan's contract names the module of every shared type | 17 | 1712 | 2026-08-19 | BL-3 | (none) | (none) | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md \| sed -n '447,463p'` |
| `find_best_mobo:(single):OD-13` | OD-5 is superseded: the whole-transcript path is uncapped, and an over | 29 | 4319 | 2026-08-20 | BL-14, BL-13 | R1008 | R1001 | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md \| sed -n '465,493p'` |
| `find_best_mobo:(single):OD-14` | The zero-duration warning judges the listing shape, not the count | 25 | 3687 | 2026-08-20 | BL-15, ESC-21 | R1009 | (none) | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md \| sed -n '495,519p'` |
| `find_best_mobo:(single):OD-15` | R1002 applies within one cue; a cross-cue split is counted, never matc | 27 | 5301 | 2026-08-20 | BL-16, BL-8 | R1010 | (none) | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md \| sed -n '521,547p'` |
| `find_best_mobo:(single):OD-16` | R1002's variant fixture is a labelled reconstruction; the lost origina | 39 | 5154 | 2026-08-20 | BL-17, BL-8 | (none) | (none) | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md \| sed -n '549,587p'` |
| `find_best_mobo:(single):OD-17` | R1003's regression title is a labelled reconstruction; only the board  | 43 | 5465 | 2026-08-20 | BL-18, BL-9 | (none) | (none) | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md \| sed -n '589,631p'` |
| `find_best_mobo:(single):OD-18` | `--help` after a subcommand is forwarded: the subcommand's help prints | 20 | 3284 | 2026-08-20 | BL-19, BL-5 | (none) | (none) | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md \| sed -n '633,652p'` |
| `find_best_mobo:(single):OD-19` | `whole-transcript-threshold` slice 1 is superseded work no agent may b | 31 | 4195 | 2026-08-20 | BL-20, BL-14 | (none) | (none) | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md \| sed -n '654,684p'` |
| `find_best_mobo:(single):OD-20` | A superseded requirement id is design history, not unscheduled work: R | 30 | 4197 | 2026-08-20 | BL-21, BL-14 | (none) | (none) | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md \| sed -n '686,715p'` |
| `find_best_mobo:(single):OD-21` | A steward dispatch for a decision whose every added requirement is sup | 42 | 7004 | 2026-08-20 | BL-22, BL-21 | (none) | (none) | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md \| sed -n '717,758p'` |
| `find_best_mobo:(single):OD-22` | Stage B is planned now, at BL-23's boundary, and its calibration and s | 42 | 6672 | 2026-08-20 | BL-23 | R1011 | (none) | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md \| sed -n '760,801p'` |
| `grimsverk-anvil:run/local:OD-1` | Printed results carry at most 12 significant digits | 30 | 3510 | 2026-08-20 | ESC-1 | R1000 | (none) | `git show run/local:docs/DESIGN.oracle.md \| sed -n '240,269p'` |
| `grimsverk-anvil:run/local:OD-2` | Currency conversion stays out; BL-4 is declined and the design's non-g | 10 | 2217 | 2026-08-20 | BL-4 | (none) | (none) | `git show run/local:docs/DESIGN.oracle.md \| sed -n '271,280p'` |
| `grimsverk-anvil:run/local:OD-3` | HALTED: BL-3 asks for `rich`-rendered output, and no ruling can grant  | 7 | 1563 | 2026-08-20 | BL-3 | — | — | `git show run/local:docs/DESIGN.oracle.md \| sed -n '282,288p'` |
| `grimsverk-anvil:run/local:OD-4` | R1000 is carried by the `convert` milestone plan; no steward plan is c | 10 | 2762 | 2026-08-20 | BL-5 | (none) | (none) | `git show run/local:docs/DESIGN.oracle.md \| sed -n '290,299p'` |
| `grimsverk-anvil:run/local:OD-5` | One-shot invocation is `anvil <value> <from-unit> <to-unit>`, printing | 20 | 3945 | 2026-08-20 | BL-5 | R1001 | (none) | `git show run/local:docs/DESIGN.oracle.md \| sed -n '301,320p'` |
| `grimsverk-anvil:run/web:OD-1` | Results print at 12 significant digits, trailing zeros stripped | 60 | 3961 | 2026-08-20 | ESC-1 | R1000 | (none) | `git show origin/run/web:docs/DESIGN.oracle.md \| sed -n '240,299p'` |
| `grimsverk-anvil:run/web:OD-2` | HALTED: BL-3's aligned, colored tables via the `rich` library | 20 | 1390 | 2026-08-20 | BL-3 | — | — | `git show origin/run/web:docs/DESIGN.oracle.md \| sed -n '301,320p'` |
| `grimsverk-anvil:run/web:OD-3` | Currency conversion (BL-4) is rejected; the offline non-goal stands | 36 | 2523 | 2026-08-20 | BL-4 | (none) | (none) | `git show origin/run/web:docs/DESIGN.oracle.md \| sed -n '322,357p'` |
| `grimsverk-anvil:run/web:OD-4` | BL-5 is granted: `od1-output-precision` covers R1000 while delivering  | 58 | 3954 | 2026-08-20 | BL-5 | (none) | (none) | `git show origin/run/web:docs/DESIGN.oracle.md \| sed -n '359,416p'` |
| `grimsverk-anvil:run/web:OD-5` | Invocation syntax: `anvil <value> <from-unit> <to-unit>`; batch via `- | 70 | 4929 | 2026-08-20 | BL-6 | R1001 | (none) | `git show origin/run/web:docs/DESIGN.oracle.md \| sed -n '418,487p'` |
| `grimsverk-anvil:run/web:OD-6` | Single-shot output: the formatted value alone on standard output; erro | 69 | 4621 | 2026-08-20 | BL-7 | R1002 | (none) | `git show origin/run/web:docs/DESIGN.oracle.md \| sed -n '489,557p'` |
| `grimsverk-anvil:run/web:OD-7` | BL-8 is granted: the `convert` plan covers R7 and R8 | 45 | 2980 | 2026-08-20 | BL-8 | (none) | (none) | `git show origin/run/web:docs/DESIGN.oracle.md \| sed -n '559,603p'` |
| `grimsverk-anvil:run/web:OD-8` | BL-9 is granted: a non-finite parse (`nan`, `inf`, overflow) is an R4  | 77 | 5365 | 2026-08-20 | BL-9 | R1003 | (none) | `git show origin/run/web:docs/DESIGN.oracle.md \| sed -n '605,681p'` |
| `grimsverk-anvil:run/web:OD-9` | Batch request line: three whitespace-separated tokens in R1001's order | 75 | 4904 | 2026-08-20 | BL-10 | R1004 | (none) | `git show origin/run/web:docs/DESIGN.oracle.md \| sed -n '683,757p'` |
| `grimsverk-anvil:run/web:OD-10` | Batch output: one stdout line per request, in input order; a failed li | 88 | 6202 | 2026-08-20 | BL-11 | R1005 | (none) | `git show origin/run/web:docs/DESIGN.oracle.md \| sed -n '759,846p'` |

**Total rulings: 37**

### 2a. Which commit produced which ruling

`find_best_mobo`, `docs/DESIGN.oracle.md`:

| commit | date | rulings added | oracle worker log |
| --- | --- | --- | --- |
| `c9fda54` | 2026-08-19 | OD-1 .. OD-12 | `manual-20260819/worker-logs/oracle-20260818225129.log` |
| `797e839` | 2026-08-20 | OD-13, OD-14 | `20260820T085531Z/workers/oracle-20260820085541.log` |
| `d6c5485` | 2026-08-20 | OD-15 | `20260820T085531Z/workers/oracle-20260820090923.log` |
| `4108f1f` | 2026-08-20 | OD-16 | `20260820T102917Z/workers/oracle-20260820104007.log` |
| `b7a6d6e` | 2026-08-20 | OD-17 | `20260820T102917Z/workers/oracle-20260820110210.log` |
| `e86c395` | 2026-08-20 | OD-18 | `20260820T112543Z/workers/oracle-20260820120730.log` |
| `6db1c6a` | 2026-08-20 | OD-19, OD-20 | `20260820T112543Z/workers/oracle-20260820124249.log` |
| `721f1e9` | 2026-08-20 | OD-21 | `20260820T112543Z/workers/oracle-20260820125535.log` |
| `7a58b07` | 2026-08-20 | OD-22 | `20260820T112543Z/workers/oracle-20260820130552.log` |

`grimsverk-anvil` `run/local`:

| commit | date | rulings added | oracle worker log |
| --- | --- | --- | --- |
| `dc0a228` | 2026-08-20 | OD-1, OD-2, OD-3 | `.claude/orchestration-logs/oracle-20260820130342.log` |
| `b326705` | 2026-08-20 | OD-4, OD-5 | `.claude/orchestration-logs/oracle-20260820132118.log` |

`grimsverk-anvil` `run/web`:

| commit | date | rulings added | oracle worker log |
| --- | --- | --- | --- |
| `cbc8525` | 2026-08-20 | OD-1, OD-2, OD-3 | `docs/runs/20260820T130509Z/workers/oracle-20260820130522.log` |
| `23ce85d` | 2026-08-20 | OD-4 | `docs/runs/20260820T130509Z/workers/oracle-20260820133132.log` |
| — | 2026-08-20 | (no ruling landed) | `docs/runs/20260820T130509Z/workers/oracle-20260820134915.log` — **668 bytes, session-limit message only** |
| `7caaa3b` | 2026-08-20 | OD-5, OD-6, OD-7 | `docs/runs/20260820T130509Z/workers/oracle-20260820152400.log` |
| `29f4176` | 2026-08-20 | OD-8 | `docs/runs/20260820T130509Z/workers/oracle-20260820155617.log` |
| `cd6134a` | 2026-08-20 | OD-9, OD-10 | `docs/runs/20260820T130509Z/workers/oracle-20260820164325.log` |

### 2b. Evidence each ruling cites, by filer

Backlog items carry `— filed by: <owner|plan|oracle|steward|coder>`. Grouped:

| lane | rulings on **owner**-filed evidence | rulings on **agent**-filed evidence (`plan`/`steward`) | rulings on escapes only |
| --- | --- | --- | --- |
| `anvil:run/local` | OD-2 (BL-4), OD-3 (BL-3) | OD-4, OD-5 (both BL-5, steward) | OD-1 (ESC-1) |
| `anvil:run/web` | OD-2 (BL-3), OD-3 (BL-4) | OD-4 (BL-5 steward), OD-5 (BL-6 plan), OD-6 (BL-7 plan), OD-7 (BL-8 plan), OD-8 (BL-9 steward), OD-9 (BL-10 plan), OD-10 (BL-11 plan) | OD-1 (ESC-1) |
| `find_best_mobo` | see `docs/BACKLOG.md` per item | OD-4..OD-22 predominantly | OD-1, OD-2, OD-3 |

## 3. Worker logs and review artifacts

### 3a. `find_best_mobo` — imported under `postmortem/imported/docs/runs/`

| path | bytes |
| --- | ---: |
| `postmortem/imported/docs/runs/20260820T085531Z/workers/oracle-20260820085541.log` | 4355 |
| `postmortem/imported/docs/runs/20260820T085531Z/workers/oracle-20260820090923.log` | 4193 |
| `postmortem/imported/docs/runs/20260820T085531Z/workers/steward-od-6.log` | 4143 |
| `postmortem/imported/docs/runs/20260820T102917Z/workers/oracle-20260820104007.log` | 3252 |
| `postmortem/imported/docs/runs/20260820T102917Z/workers/oracle-20260820110210.log` | 3310 |
| `postmortem/imported/docs/runs/20260820T102917Z/workers/steward-od-6.log` | 4449 |
| `postmortem/imported/docs/runs/20260820T102917Z/workers/steward-od-7.log` | 3544 |
| `postmortem/imported/docs/runs/20260820T112543Z/workers/oracle-20260820120730.log` | 2034 |
| `postmortem/imported/docs/runs/20260820T112543Z/workers/oracle-20260820124249.log` | 3129 |
| `postmortem/imported/docs/runs/20260820T112543Z/workers/oracle-20260820125535.log` | 2679 |
| `postmortem/imported/docs/runs/20260820T112543Z/workers/oracle-20260820130552.log` | 2974 |
| `postmortem/imported/docs/runs/20260820T112543Z/workers/steward-od-10.log` | 2865 |
| `postmortem/imported/docs/runs/20260820T112543Z/workers/steward-od-11.log` | 3225 |
| `postmortem/imported/docs/runs/20260820T112543Z/workers/steward-od-13.log` | 3670 |
| `postmortem/imported/docs/runs/20260820T112543Z/workers/steward-od-5.log` | 3359 |
| `postmortem/imported/docs/runs/20260820T112543Z/workers/steward-od-8.log` | 3161 |
| `postmortem/imported/docs/runs/20260820T112543Z/workers/steward-od-9.log` | 2613 |
| `postmortem/imported/docs/runs/manual-20260819/driver-logs/run1-aborted-frontmatter.log` | 3411 |
| `postmortem/imported/docs/runs/manual-20260819/driver-logs/run2-refused-dirty-tree.log` | 119 |
| `postmortem/imported/docs/runs/manual-20260819/driver-logs/run3-stalled-on-pending-check.log` | 1700 |
| `postmortem/imported/docs/runs/manual-20260819/worker-logs/cac-1-zerodur-tests.log` | 3235 |
| `postmortem/imported/docs/runs/manual-20260819/worker-logs/corpus-and-checkpoint-1.log` | 7552 |
| `postmortem/imported/docs/runs/manual-20260819/worker-logs/corpus-and-checkpoint-1-tests.log` | 29462 |
| `postmortem/imported/docs/runs/manual-20260819/worker-logs/dft-1.log` | 2835 |
| `postmortem/imported/docs/runs/manual-20260819/worker-logs/dft-1-tests.log` | 7064 |
| `postmortem/imported/docs/runs/manual-20260819/worker-logs/oracle-20260818222643.log` | 9746 |
| `postmortem/imported/docs/runs/manual-20260819/worker-logs/oracle-20260818222647.log` | 9746 |
| `postmortem/imported/docs/runs/manual-20260819/worker-logs/oracle-20260818222650.log` | 9746 |
| `postmortem/imported/docs/runs/manual-20260819/worker-logs/oracle-20260818222653.log` | 9746 |
| `postmortem/imported/docs/runs/manual-20260819/worker-logs/oracle-20260818222656.log` | 9746 |
| `postmortem/imported/docs/runs/manual-20260819/worker-logs/oracle-20260818222700.log` | 9746 |
| `postmortem/imported/docs/runs/manual-20260819/worker-logs/oracle-20260818222703.log` | 9746 |
| `postmortem/imported/docs/runs/manual-20260819/worker-logs/oracle-20260818222706.log` | 9746 |
| `postmortem/imported/docs/runs/manual-20260819/worker-logs/oracle-20260818225129.log` | 5806 |
| `postmortem/imported/docs/runs/manual-20260819/worker-logs/steward-od-4.log` | 3906 |
| `postmortem/imported/docs/runs/manual-20260819/worker-logs/steward-od-5.log` | 3955 |
| `postmortem/imported/docs/runs/manual-20260819/worker-logs/steward-od-6.log` | 33449 |
| `postmortem/imported/docs/runs/setup/setup-github-20260820T084514Z.log` | 2502 |
| `postmortem/imported/docs/runs/setup/setup-github-20260820T084804Z.log` | 2510 |

### 3b. `find_best_mobo` — review artifacts

`payload.txt` is what the reviewer was shown (the whole diff plus context, 150–220 KB
each). `reply.txt` is the reviewer's own reasoning (2–3 KB). `verdict.txt` is 5 bytes
(`PASS\n`) in every complete directory — **no review in this corpus returned anything
but PASS**.

| review slug | payload | reply | verdict | meta |
| --- | ---: | ---: | ---: | ---: |
| `docs-oracle-20260818225129-c9fda540a5a2` | MISSING | MISSING | MISSING | MISSING |
| `docs-oracle-plan-od-4-7ad54af15ca6` | MISSING | MISSING | MISSING | MISSING |
| `docs-oracle-plan-od-4-a42019691012` | MISSING | MISSING | MISSING | MISSING |
| `docs-oracle-plan-od-5-1c296d2ff1ea` | MISSING | MISSING | MISSING | MISSING |
| `docs-oracle-plan-od-5-bc318dc37601` | MISSING | MISSING | MISSING | MISSING |
| `docs-oracle-plan-od-6-df8cc6577487` | MISSING | MISSING | MISSING | MISSING |
| `docs-oracle-20260820085541--run-local-797e839b1104` | 151896 | 2528 | 5 | 313 |
| `docs-oracle-20260820090923--run-local-d6c5485dd477` | 156967 | 2758 | 5 | 312 |
| `docs-oracle-plan-od-6--run-local-e87f91be348e` | 149452 | 2453 | 5 | 293 |
| `docs-oracle-20260820104007--run-local-4108f1fcc6f8` | 161687 | 2774 | 5 | 312 |
| `docs-oracle-plan-od-6--run-local-4d2281984e90` | 182500 | 2651 | 5 | 294 |
| `docs-oracle-plan-od-7--run-local-daa53aef71fa` | 178331 | 2465 | 5 | 294 |
| `docs-oracle-20260820120730--run-local-e86c39525be0` | 169570 | 2483 | 5 | 312 |
| `docs-oracle-20260820124249--run-local-6db1c6a53c47` | 179328 | 2460 | 5 | 313 |
| `docs-oracle-20260820125535--run-local-721f1e959649` | 187012 | 2283 | 5 | 313 |
| `docs-oracle-20260820130552--run-local-7a58b07f6f30` | 194196 | 3296 | 5 | 313 |
| `docs-oracle-plan-od-10--run-local-e705c897d861` | 190816 | 2269 | 5 | 296 |
| `docs-oracle-plan-od-11--run-local-f81dd3201be6` | 188514 | 3065 | 5 | 296 |
| `docs-oracle-plan-od-13--run-local-a6365e088124` | 217054 | 3001 | 5 | 296 |
| `docs-oracle-plan-od-5--run-local-7bceb30f8397` | 178470 | 2950 | 5 | 293 |
| `docs-oracle-plan-od-8--run-local-1c9d63aac03f` | 187640 | 2924 | 5 | 294 |
| `docs-oracle-plan-od-9--run-local-ddbec72f6b2e` | 192181 | 2753 | 5 | 294 |

Verified mechanically: all 16 present `verdict.txt` files contain exactly `PASS`.

### 3c. `grimsverk-anvil` `run/web` — on branch, retrieve with `git show origin/run/web:<path>`

| path | bytes |
| --- | ---: |
| `docs/runs/20260820T130509Z/workers/oracle-20260820130522.log` | 2893 |
| `docs/runs/20260820T130509Z/workers/oracle-20260820133132.log` | 2890 |
| `docs/runs/20260820T130509Z/workers/oracle-20260820134915.log` | 668 |
| `docs/runs/20260820T130509Z/workers/oracle-20260820152400.log` | 2733 |
| `docs/runs/20260820T130509Z/workers/oracle-20260820155617.log` | 2841 |
| `docs/runs/20260820T130509Z/workers/oracle-20260820164325.log` | 3514 |
| `docs/runs/20260820T130509Z/workers/plan-20260820134009.log` | 2168 |
| `docs/runs/20260820T130509Z/workers/plan-20260820162018.log` | 2206 |
| `docs/runs/20260820T130509Z/workers/plan-20260820163359.log` | 1677 |
| `docs/runs/20260820T130509Z/workers/steward-od-1.log` | 2493 |
| `docs/runs/20260820T130509Z/workers/steward-od-5.log` | 2645 |
| `docs/runs/20260820T130509Z/workers/steward-od-8.log` | 2238 |
| `docs/runs/20260820T130509Z/run.md` | — |
| `docs/runs/20260820T130509Z/reviews/index.md` | — |

All 11 review directories under `docs/runs/20260820T130509Z/reviews/` contain only
`MISSING.md`. **The web lane produced no review payloads, replies, or verdicts at all.**

### 3d. `grimsverk-anvil` `run/local`

The `run/local` branch carries **no** `docs/runs/<STAMP>/workers/` tree — only
`docs/runs/setup/setup-github-20260820T130307Z.log` (2565 bytes). The lane's three
worker logs survive only in the gitignored local directory:

| path | bytes |
| --- | ---: |
| `.claude/orchestration-logs/oracle-20260820130342.log` | 3541 |
| `.claude/orchestration-logs/oracle-20260820132118.log` | 2797 |
| `.claude/orchestration-logs/steward-od-1.log` | 7078 |

**This is itself a hole in the durable-evidence arrangement the vision requires**
(AV-EV-2: "A run leaves a record… committed"). The local lane's run left no committed
run directory, so its worker record exists only on this machine and is excluded from
the commit by `.gitignore`.

## 4. Known evidence holes, restated and verified

| hole | verified how |
| --- | --- |
| Two of `find_best_mobo`'s three `steward-od-6` dispatches left no log | Not reproduced: **three** `steward-od-6.log` files exist — see the note below |
| Four fix sessions left no log | No `fix-*.log` present anywhere in `postmortem/imported` |
| One anvil oracle log contains only a session-limit message | `origin/run/web:docs/runs/20260820T130509Z/workers/oracle-20260820134915.log`, 668 bytes |
| `find_best_mobo` OD-17's oracle worker (`oracle-20260820110210.log`) has **no** review directory | `20260820T102917Z/reviews/` contains no `docs-oracle-20260820110210…` entry |
| Six `find_best_mobo` review directories from 2026-08-18/19 hold only `MISSING.md` | Listed in §3b |
| All 11 anvil `run/web` review directories hold only `MISSING.md` | Listed in §3c |

**Note on `steward-od-6`.** The brief states two of three `steward-od-6` dispatches
left no log. The imported tree contains three, at very different sizes:

| path | bytes |
| --- | ---: |
| `manual-20260819/worker-logs/steward-od-6.log` | 33449 |
| `20260820T085531Z/workers/steward-od-6.log` | 4143 |
| `20260820T102917Z/workers/steward-od-6.log` | 4449 |

Either more dispatches happened than the brief counted, or a log the brief counted as
absent was recovered during import. This inventory records the discrepancy and does not
resolve it. Readers are not asked to reason from it.

## 5. Shard plan for Phase B

Six shards, each read by **two independent readers** who never see each other's
output. 12 reader dispatches over 37 rulings, 74 assessments.

| shard | contents | rulings | ruling lines |
| --- | --- | ---: | ---: |
| **S1** | `find_best_mobo` OD-1 .. OD-9 | 9 | 156 |
| **S2** | `find_best_mobo` OD-10 .. OD-16 | 7 | 184 |
| **S3** | `find_best_mobo` OD-17 .. OD-22 | 6 | 208 |
| **S4** | `grimsverk-anvil` `run/local` OD-1 .. OD-5 | 5 | 77 |
| **S5** | `grimsverk-anvil` `run/web` OD-1 .. OD-5 | 5 | 244 |
| **S6** | `grimsverk-anvil` `run/web` OD-6 .. OD-10 | 5 | 354 |

Shards follow `(repo, lane)` boundaries; no shard spans two ledgers, so no reader can
confuse a colliding `OD-<n>` across lanes.
