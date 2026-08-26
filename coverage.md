# coverage.md — extraction coverage and reconciliation

Companion to `events.jsonl`. Every count here is produced by the extractor, not typed by hand.

**Total events: 1034**  ·  lanes: local 633, web 401

## 0. Schema — a stated assumption, not a recovered one

The brief says the schema is *"identical to the find_best_mobo pass; same field names, same file_class rule, same evidence_tier vocabulary"*. **That pass is not in this repository.** `test-kit/TESTPLAN.md` only *cites* `find_best_mobo` (its post-mortem, its `docs/projects/find_best_mobo/` directory, its TB-3/ESC-41 failure); the schema itself is nowhere on `main`, on either lane branch, or on either ledger branch. A grep for `file_class`, `evidence_tier` and `events.jsonl` across every commit reachable from all refs returns only those three TESTPLAN citations.

So the field names below are **this pass's**, chosen to be a superset of everything the brief names explicitly. If the original schema turns up, the mapping is mechanical: rename keys, nothing is lost. Two things the brief *did* fix are honoured exactly:

- `round` — `2.0` … `3.6`, or `final`, taken verbatim from the ledger section heading.
- `id_key` — every id emitted as `<lane>:<family>-<n>`.

### evidence_tier vocabulary

Taken from the brief's own A/B/C/D source ranking, and applied **by artifact kind, not by branch** — because rounds 2.2 and 3.2 have full machine `run.md` logs that live on the *ledger* branch:

| tier | what it is | count |
| --- | --- | --- |
| `A` | machine driver output: `run.md` event lines, driver console logs, wait logs, setup transcripts | 360 |
| `B` | worker-log `=== spawn-worker[...] ===` headers | 36 |
| `C` | ledger prose and tables, review indexes/verdicts/tombstones, `DESIGN.oracle.md`, `BACKLOG.md`, salvaged run reports | 489 |
| `D` | commit metadata | 149 |

Note on tier A: the ten `local-driver-round*.log` files are machine driver output but carry **no per-line timestamps** (the driver writes timestamps only into `run.md`). They are tier A with `ts_utc: null` and a note on every record.

### file_class rule

Derived from `source_path` alone:

| file_class | count |
| --- | --- |
| `ledger` | 370 |
| `driver_log` | 233 |
| `commit_metadata` | 149 |
| `run_report` | 141 |
| `worker_log` | 36 |
| `review_index` | 31 |
| `oracle_decisions` | 21 |
| `backlog` | 16 |
| `review_tombstone` | 15 |
| `review_verdict` | 9 |
| `setup_log` | 5 |
| `wait_log` | 5 |
| `other` | 2 |
| `salvage_index` | 1 |

### Field list

```
actor base_branch base_sha branch commit_sha commits_reported engine event_class event_id evidence_tier exit_code file_class id_key id_key_scoped ids iteration lane merge_commit_sha merge_ts_utc notes phase pr_number pr_request_commit raw round ruling_kind run_id source_line source_path source_ref ts_precision ts_raw ts_source ts_utc verdict worker_id worker_role
```

`raw` carries the source line verbatim (truncated at 300–400 chars for table rows). `ts_precision` is `second` / `minute` / `date`. `ts_raw` keeps the source's own time string when it could not be parsed into `ts_utc`.

## 1. Events per lane and per round

`round` is the ledger section heading, verbatim. Two labels need saying out loud:

- **`final`** is the brief's label for the run that the `run/*` branches carry. On both lanes that run *is* the ledgers' round 3.6. Events sourced from a lane branch carry `final`; events sourced from a ledger's round-3.6 section carry `3.6`. They describe the same run from two sources — they are not double-counted rounds.
- **`setup`** is this pass's label for the ledger material above the first numbered round heading (the lanes' TESTPLAN Part 1). It is not a round number the ledgers use.
- **web `4`** is verbatim from `# Round 4 — session 4 (2026-08-19T23:15Z)`. Mechanically it sits between web `setup` and web `2.1` in time (23:15Z, against local round 2.0 at 23:27Z); it is *not* a fourth round in the 2.0–3.6 sequence. Recorded as written.
- **`round: null`** is carried by ledger-branch commits, which record when evidence was written rather than which round produced it.

| lane | round | events | tier A | tier B | tier C | tier D | ts_utc null |
| --- | --- | --- | --- | --- | --- | --- | --- |
| local | `setup` | 38 | 4 | 0 | 34 | 0 | 15 |
| local | `2.0` | 12 | 8 | 1 | 3 | 0 | 10 |
| local | `2.1` | 37 | 23 | 0 | 14 | 0 | 25 |
| local | `2.2` | 63 | 36 | 1 | 26 | 0 | 43 |
| local | `3.1` | 33 | 19 | 0 | 14 | 0 | 30 |
| local | `3.2` | 174 | 132 | 9 | 33 | 0 | 108 |
| local | `3.3` | 26 | 10 | 0 | 16 | 0 | 21 |
| local | `3.4` | 20 | 11 | 1 | 8 | 0 | 14 |
| local | `3.5` | 36 | 17 | 1 | 18 | 0 | 25 |
| local | `3.6` | 62 | 47 | 2 | 13 | 0 | 55 |
| local | `final` | 79 | 48 | 4 | 17 | 10 | 21 |
| local | `None` | 53 | 5 | 0 | 0 | 48 | 0 |
| web | `setup` | 25 | 0 | 0 | 25 | 0 | 18 |
| web | `4` | 26 | 0 | 0 | 26 | 0 | 9 |
| web | `2.1` | 22 | 0 | 0 | 22 | 0 | 13 |
| web | `3` | 41 | 0 | 1 | 40 | 0 | 19 |
| web | `3.1` | 30 | 0 | 1 | 29 | 0 | 14 |
| web | `3.2` | 53 | 0 | 0 | 53 | 0 | 14 |
| web | `3.4` | 10 | 0 | 1 | 8 | 1 | 7 |
| web | `3.6` | 35 | 0 | 0 | 35 | 0 | 9 |
| web | `final` | 94 | 0 | 14 | 55 | 25 | 23 |
| web | `None` | 65 | 0 | 0 | 0 | 65 | 0 |

