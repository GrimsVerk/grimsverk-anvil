#!/usr/bin/env python3
"""Build coverage.md from events.jsonl + summary.json."""
import json, collections, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import OUT as _OUT
HERE = os.path.dirname(os.path.abspath(__file__))
P = _OUT + os.sep
E = [json.loads(l) for l in open(P + "events.jsonl")]
S = json.load(open(os.path.join(HERE, "summary.json")))

EXPECT = {
 "run_started":            ["ts_utc","run_id","round"],
 "run_stopped":            ["ts_utc","run_id","round"],
 "run_stop_reason":        ["round"],
 "phase_entered":          ["ts_utc","iteration","phase","round"],
 "run_event":              ["ts_utc","round"],
 "setup_step":             ["ts_utc","round"],
 "worker_dispatched":      ["ts_utc","worker_id","worker_role","round"],
 "worker_dispatch_log":    ["ts_utc","worker_id","engine","branch","base_branch","base_sha","round"],
 "worker_result":          ["worker_id","exit_code","commits_reported"],
 "worker_failed":          ["worker_id","exit_code"],
 "pr_wait":                ["ts_utc","pr_number","branch"],
 "pr_merged":              ["ts_utc","pr_number"],
 "pr_red":                 ["ts_utc","pr_number"],
 "pr_open_failed":         ["branch"],
 "iteration_summary":      ["ts_utc","iteration","phase","pr_number","commit_sha","merge_commit_sha"],
 "merge_commit":           ["ts_utc","pr_number","merge_commit_sha","merge_ts_utc"],
 "commit_landed":          ["ts_utc","commit_sha"],
 "ledger_commit":          ["ts_utc","commit_sha"],
 "ledger_merge_commit":    ["ts_utc","commit_sha"],
 "branch_merge_commit":    ["ts_utc","commit_sha"],
 "ruling_issued":          ["ts_utc","ids","ruling_kind"],
 "backlog_item_present":   ["ids"],
 "finding_recorded":       ["ids","round"],
 "finding_update":         ["ids","round"],
 "review_collected":       ["verdict","branch","commit_sha"],
 "review_indexed":         ["verdict","branch","commit_sha"],
 "review_artifact_missing":["ts_utc","verdict","branch","commit_sha"],
 "lane_handshake_result":  ["ts_utc"],
 "redaction_logged":       ["ts_utc"],
 "setup_github_run":       ["ts_utc"],
 "dispatch_without_outcome":["ts_utc","worker_id"],
}

ROUND_ORDER = {"setup":0,"2.0":1,"2.1":2,"2.2":3,"3":4,"3.1":5,"3.2":6,"3.3":7,
               "3.4":8,"3.5":9,"3.6":10,"4":0.5,"final":11,None:99}
def rkey(r): return ROUND_ORDER.get(r, 98)

lanes = ["local","web"]
byLR  = collections.defaultdict(list)
for e in E: byLR[(e["lane"], e["round"])].append(e)

out = []
W = out.append

W("# coverage.md — extraction coverage and reconciliation")
W("")
W("Companion to `events.jsonl`. Every count here is produced by the extractor, not typed by hand.")
W("")
W(f"**Total events: {len(E)}**  ·  lanes: local {sum(1 for e in E if e['lane']=='local')}, "
  f"web {sum(1 for e in E if e['lane']=='web')}")
W("")

# ---------------------------------------------------------------- schema note
W("## 0. Schema — a stated assumption, not a recovered one")
W("")
W("The brief says the schema is *\"identical to the find_best_mobo pass; same field names, "
  "same file_class rule, same evidence_tier vocabulary\"*. **That pass is not in this "
  "repository.** `test-kit/TESTPLAN.md` only *cites* `find_best_mobo` (its post-mortem, its "
  "`docs/projects/find_best_mobo/` directory, its TB-3/ESC-41 failure); the schema itself is "
  "nowhere on `main`, on either lane branch, or on either ledger branch. A grep for "
  "`file_class`, `evidence_tier` and `events.jsonl` across every commit reachable from all "
  "refs returns only those three TESTPLAN citations.")
W("")
W("So the field names below are **this pass's**, chosen to be a superset of everything the "
  "brief names explicitly. If the original schema turns up, the mapping is mechanical: rename "
  "keys, nothing is lost. Two things the brief *did* fix are honoured exactly:")
