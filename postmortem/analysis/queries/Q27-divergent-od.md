# Q27 — OD ids with divergent outcome classes across dispatches

**Query:** Q27  **Serves hypothesis:** H034 (CONTESTED against H011)

Numbers and provenance only. No verdict is offered or implied here; the
confirm/falsify decision belongs to the ruling agent.

---

## 1. What was computed, and with which signal

The plan's `files_touched` classification is **mobo-only** — the field is null
on all 1034 anvil records. Three signals were therefore used, and every
classified record below states which one it came from:

| signal | repo | what it is |
| --- | --- | --- |
| **files_touched** | mobo | the real field. A landed unit of work is one `(run-lane pair, pr_number)` group; its class is `plan` if the union of `files_touched` holds any `docs/plans/**` path, else `backlog` if it holds `docs/BACKLOG.md`. |
| **A2 — `notes` "paths touched"** | anvil | anvil `commit_metadata` rows carry a prose path-**class** list in `notes` (`… N file(s); paths touched: backlog, plan`). `plan` and `backlog` are members of that vocabulary, so it is the one anvil substitute for `files_touched`. Exists only where the lane branch survived (round `final`/3.6). |
| **A3 — ledger prose window** | anvil | each `phase == STEWARD`, `file_class == ledger` row plus the following ledger rows in the same lane+round up to the next phase-bearing row, regex-classified. Used only for anvil round 3.2, whose lane branches are gone. Anything the window does not settle is **UNKNOWN**, never `same-class`. |
| B — `WORKER_RESULT … branch=` | mobo local | printed for corroboration; **not counted** into any aggregate. |

`event_class` `plan_written` was **not** used as the classifier: it exists on
19 mobo rows and **0 anvil rows**, so it cannot carry the anvil half.

**Attribution of a unit to an OD.** mobo: the OD ids that appear in a commit
**subject** (`ids_referenced[].source == "subject"`), which is the decision the
unit of work is about — `diff`/`body`-sourced ids are incidental mentions and
were excluded. anvil: the OD ids in `ids_referenced` (which on anvil
`commit_metadata` rows are subject-derived) or, for anvil-local ledger rows
that carry no ids at all, the `steward-od-N` slug in `worker_id`.

**Id scoping.** Every key comes from `harness.ids_for_detailed` /
`harness.key_for`. Two cuts are reported because the plan text says "across
lanes or rounds" and the harness scoping says those are different id spaces —
the ruler picks the reading:

* **CUT A** — strictly scoped keys (`mobo:<lane-pair>:OD-n`,
  `anvil:<lane>:<round>:OD-n`). `mobo local OD-5` and `mobo web OD-5` are
  different rulings and are never pooled.
* **CUT B** — the bare OD number pooled across lanes and rounds **within one
  repo**. Never across repos (mobo OD-13 ≠ anvil OD-13).

Each cut is run twice: **PRIMARY** (path-evidence signals only: mobo
`files_touched` + anvil A2) and **WIDENED** (adds the anvil round-3.2 ledger
prose A3, deduplicated so one dispatch is never counted twice).

**Template version.** mobo: a per-lane timeline built from the hand-typed
`copier update` ledger rows, and each unit assigned the version in force at
its earliest timestamp. anvil: the version is a property of the round (each
round is a rebuild at a named tag) — round 3.2 = `v0.4.37`, round 3.6/`final`
= `v0.4.45`. All anchor rows are printed verbatim in the output.

---

## 2. Headline numbers

**CUT A — PRIMARY (strictly scoped keys, path evidence only)**

| | |
| --- | ---: |
| classified steward-attributable units | 20 (mobo 16 + anvil-A2 4) |
| distinct scoped OD keys | 22 |
| keys dispatched more than once | **2** |
| ... carrying **both** outcome classes | **2** — `mobo:local:OD-6`, `mobo:web:OD-6` |
| ... same class every time | 0 |
| ... UNKNOWN-contaminated | 0 |

**CUT B — PRIMARY (bare OD number pooled within a repo)**

| | |
| --- | ---: |
| distinct keys | 15 |
| dispatched more than once | 7 |
| ... both classes | **2** — `anvil:*:OD-1`, `mobo:*:OD-6` |
| ... same class every time | 5 — `mobo:*:OD-7,8,9,10,11` |
| ... UNKNOWN-contaminated | 0 |

**CUT A — WIDENED** — 28 keys, 3 multiply dispatched: 2 both-class
(`mobo:local:OD-6`, `mobo:web:OD-6`), 0 same-class, **1 UNKNOWN-contaminated**
(`anvil:web:3.2:OD-1`).

**CUT B — WIDENED** — 16 keys, 10 multiply dispatched: 1 both-class
(`mobo:*:OD-6`), 8 same-class, 1 UNKNOWN-contaminated (`anvil:*:OD-1`).

### The divergent pairs, with template versions

