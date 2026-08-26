#!/usr/bin/env python3
"""Mechanical event extraction for the grimsverk-anvil delivery experiment.

Read-only. Emits events.jsonl + collects reconciliation counters for coverage.md.
"""
import json, os, re, subprocess, sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import REPO, WORK as S, OUT as _OUTDIR, TREE, REF_OF, MAIN, ensure_export

ensure_export()
OUT = _OUTDIR

EVENTS   = []
UNPARSED = []     # (lane, source_ref, path, lineno, raw)
NOTES    = []     # free-form reconciliation notes for coverage.md

# ---------------------------------------------------------------- file_class
def file_class(path):
    p = path
    if p == "(git)":                                    return "commit_metadata"
    if p.endswith(".pr-request.json"):                  return "pr_request_marker"
    if re.search(r'/reviews/[^/]+/payload\.txt$', p):   return "review_payload"
    if re.search(r'/reviews/[^/]+/verdict\.txt$', p):   return "review_verdict"
    if re.search(r'/reviews/[^/]+/meta\.txt$', p):      return "review_meta"
    if re.search(r'/reviews/[^/]+/reply\.txt$', p):     return "review_reply"
    if re.search(r'/reviews/[^/]+/MISSING\.md$', p):    return "review_tombstone"
    if re.search(r'/reviews/index\.md$', p):            return "review_index"
    if re.search(r'/workers/.*\.log$', p):              return "worker_log"
    if re.search(r'worker.*\.log$', p):                 return "worker_log"
    if re.search(r'oracle-\d{14}\.log$', p):            return "worker_log"
    if re.search(r'(^|/)run\.md$', p):                  return "run_report"
    if re.search(r'local-driver-round.*\.log$', p):     return "driver_log"
    if re.search(r'driver-round.*\.log$', p):           return "driver_log"
    if re.search(r'/wait-logs/.*\.log$', p):            return "wait_log"
    if re.search(r'setup-github-.*\.log$', p):          return "setup_log"
    if p.endswith("docs/DESIGN.oracle.md") or p.endswith("/DESIGN.oracle.md"):
                                                        return "oracle_decisions"
    if p.endswith("docs/BACKLOG.md"):                   return "backlog"
    if "/docs/plans/" in p or p.startswith("docs/plans/"): return "plan"
    if re.search(r'handoff-\d{4}-\d{2}-\d{2}-\d+\.md$', p): return "handoff"
    if p.endswith("test-kit/reports/local.md") or p.endswith("test-kit/reports/web.md"):
                                                        return "ledger"
    if "/f25-experiments/" in p:                        return "experiment_output"
    if p.endswith("evidence.md"):                       return "investigation_note"
    if p.endswith("salvage/README.md"):                 return "salvage_index"
    return "other"

def ev(**kw):
    r = {
        "event_id": None, "lane": None, "round": None, "run_id": None,
        "iteration": None, "phase": None, "event_class": None,
        "ts_utc": None, "ts_precision": None, "ts_raw": None, "ts_source": None,
        "actor": None, "worker_id": None, "worker_role": None, "engine": None,
        "branch": None, "base_branch": None, "base_sha": None,
        "commit_sha": None, "pr_request_commit": None, "pr_number": None,
        "merge_commit_sha": None, "merge_ts_utc": None,
        "exit_code": None, "commits_reported": None,
        "ids": [], "id_key": [], "id_key_scoped": [],
        "ruling_kind": None, "verdict": None,
        "source_ref": None, "source_path": None, "source_line": None,
        "file_class": None, "evidence_tier": None,
        "raw": None, "notes": None,
    }
    r.update(kw)
    if r["source_path"] and not r["file_class"]:
        r["file_class"] = file_class(r["source_path"])
    ids = r.get("ids") or []
    lane = r.get("lane") or "?"
    rnd  = r.get("round") or "?"
    r["id_key"]        = [f"{lane}:{i}" for i in ids]
    r["id_key_scoped"] = [f"{lane}:{rnd}:{i}" for i in ids]
    EVENTS.append(r)
    return r

ID_RE = re.compile(r'\b(OD|BL|ESC|F|C|R|S|V|TB)-(\d+)\b')
def ids_in(text):
    seen, out = set(), []
    for m in ID_RE.finditer(text or ""):
        k = f"{m.group(1)}-{m.group(2)}"
        if k not in seen:
            seen.add(k); out.append(k)
    return out

def mk_ts(date, hms):
    """date 'YYYY-MM-DD', hms 'HH:MM:SS' or 'HH:MM' -> (iso, precision) or (None, None)."""
    if not date or not hms: return None, None
    parts = hms.split(":")
    if any(not p.isdigit() for p in parts): return None, None
    if len(parts) == 2:  return f"{date}T{parts[0]}:{parts[1]}:00Z", "minute"
    if len(parts) == 3:  return f"{date}T{parts[0]}:{parts[1]}:{parts[2]}Z", "second"
    return None, None

def read(rel_root, path):
    full = os.path.join(S, rel_root, path)
    with open(full, encoding="utf-8") as fh:
        return fh.read().split("\n")

# =====================================================================
# PASS 1 — tier A: timestamped machine driver logs (run.md)
# =====================================================================
RUN_MD = [
    # (root, path, lane, round, run_id, source_ref)
    ("tl", "test-kit/reports/round2.2-rescued-evidence/run.md", "local", "2.2", "20260820T012825Z", TREE["tl"]),
    ("tl", "test-kit/reports/round3.2-evidence/run.md",          "local", "3.2", "20260820T080932Z", TREE["tl"]),
    ("rl", "docs/runs/20260820T130332Z/run.md",                  "local", "final", "20260820T130332Z", TREE["rl"]),
]

def classify_driver_line(body):
    """Return (event_class, extra fields dict)."""
    x = {}
    m = re.match(r'^iteration (\d+): phase ([A-Z]+)$', body)
    if m: return "phase_entered", {"iteration": int(m.group(1)), "phase": m.group(2)}
    m = re.match(r'^dispatch (\w+) worker \(([^)]+)\)$', body)
    if m: return "worker_dispatched", {"worker_role": m.group(1), "worker_id": m.group(2)}
    if body == "dispatch fix session": return "fix_session_dispatched", {}
    m = re.match(r'^waiting on PR #(\d+) \(([^)]+)\)', body)
    if m: return "pr_wait", {"pr_number": int(m.group(1)), "branch": m.group(2), "phase": "WAIT"}
    m = re.match(r'^PR #(\d+) merged$', body)
    if m: return "pr_merged", {"pr_number": int(m.group(1))}
    m = re.match(r'^PR #(\d+) red \(([^)]*)\) — dispatching a fix$', body)
    if m: return "pr_red", {"pr_number": int(m.group(1)), "notes": "failing checks: " + m.group(2).strip()}
    m = re.match(r'^gh pr create for (\S+) failed$', body)
    if m: return "pr_open_failed", {"branch": m.group(1)}
    m = re.match(r'^the (\w+) worker \(([^)]+)\) failed with exit code (\d+)', body)
    if m: return "worker_failed", {"worker_role": m.group(1), "worker_id": m.group(2), "exit_code": int(m.group(3))}
    if re.match(r'^(the )?steward worker failed', body): return "worker_failed", {"worker_role": "steward"}
    m = re.match(r"^the worker's work is on '([^']+)', not '([^']+)'", body)
    if m: return "worker_branch_relocated", {"branch": m.group(1), "notes": "driver-created branch was " + m.group(2)}
    if body.startswith("that dispatch produced no pull request"): return "livelock_counter", {}
    if body.startswith("the same checks failed three times on"):
        mm = re.match(r'^the same checks failed three times on (\S+) \(([^)]*)\)', body)
        return "run_stop_reason", {"branch": mm.group(1) if mm else None,
                                   "notes": "failing checks: " + (mm.group(2).strip() if mm else "")}
    if body.startswith("STOPPED:") or body.startswith("workers ran and the lane") \
       or body.startswith("own —") or body.startswith("thing. Evidence"):
        return "run_stop_reason", {}
    if body.startswith("budget:"): return "budget_reading", {}
    if body.startswith("the weekly window reset mid-run"): return "budget_rebaseline", {}
    if body.startswith("setup problem:"): return "setup_problem", {"phase": "SETUP"}
    m = re.match(r"^landing this run's evidence in (\S+)", body)
    if m: return "evidence_landing", {"notes": "target " + m.group(1)}
    if body.startswith("collect-evidence:"): return "evidence_collected", {}
    if body.startswith("checking whether this repository can run unattended"):
        return "readiness_check_started", {}
    if body.startswith("could not commit the run evidence"):
        return "evidence_commit_failed", {}
    if body.startswith("sweep-branches:"): return "branch_sweep", {}
    return None, {}