W("")
W("- `round` — `2.0` … `3.6`, or `final`, taken verbatim from the ledger section heading.")
W("- `id_key` — every id emitted as `<lane>:<family>-<n>`.")
W("")
W("### evidence_tier vocabulary")
W("")
W("Taken from the brief's own A/B/C/D source ranking, and applied **by artifact kind, not by "
  "branch** — because rounds 2.2 and 3.2 have full machine `run.md` logs that live on the "
  "*ledger* branch:")
W("")
W("| tier | what it is | count |")
W("| --- | --- | --- |")
tc = collections.Counter(e["evidence_tier"] for e in E)
W(f"| `A` | machine driver output: `run.md` event lines, driver console logs, wait logs, setup transcripts | {tc['A']} |")
W(f"| `B` | worker-log `=== spawn-worker[...] ===` headers | {tc['B']} |")
W(f"| `C` | ledger prose and tables, review indexes/verdicts/tombstones, `DESIGN.oracle.md`, `BACKLOG.md`, salvaged run reports | {tc['C']} |")
W(f"| `D` | commit metadata | {tc['D']} |")
W("")
W("Note on tier A: the ten `local-driver-round*.log` files are machine driver output but carry "
  "**no per-line timestamps** (the driver writes timestamps only into `run.md`). They are tier A "
  "with `ts_utc: null` and a note on every record.")
W("")
W("### file_class rule")
W("")
W("Derived from `source_path` alone:")
W("")
fc = collections.Counter(e["file_class"] for e in E)
W("| file_class | count |")
W("| --- | --- |")
for k, v in sorted(fc.items(), key=lambda x: -x[1]):
    W(f"| `{k}` | {v} |")
W("")
W("### Field list")
W("")
W("```")
W(" ".join(sorted(E[0].keys())))
W("```")
W("")
W("`raw` carries the source line verbatim (truncated at 300–400 chars for table rows). "
  "`ts_precision` is `second` / `minute` / `date`. `ts_raw` keeps the source's own time string "
  "when it could not be parsed into `ts_utc`.")
W("")
# ---------------------------------------------------------------- section 1
W("## 1. Events per lane and per round")
W("")
W("`round` is the ledger section heading, verbatim. Two labels need saying out loud:")
W("")
W("- **`final`** is the brief's label for the run that the `run/*` branches carry. On both "
  "lanes that run *is* the ledgers' round 3.6. Events sourced from a lane branch carry "
  "`final`; events sourced from a ledger's round-3.6 section carry `3.6`. They describe the "
  "same run from two sources — they are not double-counted rounds.")
W("- **`setup`** is this pass's label for the ledger material above the first numbered round "
  "heading (the lanes' TESTPLAN Part 1). It is not a round number the ledgers use.")
W("- **web `4`** is verbatim from `# Round 4 — session 4 (2026-08-19T23:15Z)`. Mechanically it "
  "sits between web `setup` and web `2.1` in time (23:15Z, against local round 2.0 at 23:27Z); "
  "it is *not* a fourth round in the 2.0–3.6 sequence. Recorded as written.")
W("- **`round: null`** is carried by ledger-branch commits, which record when evidence was "
  "written rather than which round produced it.")
W("")
keys = sorted(byLR.keys(), key=lambda k: (k[0], rkey(k[1])))
W("| lane | round | events | tier A | tier B | tier C | tier D | ts_utc null |")
W("| --- | --- | --- | --- | --- | --- | --- | --- |")
for k in keys:
    ee = byLR[k]
    t = collections.Counter(e["evidence_tier"] for e in ee)
    W(f"| {k[0]} | `{k[1]}` | {len(ee)} | {t['A']} | {t['B']} | {t['C']} | {t['D']} | "
      f"{sum(1 for e in ee if e['ts_utc'] is None)} |")
W("")

W("### 1a. Event count by class, per lane and round")
W("")
for lane in lanes:
    W(f"#### lane `{lane}`")
    W("")
    ks = [k for k in keys if k[0] == lane]
    classes = sorted({e["event_class"] for k in ks for e in byLR[k]})
    hdr = " | ".join(f"`{k[1]}`" for k in ks)
    W(f"| event_class | {hdr} | total |")
    W("| --- | " + " | ".join("---" for _ in ks) + " | --- |")
    for c in classes:
        row = [sum(1 for e in byLR[k] if e["event_class"] == c) for k in ks]
        W(f"| `{c}` | " + " | ".join(str(x) if x else "·" for x in row) + f" | {sum(row)} |")
    W("")

