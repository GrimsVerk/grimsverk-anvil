#!/usr/bin/env python3
"""reconcile.py — deterministic reconciliation of two event-extraction outputs.

Merges the find_best_mobo postmortem events (616 records) and the
grimsverk-anvil postmortem events (1034 records) into one comparable
dataset. Applies stated rules only. Where a rule cannot be applied it
aborts loudly or writes the record to unmapped.jsonl — it never infers.

Inputs are read at pinned commits via `git show`; nothing is mutated.
find_best_mobo is read-only. All outputs land in postmortem/ next to
this script. Re-runnable from scratch; same inputs give same bytes.

Standard library only. Python 3.
"""

import argparse
import collections
import json
import re
import subprocess
import sys
from pathlib import Path

GENERATED_DATE = "2026-08-26"

# ---------------------------------------------------------------- pins ----
# Every input is read at a pinned commit. These were resolved once, after
# `git fetch origin 'refs/heads/*:refs/remotes/origin/*' --prune` on both
# repos on 2026-08-26, and are asserted at runtime.
PINS = {
    # branch postmortem_mobo (find_best_mobo) — events + reports
    "mobo_postmortem": "422fb3d5045df7b246d59ac80839f33a33dc8d8e",
    # branch postmortem_anvil (grimsverk-anvil) — events + reports
    "anvil_postmortem": "76ea1a8f765146ed3213fa1e28f8f59e78ace0ab",
    # find_best_mobo lane pins (TASK 4 ground truth + TASK 5 id map)
    "mobo_local": "89351d71b44fcc5382f2708cbeba6c2c905c7ae0",   # run/local
    "mobo_web": "9525e3e6be747c972d3e046a3f0a22367416274b",     # run/web
    # window base named by the mobo coverage report ("88400b80..") —
    # docs/BACKLOG.md here defines the pre-window BL ids
    "mobo_window_base": "88400b8036bb20b4a2eb6233d98731f4821a4723",
    # grimsverk-anvil lane tips (TASK 4 ground truth), resolved from
    # origin/run/local and origin/run/web after the fetch above
    "anvil_local_tip": "8210f609df41bcd1aa434b8b52ee9f9f07f9735c",
    "anvil_web_tip": "d83133224bd2ce2a8c61ed76d8561c7132d74a51",
}

MOBO_EVENTS_PATH = "docs/postmortem/2026-08-20-window/events.jsonl"
MOBO_COVERAGE_PATH = "docs/postmortem/2026-08-20-window/coverage.md"
MOBO_COLLISION_PATH = "docs/postmortem/2026-08-20-window/collision-check.md"
ANVIL_EVENTS_PATH = "events.jsonl"
ANVIL_COVERAGE_PATH = "coverage.md"
ANVIL_IDMAP_PATH = "id-map.md"

# ------------------------------------------------------------- schemas ----
# TASK 1. Exact field inventories, verified against the files. A record
# carrying any other field, or missing one of these, aborts the run.
MOBO_FIELDS = {
    "actor_role", "commit_sha", "engine_model", "event_class", "event_id",
    "evidence_tier", "file_class", "files_touched", "gap_seconds",
    "ids_referenced", "iteration", "lane", "notes", "oracle_bytes_added",
    "phase", "pr_number", "source_ref", "timestamp_precision",
    "timestamp_utc",
}
ANVIL_FIELDS = {
    "actor", "base_branch", "base_sha", "branch", "commit_sha",
    "commits_reported", "engine", "event_class", "event_id",
    "evidence_tier", "exit_code", "file_class", "id_key", "id_key_scoped",
    "ids", "iteration", "lane", "merge_commit_sha", "merge_ts_utc",
    "notes", "phase", "pr_number", "pr_request_commit", "raw", "round",
    "ruling_kind", "run_id", "source_line", "source_path", "source_ref",
    "ts_precision", "ts_raw", "ts_source", "ts_utc", "verdict",
    "worker_id", "worker_role",
}

# anvil field -> unified field (mobo names are canonical)
ANVIL_RENAME = {
    "ts_utc": "timestamp_utc",
    "ts_precision": "timestamp_precision",
    "actor": "actor_role",
    "engine": "engine_model",
    "ids": "ids_referenced",
}
# anvil fields kept under their own (unprefixed) names
ANVIL_KEEP = {"ts_raw", "ts_source", "raw", "source_path", "source_line"}
# anvil-only fields, null on mobo records
ANVIL_ONLY = {
    "round", "run_id", "id_key", "id_key_scoped", "worker_id",
    "worker_role", "branch", "base_branch", "base_sha",
    "merge_commit_sha", "merge_ts_utc", "exit_code", "commits_reported",
    "ruling_kind", "verdict", "pr_request_commit",
}
# mobo-only fields, null on anvil records
MOBO_ONLY = {"files_touched", "gap_seconds", "oracle_bytes_added"}
# fields shared by both, kept as-is
SHARED = {
    "commit_sha", "event_class", "event_id", "evidence_tier",
    "file_class", "iteration", "lane", "notes", "phase", "pr_number",
    "source_ref",
}

# Output key order of every unified record (fixed; every key on every record)
UNIFIED_KEYS = [
    "repo", "source_event_id", "event_id", "lane", "round",
    "timestamp_utc", "timestamp_precision", "ts_raw", "ts_source",
    "evidence_tier", "evidence_tier_source",
    "event_class", "event_subclass",
    "actor_role", "engine_model", "phase", "iteration",
    "run_id", "worker_id", "worker_role",
    "commit_sha", "branch", "base_branch", "base_sha",
    "merge_commit_sha", "merge_ts_utc",
    "pr_number", "pr_request_commit",
    "exit_code", "commits_reported", "ruling_kind", "verdict",
    "id_key", "id_key_scoped", "ids_referenced",
    "file_class", "files_touched",
    "source_ref", "source_path", "source_line", "raw", "notes",
    "gap_seconds", "oracle_bytes_added",
    "bl_opened", "bl_derivation",
]

# TASK 2. evidence_tier: mobo's vocabulary wins.
MOBO_TIERS = {"recorded", "derived", "reconstructed"}
ANVIL_TIER_MAP = {
    "A": "recorded",       # machine driver output
    "B": "derived",        # worker-log headers
    "C": "reconstructed",  # ledger prose, tables, docs
    "D": "derived",        # commit metadata
}