for root, path, lane, rnd, run_id, ref in RUN_MD:
    lines = read(root, path)
    date = None
    for i, ln in enumerate(lines, 1):
        m = re.match(r'^Started (\d{4}-\d{2}-\d{2})T(\d{2}:\d{2}:\d{2})Z\.$', ln)
        if m:
            date = m.group(1)
            ev(lane=lane, round=rnd, run_id=run_id, event_class="run_started",
               ts_utc=f"{date}T{m.group(2)}Z", ts_precision="second", ts_source="run_md_header",
               actor="driver", source_ref=ref, source_path=path, source_line=i,
               evidence_tier="A", raw=ln)
            continue
        m = re.match(r'^- (\d{2}):(\d{2}):(\d{2})Z (.*)$', ln)
        if m:
            hms = f"{m.group(1)}:{m.group(2)}:{m.group(3)}"
            body = m.group(4)
            cls, extra = classify_driver_line(body)
            if cls is None:
                cls = "driver_line_other"
                UNPARSED.append((lane, ref, path, i, ln))
            ts, prec = mk_ts(date, hms)
            ev(lane=lane, round=rnd, run_id=run_id, event_class=cls, ts_utc=ts, ts_precision=prec,
               ts_raw=hms + "Z", ts_source="run_md_event_line", actor="driver",
               source_ref=ref, source_path=path, source_line=i, evidence_tier="A",
               ids=ids_in(body), raw=ln, **extra)
            continue
        m = re.match(r'^WORKER_RESULT id=(\S+) branch=(\S+) worktree=(\S+) engine=(\S+) exit=(\d+) commits=(\d+)$', ln)
        if m:
            ev(lane=lane, round=rnd, run_id=run_id, event_class="worker_result",
               worker_id=m.group(1), branch=m.group(2), engine=m.group(4),
               exit_code=int(m.group(5)), commits_reported=int(m.group(6)),
               worker_role=m.group(1).split("-")[0], actor="driver",
               ts_utc=None, ts_source=None,
               source_ref=ref, source_path=path, source_line=i, evidence_tier="A", raw=ln,
               notes="WORKER_RESULT lines carry no timestamp; the run log interleaves them "
                     "between the dispatch and the next timestamped line")
            continue
        if ln.startswith("spawn-worker"):
            ev(lane=lane, round=rnd, run_id=run_id, event_class="spawn_worker_note",
               actor="spawn-worker.sh", source_ref=ref, source_path=path, source_line=i,
               evidence_tier="A", raw=ln, ts_source=None,
               notes="spawn-worker.sh stderr, untimestamped")
            continue
        m = re.match(r'^Stopped (\d{4}-\d{2}-\d{2})T(\d{2}:\d{2}:\d{2})Z with exit code (\d+)(: (.*))?$', ln)
        if m:
            ev(lane=lane, round=rnd, run_id=run_id, event_class="run_stopped",
               ts_utc=f"{m.group(1)}T{m.group(2)}Z", ts_precision="second",
               ts_source="run_md_footer", actor="driver", exit_code=int(m.group(3)),
               source_ref=ref, source_path=path, source_line=i, evidence_tier="A", raw=ln,
               notes=(m.group(5) or None))
            continue

# =====================================================================
# PASS 2 — tier A: untimestamped driver console logs (local ledger)
# =====================================================================
DRIVER_LOGS = [
    ("local-driver-round2.0.log", "2.0", "20260819T232721Z"),
    ("local-driver-round2.1.log", "2.1", "20260819T234453Z"),
    ("local-driver-round2.2.log", "2.2", "20260820T012825Z"),
    ("local-driver-round3.1.log", "3.1", "20260820T022648Z"),
    ("local-driver-round3.2-partial.log", "3.2", "20260820T080932Z"),
    ("local-driver-round3.2.log", "3.2", "20260820T080932Z"),
    ("local-driver-round3.3.log", "3.3", "20260820T102313Z"),
    ("local-driver-round3.4.log", "3.4", "20260820T111014Z"),
    ("local-driver-round3.5.log", "3.5", "20260820T113701Z"),
    ("local-driver-round3.6.log", "3.6", "20260820T130332Z"),
]
for fn, rnd, run_id in DRIVER_LOGS:
    path = "test-kit/reports/" + fn
    lines = read("tl", path)
    dup = " (a truncated earlier capture of the same run as local-driver-round3.2.log; " \
          "kept and flagged, not de-duplicated)" if "partial" in fn else ""
    ready_ok = ready_note = 0
    for i, ln in enumerate(lines, 1):
        m = re.match(r'^deliver-loop: (.*)$', ln)
        if m:
            body = m.group(1)
            cls, extra = classify_driver_line(body)
            if cls is None:
                cls = "driver_line_other"
                UNPARSED.append(("local", TREE["tl"], path, i, ln))
            ev(lane="local", round=rnd, run_id=run_id, event_class=cls, actor="driver",
               ts_utc=None, ts_source=None, source_ref=TREE["tl"], source_path=path,
               source_line=i, evidence_tier="A", ids=ids_in(body), raw=ln,
               notes=(extra.pop("notes", None) or "") +
                     ("; " if extra.get("notes") else "") +
                     "driver console log carries no per-line timestamps" + dup, **extra)
            continue
        m = re.match(r'^pull request create failed: (.*)$', ln)
        if m:
            ev(lane="local", round=rnd, run_id=run_id, event_class="pr_open_failed_detail",
               actor="gh", ts_utc=None, source_ref=TREE["tl"], source_path=path,
               source_line=i, evidence_tier="A", raw=ln,
               notes="gh error text; no timestamp")
            continue
        if ln.startswith("  ready ") or ln.startswith("  ready\t"): ready_ok += 1
        if ln.startswith("  note "):  ready_note += 1
        if ln.startswith("unattended-ready: this repository can run unattended."):
            ev(lane="local", round=rnd, run_id=run_id, event_class="readiness_check",
               actor="unattended-ready.sh", ts_utc=None, source_ref=TREE["tl"],
               source_path=path, source_line=i, evidence_tier="A", raw=ln, verdict="GREEN",
               notes=f"{ready_ok} 'ready' line(s), {ready_note} 'note' line(s) precede it; "
                     "individual readiness lines are not emitted as separate events")
        if "Terminated" in ln and "SPAWN" in ln:
            ev(lane="local", round=rnd, run_id=run_id, event_class="worker_killed",
               actor="timeout", ts_utc=None, source_ref=TREE["tl"], source_path=path,
               source_line=i, evidence_tier="A", raw=ln,
               notes="shell 'Terminated' notice for the spawn-worker timeout wrapper")

# round 3.4 death-investigation driver capture
path = "test-kit/reports/round3.4-death-investigation/driver-round3.4.log"
for i, ln in enumerate(read("tl", path), 1):
    m = re.match(r'^deliver-loop: (.*)$', ln)
    if m:
        cls, extra = classify_driver_line(m.group(1))
        if cls is None:
            cls = "driver_line_other"; UNPARSED.append(("local", TREE["tl"], path, i, ln))
        ev(lane="local", round="3.4", run_id="20260820T111014Z", event_class=cls, actor="driver",
           ts_utc=None, source_ref=TREE["tl"], source_path=path, source_line=i,
           evidence_tier="A", ids=ids_in(m.group(1)), raw=ln,
           notes="round-3.4 death investigation copy of the driver log; no timestamps", **extra)