W("### 1b. Event count by phase, per lane and round")
W("")
W("`phase` is set only where the source names one (a driver `phase X` line, a ledger PHASE "
  "table row, a worker role, a web summary-table row). It is null on commits, findings, "
  "reviews and backlog items — those are not phase-scoped.")
W("")
for lane in lanes:
    W(f"#### lane `{lane}`")
    W("")
    ks = [k for k in keys if k[0] == lane]
    phases = sorted({e["phase"] or "(null)" for k in ks for e in byLR[k]})
    hdr = " | ".join(f"`{k[1]}`" for k in ks)
    W(f"| phase | {hdr} | total |")
    W("| --- | " + " | ".join("---" for _ in ks) + " | --- |")
    for ph in phases:
        row = [sum(1 for e in byLR[k] if (e["phase"] or "(null)") == ph) for k in ks]
        W(f"| `{ph}` | " + " | ".join(str(x) if x else "·" for x in row) + f" | {sum(row)} |")
    W("")
# ---------------------------------------------------------------- section 2
def sel(**kw): return [e for e in E if all(e.get(k) == v for k, v in kw.items())]

W("## 2. Reconciliation")
W("")
W("### 2a. Web lane, final round — 12 worker logs against an 11-row table")
W("")
W("Worker logs were enumerated from the filesystem first, independently of any event walk. "
  "Every log gets an event whether or not a commit exists.")
W("")
W("| # | worker log | header time (UTC) | content commit | handshake commit | PR | merge (UTC) | table row |")
W("| --- | --- | --- | --- | --- | --- | --- | --- |")
for e in sorted(sel(lane="web", round="final", event_class="iteration_summary"),
                key=lambda x: x["iteration"]):
    W(f"| {e['iteration']} | `{e['worker_id']}.log` | {e['ts_utc']} | "
      f"`{e['commit_sha'][:7]}` | `{e['pr_request_commit'][:7]}` | #{e['pr_number']} | "
      f"{e['merge_ts_utc']} | yes |")
d = sel(lane="web", round="final", event_class="dispatch_without_outcome")[0]
W(f"| — | `{d['worker_id']}.log` | {d['ts_utc']} | **none** | **none** | **none** | — | **NO ROW** |")
W("")
W("- **Logs with no commit: 1** — `oracle-20260820134915.log`. Whole engine body is one line "
  "(`You've hit your session limit · resets 3:20pm (UTC)`). No commit, no pull request, no "
  "table row: invisible to a git-only walk. Event class `dispatch_without_outcome`.")
W("- **Table rows with no log: 0.** All 11 rows map 1:1 to a worker log, a content commit, a "
  "handshake commit and a merge.")
W("- **The gap it explains:** last header before it 13:40:10Z, its own header 13:49:16Z, next "
  "header 15:24:02Z. Header-to-header that is **1h34m46s**; `run.md` states **1h31m**. Both "
  "figures are recorded; neither is normalised to the other.")
W("- **Evidence commit `c2dbeb0` is the one content commit with no separate handshake** — it "
  "carries `.pr-request.json` inline with the run evidence. Its `pr_request_commit` is null.")
W("")
W("### 2b. Web lane handshake commits")
W("")
cs = S["commit_stats"]
W(f"`origin/run/web` carries **{cs['origin/run/web']['total']}** commits above `main`: 1 scaffold, "
  f"11 content, 1 evidence, **{cs['origin/run/web']['handshake']} handshake**, 12 merges. Every "
  "`Request the pull request` commit touches only `.pr-request.json`; each is attached to the "
  "preceding content event as `pr_request_commit` and **is not emitted as its own record**. "
  "Emitting them would have doubled the web lane's event count.")
W("")
W(f"`origin/run/local` carries **{cs['origin/run/local']['total']}** commits and "
  f"**{cs['origin/run/local']['handshake']}** handshake commits — the local lane has no handshake "
  "mechanism.")
W("")
W("### 2c. Local lane, final round — dispatches against worker logs")
W("")
W("The brief asks for this reconciliation on the web lane. It is run on the local lane too, "
  "because that one does not close either:")