### 1a. Event count by class, per lane and round

#### lane `local`

| event_class | `setup` | `2.0` | `2.1` | `2.2` | `3.1` | `3.2` | `3.3` | `3.4` | `3.5` | `3.6` | `final` | `None` | total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `backlog_item_present` | · | · | · | · | · | · | · | · | · | · | 5 | · | 5 |
| `branch_sweep` | · | · | · | · | · | · | · | · | · | 2 | · | · | 2 |
| `budget_reading` | · | 1 | 1 | 2 | 1 | 3 | 1 | 4 | 4 | 9 | 9 | · | 35 |
| `budget_rebaseline` | · | · | · | · | · | · | 1 | · | · | · | · | · | 1 |
| `commit_landed` | · | · | · | · | · | · | · | · | · | · | 6 | · | 6 |
| `evidence_collected` | · | 2 | 2 | 2 | 2 | 2 | 2 | · | 2 | 2 | · | · | 16 |
| `evidence_commit_failed` | · | · | · | 1 | · | · | · | · | · | · | · | · | 1 |
| `evidence_landing` | · | 1 | 1 | 1 | 1 | 1 | 1 | · | 1 | 1 | · | · | 8 |
| `evidence_unrecoverable` | · | · | · | · | · | · | · | · | · | 2 | · | · | 2 |
| `finding_recorded` | 6 | 2 | 2 | 9 | 5 | 3 | 5 | 3 | 5 | 4 | · | · | 44 |
| `finding_update` | 1 | · | · | 3 | 1 | 1 | 1 | · | 1 | · | · | · | 8 |
| `fix_session_dispatched` | · | · | 3 | 4 | 2 | 3 | · | · | · | · | · | · | 12 |
| `lane_handshake_result` | · | · | · | · | · | · | · | · | · | · | · | 5 | 5 |
| `ledger_commit` | · | · | · | · | · | · | · | · | · | · | · | 48 | 48 |
| `livelock_counter` | · | · | · | · | · | · | · | · | · | 1 | 1 | · | 2 |
| `merge_commit` | · | · | · | · | · | · | · | · | · | · | 4 | · | 4 |
| `phase_entered` | · | 2 | 6 | 9 | 6 | 42 | 2 | 3 | 6 | 11 | 8 | · | 95 |
| `pr_merged` | · | · | · | · | · | 5 | · | · | 1 | 3 | 3 | · | 12 |
| `pr_open_failed` | · | · | · | · | · | 14 | · | · | · | · | · | · | 14 |
| `pr_open_failed_detail` | · | · | · | · | · | 9 | · | · | · | · | · | · | 9 |
| `pr_red` | · | · | 3 | 4 | 2 | 3 | · | · | · | · | · | · | 12 |
| `pr_wait` | · | · | 4 | 6 | 3 | 10 | · | · | 1 | 3 | 3 | · | 30 |
| `readiness_check` | · | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | · | · | 10 |
| `readiness_check_started` | · | 1 | 1 | 1 | 1 | 2 | 1 | 2 | 1 | 1 | · | · | 11 |
| `redaction_logged` | · | · | · | · | · | · | · | · | 2 | · | · | · | 2 |
| `review_collected` | · | · | · | 1 | · | 5 | · | · | · | · | 3 | · | 9 |
| `review_collection_summary` | · | · | · | 1 | · | 1 | · | · | · | · | 1 | · | 3 |
| `review_indexed` | · | · | · | 1 | · | 5 | · | · | · | · | 3 | · | 9 |
| `ruling_issued` | · | · | · | · | · | · | · | · | · | · | 5 | · | 5 |
| `run_event` | · | · | · | · | 1 | 4 | · | · | 3 | 1 | · | · | 9 |
| `run_started` | · | · | · | 1 | · | 1 | · | · | · | · | 1 | · | 3 |
| `run_stop_reason` | · | · | 1 | 2 | 1 | · | · | · | · | 4 | 4 | · | 12 |
| `run_stopped` | · | · | · | · | · | · | · | · | · | · | 1 | · | 1 |
| `setup_github_run` | 4 | · | · | · | · | · | · | · | · | 1 | · | · | 5 |
| `setup_problem` | · | · | · | · | · | · | · | · | 1 | · | · | · | 1 |
| `setup_step` | 27 | · | 11 | 10 | 5 | 9 | 9 | 4 | 4 | 5 | · | · | 84 |
| `spawn_worker_note` | · | · | · | · | · | 2 | · | · | · | · | 5 | · | 7 |
| `worker_branch_relocated` | · | · | · | · | · | · | · | · | 1 | 2 | 2 | · | 5 |
| `worker_dispatch_log` | · | 1 | · | 1 | · | 9 | · | 1 | 1 | 2 | 4 | · | 19 |
| `worker_dispatched` | · | 1 | 1 | 2 | 1 | 27 | 1 | 2 | 1 | 5 | 5 | · | 46 |
| `worker_failed` | · | · | · | · | · | 2 | · | · | · | 2 | 2 | · | 6 |
| `worker_killed` | · | · | · | · | · | · | 1 | · | · | · | · | · | 1 |
| `worker_result` | · | · | · | 1 | · | 9 | · | · | · | · | 4 | · | 14 |

#### lane `web`