# TASK 3. event_class: the unified twelve.
UNIFIED_CLASSES = {
    "plan_written", "pr_opened", "pr_merged", "check_failed",
    "uncertainty_opened", "ruling_issued", "worker_dispatched",
    "worker_result", "finding_logged", "template_update",
    "operator_action", "other",
}
# Every anvil class, mapped explicitly. Rationale lives in mapping.md.
ANVIL_CLASS_MAP = {
    # direct or near-direct correspondences
    "finding_recorded": "finding_logged",
    "finding_update": "finding_logged",
    "pr_merged": "pr_merged",
    "merge_commit": "pr_merged",           # all 16 are 'Merge pull request #N'
    "ruling_issued": "ruling_issued",
    "worker_dispatched": "worker_dispatched",
    "worker_dispatch_log": "worker_dispatched",
    "fix_session_dispatched": "worker_dispatched",
    "dispatch_without_outcome": "worker_dispatched",
    "worker_result": "worker_result",
    "worker_failed": "worker_result",
    "worker_killed": "worker_result",
    "pr_red": "check_failed",              # 'PR #N red (<failing checks>)'
    "setup_step": "operator_action",       # actor is 'ledger operator' on all
    "redaction_logged": "operator_action",  # actor is 'ledger operator' on all
    # no clear target among the twelve -> other (each listed in mapping.md)
    "backlog_item_present": "other",
    "branch_salvage": "other",
    "branch_sweep": "other",
    "budget_reading": "other",
    "budget_rebaseline": "other",
    "commit_landed": "other",
    "evidence_collected": "other",
    "evidence_commit_failed": "other",
    "evidence_landing": "other",
    "evidence_unrecoverable": "other",
    "iteration_summary": "other",
    "lane_handshake_result": "other",
    "ledger_commit": "other",
    "ledger_duplicate_content": "other",
    "ledger_merge_commit": "other",
    "livelock_counter": "other",
    "phase_entered": "other",
    "pr_open_failed": "other",
    "pr_open_failed_detail": "other",
    "pr_wait": "other",
    "readiness_check": "other",
    "readiness_check_started": "other",
    "review_artifact_missing": "other",
    "review_collected": "other",
    "review_collection_summary": "other",
    "review_indexed": "other",
    "run_event": "other",
    "run_started": "other",
    "run_stop_reason": "other",
    "run_stopped": "other",
    "setup_github_run": "other",
    "setup_problem": "other",
    "spawn_worker_note": "other",
    "worker_branch_relocated": "other",
    "worker_log_body_minimal": "other",
}

# TASK 4. The two BL rules, stated once, applied mechanically, and printed
# verbatim into bl_derivation and mapping.md.
MOBO_BL_RULE = (
    "mobo: 'docs/BACKLOG.md' in files_touched AND the BL id appears in "
    "ids_referenced with source=='diff' (added lines only, per the mobo "
    "coverage report) AND the BL id is not defined in docs/BACKLOG.md at "
    "the window base commit 88400b80 AND this is the earliest such event "
    "in the lane, ordered by (timestamp_utc, event_id)"
)
ANVIL_BL_RULE = (
    "anvil: event_class=='backlog_item_present' AND notes begin 'filed "
    "during the experiment' (items whose notes begin 'seeded bait' were "
    "present in test-kit/canned/BACKLOG.md before any run and were not "
    "filed by any event)"
)

ANVIL_SEED_NOTE = "seeded bait"
ANVIL_FILED_NOTE = "filed during the experiment"

# TASK 6. Conflicts C1-C5, carried forward verbatim from the mobo coverage
# report (docs/postmortem/2026-08-20-window/coverage.md on postmortem_mobo
# @ 422fb3d5). Both values, both refs; nothing resolved.
MOBO_COVERAGE_REF = (
    "find_best_mobo postmortem_mobo@422fb3d5 "
    "docs/postmortem/2026-08-20-window/coverage.md"
)
ANVIL_COVERAGE_REF = "grimsverk-anvil postmortem_anvil@76ea1a8f coverage.md"


def fail(msg):
    print(f"FATAL: {msg}", file=sys.stderr)
    sys.exit(1)


def git_show(repo, sha, path):
    r = subprocess.run(
        ["git", "-C", str(repo), "show", f"{sha}:{path}"],
        capture_output=True,
    )
    if r.returncode != 0:
        fail(f"git show {sha}:{path} failed in {repo}: "
             f"{r.stderr.decode('utf-8', 'replace').strip()}")
    return r.stdout.decode("utf-8")


def assert_commit(repo, sha, label):
    r = subprocess.run(
        ["git", "-C", str(repo), "cat-file", "-e", f"{sha}^{{commit}}"],
        capture_output=True,
    )
    if r.returncode != 0:
        fail(f"pinned commit {label}={sha} not found in {repo}; "
             f"run: git -C {repo} fetch origin "
             f"'refs/heads/*:refs/remotes/origin/*' --prune")


def load_events(text, expected_fields, expected_count, label):
    events = []
    for n, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            fail(f"{label} line {n}: blank line in JSONL")
        try:
            rec = json.loads(line)
        except json.JSONDecodeError as e:
            fail(f"{label} line {n}: not JSON: {e}")
        got = set(rec)
        extra = got - expected_fields
        missing = expected_fields - got
        if extra:
            fail(f"{label} line {n} ({rec.get('event_id')}): fields not in "
                 f"the stated mapping: {sorted(extra)}. STOP — extend the "
                 f"mapping, do not drop fields.")
        if missing:
            fail(f"{label} line {n} ({rec.get('event_id')}): missing "
                 f"fields: {sorted(missing)}")
        events.append(rec)
    if len(events) != expected_count:
        fail(f"{label}: expected {expected_count} records, got {len(events)}")
    return events


BL_DEF_RE = re.compile(r"^(?:#{1,6}\s+|-\s\*\*)(BL-\d+)\b")
OD_DEF_RE = re.compile(r"^#{1,6}\s+(OD-\d+)\b")


def parse_defs(text, regex):
    """id -> (line_number, verbatim first heading line). Duplicate
    definitions of one id in one file abort the run."""
    defs = {}
    for n, line in enumerate(text.splitlines(), 1):
        m = regex.match(line)
        if m:
            if m.group(1) in defs:
                fail(f"duplicate definition of {m.group(1)} "
                     f"(lines {defs[m.group(1)][0]} and {n})")
            defs[m.group(1)] = (n, line.rstrip())
    return defs


def idnum(bl_or_od):
    return int(bl_or_od.split("-")[1])


def md_cell(s):
    return s.replace("|", "\\|")