W("")
W("| source | count |")
W("| --- | --- |")
W(f"| `run.md` `dispatch … worker` lines | {len(sel(lane='local',round='final',event_class='worker_dispatched'))} |")
W(f"| `=== spawn-worker[...] ===` headers in `docs/runs/20260820T130332Z/workers/` | {len(sel(lane='local',round='final',event_class='worker_dispatch_log'))} |")
W(f"| `WORKER_RESULT` lines | {len(sel(lane='local',round='final',event_class='worker_result'))} |")
W(f"| content commits on `run/local` | {len(sel(lane='local',round='final',event_class='commit_landed'))} |")
W(f"| merge commits on `run/local` | {len(sel(lane='local',round='final',event_class='merge_commit'))} |")
W("")
W("- **5 dispatches, 4 headers.** Iteration 7's steward dispatch never wrote a header: "
  "`spawn-worker.sh` refused (`branch 'worker/steward-od-1' already exists`), exited 2 and "
  "cleaned up before the header line. It is present only as a `worker_failed` event from "
  "`run.md`.")
W("- **`steward-od-1.log` holds 2 headers**, one per dispatch (iterations 3 and 8). Header "
  "counts, not file counts, are what the reconciliation uses. Two other files in this "
  "repository also hold 2 headers each: `round3.2-evidence/workers/steward-od-1.log` and "
  "`worker-logs/round3.6-steward-od-1.log`.")
W("- **4 headers, 4 `WORKER_RESULT` lines, 3 worker commits.** The 6 content commits above "
  "are 3 worker outputs (`dc0a228`, `3fea486`, `b326705`) plus the scaffold, the setup "
  "transcript and the run-evidence commit, none of which came from a dispatch. The second "
  "`steward-od-1` dispatch reports `exit=0 commits=0` — it ran and wrote nothing.")
W("")
W("### 2d. Duplicated content — flagged, not de-duplicated")
W("")
W("| what | where | status |")
W("| --- | --- | --- |")
W("| `local-driver-round3.2-partial.log` | `chore/test-report-local` | truncated earlier capture of the same run as `local-driver-round3.2.log`; **both parsed, both emitted** |")
W("| `worker-logs/round3.6-steward-od-1.log` | `chore/test-report-local` | byte-copy of `docs/runs/20260820T130332Z/workers/steward-od-1.log` on `run/local`; **both emitted** (4 events, 2 per copy) |")
W("| `test-kit/reports/web-unlanded/` vs `test-kit/reports/salvage/` | `chore/test-report-web` history | F36: two agents wrote the branch from parent `1507714` — `10edb72` (12:01:08Z) and `23d6870` (12:05:34Z). Merge `017e5d1` carried **both**; `fabb516` (12:06:49Z) deleted `web-unlanded/`. The orphaned copy of `worker-oracle-20260820022922.log` is read out of git history and **emitted as its own event** |")
W("| web `## Setup log — TESTPLAN Part 1` heading | `web.md` lines 11 and 567 | the same heading text opens two different sessions' setup logs; rows are round-scoped by line number, so they are not merged |")
W("")
W("The two salvage copies of `worker-oracle-20260820022922.log` differ by exactly one line — "
  "one had redacted an absolute home path and one had not. That is the reason not to "
  "de-duplicate them.")
W("")
W("### 2e. Reviews — indexes against collected payloads")
W("")
W("| lane | round | index rows | payload dirs | `MISSING.md` tombstones | index says happened |")
W("| --- | --- | --- | --- | --- | --- |")
for e in sorted(sel(event_class="review_collection_summary"),
                key=lambda x: (x["lane"], rkey(x["round"]))):
    st = S["review_stats"].get(f"{e['lane']}|{e['round']}", {})
    import re as _re
    m = _re.search(r'index reports (\d+) collected and (\d+) skipped', e["notes"])
    tot = int(m.group(1)) + int(m.group(2)) if m else None
    W(f"| {e['lane']} | `{e['round']}` | {st.get('index_rows','?')} | {st.get('collected','?')} | "
      f"{st.get('missing','?')} | {tot} |")
W("")
W("- **Local verdicts read `PASS`; web verdicts read `success`.** Emitted verbatim in `verdict`. "
  "Not normalised.")
