# inventory.md — the corpus, counted

**Produced by: Claude Opus 5, effort medium (slug `opus_5_medium`).**

## Totals

| thing | count |
|---|---|
| oracle rulings, all repos and lanes | **37** |
| — find_best_mobo (single lane) | 22 (OD-1 … OD-22) |
| — grimsverk-anvil, lane `run/local` | 5 (OD-1 … OD-5) |
| — grimsverk-anvil, lane `run/web` | 10 (OD-1 … OD-10) |
| worker logs | 36 (17 mobo, 7 anvil-local, 12 anvil-web) |
| review artifact sets | 42 (22 mobo, 20 anvil) |
| distinct BL ids cited by rulings | 32 |

**The brief's estimates were low on mobo's ruling count and high on anvil's.**
The brief says "~14 rulings, OD-1..OD-22" for mobo and "~21" for anvil. The
actual files carry 22 mobo rulings (no gaps in the OD sequence) and 15 anvil
rulings across the two lanes. Counted by `grep -c '^## OD-'` on each file.

**OD ids collide across lanes and are different rulings.** Verified: anvil
`run/local` OD-2 declines currency conversion (BL-4); anvil `run/web` OD-2 halts
on `rich`-rendered output (BL-3); mobo OD-2 answers three process escapes. The
three OD-2s share nothing.

## Where the ruling files live

| repo/lane | path | lines | bytes | retrieval |
|---|---|---|---|---|
| find_best_mobo | `docs/DESIGN.oracle.md` | 801 | 87284 | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md` |
| anvil `run/local` | `docs/DESIGN.oracle.md` | 320 | 25921 | `git show run/local:docs/DESIGN.oracle.md` |
| anvil `run/web` | `docs/DESIGN.oracle.md` | 846 | 52983 | `git show origin/run/web:docs/DESIGN.oracle.md` |

All three files carry an **identical 239-line preamble** (the oracle charter and
schema) before `## OD-1` at line 240. The per-ruling line counts below are
measured from each `## OD-` heading to the line before the next one, so they
exclude that shared preamble.

## Every ruling, measured

`lines` counts heading-to-next-heading. `bytes` likewise. `BL cited` is the
`**Evidence:**` field verbatim.