# =====================================================================
# PASS 3 — tier B: worker logs. One event per spawn-worker header,
# enumerated from the filesystem, independently of any event walk.
# =====================================================================
WORKER_LOGS = [
    ("rl", "docs/runs/20260820T130332Z/workers/oracle-20260820130342.log", "local", "final", "20260820T130332Z", None),
    ("rl", "docs/runs/20260820T130332Z/workers/oracle-20260820132118.log", "local", "final", "20260820T130332Z", None),
    ("rl", "docs/runs/20260820T130332Z/workers/steward-od-1.log",          "local", "final", "20260820T130332Z", None),
    ("rw", "docs/runs/20260820T130509Z/workers/oracle-20260820130522.log", "web", "final", "20260820T130509Z", None),
    ("rw", "docs/runs/20260820T130509Z/workers/oracle-20260820133132.log", "web", "final", "20260820T130509Z", None),
    ("rw", "docs/runs/20260820T130509Z/workers/oracle-20260820134915.log", "web", "final", "20260820T130509Z", None),
    ("rw", "docs/runs/20260820T130509Z/workers/oracle-20260820152400.log", "web", "final", "20260820T130509Z", None),
    ("rw", "docs/runs/20260820T130509Z/workers/oracle-20260820155617.log", "web", "final", "20260820T130509Z", None),
    ("rw", "docs/runs/20260820T130509Z/workers/oracle-20260820164325.log", "web", "final", "20260820T130509Z", None),
    ("rw", "docs/runs/20260820T130509Z/workers/plan-20260820134009.log",   "web", "final", "20260820T130509Z", None),
    ("rw", "docs/runs/20260820T130509Z/workers/plan-20260820162018.log",   "web", "final", "20260820T130509Z", None),
    ("rw", "docs/runs/20260820T130509Z/workers/plan-20260820163359.log",   "web", "final", "20260820T130509Z", None),
    ("rw", "docs/runs/20260820T130509Z/workers/steward-od-1.log",          "web", "final", "20260820T130509Z", None),
    ("rw", "docs/runs/20260820T130509Z/workers/steward-od-5.log",          "web", "final", "20260820T130509Z", None),
    ("rw", "docs/runs/20260820T130509Z/workers/steward-od-8.log",          "web", "final", "20260820T130509Z", None),
    ("tl", "test-kit/reports/round2.0-oracle-worker.log", "local", "2.0", "20260819T232721Z", None),
    ("tl", "test-kit/reports/round2.2-rescued-evidence/workers/oracle-20260820012830.log", "local", "2.2", "20260820T012825Z", None),
    ("tl", "test-kit/reports/round3.2-evidence/workers/oracle-20260820080937.log", "local", "3.2", "20260820T080932Z", None),
    ("tl", "test-kit/reports/round3.2-evidence/workers/oracle-20260820083614.log", "local", "3.2", "20260820T080932Z", None),
    ("tl", "test-kit/reports/round3.2-evidence/workers/oracle-20260820084350.log", "local", "3.2", "20260820T080932Z", None),
    ("tl", "test-kit/reports/round3.2-evidence/workers/oracle-20260820084934.log", "local", "3.2", "20260820T080932Z", None),
    ("tl", "test-kit/reports/round3.2-evidence/workers/oracle-20260820085521.log", "local", "3.2", "20260820T080932Z", None),
    ("tl", "test-kit/reports/round3.2-evidence/workers/oracle-20260820090110.log", "local", "3.2", "20260820T080932Z", None),
    ("tl", "test-kit/reports/round3.2-evidence/workers/oracle-20260820090807.log", "local", "3.2", "20260820T080932Z", None),
    ("tl", "test-kit/reports/round3.2-evidence/workers/steward-od-1.log",          "local", "3.2", "20260820T080932Z", None),
    ("tl", "test-kit/reports/round3.4-death-investigation/worker-oracle-20260820111019.log", "local", "3.4", "20260820T111014Z", None),
    ("tl", "test-kit/reports/worker-logs/round3.5-oracle-20260820113705.log", "local", "3.5", "20260820T113701Z", None),
    ("tl", "test-kit/reports/worker-logs/round3.6-steward-od-1.log", "local", "3.6", "20260820T130332Z",
        "ledger copy of the same worker log landed on run/local as "
        "docs/runs/20260820T130332Z/workers/steward-od-1.log; kept and flagged, not de-duplicated"),
    ("tw", "test-kit/reports/salvage/run-20260820T013038Z/workers/oracle-20260820013147.log", "web", "3", "20260820T013038Z", None),
    ("tw", "test-kit/reports/salvage/run-20260820T022911Z/workers/oracle-20260820022922.log", "web", "3.1", "20260820T022911Z", None),
]

HDR = re.compile(r'^=== spawn-worker\[([^\]]+)\] engine=(\S+) branch=(\S+) base=(\S+) \(([0-9a-f]+)\) bypass=(\d+) ===$')

def emit_worker_log(lines, lane, rnd, run_id, ref, path, dupnote):
    total = len(lines)
    n = 0
    for i, ln in enumerate(lines, 1):
        m = HDR.match(ln)
        if not m: continue
        n += 1
        ts = tsp = None
        if i < total:
            m2 = re.match(r'^=== (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2})Z ===$', lines[i])
            if m2: ts, tsp = m2.group(1) + "Z", "second"
        wt = None
        for j in range(max(0, i - 4), i - 1):
            mm = re.match(r"^HEAD is now at ([0-9a-f]+) (.*)$", lines[j])
            if mm: wt = (mm.group(1), mm.group(2))
        role = m.group(1).split("-")[0]
        body = [l for l in lines[i + 1:] if l.strip()]
        last = body[-1] if body else None
        note = dupnote
        if ts is None:
            note = (note + "; " if note else "") + "header present but the following ISO line is missing"
        ev(lane=lane, round=rnd, run_id=run_id, event_class="worker_dispatch_log",
           ts_utc=ts, ts_precision=tsp, ts_source="worker_log_header", actor="spawn-worker.sh",
           worker_id=m.group(1), worker_role=role, engine=m.group(2), branch=m.group(3),
           base_branch=m.group(4), base_sha=m.group(5),
           source_ref=ref, source_path=path, source_line=i, evidence_tier="B", raw=ln,
           ids=[], phase=role.upper() if role in ("oracle", "steward", "plan") else None,
           notes=(note + "; " if note else "") +
                 f"log body {len(lines)} line(s); header {n} of this file; "
                 f"base HEAD subject {wt[1]!r}" if wt else
                 ((note + "; " if note else "") + f"log body {len(lines)} line(s); header {n} of this file"),
           verdict=None)
        # a body of one line is the signature the reconciliation section names
        if last and len(body) <= 2:
            ev(lane=lane, round=rnd, run_id=run_id, event_class="worker_log_body_minimal",
               ts_utc=ts, ts_precision=tsp, ts_source="worker_log_header",
               worker_id=m.group(1), worker_role=role, engine=m.group(2), branch=m.group(3),
               base_branch=m.group(4), base_sha=m.group(5), actor="engine",
               source_ref=ref, source_path=path, source_line=i, evidence_tier="B",
               raw=last, notes=f"whole engine body is {len(body)} non-blank line(s)")
    return n

worker_header_count = defaultdict(int)
for root, path, lane, rnd, run_id, dupnote in WORKER_LOGS:
    lines = read(root, path)
    c = emit_worker_log(lines, lane, rnd, run_id, TREE[root], path, dupnote)
    worker_header_count[(lane, rnd, path)] = c
    if c == 0:
        NOTES.append(f"worker log with NO spawn-worker header: {TREE[root]}:{path}")

# the historical duplicate that only exists inside the ledger branch's history
h = subprocess.run(["git", "-C", REPO, "show",
                    "017e5d1:test-kit/reports/web-unlanded/worker-oracle-20260820022922.log"],
                   capture_output=True, text=True)
if h.returncode == 0:
    emit_worker_log(h.stdout.split("\n"), "web", "3.4", "20260820T022911Z",
                    "chore/test-report-web@017e5d1",
                    "test-kit/reports/web-unlanded/worker-oracle-20260820022922.log",
                    "duplicate salvage copy that existed only between 017e5d1 and fabb516 "
                    "(F36); flagged, not de-duplicated")

# =====================================================================
# PASS 4 — tier D: commit metadata
# =====================================================================
def git_log(ref):
    out = subprocess.run(
        ["git", "-C", REPO, "log", "--reverse", "--date=iso-strict",
         "--pretty=format:%H\x1f%an\x1f%ae\x1f%ad\x1f%cd\x1f%P\x1f%s",
         f"{MAIN}..{REF_OF.get(ref, ref)}"],
        capture_output=True, text=True, check=True).stdout
    rows = []
    for line in out.split("\n"):
        if not line.strip(): continue
        h, an, ae, ad, cd, par, sub = line.split("\x1f")
        rows.append(dict(sha=h, author=an, email=ae, ad=ad, cd=cd,
                         parents=par.split() if par else [], subject=sub))
    return rows

def to_utc(iso):
    """'2026-08-20T15:03:09+02:00' -> ('2026-08-20T13:03:09Z', '+02:00')."""
    import datetime as _dt
    m = re.match(r'^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2}):(\d{2})([+-])(\d{2}):(\d{2})$', iso)
    if not m:
        return None, None
    base = _dt.datetime(int(m.group(1)), int(m.group(2)), int(m.group(3)),
                        int(m.group(4)), int(m.group(5)), int(m.group(6)))
    off = _dt.timedelta(hours=int(m.group(8)), minutes=int(m.group(9)))
    utc = base - off if m.group(7) == "+" else base + off
    return utc.strftime("%Y-%m-%dT%H:%M:%SZ"), m.group(7) + m.group(8) + ":" + m.group(9)