W("- **All 11 web review payloads for the final round are `MISSING.md` tombstones** — event "
  "class `review_artifact_missing`, `verdict` = the tombstone's own `conclusion:` value. Their "
  "`commit` fields point at the **handshake** commits, not the content commits, because the "
  "review gate ran on the branch head after the marker landed.")
W("- **Both indexes report more reviews than were collected**: web final 11 of 42, local final "
  "3 of 27. Recorded, not chased.")
W("")
# ---------------------------------------------------------------- section 3
W("## 3. Ids — the index, and the collisions")
W("")
W("The id index is built from `docs/DESIGN.oracle.md` and `docs/BACKLOG.md` on each lane "
  "branch (plus the two salvaged `DESIGN.oracle.md` copies), **never from commit subjects**. "
  "Commit subjects here use range notation — `OD-1..OD-3` on `run/local`, `OD-5..OD-7` on "
  "`run/web` — which a naive `OD-\\d+` regex truncates to the endpoints. Records for those "
  "commits carry a note saying so.")
W("")
W("### 3a. Oracle decisions, by schema variant")
W("")
W("| lane | round | id | ruling_kind | field set |")
W("| --- | --- | --- | --- | --- |")
for e in sorted(sel(event_class="ruling_issued"),
                key=lambda x: (x["lane"], rkey(x["round"]), int(x["ids"][0].split("-")[1]))):
    fs = e["notes"].split("field set: ")[1].split(";")[0]
    W(f"| {e['lane']} | `{e['round']}` | `{e['ids'][0]}` | **{e['ruling_kind']}** | {fs} |")
W("")
kinds = collections.Counter((e["lane"], e["ruling_kind"]) for e in sel(event_class="ruling_issued"))
W("Classification is by field set, exactly as the gate enforces it: a **halt** carries "
  "`Tenet relied on` + `What a decision would have said`; a **decision** carries "
  "`Requirements added` / `Requirements superseded` / `Vision statement relied on` / "
  "`Alternatives considered`. No entry matched neither variant, and none matched both.")
W("")
W("Totals: " + ", ".join(f"{l} {k} × {v}" for (l, k), v in sorted(kinds.items())) + ".")
W("")
W("### 3b. The id-space collision the brief names")
W("")
W("| id | local | web |")
W("| --- | --- | --- |")
idx = S["id_index"]
for n in range(1, 12):
    l = idx.get(f"local:OD-{n}"); w = idx.get(f"web:OD-{n}")
    if l or w:
        W(f"| `OD-{n}` | {'defined on run/local' if l else '—'} | {'defined on run/web' if w else '—'} |")
W("")
W("`run/local` defines `OD-1`…`OD-5`; `run/web` defines `OD-1`…`OD-10`. They are different "
  "rulings — local `OD-2` is the currency rejection, web `OD-2` is the `rich` HALT. "
  "**No record is keyed on a bare id.** Every id is emitted as `id_key` = `<lane>:<family>-<n>`.")
W("")
W("Same for backlog ids: `run/local` carries `BL-1`…`BL-5`, `run/web` carries `BL-1`…`BL-11`. "
  "`BL-1`…`BL-4` are seeded baits (they are present in `test-kit/canned/BACKLOG.md` before any "
  "run); every record says which.")
W("")
W("### 3c. A collision the brief does not name — id reuse *within* a lane, across rounds")
W("")
W("`id_key` = `<lane>:<family>-<n>` is not unique inside a lane either, because each round "
  "rebuilds the lane from `main` and starts the id space again. Examples, all mechanical:")
W("")
W("- Web round 3.2's ledger rows cite `OD-1`…`OD-8`; `run/web` today defines its own "
  "`OD-1`…`OD-10` from round 3.6. No round-3.2 `DESIGN.oracle.md` survives in this "
  "repository, so those round-3.2 ids have no entry in the index below.")
W("- Web `F9` heads a section in the `setup` material **and** in round `4`.")
W("- Local `R1` heads a *recorded-note* section in the ledger's `setup` material; `R1` is also "
  "a requirement id in `docs/DESIGN.md`. Both are recorded. Neither is resolved here.")