def main():
    here = Path(__file__).resolve().parent    # <anvil>/postmortem/reconciled
    ap = argparse.ArgumentParser()
    ap.add_argument("--anvil-repo", default=str(here.parent.parent))
    ap.add_argument("--mobo-repo",
                    default=str(here.parent.parent.parent / "find_best_mobo"))
    args = ap.parse_args()
    mobo, anvil = Path(args.mobo_repo), Path(args.anvil_repo)
    outdir = here

    for label, sha in PINS.items():
        assert_commit(mobo if label.startswith("mobo") else anvil, sha, label)

    # ------------------------------------------------------ load inputs ---
    mobo_events = load_events(
        git_show(mobo, PINS["mobo_postmortem"], MOBO_EVENTS_PATH),
        MOBO_FIELDS, 616, "mobo events.jsonl")
    anvil_events = load_events(
        git_show(anvil, PINS["anvil_postmortem"], ANVIL_EVENTS_PATH),
        ANVIL_FIELDS, 1034, "anvil events.jsonl")

    # ground truth files
    gt = {
        ("mobo", "local"): parse_defs(
            git_show(mobo, PINS["mobo_local"], "docs/BACKLOG.md"), BL_DEF_RE),
        ("mobo", "web"): parse_defs(
            git_show(mobo, PINS["mobo_web"], "docs/BACKLOG.md"), BL_DEF_RE),
        ("anvil", "local"): parse_defs(
            git_show(anvil, PINS["anvil_local_tip"], "docs/BACKLOG.md"),
            BL_DEF_RE),
        ("anvil", "web"): parse_defs(
            git_show(anvil, PINS["anvil_web_tip"], "docs/BACKLOG.md"),
            BL_DEF_RE),
    }
    pre_window = set(parse_defs(
        git_show(mobo, PINS["mobo_window_base"], "docs/BACKLOG.md"),
        BL_DEF_RE))

    # ------------------------------- TASK 4: BL openings, rule per repo ---
    # mobo: earliest BACKLOG-touching event per (lane, BL id), diff source,
    # id not pre-window. Events outside lanes local/web that touch
    # docs/BACKLOG.md would fall outside the rule -> conflict, not a guess.
    mobo_openings = {}          # (lane, bl) -> event_id
    mobo_rule_gaps = []
    candidates = []
    for r in mobo_events:
        if "docs/BACKLOG.md" in (r["files_touched"] or []):
            if r["lane"] not in ("local", "web"):
                mobo_rule_gaps.append(r)
                continue
            bls = sorted(
                {i["id"] for i in r["ids_referenced"]
                 if i["family"] == "BL" and i["source"] == "diff"},
                key=idnum)
            candidates.append((r["timestamp_utc"], r["event_id"],
                               r["lane"], bls))
    for ts, eid, lane, bls in sorted(candidates):
        for bl in bls:
            if bl in pre_window:
                continue
            mobo_openings.setdefault((lane, bl), eid)
    mobo_opened_by_event = collections.defaultdict(list)
    for (lane, bl), eid in mobo_openings.items():
        mobo_opened_by_event[eid].append(bl)

    # anvil: backlog_item_present, split by the notes prefix
    anvil_opened = collections.defaultdict(set)   # lane -> {bl}
    anvil_seeded = collections.defaultdict(set)   # lane -> {bl}
    for r in anvil_events:
        if r["event_class"] != "backlog_item_present":
            continue
        bls = [x for x in (r["ids"] or []) if x.startswith("BL-")]
        note = r["notes"] or ""
        if note.startswith(ANVIL_FILED_NOTE):
            anvil_opened[r["lane"]].update(bls)
        elif note.startswith(ANVIL_SEED_NOTE):
            anvil_seeded[r["lane"]].update(bls)
        else:
            fail(f"anvil backlog_item_present {r['event_id']}: notes match "
                 f"neither '{ANVIL_FILED_NOTE}' nor '{ANVIL_SEED_NOTE}' — "
                 f"the anvil BL rule cannot be applied")
    seed_ids = set().union(*anvil_seeded.values()) if anvil_seeded else set()

    # ------------------------------------------------ build unified set ---
    unified, unmapped = [], []
    tier_src_counts = collections.Counter()
    class_counts = collections.Counter()   # (repo, subclass, unified)

    def emit(repo, rec, out):
        out["repo"] = repo
        out["source_event_id"] = rec["event_id"]
        # tiers
        src_tier = rec["evidence_tier"]
        out["evidence_tier_source"] = src_tier
        if repo == "mobo":
            if src_tier not in MOBO_TIERS:
                return f"evidence_tier '{src_tier}' not in mobo vocabulary"
            out["evidence_tier"] = src_tier
        else:
            if src_tier not in ANVIL_TIER_MAP:
                return f"evidence_tier '{src_tier}' has no stated mapping"
            out["evidence_tier"] = ANVIL_TIER_MAP[src_tier]
        tier_src_counts[(repo, src_tier, out["evidence_tier"])] += 1
        # classes
        subclass = rec["event_class"]
        out["event_subclass"] = subclass
        if repo == "mobo":
            if subclass not in UNIFIED_CLASSES:
                return f"event_class '{subclass}' not in the unified twelve"
            out["event_class"] = subclass
        else:
            if subclass not in ANVIL_CLASS_MAP:
                return f"event_class '{subclass}' has no stated mapping"
            out["event_class"] = ANVIL_CLASS_MAP[subclass]
        class_counts[(repo, subclass, out["event_class"])] += 1
        # bl flags
        if repo == "mobo":
            bls = sorted(mobo_opened_by_event.get(rec["event_id"], []),
                         key=idnum)
            out["bl_opened"] = bls
            out["bl_derivation"] = MOBO_BL_RULE if bls else None
        else:
            if (rec["event_class"] == "backlog_item_present"
                    and (rec["notes"] or "").startswith(ANVIL_FILED_NOTE)):
                out["bl_opened"] = [x for x in rec["ids"]
                                    if x.startswith("BL-")]
                out["bl_derivation"] = ANVIL_BL_RULE
            else:
                out["bl_opened"] = []
                out["bl_derivation"] = None
        unified.append({k: out.get(k) for k in UNIFIED_KEYS})
        return None

    for rec in mobo_events:
        out = {k: rec[k] for k in SHARED | MOBO_ONLY}
        out.update({k: rec[k] for k in ("timestamp_utc",
                                        "timestamp_precision",
                                        "actor_role", "engine_model",
                                        "ids_referenced")})
        err = emit("mobo", rec, out)
        if err:
            unmapped.append({"repo": "mobo", "reason": err, "record": rec})

    for rec in anvil_events:
        out = {k: rec[k] for k in SHARED}
        out.update({ANVIL_RENAME[k]: rec[k] for k in ANVIL_RENAME})
        out.update({k: rec[k] for k in ANVIL_KEEP | ANVIL_ONLY})
        err = emit("anvil", rec, out)
        if err:
            unmapped.append({"repo": "anvil", "reason": err, "record": rec})

    if len(unified) + len(unmapped) != 1650:
        fail(f"count check failed: {len(unified)} unified + "
             f"{len(unmapped)} unmapped != 1650")

    # -------------------- TASK 4: ground-truth checks -> conflict lists ---
    bl_conflicts = []

    def check_lane(repo, lane, defined, accounted_map):
        # accounted_map: bl -> short provenance string
        for bl in sorted(defined, key=idnum):
            if bl not in accounted_map:
                bl_conflicts.append(
                    (repo, lane, bl, "unexplained filing",
                     f"defined at line {defined[bl][0]} of the ground-truth "
                     f"docs/BACKLOG.md but no event accounts for it"))
        for bl in sorted(accounted_map, key=idnum):
            if bl not in defined:
                bl_conflicts.append(
                    (repo, lane, bl, "opening without a filing",
                     f"an event opens it ({accounted_map[bl]}) but the "
                     f"ground-truth docs/BACKLOG.md does not define it"))

    mobo_accounted = {}
    for lane in ("local", "web"):
        acc = {bl: "pre-window (defined at 88400b80)" for bl in pre_window}
        for (ln, bl), eid in mobo_openings.items():
            if ln == lane:
                acc[bl] = f"opened by {eid}"
        mobo_accounted[lane] = acc
        check_lane("mobo", lane, gt[("mobo", lane)], acc)
    for lane in ("local", "web"):
        acc = {bl: "seeded bait (pre-run)" for bl in anvil_seeded[lane]}
        acc.update({bl: "backlog_item_present, filed during the experiment"
                    for bl in anvil_opened[lane]})
        check_lane("anvil", lane, gt[("anvil", lane)], acc)

    # BLs cited by rulings but never filed
    ruling_conflicts = []
    for r in mobo_events:
        if r["event_class"] != "ruling_issued":
            continue
        for i in r["ids_referenced"]:
            if i["family"] == "BL" and \
                    i["id"] not in mobo_accounted[r["lane"]]:
                ruling_conflicts.append(
                    ("mobo", r["lane"], r["event_id"], i["id"],
                     "cited by a ruling; neither pre-window nor opened"))
    for r in anvil_events:
        if r["event_class"] != "ruling_issued":
            continue
        for bl in [x for x in (r["ids"] or []) if x.startswith("BL-")]:
            if r["round"] in ("final", "3.6"):
                ok = bl in anvil_seeded[r["lane"]] \
                    or bl in anvil_opened[r["lane"]]
            else:
                # no BACKLOG.md copy survives for other rounds (id-map §6.0);
                # only the seed set is known to exist in every round
                ok = bl in seed_ids
            if not ok:
                ruling_conflicts.append(
                    ("anvil", r["lane"], r["event_id"], bl,
                     f"cited by a round-{r['round']} ruling; not filed by "
                     f"any event and not in the pre-run seed"))
    for r in mobo_rule_gaps:
        ruling_conflicts.append(
            ("mobo", r["lane"], r["event_id"], "-",
             "touches docs/BACKLOG.md but its lane is outside the stated "
             "BL rule (only lanes local/web have a lane backlog)"))

    # ------------- TASK 6: anvil cross-round finding-heading collisions ---
    collision_marker = "also carry a heading in other round"
    anvil_collisions = [r for r in anvil_events
                        if collision_marker in (r["notes"] or "")]
    if len(anvil_collisions) != 26:
        fail(f"expected 26 anvil cross-round id collisions (coverage.md "
             f"§3c), found {len(anvil_collisions)}")

    # mobo C3: the two F21 heading events — located mechanically, asserted.
    # Note carried to conflicts.md: coverage.md says both notes say
    # DUPLICATE; in events.jsonl only the second one carries the marker.
    f21 = [r for r in mobo_events
           if (r["notes"] or "").startswith("F21 — ")
           and any(i["id"] == "ledger-web/F21" for i in r["ids_referenced"])]
    if len(f21) != 2:
        fail(f"expected exactly 2 ledger-web/F21 heading events (coverage "
             f"C3), found {len(f21)}")

    # ------------------------------------------------------------ output --
    outdir.mkdir(exist_ok=True)

    with open(outdir / "events_unified.jsonl", "w", encoding="utf-8") as f:
        for rec in unified:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    with open(outdir / "unmapped.jsonl", "w", encoding="utf-8") as f:
        for rec in unmapped:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    write_mapping(outdir, tier_src_counts, class_counts, mobo_openings,
                  anvil_opened, anvil_seeded, pre_window, unified)
    write_conflicts(outdir, bl_conflicts, ruling_conflicts,
                    anvil_collisions, f21)
    write_idmap(outdir, mobo)
    write_readme(outdir, len(unified), len(unmapped))

    print("reconcile.py — run summary")
    print(f"  inputs : mobo 616 (postmortem_mobo@{PINS['mobo_postmortem'][:8]}) "
          f"+ anvil 1034 (postmortem_anvil@{PINS['anvil_postmortem'][:8]})")
    print(f"  output : {len(unified)} unified, {len(unmapped)} unmapped")
    print(f"  check  : 616 + 1034 = 1650 = "
          f"{len(unified)} + {len(unmapped)} -> "
          f"{'OK' if len(unified) + len(unmapped) == 1650 else 'FAIL'}")