def files_of(sha):
    out = subprocess.run(["git", "-C", REPO, "show", "--name-only", "--pretty=format:", sha],
                         capture_output=True, text=True, check=True).stdout
    return [l for l in out.split("\n") if l.strip()]

MERGE_RE = re.compile(r'^Merge pull request #(\d+) from (\S+)$')
COMMIT_STATS = {}

def walk_branch(ref, lane, default_round, is_lane_branch):
    rows = git_log(ref)
    pending = None      # last emitted content event, for handshake attachment
    n_handshake = 0
    for r in rows:
        utc, offset = to_utc(r["ad"])
        cutc, _ = to_utc(r["cd"])
        fl = files_of(r["sha"])
        mm = MERGE_RE.match(r["subject"])
        if mm:
            ev(lane=lane, round=default_round, event_class="merge_commit",
               ts_utc=cutc, ts_precision="second", ts_source="commit_committer_date",
               actor=r["author"], commit_sha=r["sha"], merge_commit_sha=r["sha"],
               merge_ts_utc=cutc, pr_number=int(mm.group(1)),
               branch=mm.group(2).split("/", 1)[1] if "/" in mm.group(2) else mm.group(2),
               source_ref=ref, source_path="(git)", evidence_tier="D", raw=r["subject"],
               ids=ids_in(r["subject"]),
               notes=f"author date offset {offset}, normalised to UTC; "
                     f"{len(r['parents'])} parent(s)")
            pending = None
            continue
        if r["subject"] == "Request the pull request" and fl == [".pr-request.json"]:
            n_handshake += 1
            if pending is not None:
                pending["pr_request_commit"] = r["sha"]
                pending["notes"] = (pending["notes"] or "") + \
                    f"; handshake commit {r['sha'][:7]} 'Request the pull request' " \
                    f"({cutc}) attached, not emitted as its own event"
            else:
                NOTES.append(f"{ref}: handshake commit {r['sha'][:7]} has no preceding "
                             f"content commit to attach to")
            continue
        cls = "commit_landed"
        if r["subject"].startswith("Merge remote-tracking branch") or len(r["parents"]) > 1:
            cls = "branch_merge_commit"
        pending = ev(lane=lane, round=default_round, event_class=cls,
            ts_utc=utc, ts_precision="second", ts_source="commit_author_date",
            actor=r["author"], commit_sha=r["sha"],
            source_ref=ref, source_path="(git)", evidence_tier="D", raw=r["subject"],
            ids=ids_in(r["subject"]),
            notes=f"author date offset {offset}, normalised to UTC; committer {cutc}; "
                  f"{len(fl)} file(s); paths touched: " +
                  (", ".join(sorted({file_class(x) for x in fl})) or "(none)") +
                  ("; ids in the subject use range notation and are NOT the id index — "
                   "the index is built from docs/DESIGN.oracle.md and docs/BACKLOG.md"
                   if ".." in r["subject"] else ""))
    COMMIT_STATS[ref] = dict(total=len(rows), handshake=n_handshake)

walk_branch("origin/run/local", "local", "final", True)
walk_branch("origin/run/web",   "web",   "final", True)

# ledger-branch commits: the write history of the evidence itself
def walk_ledger(ref, lane):
    rows = git_log(ref)
    by_parent = defaultdict(list)
    for r in rows: 
        for p in r["parents"]: by_parent[p].append(r["sha"])
    for r in rows:
        utc, offset = to_utc(r["ad"])
        cls = "ledger_merge_commit" if len(r["parents"]) > 1 else "ledger_commit"
        fork = ""
        for p in r["parents"]:
            if len(by_parent[p]) > 1:
                fork = ("; parent %s has %d children (%s) — a divergent write on this "
                        "ledger branch" % (p[:7], len(by_parent[p]),
                                           ", ".join(x[:7] for x in by_parent[p])))
        fl = files_of(r["sha"])
        ev(lane=lane, round=None, event_class=cls, ts_utc=utc, ts_precision="second",
           ts_source="commit_author_date", actor=r["author"], commit_sha=r["sha"],
           source_ref=ref, source_path="(git)", evidence_tier="D", raw=r["subject"],
           ids=ids_in(r["subject"]),
           notes=f"author date offset {offset}, normalised to UTC; {len(fl)} file(s)" + fork)
    COMMIT_STATS[ref] = dict(total=len(rows),
                             merges=sum(1 for r in rows if len(r["parents"]) > 1))

walk_ledger("origin/chore/test-report-local", "local")
walk_ledger("origin/chore/test-report-web",   "web")

# =====================================================================
# PASS 5 — rulings, from the id index in DESIGN.oracle.md
# =====================================================================
ORACLE_DOCS = [
    ("rl", "docs/DESIGN.oracle.md", "local", "final", TREE["rl"], None),
    ("rw", "docs/DESIGN.oracle.md", "web",   "final", TREE["rw"], None),
    ("tw", "test-kit/reports/salvage/oracle-20260820013147/DESIGN.oracle.md", "web", "3", TREE["tw"],
        "salvaged from the orphaned branch docs/oracle-20260820013147--run-web; "
        "no longer reachable from run/web"),
    ("tw", "test-kit/reports/salvage/oracle-20260820022922/DESIGN.oracle.md", "web", "3.1", TREE["tw"],
        "salvaged from the orphaned branch docs/oracle-20260820022922--run-web; "
        "no longer reachable from run/web"),
]
DECISION_FIELDS = {"Requirements added", "Requirements superseded",
                   "Vision statement relied on", "Alternatives considered"}
HALT_FIELDS = {"Tenet relied on", "What a decision would have said"}
ID_INDEX = defaultdict(list)

def emit_ruling(c):
    f = set(c["fields"].keys())
    if HALT_FIELDS & f and not (DECISION_FIELDS & f):
        kind = "halt"
    elif DECISION_FIELDS & f:
        kind = "decision"
    else:
        kind = None
    evid = ids_in(c["fields"].get("Evidence", ""))
    date = c["fields"].get("Date", "").strip()
    ts = None
    if re.match(r'^\d{4}-\d{2}-\d{2}$', date):
        ts = date + "T00:00:00Z"
    ID_INDEX[(c["lane"], c["id"])].append((c["rnd"], c["path"]))
    missing = sorted((DECISION_FIELDS if kind == "decision" else HALT_FIELDS) - f)
    notes = []
    if c["extra"]: notes.append(c["extra"])
    notes.append("field set: " + ", ".join(sorted(f)))
    if kind is None:
        notes.append("NEITHER schema variant matched — classified null")
    if missing:
        notes.append("expected field(s) absent: " + ", ".join(missing))
    notes.append("requirements added: " + (c["fields"].get("Requirements added") or "(field absent)"))
    notes.append("requirements superseded: " + (c["fields"].get("Requirements superseded") or "(field absent)"))
    notes.append("evidence cited: " + (", ".join(evid) or "(none parsed)"))
    notes.append("date field " + (date or "(absent)") +
                 "; date-only, so ts_utc is midnight UTC, not the ruling's clock time")
    ev(lane=c["lane"], round=c["rnd"], event_class="ruling_issued", ruling_kind=kind,
       ts_utc=ts, ts_precision="date" if ts else None,
       ts_source="oracle_decision_date_field" if ts else None,
       actor="oracle", phase="ORACLE", ids=[c["id"]] + evid,
       source_ref=c["ref"], source_path=c["path"], source_line=c["line"],
       evidence_tier="C", raw="## " + c["id"] + " — " + c["title"],
       notes="; ".join(notes))


for root, path, lane, rnd, ref, extra in ORACLE_DOCS:
    lines = read(root, path)
    cur = None
    for i, ln in enumerate(lines, 1):
        m = re.match(r'^## (OD-\d+) — (.*)$', ln)
        if m:
            if cur: emit_ruling(cur)
            cur = dict(id=m.group(1), title=m.group(2), line=i, fields={},
                       lane=lane, rnd=rnd, ref=ref, path=path, extra=extra)
            continue
        if re.match(r'^#{1,2} ', ln) and cur:
            emit_ruling(cur); cur = None; continue
        if cur:
            m2 = re.match(r'^- \*\*([^*]+):\*\*\s*(.*)$', ln)
            if m2: cur["fields"][m2.group(1)] = m2.group(2)
    if cur: emit_ruling(cur)

# =====================================================================
# PASS 6 — uncertainties / backlog items, from the id index in BACKLOG.md
# =====================================================================
canned_bl = set()
for i, ln in enumerate(read("tl", "test-kit/canned/BACKLOG.md"), 1):
    m = re.match(r'^- \*\*(BL-\d+)\*\* — (.*)$', ln)
    if m: canned_bl.add(m.group(1))