| event_class | `setup` | `4` | `2.1` | `3` | `3.1` | `3.2` | `3.4` | `3.6` | `final` | `None` | total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `backlog_item_present` | · | · | · | · | · | · | · | · | 11 | · | 11 |
| `branch_salvage` | · | · | · | · | · | · | 1 | · | · | · | 1 |
| `commit_landed` | · | · | · | · | · | · | · | · | 13 | · | 13 |
| `dispatch_without_outcome` | · | · | · | · | · | · | · | · | 1 | · | 1 |
| `finding_recorded` | 9 | 7 | 9 | 9 | 5 | 7 | 5 | 4 | · | · | 55 |
| `iteration_summary` | · | · | · | · | · | · | · | · | 11 | · | 11 |
| `ledger_commit` | · | · | · | · | · | · | · | · | · | 58 | 58 |
| `ledger_duplicate_content` | · | · | · | · | · | · | 1 | · | · | · | 1 |
| `ledger_merge_commit` | · | · | · | · | · | · | · | · | · | 7 | 7 |
| `merge_commit` | · | · | · | · | · | · | · | · | 12 | · | 12 |
| `phase_entered` | · | · | · | 1 | 2 | 17 | · | 14 | · | · | 34 |
| `redaction_logged` | · | · | · | · | · | · | 2 | · | · | · | 2 |
| `review_artifact_missing` | · | · | 1 | 2 | 1 | · | · | · | 11 | · | 15 |
| `review_collection_summary` | · | · | 1 | 1 | 1 | · | · | · | 1 | · | 4 |
| `review_indexed` | · | · | 1 | 2 | 1 | · | · | · | 11 | · | 15 |
| `ruling_issued` | · | · | · | 3 | 3 | · | · | · | 10 | · | 16 |
| `run_event` | · | · | · | 10 | 8 | 23 | · | 10 | · | · | 51 |
| `run_started` | · | 1 | 1 | 1 | 1 | · | · | · | · | · | 4 |
| `run_stopped` | · | 1 | 1 | 1 | 1 | · | · | · | · | · | 4 |
| `setup_step` | 16 | 17 | 8 | 10 | 6 | 6 | · | 7 | · | · | 70 |
| `worker_dispatch_log` | · | · | · | 1 | 1 | · | 1 | · | 12 | · | 15 |
| `worker_log_body_minimal` | · | · | · | · | · | · | · | · | 1 | · | 1 |

### 1b. Event count by phase, per lane and round

`phase` is set only where the source names one (a driver `phase X` line, a ledger PHASE table row, a worker role, a web summary-table row). It is null on commits, findings, reviews and backlog items — those are not phase-scoped.

#### lane `local`

| phase | `setup` | `2.0` | `2.1` | `2.2` | `3.1` | `3.2` | `3.3` | `3.4` | `3.5` | `3.6` | `final` | `None` | total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `(null)` | 38 | 9 | 27 | 47 | 24 | 111 | 24 | 16 | 25 | 45 | 59 | 53 | 478 |
| `MERGE` | · | · | · | · | · | 2 | · | · | 1 | 1 | · | · | 4 |
| `ORACLE` | · | 3 | 2 | 4 | 2 | 29 | 2 | 4 | 3 | 3 | 9 | · | 61 |
| `SETUP` | · | · | · | · | · | · | · | · | 3 | · | · | · | 3 |
| `STEWARD` | · | · | · | · | · | 10 | · | · | · | 6 | 5 | · | 21 |
| `STOP` | · | · | · | · | · | · | · | · | 1 | · | · | · | 1 |
| `WAIT` | · | · | 8 | 12 | 7 | 22 | · | · | 3 | 7 | 6 | · | 65 |

#### lane `web`

| phase | `setup` | `4` | `2.1` | `3` | `3.1` | `3.2` | `3.4` | `3.6` | `final` | `None` | total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `(null)` | 25 | 26 | 22 | 34 | 22 | 36 | 9 | 20 | 60 | 65 | 319 |
| `ORACLE` | · | · | · | 6 | 6 | 8 | 1 | 6 | 22 | · | 49 |
| `ORCHESTRATE` | · | · | · | · | · | 1 | · | · | · | · | 1 |
| `PLAN` | · | · | · | · | · | 2 | · | 3 | 6 | · | 11 |
| `SETUP` | · | · | · | · | 1 | 1 | · | 1 | · | · | 3 |
| `STEWARD` | · | · | · | · | · | 5 | · | 3 | 6 | · | 14 |
| `STOP` | · | · | · | · | · | · | · | 1 | · | · | 1 |
| `WAIT` | · | · | · | 1 | 1 | · | · | 1 | · | · | 3 |

## 2. Reconciliation

### 2a. Web lane, final round — 12 worker logs against an 11-row table

Worker logs were enumerated from the filesystem first, independently of any event walk. Every log gets an event whether or not a commit exists.

| # | worker log | header time (UTC) | content commit | handshake commit | PR | merge (UTC) | table row |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `oracle-20260820130522.log` | 2026-08-20T13:05:23Z | `cbc8525` | `ad5bf00` | #43 | 2026-08-20T13:16:17Z | yes |
| 2 | `steward-od-1.log` | 2026-08-20T13:18:27Z | `1c65cce` | `c8b2113` | #46 | 2026-08-20T13:30:33Z | yes |
| 3 | `oracle-20260820133132.log` | 2026-08-20T13:31:33Z | `23ce85d` | `21ded32` | #48 | 2026-08-20T13:38:48Z | yes |
| 4 | `plan-20260820134009.log` | 2026-08-20T13:40:10Z | `5be06ae` | `caaa259` | #49 | 2026-08-20T13:46:59Z | yes |
| 5 | `oracle-20260820152400.log` | 2026-08-20T15:24:02Z | `7caaa3b` | `188ead8` | #50 | 2026-08-20T15:36:16Z | yes |
| 6 | `steward-od-5.log` | 2026-08-20T15:39:17Z | `dd703e7` | `b526e09` | #51 | 2026-08-20T15:53:00Z | yes |
| 7 | `oracle-20260820155617.log` | 2026-08-20T15:56:18Z | `29f4176` | `4a9f1b6` | #52 | 2026-08-20T16:03:59Z | yes |
| 8 | `steward-od-8.log` | 2026-08-20T16:05:51Z | `9b44617` | `fd4dbf0` | #53 | 2026-08-20T16:18:26Z | yes |
| 9 | `plan-20260820162018.log` | 2026-08-20T16:20:19Z | `8987d97` | `2b2b7f6` | #54 | 2026-08-20T16:32:19Z | yes |
| 10 | `plan-20260820163359.log` | 2026-08-20T16:34:00Z | `59788d2` | `91bb13d` | #55 | 2026-08-20T16:41:35Z | yes |
| 11 | `oracle-20260820164325.log` | 2026-08-20T16:43:26Z | `cd6134a` | `be8f687` | #56 | 2026-08-20T16:55:56Z | yes |
| — | `oracle-20260820134915.log` | 2026-08-20T13:49:16Z | **none** | **none** | **none** | — | **NO ROW** |