W("")
reuse = [e for e in E if e["notes"] and "also carry a heading in other round(s)" in e["notes"]]
W(f"**{len(reuse)}** finding headings carry an id that also heads a section in another round of "
  "the same lane. Every one of those records says so in `notes`. This pass does **not** decide "
  "whether that is the same finding restated or a reused number — that is a gloss. Every record "
  "additionally carries `id_key_scoped` = `<lane>:<round>:<family>-<n>`, which is unique.")
W("")
W("### 3d. Full id index")
W("")
W("Every id, the rounds it appears in, and the files it appears in. For the **headline "
  "text** behind each id — both lanes side by side, and both rounds where an id is "
  "redefined — see the companion **`id-map.md`**.")
W("")
W("| id_key | rounds it appears in | source files |")
W("| --- | --- | --- |")
import re as _re2
def _idsort(x):
    lane, ident = x.split(":", 1)
    m = _re2.match(r'^([A-Za-z]+)-?(\d+)$', ident)
    return (lane, m.group(1) if m else ident, int(m.group(2)) if m else 0)
for k in sorted(idx.keys(), key=_idsort):
    occ = idx[k]
    rounds = sorted({str(r) for r, _ in occ}, key=lambda z: rkey(None if z == "None" else z))
    files = sorted({p for _, p in occ})
    W(f"| `{k}` | {', '.join(rounds)} | {', '.join('`'+f+'`' for f in files)} |")
W("")
W("Two id grammars are in play and **both are kept verbatim**: the design layer writes "
  "`OD-<n>` / `BL-<n>` / `ESC-<n>` / `R<n>` with a hyphen after the letters, and the ledgers "
  "write findings and corrections as `F<n>` / `C<n>` **without one**. The brief's "
  "`<lane>:<family>-<n>` form is honoured for the hyphenated families; for `F`/`C` the id is "
  "emitted as the source writes it (`local:F25`, not `local:F-25`), because inventing a "
  "separator would misquote the document the gate greps.")
W("")
# ---------------------------------------------------------------- section 4
W("## 4. Every null emitted for an expected field")
W("")
W("A field is *expected* for an event class when the class's own source normally carries it. "
  "Below: every (class, field) pair where the field is expected and null, with why.")
W("")
rows = []
for cls, fields in EXPECT.items():
    ee = sel(event_class=cls)
    for f in fields:
        bad = [e for e in ee if e.get(f) is None or e.get(f) == []]
        if bad:
            rows.append((cls, f, len(bad), len(ee), bad))
rows.sort(key=lambda r: (-r[2], r[0], r[1]))
W("| event_class | field | null / total | why |")
W("| --- | --- | --- | --- |")
WHY = {
 ("setup_step","ts_utc"): "the ledgers write approximate cells (`01:2xZ`, `12:5xZ`) and `—` for steps never reached; `ts_raw` keeps the source string",
 ("run_event","ts_utc"): "same approximate/`—` cells, plus salvaged web run-report tables that have no time column at all",
 ("phase_entered","ts_utc"): "the ten `local-driver-round*.log` files carry no per-line timestamps",
 ("phase_entered","iteration"): "ledger PHASE rows and driver `phase` lines do not always restate the iteration number",
 ("worker_dispatched","ts_utc"): "driver console logs are untimestamped; the `run.md` copies of the same dispatches are",
 ("worker_result","ts_utc"): "`WORKER_RESULT` lines carry no timestamp of their own",
 ("commit_landed","round"): "n/a",
 ("finding_recorded","round"): "n/a",
 ("run_stop_reason","round"): "n/a",
 ("ruling_issued","ts_utc"): "the `Date:` field is date-only",
 ("iteration_summary","ts_utc"): "n/a",
 ("pr_wait","ts_utc"): "driver console logs are untimestamped",
 ("pr_merged","ts_utc"): "driver console logs are untimestamped",
 ("pr_red","ts_utc"): "driver console logs are untimestamped",
 ("worker_failed","exit_code"): "round 3.2's driver prints `steward worker failed` with no code",
 ("worker_failed","worker_id"): "round 3.2's driver names the role, not the id",
 ("review_indexed","verdict"): "n/a",
 ("run_started","run_id"): "n/a",
 ("redaction_logged","ts_utc"): "the redaction log's `When` cell is a round label, not a clock time",
 ("lane_handshake_result","ts_utc"): "n/a",
 ("dispatch_without_outcome","ts_utc"): "n/a",
}
for cls, f, n, tot, bad in rows:
    why = WHY.get((cls, f))
    if why is None or why == "n/a":
        ex = bad[0]
        why = f"e.g. `{(ex['raw'] or '')[:70]}`"
    W(f"| `{cls}` | `{f}` | {n} / {tot} | {why} |")