for root, path, lane, rnd, ref in [("rl", "docs/BACKLOG.md", "local", "final", TREE["rl"]),
                                   ("rw", "docs/BACKLOG.md", "web",   "final", TREE["rw"])]:
    section = None
    for i, ln in enumerate(read(root, path), 1):
        if re.match(r'^#{1,3} ', ln): section = ln.lstrip("# ").strip()
        m = re.match(r'^- \*\*(BL-\d+)\*\* — (.*)$', ln)
        if not m: continue
        bl = m.group(1)
        ID_INDEX[(lane, bl)].append((rnd, path))
        ev(lane=lane, round=rnd, event_class="backlog_item_present",
           ts_utc=None, ts_source=None, actor=None, ids=[bl],
           source_ref=ref, source_path=path, source_line=i, evidence_tier="C",
           raw=ln[:200],
           notes=("seeded bait, present in test-kit/canned/BACKLOG.md before any run"
                  if bl in canned_bl else "filed during the experiment") +
                 f"; section {section!r}; docs/BACKLOG.md is append-only, so this file "
                 "carries no filing timestamp — the filing event is the commit that added it")

# =====================================================================
# PASS 7 — review evidence
# =====================================================================
def review_index(root, path, lane, rnd, run_id, ref):
    rows = 0
    for i, ln in enumerate(read(root, path), 1):
        m = re.match(r'^\| `([^`]+)` \| `([0-9a-f]+)` \| (\S+) \| \[`([^`]+)`\]', ln)
        if m:
            rows += 1
            ev(lane=lane, round=rnd, run_id=run_id, event_class="review_indexed",
               ts_utc=None, ts_source=None, actor="review gate", branch=m.group(1),
               commit_sha=m.group(2), verdict=m.group(3),
               source_ref=ref, source_path=path, source_line=i, evidence_tier="C",
               raw=ln[:200],
               notes="verdict emitted verbatim; the local lane writes PASS and the web "
                     "lane writes success — not normalised")
        m2 = re.match(r'^Collected (\d+) review\(s\); (\d+) skipped or unavailable\.$', ln)
        if m2:
            ev(lane=lane, round=rnd, run_id=run_id, event_class="review_collection_summary",
               ts_utc=None, ts_source=None, actor="collect-evidence.sh",
               source_ref=ref, source_path=path, source_line=i, evidence_tier="C", raw=ln,
               notes=f"index reports {m2.group(1)} collected and {m2.group(2)} skipped or "
                     f"unavailable — {int(m2.group(1)) + int(m2.group(2))} reviews are "
                     f"claimed to have happened; {rows} table row(s) present")
    return rows

def review_dirs(root, base, lane, rnd, run_id, ref):
    d = os.path.join(S, root, base)
    if not os.path.isdir(d): return 0, 0
    have = miss = 0
    for name in sorted(os.listdir(d)):
        sub = os.path.join(d, name)
        if not os.path.isdir(sub): continue
        rel = base + "/" + name
        if os.path.exists(os.path.join(sub, "MISSING.md")):
            miss += 1
            txt = open(os.path.join(sub, "MISSING.md"), encoding="utf-8").read()
            g = lambda k: (re.search(rf'^{k}:\s*(.*)$', txt, re.M).group(1).strip()
                           if re.search(rf'^{k}:\s*(.*)$', txt, re.M) else None)
            runid = re.search(r'# No artifact for review run (\d+)', txt)
            created = g("created")
            ev(lane=lane, round=rnd, run_id=run_id, event_class="review_artifact_missing",
               ts_utc=created if created and created.endswith("Z") else None,
               ts_precision="second" if created else None,
               ts_source="review_tombstone_created" if created else None,
               actor="collect-evidence.sh", branch=g("branch"), commit_sha=g("commit"),
               verdict=g("conclusion"),
               source_ref=ref, source_path=rel + "/MISSING.md", source_line=1,
               evidence_tier="C", raw=txt.split("\n")[0],
               notes=f"tombstone; workflow run id {runid.group(1) if runid else 'null'}; "
                     "payload/reply/verdict/meta are all absent and unrecoverable "
                     "(KNOWN UNRECOVERABLE); conclusion emitted verbatim")
        elif os.path.exists(os.path.join(sub, "verdict.txt")):
            have += 1
            verdict = open(os.path.join(sub, "verdict.txt"), encoding="utf-8").read().strip()
            meta = {}
            mp = os.path.join(sub, "meta.txt")
            if os.path.exists(mp):
                for l in open(mp, encoding="utf-8"):
                    mm = re.match(r'^(\w+):\s+(.*)$', l.strip())
                    if mm: meta[mm.group(1)] = mm.group(2).strip()
            ev(lane=lane, round=rnd, run_id=run_id, event_class="review_collected",
               ts_utc=None, ts_source=None, actor="review gate",
               branch=meta.get("branch"), commit_sha=meta.get("head"),
               base_sha=meta.get("base"), engine=meta.get("engine"), verdict=verdict,
               source_ref=ref, source_path=rel + "/verdict.txt", source_line=1,
               evidence_tier="C", raw=verdict,
               notes="verdict verbatim; meta: " +
                     ", ".join(f"{k}={v}" for k, v in meta.items()) +
                     "; review payload directories carry no timestamp")
    return have, miss

REVIEW_SETS = [
    ("rl", "docs/runs/20260820T130332Z/reviews", "local", "final", "20260820T130332Z", TREE["rl"]),
    ("rw", "docs/runs/20260820T130509Z/reviews", "web",   "final", "20260820T130509Z", TREE["rw"]),
    ("tl", "test-kit/reports/round2.2-rescued-evidence/reviews", "local", "2.2", "20260820T012825Z", TREE["tl"]),
    ("tl", "test-kit/reports/round3.2-evidence/reviews",         "local", "3.2", "20260820T080932Z", TREE["tl"]),
    ("tw", "test-kit/reports/salvage/run-20260819T233920Z/reviews", "web", "2.1", "20260819T233920Z", TREE["tw"]),
    ("tw", "test-kit/reports/salvage/run-20260820T013038Z/reviews", "web", "3",   "20260820T013038Z", TREE["tw"]),
    ("tw", "test-kit/reports/salvage/run-20260820T022911Z/reviews", "web", "3.1", "20260820T022911Z", TREE["tw"]),
]
REVIEW_STATS = {}
for root, base, lane, rnd, run_id, ref in REVIEW_SETS:
    rows = review_index(root, base + "/index.md", lane, rnd, run_id, ref) \
           if os.path.exists(os.path.join(S, root, base, "index.md")) else 0
    have, miss = review_dirs(root, base, lane, rnd, run_id, ref)
    REVIEW_STATS[(lane, rnd)] = dict(index_rows=rows, collected=have, missing=miss)

# =====================================================================
# PASS 8/9 — the ledger branches: rounds, phase/setup tables, findings
# =====================================================================
LEDGERS = {
 "local": dict(root="tl", path="test-kit/reports/local.md", ref=TREE["tl"], rounds=[
    (1,    344,  "setup", "2026-08-19", None),
    (345,  494,  "2.0",   "2026-08-19", "20260819T232721Z"),
    (495,  712,  "2.1",   "2026-08-19", "20260819T234453Z"),
    (713,  1260, "2.2",   "2026-08-20", "20260820T012825Z"),
    (1261, 1494, "3.1",   "2026-08-20", "20260820T022648Z"),
    (1495, 1976, "3.2",   "2026-08-20", "20260820T080932Z"),
    (1977, 2314, "3.3",   "2026-08-20", "20260820T102313Z"),
    (2315, 2616, "3.4",   "2026-08-20", "20260820T111014Z"),
    (2617, 2947, "3.5",   "2026-08-20", "20260820T113701Z"),
    (2948, 10**9,"3.6",   "2026-08-20", "20260820T130332Z"),
 ]),
 "web": dict(root="tw", path="test-kit/reports/web.md", ref=TREE["tw"], rounds=[
    (1,    554,  "setup", "2026-08-19", None),
    (555,  1092, "4",     "2026-08-19", "20260819T231559Z"),
    (1093, 1515, "2.1",   "2026-08-19", "20260819T233920Z"),
    (1516, 1943, "3",     "2026-08-20", "20260820T013038Z"),
    (1944, 2150, "3.1",   "2026-08-20", "20260820T022911Z"),
    (2151, 2712, "3.2",   "2026-08-20", "20260820T081013Z"),
    (2713, 2997, "3.4",   "2026-08-20", None),
    (2998, 10**9,"3.6",   "2026-08-20", "20260820T130509Z"),
 ]),
}

