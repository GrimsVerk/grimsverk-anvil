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
