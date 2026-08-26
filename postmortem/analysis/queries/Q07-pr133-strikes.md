# Q07 — Fix/repair dispatch count on PR #133 up to the exit-3 record

**Query id:** Q07
**Serves hypothesis:** H004 (AGENT-ROUND2 H4, `SOLO` `SHARP`)
**Harness:** `harness.py` `HARNESS_VERSION = 1.0.1-frozen-20260826`
**Script:** `postmortem/analysis/queries/q07.py` (run from that directory)

Numbers and provenance only. No verdict is offered here on H004's
confirm/falsify conditions.

---

## Headline numbers

| quantity | value |
| --- | ---: |
| records with `pr_number` == 133 (all `repo` == `mobo`) | 19 |
| mobo records with `worker_role` non-null | **0 of 616** |
| mobo records with `worker_id` non-null | **0 of 616** |
| mobo records with `exit_code` non-null | **0 of 616** |
| distinct fix/repair worker **dispatch** records attributed to PR #133, up to T1 | **4** |
| distinct fix/repair worker **dispatch** records attributed to PR #133, up to T2 | **4** |
| distinct fix-session **report** records carrying `pr_number` == 133 | **4** |
| distinct fix/repair dispatches anywhere else in the mobo corpus | 0 |

**Terminator.** No mobo record carries `exit_code` == 3 in the field. The
exit-3 stop exists only as text, in two records, and both cutoffs were run:

- **T1** `local-0285` @ `2026-08-20T13:49:30Z`, lane `local`, tier `recorded`,
  `pr_number` = null, notes: *"run stop, exit code 3: the same checks failed
  three times on docs/r26-fifteen-percent (plan review )"*.
- **T2** `ledger-local-0069` @ `2026-08-20T15:26:51Z`, lane `ledger-local`,
  tier `reconstructed`, `pr_number` = **133**, notes: *"v0.4.42 run
  20260820T112543Z: 26 iterations, exit code 3, three-strikes on PR #133"*.

T1→T2 is the +5841 s row of `preflight-calibration.md` §Tier drift
(`local-0285` → `ledger-local-0069`, run `20260820T112543Z`) — the same run
stop seen from machine log and ledger. The count is 4 under both cutoffs.

**The four dispatches** (`event_subclass` == `worker_dispatched`, notes
"fix session dispatched; no worker log lands for a fix session"), all lane
`local`, tier `recorded`, `phase` = `WAIT`, `files_touched` = `[]`,
`worker_id` = null, `worker_role` = null, **`pr_number` = null**:

| # | event_id | timestamp_utc | iteration | prev non-null pr | next non-null pr |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | `local-0256` | 2026-08-20T13:19:47Z | 22 | 133 | 133 |
| 2 | `local-0263` | 2026-08-20T13:26:35Z | 23 | 133 | 133 |
| 3 | `local-0271` | 2026-08-20T13:35:00Z | 24 | 133 | 133 |
| 4 | `local-0278` | 2026-08-20T13:44:17Z | 25 | 133 | 133 |

Their four paired result records **do** carry `pr_number` = 133 and are
self-numbered by the extractor: `local-0257` "fix-session report **#1**",
`local-0264` "**#2**", `local-0272` "**#3**", `local-0279` "**#4**".

## Reset-trigger inspection (required non-scoring output)

The `files_touched` axis is empty for the whole window: every one of the 14
lane-`local` PR #133 records carries `files_touched` = `[]` (extractor note:
*"this event is a log line or a ledger row, not a commit, so it touches no
path"*). The only PR #133 records with any `files_touched` are the 5
reconstructed ledger/web/runner rows, and each touches exactly one operator
markdown file (`docs/runs/operator/local.md`, `web.md`,
`runner-2026-08-20.md`). `phase` is `WAIT` on all 14 lane-`local` records and
null on `local-0285` itself.

The axis that does vary is the **failing-check name recorded on each
`check_failed` record**, in order:

| iteration | event_id | timestamp_utc | failing check names as logged |
| ---: | --- | --- | --- |
| 22 | `local-0255` | 2026-08-20T13:19:47Z | `"plan"` |
| 23 | `local-0262` | 2026-08-20T13:26:35Z | `"plan review"` |
| 24 | `local-0270` | 2026-08-20T13:35:00Z | `"plan review"` |
| 25 | `local-0277` | 2026-08-20T13:44:17Z | `"plan review"` |
| 26 | `local-0284` | 2026-08-20T13:49:30Z | *(no name logged; note reads "three-strikes stop; PR number joined from the branch named on the same line")* |

The iteration-22 name differs from the four that follow it. The stop line
`local-0285` names `(plan review )` as "the same checks [that] failed three
times". The iteration-26 `check_failed` record carries no check-name string of
its own. These are the field values as recorded; no causal reading is offered.