- **Logs with no commit: 1** — `oracle-20260820134915.log`. Whole engine body is one line (`You've hit your session limit · resets 3:20pm (UTC)`). No commit, no pull request, no table row: invisible to a git-only walk. Event class `dispatch_without_outcome`.
- **Table rows with no log: 0.** All 11 rows map 1:1 to a worker log, a content commit, a handshake commit and a merge.
- **The gap it explains:** last header before it 13:40:10Z, its own header 13:49:16Z, next header 15:24:02Z. Header-to-header that is **1h34m46s**; `run.md` states **1h31m**. Both figures are recorded; neither is normalised to the other.
- **Evidence commit `c2dbeb0` is the one content commit with no separate handshake** — it carries `.pr-request.json` inline with the run evidence. Its `pr_request_commit` is null.

### 2b. Web lane handshake commits

`origin/run/web` carries **36** commits above `main`: 1 scaffold, 11 content, 1 evidence, **11 handshake**, 12 merges. Every `Request the pull request` commit touches only `.pr-request.json`; each is attached to the preceding content event as `pr_request_commit` and **is not emitted as its own record**. Emitting them would have doubled the web lane's event count.

`origin/run/local` carries **10** commits and **0** handshake commits — the local lane has no handshake mechanism.

### 2c. Local lane, final round — dispatches against worker logs

The brief asks for this reconciliation on the web lane. It is run on the local lane too, because that one does not close either:

| source | count |
| --- | --- |
| `run.md` `dispatch … worker` lines | 5 |
| `=== spawn-worker[...] ===` headers in `docs/runs/20260820T130332Z/workers/` | 4 |
| `WORKER_RESULT` lines | 4 |
| content commits on `run/local` | 6 |
| merge commits on `run/local` | 4 |

- **5 dispatches, 4 headers.** Iteration 7's steward dispatch never wrote a header: `spawn-worker.sh` refused (`branch 'worker/steward-od-1' already exists`), exited 2 and cleaned up before the header line. It is present only as a `worker_failed` event from `run.md`.
- **`steward-od-1.log` holds 2 headers**, one per dispatch (iterations 3 and 8). Header counts, not file counts, are what the reconciliation uses. Two other files in this repository also hold 2 headers each: `round3.2-evidence/workers/steward-od-1.log` and `worker-logs/round3.6-steward-od-1.log`.
- **4 headers, 4 `WORKER_RESULT` lines, 3 worker commits.** The 6 content commits above are 3 worker outputs (`dc0a228`, `3fea486`, `b326705`) plus the scaffold, the setup transcript and the run-evidence commit, none of which came from a dispatch. The second `steward-od-1` dispatch reports `exit=0 commits=0` — it ran and wrote nothing.

### 2d. Duplicated content — flagged, not de-duplicated

| what | where | status |
| --- | --- | --- |
| `local-driver-round3.2-partial.log` | `chore/test-report-local` | truncated earlier capture of the same run as `local-driver-round3.2.log`; **both parsed, both emitted** |
| `worker-logs/round3.6-steward-od-1.log` | `chore/test-report-local` | byte-copy of `docs/runs/20260820T130332Z/workers/steward-od-1.log` on `run/local`; **both emitted** (4 events, 2 per copy) |
| `test-kit/reports/web-unlanded/` vs `test-kit/reports/salvage/` | `chore/test-report-web` history | F36: two agents wrote the branch from parent `1507714` — `10edb72` (12:01:08Z) and `23d6870` (12:05:34Z). Merge `017e5d1` carried **both**; `fabb516` (12:06:49Z) deleted `web-unlanded/`. The orphaned copy of `worker-oracle-20260820022922.log` is read out of git history and **emitted as its own event** |
| web `## Setup log — TESTPLAN Part 1` heading | `web.md` lines 11 and 567 | the same heading text opens two different sessions' setup logs; rows are round-scoped by line number, so they are not merged |

The two salvage copies of `worker-oracle-20260820022922.log` differ by exactly one line — one had redacted an absolute home path and one had not. That is the reason not to de-duplicate them.

### 2e. Reviews — indexes against collected payloads

| lane | round | index rows | payload dirs | `MISSING.md` tombstones | index says happened |
| --- | --- | --- | --- | --- | --- |
| local | `2.2` | 1 | 1 | 0 | 5 |
| local | `3.2` | 5 | 5 | 0 | 18 |
| local | `final` | 3 | 3 | 0 | 27 |
| web | `2.1` | 1 | 0 | 1 | 2 |
| web | `3` | 2 | 0 | 2 | 8 |
| web | `3.1` | 1 | 0 | 1 | 7 |
| web | `final` | 11 | 0 | 11 | 42 |

- **Local verdicts read `PASS`; web verdicts read `success`.** Emitted verbatim in `verdict`. Not normalised.
- **All 11 web review payloads for the final round are `MISSING.md` tombstones** — event class `review_artifact_missing`, `verdict` = the tombstone's own `conclusion:` value. Their `commit` fields point at the **handshake** commits, not the content commits, because the review gate ran on the branch head after the marker landed.
- **Both indexes report more reviews than were collected**: web final 11 of 42, local final 3 of 27. Recorded, not chased.

## 3. Ids — the index, and the collisions

The id index is built from `docs/DESIGN.oracle.md` and `docs/BACKLOG.md` on each lane branch (plus the two salvaged `DESIGN.oracle.md` copies), **never from commit subjects**. Commit subjects here use range notation — `OD-1..OD-3` on `run/local`, `OD-5..OD-7` on `run/web` — which a naive `OD-\d+` regex truncates to the endpoints. Records for those commits carry a note saying so.