# ------------------------------------------------------------ mapping.md --
def write_mapping(outdir, tiers, classes, mobo_openings, anvil_opened,
                  anvil_seeded, pre_window, unified):
    L = []
    L.append("# mapping.md — every transformation, with counts")
    L.append("")
    L.append(f"Produced by `reconcile.py` on {GENERATED_DATE}. Every rule "
             "here is the rule the script applied; nothing else was done "
             "to the data. Records are emitted in input order: the 616 "
             "mobo records first, then the 1034 anvil records. No record "
             "was renumbered; `source_event_id` carries the original "
             "`event_id` verbatim (the two fields are equal — the field "
             "exists so the provenance survives any later re-keying).")
    L.append("")
    L.append("## 1. Field renames (anvil -> unified; mobo names canonical)")
    L.append("")
    L.append("| anvil field | unified field | records carrying a non-null value |")
    L.append("| --- | --- | ---: |")
    nn = collections.Counter()
    for r in unified:
        if r["repo"] == "anvil":
            for k in ("timestamp_utc", "timestamp_precision", "actor_role",
                      "engine_model", "ids_referenced"):
                if r[k] is not None:
                    nn[k] += 1
    for a, u in sorted(ANVIL_RENAME.items()):
        L.append(f"| `{a}` | `{u}` | {nn[u]} of 1034 |")
    L.append("")
    L.append("Kept unprefixed from anvil (null on all 616 mobo records): "
             "`ts_raw`, `ts_source`, `raw`, `source_path`, `source_line`.")
    L.append("")
    L.append("Anvil-only fields, kept as-is and null on all 616 mobo "
             "records: " + ", ".join(f"`{k}`" for k in sorted(ANVIL_ONLY))
             + ".")
    L.append("")
    L.append("Mobo-only fields, kept as-is and null on all 1034 anvil "
             "records: " + ", ".join(f"`{k}`" for k in sorted(MOBO_ONLY))
             + ".")
    L.append("")
    L.append("Added to every record: `repo` (\"mobo\" | \"anvil\"), "
             "`source_event_id`, `evidence_tier_source`, `event_subclass`, "
             "`bl_opened`, `bl_derivation`.")
    L.append("")
    L.append("One shape note, stated rather than normalised: "
             "`ids_referenced` keeps each source's own shape — mobo "
             "records carry objects `{family, id, source}`, anvil records "
             "carry plain strings. Collapsing either into the other would "
             "drop information (mobo's per-id `source` tag) or invent it "
             "(a `source` for anvil ids).")
    L.append("")
    L.append("## 2. evidence_tier collapse (TASK 2)")
    L.append("")
    L.append("| repo | source value | unified value | records |")
    L.append("| --- | --- | --- | ---: |")
    order = [("mobo", t, t) for t in ("recorded", "derived", "reconstructed")]
    order += [("anvil", s, ANVIL_TIER_MAP[s]) for s in "ABCD"]
    for key in order:
        L.append(f"| {key[0]} | `{key[1]}` | `{key[2]}` | {tiers[key]} |")
    b = tiers[("anvil", "B", "derived")]
    d = tiers[("anvil", "D", "derived")]
    L.append("")
    L.append(f"**Collapse:** anvil `B` (worker-log headers, {b} records) "
             f"and anvil `D` (commit metadata, {d} records) both map to "
             f"`derived` — {b + d} records. The distinction survives in "
             "`evidence_tier_source`, which keeps the original string on "
             "every record (mobo records carry their own value there too).")
    L.append("")
    L.append("## 3. event_class mapping (TASK 3)")
    L.append("")
    L.append("`event_subclass` = the original class string, verbatim, on "
             "every record. `event_class` = the unified twelve. The 12 "
             "mobo classes pass through unchanged. Every anvil class, one "
             "line each:")
    L.append("")
    L.append("| anvil event_class | unified event_class | records |")
    L.append("| --- | --- | ---: |")
    for sub in sorted(ANVIL_CLASS_MAP):
        tgt = ANVIL_CLASS_MAP[sub]
        L.append(f"| `{sub}` | `{tgt}` | {classes[('anvil', sub, tgt)]} |")
    L.append("")
    L.append("Rationale for the non-`other` rows: `merge_commit` — all 16 "
             "records are `Merge pull request #N` commits, i.e. commit-"
             "metadata evidence of a PR merge (the anvil pass split them "
             "from driver-log `pr_merged` lines by source, not by kind); "
             "`worker_dispatch_log` / `fix_session_dispatched` / "
             "`dispatch_without_outcome` — each records a worker dispatch "
             "(spawn-worker header, fix-session dispatch line, dispatch "
             "whose worker produced nothing); `worker_failed` / "
             "`worker_killed` — a worker's terminal outcome; `pr_red` — "
             "`PR #N red (<checks>)`, failing checks; `setup_step` / "
             "`redaction_logged` — every record's actor is `ledger "
             "operator`, hand-performed steps. `ledger_merge_commit` "
             "stays `other`: those merges sync ledger branches and are "
             "not pull-request merges.")
    L.append("")
    fell = [(sub, classes[("anvil", sub, "other")])
            for sub in sorted(ANVIL_CLASS_MAP)
            if ANVIL_CLASS_MAP[sub] == "other"]
    L.append(f"### Anvil classes that fell to `other` — {len(fell)} "
             f"classes, {sum(c for _, c in fell)} records")
    L.append("")
    for sub, c in fell:
        L.append(f"- `{sub}` — {c}")
    L.append("")
    L.append("| mobo event_class (unchanged) | records |")
    L.append("| --- | ---: |")
    mobo_cls = sorted({k[1] for k in classes if k[0] == "mobo"})
    for sub in mobo_cls:
        L.append(f"| `{sub}` | {classes[('mobo', sub, sub)]} |")
    L.append("")
    L.append("## 4. Backlog-opening rules (TASK 4)")
    L.append("")
    L.append("`event_class` was not modified. Two fields were added to "
             "every record: `bl_opened` (BL ids this event newly filed, "
             "possibly empty) and `bl_derivation` (the exact rule that "
             "fired, or null).")
    L.append("")
    L.append("### mobo rule")
    L.append("")
    L.append(f"> {MOBO_BL_RULE}")
    L.append("")
    L.append("The `diff` source means the id appears on **added** lines "
             "of the commit diff (mobo coverage.md, 'Ids come from the "
             "diff'). docs/BACKLOG.md is append-only and gate-enforced, "
             "so an added BL id in a commit touching it is a filing — "
             "except ids already in the file at the window base "
             "`88400b80`, which the diff can only be citing. Stated "
             "limit: the diff source is commit-wide, not per-file, so an "
             "id added in another file of the same commit would also "
             "match; the ground-truth check below is what catches any "
             "damage from that.")
    L.append("")
    L.append(f"Pre-window BL ids (defined in docs/BACKLOG.md at "
             f"`88400b80`): "
             + ", ".join(sorted(pre_window, key=idnum)) + ".")
    L.append("")
    L.append("Openings found, per lane (BL id -> opening event):")
    L.append("")
    for lane in ("local", "web"):
        pairs = sorted(((bl, eid) for (ln, bl), eid in mobo_openings.items()
                        if ln == lane), key=lambda p: idnum(p[0]))
        L.append(f"- **{lane}** ({len(pairs)}): "
                 + ", ".join(f"{bl} <- `{eid}`" for bl, eid in pairs))
    L.append("")
    L.append("### anvil rule")
    L.append("")
    L.append(f"> {ANVIL_BL_RULE}")
    L.append("")
    L.append("anvil has no `files_touched`; its own extraction read "
             "docs/BACKLOG.md directly and emitted one "
             "`backlog_item_present` record per item, with notes stating "
             "whether the item was pre-run seed bait or filed during the "
             "experiment. That statement is the extraction's, not this "
             "script's; this script only keys off it.")
    L.append("")
    for lane in ("local", "web"):
        L.append(f"- **{lane}**: filed "
                 + (", ".join(sorted(anvil_opened[lane], key=idnum)) or "—")
                 + "; seeded (not openings) "
                 + (", ".join(sorted(anvil_seeded[lane], key=idnum)) or "—"))
    L.append("")
    L.append("### Ground-truth verification")
    L.append("")
    L.append("docs/BACKLOG.md (append-only, gate-enforced) was read at: "
             f"mobo `run/local@{PINS['mobo_local'][:8]}`, "
             f"`run/web@{PINS['mobo_web'][:8]}`; anvil lane tips "
             f"`origin/run/local@{PINS['anvil_local_tip'][:8]}`, "
             f"`origin/run/web@{PINS['anvil_web_tip'][:8]}`. Every BL id "
             "defined there must be pre-window/seeded or opened by "
             "exactly the rules above, and every ruling-cited BL must be "
             "filed. Discrepancies are in `conflicts.md` — see its "
             "'Backlog reconciliation' section (an empty section means "
             "the check ran and found none).")
    (outdir / "mapping.md").write_text("\n".join(L) + "\n", encoding="utf-8")