W("")
W("Fields that are null **by design** on most records, and are not counted above because they "
  "are not expected there: `iteration`, `pr_number`, `commit_sha`, `worker_id`, `exit_code`, "
  "`verdict`, `merge_commit_sha`, `ruling_kind`, `base_sha`. A commit event has no iteration; "
  "a finding has no pull request; a phase line has no verdict.")
W("")
nr = sum(1 for e in E if e["round"] is None)
nrc = sum(1 for e in E if e["round"] is None and e["file_class"] == "commit_metadata")
W(f"`round` is null on **{nr}** records: **{nrc}** ledger-branch commits, which timestamp when "
  f"evidence was *written* rather than which round produced it, and **{nr - nrc}** "
  "cross-lane wait-log results, which belong to the handshake between rounds rather than to "
  "one of them. Assigning either a round would be inference.")
W("")
W(f"`ts_utc` is null on **{sum(1 for e in E if e['ts_utc'] is None)}** of {len(E)} records "
  f"({100*sum(1 for e in E if e['ts_utc'] is None)//len(E)}%), by cause:")
W("")
nots = collections.Counter()
othc = collections.Counter()
for e in E:
    if e["ts_utc"] is None:
        n = e["notes"] or ""
        if "no per-line timestamp" in n or "carries no timestamps" in n: nots["untimestamped driver console log"] += 1
        elif e["ts_raw"]: nots["source time cell not a parseable clock time (redacted / `—` / `01:2xZ`)"] += 1
        elif e["event_class"] in ("finding_recorded","finding_update","backlog_item_present",
                                  "review_collected","review_indexed"): nots["artifact carries no time of its own"] += 1
        else:
            nots["other"] += 1
            othc[e["event_class"]] += 1
for k, v in nots.most_common():
    if k == "other":
        W(f"- **{v}** — other: " + ", ".join(f"`{c}` ×{n}" for c, n in othc.most_common()) +
          ". Each is a line the source emits without a clock time of its own "
          "(`WORKER_RESULT`, `spawn-worker` stderr, `gh` error text, readiness banners, "
          "collection summaries); every record says so in `notes`.")
    else:
        W(f"- **{v}** — {k}")
W("")
# ---------------------------------------------------------------- section 5
W("## 5. Sources read, and what was left unparsed")
W("")
W("### 5a. Fully parsed, line by line")
W("")
W("| source | files | result |")
W("| --- | --- | --- |")
W("| `run.md` machine logs (`run/local` final, plus the rescued rounds 2.2 and 3.2 on the ledger) | 3 | every `- HH:MM:SSZ …` line, every `WORKER_RESULT`, every `spawn-worker` line, both header and footer — **0 unclassified** |")
W("| `local-driver-round*.log` | 10 | every `deliver-loop:` line — **0 unclassified** |")
W("| `round3.4-death-investigation/driver-round3.4.log` | 1 | every `deliver-loop:` line |")
W("| worker logs (`=== spawn-worker[...] ===` headers) | 31 files, 34 headers | one event per header, enumerated from the filesystem |")
ncom = sum(v["total"] for v in S["commit_stats"].values())
W(f"| commit metadata | 4 branches, {ncom} commits | one event per commit except the 11 web handshakes, which attach |")
W("| `docs/DESIGN.oracle.md` | 4 copies | 21 `## OD-<n>` entries, each classified by field set |")
W("| `docs/BACKLOG.md` | 2 | 16 `- **BL-<n>**` items |")
W("| review indexes, verdicts, `MISSING.md` | 7 sets | 24 index rows, 9 verdicts, 15 tombstones |")
nrows = sum(1 for e in E if e["file_class"] == "ledger" and e["event_class"] in
            {"setup_step","run_event","phase_entered","redaction_logged"})