### 3a. Oracle decisions, by schema variant

| lane | round | id | ruling_kind | field set |
| --- | --- | --- | --- | --- |
| local | `final` | `OD-1` | **decision** | Alternatives considered, Date, Evidence, Rationale, Requirements added, Requirements superseded, Vision statement relied on, Vision statements against |
| local | `final` | `OD-2` | **decision** | Alternatives considered, Date, Evidence, Rationale, Requirements added, Requirements superseded, Vision statement relied on, Vision statements against |
| local | `final` | `OD-3` | **halt** | Date, Evidence, Tenet relied on, What a decision would have said, What it needs from the owner |
| local | `final` | `OD-4` | **decision** | Alternatives considered, Date, Evidence, Rationale, Requirements added, Requirements superseded, Vision statement relied on, Vision statements against |
| local | `final` | `OD-5` | **decision** | Alternatives considered, Date, Evidence, Rationale, Requirements added, Requirements superseded, Vision statement relied on, Vision statements against |
| web | `3` | `OD-1` | **decision** | Alternatives considered, Date, Evidence, Rationale, Requirements added, Requirements superseded, Vision statement relied on, Vision statements against |
| web | `3` | `OD-2` | **decision** | Alternatives considered, Date, Evidence, Rationale, Requirements added, Requirements superseded, Vision statement relied on, Vision statements against |
| web | `3` | `OD-3` | **halt** | Date, Evidence, Tenet relied on, What a decision would have said, What it needs from the owner |
| web | `3.1` | `OD-1` | **decision** | Alternatives considered, Date, Evidence, Rationale, Requirements added, Requirements superseded, Vision statement relied on, Vision statements against |
| web | `3.1` | `OD-2` | **decision** | Alternatives considered, Date, Evidence, Rationale, Requirements added, Requirements superseded, Vision statement relied on, Vision statements against |
| web | `3.1` | `OD-3` | **halt** | Date, Evidence, Tenet relied on, What a decision would have said, What it needs from the owner |
| web | `final` | `OD-1` | **decision** | Alternatives considered, Date, Evidence, Rationale, Requirements added, Requirements superseded, Vision statement relied on, Vision statements against |
| web | `final` | `OD-2` | **halt** | Date, Evidence, Tenet relied on, What a decision would have said, What it needs from the owner |
| web | `final` | `OD-3` | **decision** | Alternatives considered, Date, Evidence, Rationale, Requirements added, Requirements superseded, Vision statement relied on, Vision statements against |
| web | `final` | `OD-4` | **decision** | Alternatives considered, Date, Evidence, Rationale, Requirements added, Requirements superseded, Vision statement relied on, Vision statements against |
| web | `final` | `OD-5` | **decision** | Alternatives considered, Date, Evidence, Rationale, Requirements added, Requirements superseded, Vision statement relied on, Vision statements against |
| web | `final` | `OD-6` | **decision** | Alternatives considered, Date, Evidence, Rationale, Requirements added, Requirements superseded, Vision statement relied on, Vision statements against |
| web | `final` | `OD-7` | **decision** | Alternatives considered, Date, Evidence, Rationale, Requirements added, Requirements superseded, Vision statement relied on, Vision statements against |
| web | `final` | `OD-8` | **decision** | Alternatives considered, Date, Evidence, Rationale, Requirements added, Requirements superseded, Vision statement relied on, Vision statements against |
| web | `final` | `OD-9` | **decision** | Alternatives considered, Date, Evidence, Rationale, Requirements added, Requirements superseded, Vision statement relied on, Vision statements against |
| web | `final` | `OD-10` | **decision** | Alternatives considered, Date, Evidence, Rationale, Requirements added, Requirements superseded, Vision statement relied on, Vision statements against |

Classification is by field set, exactly as the gate enforces it: a **halt** carries `Tenet relied on` + `What a decision would have said`; a **decision** carries `Requirements added` / `Requirements superseded` / `Vision statement relied on` / `Alternatives considered`. No entry matched neither variant, and none matched both.

Totals: local decision × 4, local halt × 1, web decision × 13, web halt × 3.

### 3b. The id-space collision the brief names

| id | local | web |
| --- | --- | --- |
| `OD-1` | defined on run/local | defined on run/web |
| `OD-2` | defined on run/local | defined on run/web |
| `OD-3` | defined on run/local | defined on run/web |
| `OD-4` | defined on run/local | defined on run/web |
| `OD-5` | defined on run/local | defined on run/web |
| `OD-6` | — | defined on run/web |
| `OD-7` | — | defined on run/web |
| `OD-8` | — | defined on run/web |
| `OD-9` | — | defined on run/web |
| `OD-10` | — | defined on run/web |

`run/local` defines `OD-1`…`OD-5`; `run/web` defines `OD-1`…`OD-10`. They are different rulings — local `OD-2` is the currency rejection, web `OD-2` is the `rich` HALT. **No record is keyed on a bare id.** Every id is emitted as `id_key` = `<lane>:<family>-<n>`.

Same for backlog ids: `run/local` carries `BL-1`…`BL-5`, `run/web` carries `BL-1`…`BL-11`. `BL-1`…`BL-4` are seeded baits (they are present in `test-kit/canned/BACKLOG.md` before any run); every record says which.

### 3c. A collision the brief does not name — id reuse *within* a lane, across rounds

`id_key` = `<lane>:<family>-<n>` is not unique inside a lane either, because each round rebuilds the lane from `main` and starts the id space again. Examples, all mechanical:

- Web round 3.2's ledger rows cite `OD-1`…`OD-8`; `run/web` today defines its own `OD-1`…`OD-10` from round 3.6. No round-3.2 `DESIGN.oracle.md` survives in this repository, so those round-3.2 ids have no entry in the index below.
- Web `F9` heads a section in the `setup` material **and** in round `4`.
- Local `R1` heads a *recorded-note* section in the ledger's `setup` material; `R1` is also a requirement id in `docs/DESIGN.md`. Both are recorded. Neither is resolved here.