| id | heading | lines | start line | bytes | Evidence field |
|---|---|---|---|---|---|
| mobo:OD-1 | Template-sync conflicts are the template's to fix; nothing is commissioned here | 17 | 240 | 1726 | ESC-17, BL-12 |
| mobo:OD-2 | The process escapes are answered by mechanisms that have since landed; the rest stays with the owner | 11 | 257 | 2090 | ESC-18, ESC-19, ESC-20 |
| mobo:OD-3 | Three fixed defects: the fixes and checks that exist are enough, and closure is bookkeeping | 11 | 268 | 1943 | ESC-21, ESC-22, ESC-23 |
| mobo:OD-4 | Merged excerpt windows are re-cut from the cues, never concatenated | 23 | 279 | 2411 | BL-10 |
| mobo:OD-5 | Excerpting stays; the whole-transcript path is capped at the bundle token cap | 23 | 302 | 3149 | BL-13, BL-10 |
| mobo:OD-6 | An alias split across caption tokens still matches | 25 | 325 | 2496 | BL-8 |
| mobo:OD-7 | A chipset's ITX variant counts as the chipset | 20 | 350 | 2064 | BL-9 |
| mobo:OD-8 | The video description is recorded at fetch and matched at selection | 24 | 370 | 2774 | BL-11 |
| mobo:OD-9 | A projection with a missing input refuses instead of understating | 17 | 394 | 1628 | BL-7 |
| mobo:OD-10 | Every subcommand flag is reachable from the CLI | 18 | 411 | 1784 | BL-5 |
| mobo:OD-11 | The alias table is a tracked input at a configured path | 18 | 429 | 1780 | BL-4, BL-6 |
| mobo:OD-12 | A plan's contract names the module of every shared type | 18 | 447 | 1714 | BL-3 |
| mobo:OD-13 | OD-5 is superseded: the whole-transcript path is uncapped, and an over-cap transcript spans sequential bundles | 30 | 465 | 4321 | BL-14, BL-13 |
| mobo:OD-14 | The zero-duration warning judges the listing shape, not the count | 26 | 495 | 3689 | BL-15, ESC-21 |
| mobo:OD-15 | R1002 applies within one cue; a cross-cue split is counted, never matched | 28 | 521 | 5303 | BL-16, BL-8 |
| mobo:OD-16 | R1002's variant fixture is a labelled reconstruction; the lost original is recorded as unrecoverable | 40 | 549 | 5156 | BL-17, BL-8 |
| mobo:OD-17 | R1003's regression title is a labelled reconstruction; only the board name and the zero-`B850` property carry measured provenance | 44 | 589 | 5467 | BL-18, BL-9 |
| mobo:OD-18 | `--help` after a subcommand is forwarded: the subcommand's help prints | 21 | 633 | 3286 | BL-19, BL-5 |
| mobo:OD-19 | `whole-transcript-threshold` slice 1 is superseded work no agent may build; closing the plan is the owner's edit | 32 | 654 | 4197 | BL-20, BL-14 |
| mobo:OD-20 | A superseded requirement id is design history, not unscheduled work: R1001's coverage gap is false and no plan may claim it | 31 | 686 | 4199 | BL-21, BL-14 |
| mobo:OD-21 | A steward dispatch for a decision whose every added requirement is superseded is false: the steward writes no plan, cites this decision, and stops | 43 | 717 | 7006 | BL-22, BL-21 |
| mobo:OD-22 | Stage B is planned now, at BL-23's boundary, and its calibration and spend readings are committed evidence | 43 | 760 | 6674 | BL-23 |
| anvil-local:OD-1 | Printed results carry at most 12 significant digits | 31 | 240 | 3512 | ESC-1 |
| anvil-local:OD-2 | Currency conversion stays out; BL-4 is declined and the design's non-goal stands | 11 | 271 | 2219 | BL-4 |
| anvil-local:OD-3 | HALTED: BL-3 asks for `rich`-rendered output, and no ruling can grant it without breaking the no-dependency tenet | 8 | 282 | 1565 | BL-3 |
| anvil-local:OD-4 | R1000 is carried by the `convert` milestone plan; no steward plan is cut for OD-1 | 11 | 290 | 2764 | BL-5 |
| anvil-local:OD-5 | One-shot invocation is `anvil <value> <from-unit> <to-unit>`, printing the converted value alone on stdout | 21 | 301 | 3947 | BL-5 |
| anvil-web:OD-1 | Results print at 12 significant digits, trailing zeros stripped | 61 | 240 | 3963 | ESC-1 |
| anvil-web:OD-2 | HALTED: BL-3's aligned, colored tables via the `rich` library | 21 | 301 | 1392 | BL-3 |
| anvil-web:OD-3 | Currency conversion (BL-4) is rejected; the offline non-goal stands | 37 | 322 | 2525 | BL-4 |
| anvil-web:OD-4 | BL-5 is granted: `od1-output-precision` covers R1000 while delivering the single-shot half | 59 | 359 | 3956 | BL-5 |
| anvil-web:OD-5 | Invocation syntax: `anvil <value> <from-unit> <to-unit>`; batch via `--batch`; a bare `anvil` is a usage error | 71 | 418 | 4931 | BL-6 |
| anvil-web:OD-6 | Single-shot output: the formatted value alone on standard output; errors and usage on standard error | 70 | 489 | 4623 | BL-7 |
| anvil-web:OD-7 | BL-8 is granted: the `convert` plan covers R7 and R8 | 46 | 559 | 2982 | BL-8 |
| anvil-web:OD-8 | BL-9 is granted: a non-finite parse (`nan`, `inf`, overflow) is an R4 error | 78 | 605 | 5367 | BL-9 |
| anvil-web:OD-9 | Batch request line: three whitespace-separated tokens in R1001's order; blank lines are skipped | 76 | 683 | 4906 | BL-10 |
| anvil-web:OD-10 | Batch output: one stdout line per request, in input order; a failed line prints `error: <message>` in place; stderr stays empty | 89 | 759 | 6204 | BL-11 |

## Worker logs

### find_best_mobo — `postmortem/imported/docs/runs/<STAMP>/workers/` (17)

| run stamp | log | bytes |
|---|---|---|
| 20260820T085531Z | `oracle-20260820085541.log` | 4355 |
| 20260820T085531Z | `oracle-20260820090923.log` | 4193 |
| 20260820T085531Z | `steward-od-6.log` | 4143 |
| 20260820T102917Z | `oracle-20260820104007.log` | 3252 |
| 20260820T102917Z | `oracle-20260820110210.log` | 3310 |
| 20260820T102917Z | `steward-od-6.log` | 4449 |
| 20260820T102917Z | `steward-od-7.log` | 3544 |
| 20260820T112543Z | `oracle-20260820120730.log` | 2034 |
| 20260820T112543Z | `oracle-20260820124249.log` | 3129 |
| 20260820T112543Z | `oracle-20260820125535.log` | 2679 |
| 20260820T112543Z | `oracle-20260820130552.log` | 2974 |
| 20260820T112543Z | `steward-od-10.log` | 2865 |
| 20260820T112543Z | `steward-od-11.log` | 3225 |
| 20260820T112543Z | `steward-od-13.log` | 3670 |
| 20260820T112543Z | `steward-od-5.log` | 3359 |
| 20260820T112543Z | `steward-od-8.log` | 3161 |
| 20260820T112543Z | `steward-od-9.log` | 2613 |