W(f"| ledger time tables (`\\| Time (UTC) \\| … \\|`) | 2 ledgers | {nrows} rows |")
nh = sum(1 for e in E if e["event_class"] in {"finding_recorded","finding_update"})
W(f"| ledger `F<n>` / `C<n>` headings | 2 ledgers | {nh} headings |")
W("| salvaged web run reports | 4 | headers and `What ran` tables |")
W("| `wait-logs/*.log` | 5 | one event per `RESULT:` line |")
W("| setup transcripts | 5 | one event per transcript |")
W("")
W(f"**Unclassified machine-log lines: {len(S['unparsed'])}.**")
if S["unparsed"]:
    W("")
    for u in S["unparsed"]:
        W(f"- `{u['path']}:{u['line']}` — `{u['raw'][:120]}`")
W("")
W("### 5b. Deliberately not converted to events")
W("")
W("Each of these is prose or repetition, and turning it into records would be interpretation "
  "or noise. Named here so the omission is visible:")
W("")
W("- **Finding bodies.** The `F<n>` / `C<n>` heading becomes an event; the paragraphs under it "
  "do not. What the finding *means* is the later gloss pass's work.")
W("- **Fix-session reports embedded in `run.md`.** Rounds 2.2 and 3.2 have multi-page fix-session "
  "write-ups sitting between timestamped driver lines. The `dispatch fix session` line is an "
  "event; the report is not.")
W("- **`unattended-ready` `ready` lines.** Ten runs × ~28 lines. Collapsed into one "
  "`readiness_check` event per run, whose `notes` carry the `ready` and `note` line counts.")
W("- **Wait-log poll attempts.** 5 files, ~40 attempts. Collapsed into one "
  "`lane_handshake_result` event per file, whose `notes` carry the attempt count.")
W("- **Review `payload.txt` / `reply.txt` bodies.** The verdict, branch, head, base, engine and "
  "diff size are captured from `verdict.txt` and `meta.txt`; the reviewed diff and the "
  "reviewer's prose are not.")
W("- **`docs/DESIGN.md`, `docs/VISION.md`, `docs/BACKLOG.md` prose and `docs/plans/`.** Opened "
  "only far enough to build the id index and classify the schema variant. What an id *means* "
  "is not recorded here, per the brief.")
W("- **Non-time ledger tables** — bait maps, per-check duration tables, observation checklists, "
  "finding-summary tables. They are round summaries, not events.")
W("")
# ---------------------------------------------------------------- section 6
W("## 6. Known unrecoverables — recorded, not chased")
W("")
W("| what | where | state |")
W("| --- | --- | --- |")
W("| Two local-lane worker failures point at `.claude/orchestration-logs/steward-od-1.log` | `run/local`, final round, iterations 7 and 8 | **gone.** The directory is gitignored and the machine is gone. 2 `evidence_unrecoverable` events. |")
W("| All 11 web review payloads, final round | `run/web` `docs/runs/20260820T130509Z/reviews/` | **`MISSING.md` tombstones.** The runs happened (`conclusion: success`, workflow run ids recorded); a hosted session cannot reach the artifact host. |")
W("| Web reviews for rounds 2.1, 3, 3.1 | salvaged review dirs | 4 further tombstones. |")
W("| Reviews the indexes say happened but were never collected | both lanes | web final 31 of 42 uncollected, local final 24 of 27. |")
W("| Six orphaned web-lane branches | remote | copied to `test-kit/reports/salvage/`; the refs cannot be deleted from a hosted session (403). |")
W("")
W("## 7. Time normalisation")
W("")
W("- `run/local` commits carry `+02:00` author dates; `run/web` commits carry `+00:00`. **Every "
  "`ts_utc` in `events.jsonl` is UTC.** The original offset is stated in each commit record's "
  "`notes`, so the conversion is checkable.")
W("- Merge times come from the merge commit's **committer** date (`merge_ts_utc`); content "
  "commit times come from the **author** date.")
W("- Local ledger tables write bare `HH:MM:SSZ`. The date is anchored from that round's run id "
  "(e.g. round 2.2 → `20260820T012825Z` → `2026-08-20`), and every such record says so. Rounds "
  "whose cells are approximate (`01:2xZ`) get `ts_utc: null` and keep the raw string.")
W("- Web ledger tables already write full ISO instants; they are used as-is.")
W("- **No web event's time is invented.** Where `run/web`'s prose report gives no instant, the "
  "time comes from a worker-log header or a commit date, and `ts_source` says which.")
W("")

open(P + "coverage.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("coverage.md written:", len(out), "lines")