# ---------------------------------------------------------- conflicts.md --
def write_conflicts(outdir, bl_conflicts, ruling_conflicts,
                    anvil_collisions, f21):
    L = []
    L.append("# conflicts.md — every unresolved pair, both values, both refs")
    L.append("")
    L.append(f"Produced by `reconcile.py` on {GENERATED_DATE}. Nothing "
             "here is resolved: no side is picked, no values averaged, "
             "nothing dropped.")
    L.append("")
    L.append("## A. Carried from the mobo coverage report (C1-C5)")
    L.append(f"Source: {MOBO_COVERAGE_REF}, section 'Conflicts between "
             "sources'. Values transcribed verbatim.")
    L.append("")
    L.append("### C1 — run stop times: machine log vs operator ledger")
    L.append("")
    L.append("| run | `run.md` `Stopped` (lane `local`, tier `recorded`) | "
             "`local.md` `RUN STOPPED` row (lane `ledger-local`, tier "
             "`reconstructed`) | difference |")
    L.append("| --- | --- | --- | ---: |")
    L.append("| `20260820T085531Z` | `2026-08-20T09:24:57Z` | "
             "`2026-08-20T09:28:11Z` | +194 s |")
    L.append("| `20260820T102917Z` | `2026-08-20T11:08:20Z` | "
             "`2026-08-20T11:12:08Z` | +228 s |")
    L.append("| `20260820T112543Z` | `2026-08-20T13:49:30Z` | "
             "`2026-08-20T15:26:51Z` | **+5841 s (97 min)** |")
    L.append("")
    L.append("Refs: `docs/runs/<run>/run.md` on `run/local@89351d71` vs "
             "`docs/runs/operator/local.md` on "
             "`chore/test-report-local@2f779a82`. Both values are present "
             "as events in `events_unified.jsonl` (repo `mobo`, lanes "
             "`local` and `ledger-local`).")
    L.append("")
    L.append("### C2 — which pull requests run `20260820T085531Z` merged")
    L.append("")
    L.append("| source | claim |")
    L.append("| --- | --- |")
    L.append("| `local.md` (`chore/test-report-local@2f779a82`) | "
             "\"6 clean iterations, PRs #100-#103 merged\" |")
    L.append("| `run.md` (`run/local@89351d71`) | eight iterations, three "
             "merges: #101, #102, #103 |")
    L.append("| `web.md` (`chore/test-report-web@bfc25c1a`) | PR #100 is "
             "the web lane's, base `run/web`, merged `08:59:00Z` |")
    L.append("")
    L.append("Stated three ways; carried, not reconciled.")
    L.append("")
    L.append("### C3 — `web.md` numbers two different findings `F21`")
    L.append("")
    L.append("| ref | text |")
    L.append("| --- | --- |")
    L.append("| `web.md` line 723 | \"the run hit the engine's usage "
             "allowance…\" |")
    L.append("| `web.md` line 767 | \"the detector's HIGH-uncertainty "
             "branch has never fired…\" |")
    L.append("")
    L.append("Both events are in `events_unified.jsonl` and both "
             "reference `ledger-web/F21`: "
             + ", ".join(f"`{r['event_id']}`" for r in f21) + ". One "
             "discrepancy carried as found: coverage.md says both notes "
             "say DUPLICATE; in events.jsonl only "
             + ", ".join(f"`{r['event_id']}`" for r in f21
                         if "DUPLICATE" in (r["notes"] or ""))
             + " carries the DUPLICATE marker. Both statements stand.")
    L.append("")
    L.append("### C4 — the runner file's date")
    L.append("")
    L.append("The brief for the mobo pass says `runner-2026-08-20.md` was "
             "written during the window; its only commit `316ff10f` has "
             "committer date `2026-08-20T16:47:02Z` — after the window's "
             "last lane event (`15:46:33Z`, PR #141 merged) — and merged "
             "to `main` on 2026-08-24. Both facts stand; carried in the "
             "notes of the RN-1..RN-3 events.")
    L.append("")
    L.append("### C5 — the two lanes' design and backlog layers")
    L.append("")
    L.append("Six `OD` ids (OD-13..OD-18) and the backlog ids "
             "BL-13, BL-15..BL-22 carry different text on `run/local` vs "
             "`run/web`. Full side-by-side in the mobo "
             "`collision-check.md` (same branch/SHA as the coverage "
             "report); `idmap_mobo.md` here points at it and does not "
             "resolve it. One internal discrepancy carried as found: "
             "coverage.md C5 says \"eight BL ids\", collision-check.md "
             "lists **nine** (BL-13's difference is a sectioning "
             "artifact — its headline is identical and the diff under it "
             "is a following section heading). Both statements stand.")
    L.append("")
    L.append("## B. Anvil cross-round finding-id collisions — 26 records")
    L.append(f"Source: {ANVIL_COVERAGE_REF} §3c: finding headings whose "
             "id also heads a section in another round of the same lane. "
             "Whether each is the same finding restated or a reused "
             "number is a glossing decision, not made here. Grouped by "
             "id; every line is one record in `events_unified.jsonl`.")
    L.append("")
    groups = collections.defaultdict(list)
    for r in anvil_collisions:
        key = (r["lane"], tuple(r["id_key"] or ()))
        groups[key].append(r)
    L.append("| lane | id_key | event_id (scoped id) | round | ts_utc | "
             "source | heading (raw) |")
    L.append("| --- | --- | --- | --- | --- | --- | --- |")
    for (lane, idk) in sorted(groups, key=lambda k: (k[0], k[1])):
        for r in sorted(groups[(lane, idk)],
                        key=lambda r: str(r["event_id"])):
            scoped = ", ".join(r["id_key_scoped"] or [])
            src = f"{r['source_path']}:{r['source_line']}"
            raw = md_cell((r["raw"] or "").strip())
            L.append(f"| {lane} | {', '.join(idk)} | `{r['event_id']}` "
                     f"({scoped}) | {r['round']} | "
                     f"{r['ts_utc'] or '—'} | `{src}` | {raw} |")
    L.append("")
    L.append("## C. Backlog reconciliation (TASK 4 checks)")
    L.append("")
    L.append("### C.1 Unexplained filings / openings without a filing")
    if bl_conflicts:
        L.append("")
        L.append("| repo | lane | BL id | kind | detail |")
        L.append("| --- | --- | --- | --- | --- |")
        for repo, lane, bl, kind, detail in bl_conflicts:
            L.append(f"| {repo} | {lane} | {bl} | {kind} | {detail} |")
    else:
        L.append("")
        L.append("The check ran against docs/BACKLOG.md at all four "
                 "ground-truth commits and found **none**: every defined "
                 "BL id is pre-window/seeded or opened by the stated "
                 "rule, and every opening matches a defined id.")
    L.append("")
    L.append("### C.2 BL ids cited by a ruling but never filed")
    if ruling_conflicts:
        L.append("")
        L.append("| repo | lane | ruling event | BL id | detail |")
        L.append("| --- | --- | --- | --- | --- |")
        for repo, lane, eid, bl, detail in ruling_conflicts:
            L.append(f"| {repo} | {lane} | `{eid}` | {bl} | {detail} |")
    else:
        L.append("")
        L.append("The check ran over every `ruling_issued` event in both "
                 "repos and found **none**: every BL id a ruling cites is "
                 "pre-window/seeded or was opened by the stated rule. "
                 "(Anvil rulings from rounds whose BACKLOG.md copy does "
                 "not survive cite only seed-set ids, which exist in "
                 "every round by construction — id-map.md §6.3.)")
    (outdir / "conflicts.md").write_text("\n".join(L) + "\n",
                                         encoding="utf-8")