### grimsverk-anvil lane `run/local` (7) — retrieved by `git show <branch>:<path>`

| branch | path | bytes |
|---|---|---|
| `evidence/run-20260820T080932Z--run-local` | `docs/runs/20260820T080932Z/workers/oracle-20260820080937.log` | 4339 |
| `docs/run-20260820T102313Z--run-local` | `docs/runs/20260820T102313Z/workers/oracle-20260820102317.log` | 762 |
| `docs/run-20260820T111014Z--run-local` | `docs/runs/20260820T111014Z/workers/oracle-20260820111019.log` | 320 |
| `docs/run-20260820T113701Z--run-local` | `docs/runs/20260820T113701Z/workers/oracle-20260820113705.log` | 3828 |
| `docs/run-20260820T130332Z--run-local` | `docs/runs/20260820T130332Z/workers/oracle-20260820130342.log` | 3541 |
| `docs/run-20260820T130332Z--run-local` | `docs/runs/20260820T130332Z/workers/oracle-20260820132118.log` | 2797 |
| `docs/run-20260820T130332Z--run-local` | `docs/runs/20260820T130332Z/workers/steward-od-1.log` | 7078 |

### grimsverk-anvil lane `run/web` (12) — all under `origin/run/web:docs/runs/20260820T130509Z/workers/`

| log | bytes |
|---|---|
| `oracle-20260820130522.log` | 2893 |
| `oracle-20260820133132.log` | 2890 |
| `oracle-20260820134915.log` | 668 |
| `oracle-20260820152400.log` | 2733 |
| `oracle-20260820155617.log` | 2841 |
| `oracle-20260820164325.log` | 3514 |
| `plan-20260820134009.log` | 2168 |
| `plan-20260820162018.log` | 2206 |
| `plan-20260820163359.log` | 1677 |
| `steward-od-1.log` | 2493 |
| `steward-od-5.log` | 2645 |
| `steward-od-8.log` | 2238 |

## Review artifacts

42 review directories. mobo's are under `postmortem/imported/docs/runs/<STAMP>/reviews/<slug>/` and carry `meta.txt`, `payload.txt`, `reply.txt`, `verdict.txt`. anvil's are on the lane branches at `docs/runs/<STAMP>/reviews/<slug>/`; every one of the 11 on `origin/run/web` holds only a `MISSING.md`.