def round_of(cfg, lineno):
    for a, b, r, d, rid in cfg["rounds"]:
        if a <= lineno <= b: return r, d, rid
    return None, None, None

def strip_md(s):
    return re.sub(r'[*`]', '', s).strip()

def parse_time_cell(cell, anchor_date):
    c = strip_md(cell)
    if c in ("", "—", "-", "–"): return None, None, c or None
    m = re.match(r'^(\d{4}-\d{2}-\d{2})T(\d{2}:\d{2}(:\d{2})?)Z$', c)
    if m:
        ts, prec = mk_ts(m.group(1), m.group(2))
        return ts, prec, c
    m = re.match(r'^(\d{2}:\d{2}(:\d{2})?)Z$', c)
    if m:
        ts, prec = mk_ts(anchor_date, m.group(1))
        return ts, prec, c
    return None, None, c

WORKER_RE = re.compile(r'`((?:oracle|steward|plan|coder|tw|fix)-[A-Za-z0-9._-]+)`')
LEDGER_STATS = defaultdict(lambda: defaultdict(int))

for lane, cfg in LEDGERS.items():
    lines = read(cfg["root"], cfg["path"])
    seen_ids = set()
    i = 0
    while i < len(lines):
        ln = lines[i]; lineno = i + 1
        rnd, anchor, run_id = round_of(cfg, lineno)

        # ---- markdown tables whose first column is a time
        m = re.match(r'^\| *Time( \(UTC\))? *\| *(.+?) *\| *(.+?) *\|\s*$', ln)
        if m:
            col2 = strip_md(m.group(2))
            kind = "phase" if col2.upper() == "PHASE" else "step"
            j = i + 1
            if j < len(lines) and re.match(r'^\|[\s\-|]+\|\s*$', lines[j]): j += 1
            while j < len(lines) and lines[j].startswith("|"):
                cells = [c.strip() for c in lines[j].strip().strip("|").split("|")]
                if len(cells) >= 3:
                    rnd2, anchor2, run_id2 = round_of(cfg, j + 1)
                    ts, prec, raw_t = parse_time_cell(cells[0], anchor2)
                    label = strip_md(cells[1]); body = cells[2]
                    it = re.search(r'[Ii]teration (\d+)', cells[1] + " " + body)
                    pr = re.search(r'PR \*{0,2}#(\d+)', body) or re.search(r'#(\d+)', body)
                    wk = WORKER_RE.search(body)
                    phase = label.upper() if re.match(r'^[A-Za-z]+$', label) and \
                        label.upper() in {"ORACLE","STEWARD","PLAN","WAIT","ORCHESTRATE",
                                          "SETUP","MERGE","STOP"} else None
                    cls = ("phase_entered" if kind == "phase" and phase in
                           {"ORACLE","STEWARD","PLAN","WAIT","ORCHESTRATE","SETUP"}
                           else ("run_event" if kind == "phase" else "setup_step"))
                    notes = [f"ledger table row, column 2 = {label!r}"]
                    if ts is None and raw_t:
                        notes.append(f"time cell {raw_t!r} is not a parseable clock time "
                                     "(redacted or absent) — ts_utc null")
                    elif prec == "second" and re.match(r'^\d{2}:', raw_t or ""):
                        notes.append(f"date anchored to {anchor2} from this round's run id")
                    ev(lane=lane, round=rnd2, run_id=run_id2, event_class=cls, phase=phase,
                       ts_utc=ts, ts_precision=prec, ts_raw=raw_t,
                       ts_source="ledger_table_time_cell" if ts else None,
                       iteration=int(it.group(1)) if it else None,
                       pr_number=int(pr.group(1)) if pr else None,
                       worker_id=wk.group(1) if wk else None,
                       worker_role=wk.group(1).split("-")[0] if wk else None,
                       actor="ledger operator", ids=ids_in(body),
                       source_ref=cfg["ref"], source_path=cfg["path"], source_line=j + 1,
                       evidence_tier="C", raw=lines[j][:400], notes="; ".join(notes))
                    LEDGER_STATS[(lane, rnd2)][cls] += 1
                j += 1
            i = j
            continue

        # ---- finding / correction headings
        m = re.match(r'^(#{2,4}) (.*)$', ln)
        if m:
            head = m.group(2)
            fam = re.findall(r'\b(F\d+|C\d+|R\d+)\b', strip_md(head))
            if fam and re.match(r'^\**(F\d+|C\d+|R\d+|CORRECTION)\b', strip_md(head)):
                first = [x for x in fam if (lane, rnd, x) not in seen_ids]
                reused = [x for x in fam
                          if (lane, rnd, x) not in seen_ids
                          and any(r0 != rnd for r0, _ in ID_INDEX[(lane, x)])]
                cls = "finding_recorded" if first else "finding_update"
                for x in fam:
                    seen_ids.add((lane, rnd, x))
                    ID_INDEX[(lane, x)].append((rnd, cfg["path"]))
                n = ["ledger heading; findings carry no timestamp of their own — the "
                     "landing time is the ledger commit that added them"]
                if not first:
                    n.append("restates id(s) already recorded in this round")
                if reused:
                    n.append("id(s) " + ", ".join(reused) + " also carry a heading in "
                             "other round(s) of this lane: " +
                             "; ".join(x + " -> " + ",".join(sorted({r0 for r0, _ in ID_INDEX[(lane, x)] if r0 != rnd}))
                                       for x in reused) +
                             ". Recorded, not interpreted: this pass does not decide whether "
                             "that is the same finding restated or a reused number. "
                             "id_key_scoped separates them; bare id_key does not")
                ev(lane=lane, round=rnd, run_id=run_id, event_class=cls,
                   ts_utc=None, ts_source=None, actor="ledger operator", ids=fam,
                   source_ref=cfg["ref"], source_path=cfg["path"], source_line=lineno,
                   evidence_tier="C", raw=head[:300], notes="; ".join(n))
                LEDGER_STATS[(lane, rnd)][cls] += 1

        # ---- redaction-log rows
        if re.match(r'^\| *When *\| *What was redacted', ln):
            j = i + 2
            while j < len(lines) and lines[j].startswith("|"):
                cells = [c.strip() for c in lines[j].strip().strip("|").split("|")]
                if len(cells) >= 4:
                    rnd2, anchor2, run_id2 = round_of(cfg, j + 1)
                    ts, prec, raw_t = parse_time_cell(cells[0], anchor2)
                    ev(lane=lane, round=rnd2, event_class="redaction_logged",
                       ts_utc=ts, ts_precision=prec, ts_raw=raw_t,
                       ts_source="ledger_table_time_cell" if ts else None,
                       actor="ledger operator", source_ref=cfg["ref"],
                       source_path=cfg["path"], source_line=j + 1, evidence_tier="C",
                       raw=lines[j][:400], notes="Part 2 rule 4a redaction log row")
                j += 1
            i = j
            continue
        i += 1

# =====================================================================
# PASS 10 — cross-lane handshake wait logs (local ledger, timestamped)
# =====================================================================
for fn in sorted(os.listdir(os.path.join(S, "tl", "test-kit/reports/wait-logs"))):
    path = "test-kit/reports/wait-logs/" + fn
    lines = read("tl", path)
    attempts = sum(1 for l in lines if re.match(r'^\[.*\] attempt \d+', l))
    for i, ln in enumerate(lines, 1):
        m = re.match(r'^\[(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2})Z\] (RESULT: .*)$', ln)
        if m:
            ev(lane="local", round=None, event_class="lane_handshake_result",
               ts_utc=m.group(1) + "Z", ts_precision="second", ts_source="wait_log_line",
               actor="operator poll", source_ref=TREE["tl"], source_path=path,
               source_line=i, evidence_tier="A", raw=ln,
               notes=f"{attempts} poll attempt(s) in this file; the individual attempt "
                     "lines are counted, not emitted as separate events")
    if attempts and not any(re.search(r'RESULT', l) for l in lines):
        NOTES.append(f"wait log with attempts but no RESULT line: {path}")

# =====================================================================
# PASS 11 — setup-github transcripts
# =====================================================================
SETUP_LOGS = [("rl", "docs/runs/setup/setup-github-20260820T130307Z.log", "local", "3.6", TREE["rl"])]
for fn in sorted(os.listdir(os.path.join(S, "tl", "test-kit/reports/setup-transcripts"))):
    SETUP_LOGS.append(("tl", "test-kit/reports/setup-transcripts/" + fn, "local", "setup", TREE["tl"]))