# --------------------------------------------------------- idmap_mobo.md --
# The 6 OD ids and 9 BL ids collision-check.md reports as differing
# between the lanes. Constant by reference to that report; not re-derived.
COLLISION_ODS = {"OD-13", "OD-14", "OD-15", "OD-16", "OD-17", "OD-18"}
COLLISION_BLS = {"BL-13", "BL-15", "BL-16", "BL-17", "BL-18", "BL-19",
                 "BL-20", "BL-21", "BL-22"}


def write_idmap(outdir, mobo):
    local_od = parse_defs(
        git_show(mobo, PINS["mobo_local"], "docs/DESIGN.oracle.md"),
        OD_DEF_RE)
    web_od = parse_defs(
        git_show(mobo, PINS["mobo_web"], "docs/DESIGN.oracle.md"),
        OD_DEF_RE)
    local_bl = parse_defs(
        git_show(mobo, PINS["mobo_local"], "docs/BACKLOG.md"), BL_DEF_RE)
    web_bl = parse_defs(
        git_show(mobo, PINS["mobo_web"], "docs/BACKLOG.md"), BL_DEF_RE)

    L = []
    L.append("# idmap_mobo.md — id lookup table (find_best_mobo)")
    L.append("")
    L.append("**This file is a lookup table for the glossing pass. It is "
             "not a finding.** Companion to the anvil `id-map.md`, same "
             "shape. Nothing here is resolved, ranked or reconciled.")
    L.append("")
    L.append("## 0. What counts as a definition, and what counts as a "
             "headline")
    L.append("")
    L.append("- **An `OD-<n>` definition** is a `## OD-<n> — …` heading "
             "in `docs/DESIGN.oracle.md`. Its headline is that heading "
             "line, verbatim.")
    L.append("- **A `BL-<n>` definition** is a `#… BL-<n> — …` heading "
             "or a `- **BL-<n>** — …` item in `docs/BACKLOG.md` (the "
             "file uses both forms). The cell shows **the item's first "
             "physical line, verbatim** — for list-form items that is a "
             "fragment, not the whole item, exactly as the anvil id-map "
             "handles them.")
    L.append("- Headline only, per the reconciliation brief: bodies are "
             "not reproduced here.")
    L.append("")
    L.append("## 1. Documents read")
    L.append("")
    L.append("find_best_mobo has no rounds; each lane defines an id at "
             "most once, so there is no cross-round section in this "
             "file. Read at the pinned commits (not branch tips):")
    L.append("")
    L.append("| lane | branch | commit | path | ids defined |")
    L.append("| --- | --- | --- | --- | --- |")
    L.append(f"| local | `run/local` | `{PINS['mobo_local'][:8]}` | "
             f"`docs/DESIGN.oracle.md` | OD-1…OD-22 ({len(local_od)}) |")
    L.append(f"| web | `run/web` | `{PINS['mobo_web'][:8]}` | "
             f"`docs/DESIGN.oracle.md` | OD-1…OD-18 ({len(web_od)}) |")
    L.append(f"| local | `run/local` | `{PINS['mobo_local'][:8]}` | "
             f"`docs/BACKLOG.md` | BL-1…BL-23 ({len(local_bl)}) |")
    L.append(f"| web | `run/web` | `{PINS['mobo_web'][:8]}` | "
             f"`docs/BACKLOG.md` | BL-1…BL-22 ({len(web_bl)}) |")
    L.append("")
    L.append("Key scheme, preserved as the mobo pass defined it: ids are "
             "unique per lane (`<lane>:<family>-<n>`); only the `F` "
             "family is namespaced `ledger-local/` and `ledger-web/`. "
             "`F` ids live in the operator ledgers, not in these two "
             "documents, and are not part of this table.")
    L.append("")

    def side_by_side(title, ids_all, left, right, collide, family):
        out = [f"## {title}", ""]
        out.append("Cells are the definition's first line, verbatim "
                   "(`line <n>` = line number in the file). Rows marked "
                   "**differs** are the known text differences; both "
                   "texts side by side, and the section bodies, are in "
                   "`collision-check.md` on the postmortem_mobo branch — "
                   "**not resolved here**.")
        out.append("")
        out.append("| id | `run/local` | `run/web` | text |")
        out.append("| --- | --- | --- | --- |")
        for i in sorted(ids_all, key=idnum):
            lc = (f"line {left[i][0]}: {md_cell(left[i][1])}"
                  if i in left else "— not defined —")
            rc = (f"line {right[i][0]}: {md_cell(right[i][1])}"
                  if i in right else "— not defined —")
            if i in collide:
                tag = "**differs** — see collision-check.md"
            elif i in left and i in right:
                tag = ("headline identical"
                       if left[i][1] == right[i][1]
                       else "headline differs (not in collision list)")
            else:
                tag = "one lane only"
            out.append(f"| `{i}` | {lc} | {rc} | {tag} |")
        out.append("")
        both = sorted(set(left) & set(right), key=idnum)
        only_l = sorted(set(left) - set(right), key=idnum)
        only_r = sorted(set(right) - set(left), key=idnum)
        out.append(f"Defined on both lanes: **{len(both)}** "
                   f"({', '.join(both)}) · local only: "
                   f"{', '.join(only_l) or 'none'} · web only: "
                   f"{', '.join(only_r) or 'none'}.")
        out.append("")
        return out

    L += side_by_side("2. `OD-<n>` — every id defined on each lane",
                      set(local_od) | set(web_od), local_od, web_od,
                      COLLISION_ODS, "OD")
    L += side_by_side("3. `BL-<n>` — every id defined on each lane",
                      set(local_bl) | set(web_bl), local_bl, web_bl,
                      COLLISION_BLS, "BL")
    L.append("## 4. What the collision-check report covers, and what "
             "this file adds")
    L.append("")
    L.append("`collision-check.md` covers only the 6 OD ids and the BL "
             "ids whose text differs between lanes. This file adds the "
             "ids it says nothing about: the 12 identical ODs "
             "(OD-1…OD-12), the local-only OD-19…OD-22, and every BL id "
             "— so a later glossing pass has one lookup row for every "
             "OD/BL id on either lane.")
    (outdir / "idmap_mobo.md").write_text("\n".join(L) + "\n",
                                          encoding="utf-8")


