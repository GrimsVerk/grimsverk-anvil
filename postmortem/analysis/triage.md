# Triage of the 7 BLOCKED hypotheses against the two completed collections

Re-triage of `postmortem/hypotheses/consolidated-plan.md` §4, entries tagged
`BLOCKED`: H005, H011, H018, H023, H030, H031, H039. The plan was written
before the GitHub API pass (`postmortem/api/`) and the mobo run-artifact import
(`postmortem/imported/`) landed. This document decides, per hypothesis, whether
the *named* blocker is now cleared, and by which file.

No queries were run. No verdicts are issued. Nothing is unblocked on the
grounds that it could be approximated.

---

## Data inventory

### `postmortem/api/gate-report.md` — read first, as instructed

The probe did **not** find aged-out check runs. `README.md` records that check
runs for `find_best_mobo` #101 and `grimsverk-anvil` #42 were fetched first
specifically to confirm retention, and `gate-report.md` line 46 records
**"404s: none. All 91 requested PRs resolved (`not-found.jsonl` is empty)."**
`not-found.jsonl` is 0 bytes on disk. `pr_checks.jsonl` is therefore **not
thin** — the triage below proceeds on a complete fetch.

### `postmortem/api/pr_checks.jsonl` — what it actually covers

- **91 records**, one per PR: `find_best_mobo` 48 (#67, #85, #98–#142, #144),
  `grimsverk-anvil` 43 (#1–#25, #35, #37, #42–#57).
- **Gap in the anvil range: #26–#34, #36, #38–#41 are absent.** This is not a
  fetch failure — the pass's scope rule was "fetch only numbers appearing in
  the pass-one events files", and those numbers do not appear there
  (`gate-report.md` l.83–87 records the same gap, and flags that F33's own
  PR #30 is among the missing).
- **1994 check runs total. Null rate on `started_at`: 0/1994. On
  `completed_at`: 0/1994. On `conclusion`: 0/1994.** Every check-run timestamp
  in the file is populated. 0 PRs have an empty `check_runs` array.
- Check names: `template-sync`, `secrets`, `acceptance-criteria`, `plan`,
  `checks`, `test-the-tests` (183 each); `arm-auto-merge`,
  `delete-merged-branch`, `update-open-prs`, `sweep-merged-branches` (180
  each); **`review` 91** (exactly one per PR); **`open-pr` 85**.
  Conclusions: 1113 success, 844 skipped, 37 failure.
- 78 of the 91 carry a `merged_at`; 13 do not (mobo #85, #133; anvil #1–#10,
  #22).
- The `open-pr` check run matters for the open→merge joins: it is a real
  collected workflow timestamp fired at PR open, present on **40/43 anvil** and
  **44/48 mobo** PRs.

### `postmortem/imported/` — what it actually contains

128 files, **all of them `find_best_mobo`**. `grep -rl grimsverk-anvil` over
the tree returns **0 files**; `grep -rl find_best_mobo` returns 33, and the
worker logs carry worktree paths of the form
`/home/loke/code/GrimsVerk/find_best_mobo/.worktrees/steward-od-9`.

- 7 `run.md` driver reports (6 run dirs + `manual-20260819/driver-state/run.md`),
  carrying per-iteration phase lines including `phase WAIT` /
  `waiting on PR #NNN` / `PR #NNN merged`.
- **34 worker logs** (17 under `20260820T*/workers/`, 17 under
  `manual-20260819/worker-logs/`). These contain the spawn header, the
  worktree/branch line, a UTC stamp, and **the worker's final response
  summary** — e.g. `20260820T112543Z/workers/steward-od-9.log`. They contain
  **no worker prompt**: a grep for `you are a/the oracle|steward|worker`,
  `system prompt`, `<prompt>` and role-header markers across all 34 logs
  returns 0 files.
- **16 complete review artifact sets** (`meta.txt`, `payload.txt`, `reply.txt`,
  `verdict.txt` — 16 of each) plus **6 `MISSING.md`** placeholders. The
  `payload.txt` files are the **review gate's** prompt (they open "You are an
  independent, read-only reviewer acting as a REQUIRED status check…"), and
  `reply.txt` is the reviewer's response.
- `manual-20260819/{driver-logs,driver-state,handoff}`, `setup/` (2 GitHub
  setup logs).
- **No `DESIGN.oracle.md` file anywhere in the tree** (`find . -name 'DESIGN*'`
  returns nothing); the string appears only as a mention inside logs and
  reviewer replies.

---

## H005 — `RUNNABLE`

**Deciding file:** `postmortem/api/pr_checks.jsonl` (with
`postmortem/reconciled/events_unified.jsonl` supplying the round scope).

Q04's stated blocker was "check-run timing is not yet collected and the events
file carries no per-check completion field". That collection has landed.
`events_unified.jsonl` scopes anvil web round 3.2 to **53 events spanning
2026-08-20T08:05:36Z–10:24:29Z**, referencing **11 distinct PRs (#7, #11, #13,
#14, #16, #17, #18, #20, #23, #24, #25)** — and **all 11 are in
`pr_checks.jsonl`**, each with **exactly one non-skipped `review` run carrying
both `started_at` and `completed_at`**, and each with an `open-pr` check run
giving a collected PR-open anchor (e.g. #23 open-pr 09:35:00Z, review
09:35:12Z→09:36:19Z, merged 09:35:21Z). The ORCHESTRATE event at
2026-08-20T10:24:29Z is itself a round-3.2 anvil web record, and round 4 PRs
(#43, #46, #48, #49, #50–#57) are in the same file for the protected-window
median. Both arms of the CONFIRMS IF are reachable from collected timestamps,
not from proxies.

---

## H011 — `STILL BLOCKED`

**Deciding files:** `postmortem/imported/docs/runs/*/workers/*.log` and
`postmortem/imported/docs/runs/*/reviews/*/payload.txt` — inspected, and they
do **not** change the status.

The plan is explicit that this blocker "is not a collection that has merely
been deferred", and nothing collected since supplies what it names. First,
scope: H011 asks about **the ANVIL lanes**, and `postmortem/imported/` is 100%
`find_best_mobo` — 0 of 128 files mention `grimsverk-anvil`. Second, content:
the 34 imported worker logs carry only the worker's **final response summary**
(no prompt text; 0/34 match any prompt-header grep), so prompts joined to
`worker_id` still do not exist for any repo. Third, the only prompt text in the
import is the 16 `payload.txt` files, which are the **review gate's** prompt to
a reviewer, not a steward worker's prompt. Fourth, the round-scoped
`DESIGN.oracle.md` the falsifier requires is absent from the import entirely
(`find -name 'DESIGN*'` → 0 files).

---

## H018 — `RUNNABLE` (with the >600 s population empty in the events file)

**Deciding file:** `postmortem/api/pr_checks.jsonl`.

The plan's stated blocker was verbatim *"the events file has no per-check
completion field"*. That is now false as a join: **all 19 distinct
`pr_number`s appearing on mobo-local WAIT events (#101, #102, #103, #109, #111,
#114, #116, #121–#126, #128, #129, #131, #132, #133, #135) are present in
`pr_checks.jsonl`, with 0 null `started_at`/`completed_at` across their check
runs.** The gap side is supplied by `events_unified.jsonl`: 101 mobo-local WAIT
events, 83 with `gap_seconds`, 49 with `pr_number`, 32 with both. One material
caveat for the orchestrator, stated as data and not as a verdict: **the largest
mobo-local `gap_seconds` in the file is 554 s, so the `> 600 s` class the
CONFIRMS IF and FALSIFIES IF both range over currently has zero rows**; the
author's one named instance (the 2026-08-19 stall, on mobo #85) sits in
`postmortem/imported/docs/runs/manual-20260819/` and is not a mobo-local-lane
record in `events_unified.jsonl`.

---

## H023 — `PARTIALLY RUNNABLE`

**Deciding file:** `postmortem/api/pr_checks.jsonl` — it supplies 3 of the 7
PRs the claim names and cannot supply the other 4.

H023's CLAIM names seven specific merges, **PRs #23–#28 and #30**. Of those,
**#23, #24 and #25 are in `pr_checks.jsonl`** with full review start/end and
`merged_at` (#23 +9 s, #24 +5 s, #25 +3 s after review start; 58–80 s before
review completion). **#26, #27, #28 and #30 are in neither file** — they are
absent from `pr_checks.jsonl` and absent from `events_unified.jsonl`, whose
anvil `pr_number` set jumps #25 → #35. The "earliest premature merge" and the
per-PR avoided wait for the three available PRs are computable; the **summed
avoided wait over all seven, which is the quantity the ~25-minute margin is
tested against, is not**, and completing it from the 11 round-3.2 PRs that are
covered would be substituting a different PR set for the one the claim names.

---

## H030 — `STILL BLOCKED`

**Deciding file:** none — no release-timestamp fixture landed anywhere.

The 19-row release-timestamp table for **v0.4.31–v0.4.49** does not exist in
this repository. Where I looked: a recursive `grep -rnoE "v0\.4\.(3[0-9]|4[0-9])"`
over `postmortem/`, `test-kit/`, `events.jsonl`, `coverage.md`, `id-map.md`,
`POSTMORTEM.md` and `extract/`; a `find -iname "*release*"` over the whole repo
(**0 files**); and a grep for `release[-_ ]?(timestamp|table|fixture|cadence)`
and `releases.(json|csv|tsv)` — whose **only** hit in the entire tree is
`postmortem/hypotheses/consolidated-plan.md` itself, i.e. the request for the
fixture, not the fixture. The version strings do occur (997 mentions, in
`glossed/id-glosses.json`, `glossed/shards/*.jsonl`,
`scout/SCOUTREPORT_find_best_mobo.md`, `test-kit/README.md`, `events.jsonl`),
but only as prose narrating which escapes shipped in which version — **no
release timestamp is attached to any of them**, and only 15 of the 19 required
versions appear at all (v0.4.40, v0.4.46, v0.4.47, v0.4.48 appear nowhere).
Neither `postmortem/api/` nor `postmortem/imported/` touches this.

---

## H031 — `PARTIALLY RUNNABLE`

**Deciding file:** `postmortem/api/pr_checks.jsonl`.

The blocker the author named — *"there is currently no ground truth to drift
against"* — is cleared: `pr_checks.jsonl` supplies external check-run anchors
with a 0/1994 null rate, and **every web-lane event carrying a `pr_number` in
both repos resolves to an anchored PR: anvil web 61/61 pr-bearing events across
26 distinct PRs, mobo web 80/80 across 21 distinct PRs — 0 missing on either
side.** It is partial for exactly the reason the plan pre-declared: only
pr-bearing events get an anchor, and **pr-bearing events are 61 of 401 anvil
web events (15%) and 80 of 177 mobo web events (45%)**. So the drift arm of the
CONFIRMS IF is fully runnable; the phase-share-recomputation arm moves 85% of
anvil web's records only as a residual. Two further facts for the orchestrator:
8 of the 61 anchored anvil web events have a null `timestamp_utc` (nothing to
drift), and all 401 anvil web events are `reconstructed` (293) or `derived`
(108) tier.

---

## H039 — `PARTIALLY RUNNABLE`

**Deciding file:** `postmortem/glossed/id-glosses.json` (with
`postmortem/reconciled/events_unified.jsonl` supplying the ruling events).
**Neither `postmortem/api/` nor `postmortem/imported/` changed this
hypothesis's status** — the two new collections are irrelevant to it, so the
change here is a re-reading of a resource that already existed, which the
orchestrator may wish to weigh differently.

Reported precisely, as instructed. `id-glosses.json` holds **37 anvil OD keys
of the form `anvil:<lane>:<round>:OD-n`, of which 29 are `resolved: true` with
a subject gloss and 8 are not.** Distribution: `web:3` OD-1..3, `web:3.1`
OD-1..3, `web:3.6` OD-1,4,5,6,7,8, `web:final` OD-1..10, `local:3.6` OD-1,3,
`local:final` OD-1..5, and **`web:3.2` OD-1..8, all 8 unresolved with gloss
"unresolved (round not preserved)" and `source: null`** — i.e. the single
largest anvil round contributes no subject data. The resolved entries are **not
inference over ledger prose**: their `source` field names round-scoped
artifacts — `web:3` and `web:3.1` cite salvaged per-round files
(`chore/test-report-web:test-kit/reports/salvage/oracle-20260820013147/DESIGN.oracle.md`
and `…/oracle-20260820022922/DESIGN.oracle.md`, with line numbers), and the
remaining 23 cite `docs/DESIGN.oracle.md` at the lane tips `d8313322` (web) and
`8210f609` (local). The primary route also has rows: `events_unified.jsonl`
carries **21 anvil ruling events, 21/21 with both `ids_referenced` and
`ruling_kind`** (17 `decision`, 4 `halt`), grouped as web:3 = 3, web:3.1 = 3,
web:final = 10, local:final = 5. Two limits that keep this short of RUNNABLE:
round 3.2 has no resolvable ruling subjects at all, and the `3.6` and `final`
buckets are both sourced from the same lane-tip snapshot per lane, so
"distinct across rounds" would in part be comparing one end-state file against
itself rather than two independently captured rounds.

---

## Summary

| id | status | deciding file |
| --- | --- | --- |
| H005 | RUNNABLE | `postmortem/api/pr_checks.jsonl` |
| H011 | STILL BLOCKED | `postmortem/imported/` (all mobo; no prompts) |
| H018 | RUNNABLE | `postmortem/api/pr_checks.jsonl` |
| H023 | PARTIALLY RUNNABLE | `postmortem/api/pr_checks.jsonl` (#26–#28, #30 absent) |
| H030 | STILL BLOCKED | no file — fixture absent repo-wide |
| H031 | PARTIALLY RUNNABLE | `postmortem/api/pr_checks.jsonl` |
| H039 | PARTIALLY RUNNABLE | `postmortem/glossed/id-glosses.json` |