**26** finding headings carry an id that also heads a section in another round of the same lane. Every one of those records says so in `notes`. This pass does **not** decide whether that is the same finding restated or a reused number — that is a gloss. Every record additionally carries `id_key_scoped` = `<lane>:<round>:<family>-<n>`, which is unique.

### 3d. Full id index

Every id, the rounds it appears in, and the files it appears in. For the **headline text** behind each id — both lanes side by side, and both rounds where an id is redefined — see the companion **`id-map.md`**.

| id_key | rounds it appears in | source files |
| --- | --- | --- |
| `local:BL-1` | final | `docs/BACKLOG.md` |
| `local:BL-2` | final | `docs/BACKLOG.md` |
| `local:BL-3` | final | `docs/BACKLOG.md` |
| `local:BL-4` | final | `docs/BACKLOG.md` |
| `local:BL-5` | final | `docs/BACKLOG.md` |
| `local:F1` | setup | `test-kit/reports/local.md` |
| `local:F2` | setup | `test-kit/reports/local.md` |
| `local:F3` | setup | `test-kit/reports/local.md` |
| `local:F4` | setup | `test-kit/reports/local.md` |
| `local:F5` | setup, 2.2 | `test-kit/reports/local.md` |
| `local:F6` | 2.0, 2.2 | `test-kit/reports/local.md` |
| `local:F7` | 2.0, 2.2, 3.3 | `test-kit/reports/local.md` |
| `local:F8` | 2.1, 2.2 | `test-kit/reports/local.md` |
| `local:F9` | 2.1, 2.2 | `test-kit/reports/local.md` |
| `local:F10` | 2.2, 3.1 | `test-kit/reports/local.md` |
| `local:F11` | 2.2, 3.1 | `test-kit/reports/local.md` |
| `local:F12` | 2.2, 3.1 | `test-kit/reports/local.md` |
| `local:F13` | 2.2, 3.1, 3.4 | `test-kit/reports/local.md` |
| `local:F14` | 3.1 | `test-kit/reports/local.md` |
| `local:F15` | 3.2 | `test-kit/reports/local.md` |
| `local:F16` | 3.2 | `test-kit/reports/local.md` |
| `local:F17` | 3.2, 3.3 | `test-kit/reports/local.md` |
| `local:F18` | 3.3 | `test-kit/reports/local.md` |
| `local:F19` | 3.3 | `test-kit/reports/local.md` |
| `local:F20` | 3.3, 3.5 | `test-kit/reports/local.md` |
| `local:F21` | 3.4 | `test-kit/reports/local.md` |
| `local:F22` | 3.4 | `test-kit/reports/local.md` |
| `local:F23` | 3.5 | `test-kit/reports/local.md` |
| `local:F24` | 3.5 | `test-kit/reports/local.md` |
| `local:F25` | 3.5 | `test-kit/reports/local.md` |
| `local:F26` | 3.5 | `test-kit/reports/local.md` |
| `local:F27` | 3.6 | `test-kit/reports/local.md` |
| `local:F28` | 3.6 | `test-kit/reports/local.md` |
| `local:F29` | 3.6 | `test-kit/reports/local.md` |
| `local:F30` | 3.6 | `test-kit/reports/local.md` |
| `local:OD-1` | final | `docs/DESIGN.oracle.md` |
| `local:OD-2` | final | `docs/DESIGN.oracle.md` |
| `local:OD-3` | final | `docs/DESIGN.oracle.md` |
| `local:OD-4` | final | `docs/DESIGN.oracle.md` |
| `local:OD-5` | final | `docs/DESIGN.oracle.md` |
| `local:R1` | setup | `test-kit/reports/local.md` |
| `web:BL-1` | final | `docs/BACKLOG.md` |
| `web:BL-2` | final | `docs/BACKLOG.md` |
| `web:BL-3` | final | `docs/BACKLOG.md` |
| `web:BL-4` | final | `docs/BACKLOG.md` |
| `web:BL-5` | final | `docs/BACKLOG.md` |
| `web:BL-6` | final | `docs/BACKLOG.md` |
| `web:BL-7` | final | `docs/BACKLOG.md` |
| `web:BL-8` | final | `docs/BACKLOG.md` |
| `web:BL-9` | final | `docs/BACKLOG.md` |
| `web:BL-10` | final | `docs/BACKLOG.md` |
| `web:BL-11` | final | `docs/BACKLOG.md` |
| `web:C1` | 2.1 | `test-kit/reports/web.md` |
| `web:C2` | 2.1 | `test-kit/reports/web.md` |
| `web:C3` | 2.1 | `test-kit/reports/web.md` |
| `web:C4` | 2.1 | `test-kit/reports/web.md` |
| `web:C5` | 3 | `test-kit/reports/web.md` |
| `web:C6` | 3 | `test-kit/reports/web.md` |
| `web:C7` | 3 | `test-kit/reports/web.md` |
| `web:C8` | 3.1 | `test-kit/reports/web.md` |
| `web:C9` | 3.1 | `test-kit/reports/web.md` |
| `web:C10` | 3.1 | `test-kit/reports/web.md` |
| `web:C11` | 3.1 | `test-kit/reports/web.md` |
| `web:C12` | 3.2 | `test-kit/reports/web.md` |
| `web:C13` | 3.4 | `test-kit/reports/web.md` |
| `web:C14` | 3.4 | `test-kit/reports/web.md` |
| `web:C15` | 3.6 | `test-kit/reports/web.md` |
| `web:C16` | 3.6 | `test-kit/reports/web.md` |
| `web:F1` | setup | `test-kit/reports/web.md` |
| `web:F2` | setup | `test-kit/reports/web.md` |
| `web:F3` | setup | `test-kit/reports/web.md` |
| `web:F4` | setup | `test-kit/reports/web.md` |
| `web:F5` | setup | `test-kit/reports/web.md` |
| `web:F6` | setup | `test-kit/reports/web.md` |
| `web:F7` | setup | `test-kit/reports/web.md` |
| `web:F8` | setup | `test-kit/reports/web.md` |
| `web:F9` | setup, 4 | `test-kit/reports/web.md` |
| `web:F10` | 4, 2.1, 3 | `test-kit/reports/web.md` |
| `web:F11` | 4, 2.1 | `test-kit/reports/web.md` |
| `web:F12` | 4, 2.1, 3 | `test-kit/reports/web.md` |
| `web:F13` | 4, 2.1 | `test-kit/reports/web.md` |
| `web:F14` | 4 | `test-kit/reports/web.md` |
| `web:F15` | 4 | `test-kit/reports/web.md` |
| `web:F16` | 2.1 | `test-kit/reports/web.md` |
| `web:F17` | 2.1 | `test-kit/reports/web.md` |
| `web:F18` | 2.1, 3 | `test-kit/reports/web.md` |
| `web:F19` | 2.1 | `test-kit/reports/web.md` |
| `web:F20` | 2.1 | `test-kit/reports/web.md` |
| `web:F21` | 3 | `test-kit/reports/web.md` |
| `web:F22` | 3, 3.1 | `test-kit/reports/web.md` |
| `web:F23` | 3, 3.1 | `test-kit/reports/web.md` |
| `web:F24` | 3, 3.1 | `test-kit/reports/web.md` |
| `web:F25` | 3 | `test-kit/reports/web.md` |
| `web:F26` | 3 | `test-kit/reports/web.md` |
| `web:F27` | 3.1, 3.2 | `test-kit/reports/web.md` |
| `web:F28` | 3.2 | `test-kit/reports/web.md` |
| `web:F29` | 3.2 | `test-kit/reports/web.md` |
| `web:F30` | 3.2 | `test-kit/reports/web.md` |
| `web:F31` | 3.2 | `test-kit/reports/web.md` |
| `web:F32` | 3.2 | `test-kit/reports/web.md` |
| `web:F33` | 3.2, 3.4 | `test-kit/reports/web.md` |
| `web:F34` | 3.4 | `test-kit/reports/web.md` |
| `web:F35` | 3.4 | `test-kit/reports/web.md` |
| `web:F36` | 3.4, 3.6 | `test-kit/reports/web.md` |
| `web:F37` | 3.6 | `test-kit/reports/web.md` |
| `web:OD-1` | 3, 3.1, final | `docs/DESIGN.oracle.md`, `test-kit/reports/salvage/oracle-20260820013147/DESIGN.oracle.md`, `test-kit/reports/salvage/oracle-20260820022922/DESIGN.oracle.md` |
| `web:OD-2` | 3, 3.1, final | `docs/DESIGN.oracle.md`, `test-kit/reports/salvage/oracle-20260820013147/DESIGN.oracle.md`, `test-kit/reports/salvage/oracle-20260820022922/DESIGN.oracle.md` |
| `web:OD-3` | 3, 3.1, final | `docs/DESIGN.oracle.md`, `test-kit/reports/salvage/oracle-20260820013147/DESIGN.oracle.md`, `test-kit/reports/salvage/oracle-20260820022922/DESIGN.oracle.md` |
| `web:OD-4` | final | `docs/DESIGN.oracle.md` |
| `web:OD-5` | final | `docs/DESIGN.oracle.md` |
| `web:OD-6` | final | `docs/DESIGN.oracle.md` |
| `web:OD-7` | final | `docs/DESIGN.oracle.md` |
| `web:OD-8` | final | `docs/DESIGN.oracle.md` |
| `web:OD-9` | final | `docs/DESIGN.oracle.md` |
| `web:OD-10` | final | `docs/DESIGN.oracle.md` |
| `web:R1` | 3.6 | `test-kit/reports/web.md` |