# ------------------------------------------------------------- README.md --
def write_readme(outdir, n_unified, n_unmapped):
    L = []
    L.append("# postmortem/ — reconciliation of the two event extractions")
    L.append("")
    L.append(f"Produced by `reconcile.py` on {GENERATED_DATE}.")
    L.append("")
    L.append("**Separation:** everything in this `postmortem/` directory "
             "is reconciliation output. The anvil extraction itself — "
             "`events.jsonl`, `coverage.md`, `id-map.md`, `extract/` at "
             "the repository root of the `postmortem_anvil` branch — is "
             "an *input* and was not touched. `postmortem/` is "
             "git-ignored so the two sets cannot mix in a commit.")
    L.append("")
    L.append("## What was read, and at which SHAs")
    L.append("")
    L.append("| repo | ref | SHA | what |")
    L.append("| --- | --- | --- | --- |")
    L.append(f"| find_best_mobo | `postmortem_mobo` | "
             f"`{PINS['mobo_postmortem']}` | events.jsonl (616), "
             f"coverage.md, collision-check.md under "
             f"`docs/postmortem/2026-08-20-window/` |")
    L.append(f"| find_best_mobo | `run/local` (pinned) | "
             f"`{PINS['mobo_local']}` | docs/BACKLOG.md, "
             f"docs/DESIGN.oracle.md |")
    L.append(f"| find_best_mobo | `run/web` (pinned) | "
             f"`{PINS['mobo_web']}` | docs/BACKLOG.md, "
             f"docs/DESIGN.oracle.md |")
    L.append(f"| find_best_mobo | window base | "
             f"`{PINS['mobo_window_base']}` | docs/BACKLOG.md "
             f"(pre-window BL ids) |")
    L.append(f"| grimsverk-anvil | `postmortem_anvil` | "
             f"`{PINS['anvil_postmortem']}` | events.jsonl (1034), "
             f"coverage.md, id-map.md |")
    L.append(f"| grimsverk-anvil | `origin/run/local` (lane tip) | "
             f"`{PINS['anvil_local_tip']}` | docs/BACKLOG.md |")
    L.append(f"| grimsverk-anvil | `origin/run/web` (lane tip) | "
             f"`{PINS['anvil_web_tip']}` | docs/BACKLOG.md |")
    L.append("")
    L.append("Both repos were fetched with `git fetch origin "
             "'refs/heads/*:refs/remotes/origin/*' --prune` first — the "
             "postmortem branches do not exist in a fresh clone without "
             "it. find_best_mobo was read via `git show` only: no "
             "writes, no commits, no branches, no pushes. Nothing was "
             "pushed anywhere.")
    L.append("")
    L.append("## Files")
    L.append("")
    L.append("- `reconcile.py` — the script; rerun with "
             "`python3 postmortem/reconcile.py` from the repo root "
             "(paths overridable via `--mobo-repo`/`--anvil-repo`). "
             "Deterministic: same inputs, same bytes.")
    L.append(f"- `events_unified.jsonl` — {n_unified} records "
             f"(616 mobo + 1034 anvil, input order, never renumbered).")
    L.append("- `mapping.md` — every rename, tier collapse, class "
             "mapping and BL rule, with counts.")
    L.append("- `conflicts.md` — every unresolved pair, both values, "
             "both refs (mobo C1-C5, anvil's 26 cross-round id "
             "collisions, backlog checks).")
    L.append("- `idmap_mobo.md` — the missing mobo id lookup table, "
             "same shape as the anvil id-map.")
    L.append(f"- `unmapped.jsonl` — {n_unmapped} records a stated rule "
             f"could not map (empty is the good result).")
    (outdir / "README.md").write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