| key | cut | dispatch 1 | dispatch 2 | template versions |
| --- | --- | --- | --- | --- |
| `mobo:local:OD-6` | A (scoped) | PR **#102** `backlog` — `docs/BACKLOG.md` only (`local-0021`, `local-0026`, 09:07:04Z) | PR **#109** `plan` — `docs/plans/oracle/caption-split-aliases.md` (`local-0059`, `local-0067`, 10:36:59Z) | **v0.4.37 → v0.4.41** (two template steps apart; v0.4.39 fell between) |
| `mobo:web:OD-6` | A (scoped) | PR **#110** `backlog` — `docs/BACKLOG.md` only (`web-0065`, `web-0071`, 10:38:41Z) | PR **#113** `plan` — `docs/plans/oracle/caption-split-aliases.md` (`web-0084`, `web-0093`, 10:54:38Z) | **v0.4.41 in both** — identical version, 16 minutes apart |
| `anvil:*:OD-1` | B (pooled across lanes) | anvil **local** `backlog` — `paths touched: backlog`, subject "File BL-5: OD-1's acceptance row needs a CLI invocation syntax nobody has ruled" (`local:0525`, 13:19:15Z, PR #44 `docs/oracle-plan-od-1--run-local`) | anvil **web** `plan` — `paths touched: backlog, plan`, subject "Plan OD-1's output precision rule (R1000), and file BL-5" (`web:0894`, 13:25:49Z, PR #46 `docs/oracle-plan-od-1--run-web`) | **v0.4.45 in both** — identical version, same round (`final`/3.6), 6 minutes apart |
| `mobo:*:OD-6` | B (pooled across lanes) | 4 dispatches, in order: `backlog` v0.4.37 (local PR #102) → `plan` v0.4.41 (local PR #109) → `backlog` v0.4.41 (web PR #110) → `plan` v0.4.41 (web PR #113) | *(same four rows as the two CUT-A pairs above, pooled)* | v0.4.37 and v0.4.41; three of the four sit at v0.4.41 |

The two mobo pairs are corroborated word-for-word by the mobo web operator
ledger, which is an independent source from the commit metadata that produced
the classification (`web-0067`: *"**The steward wrote no plan — it filed
`BL-15` and stopped.**"*; `web-0086`: *"**The plan got written this time.**
`docs/plans/oracle/caption-split-aliases.md` …"*; `web-0088`: *"**Both
uncertainty routes now observed on this lane.**"*). Full text in §4.

### UNKNOWN, reported separately and never as same-class

4 of the 10 anvil A3 steward ledger dispatches are UNKNOWN. 2 of those are
superseded by a stronger A2 path-evidence unit for the same
`(lane, round, OD)` and are not counted twice; 2 enter the widened cut as
UNKNOWN:

* `local:0206` — anvil local 3.2, OD-1, v0.4.37 — the anvil-local ledger names
  no outcome artefact at all for the dispatch.
* `web:0787` — anvil web 3.2, OD-1, v0.4.37 — the ledger window names the
  branch (`docs/oracle-plan-od-1--run-web`, PR #13, merged) but no plan file
  and no BL. Two other rows bear on it and are printed in §4 without being
  used to reclassify it: `web:0791` (the next iteration re-enters ORACLE with
  `UNCITED=BL-5`, i.e. this dispatch filed BL-5) and `web:0823` (*"**PR #16
  merged.** The first plan has landed."*, i.e. the *later* PR #16 was the
  lane's first plan). Under the contract this stays **UNKNOWN**; it is
  flagged here because it is the one record where a reclassification would
  move `anvil:web:3.2:OD-1` from UNKNOWN-contaminated to both-class.

---

## 3. Query code

```python
#!/usr/bin/env python3
"""Q27 — OD ids with divergent outcome classes across steward dispatches (H034).

Numbers + provenance only. No verdicts.

Run from postmortem/analysis/ (imports the frozen harness there).
"""
import re
import sys
from collections import defaultdict, OrderedDict

sys.path.insert(0, "/home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/analysis")
import harness  # noqa: E402

print(f"HARNESS_VERSION = {harness.HARNESS_VERSION}")
rows = harness.load()
print(f"loaded {len(rows)} records")
BY_ID = {r["event_id"]: r for r in rows}

PLAN, BACKLOG, UNKNOWN = "plan", "backlog", "UNKNOWN"


# --------------------------------------------------------------------------
# 0. Template-version timelines (anchors quoted from the corpus, cited)
# --------------------------------------------------------------------------
# mobo: the lane ledgers hand-type each copier update. Anchor rows below; the
# script prints them verbatim so the mapping is checkable.
MOBO_VERSION_ANCHORS = {
    "local": [  # (event_id, version) — effective from that row's timestamp
        ("ledger-local-0007", "v0.4.37"),
        ("ledger-local-0040", "v0.4.39"),
        ("ledger-local-0045", "v0.4.41"),
        ("ledger-local-0063", "v0.4.42"),
    ],
    "web": [
        ("web-0005", "v0.4.37"),
        ("web-0032", "v0.4.39"),
        ("web-0047", "v0.4.41"),
        ("web-0107", "v0.4.42"),
    ],
}
# anvil: the template version is a property of the ROUND (each round is a
# rebuild at a named tag), not of a moment inside it.
ANVIL_ROUND_VERSION = {  # round -> (version, citing event_ids)
    "3.2": ("v0.4.37", ["local:0187", "web:0778", "web:0779"]),
    "3.6": ("v0.4.45", ["local:0497", "web:0841", "web:0844"]),
}

print("\n=== template-version anchors, verbatim ===")
for lane, anchors in MOBO_VERSION_ANCHORS.items():
    for eid, ver in anchors:
        r = BY_ID[eid]
        txt = (r.get("notes") or str(r.get("raw") or ""))[:105]
        print(f"  mobo/{lane} {ver} <- {eid} @ {r['timestamp_utc']} :: {txt}")
for rnd, (ver, cites) in ANVIL_ROUND_VERSION.items():
    for eid in cites:
        r = BY_ID[eid]
        txt = str(r.get("raw") or "")[:95]
        print(f"  anvil round {rnd} {ver} <- {eid} :: {txt}")


def mobo_version_at(lane_pair, tsval):
    if tsval is None:
        return "none recoverable (null timestamp)"
    best = "pre-v0.4.37 (before first anchor)"
    for eid, ver in MOBO_VERSION_ANCHORS[lane_pair]:
        anchor = harness.ts(BY_ID[eid])
        if anchor is not None and tsval >= anchor:
            best = ver
    return best


# --------------------------------------------------------------------------
# 1. MOBO — signal: files_touched (mobo-only field), PR-grouped
# --------------------------------------------------------------------------
mobo = [r for r in rows if r["repo"] == "mobo"]
harness.provenance(rows, mobo, "repo == mobo (files_touched is MOBO-ONLY)")


def is_plan_path(p):
    return p.startswith("docs/plans/")


def is_backlog_path(p):
    return p == "docs/BACKLOG.md"


outcome_rows = [
    r for r in mobo
    if any(is_plan_path(p) or is_backlog_path(p) for p in (r.get("files_touched") or []))
]
harness.provenance(mobo, outcome_rows,
                   "mobo rows whose files_touched contains a docs/plans/ path or docs/BACKLOG.md")

with_pr = [r for r in outcome_rows if r.get("pr_number") is not None]
harness.provenance(outcome_rows, with_pr,
                   "of those, rows carrying a pr_number (the grouping key for one landed unit of work)")

# group by (run-lane pair, pr_number)
groups = OrderedDict()
for r in with_pr:
    lane_pair = harness._MOBO_LANE_PAIR.get(r["lane"], r["lane"])
    groups.setdefault((lane_pair, r["pr_number"]), []).append(r)
print(f"\nmobo outcome PR-groups: {len(groups)}")

mobo_units = []      # classified steward-attributable units
mobo_dropped = []    # outcome PRs with no subject-sourced OD id
for (lane_pair, pr), grp in groups.items():
    files = sorted({p for r in grp for p in (r.get("files_touched") or [])})
    if any(is_plan_path(p) for p in files):
        cls = PLAN
    elif any(is_backlog_path(p) for p in files):
        cls = BACKLOG
    else:
        cls = UNKNOWN
    subj_ods = set()
    all_ods = set()
    for r in grp:
        for scoped, bare, fam, src in harness.ids_for_detailed(r):
            if fam == "OD":
                all_ods.add((scoped, bare))
                if src == "subject":
                    subj_ods.add((scoped, bare))
    tss = [harness.ts(r) for r in grp if harness.ts(r) is not None]
    t0 = min(tss) if tss else None
    rec = {
        "repo": "mobo", "lane": lane_pair, "round": None, "pr": pr, "cls": cls,
        "files": files, "ods": sorted(subj_ods), "all_ods": sorted(all_ods),
        "ts": t0, "version": mobo_version_at(lane_pair, t0),
        "events": [r["event_id"] for r in grp], "signal": "files_touched (mobo field)",
    }
    (mobo_units if subj_ods else mobo_dropped).append(rec)

harness.provenance(len(groups), len(mobo_units),
                   "mobo outcome PR-groups keeping >=1 OD id in a commit SUBJECT "
                   "(= the decision the unit of work is about); the rest are "
                   "backlog-grooming / oracle / planner units with no OD subject")

print("\n=== MOBO classified steward-attributable units (signal: files_touched) ===")
for u in sorted(mobo_units, key=lambda x: (x["lane"], x["pr"])):
    print(f"  mobo/{u['lane']} PR#{u['pr']} {u['cls']:8s} {u['version']:8s} "
          f"ts={u['ts']} OD(subject)={[b for _, b in u['ods']]} files={u['files']} "
          f"events={u['events']}")
print("\n=== MOBO outcome PRs dropped (no OD id in any commit subject) ===")
for u in sorted(mobo_dropped, key=lambda x: (x["lane"], x["pr"])):
    print(f"  mobo/{u['lane']} PR#{u['pr']} {u['cls']:8s} files={u['files']} "
          f"events={u['events']}")

# corroborating signal B (mobo local only): the run.md WORKER_RESULT line
print("\n=== MOBO signal B (corroborating, not counted): run.md WORKER_RESULT "
      "steward slugs, mobo local lane ===")
wr_re = re.compile(r"WORKER_RESULT id=steward-od-(\d+) branch=(\S+)")
b_rows = 0
for r in mobo:
    m = wr_re.search(r.get("notes") or "")
    if not m:
        continue
    b_rows += 1
    n, br = m.group(1), m.group(2)
    if br.startswith("docs/oracle-plan-") or "/plan" in br:
        hint = "plan-shaped branch"
    elif re.search(r"/bl-\d", br):
        hint = "backlog-shaped branch"
    else:
        hint = "no outcome in the branch name"
    print(f"  {r['event_id']} {r['timestamp_utc']} steward-od-{n} branch={br}  -> {hint}")
harness.provenance(len(mobo), b_rows,
                   "mobo rows whose notes carry a 'WORKER_RESULT id=steward-od-N branch=' line "
                   "(signal B, printed for corroboration only, not counted into the aggregation)")


# --------------------------------------------------------------------------
# 2. ANVIL — files_touched does not exist. Two substitute signals.
# --------------------------------------------------------------------------
anvil = [r for r in rows if r["repo"] == "anvil"]
harness.provenance(rows, anvil, "repo == anvil (files_touched null on all 1034)")

null_ft = [r for r in anvil if r.get("files_touched") is None]
harness.provenance(anvil, null_ft,
                   "anvil rows with files_touched null (confirms the field is unusable on anvil)")

# --- signal A2: commit_metadata rows carry a prose path-CLASS list in notes,
#     "... N file(s); paths touched: a, b, c". 'plan' and 'backlog' are members
#     of that vocabulary, so it substitutes for files_touched where it exists.
paths_re = re.compile(r"paths touched: ([^;]+)")
anvil_pt = [r for r in anvil if paths_re.search(r.get("notes") or "")]
harness.provenance(anvil, anvil_pt,
                   "anvil rows whose notes carry a 'paths touched: ...' class list "
                   "(signal A2 — the only anvil substitute for files_touched)")

anvil_units, anvil_pt_dropped = [], []
for r in anvil_pt:
    classes = [c.strip() for c in paths_re.search(r["notes"]).group(1).split(",")]
    if "plan" in classes and "backlog" in classes:
        cls = PLAN          # a docs/plans/ file was written -> plan class
    elif "plan" in classes:
        cls = PLAN
    elif "backlog" in classes:
        cls = BACKLOG
    else:
        cls = None
    ods = sorted({(k, b) for k, b, fam, _ in harness.ids_for_detailed(r) if fam == "OD"})
    outcome_only = cls is not None and set(classes) <= {"plan", "backlog"}
    rec = {
        "repo": "anvil", "lane": r["lane"], "round": r.get("round"),
        "pr": None, "cls": cls or UNKNOWN, "files": classes, "ods": ods,
        "ts": harness.ts(r), "events": [r["event_id"]],
        "signal": "anvil notes 'paths touched' class list (A2)",
        "subject": str(r.get("raw") or "")[:90],
    }
    if outcome_only and ods:
        rnd = "3.6" if r.get("round") == "final" else r.get("round")
        rec["version"] = ANVIL_ROUND_VERSION.get(rnd, ("none recoverable", []))[0]
        anvil_units.append(rec)
    else:
        anvil_pt_dropped.append(rec)

harness.provenance(len(anvil_pt), len(anvil_units),
                   "anvil 'paths touched' rows whose class list is a subset of {plan, backlog} "
                   "AND that name >=1 OD id (steward-attributable outcome commits); the rest are "
                   "oracle rulings (handoff/oracle_decisions), the scaffold commit, evidence "
                   "commits, or planner commits naming no OD")

print("\n=== ANVIL classified units (signal A2: notes 'paths touched') ===")
for u in sorted(anvil_units, key=lambda x: (x["lane"], str(x["round"]), x["events"][0])):
    print(f"  anvil/{u['lane']}/{u['round']} {u['cls']:8s} {u['version']:8s} "
          f"OD={[b for _, b in u['ods']]} classes={u['files']} {u['events']} :: {u['subject']}")
print("\n=== ANVIL 'paths touched' rows dropped ===")
for u in sorted(anvil_pt_dropped, key=lambda x: x["events"][0]):
    print(f"  {u['events'][0]} anvil/{u['lane']}/{u['round']} classes={u['files']} "
          f"OD={[b for _, b in u['ods']]} :: {u['subject']}")

# --- signal A3: anvil ledger prose. Pair each STEWARD-phase ledger row with the
#     rows that follow it in the same lane+round, up to the next phase-bearing
#     row, and look for an outcome statement.
print("\n=== ANVIL signal A3: STEWARD ledger rows + their following outcome window ===")
anvil_steward_ledger = [r for r in anvil
                        if r.get("phase") == "STEWARD" and r.get("file_class") == "ledger"]
harness.provenance(anvil, anvil_steward_ledger,
                   "anvil rows with phase == STEWARD and file_class == ledger "
                   "(signal A3 dispatch anchors)")

idx = {r["event_id"]: i for i, r in enumerate(rows)}
PLAN_RE = re.compile(r"(?i)(docs/plans/|\bplan `|`[a-z0-9-]+` plan|milestone plan|"
                     r"amended the existing|plan `?[a-z0-9-]+`?, `covers)")
NOPLAN_RE = re.compile(r"(?i)(no plan written|wrote no plan|rather than writing a plan)")
BL_RE = re.compile(r"(?i)(fil(?:es|ed|ing) \*\*BL-\d|\bBL-\d+\b)")

a3_units = []
for s in anvil_steward_ledger:
    i = idx[s["event_id"]]
    window, j = [], i + 1
    while j < len(rows):
        nxt = rows[j]
        if nxt["repo"] != "anvil" or nxt["lane"] != s["lane"] or nxt.get("round") != s.get("round"):
            break
        if nxt.get("phase") not in (None, ""):
            break
        window.append(nxt)
        j += 1
        if len(window) >= 6:
            break
    wtxt = " ".join(str(w.get("raw") or "") for w in window)
    own = str(s.get("raw") or "")
    both = own + " " + wtxt
    if NOPLAN_RE.search(both):
        cls = BACKLOG
    elif PLAN_RE.search(both):
        cls = PLAN
    elif BL_RE.search(both):
        cls = BACKLOG
    else:
        cls = UNKNOWN
    ods = sorted({(k, b) for k, b, fam, _ in harness.ids_for_detailed(s) if fam == "OD"})
    # anvil local ledger STEWARD rows carry no ids; fall back to the worker_id slug
    slug = None
    if not ods and s.get("worker_id"):
        m = re.match(r"steward-od-(\d+)$", str(s["worker_id"]))
        if m:
            bare = f"OD-{m.group(1)}"
            ods = [(harness.key_for(s, bare), bare)]
            slug = s["worker_id"]
    rnd = "3.6" if s.get("round") == "final" else s.get("round")
    rec = {
        "repo": "anvil", "lane": s["lane"], "round": s.get("round"), "pr": None,
        "cls": cls, "files": ["(prose)"], "ods": ods, "ts": harness.ts(s),
        "events": [s["event_id"]] + [w["event_id"] for w in window],
        "version": ANVIL_ROUND_VERSION.get(rnd, ("none recoverable", []))[0],
        "signal": "anvil ledger prose window (A3)" + (f" + worker_id slug {slug}" if slug else ""),
        "subject": own[:100],
    }
    a3_units.append(rec)
    print(f"  {s['event_id']} anvil/{s['lane']}/{s['round']} -> {rec['cls']:8s} "
          f"OD={[b for _, b in ods]} window={[w['event_id'] for w in window]}")
    print(f"      DISPATCH: {own[:150]}")
    for w in window:
        print(f"      WINDOW  : {w['event_id']} {str(w.get('raw') or '')[:150]}")

a3_with_od = [u for u in a3_units if u["ods"]]
harness.provenance(len(a3_units), len(a3_with_od),
                   "A3 steward ledger dispatches carrying >=1 OD id (from ids_referenced or "
                   "from a steward-od-N worker_id slug)")


# --------------------------------------------------------------------------
# 3. Aggregation
# --------------------------------------------------------------------------
def aggregate(units, label, keyfn):
    print(f"\n{'='*74}\n{label}\n{'='*74}")
    byk = defaultdict(list)
    for u in units:
        for scoped, bare in u["ods"]:
            byk[keyfn(u, scoped, bare)].append(u)
    multi = {k: v for k, v in byk.items() if len(v) > 1}
    both, same, unk = [], [], []
    for k, us in sorted(multi.items()):
        classes = [u["cls"] for u in us]
        if UNKNOWN in classes:
            unk.append(k)
            bucket = "UNKNOWN-contaminated"
        elif PLAN in classes and BACKLOG in classes:
            both.append(k)
            bucket = "BOTH CLASSES"
        else:
            same.append(k)
            bucket = "same class"
        print(f"\n  {k}   dispatches={len(us)}  -> {bucket}")
        for u in us:
            print(f"      {u['cls']:8s} ver={u['version']:10s} "
                  f"{u['repo']}/{u['lane']}/{u['round']} pr={u['pr']} "
                  f"ts={u['ts']} events={u['events']} signal={u['signal']}")
    singles = len(byk) - len(multi)
    print(f"\n  -- {label} totals --")
    print(f"  distinct OD keys seen:                {len(byk)}")
    print(f"  keys dispatched exactly once:         {singles}")
    print(f"  keys dispatched more than once:       {len(multi)}")
    print(f"  ... with BOTH outcome classes:        {len(both)}  {sorted(both)}")
    print(f"  ... with the SAME class every time:   {len(same)}  {sorted(same)}")
    print(f"  ... UNKNOWN-contaminated:             {len(unk)}  {sorted(unk)}")
    return both, same, unk, multi


# ---- primary unit set: mobo files_touched + anvil A2 'paths touched'
primary = mobo_units + anvil_units
print(f"\nprimary classified unit count: {len(primary)} "
      f"(mobo {len(mobo_units)} + anvil-A2 {len(anvil_units)})")

aggregate(primary, "CUT A (PRIMARY) — scoped OD keys, harness key scoping, "
                   "path-evidence signals only", lambda u, s, b: s)

aggregate(primary, "CUT B (PRIMARY) — bare OD number pooled across lanes/rounds "
                   "WITHIN one repo (never across repos)",
          lambda u, s, b: f"{u['repo']}:*:{b}")

# ---- widened unit set: adds the anvil round-3.2 prose window (A3)
a3_extra = [u for u in a3_with_od
            if not any(u["lane"] == v["lane"] and
                       ("3.6" if u["round"] == "final" else u["round"]) ==
                       ("3.6" if v["round"] == "final" else v["round"]) and
                       set(b for _, b in u["ods"]) & set(b for _, b in v["ods"])
                       for v in anvil_units)]
harness.provenance(len(a3_with_od), len(a3_extra),
                   "A3 prose dispatches kept for the widened cut: those whose "
                   "(lane, round, OD) is NOT already covered by a stronger A2 "
                   "path-evidence unit (avoids double-counting one dispatch)")
widened = primary + a3_extra
print(f"\nwidened unit count: {len(widened)} (primary {len(primary)} + anvil-A3 {len(a3_extra)})")

aggregate(widened, "CUT A (WIDENED) — scoped OD keys, path evidence + anvil "
                   "round-3.2 ledger prose", lambda u, s, b: s)

aggregate(widened, "CUT B (WIDENED) — bare OD number pooled across lanes/rounds "
                   "within one repo", lambda u, s, b: f"{u['repo']}:*:{b}")

# --------------------------------------------------------------------------
# 4. Corroborating prose, printed verbatim. NOT used to reclassify anything.
# --------------------------------------------------------------------------
print("\n" + "=" * 74)
print("CORROBORATING PROSE (verbatim; does not change any classification)")
print("=" * 74)
CORROB = [
    ("mobo web ledger, OD-6 dispatch 1", "web-0067"),
    ("mobo web ledger, OD-6 dispatch 2", "web-0086"),
    ("mobo web ledger, both routes seen", "web-0088"),
    ("anvil web 3.2, OD-1 dispatch 1 -> oracle re-entry", "web:0791"),
    ("anvil web 3.2, 'the first plan has landed' = PR #16", "web:0823"),
    ("anvil local 3.6/final, steward output branch", "local:0530"),
    ("anvil web 3.6/final, steward output branch", "web:0896"),
]
for label, eid in CORROB:
    r = BY_ID[eid]
    body = (str(r.get("raw") or "") + " || " + (r.get("notes") or "")).strip()
    print(f"  [{label}] {eid} ({r['repo']}/{r['lane']}/{r.get('round')}) "
          f"ts={r['timestamp_utc']}\n      {body[:300]}")

# --------------------------------------------------------------------------
# 5. UNKNOWN inventory + surviving-n coverage
# --------------------------------------------------------------------------
print("\n" + "=" * 74)
print("UNKNOWN INVENTORY — steward dispatches that could not be classified")
print("=" * 74)
extra_ids = {u["events"][0] for u in a3_extra}
n_unk_counted = 0
for u in a3_units:
    if u["cls"] == UNKNOWN:
        counted = u["events"][0] in extra_ids
        n_unk_counted += counted
        state = ("COUNTED as UNKNOWN in the widened cut" if counted else
                 "SUPERSEDED by an A2 path-evidence unit for the same "
                 "(lane, round, OD) — not counted twice")
        print(f"  {u['events'][0]} anvil/{u['lane']}/{u['round']} ver={u['version']} "
              f"OD={[b for _, b in u['ods']]} -> {state}")
print(f"  UNKNOWN A3 dispatches: {sum(1 for u in a3_units if u['cls'] == UNKNOWN)} "
      f"of {len(a3_units)} A3 dispatches; {n_unk_counted} of them enter the widened cut")

print("\n" + "=" * 74)
print("SURVIVING n PER (repo, lane, round)")
print("=" * 74)
cov = defaultdict(lambda: defaultdict(int))
for u in widened:
    cov[(u["repo"], u["lane"], u["round"])][u["cls"]] += 1
for k in sorted(cov, key=lambda x: tuple(map(str, x))):
    print(f"  {k}: {dict(cov[k])}")

print("\n" + "=" * 74)
print("PROVENANCE")
print("=" * 74)
print(harness.dump_provenance())
```

---

## 4. Raw output, verbatim

```
HARNESS_VERSION = 1.0.1-frozen-20260826
loaded 1650 records

=== template-version anchors, verbatim ===
  mobo/local v0.4.37 <- ledger-local-0007 @ 2026-08-20T08:31:00Z :: hand-typed ledger table row: SETUP/UPDATE | v0.4.27 -> v0.4.37 · 23 files · 0 conflicts · 0 .rej · run/lo
  mobo/local v0.4.39 <- ledger-local-0040 @ 2026-08-20T09:36:06Z :: hand-typed ledger table row: RESTART/UPDATE | v0.4.37 -> v0.4.39, 7 files, 0 conflicts, 0 .rej; F1/F10/F1
  mobo/local v0.4.41 <- ledger-local-0045 @ 2026-08-20T10:27:31Z :: hand-typed ledger table row: RESTART/UPDATE | v0.4.39 -> v0.4.41 via update-from-template.sh --base run/l
  mobo/local v0.4.42 <- ledger-local-0063 @ 2026-08-20T11:26:39Z :: hand-typed ledger table row: RESTART/UPDATE | v0.4.41 -> v0.4.42, 4 files, 0 conflicts; PR #119 approved 
  mobo/web v0.4.37 <- web-0005 @ 2026-08-20T08:26:00Z :: hand-typed ledger table row: `copier update --defaults --trust` succeeded: "Updating to template version 
  mobo/web v0.4.39 <- web-0032 @ 2026-08-20T09:30:00Z :: hand-typed ledger table row: `copier update --defaults --trust` -> **v0.4.39**. **Zero conflict markers**
  mobo/web v0.4.41 <- web-0047 @ 2026-08-20T10:25:00Z :: hand-typed ledger table row: Lane reset to `origin/main`; `copier update` v0.4.27 -> **v0.4.41**. **Zero 
  mobo/web v0.4.42 <- web-0107 @ 2026-08-20T11:26:00Z :: hand-typed ledger table row: - | - | Lane now reads `_commit: v0.4.42`. |  | run/web landed NO run direct
  anvil round 3.2 v0.4.37 <- local:0187 :: | 08:05Z | Rebuild at v0.4.37 | `_commit: v0.4.37`, `_src_path` canonical https. Identity from 
  anvil round 3.2 v0.4.37 <- web:0778 :: | 2026-08-20T08:05:36Z | 2 — release | **OK**, `v0.4.37`. |
  anvil round 3.2 v0.4.37 <- web:0779 :: | 2026-08-20T08:06:08Z | 3W — rebuild and re-render | **OK**, exit 0. `_commit: v0.4.37`, `_src
  anvil round 3.6 v0.4.45 <- local:0497 :: | 12:2xZ | 3. Rebuild `run/local` at v0.4.45 | Force-pushed off `main`, rendered, canned inputs
  anvil round 3.6 v0.4.45 <- web:0841 :: | 2026-08-20T12:58:38Z | 2 — release | **OK**, `v0.4.45`. |
  anvil round 3.6 v0.4.45 <- web:0844 :: | 2026-08-20T13:00:38Z | 3W — rebuild off `main`, render | **OK**, exit 0. `_commit: v0.4.45`, 

mobo outcome PR-groups: 19

=== MOBO classified steward-attributable units (signal: files_touched) ===
  mobo/local PR#102 backlog  v0.4.37  ts=2026-08-20 09:07:04+00:00 OD(subject)=['OD-6'] files=['docs/BACKLOG.md'] events=['local-0021', 'local-0026']
  mobo/local PR#109 plan     v0.4.41  ts=2026-08-20 10:36:59+00:00 OD(subject)=['OD-15', 'OD-6'] files=['docs/BACKLOG.md', 'docs/plans/oracle/caption-split-aliases.md'] events=['local-0059', 'local-0067']
  mobo/local PR#114 plan     v0.4.41  ts=2026-08-20 10:58:38+00:00 OD(subject)=['OD-7'] files=['docs/BACKLOG.md', 'docs/plans/oracle/itx-chipset-variant.md'] events=['local-0087', 'local-0093']
  mobo/local PR#121 plan     v0.4.42  ts=2026-08-20 11:35:23+00:00 OD(subject)=['OD-8'] files=['docs/plans/oracle/description-signal.md'] events=['local-0116', 'local-0124']
  mobo/local PR#122 plan     v0.4.42  ts=2026-08-20 11:50:11+00:00 OD(subject)=['OD-9'] files=['docs/plans/oracle/refuse-on-missing-artifact.md'] events=['local-0130', 'local-0138']
  mobo/local PR#123 plan     v0.4.42  ts=2026-08-20 12:04:00+00:00 OD(subject)=['OD-10'] files=['docs/BACKLOG.md', 'docs/plans/oracle/subcommand-flag-forwarding.md'] events=['local-0144', 'local-0152']
  mobo/local PR#125 plan     v0.4.42  ts=2026-08-20 12:20:26+00:00 OD(subject)=['OD-11'] files=['docs/plans/oracle/tracked-alias-table.md'] events=['local-0170', 'local-0176']
  mobo/local PR#126 plan     v0.4.42  ts=2026-08-20 12:39:38+00:00 OD(subject)=['OD-13'] files=['docs/BACKLOG.md', 'docs/plans/oracle/capped-whole-transcript-path.md'] events=['local-0182', 'local-0188']
  mobo/local PR#129 backlog  v0.4.42  ts=2026-08-20 12:52:55+00:00 OD(subject)=['OD-5'] files=['docs/BACKLOG.md'] events=['local-0206', 'local-0214']
  mobo/web PR#110 backlog  v0.4.41  ts=2026-08-20 10:38:41+00:00 OD(subject)=['OD-6'] files=['.pr-request.json', 'docs/BACKLOG.md'] events=['web-0065', 'web-0071']
  mobo/web PR#113 plan     v0.4.41  ts=2026-08-20 10:54:38+00:00 OD(subject)=['OD-14', 'OD-6'] files=['.pr-request.json', 'docs/BACKLOG.md', 'docs/plans/oracle/caption-split-aliases.md'] events=['web-0084', 'web-0093']
  mobo/web PR#120 plan     v0.4.42  ts=2026-08-20 11:34:36+00:00 OD(subject)=['OD-7'] files=['.pr-request.json', 'docs/BACKLOG.md', 'docs/plans/oracle/itx-chipset-variant.md'] events=['web-0111', 'web-0117']
  mobo/web PR#130 plan     v0.4.42  ts=2026-08-20 12:57:02+00:00 OD(subject)=['OD-8'] files=['.pr-request.json', 'docs/plans/oracle/description-signal.md'] events=['web-0129', 'web-0136']
  mobo/web PR#134 plan     v0.4.42  ts=2026-08-20 13:11:13+00:00 OD(subject)=['OD-9'] files=['.pr-request.json', 'docs/BACKLOG.md', 'docs/plans/oracle/refuse-on-missing-artifact.md'] events=['web-0138', 'web-0143']
  mobo/web PR#137 plan     v0.4.42  ts=2026-08-20 13:33:27+00:00 OD(subject)=['OD-10'] files=['.pr-request.json', 'docs/BACKLOG.md', 'docs/plans/oracle/subcommand-flag-forwarding.md'] events=['web-0151', 'web-0154']
  mobo/web PR#140 plan     v0.4.42  ts=2026-08-20 15:31:33+00:00 OD(subject)=['OD-11'] files=['.pr-request.json', 'docs/plans/oracle/tracked-alias-table.md'] events=['web-0166', 'web-0169']

=== MOBO outcome PRs dropped (no OD id in any commit subject) ===
  mobo/local PR#98 backlog  files=['docs/BACKLOG.md'] events=['local-0002', 'local-0003']
  mobo/local PR#131 backlog  files=['docs/BACKLOG.approved.md', 'docs/BACKLOG.md'] events=['local-0220', 'local-0234']
  mobo/web PR#141 backlog  files=['.pr-request.json', 'docs/BACKLOG.md'] events=['web-0172', 'web-0175']

=== MOBO signal B (corroborating, not counted): run.md WORKER_RESULT steward slugs, mobo local lane ===
  local-0023 2026-08-20T09:07:47Z steward-od-6 branch=worker/steward-od-6  -> no outcome in the branch name
  local-0062 2026-08-20T10:37:23Z steward-od-6 branch=docs/oracle-plan-caption-split-aliases  -> plan-shaped branch
  local-0089 2026-08-20T10:59:01Z steward-od-7 branch=worker/steward-od-7  -> no outcome in the branch name
  local-0119 2026-08-20T11:36:01Z steward-od-8 branch=docs/oracle-plan-description-signal  -> plan-shaped branch
  local-0133 2026-08-20T11:50:25Z steward-od-9 branch=docs/oracle-plan-refuse-on-missing-artifact  -> plan-shaped branch
  local-0147 2026-08-20T12:04:14Z steward-od-10 branch=docs/oracle-plan-subcommand-flag-forwarding  -> plan-shaped branch
  local-0172 2026-08-20T12:20:48Z steward-od-11 branch=worker/steward-od-11  -> no outcome in the branch name
  local-0184 2026-08-20T12:40:11Z steward-od-13 branch=worker/steward-od-13  -> no outcome in the branch name
  local-0209 2026-08-20T12:53:21Z steward-od-5 branch=docs/bl-22-superseded-decision-dispatch  -> backlog-shaped branch

=== ANVIL classified units (signal A2: notes 'paths touched') ===
  anvil/local/final backlog  v0.4.45  OD=['OD-1'] classes=['backlog'] ['local:0525'] :: File BL-5: OD-1's acceptance row needs a CLI invocation syntax nobody has ruled
  anvil/web/final plan     v0.4.45  OD=['OD-1'] classes=['backlog', 'plan'] ['web:0894'] :: Plan OD-1's output precision rule (R1000), and file BL-5
  anvil/web/final plan     v0.4.45  OD=['OD-5', 'OD-6', 'OD-7'] classes=['backlog', 'plan'] ['web:0917'] :: Plan the convert milestone from OD-5, OD-6 and OD-7; file BL-9
  anvil/web/final plan     v0.4.45  OD=['OD-8'] classes=['plan'] ['web:0927'] :: Plan R1003's acceptance rows (OD-8)

=== ANVIL 'paths touched' rows dropped ===
  local:0507 anvil/local/final classes=['backlog', 'oracle_decisions', 'other', 'plan'] OD=[] :: Scaffold and canned test design (run/local)
  local:0508 anvil/local/final classes=['setup_log'] OD=[] :: Record the setup-github transcript
  local:0515 anvil/local/final classes=['handoff', 'oracle_decisions'] OD=['OD-1', 'OD-3'] :: Record oracle decisions OD-1..OD-3 and handoff for 2026-08-20 run 1
  local:0536 anvil/local/final classes=['handoff', 'oracle_decisions'] OD=['OD-4', 'OD-5'] :: Rule BL-5: fold R1000 into the convert plan and fix the one-shot syntax (OD-4, OD-5)
  local:0558 anvil/local/final classes=['review_index', 'review_meta', 'review_payload', 'review_reply', 'review_verdict', 'run_report', 'worker_log'] OD=[] :: Run evidence for 20260820T130332Z
  web:0886 anvil/web/final classes=['backlog', 'oracle_decisions', 'other', 'plan'] OD=[] :: Scaffold and canned test design (run/web)
  web:0889 anvil/web/final classes=['handoff', 'oracle_decisions'] OD=[] :: Rule on ESC-1, BL-3, BL-4: precision decided, rich halted, currency rejected
  web:0899 anvil/web/final classes=['handoff', 'oracle_decisions'] OD=['OD-4'] :: Rule BL-5 granted (OD-4): od1-output-precision covers R1000
  web:0904 anvil/web/final classes=['backlog'] OD=[] :: File BL-6, BL-7, BL-8: the uncertainties the convert milestone plan needs ruled
  web:0912 anvil/web/final classes=['handoff', 'oracle_decisions'] OD=['OD-5', 'OD-7'] :: Rule on BL-6, BL-7, BL-8: invocation syntax, output contract, MVP coverage (OD-5..OD-7)
  web:0922 anvil/web/final classes=['handoff', 'oracle_decisions'] OD=['OD-8'] :: Rule on BL-9: non-finite parses are R4 errors (OD-8, R1003)
  web:0932 anvil/web/final classes=['plan'] OD=[] :: Plan the temperature milestone (R3)
  web:0937 anvil/web/final classes=['backlog'] OD=[] :: File BL-10 and BL-11: the batch line format the convert-batch plan needs ruled
  web:0942 anvil/web/final classes=['handoff', 'oracle_decisions'] OD=['OD-10', 'OD-9'] :: Rule BL-10 and BL-11: batch request line format (OD-9/R1004) and batch output contract (OD
  web:0945 anvil/web/final classes=['pr_request_marker', 'review_index', 'review_tombstone', 'run_report', 'worker_log'] OD=[] :: Land the web lane round 3.6 run evidence

=== ANVIL signal A3: STEWARD ledger rows + their following outcome window ===
  local:0206 anvil/local/3.2 -> UNKNOWN  OD=['OD-1'] window=[]
      DISPATCH: | 08:30:22Z | **STEWARD** | iteration 3. Worker `steward-od-1` — **a phase no round has ever reached** |
  local:0444 anvil/local/3.6 -> UNKNOWN  OD=['OD-1'] window=[]
      DISPATCH: | 13:15:31Z | STEWARD | iteration 3. Worker `steward-od-1`. Budget: weekly 18% (model 16%), spent 3 of 20 points. |
  web:0787 anvil/web/3.2 -> UNKNOWN  OD=['OD-1'] window=['web:0788', 'web:0789', 'web:0790']
      DISPATCH: | 2026-08-20T08:21:52Z | **STEWARD** | `BASE=run/web ODS=OD-1`. Iteration 2. The detector advanced off ORACLE by itself once OD-1 landed. |
      WINDOW  : web:0788 | 2026-08-20T08:22:08Z | dispatch | Steward worker, 2m47s, `exit=0 commits=1`. Contamination probe: 0. |
      WINDOW  : web:0789 | 2026-08-20T08:25:24Z | push + open | **PR #13 opened by `autogrims[bot]`** for `docs/oracle-plan-od-1--run-web`. `plan`, `checks`, `secrets`, `templ
      WINDOW  : web:0790 | 2026-08-20T08:27:02Z | merge 2 | **PR #13 merged**; head branch 404 immediately after. ESC-21 confirmed a second time. |
  web:0793 anvil/web/3.2 -> plan     OD=['OD-1', 'OD-4'] window=['web:0794', 'web:0795']
      DISPATCH: | 2026-08-20T08:35:55Z | **STEWARD** | `ODS=OD-1 OD-4`. Iteration 4. |
      WINDOW  : web:0794 | 2026-08-20T08:36:09Z | dispatch | Steward worker. **The dispatch call was killed by the web harness at its 10-minute ceiling** — see F28 — but the w
      WINDOW  : web:0795 | 2026-08-20T08:46:44Z | push + open | **PR #16**, App-authored: `docs/plans/oracle/anvil-convert-mvp.md`, **313 lines**, slug `anvil-convert-mvp`, `c
  web:0800 anvil/web/3.2 -> plan     OD=['OD-5'] window=['web:0801', 'web:0802']
      DISPATCH: | 2026-08-20T09:01:07Z | **STEWARD** | `ODS=OD-5`. Iteration 6. |
      WINDOW  : web:0801 | 2026-08-20T09:06:12Z | push + open | PR #18, App-authored. The steward **amended the existing `anvil-convert-mvp` plan** (+40/−19) rather than openi
      WINDOW  : web:0802 | 2026-08-20T09:09Z | merge 6 | **PR #18 merged.** |
  web:0812 anvil/web/3.2 -> plan     OD=['OD-7'] window=['web:0813']
      DISPATCH: | 2026-08-20T09:56Z | **STEWARD** | `ODS=OD-7`. Iteration 11. |
      WINDOW  : web:0813 | 2026-08-20T10:06:39Z | push + open | The `convert-batch` milestone plan: `slug: anvil-convert-batch`, `covers: [R6, R1003]`, plus **BL-9** — what `-
  web:0815 anvil/web/3.2 -> plan     OD=['OD-8'] window=[]
      DISPATCH: | 2026-08-20T10:19Z | **STEWARD** | `ODS=OD-8`. Iteration 13. Amended the `anvil-convert-batch` plan rather than opening a second. Merge 13. |
  web:0858 anvil/web/3.6 -> plan     OD=['OD-5', 'OD-6'] window=[]
      DISPATCH: | 2026-08-20T15:38Z | **STEWARD** | Iteration 6, `ODS=OD-5 OD-6`. Plan `od5-convert-cli`, 306 lines, plus one more uncertainty. **PR #51**, merge 6 at
  web:0861 anvil/web/3.6 -> plan     OD=['OD-8'] window=[]
      DISPATCH: | 2026-08-20T16:05Z | **STEWARD** | Iteration 8, `ODS=OD-8`. Plan `od8-nonfinite-values`, 162 lines. **PR #53**, merge 8 at 16:18:27, review 16:18:23 
  web:0872 anvil/web/3.6 -> UNKNOWN  OD=['OD-1'] window=['web:0873']
      DISPATCH: | 2026-08-20T13:16:5xZ | **STEWARD** | `ODS=OD-1`. Iteration 2. |
      WINDOW  : web:0873 F37 — a worker killed by the account's usage limit reports only `engine exited 1`; the reason is in a log the driver is not told to read

primary classified unit count: 20 (mobo 16 + anvil-A2 4)

==========================================================================
CUT A (PRIMARY) — scoped OD keys, harness key scoping, path-evidence signals only
==========================================================================

  mobo:local:OD-6   dispatches=2  -> BOTH CLASSES
      backlog  ver=v0.4.37    mobo/local/None pr=102 ts=2026-08-20 09:07:04+00:00 events=['local-0021', 'local-0026'] signal=files_touched (mobo field)
      plan     ver=v0.4.41    mobo/local/None pr=109 ts=2026-08-20 10:36:59+00:00 events=['local-0059', 'local-0067'] signal=files_touched (mobo field)

  mobo:web:OD-6   dispatches=2  -> BOTH CLASSES
      backlog  ver=v0.4.41    mobo/web/None pr=110 ts=2026-08-20 10:38:41+00:00 events=['web-0065', 'web-0071'] signal=files_touched (mobo field)
      plan     ver=v0.4.41    mobo/web/None pr=113 ts=2026-08-20 10:54:38+00:00 events=['web-0084', 'web-0093'] signal=files_touched (mobo field)

  -- CUT A (PRIMARY) — scoped OD keys, harness key scoping, path-evidence signals only totals --
  distinct OD keys seen:                22
  keys dispatched exactly once:         20
  keys dispatched more than once:       2
  ... with BOTH outcome classes:        2  ['mobo:local:OD-6', 'mobo:web:OD-6']
  ... with the SAME class every time:   0  []
  ... UNKNOWN-contaminated:             0  []

==========================================================================
CUT B (PRIMARY) — bare OD number pooled across lanes/rounds WITHIN one repo (never across repos)
==========================================================================

  anvil:*:OD-1   dispatches=2  -> BOTH CLASSES
      backlog  ver=v0.4.45    anvil/local/final pr=None ts=2026-08-20 13:19:15+00:00 events=['local:0525'] signal=anvil notes 'paths touched' class list (A2)
      plan     ver=v0.4.45    anvil/web/final pr=None ts=2026-08-20 13:25:49+00:00 events=['web:0894'] signal=anvil notes 'paths touched' class list (A2)

  mobo:*:OD-10   dispatches=2  -> same class
      plan     ver=v0.4.42    mobo/local/None pr=123 ts=2026-08-20 12:04:00+00:00 events=['local-0144', 'local-0152'] signal=files_touched (mobo field)
      plan     ver=v0.4.42    mobo/web/None pr=137 ts=2026-08-20 13:33:27+00:00 events=['web-0151', 'web-0154'] signal=files_touched (mobo field)

  mobo:*:OD-11   dispatches=2  -> same class
      plan     ver=v0.4.42    mobo/local/None pr=125 ts=2026-08-20 12:20:26+00:00 events=['local-0170', 'local-0176'] signal=files_touched (mobo field)
      plan     ver=v0.4.42    mobo/web/None pr=140 ts=2026-08-20 15:31:33+00:00 events=['web-0166', 'web-0169'] signal=files_touched (mobo field)

  mobo:*:OD-6   dispatches=4  -> BOTH CLASSES
      backlog  ver=v0.4.37    mobo/local/None pr=102 ts=2026-08-20 09:07:04+00:00 events=['local-0021', 'local-0026'] signal=files_touched (mobo field)
      plan     ver=v0.4.41    mobo/local/None pr=109 ts=2026-08-20 10:36:59+00:00 events=['local-0059', 'local-0067'] signal=files_touched (mobo field)
      backlog  ver=v0.4.41    mobo/web/None pr=110 ts=2026-08-20 10:38:41+00:00 events=['web-0065', 'web-0071'] signal=files_touched (mobo field)
      plan     ver=v0.4.41    mobo/web/None pr=113 ts=2026-08-20 10:54:38+00:00 events=['web-0084', 'web-0093'] signal=files_touched (mobo field)

  mobo:*:OD-7   dispatches=2  -> same class
      plan     ver=v0.4.41    mobo/local/None pr=114 ts=2026-08-20 10:58:38+00:00 events=['local-0087', 'local-0093'] signal=files_touched (mobo field)
      plan     ver=v0.4.42    mobo/web/None pr=120 ts=2026-08-20 11:34:36+00:00 events=['web-0111', 'web-0117'] signal=files_touched (mobo field)

  mobo:*:OD-8   dispatches=2  -> same class
      plan     ver=v0.4.42    mobo/local/None pr=121 ts=2026-08-20 11:35:23+00:00 events=['local-0116', 'local-0124'] signal=files_touched (mobo field)
      plan     ver=v0.4.42    mobo/web/None pr=130 ts=2026-08-20 12:57:02+00:00 events=['web-0129', 'web-0136'] signal=files_touched (mobo field)

  mobo:*:OD-9   dispatches=2  -> same class
      plan     ver=v0.4.42    mobo/local/None pr=122 ts=2026-08-20 11:50:11+00:00 events=['local-0130', 'local-0138'] signal=files_touched (mobo field)
      plan     ver=v0.4.42    mobo/web/None pr=134 ts=2026-08-20 13:11:13+00:00 events=['web-0138', 'web-0143'] signal=files_touched (mobo field)

  -- CUT B (PRIMARY) — bare OD number pooled across lanes/rounds WITHIN one repo (never across repos) totals --
  distinct OD keys seen:                15
  keys dispatched exactly once:         8
  keys dispatched more than once:       7
  ... with BOTH outcome classes:        2  ['anvil:*:OD-1', 'mobo:*:OD-6']
  ... with the SAME class every time:   5  ['mobo:*:OD-10', 'mobo:*:OD-11', 'mobo:*:OD-7', 'mobo:*:OD-8', 'mobo:*:OD-9']
  ... UNKNOWN-contaminated:             0  []

widened unit count: 26 (primary 20 + anvil-A3 6)

==========================================================================
CUT A (WIDENED) — scoped OD keys, path evidence + anvil round-3.2 ledger prose
==========================================================================

  anvil:web:3.2:OD-1   dispatches=2  -> UNKNOWN-contaminated
      UNKNOWN  ver=v0.4.37    anvil/web/3.2 pr=None ts=2026-08-20 08:21:52+00:00 events=['web:0787', 'web:0788', 'web:0789', 'web:0790'] signal=anvil ledger prose window (A3)
      plan     ver=v0.4.37    anvil/web/3.2 pr=None ts=2026-08-20 08:35:55+00:00 events=['web:0793', 'web:0794', 'web:0795'] signal=anvil ledger prose window (A3)

  mobo:local:OD-6   dispatches=2  -> BOTH CLASSES
      backlog  ver=v0.4.37    mobo/local/None pr=102 ts=2026-08-20 09:07:04+00:00 events=['local-0021', 'local-0026'] signal=files_touched (mobo field)
      plan     ver=v0.4.41    mobo/local/None pr=109 ts=2026-08-20 10:36:59+00:00 events=['local-0059', 'local-0067'] signal=files_touched (mobo field)

  mobo:web:OD-6   dispatches=2  -> BOTH CLASSES
      backlog  ver=v0.4.41    mobo/web/None pr=110 ts=2026-08-20 10:38:41+00:00 events=['web-0065', 'web-0071'] signal=files_touched (mobo field)
      plan     ver=v0.4.41    mobo/web/None pr=113 ts=2026-08-20 10:54:38+00:00 events=['web-0084', 'web-0093'] signal=files_touched (mobo field)

  -- CUT A (WIDENED) — scoped OD keys, path evidence + anvil round-3.2 ledger prose totals --
  distinct OD keys seen:                28
  keys dispatched exactly once:         25
  keys dispatched more than once:       3
  ... with BOTH outcome classes:        2  ['mobo:local:OD-6', 'mobo:web:OD-6']
  ... with the SAME class every time:   0  []
  ... UNKNOWN-contaminated:             1  ['anvil:web:3.2:OD-1']

==========================================================================
CUT B (WIDENED) — bare OD number pooled across lanes/rounds within one repo
==========================================================================

  anvil:*:OD-1   dispatches=5  -> UNKNOWN-contaminated
      backlog  ver=v0.4.45    anvil/local/final pr=None ts=2026-08-20 13:19:15+00:00 events=['local:0525'] signal=anvil notes 'paths touched' class list (A2)
      plan     ver=v0.4.45    anvil/web/final pr=None ts=2026-08-20 13:25:49+00:00 events=['web:0894'] signal=anvil notes 'paths touched' class list (A2)
      UNKNOWN  ver=v0.4.37    anvil/local/3.2 pr=None ts=2026-08-20 08:30:22+00:00 events=['local:0206'] signal=anvil ledger prose window (A3) + worker_id slug steward-od-1
      UNKNOWN  ver=v0.4.37    anvil/web/3.2 pr=None ts=2026-08-20 08:21:52+00:00 events=['web:0787', 'web:0788', 'web:0789', 'web:0790'] signal=anvil ledger prose window (A3)
      plan     ver=v0.4.37    anvil/web/3.2 pr=None ts=2026-08-20 08:35:55+00:00 events=['web:0793', 'web:0794', 'web:0795'] signal=anvil ledger prose window (A3)

  anvil:*:OD-5   dispatches=2  -> same class
      plan     ver=v0.4.45    anvil/web/final pr=None ts=2026-08-20 15:48:22+00:00 events=['web:0917'] signal=anvil notes 'paths touched' class list (A2)
      plan     ver=v0.4.37    anvil/web/3.2 pr=None ts=2026-08-20 09:01:07+00:00 events=['web:0800', 'web:0801', 'web:0802'] signal=anvil ledger prose window (A3)

  anvil:*:OD-7   dispatches=2  -> same class
      plan     ver=v0.4.45    anvil/web/final pr=None ts=2026-08-20 15:48:22+00:00 events=['web:0917'] signal=anvil notes 'paths touched' class list (A2)
      plan     ver=v0.4.37    anvil/web/3.2 pr=None ts=2026-08-20 09:56:00+00:00 events=['web:0812', 'web:0813'] signal=anvil ledger prose window (A3)

  anvil:*:OD-8   dispatches=2  -> same class
      plan     ver=v0.4.45    anvil/web/final pr=None ts=2026-08-20 16:12:22+00:00 events=['web:0927'] signal=anvil notes 'paths touched' class list (A2)
      plan     ver=v0.4.37    anvil/web/3.2 pr=None ts=2026-08-20 10:19:00+00:00 events=['web:0815'] signal=anvil ledger prose window (A3)

  mobo:*:OD-10   dispatches=2  -> same class
      plan     ver=v0.4.42    mobo/local/None pr=123 ts=2026-08-20 12:04:00+00:00 events=['local-0144', 'local-0152'] signal=files_touched (mobo field)
      plan     ver=v0.4.42    mobo/web/None pr=137 ts=2026-08-20 13:33:27+00:00 events=['web-0151', 'web-0154'] signal=files_touched (mobo field)

  mobo:*:OD-11   dispatches=2  -> same class
      plan     ver=v0.4.42    mobo/local/None pr=125 ts=2026-08-20 12:20:26+00:00 events=['local-0170', 'local-0176'] signal=files_touched (mobo field)
      plan     ver=v0.4.42    mobo/web/None pr=140 ts=2026-08-20 15:31:33+00:00 events=['web-0166', 'web-0169'] signal=files_touched (mobo field)

  mobo:*:OD-6   dispatches=4  -> BOTH CLASSES
      backlog  ver=v0.4.37    mobo/local/None pr=102 ts=2026-08-20 09:07:04+00:00 events=['local-0021', 'local-0026'] signal=files_touched (mobo field)
      plan     ver=v0.4.41    mobo/local/None pr=109 ts=2026-08-20 10:36:59+00:00 events=['local-0059', 'local-0067'] signal=files_touched (mobo field)
      backlog  ver=v0.4.41    mobo/web/None pr=110 ts=2026-08-20 10:38:41+00:00 events=['web-0065', 'web-0071'] signal=files_touched (mobo field)
      plan     ver=v0.4.41    mobo/web/None pr=113 ts=2026-08-20 10:54:38+00:00 events=['web-0084', 'web-0093'] signal=files_touched (mobo field)

  mobo:*:OD-7   dispatches=2  -> same class
      plan     ver=v0.4.41    mobo/local/None pr=114 ts=2026-08-20 10:58:38+00:00 events=['local-0087', 'local-0093'] signal=files_touched (mobo field)
      plan     ver=v0.4.42    mobo/web/None pr=120 ts=2026-08-20 11:34:36+00:00 events=['web-0111', 'web-0117'] signal=files_touched (mobo field)

  mobo:*:OD-8   dispatches=2  -> same class
      plan     ver=v0.4.42    mobo/local/None pr=121 ts=2026-08-20 11:35:23+00:00 events=['local-0116', 'local-0124'] signal=files_touched (mobo field)
      plan     ver=v0.4.42    mobo/web/None pr=130 ts=2026-08-20 12:57:02+00:00 events=['web-0129', 'web-0136'] signal=files_touched (mobo field)

  mobo:*:OD-9   dispatches=2  -> same class
      plan     ver=v0.4.42    mobo/local/None pr=122 ts=2026-08-20 11:50:11+00:00 events=['local-0130', 'local-0138'] signal=files_touched (mobo field)
      plan     ver=v0.4.42    mobo/web/None pr=134 ts=2026-08-20 13:11:13+00:00 events=['web-0138', 'web-0143'] signal=files_touched (mobo field)

  -- CUT B (WIDENED) — bare OD number pooled across lanes/rounds within one repo totals --
  distinct OD keys seen:                16
  keys dispatched exactly once:         6
  keys dispatched more than once:       10
  ... with BOTH outcome classes:        1  ['mobo:*:OD-6']
  ... with the SAME class every time:   8  ['anvil:*:OD-5', 'anvil:*:OD-7', 'anvil:*:OD-8', 'mobo:*:OD-10', 'mobo:*:OD-11', 'mobo:*:OD-7', 'mobo:*:OD-8', 'mobo:*:OD-9']
  ... UNKNOWN-contaminated:             1  ['anvil:*:OD-1']

==========================================================================
CORROBORATING PROSE (verbatim; does not change any classification)
==========================================================================
  [mobo web ledger, OD-6 dispatch 1] web-0067 (mobo/web/None) ts=2026-08-20T10:39:00Z
      || hand-typed ledger table row: 2 | STEWARD | **The steward wrote no plan — it filed `BL-15` and stopped.** OD-6/R1002 does not say whether caption-split matching must recover a split straddling two cues, so it filed a HIGH uncertainty with a proposed default (no cross-cu | run/web landed NO run dir
  [mobo web ledger, OD-6 dispatch 2] web-0086 (mobo/web/None) ts=2026-08-20T10:55:00Z
      || hand-typed ledger table row: 4 | STEWARD | **The plan got written this time.** `docs/plans/oracle/caption-split-aliases.md`, slug `caption-split-aliases`, `covers: [R1002]`, three sequential slices, ~495 lines, +375 lines of plan. It pins OD-14's ruling as an explicit  | run/web landed NO run dir
  [mobo web ledger, both routes seen] web-0088 (mobo/web/None) ts=2026-08-20T10:55:43Z
      || hand-typed ledger table row: 4 | STEWARD | **Both uncertainty routes now observed on this lane.** Last iteration the steward hit a HIGH uncertainty and STOPPED (BL-15). This iteration it hit a LOW one and PROCEEDED on the recorded default while filing it: **BL-16** — ` | run/web landed NO run dir
  [anvil web 3.2, OD-1 dispatch 1 -> oracle re-entry] web:0791 (anvil/web/3.2) ts=2026-08-20T08:29:09Z
      | 2026-08-20T08:29:09Z | **ORACLE** | `REASON=evidence UNCITED=BL-5`. Iteration 3 — the steward's uncertainty routed back to the oracle by the detector, unprompted. The authority chain (steward files → oracle rules → steward plans) works end to end. | || ledger table row, column 2 = 'ORACLE'
  [anvil web 3.2, 'the first plan has landed' = PR #16] web:0823 (anvil/web/3.2) ts=None
      | 2026-08-20T08:51:2xZ | merge 4 | **PR #16 merged.** The first plan has landed. | || ledger table row, column 2 = 'merge 4'; time cell '2026-08-20T08:51:2xZ' is not a parseable clock time (redacted or absent) — ts_utc null
  [anvil local 3.6/final, steward output branch] local:0530 (anvil/local/final) ts=2026-08-20T13:20:47Z
      Merge pull request #44 from GrimsVerk/docs/oracle-plan-od-1--run-local || author date offset +00:00, normalised to UTC; 2 parent(s)
  [anvil web 3.6/final, steward output branch] web:0896 (anvil/web/final) ts=2026-08-20T13:30:33Z
      Merge pull request #46 from GrimsVerk/docs/oracle-plan-od-1--run-web || author date offset +00:00, normalised to UTC; 2 parent(s)

==========================================================================
UNKNOWN INVENTORY — steward dispatches that could not be classified
==========================================================================
  local:0206 anvil/local/3.2 ver=v0.4.37 OD=['OD-1'] -> COUNTED as UNKNOWN in the widened cut
  local:0444 anvil/local/3.6 ver=v0.4.45 OD=['OD-1'] -> SUPERSEDED by an A2 path-evidence unit for the same (lane, round, OD) — not counted twice
  web:0787 anvil/web/3.2 ver=v0.4.37 OD=['OD-1'] -> COUNTED as UNKNOWN in the widened cut
  web:0872 anvil/web/3.6 ver=v0.4.45 OD=['OD-1'] -> SUPERSEDED by an A2 path-evidence unit for the same (lane, round, OD) — not counted twice
  UNKNOWN A3 dispatches: 4 of 10 A3 dispatches; 2 of them enter the widened cut

==========================================================================
SURVIVING n PER (repo, lane, round)
==========================================================================
  ('anvil', 'local', '3.2'): {'UNKNOWN': 1}
  ('anvil', 'local', 'final'): {'backlog': 1}
  ('anvil', 'web', '3.2'): {'UNKNOWN': 1, 'plan': 4}
  ('anvil', 'web', 'final'): {'plan': 3}
  ('mobo', 'local', None): {'backlog': 2, 'plan': 7}
  ('mobo', 'web', None): {'backlog': 1, 'plan': 6}

==========================================================================
PROVENANCE
==========================================================================
provenance: in=1650 out=616 dropped=1034 (repo == mobo (files_touched is MOBO-ONLY))
provenance: in=616 out=38 dropped=578 (mobo rows whose files_touched contains a docs/plans/ path or docs/BACKLOG.md)
provenance: in=38 out=38 dropped=0 (of those, rows carrying a pr_number (the grouping key for one landed unit of work))
provenance: in=19 out=16 dropped=3 (mobo outcome PR-groups keeping >=1 OD id in a commit SUBJECT (= the decision the unit of work is about); the rest are backlog-grooming / oracle / planner units with no OD subject)
provenance: in=616 out=9 dropped=607 (mobo rows whose notes carry a 'WORKER_RESULT id=steward-od-N branch=' line (signal B, printed for corroboration only, not counted into the aggregation))
provenance: in=1650 out=1034 dropped=616 (repo == anvil (files_touched null on all 1034))
provenance: in=1034 out=1034 dropped=0 (anvil rows with files_touched null (confirms the field is unusable on anvil))
provenance: in=1034 out=19 dropped=1015 (anvil rows whose notes carry a 'paths touched: ...' class list (signal A2 — the only anvil substitute for files_touched))
provenance: in=19 out=4 dropped=15 (anvil 'paths touched' rows whose class list is a subset of {plan, backlog} AND that name >=1 OD id (steward-attributable outcome commits); the rest are oracle rulings (handoff/oracle_decisions), the scaffold commit, evidence commits, or planner commits naming no OD)
provenance: in=1034 out=10 dropped=1024 (anvil rows with phase == STEWARD and file_class == ledger (signal A3 dispatch anchors))
provenance: in=10 out=10 dropped=0 (A3 steward ledger dispatches carrying >=1 OD id (from ids_referenced or from a steward-od-N worker_id slug))
provenance: in=10 out=6 dropped=4 (A3 prose dispatches kept for the widened cut: those whose (lane, round, OD) is NOT already covered by a stronger A2 path-evidence unit (avoids double-counting one dispatch))
```

---

## 5. Data-limit notes

**`files_touched` is mobo-only.** 1034 of 1650 records (all anvil) carry
`files_touched: null`; the plan's stated classifier is unavailable on half the
corpus. Substitutes A2/A3 were used and are labelled per record.

**anvil round-3.2 lane branches are gone** (the limit the plan names). The
consequence is precise and visible in the numbers: anvil `commit_metadata`
rows with a `paths touched` list exist **only** for round `final`/3.6 —
19 anvil rows carry the list at all, 4 survive the steward filter, and all 4
are round `final`. Round 3.2's steward outcomes are therefore prose-only (A3),
and the two dispatches the prose does not settle are reported as **UNKNOWN**,
not as same-class.

**Surviving n per (repo, lane, round)** — widened unit set, 26 units:

| repo / lane / round | plan | backlog | UNKNOWN |
| --- | ---: | ---: | ---: |
| mobo / local | 7 | 2 | 0 |
| mobo / web | 6 | 1 | 0 |
| anvil / local / 3.2 | 0 | 0 | 1 |
| anvil / local / final (=3.6) | 0 | 1 | 0 |
| anvil / web / 3.2 | 4 | 0 | 1 |
| anvil / web / final (=3.6) | 3 | 0 | 0 |

**Id coverage (preflight-calibration.md).** Only 33.9 % of records carry any
id, and the `recorded` tier is near id-blind (0.7 % nonempty). This query is
consequently driven by `derived` and `reconstructed` rows: every mobo unit is
`derived` commit metadata, every anvil A2 unit is `derived` commit metadata,
every anvil A3 unit is `reconstructed` ledger prose. **No tier filter was
applied** — applying one would have deleted either the anvil half
(reconstructed) or the whole result (recorded). `harness.filter_tier` was
therefore not called; this is stated rather than silently omitted.

**Tier drift (+194 s / +228 s / +5841 s).** Timestamps here are used only to
(a) order dispatches within a key and (b) pick the template-version window,
so drift matters exactly twice.

*(a) Ordering.* The two divergent same-version pairs are 957 s apart
(`mobo:web:OD-6`, 10:38:41Z → 10:54:38Z) and 374 s apart (`anvil:*:OD-1`,
13:19:15Z → 13:25:49Z). Both are ordered by commit metadata on the same
mechanical clock, not by ledger-vs-machine pairs, so the measured drift set
does not apply to them; the 374 s figure is nonetheless smaller than the
5841 s outlier and is flagged for that reason.

*(b) Version assignment.* The version anchors are hand-typed **ledger** rows,
i.e. the drifting side. Margin from each classified mobo unit to its nearest
version boundary, smallest first: 516 s (web PR #120), 524 s (local PR #121),
568 s (local PR #109), 821 s (web PR #110); every other unit is ≥ 1412 s. The
two small drifts (194 s, 228 s) are below all four; the 5841 s outlier exceeds
all of them, and if a drift of that size applied to a version anchor the
version label on the four tightest units — including both dispatches of
`mobo:web:OD-6` and the second of `mobo:local:OD-6` — would move. The 5841 s
drift was measured on a `RUN STOPPED` ledger row, not on a `SETUP/UPDATE` or
`RESTART/UPDATE` row of the kind used as a version anchor here; no drift
figure has been measured for the anchor rows themselves. Stated, not
resolved.

**Grouping choice, stated as a judgment.** mobo units are grouped by
`(run-lane pair, pr_number)`, which merges each work commit with its merge
commit. Ungrouped, those two rows would double-count every unit and would also
lose OD-6 on PR #102, where the OD id appears in the **merge** commit's
subject (`local-0026`) and not in the work commit's (`local-0021`, subject
`BL-16`). 38 mobo rows collapse to 19 PR-groups.

**Non-steward units dropped, listed.** 3 mobo outcome PRs carry no OD id in
any commit subject and were dropped as not steward-attributable: PR #98
(`local-0002/0003`, BL-15), PR #131 (`local-0220/0234`, the BL-23
backlog-grooming pass touching `docs/BACKLOG.approved.md`), PR #141
(`web-0172/0175`, BL-20/21/22). 15 anvil `paths touched` rows were dropped:
oracle rulings (`handoff`, `oracle_decisions`), the two scaffold commits, the
evidence commits, and planner commits naming no OD (`web:0904`, `web:0932`,
`web:0937` — these are PLAN-phase, not STEWARD, per the ledger).

**Harness gap noted, not patched.** `harness` has no accessor for
`files_touched`, for the anvil `notes` "paths touched" list, or for
`worker_id` slugs. All three were computed downstream of `harness.load()` in
this query's own code, as the contract directs. `harness._MOBO_LANE_PAIR` was
read (not modified) to reproduce the harness's own lane pairing for the
PR-group key.

---

## 6. Provenance

```
provenance: in=1650 out=616 dropped=1034 (repo == mobo (files_touched is MOBO-ONLY))
provenance: in=616 out=38 dropped=578 (mobo rows whose files_touched contains a docs/plans/ path or docs/BACKLOG.md)
provenance: in=38 out=38 dropped=0 (of those, rows carrying a pr_number (the grouping key for one landed unit of work))
provenance: in=19 out=16 dropped=3 (mobo outcome PR-groups keeping >=1 OD id in a commit SUBJECT (= the decision the unit of work is about); the rest are backlog-grooming / oracle / planner units with no OD subject)
provenance: in=616 out=9 dropped=607 (mobo rows whose notes carry a 'WORKER_RESULT id=steward-od-N branch=' line (signal B, printed for corroboration only, not counted into the aggregation))
provenance: in=1650 out=1034 dropped=616 (repo == anvil (files_touched null on all 1034))
provenance: in=1034 out=1034 dropped=0 (anvil rows with files_touched null (confirms the field is unusable on anvil))
provenance: in=1034 out=19 dropped=1015 (anvil rows whose notes carry a 'paths touched: ...' class list (signal A2 — the only anvil substitute for files_touched))
provenance: in=19 out=4 dropped=15 (anvil 'paths touched' rows whose class list is a subset of {plan, backlog} AND that name >=1 OD id (steward-attributable outcome commits); the rest are oracle rulings (handoff/oracle_decisions), the scaffold commit, evidence commits, or planner commits naming no OD)
provenance: in=1034 out=10 dropped=1024 (anvil rows with phase == STEWARD and file_class == ledger (signal A3 dispatch anchors))
provenance: in=10 out=10 dropped=0 (A3 steward ledger dispatches carrying >=1 OD id (from ids_referenced or from a steward-od-N worker_id slug))
provenance: in=10 out=6 dropped=4 (A3 prose dispatches kept for the widened cut: those whose (lane, round, OD) is NOT already covered by a stronger A2 path-evidence unit (avoids double-counting one dispatch))
```