The interleaved loop shape repeats identically per iteration:
`budget gauge reading` → `loop iteration marker` → `WAIT opened on head branch
docs/r26-fifteen-percent` (pr=133) → `check_failed` (pr=133) → `worker_dispatched`
fix session (pr=null) → `worker_result` fix-session report (pr=133) →
`fast-forward pull failed; run continued on the local tree`. Two extra records
appear once each: `operator_action` "driver detected an owner edit to the
design layer" at 13:34:57Z (iteration 23), and `pr_merged` for PR **135** at
13:19:11Z immediately before the window opens.

**Supplementary (not in Q07's Reads list).** `pr_checks.jsonl` (mobo, 133):
`merged_at` = null, `review_run_count` = 1, head_sha `87d12a61…`. Its check-run
names are `plan` (failure) and `review` (failure) as separate runs — the
machine log's logged string `"plan review"` is not a check name in the API
record. All of its check runs started at 13:51:21Z–13:51:30Z or 15:22:31Z—
i.e. **after** the 13:49:30Z run stop. Stated, not resolved.

---

## Query code

```python
#!/usr/bin/env python3
"""Q07 — fix/repair dispatch count on mobo PR #133 up to the exit-3 record (serves H004).

Numbers + provenance only. No verdicts.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import harness  # noqa: E402

print(f"HARNESS_VERSION = {harness.HARNESS_VERSION}")
print(f"EVENTS_PATH     = {harness.EVENTS_PATH}")
print(f"CHECKS_PATH     = {harness.CHECKS_PATH}")
print()

rows = harness.load()
harness.provenance(rows, rows, "harness.load() — no filter, all events_unified.jsonl records")

# ---------------------------------------------------------------- field census
# Q07's "Reads" line names worker_id / worker_role / exit_code. Census them on
# mobo BEFORE filtering, because null fields change how the count is defined.
mobo = [r for r in rows if r["repo"] == "mobo"]
harness.provenance(rows, mobo, "repo == 'mobo' (the lane carrying PR #133)")

print("== field census on the 616 mobo records (Q07 'Reads' fields) ==")
for f in ("worker_id", "worker_role", "exit_code", "files_touched", "phase",
          "pr_number", "timestamp_utc"):
    nonnull = sum(1 for r in mobo if r.get(f) not in (None, [], ""))
    print(f"  {f:<14} non-null/non-empty on {nonnull:>3} of {len(mobo)} mobo records")
print()

exit3_field = [r for r in rows if r.get("exit_code") == 3]
print("== records with exit_code == 3 anywhere in the corpus ==")
for r in exit3_field:
    print(f"  {r['repo']}/{r['lane']} {r['event_id']} ts={r['timestamp_utc']} "
          f"subclass={r.get('event_subclass')} pr={r.get('pr_number')}")
print(f"  -> mobo records with exit_code == 3: "
      f"{sum(1 for r in exit3_field if r['repo'] == 'mobo')}")
print()

# The mobo exit-3 terminator exists only as TEXT. Locate it, don't assume it.
EXIT3_TEXT = re.compile(r"exit code 3", re.I)
exit3_text = [r for r in mobo if EXIT3_TEXT.search(r.get("notes") or "")]
harness.provenance(mobo, exit3_text,
                   "mobo records whose notes match /exit code 3/i (exit_code field is null on all 616)")
print("== mobo records declaring exit code 3 in text ==")
for r in exit3_text:
    print(f"  {r['event_id']:<18} lane={r['lane']:<12} ts={r['timestamp_utc']} "
          f"pr={r.get('pr_number')}")
    print(f"    notes: {(r.get('notes') or '').split(' | ')[0]}")
print()

# Two cutoffs, both reported: T1 = the machine-log run-stop line, T2 = the
# ledger row that names PR #133 and exit code 3.
T1 = harness.to_utc("2026-08-20T13:49:30Z")   # local-0285
T2 = harness.to_utc("2026-08-20T15:26:51Z")   # ledger-local-0069

# ------------------------------------------------------- PR #133 event stream
p133 = [r for r in rows if r.get("pr_number") == 133]
harness.provenance(rows, p133, "pr_number == 133 (repo=='mobo' on all of them; verified below)")
assert {r["repo"] for r in p133} == {"mobo"}

p133_sorted = sorted(p133, key=lambda r: (harness.ts(r), r["event_id"]))
harness.provenance(p133, p133_sorted, "sort by timestamp_utc then event_id — 0 records dropped (no null timestamps)")

print(f"== PR #133 event stream, {len(p133_sorted)} records, ordered by timestamp_utc ==")
print(f"{'#':>2} {'event_id':<20} {'ts':<21} {'lane':<13} {'tier':<14} "
      f"{'subclass':<19} {'phase':<12} {'it':>3}  files_touched")
for i, r in enumerate(p133_sorted, 1):
    ft = r.get("files_touched") or []
    ftxt = "[]" if not ft else (ft[0] if len(ft) == 1 else f"[{len(ft)} paths]")
    print(f"{i:>2} {r['event_id']:<20} {r['timestamp_utc']:<21} {r['lane']:<13} "
          f"{r['evidence_tier']:<14} {str(r.get('event_subclass')):<19} "
          f"{str(r.get('phase')):<12} {str(r.get('iteration')):>3}  {ftxt}")
print()

# ---------------------------------- fix/repair dispatch classifier + PR attach
# worker_role is null on ALL 616 mobo rows, so the plan's literal
# "distinct worker_id with a fix/repair worker_role" is not computable as
# written. Substitute: event_subclass == 'worker_dispatched' AND the extractor's
# own note marks it a fix session. worker_id is null too, so "distinct" is
# taken over event_id (one dispatch record = one dispatch).
FIX = re.compile(r"fix[- ]session|fix session dispatched", re.I)
dispatched = [r for r in mobo if r.get("event_subclass") == "worker_dispatched"]
harness.provenance(mobo, dispatched, "event_subclass == 'worker_dispatched' (mobo)")
fix_disp = [r for r in dispatched if FIX.search(r.get("notes") or "")]
harness.provenance(dispatched, fix_disp,
                   "notes match /fix[- ]session/i — substitute for worker_role, null on all mobo rows")

# These dispatch records carry pr_number == None. Attach a PR by nearest
# neighbour in the same lane's timestamp order (stated, not silent).
lane_local = sorted([r for r in mobo if r["lane"] == "local" and harness.ts(r)],
                    key=lambda r: (harness.ts(r), r["event_id"]))
harness.provenance(mobo, lane_local, "lane == 'local' and timestamp_utc parseable (the run lane of PR #133)")
pos = {r["event_id"]: i for i, r in enumerate(lane_local)}


def neighbour_pr(rec):
    i = pos[rec["event_id"]]
    prev = next((lane_local[j].get("pr_number") for j in range(i - 1, -1, -1)
                 if lane_local[j].get("pr_number") is not None), None)
    nxt = next((lane_local[j].get("pr_number") for j in range(i + 1, len(lane_local))
                if lane_local[j].get("pr_number") is not None), None)
    return prev, nxt


print("== fix/repair worker dispatches in the whole mobo corpus ==")
print(f"{'#':>2} {'event_id':<14} {'ts':<21} {'lane':<7} {'pr_number':<10} "
      f"{'prev_pr':>7} {'next_pr':>7} {'phase':<6} {'it':>3} {'worker_id':<10} worker_role")
for i, r in enumerate(fix_disp, 1):
    prev, nxt = neighbour_pr(r)
    print(f"{i:>2} {r['event_id']:<14} {r['timestamp_utc']:<21} {r['lane']:<7} "
          f"{str(r.get('pr_number')):<10} {str(prev):>7} {str(nxt):>7} "
          f"{str(r.get('phase')):<6} {str(r.get('iteration')):>3} "
          f"{str(r.get('worker_id')):<10} {r.get('worker_role')}")
print()

attrib133 = [r for r in fix_disp if 133 in neighbour_pr(r)]
harness.provenance(fix_disp, attrib133,
                   "fix dispatches attributed to PR #133 by nearest non-null pr_number neighbour in lane order")

for label, cutoff in (("T1 machine-log run-stop 13:49:30Z (local-0285)", T1),
                      ("T2 ledger RUN STOPPED 15:26:51Z (ledger-local-0069)", T2)):
    upto = [r for r in attrib133 if harness.ts(r) <= cutoff]
    harness.provenance(attrib133, upto, f"timestamp_utc <= {cutoff.isoformat()} ({label})")
    print(f"COUNT of distinct fix/repair dispatches on PR #133 up to {label}: "
          f"{len({r['event_id'] for r in upto})}")
print()

# Cross-check: the fix-session REPORT records do carry pr_number == 133.
reports = [r for r in p133_sorted
           if r.get("event_subclass") == "worker_result" and FIX.search(r.get("notes") or "")]
harness.provenance(p133_sorted, reports,
                   "PR #133 records with event_subclass=='worker_result' and /fix[- ]session/i notes")
print("== cross-check: fix-session REPORT records carrying pr_number == 133 ==")
for r in reports:
    print(f"  {r['event_id']:<14} {r['timestamp_utc']}  {(r.get('notes') or '').split(',')[0]}")
print(f"  -> distinct fix-session reports on PR #133: {len({r['event_id'] for r in reports})}")
print()

# ---------------------------------------- required non-scoring: reset trigger
print("== reset-trigger inspection: interleaved PR #133 window, "
      "local lane 13:19:14Z .. 13:49:30Z ==")
w0, w1 = harness.to_utc("2026-08-20T13:19:00Z"), T1
window = [r for r in lane_local if w0 <= harness.ts(r) <= w1]
harness.provenance(lane_local, window, "local-lane window 13:19:00Z..13:49:30Z around the fix dispatches")
print(f"{'event_id':<14} {'ts':<21} {'subclass':<19} {'pr':<5} {'phase':<6} "
      f"{'it':>3} {'files_touched':<15} file_class | note head")
for r in window:
    ft = r.get("files_touched") or []
    ftxt = "[]" if not ft else f"[{len(ft)} paths]"
    head = (r.get("notes") or "").split(" | ")[0][:78]
    print(f"{r['event_id']:<14} {r['timestamp_utc']:<21} "
          f"{str(r.get('event_subclass')):<19} {str(r.get('pr_number')):<5} "
          f"{str(r.get('phase')):<6} {str(r.get('iteration')):>3} {ftxt:<15} "
          f"{str(r.get('file_class')):<10} | {head}")
print()

print("== failing-check names as logged, in order (check_failed records in the window) ==")
NAMES = re.compile(r'failing check names as logged: "([^"]*)"')
for r in window:
    if r.get("event_subclass") != "check_failed":
        continue
    m = NAMES.search(r.get("notes") or "")
    nm = m.group(1) if m else "(none — see note)"
    print(f"  it={str(r.get('iteration')):>3} {r['event_id']:<14} {r['timestamp_utc']}  "
          f"name={nm!r}  | {(r.get('notes') or '').split(' | ')[0][:60]}")
print()

print("== files_touched across the whole PR #133 stream ==")
for r in p133_sorted:
    ft = r.get("files_touched") or []
    if ft:
        print(f"  {r['event_id']:<20} {r['lane']:<13} {r.get('file_class')}: {ft}")
n_ft = sum(1 for r in p133_sorted if r.get("files_touched"))
print(f"  -> {n_ft} of {len(p133_sorted)} PR #133 records carry any files_touched; "
      f"{len(p133_sorted) - n_ft} carry [].")
print()

# ------------------------------------------------ supplementary: check-run API
checks = harness.checks_by_pr()
c = checks.get(("mobo", 133))
harness.provenance(len(checks), 1 if c else 0, "checks_by_pr() join on (repo='mobo', pr_number=133)")
print("== supplementary: pr_checks.jsonl (mobo, 133) ==")
print(f"  head_sha={c['head_sha']} merged_at={c['merged_at']} "
      f"review_run_count={c['review_run_count']} lanes={c['lanes']}")
seen = {}
for cr in c["check_runs"]:
    seen.setdefault((cr["name"], cr["conclusion"]), []).append(cr["started_at"])
for (name, concl), starts in sorted(seen.items()):
    print(f"  {name:<24} {concl:<9} n={len(starts)} first_started={min(starts)}")
print()

print("== PROVENANCE ==")
print(harness.dump_provenance())
```

---

## Raw output (verbatim)

```
HARNESS_VERSION = 1.0.1-frozen-20260826
EVENTS_PATH     = /home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/reconciled/events_unified.jsonl
CHECKS_PATH     = /home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/api/pr_checks.jsonl

== field census on the 616 mobo records (Q07 'Reads' fields) ==
  worker_id      non-null/non-empty on   0 of 616 mobo records
  worker_role    non-null/non-empty on   0 of 616 mobo records
  exit_code      non-null/non-empty on   0 of 616 mobo records
  files_touched  non-null/non-empty on 416 of 616 mobo records
  phase          non-null/non-empty on 307 of 616 mobo records
  pr_number      non-null/non-empty on 207 of 616 mobo records
  timestamp_utc  non-null/non-empty on 616 of 616 mobo records

== records with exit_code == 3 anywhere in the corpus ==
  anvil/local local:0483 ts=None subclass=worker_failed pr=None
  anvil/local local:0552 ts=2026-08-20T13:29:53Z subclass=worker_failed pr=None
  -> mobo records with exit_code == 3: 0

== mobo records declaring exit code 3 in text ==
  local-0285         lane=local        ts=2026-08-20T13:49:30Z pr=None
    notes: run stop, exit code 3: the same checks failed three times on docs/r26-fifteen-percent (plan review )
  ledger-local-0069  lane=ledger-local ts=2026-08-20T15:26:51Z pr=133
    notes: hand-typed ledger table row: RUN STOPPED

== PR #133 event stream, 19 records, ordered by timestamp_utc ==
 # event_id             ts                    lane          tier           subclass            phase         it  files_touched
 1 web-0142             2026-08-20T13:13:00Z  web           reconstructed  worker_dispatched   ORACLE         5  docs/runs/operator/web.md
 2 local-0254           2026-08-20T13:19:14Z  local         recorded       other               WAIT          22  []
 3 local-0255           2026-08-20T13:19:47Z  local         recorded       check_failed        WAIT          22  []
 4 local-0257           2026-08-20T13:26:32Z  local         recorded       worker_result       WAIT         None  []
 5 local-0261           2026-08-20T13:26:34Z  local         recorded       other               WAIT          23  []
 6 local-0262           2026-08-20T13:26:35Z  local         recorded       check_failed        WAIT          23  []
 7 local-0264           2026-08-20T13:34:57Z  local         recorded       worker_result       WAIT         None  []
 8 local-0269           2026-08-20T13:34:59Z  local         recorded       other               WAIT          24  []
 9 local-0270           2026-08-20T13:35:00Z  local         recorded       check_failed        WAIT          24  []
10 local-0272           2026-08-20T13:44:14Z  local         recorded       worker_result       WAIT         None  []
11 local-0276           2026-08-20T13:44:16Z  local         recorded       other               WAIT          25  []
12 local-0277           2026-08-20T13:44:17Z  local         recorded       check_failed        WAIT          25  []
13 local-0279           2026-08-20T13:49:26Z  local         recorded       worker_result       WAIT         None  []
14 local-0283           2026-08-20T13:49:28Z  local         recorded       other               WAIT          26  []
15 local-0284           2026-08-20T13:49:30Z  local         recorded       check_failed        WAIT          26  []
16 ledger-local-0069    2026-08-20T15:26:51Z  ledger-local  reconstructed  operator_action     RUN STOPPED  None  docs/runs/operator/local.md
17 ledger-local-0073    2026-08-20T15:26:51Z  ledger-local  reconstructed  finding_logged      None         None  docs/runs/operator/local.md
18 ledger-local-0077    2026-08-20T16:32:20Z  ledger-local  reconstructed  finding_logged      None         None  docs/runs/operator/local.md
19 runner-0003          2026-08-20T16:47:02Z  runner        reconstructed  finding_logged      None         None  docs/runs/operator/runner-2026-08-20.md

== fix/repair worker dispatches in the whole mobo corpus ==
 # event_id       ts                    lane    pr_number  prev_pr next_pr phase   it worker_id  worker_role
 1 local-0256     2026-08-20T13:19:47Z  local   None           133     133 WAIT    22 None       None
 2 local-0263     2026-08-20T13:26:35Z  local   None           133     133 WAIT    23 None       None
 3 local-0271     2026-08-20T13:35:00Z  local   None           133     133 WAIT    24 None       None
 4 local-0278     2026-08-20T13:44:17Z  local   None           133     133 WAIT    25 None       None

COUNT of distinct fix/repair dispatches on PR #133 up to T1 machine-log run-stop 13:49:30Z (local-0285): 4
COUNT of distinct fix/repair dispatches on PR #133 up to T2 ledger RUN STOPPED 15:26:51Z (ledger-local-0069): 4

== cross-check: fix-session REPORT records carrying pr_number == 133 ==
  local-0257     2026-08-20T13:26:32Z  fix-session report #1 for this run
  local-0264     2026-08-20T13:34:57Z  fix-session report #2 for this run
  local-0272     2026-08-20T13:44:14Z  fix-session report #3 for this run
  local-0279     2026-08-20T13:49:26Z  fix-session report #4 for this run
  -> distinct fix-session reports on PR #133: 4

== reset-trigger inspection: interleaved PR #133 window, local lane 13:19:14Z .. 13:49:30Z ==
event_id       ts                    subclass            pr    phase   it files_touched   file_class | note head
local-0250     2026-08-20T13:19:11Z  pr_merged           135   WAIT    21 []              None       | merge performed by the pipeline App per the commit body; not read from git aut
local-0251     2026-08-20T13:19:12Z  other               None  WAIT    21 []              None       | fast-forward pull failed; run continued on the local tree
local-0252     2026-08-20T13:19:14Z  other               None  WAIT    21 []              None       | budget gauge reading
local-0253     2026-08-20T13:19:14Z  other               None  WAIT    22 []              None       | loop iteration marker
local-0254     2026-08-20T13:19:14Z  other               133   WAIT    22 []              None       | WAIT opened on head branch docs/r26-fifteen-percent
local-0255     2026-08-20T13:19:47Z  check_failed        133   WAIT    22 []              None       | failing check names as logged: "plan"; check conclusions not fetched (GitHub A
local-0256     2026-08-20T13:19:47Z  worker_dispatched   None  WAIT    22 []              None       | fix session dispatched; no worker log lands for a fix session
local-0257     2026-08-20T13:26:32Z  worker_result       133   WAIT   None []              None       | fix-session report #1 for this run, 44 lines of prose appended verbatim into t
local-0258     2026-08-20T13:26:32Z  other               None  WAIT    22 []              None       | fast-forward pull failed; run continued on the local tree
local-0259     2026-08-20T13:26:33Z  other               None  WAIT    22 []              None       | budget gauge reading
local-0260     2026-08-20T13:26:33Z  other               None  WAIT    23 []              None       | loop iteration marker
local-0261     2026-08-20T13:26:34Z  other               133   WAIT    23 []              None       | WAIT opened on head branch docs/r26-fifteen-percent
local-0262     2026-08-20T13:26:35Z  check_failed        133   WAIT    23 []              None       | failing check names as logged: "plan review"; check conclusions not fetched (G
local-0263     2026-08-20T13:26:35Z  worker_dispatched   None  WAIT    23 []              None       | fix session dispatched; no worker log lands for a fix session
local-0264     2026-08-20T13:34:57Z  worker_result       133   WAIT   None []              None       | fix-session report #2 for this run, 21 lines of prose appended verbatim into t
local-0265     2026-08-20T13:34:57Z  other               None  WAIT    23 []              None       | fast-forward pull failed; run continued on the local tree
local-0266     2026-08-20T13:34:57Z  operator_action     None  WAIT    23 []              None       | driver detected an owner edit to the design layer
local-0267     2026-08-20T13:34:58Z  other               None  WAIT    23 []              None       | budget gauge reading
local-0268     2026-08-20T13:34:59Z  other               None  WAIT    24 []              None       | loop iteration marker
local-0269     2026-08-20T13:34:59Z  other               133   WAIT    24 []              None       | WAIT opened on head branch docs/r26-fifteen-percent
local-0270     2026-08-20T13:35:00Z  check_failed        133   WAIT    24 []              None       | failing check names as logged: "plan review"; check conclusions not fetched (G
local-0271     2026-08-20T13:35:00Z  worker_dispatched   None  WAIT    24 []              None       | fix session dispatched; no worker log lands for a fix session
local-0272     2026-08-20T13:44:14Z  worker_result       133   WAIT   None []              None       | fix-session report #3 for this run, 43 lines of prose appended verbatim into t
local-0273     2026-08-20T13:44:14Z  other               None  WAIT    24 []              None       | fast-forward pull failed; run continued on the local tree
local-0274     2026-08-20T13:44:16Z  other               None  WAIT    24 []              None       | budget gauge reading
local-0275     2026-08-20T13:44:16Z  other               None  WAIT    25 []              None       | loop iteration marker
local-0276     2026-08-20T13:44:16Z  other               133   WAIT    25 []              None       | WAIT opened on head branch docs/r26-fifteen-percent
local-0277     2026-08-20T13:44:17Z  check_failed        133   WAIT    25 []              None       | failing check names as logged: "plan review"; check conclusions not fetched (G
local-0278     2026-08-20T13:44:17Z  worker_dispatched   None  WAIT    25 []              None       | fix session dispatched; no worker log lands for a fix session
local-0279     2026-08-20T13:49:26Z  worker_result       133   WAIT   None []              None       | fix-session report #4 for this run, 42 lines of prose appended verbatim into t
local-0280     2026-08-20T13:49:26Z  other               None  WAIT    25 []              None       | fast-forward pull failed; run continued on the local tree
local-0281     2026-08-20T13:49:28Z  other               None  WAIT    25 []              None       | budget gauge reading
local-0282     2026-08-20T13:49:28Z  other               None  WAIT    26 []              None       | loop iteration marker
local-0283     2026-08-20T13:49:28Z  other               133   WAIT    26 []              None       | WAIT opened on head branch docs/r26-fifteen-percent
local-0284     2026-08-20T13:49:30Z  check_failed        133   WAIT    26 []              None       | three-strikes stop; PR number joined from the branch named on the same line
local-0285     2026-08-20T13:49:30Z  other               None  None    26 []              None       | run stop, exit code 3: the same checks failed three times on docs/r26-fifteen-

== failing-check names as logged, in order (check_failed records in the window) ==
  it= 22 local-0255     2026-08-20T13:19:47Z  name='plan'  | failing check names as logged: "plan"; check conclusions not
  it= 23 local-0262     2026-08-20T13:26:35Z  name='plan review'  | failing check names as logged: "plan review"; check conclusi
  it= 24 local-0270     2026-08-20T13:35:00Z  name='plan review'  | failing check names as logged: "plan review"; check conclusi
  it= 25 local-0277     2026-08-20T13:44:17Z  name='plan review'  | failing check names as logged: "plan review"; check conclusi
  it= 26 local-0284     2026-08-20T13:49:30Z  name='(none — see note)'  | three-strikes stop; PR number joined from the branch named o

== files_touched across the whole PR #133 stream ==
  web-0142             web           documents: ['docs/runs/operator/web.md']
  ledger-local-0069    ledger-local  documents: ['docs/runs/operator/local.md']
  ledger-local-0073    ledger-local  documents: ['docs/runs/operator/local.md']
  ledger-local-0077    ledger-local  documents: ['docs/runs/operator/local.md']
  runner-0003          runner        documents: ['docs/runs/operator/runner-2026-08-20.md']
  -> 5 of 19 PR #133 records carry any files_touched; 14 carry [].

== supplementary: pr_checks.jsonl (mobo, 133) ==
  head_sha=87d12a61877c6ef97d3f2bfe2ac058aebf2a72b5 merged_at=None review_run_count=1 lanes=['ledger-local', 'local', 'runner', 'web']
  acceptance-criteria      skipped   n=1 first_started=2026-08-20T13:51:21Z
  acceptance-criteria      success   n=1 first_started=2026-08-20T13:51:28Z
  arm-auto-merge           skipped   n=1 first_started=2026-08-20T15:22:39Z
  arm-auto-merge           success   n=1 first_started=2026-08-20T13:51:28Z
  checks                   success   n=2 first_started=2026-08-20T13:51:23Z
  delete-merged-branch     skipped   n=2 first_started=2026-08-20T13:51:25Z
  open-pr                  success   n=1 first_started=2026-08-20T13:51:23Z
  plan                     failure   n=1 first_started=2026-08-20T13:51:28Z
  plan                     skipped   n=1 first_started=2026-08-20T13:51:21Z
  review                   failure   n=1 first_started=2026-08-20T13:51:30Z
  secrets                  success   n=2 first_started=2026-08-20T13:51:23Z
  sweep-merged-branches    skipped   n=2 first_started=2026-08-20T13:51:25Z
  template-sync            skipped   n=1 first_started=2026-08-20T13:51:21Z
  template-sync            success   n=1 first_started=2026-08-20T13:51:28Z
  test-the-tests           skipped   n=1 first_started=2026-08-20T13:51:28Z
  test-the-tests           success   n=1 first_started=2026-08-20T13:51:29Z
  update-open-prs          skipped   n=2 first_started=2026-08-20T13:51:25Z

== PROVENANCE ==
provenance: in=1650 out=1650 dropped=0 (harness.load() — no filter, all events_unified.jsonl records)
provenance: in=1650 out=616 dropped=1034 (repo == 'mobo' (the lane carrying PR #133))
provenance: in=616 out=2 dropped=614 (mobo records whose notes match /exit code 3/i (exit_code field is null on all 616))
provenance: in=1650 out=19 dropped=1631 (pr_number == 133 (repo=='mobo' on all of them; verified below))
provenance: in=19 out=19 dropped=0 (sort by timestamp_utc then event_id — 0 records dropped (no null timestamps))
provenance: in=616 out=58 dropped=558 (event_subclass == 'worker_dispatched' (mobo))
provenance: in=58 out=4 dropped=54 (notes match /fix[- ]session/i — substitute for worker_role, null on all mobo rows)
provenance: in=616 out=287 dropped=329 (lane == 'local' and timestamp_utc parseable (the run lane of PR #133))
provenance: in=4 out=4 dropped=0 (fix dispatches attributed to PR #133 by nearest non-null pr_number neighbour in lane order)
provenance: in=4 out=4 dropped=0 (timestamp_utc <= 2026-08-20T13:49:30+00:00 (T1 machine-log run-stop 13:49:30Z (local-0285)))
provenance: in=4 out=4 dropped=0 (timestamp_utc <= 2026-08-20T15:26:51+00:00 (T2 ledger RUN STOPPED 15:26:51Z (ledger-local-0069)))
provenance: in=19 out=4 dropped=15 (PR #133 records with event_subclass=='worker_result' and /fix[- ]session/i notes)
provenance: in=287 out=36 dropped=251 (local-lane window 13:19:00Z..13:49:30Z around the fix dispatches)
provenance: in=91 out=1 dropped=90 (checks_by_pr() join on (repo='mobo', pr_number=133))
```

---

## Provenance

```
provenance: in=1650 out=1650 dropped=0 (harness.load() — no filter, all events_unified.jsonl records)
provenance: in=1650 out=616 dropped=1034 (repo == 'mobo' (the lane carrying PR #133))
provenance: in=616 out=2 dropped=614 (mobo records whose notes match /exit code 3/i (exit_code field is null on all 616))
provenance: in=1650 out=19 dropped=1631 (pr_number == 133 (repo=='mobo' on all of them; verified below))
provenance: in=19 out=19 dropped=0 (sort by timestamp_utc then event_id — 0 records dropped (no null timestamps))
provenance: in=616 out=58 dropped=558 (event_subclass == 'worker_dispatched' (mobo))
provenance: in=58 out=4 dropped=54 (notes match /fix[- ]session/i — substitute for worker_role, null on all mobo rows)
provenance: in=616 out=287 dropped=329 (lane == 'local' and timestamp_utc parseable (the run lane of PR #133))
provenance: in=4 out=4 dropped=0 (fix dispatches attributed to PR #133 by nearest non-null pr_number neighbour in lane order)
provenance: in=4 out=4 dropped=0 (timestamp_utc <= 2026-08-20T13:49:30+00:00 (T1 machine-log run-stop 13:49:30Z (local-0285)))
provenance: in=4 out=4 dropped=0 (timestamp_utc <= 2026-08-20T15:26:51+00:00 (T2 ledger RUN STOPPED 15:26:51Z (ledger-local-0069)))
provenance: in=19 out=4 dropped=15 (PR #133 records with event_subclass=='worker_result' and /fix[- ]session/i notes)
provenance: in=287 out=36 dropped=251 (local-lane window 13:19:00Z..13:49:30Z around the fix dispatches)
provenance: in=91 out=1 dropped=90 (checks_by_pr() join on (repo='mobo', pr_number=133))
```

---

## Data-limit notes

The plan marks Q07 **"runnable in full"**. It is not, as literally written.
Three of its seven named `Reads` fields are wholly null on the mobo repo:

1. **`worker_role` is null on all 616 mobo records.** The plan's computation
   ("count distinct `worker_id` with a fix/repair `worker_role`") cannot be
   evaluated on the stated field. **Substitute used, stated not silent:**
   `event_subclass` == `worker_dispatched` AND `notes` matching
   `/fix[- ]session/i`. This is the extractor's own marking — the note text is
   byte-identical on all four ("fix session dispatched; no worker log lands for
   a fix session"). Provenance: 616 → 58 worker_dispatched → 4 fix.
2. **`worker_id` is null on all 616 mobo records.** "Distinct" is therefore
   taken over `event_id` (one dispatch log line = one dispatch). If two of the
   four log lines were in fact the same worker re-reporting, this corpus cannot
   show it; the extractor's own `#1..#4` numbering on the paired result records
   is the only independent count, and it agrees at 4.
3. **`exit_code` is null on all 616 mobo records** (the only 2 records with
   `exit_code` == 3 in the whole 1650 are anvil `local:0483`, `local:0552`,
   both `worker_failed`, unrelated to mobo PR #133). "Up to the record carrying
   `exit_code` == 3" was therefore resolved against the two text-declaring
   records T1/T2 above, and both cutoffs reported. Neither cutoff changes the
   count: all four dispatches fall 5:13–29:43 before T1.
4. **The dispatch records carry `pr_number` = null.** A naive `pr_number == 133`
   filter returns 0 fix dispatches — it keeps only the four *result* records.
   PR attribution was done by nearest non-null `pr_number` neighbour in
   lane-`local` timestamp order; for all four, both the preceding and the
   following non-null neighbour is 133 (the preceding record is the
   same-second `check_failed` on 133, the following is the fix-session report
   on 133). No dispatch was attributed by a one-sided match.
5. **`files_touched` is empty on the entire lane-`local` window** — 14 of the
   19 PR #133 records carry `[]`. The plan's "inspect the interleaved events'
   `files_touched`" therefore yields no discriminating signal inside the run;
   only the 5 reconstructed ledger/web/runner rows carry paths, and those are
   operator markdown files, not the PR's own diff.
6. **Mixed tiers within the 19.** 14 `recorded` (lane `local`, machine log),
   5 `reconstructed` (1 `web`, 3 `ledger-local`, 1 `runner`). All four fix
   dispatches and all four fix-session reports are `recorded` tier. The two
   exit-3 declarations straddle tiers: T1 `recorded`, T2 `reconstructed`.
7. **Timestamp precision.** The four fix-session *report* records have
   `timestamp_precision` = `range` — their `timestamp_utc` is an emitted upper
   bound (extractor: "after <prev check_failed ts>, at or before <this ts>").
   The four *dispatch* records are `timestamp_precision` = `second`. Ordering
   of the four dispatches is unaffected (they are second-precision and strictly
   increasing); only the reports' exact instants are bounded.
8. **ID coverage** (preflight §i) does not bind here: this query joins on
   `pr_number`, not on `ids_referenced`. For reference, 6 of the 19 PR #133
   records carry ≥1 id (`R26` on the four reports and on two ledger findings,
   plus `ESC-17`, `F33`, `F35`, `RN-3`, `BL-16`, `BL-17`).
9. **Surviving n per group.** PR #133 total 19 (mobo 19 / anvil 0); lane split
   local 14, ledger-local 3, web 1, runner 1. Fix dispatches: 4 (all lane
   `local`, all iteration 22–25). Fix-session reports: 4. `check_failed` on
   PR #133: 5 (iterations 22–26). Nothing was dropped for a null timestamp —
   all 616 mobo records have `timestamp_utc`, so the 48% anvil null-timestamp
   limit does not apply to this query.

### Harness gaps noted (not patched)

- `harness.py` exposes no accessor for `worker_role` / `worker_id` / `exit_code`
  fallbacks, and none is needed — those fields are simply absent on mobo. The
  fix/repair classifier and the PR-by-neighbour attribution were computed
  downstream of `harness.load()` in `q07.py`, as the contract directs.
- `harness.provenance()` was called on every filter, including the
  `checks_by_pr()` join.