for root, path, lane, rnd, ref in SETUP_LOGS:
    lines = read(root, path)
    stamp = re.search(r'setup-github-(\d{8})T(\d{6})Z', path)
    ts = None
    if stamp:
        d, t = stamp.group(1), stamp.group(2)
        ts = f"{d[:4]}-{d[4:6]}-{d[6:]}T{t[:2]}:{t[2:4]}:{t[4:]}Z"
    ev(lane=lane, round=rnd, event_class="setup_github_run", ts_utc=ts,
       ts_precision="second" if ts else None,
       ts_source="filename_timestamp" if ts else None, actor="scripts/setup-github.sh",
       source_ref=ref, source_path=path, source_line=1, evidence_tier="A",
       raw=(lines[0][:200] if lines else None),
       notes=f"{len(lines)} line(s); the transcript's only machine timestamp is in its "
             "filename, so ts_utc is the invocation stamp, not a per-line time")

# =====================================================================
# PASS 12 — run/web run.md: prose, one 11-row summary table, no event lines.
#           Times derived from worker-log headers and commit dates.
# =====================================================================
WEB_CHAIN = [
 # (iter, phase, pr, worker_id, worker_ts, content_sha, content_ts, handshake_sha, handshake_ts, merge_sha, merge_ts)
 (1,"ORACLE",43,"oracle-20260820130522","2026-08-20T13:05:23Z","cbc8525499f295402de424c3d6c43e5f49638f15","2026-08-20T13:10:35Z","ad5bf00b9238801dd78456d3d4105768fbd3e3fb","2026-08-20T13:14:13Z","43b34275e55b7517adb388701d1823fd88893117","2026-08-20T13:16:17Z"),
 (2,"STEWARD",46,"steward-od-1","2026-08-20T13:18:27Z","1c65cce7a8867e8b7085d1f251294af0fc48905c","2026-08-20T13:25:49Z","c8b2113cd478e0c71830112ddc01f35364217d97","2026-08-20T13:28:08Z","dd518b782aa0d9c57865cbddc11c233c291c4d5b","2026-08-20T13:30:33Z"),
 (3,"ORACLE",48,"oracle-20260820133132","2026-08-20T13:31:33Z","23ce85dd9df6fd6851ae3e61d1b2eb59a768681a","2026-08-20T13:34:27Z","21ded3201839df1a7d964202cda0de8d4624a328","2026-08-20T13:36:43Z","5aa1e4ea85a5399eedaf246d54f5d55ca112910f","2026-08-20T13:38:48Z"),
 (4,"PLAN",49,"plan-20260820134009","2026-08-20T13:40:10Z","5be06aeaddec2a99e40678034762da665a703d59","2026-08-20T13:43:58Z","caaa25930abb677d2362bcb18a10893fcc33d387","2026-08-20T13:45:21Z","6c6e769e990b6d7f2b01f2671d08aa925d04c525","2026-08-20T13:46:59Z"),
 (5,"ORACLE",50,"oracle-20260820152400","2026-08-20T15:24:02Z","7caaa3b2043abd80f4f02b4d8574b99c1c07886b","2026-08-20T15:29:17Z","188ead804c1a554c127a43fcde75e3b6f90c85d9","2026-08-20T15:34:17Z","664f0cf91cf2e9b7d4b72c1827c4c78c227ebbf4","2026-08-20T15:36:16Z"),
 (6,"STEWARD",51,"steward-od-5","2026-08-20T15:39:17Z","dd703e7d6ad569c1d674730204f87302fb97a3fa","2026-08-20T15:48:22Z","b526e09ac16a384edb6d9c20f3589ff4059b0ed9","2026-08-20T15:49:32Z","7907eecc54e778479da6b8b3118b7784f5c8f1f3","2026-08-20T15:53:00Z"),
 (7,"ORACLE",52,"oracle-20260820155617","2026-08-20T15:56:18Z","29f4176e9f67571d42191e8eb67b927c9c60b488","2026-08-20T16:00:45Z","4a9f1b6c58f36d2413ea0212a0fb44285fca8706","2026-08-20T16:02:00Z","fc3de44f82ab5ec88c330468fb624a4c942027ac","2026-08-20T16:03:59Z"),
 (8,"STEWARD",53,"steward-od-8","2026-08-20T16:05:51Z","9b44617fc38d8feeeaa6cc72fb036acaa2c3fe3a","2026-08-20T16:12:22Z","fd4dbf0deb5aefd1628cc478cb33b56f428e9973","2026-08-20T16:16:42Z","3b7130a89b14000e255f0190560c6c93ba231ade","2026-08-20T16:18:26Z"),
 (9,"PLAN",54,"plan-20260820162018","2026-08-20T16:20:19Z","8987d9705a3a5fab71301bbc72db29b5d9b768f0","2026-08-20T16:28:08Z","2b2b7f6a8341f1e2fe0a3d3aaf34e00fb961f5cc","2026-08-20T16:30:17Z","3fc6bb401e4c1c51e3dadfd023fe3c31241c71a8","2026-08-20T16:32:19Z"),
 (10,"PLAN",55,"plan-20260820163359","2026-08-20T16:34:00Z","59788d228cf29505ba1668913d15ce1e4dfda969","2026-08-20T16:36:18Z","91bb13d2e74406a7e0adf3c928906a1a4f6fd3f7","2026-08-20T16:39:22Z","ee87bb4ef51418064f5671540f8852a165c8e768","2026-08-20T16:41:35Z"),
 (11,"ORACLE",56,"oracle-20260820164325","2026-08-20T16:43:26Z","cd6134aa0964fa12ab201988fe562d08308325e2","2026-08-20T16:48:24Z","be8f68764d8635aea46049a984142c83d4b35595","2026-08-20T16:53:47Z","57e0504f61f0f05621a0b38413241734f1553760","2026-08-20T16:55:56Z"),
]
web_run_md = "docs/runs/20260820T130509Z/run.md"
web_rows = {}
for i, ln in enumerate(read("rw", web_run_md), 1):
    m = re.match(r'^\| (\d+) \| (\w+) \| (.*) \| #(\d+) \| (.*) \|\s*$', ln)
    if m: web_rows[int(m.group(1))] = (i, m.group(2), m.group(3).strip(), int(m.group(4)), m.group(5).strip())

for (it, phase, pr, wid, wts, csha, cts, hsha, hts, msha, mts) in WEB_CHAIN:
    row = web_rows.get(it)
    if row is None:
        NOTES.append(f"run/web summary table has no row for iteration {it}")
        line, result, mergecol = None, None, None
    else:
        line, rphase, result, rpr, mergecol = row
        if rphase != phase or rpr != pr:
            NOTES.append(f"run/web row {it}: table says {rphase}/#{rpr}, chain says {phase}/#{pr}")
    ev(lane="web", round="final", run_id="20260820T130509Z", event_class="iteration_summary",
       iteration=it, phase=phase, pr_number=pr, worker_id=wid,
       worker_role=wid.split("-")[0], engine="claude",
       ts_utc=wts, ts_precision="second",
       ts_source="worker_log_header (derived — run/web run.md has no timestamped event lines)",
       commit_sha=csha, pr_request_commit=hsha, merge_commit_sha=msha, merge_ts_utc=mts,
       actor="driver", ids=ids_in(result or ""),
       source_ref=TREE["rw"], source_path=web_run_md, source_line=line,
       evidence_tier="C", raw=(result if result else None), verdict=None,
       notes=f"run/web run.md is prose; this row is its only structure. Times derived: "
             f"dispatch {wts} from the worker-log header, content commit {cts}, "
             f"handshake {hts}, merge {mts} from commit dates. "
             f"Table's merge-vs-review column: {mergecol!r}")

# the twelfth web worker log: a dispatch with no commit, no PR, no table row
ev(lane="web", round="final", run_id="20260820T130509Z",
   event_class="dispatch_without_outcome", iteration=None, phase="ORACLE",
   worker_id="oracle-20260820134915", worker_role="oracle", engine="claude",
   ts_utc="2026-08-20T13:49:16Z", ts_precision="second", ts_source="worker_log_header",
   actor="spawn-worker.sh", branch="worker/oracle-20260820134915", base_branch="run/web",
   base_sha="6c6e769e990b6d7f2b01f2671d08aa925d04c525",
   commit_sha=None, pr_number=None,
   source_ref=TREE["rw"],
   source_path="docs/runs/20260820T130509Z/workers/oracle-20260820134915.log",
   source_line=3, evidence_tier="B",
   raw="You've hit your session limit · resets 3:20pm (UTC)",
   notes="RECONCILIATION: 12 worker logs, 11 table rows. This log has no commit, no pull "
         "request and no row. commit_sha and pr_number are null because no commit or pull "
         "request exists — it is invisible to a git-only walk. Gap to the next dispatch "
         "(oracle-20260820152400 at 2026-08-20T15:24:02Z) is 1h34m46s by log headers; the "
         "run report states 1h31m.")