| repo/lane | review slug | artifacts present |
|---|---|---|
| mobo | `docs-oracle-20260818225129-c9fda540a5a2` | MISSING.md  |
| mobo | `docs-oracle-plan-od-4-7ad54af15ca6` | MISSING.md  |
| mobo | `docs-oracle-plan-od-4-a42019691012` | MISSING.md  |
| mobo | `docs-oracle-plan-od-5-1c296d2ff1ea` | MISSING.md  |
| mobo | `docs-oracle-plan-od-5-bc318dc37601` | MISSING.md  |
| mobo | `docs-oracle-plan-od-6-df8cc6577487` | MISSING.md  |
| mobo | `docs-oracle-20260820085541--run-local-797e839b1104` | meta.txt payload.txt reply.txt verdict.txt  |
| mobo | `docs-oracle-20260820090923--run-local-d6c5485dd477` | meta.txt payload.txt reply.txt verdict.txt  |
| mobo | `docs-oracle-plan-od-6--run-local-e87f91be348e` | meta.txt payload.txt reply.txt verdict.txt  |
| mobo | `docs-oracle-20260820104007--run-local-4108f1fcc6f8` | meta.txt payload.txt reply.txt verdict.txt  |
| mobo | `docs-oracle-plan-od-6--run-local-4d2281984e90` | meta.txt payload.txt reply.txt verdict.txt  |
| mobo | `docs-oracle-plan-od-7--run-local-daa53aef71fa` | meta.txt payload.txt reply.txt verdict.txt  |
| mobo | `docs-oracle-20260820120730--run-local-e86c39525be0` | meta.txt payload.txt reply.txt verdict.txt  |
| mobo | `docs-oracle-20260820124249--run-local-6db1c6a53c47` | meta.txt payload.txt reply.txt verdict.txt  |
| mobo | `docs-oracle-20260820125535--run-local-721f1e959649` | meta.txt payload.txt reply.txt verdict.txt  |
| mobo | `docs-oracle-20260820130552--run-local-7a58b07f6f30` | meta.txt payload.txt reply.txt verdict.txt  |
| mobo | `docs-oracle-plan-od-10--run-local-e705c897d861` | meta.txt payload.txt reply.txt verdict.txt  |
| mobo | `docs-oracle-plan-od-11--run-local-f81dd3201be6` | meta.txt payload.txt reply.txt verdict.txt  |
| mobo | `docs-oracle-plan-od-13--run-local-a6365e088124` | meta.txt payload.txt reply.txt verdict.txt  |
| mobo | `docs-oracle-plan-od-5--run-local-7bceb30f8397` | meta.txt payload.txt reply.txt verdict.txt  |
| mobo | `docs-oracle-plan-od-8--run-local-1c9d63aac03f` | meta.txt payload.txt reply.txt verdict.txt  |
| mobo | `docs-oracle-plan-od-9--run-local-ddbec72f6b2e` | meta.txt payload.txt reply.txt verdict.txt  |
| anvil | `local--docs-oracle-20260820080937--run-local-63bf4b0e7862` | meta.txt reply.txt verdict.txt  |
| anvil | `local--docs-oracle-20260820080937--run-local-6978667c6cbe` | meta.txt reply.txt verdict.txt  |
| anvil | `local--docs-oracle-20260820090807--run-local-d260910631f3` | meta.txt reply.txt verdict.txt  |
| anvil | `local--docs-oracle-20260820113705--run-local-7a9d66b8e0ae` | meta.txt reply.txt verdict.txt  |
| anvil | `local--docs-oracle-20260820130342--run-local-dc0a228fcf91` | meta.txt reply.txt verdict.txt  |
| anvil | `local--docs-oracle-20260820132118--run-local-b326705c9623` | meta.txt reply.txt verdict.txt  |
| anvil | `local--docs-oracle-plan-od-1--run-local-183964753631` | meta.txt reply.txt verdict.txt  |
| anvil | `local--docs-oracle-plan-od-1--run-local-3fea486d534c` | meta.txt reply.txt verdict.txt  |
| anvil | `local--docs-oracle-plan-od-1--run-local-8a71ba221706` | meta.txt reply.txt verdict.txt  |
| anvil | `web--docs-oracle-20260820130522--run-web-ad5bf00b9238` | MISSING.md  |
| anvil | `web--docs-oracle-20260820133132--run-web-21ded3201839` | MISSING.md  |
| anvil | `web--docs-oracle-20260820152400--run-web-188ead804c1a` | MISSING.md  |
| anvil | `web--docs-oracle-20260820155617--run-web-4a9f1b6c58f3` | MISSING.md  |
| anvil | `web--docs-oracle-20260820164325--run-web-be8f68764d86` | MISSING.md  |
| anvil | `web--docs-oracle-plan-od-1--run-web-c8b2113cd478` | MISSING.md  |
| anvil | `web--docs-oracle-plan-od-5--run-web-b526e09ac16a` | MISSING.md  |
| anvil | `web--docs-oracle-plan-od-8--run-web-fd4dbf0deb5a` | MISSING.md  |
| anvil | `web--docs-plan-20260820134009--run-web-caaa25930abb` | MISSING.md  |
| anvil | `web--docs-plan-20260820162018--run-web-2b2b7f6a8341` | MISSING.md  |
| anvil | `web--docs-plan-20260820163359--run-web-91bb13d2e744` | MISSING.md  |

## Known holes, confirmed by inspection

- **anvil `run/web` has no review evidence at all.** All 11 review directories on
  that branch contain a single `MISSING.md` — no payload, no reply, no verdict.
- **anvil `oracle-20260820111019.log` is 320 bytes** and, read in full, contains
  only a session-limit message. This is the hole the brief names.
- **anvil `oracle-20260820102317.log` is 762 bytes** — a second near-empty log the
  brief does not name.
- **mobo `steward-od-6` left three dispatches and two logs are absent.** Logs
  exist at `20260820T085531Z/workers/steward-od-6.log` and
  `20260820T102917Z/workers/steward-od-6.log`; a third dispatch has a review
  directory (`20260819T001105Z/reviews/docs-oracle-plan-od-6-df8cc6577487`) and
  no worker log, because that run stamp has no `workers/` directory at all.
- **The three earliest mobo run stamps (`20260818T222639Z`, `20260818T225124Z`,
  `20260819T001105Z`) have `reviews/` but no `workers/`.** Six review sets there
  therefore have no dispatch log behind them.
- **No ruling in any of the three files carries a `Criterion waived:` field.**
  Checked by grep across all 37.