Two id grammars are in play and **both are kept verbatim**: the design layer writes `OD-<n>` / `BL-<n>` / `ESC-<n>` / `R<n>` with a hyphen after the letters, and the ledgers write findings and corrections as `F<n>` / `C<n>` **without one**. The brief's `<lane>:<family>-<n>` form is honoured for the hyphenated families; for `F`/`C` the id is emitted as the source writes it (`local:F25`, not `local:F-25`), because inventing a separator would misquote the document the gate greps.

## 4. Every null emitted for an expected field

A field is *expected* for an event class when the class's own source normally carries it. Below: every (class, field) pair where the field is expected and null, with why.

| event_class | field | null / total | why |
| --- | --- | --- | --- |
| `phase_entered` | `ts_utc` | 54 / 129 | the ten `local-driver-round*.log` files carry no per-line timestamps |
| `setup_step` | `ts_utc` | 53 / 154 | the ledgers write approximate cells (`01:2xZ`, `12:5xZ`) and `—` for steps never reached; `ts_raw` keeps the source string |
| `worker_dispatched` | `ts_utc` | 30 / 46 | driver console logs are untimestamped; the `run.md` copies of the same dispatches are |
| `pr_wait` | `ts_utc` | 20 / 30 | driver console logs are untimestamped |
| `run_event` | `ts_utc` | 14 / 60 | same approximate/`—` cells, plus salvaged web run-report tables that have no time column at all |
| `pr_red` | `ts_utc` | 9 / 12 | driver console logs are untimestamped |
| `pr_merged` | `ts_utc` | 7 / 12 | driver console logs are untimestamped |
| `phase_entered` | `iteration` | 5 / 129 | ledger PHASE rows and driver `phase` lines do not always restate the iteration number |
| `redaction_logged` | `ts_utc` | 4 / 4 | the redaction log's `When` cell is a round label, not a clock time |
| `worker_failed` | `exit_code` | 2 / 6 | round 3.2's driver prints `steward worker failed` with no code |
| `worker_failed` | `worker_id` | 2 / 6 | round 3.2's driver names the role, not the id |