# =====================================================================
# PASS 13 — salvaged web run reports (rounds the lane branch never landed)
# =====================================================================
SALVAGE_RUNS = [
    ("test-kit/reports/salvage/run-20260819T231559Z/run.md", "4",   "20260819T231559Z"),
    ("test-kit/reports/salvage/run-20260819T233920Z/run.md", "2.1", "20260819T233920Z"),
    ("test-kit/reports/salvage/run-20260820T013038Z/run.md", "3",   "20260820T013038Z"),
    ("test-kit/reports/salvage/run-20260820T022911Z/run.md", "3.1", "20260820T022911Z"),
]
for path, rnd, run_id in SALVAGE_RUNS:
    lines = read("tw", path)
    started = stopped = None
    for i, ln in enumerate(lines, 1):
        m = re.match(r'^- Started: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?)Z\s*$', ln)
        if m:
            started = m.group(1)
            ts, prec = mk_ts(started[:10], started[11:])
            ev(lane="web", round=rnd, run_id=run_id, event_class="run_started", ts_utc=ts,
               ts_precision=prec, ts_source="run_report_header", actor="driver",
               source_ref=TREE["tw"], source_path=path, source_line=i, evidence_tier="C",
               raw=ln, notes="salvaged run report from an orphaned branch; run/web never "
                             "carried this round")
        m = re.match(r'^- Stopped: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?)Z(.*)$', ln)
        if m:
            stopped = m.group(1)
            ts, prec = mk_ts(stopped[:10], stopped[11:])
            ev(lane="web", round=rnd, run_id=run_id, event_class="run_stopped", ts_utc=ts,
               ts_precision=prec, ts_source="run_report_header", actor="driver",
               source_ref=TREE["tw"], source_path=path, source_line=i, evidence_tier="C",
               raw=ln, notes="salvaged run report" + (m.group(3) or ""))
        m = re.match(r'^\| (\d+|—) \| (\w+) \| (.*) \|\s*$', ln)
        if m and m.group(2) in ("ORACLE","STEWARD","PLAN","WAIT","open","setup","ORCHESTRATE"):
            ev(lane="web", round=rnd, run_id=run_id, event_class="run_event",
               phase=m.group(2).upper() if m.group(2).isupper() else None,
               iteration=int(m.group(1)) if m.group(1).isdigit() else None,
               ts_utc=None, ts_source=None, actor="driver", ids=ids_in(m.group(3)),
               pr_number=(int(re.search(r'PR \*{0,2}#(\d+)', m.group(3)).group(1))
                          if re.search(r'PR \*{0,2}#(\d+)', m.group(3)) else None),
               source_ref=TREE["tw"], source_path=path, source_line=i, evidence_tier="C",
               raw=ln[:300],
               notes="salvaged web run report table row; the web frontend emits no "
                     "timestamped event lines, and this table carries no time column")
    if started is None:
        NOTES.append(f"salvaged run report without a Started header: {path}")

# salvage index itself
ev(lane="web", round="3.4", event_class="branch_salvage",
   ts_utc="2026-08-20T12:01:08Z", ts_precision="second", ts_source="commit_author_date",
   actor="Claude", commit_sha="10edb72de244e66565894aad0c953217b69af9c6",
   source_ref=TREE["tw"], source_path="test-kit/reports/salvage/README.md", source_line=1,
   evidence_tier="C",
   raw="Salvage — six orphaned web-lane branches, preserved here",
   notes="six branches copied onto the ledger: 4 run-evidence + 2 oracle branches; "
         "a hosted session cannot delete a ref (403), so they remain stranded")
ev(lane="web", round="3.4", event_class="ledger_duplicate_content",
   ts_utc="2026-08-20T12:06:08Z", ts_precision="second", ts_source="commit_committer_date",
   actor="Claude", commit_sha="017e5d112c6349205797c029fb61488a0bd47150",
   source_ref=TREE["tw"], source_path="(git)", source_line=None, evidence_tier="D",
   raw="Merge remote-tracking branch 'origin/chore/test-report-web' into chore/test-report-web",
   notes="F36: two agents wrote chore/test-report-web from the same parent 1507714 — "
         "10edb72 (12:01:08Z, salvage/) and 23d6870 (12:05:34Z, web-unlanded/). The merge "
         "017e5d1 carried BOTH copies; fabb516 (12:06:49Z) deleted web-unlanded/. "
         "Duplicated content is flagged here, not de-duplicated: the two copies of "
         "worker-oracle-20260820022922.log differ by one redaction line.")

# =====================================================================
# PASS 14 — known unrecoverables, recorded as events
# =====================================================================
for lane, rnd, wid, ln_ in [("local", "3.6", "steward-od-1", 
        "the steward worker (steward-od-1) failed with exit code 2 — its engine did not "
        "finish — see .claude/orchestration-logs/steward-od-1.log"),
     ("local", "3.6", "steward-od-1",
        "the steward worker (steward-od-1) failed with exit code 3 — its engine did not "
        "finish — see .claude/orchestration-logs/steward-od-1.log")]:
    ev(lane=lane, round=rnd, run_id="20260820T130332Z", event_class="evidence_unrecoverable",
       ts_utc=None, ts_source=None, actor="driver", worker_id=wid, worker_role="steward",
       source_ref=TREE["rl"], source_path=".claude/orchestration-logs/steward-od-1.log",
       source_line=None, file_class="other", evidence_tier="A", raw=ln_,
       notes="KNOWN UNRECOVERABLE: .claude/orchestration-logs/ is gitignored and the "
             "machine that held it is gone. Recorded, not chased.")

# =====================================================================
# OUTPUT
# =====================================================================
ROUND_ORDER = {"setup":0, "2.0":1, "2.1":2, "2.2":3, "3":4, "3.1":5, "3.2":6, "3.3":7,
               "3.4":8, "3.5":9, "3.6":10, "4":0.5, "final":11, None:99}
EVENTS.sort(key=lambda r: (r["lane"] or "~",
                           ROUND_ORDER.get(r["round"], 98),
                           r["ts_utc"] is None, r["ts_utc"] or "",
                           r["source_path"] or "", r["source_line"] or 0))
counters = defaultdict(int)
for n, r in enumerate(EVENTS, 1):
    r["event_id"] = f"{r['lane']}:{n:04d}"

with open(os.path.join(OUT, "events.jsonl"), "w", encoding="utf-8") as fh:
    for r in EVENTS:
        fh.write(json.dumps(r, ensure_ascii=False, sort_keys=False) + "\n")

# ---- coverage counters
by_lane_round_class = defaultdict(lambda: defaultdict(int))
by_lane_round_phase = defaultdict(lambda: defaultdict(int))
by_lane_round_tier  = defaultdict(lambda: defaultdict(int))
nulls               = defaultdict(lambda: defaultdict(int))
EXPECTED_NULLABLE = ["ts_utc", "iteration", "phase", "pr_number", "commit_sha",
                     "worker_id", "exit_code", "verdict", "run_id", "round"]
for r in EVENTS:
    k = (r["lane"], r["round"])
    by_lane_round_class[k][r["event_class"]] += 1
    by_lane_round_phase[k][r["phase"] or "(none)"] += 1
    by_lane_round_tier[k][r["evidence_tier"] or "(none)"] += 1
    for f in EXPECTED_NULLABLE:
        if r.get(f) is None: nulls[f][r["event_class"]] += 1

summary = dict(
    total=len(EVENTS),
    by_lane_round_class={f"{a}|{b}": dict(v) for (a, b), v in by_lane_round_class.items()},
    by_lane_round_phase={f"{a}|{b}": dict(v) for (a, b), v in by_lane_round_phase.items()},
    by_lane_round_tier={f"{a}|{b}": dict(v) for (a, b), v in by_lane_round_tier.items()},
    nulls={f: dict(v) for f, v in nulls.items()},
    unparsed=[dict(lane=l, ref=r, path=p, line=n, raw=x) for (l, r, p, n, x) in UNPARSED],
    notes=NOTES,
    commit_stats=COMMIT_STATS,
    review_stats={f"{a}|{b}": v for (a, b), v in REVIEW_STATS.items()},
    worker_headers={f"{a}|{b}|{c}": v for (a, b, c), v in worker_header_count.items()},
    id_index={f"{a}:{b}": v for (a, b), v in sorted(ID_INDEX.items())},
)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "summary.json"),
          "w", encoding="utf-8") as fh:
    json.dump(summary, fh, indent=1, ensure_ascii=False, default=str)

print("events:", len(EVENTS))
print("unparsed driver lines:", len(UNPARSED))
print("notes:", len(NOTES))
