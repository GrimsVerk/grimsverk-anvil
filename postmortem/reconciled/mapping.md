# mapping.md — every transformation, with counts

Produced by `reconcile.py` on 2026-08-26. Every rule here is the rule the script applied; nothing else was done to the data. Records are emitted in input order: the 616 mobo records first, then the 1034 anvil records. No record was renumbered; `source_event_id` carries the original `event_id` verbatim (the two fields are equal — the field exists so the provenance survives any later re-keying).

## 1. Field renames (anvil -> unified; mobo names canonical)

| anvil field | unified field | records carrying a non-null value |
| --- | --- | ---: |
| `actor` | `actor_role` | 1018 of 1034 |
| `engine` | `engine_model` | 70 of 1034 |
| `ids` | `ids_referenced` | 1034 of 1034 |
| `ts_precision` | `timestamp_precision` | 541 of 1034 |
| `ts_utc` | `timestamp_utc` | 541 of 1034 |

Kept unprefixed from anvil (null on all 616 mobo records): `ts_raw`, `ts_source`, `raw`, `source_path`, `source_line`.

Anvil-only fields, kept as-is and null on all 616 mobo records: `base_branch`, `base_sha`, `branch`, `commits_reported`, `exit_code`, `id_key`, `id_key_scoped`, `merge_commit_sha`, `merge_ts_utc`, `pr_request_commit`, `round`, `ruling_kind`, `run_id`, `verdict`, `worker_id`, `worker_role`.

Mobo-only fields, kept as-is and null on all 1034 anvil records: `files_touched`, `gap_seconds`, `oracle_bytes_added`.

Added to every record: `repo` ("mobo" | "anvil"), `source_event_id`, `evidence_tier_source`, `event_subclass`, `bl_opened`, `bl_derivation`.

One shape note, stated rather than normalised: `ids_referenced` keeps each source's own shape — mobo records carry objects `{family, id, source}`, anvil records carry plain strings. Collapsing either into the other would drop information (mobo's per-id `source` tag) or invent it (a `source` for anvil ids).

## 2. evidence_tier collapse (TASK 2)

| repo | source value | unified value | records |
| --- | --- | --- | ---: |
| mobo | `recorded` | `recorded` | 200 |
| mobo | `derived` | `derived` | 198 |
| mobo | `reconstructed` | `reconstructed` | 218 |
| anvil | `A` | `recorded` | 360 |
| anvil | `B` | `derived` | 36 |
| anvil | `C` | `reconstructed` | 489 |
| anvil | `D` | `derived` | 149 |

**Collapse:** anvil `B` (worker-log headers, 36 records) and anvil `D` (commit metadata, 149 records) both map to `derived` — 185 records. The distinction survives in `evidence_tier_source`, which keeps the original string on every record (mobo records carry their own value there too).

## 3. event_class mapping (TASK 3)

`event_subclass` = the original class string, verbatim, on every record. `event_class` = the unified twelve. The 12 mobo classes pass through unchanged. Every anvil class, one line each:

| anvil event_class | unified event_class | records |
| --- | --- | ---: |
| `backlog_item_present` | `other` | 16 |
| `branch_salvage` | `other` | 1 |
| `branch_sweep` | `other` | 2 |
| `budget_reading` | `other` | 35 |
| `budget_rebaseline` | `other` | 1 |
| `commit_landed` | `other` | 19 |
| `dispatch_without_outcome` | `worker_dispatched` | 1 |
| `evidence_collected` | `other` | 16 |
| `evidence_commit_failed` | `other` | 1 |
| `evidence_landing` | `other` | 8 |
| `evidence_unrecoverable` | `other` | 2 |
| `finding_recorded` | `finding_logged` | 99 |
| `finding_update` | `finding_logged` | 8 |
| `fix_session_dispatched` | `worker_dispatched` | 12 |
| `iteration_summary` | `other` | 11 |
| `lane_handshake_result` | `other` | 5 |
| `ledger_commit` | `other` | 106 |
| `ledger_duplicate_content` | `other` | 1 |
| `ledger_merge_commit` | `other` | 7 |
| `livelock_counter` | `other` | 2 |
| `merge_commit` | `pr_merged` | 16 |
| `phase_entered` | `other` | 129 |
| `pr_merged` | `pr_merged` | 12 |
| `pr_open_failed` | `other` | 14 |
| `pr_open_failed_detail` | `other` | 9 |
| `pr_red` | `check_failed` | 12 |
| `pr_wait` | `other` | 30 |
| `readiness_check` | `other` | 10 |
| `readiness_check_started` | `other` | 11 |
| `redaction_logged` | `operator_action` | 4 |
| `review_artifact_missing` | `other` | 15 |
| `review_collected` | `other` | 9 |
| `review_collection_summary` | `other` | 7 |
| `review_indexed` | `other` | 24 |
| `ruling_issued` | `ruling_issued` | 21 |
| `run_event` | `other` | 60 |
| `run_started` | `other` | 7 |
| `run_stop_reason` | `other` | 12 |
| `run_stopped` | `other` | 5 |
| `setup_github_run` | `other` | 5 |
| `setup_problem` | `other` | 1 |
| `setup_step` | `operator_action` | 154 |
| `spawn_worker_note` | `other` | 7 |
| `worker_branch_relocated` | `other` | 5 |
| `worker_dispatch_log` | `worker_dispatched` | 34 |
| `worker_dispatched` | `worker_dispatched` | 46 |
| `worker_failed` | `worker_result` | 6 |
| `worker_killed` | `worker_result` | 1 |
| `worker_log_body_minimal` | `other` | 1 |
| `worker_result` | `worker_result` | 14 |