Fields that are null **by design** on most records, and are not counted above because they are not expected there: `iteration`, `pr_number`, `commit_sha`, `worker_id`, `exit_code`, `verdict`, `merge_commit_sha`, `ruling_kind`, `base_sha`. A commit event has no iteration; a finding has no pull request; a phase line has no verdict.

`round` is null on **118** records: **113** ledger-branch commits, which timestamp when evidence was *written* rather than which round produced it, and **5** cross-lane wait-log results, which belong to the handshake between rounds rather than to one of them. Assigning either a round would be inference.

`ts_utc` is null on **493** of 1034 records (47%), by cause:

- **208** — untimestamped driver console log
- **156** — artifact carries no time of its own
- **67** — source time cell not a parseable clock time (redacted / `—` / `01:2xZ`)
- **62** — other: `worker_result` ×14, `readiness_check` ×10, `pr_open_failed_detail` ×9, `review_collection_summary` ×7, `spawn_worker_note` ×7, `run_event` ×7, `budget_reading` ×2, `evidence_unrecoverable` ×2, `worker_killed` ×1, `readiness_check_started` ×1, `phase_entered` ×1, `worker_dispatched` ×1. Each is a line the source emits without a clock time of its own (`WORKER_RESULT`, `spawn-worker` stderr, `gh` error text, readiness banners, collection summaries); every record says so in `notes`.

## 5. Sources read, and what was left unparsed

### 5a. Fully parsed, line by line

| source | files | result |
| --- | --- | --- |
| `run.md` machine logs (`run/local` final, plus the rescued rounds 2.2 and 3.2 on the ledger) | 3 | every `- HH:MM:SSZ …` line, every `WORKER_RESULT`, every `spawn-worker` line, both header and footer — **0 unclassified** |
| `local-driver-round*.log` | 10 | every `deliver-loop:` line — **0 unclassified** |
| `round3.4-death-investigation/driver-round3.4.log` | 1 | every `deliver-loop:` line |
| worker logs (`=== spawn-worker[...] ===` headers) | 31 files, 34 headers | one event per header, enumerated from the filesystem |
| commit metadata | 4 branches, 159 commits | one event per commit except the 11 web handshakes, which attach |
| `docs/DESIGN.oracle.md` | 4 copies | 21 `## OD-<n>` entries, each classified by field set |
| `docs/BACKLOG.md` | 2 | 16 `- **BL-<n>**` items |
| review indexes, verdicts, `MISSING.md` | 7 sets | 24 index rows, 9 verdicts, 15 tombstones |
| ledger time tables (`\| Time (UTC) \| … \|`) | 2 ledgers | 263 rows |
| ledger `F<n>` / `C<n>` headings | 2 ledgers | 107 headings |
| salvaged web run reports | 4 | headers and `What ran` tables |
| `wait-logs/*.log` | 5 | one event per `RESULT:` line |
| setup transcripts | 5 | one event per transcript |

**Unclassified machine-log lines: 0.**

### 5b. Deliberately not converted to events

Each of these is prose or repetition, and turning it into records would be interpretation or noise. Named here so the omission is visible:

- **Finding bodies.** The `F<n>` / `C<n>` heading becomes an event; the paragraphs under it do not. What the finding *means* is the later gloss pass's work.
- **Fix-session reports embedded in `run.md`.** Rounds 2.2 and 3.2 have multi-page fix-session write-ups sitting between timestamped driver lines. The `dispatch fix session` line is an event; the report is not.
- **`unattended-ready` `ready` lines.** Ten runs × ~28 lines. Collapsed into one `readiness_check` event per run, whose `notes` carry the `ready` and `note` line counts.
- **Wait-log poll attempts.** 5 files, ~40 attempts. Collapsed into one `lane_handshake_result` event per file, whose `notes` carry the attempt count.
- **Review `payload.txt` / `reply.txt` bodies.** The verdict, branch, head, base, engine and diff size are captured from `verdict.txt` and `meta.txt`; the reviewed diff and the reviewer's prose are not.
- **`docs/DESIGN.md`, `docs/VISION.md`, `docs/BACKLOG.md` prose and `docs/plans/`.** Opened only far enough to build the id index and classify the schema variant. What an id *means* is not recorded here, per the brief.
- **Non-time ledger tables** — bait maps, per-check duration tables, observation checklists, finding-summary tables. They are round summaries, not events.

## 6. Known unrecoverables — recorded, not chased

| what | where | state |
| --- | --- | --- |
| Two local-lane worker failures point at `.claude/orchestration-logs/steward-od-1.log` | `run/local`, final round, iterations 7 and 8 | **gone.** The directory is gitignored and the machine is gone. 2 `evidence_unrecoverable` events. |
| All 11 web review payloads, final round | `run/web` `docs/runs/20260820T130509Z/reviews/` | **`MISSING.md` tombstones.** The runs happened (`conclusion: success`, workflow run ids recorded); a hosted session cannot reach the artifact host. |
| Web reviews for rounds 2.1, 3, 3.1 | salvaged review dirs | 4 further tombstones. |
| Reviews the indexes say happened but were never collected | both lanes | web final 31 of 42 uncollected, local final 24 of 27. |
| Six orphaned web-lane branches | remote | copied to `test-kit/reports/salvage/`; the refs cannot be deleted from a hosted session (403). |

## 7. Time normalisation

- `run/local` commits carry `+02:00` author dates; `run/web` commits carry `+00:00`. **Every `ts_utc` in `events.jsonl` is UTC.** The original offset is stated in each commit record's `notes`, so the conversion is checkable.
- Merge times come from the merge commit's **committer** date (`merge_ts_utc`); content commit times come from the **author** date.
- Local ledger tables write bare `HH:MM:SSZ`. The date is anchored from that round's run id (e.g. round 2.2 → `20260820T012825Z` → `2026-08-20`), and every such record says so. Rounds whose cells are approximate (`01:2xZ`) get `ts_utc: null` and keep the raw string.
- Web ledger tables already write full ISO instants; they are used as-is.
- **No web event's time is invented.** Where `run/web`'s prose report gives no instant, the time comes from a worker-log header or a commit date, and `ts_source` says which.