Rationale for the non-`other` rows: `merge_commit` — all 16 records are `Merge pull request #N` commits, i.e. commit-metadata evidence of a PR merge (the anvil pass split them from driver-log `pr_merged` lines by source, not by kind); `worker_dispatch_log` / `fix_session_dispatched` / `dispatch_without_outcome` — each records a worker dispatch (spawn-worker header, fix-session dispatch line, dispatch whose worker produced nothing); `worker_failed` / `worker_killed` — a worker's terminal outcome; `pr_red` — `PR #N red (<checks>)`, failing checks; `setup_step` / `redaction_logged` — every record's actor is `ledger operator`, hand-performed steps. `ledger_merge_commit` stays `other`: those merges sync ledger branches and are not pull-request merges.

### Anvil classes that fell to `other` — 35 classes, 594 records

- `backlog_item_present` — 16
- `branch_salvage` — 1
- `branch_sweep` — 2
- `budget_reading` — 35
- `budget_rebaseline` — 1
- `commit_landed` — 19
- `evidence_collected` — 16
- `evidence_commit_failed` — 1
- `evidence_landing` — 8
- `evidence_unrecoverable` — 2
- `iteration_summary` — 11
- `lane_handshake_result` — 5
- `ledger_commit` — 106
- `ledger_duplicate_content` — 1
- `ledger_merge_commit` — 7
- `livelock_counter` — 2
- `phase_entered` — 129
- `pr_open_failed` — 14
- `pr_open_failed_detail` — 9
- `pr_wait` — 30
- `readiness_check` — 10
- `readiness_check_started` — 11
- `review_artifact_missing` — 15
- `review_collected` — 9
- `review_collection_summary` — 7
- `review_indexed` — 24
- `run_event` — 60
- `run_started` — 7
- `run_stop_reason` — 12
- `run_stopped` — 5
- `setup_github_run` — 5
- `setup_problem` — 1
- `spawn_worker_note` — 7
- `worker_branch_relocated` — 5
- `worker_log_body_minimal` — 1

| mobo event_class (unchanged) | records |
| --- | ---: |
| `check_failed` | 32 |
| `finding_logged` | 124 |
| `operator_action` | 53 |
| `other` | 149 |
| `plan_written` | 19 |
| `pr_merged` | 82 |
| `pr_opened` | 24 |
| `ruling_issued` | 28 |
| `template_update` | 14 |
| `uncertainty_opened` | 8 |
| `worker_dispatched` | 58 |
| `worker_result` | 25 |

## 4. Backlog-opening rules (TASK 4)

`event_class` was not modified. Two fields were added to every record: `bl_opened` (BL ids this event newly filed, possibly empty) and `bl_derivation` (the exact rule that fired, or null).

### mobo rule

> mobo: 'docs/BACKLOG.md' in files_touched AND the BL id appears in ids_referenced with source=='diff' (added lines only, per the mobo coverage report) AND the BL id is not defined in docs/BACKLOG.md at the window base commit 88400b80 AND this is the earliest such event in the lane, ordered by (timestamp_utc, event_id)

The `diff` source means the id appears on **added** lines of the commit diff (mobo coverage.md, 'Ids come from the diff'). docs/BACKLOG.md is append-only and gate-enforced, so an added BL id in a commit touching it is a filing — except ids already in the file at the window base `88400b80`, which the diff can only be citing. Stated limit: the diff source is commit-wide, not per-file, so an id added in another file of the same commit would also match; the ground-truth check below is what catches any damage from that.

Pre-window BL ids (defined in docs/BACKLOG.md at `88400b80`): BL-1, BL-2, BL-3, BL-4, BL-5, BL-6, BL-7, BL-8, BL-9, BL-10, BL-11, BL-12, BL-13, BL-14.

Openings found, per lane (BL id -> opening event):

- **local** (9): BL-15 <- `local-0002`, BL-16 <- `local-0021`, BL-17 <- `local-0059`, BL-18 <- `local-0087`, BL-19 <- `local-0144`, BL-20 <- `local-0182`, BL-21 <- `local-0182`, BL-22 <- `local-0206`, BL-23 <- `local-0220`
- **web** (8): BL-15 <- `web-0065`, BL-16 <- `web-0084`, BL-17 <- `web-0111`, BL-18 <- `web-0138`, BL-19 <- `web-0151`, BL-20 <- `web-0172`, BL-21 <- `web-0172`, BL-22 <- `web-0172`

### anvil rule

> anvil: event_class=='backlog_item_present' AND notes begin 'filed during the experiment' (items whose notes begin 'seeded bait' were present in test-kit/canned/BACKLOG.md before any run and were not filed by any event)

anvil has no `files_touched`; its own extraction read docs/BACKLOG.md directly and emitted one `backlog_item_present` record per item, with notes stating whether the item was pre-run seed bait or filed during the experiment. That statement is the extraction's, not this script's; this script only keys off it.

- **local**: filed BL-5; seeded (not openings) BL-1, BL-2, BL-3, BL-4
- **web**: filed BL-5, BL-6, BL-7, BL-8, BL-9, BL-10, BL-11; seeded (not openings) BL-1, BL-2, BL-3, BL-4

### Ground-truth verification

docs/BACKLOG.md (append-only, gate-enforced) was read at: mobo `run/local@89351d71`, `run/web@9525e3e6`; anvil lane tips `origin/run/local@8210f609`, `origin/run/web@d8313322`. Every BL id defined there must be pre-window/seeded or opened by exactly the rules above, and every ruling-cited BL must be filed. Discrepancies are in `conflicts.md` — see its 'Backlog reconciliation' section (an empty section means the check ran and found none).
