"""q29.py — Q29 / H037.

New-BL count on the plan-producing event preceding the anvil web 3.2
ORCHESTRATE (2026-08-20T10:24:29Z), against every plan-producing event
corpus-wide.

Frozen harness only (harness.py 1.0.1-frozen-20260826). Ids read ONLY via
harness.ids_for(). First-seen reuses the shared intermediate
cluster-firstseen-intermediate.json (NOT rebuilt here).

Two readings of "new BL id filed by event E":
  READING A (bl_opened): len(E["bl_opened"]).
  READING B (first-seen): number of BL-family scoped keys in
      harness.ids_for(E) whose first-seen entry in the shared intermediate
      has file_index == E's own file_index.
"""

import json
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(_HERE.parent))

import harness  # noqa: E402

FS_PATH = _HERE / "cluster-firstseen-intermediate.json"
LINES = []


def p(*a):
    line = " ".join(str(x) for x in a)
    LINES.append(line)
    print(line)


rows = harness.load()
for i, r in enumerate(rows):
    r["_fi"] = i

fs_doc = json.loads(FS_PATH.read_text(encoding="utf-8"))
FIRST_SEEN = fs_doc["first_seen"]
p("intermediate: cluster-firstseen-intermediate.json harness_version="
  f"{fs_doc['meta']['harness_version']} distinct_scoped_keys="
  f"{fs_doc['meta']['distinct_scoped_keys']}")
p(f"harness_version(this run)={harness.HARNESS_VERSION} n_records={len(rows)}")
p("")


def bl_keys(rec):
    """BL-family scoped keys referenced by rec, via harness.ids_for_detailed()."""
    return [(k, ident) for k, ident, fam, _src in harness.ids_for_detailed(rec)
            if (fam or "").upper() == "BL"]


def reading_a(rec):
    return list(rec.get("bl_opened") or [])


def reading_b(rec):
    new = []
    for k, ident in bl_keys(rec):
        e = FIRST_SEEN.get(k)
        if e is not None and e["file_index"] == rec["_fi"]:
            new.append(k)
    return new


# ---------------------------------------------------------------- field facts
p("=== FIELD FACTS ===")
n_anvil = sum(1 for r in rows if r["repo"] == "anvil")
n_mobo = sum(1 for r in rows if r["repo"] == "mobo")
ft_null_anvil = sum(1 for r in rows
                    if r["repo"] == "anvil" and r.get("files_touched") is None)
ft_null_mobo = sum(1 for r in rows
                   if r["repo"] == "mobo" and r.get("files_touched") is None)
p(f"records: mobo={n_mobo} anvil={n_anvil} total={len(rows)}")
p(f"files_touched IS NULL: anvil={ft_null_anvil}/{n_anvil} "
  f"mobo={ft_null_mobo}/{n_mobo}")
harness.provenance(n_anvil, ft_null_anvil,
                   "anvil records with files_touched NULL (field is mobo-only)")
bl_nonempty = [r for r in rows if r.get("bl_opened")]
p(f"records with non-empty bl_opened: {len(bl_nonempty)} "
  f"(mobo={sum(1 for r in bl_nonempty if r['repo']=='mobo')}, "
  f"anvil={sum(1 for r in bl_nonempty if r['repo']=='anvil')})")
p("bl_opened carriers by event_class/subclass: " + json.dumps(
    {f"{r['repo']}:{r['event_class']}/{r['event_subclass']}": 1 for r in bl_nonempty}
    and __import__("collections").Counter(
        f"{r['repo']}:{r['event_class']}/{r['event_subclass']}" for r in bl_nonempty)))
p("")

# ------------------------------------------------- (a) target lane, round 3.2
p("=== TARGET WINDOW: repo=anvil lane=web round=3.2 ===")
lane32 = [r for r in rows
          if r["repo"] == "anvil" and r["lane"] == "web" and r.get("round") == "3.2"]
harness.provenance(rows, lane32, "repo==anvil AND lane==web AND round=='3.2'")
p(f"n(anvil web 3.2) = {len(lane32)}")
tiers = __import__("collections").Counter(r["evidence_tier"] for r in lane32)
p(f"evidence_tier in window: {dict(tiers)}")
orch = [r for r in lane32 if r.get("phase") == "ORCHESTRATE"]
p(f"ORCHESTRATE events in window: {len(orch)}")
for r in orch:
    p(f"  ORCHESTRATE event_id={r['event_id']} ts={r['timestamp_utc']} "
      f"file_index={r['_fi']} iteration={r.get('iteration')} "
      f"tier={r['evidence_tier']} files_touched={r.get('files_touched')}")
orch_fi = orch[0]["_fi"]

p("")
p("-- events with a non-null iteration in the window (ordered by file_index) --")
for r in lane32:
    if r.get("iteration") is not None:
        p(f"  fi={r['_fi']} {r['event_id']} it={r['iteration']} "
          f"phase={r.get('phase')} ts={r['timestamp_utc']}")

p("")
p("-- all window events BEFORE the ORCHESTRATE, in file order --")
p("   fi | event_id | ts | it | phase | class/subclass | BL ids | new-BL(A) | new-BL(B)")
before = [r for r in lane32 if r["_fi"] < orch_fi]
harness.provenance(lane32, before, "anvil web 3.2 events at file_index < ORCHESTRATE")
for r in before:
    blk = [ident for _k, ident in bl_keys(r)]
    p(f"   {r['_fi']} | {r['event_id']} | {r['timestamp_utc']} | "
      f"{r.get('iteration')} | {r.get('phase')} | "
      f"{r['event_class']}/{r['event_subclass']} | {blk} | "
      f"{len(reading_a(r))} | {len(reading_b(r))}")

p("")
p("-- candidate 'plan-producing' events in the window (each candidate rule) --")
cand = {}
cand["phase==PLAN"] = [r for r in before if r.get("phase") == "PLAN"]
cand["phase in (PLAN,STEWARD)"] = [r for r in before
                                   if r.get("phase") in ("PLAN", "STEWARD")]
cand["event_class==plan_written"] = [r for r in before
                                     if r["event_class"] == "plan_written"]
cand["files_touched under docs/plans/"] = [
    r for r in before
    if any("docs/plans/" in f for f in (r.get("files_touched") or []))]
for name, lst in cand.items():
    p(f"   rule {name!r}: n={len(lst)} -> "
      f"{[(r['event_id'], r.get('iteration')) for r in lst]}")

p("")
p("-- the two readings of 'the plan-producing event preceding ORCHESTRATE' --")
plan_phase_before = cand["phase==PLAN"]
last_plan_phase = plan_phase_before[-1] if plan_phase_before else None
steward_or_plan = cand["phase in (PLAN,STEWARD)"]
immediately_preceding = steward_or_plan[-1] if steward_or_plan else None
for label, r in (("last phase==PLAN before ORCHESTRATE", last_plan_phase),
                 ("last phase in (PLAN,STEWARD) before ORCHESTRATE",
                  immediately_preceding)):
    if r is None:
        p(f"   {label}: NONE")
        continue
    p(f"   {label}: {r['event_id']} fi={r['_fi']} ts={r['timestamp_utc']} "
      f"it={r.get('iteration')} tier={r['evidence_tier']} "
      f"files_touched={r.get('files_touched')} bl_opened={r.get('bl_opened')} "
      f"ids={harness.ids_for(r)}")
    p(f"      READING A (bl_opened) new-BL = {len(reading_a(r))} {reading_a(r)}")
    p(f"      READING B (first-seen) new-BL = {len(reading_b(r))} {reading_b(r)}")

# the last event before iteration 13, per the plan's literal wording, among
# window events that carry an iteration
it13 = [r for r in lane32 if r.get("iteration") == 13]
p("")
p(f"   events with iteration==13 in window: "
  f"{[(r['event_id'], r.get('phase')) for r in it13]}")
if it13:
    cut = min(r["_fi"] for r in it13)
    prior = [r for r in lane32 if r["_fi"] < cut]
    harness.provenance(lane32, prior,
                       "anvil web 3.2 events strictly before the first iteration==13 event")
    p(f"   last event strictly before iteration 13 (file order): "
      f"{prior[-1]['event_id']} fi={prior[-1]['_fi']} ts={prior[-1]['timestamp_utc']}")
    lp = prior[-1]
    p(f"      class/subclass={lp['event_class']}/{lp['event_subclass']} "
      f"files_touched={lp.get('files_touched')} bl_opened={lp.get('bl_opened')}")
    p(f"      READING A new-BL = {len(reading_a(lp))} {reading_a(lp)}")
    p(f"      READING B new-BL = {len(reading_b(lp))} {reading_b(lp)}")
    p("   NOTE: no event before iteration 13 can be selected by "
      "'files_touched under docs/plans/' — files_touched is NULL on all "
      f"{ft_null_anvil} anvil records.")

# ------------------------------------------- comparison population, corpus-wide
p("")
p("=== COMPARISON POPULATION: plan-producing events corpus-wide ===")

DEFS = {
    # mobo-only definitions (files_touched is mobo-only)
    "M1 mobo files_touched contains 'docs/plans/'": lambda r: (
        r["repo"] == "mobo"
        and any("docs/plans/" in f for f in (r.get("files_touched") or []))),
    "M2 mobo event_class=='plan_written'": lambda r: (
        r["repo"] == "mobo" and r["event_class"] == "plan_written"),
    "M3 mobo M1 OR M2": lambda r: (
        r["repo"] == "mobo"
        and (r["event_class"] == "plan_written"
             or any("docs/plans/" in f for f in (r.get("files_touched") or [])))),
    # anvil definitions (no plan_written class exists on anvil; no files_touched)
    "A1 anvil phase=='PLAN'": lambda r: (
        r["repo"] == "anvil" and r.get("phase") == "PLAN"),
    "A2 anvil phase in ('PLAN','STEWARD')": lambda r: (
        r["repo"] == "anvil" and r.get("phase") in ("PLAN", "STEWARD")),
    # corpus-wide unions used for the H037 comparison
    "U1 = M3 OR A1": lambda r: (
        (r["repo"] == "mobo"
         and (r["event_class"] == "plan_written"
              or any("docs/plans/" in f for f in (r.get("files_touched") or []))))
        or (r["repo"] == "anvil" and r.get("phase") == "PLAN")),
    "U2 = M3 OR A2": lambda r: (
        (r["repo"] == "mobo"
         and (r["event_class"] == "plan_written"
              or any("docs/plans/" in f for f in (r.get("files_touched") or []))))
        or (r["repo"] == "anvil" and r.get("phase") in ("PLAN", "STEWARD"))),
}

Counter = __import__("collections").Counter
summary = {}
for name, pred in DEFS.items():
    pop = [r for r in rows if pred(r)]
    harness.provenance(rows, pop, f"plan-producing definition {name}")
    za = [r for r in pop if len(reading_a(r)) == 0]
    zb = [r for r in pop if len(reading_b(r)) == 0]
    p("")
    p(f"-- {name}: n={len(pop)}")
    p(f"   lanes: {dict(Counter(r['repo'] + ':' + r['lane'] for r in pop))}")
    p(f"   tiers: {dict(Counter(r['evidence_tier'] for r in pop))}")
    p(f"   READING A (bl_opened): zero-new-BL = {len(za)}/{len(pop)} "
      f"({0 if not pop else 100.0*len(za)/len(pop):.1f}%); "
      f">=1 new BL = {len(pop)-len(za)}")
    p(f"   READING A zero-count by lane: "
      f"{dict(Counter(r['repo'] + ':' + r['lane'] for r in za))}")
    p(f"   READING B (first-seen): zero-new-BL = {len(zb)}/{len(pop)} "
      f"({0 if not pop else 100.0*len(zb)/len(pop):.1f}%); "
      f">=1 new BL = {len(pop)-len(zb)}")
    p(f"   READING B zero-count by lane: "
      f"{dict(Counter(r['repo'] + ':' + r['lane'] for r in zb))}")
    p(f"   READING B new-BL count histogram: "
      f"{dict(sorted(Counter(len(reading_b(r)) for r in pop).items()))}")
    p(f"   READING A new-BL count histogram: "
      f"{dict(sorted(Counter(len(reading_a(r)) for r in pop).items()))}")
    # docs/BACKLOG.md co-touch test (mobo only — field is mobo-only)
    mobo_pop = [r for r in pop if r["repo"] == "mobo"]
    with_backlog = [r for r in mobo_pop
                    if any(f.endswith("docs/BACKLOG.md")
                           for f in (r.get("files_touched") or []))]
    p(f"   docs/BACKLOG.md also in files_touched (mobo subset only): "
      f"{len(with_backlog)}/{len(mobo_pop)}")
    summary[name] = (len(pop), len(za), len(zb))

p("")
p("=== PER-EVENT TABLE: union U2 (widest plan-producing definition) ===")
p("   repo:lane:round | event_id | ts | it | phase | class | A | B | BL ids")
u2 = [r for r in rows if DEFS["U2 = M3 OR A2"](r)]
for r in u2:
    mark = "  <== TARGET-CANDIDATE" if (
        r["repo"] == "anvil" and r["lane"] == "web" and r.get("round") == "3.2"
        and r["_fi"] < orch_fi) else ""
    p(f"   {r['repo']}:{r['lane']}:{r.get('round')} | {r['event_id']} | "
      f"{r['timestamp_utc']} | {r.get('iteration')} | {r.get('phase')} | "
      f"{r['event_class']} | {len(reading_a(r))} | {len(reading_b(r))} | "
      f"{[i for _k, i in bl_keys(r)]}{mark}")

p("")
p("=== DIAGNOSTIC (PROSE-DERIVED — NOT USED TO SELECT THE TARGET) ===")
p("The plan's data-limit line forbids inferring the target event from the")
p("ledger's wording. The rows below are listed only so the ambiguity is")
p("visible: anvil web 3.2 events before the ORCHESTRATE whose `raw` text")
p("mentions a plan artefact. They are NOT counted in any definition above.")
prose = [r for r in before
         if "plan" in (r.get("raw") or "").lower()]
harness.provenance(before, prose,
                   "DIAGNOSTIC ONLY: anvil web 3.2 pre-ORCHESTRATE events whose raw text contains 'plan'")
for r in prose:
    p(f"   fi={r['_fi']} {r['event_id']} ts={r['timestamp_utc']} "
      f"it={r.get('iteration')} phase={r.get('phase')} "
      f"class={r['event_class']}/{r['event_subclass']} "
      f"A={len(reading_a(r))} B={len(reading_b(r))} "
      f"BL={[i for _k, i in bl_keys(r)]}")
    p(f"      raw: {(r.get('raw') or '')[:200]}")

p("")
p("=== 'ALL OTHER PLAN-PRODUCING EVENTS' (target candidates excluded) ===")
p("Target candidates excluded = the anvil web 3.2 pre-ORCHESTRATE events that")
p("each definition itself selects.")
for defname in ("U1 = M3 OR A1", "U2 = M3 OR A2"):
    pred = DEFS[defname]
    pop = [r for r in rows if pred(r)]
    tgt = [r for r in pop if r["repo"] == "anvil" and r["lane"] == "web"
           and r.get("round") == "3.2" and r["_fi"] < orch_fi]
    others = [r for r in pop if r not in tgt]
    harness.provenance(pop, others,
                       f"{defname}: excluded anvil web 3.2 pre-ORCHESTRATE target candidates")
    for label, fn in (("A", reading_a), ("B", reading_b)):
        ge1 = sum(1 for r in others if len(fn(r)) >= 1)
        p(f"   {defname} READING {label}: others n={len(others)}, "
          f">=1 new BL = {ge1} ({100.0*ge1/len(others):.1f}%), "
          f"zero = {len(others)-ge1} ({100.0*(len(others)-ge1)/len(others):.1f}%)")

p("")
p("=== SUMMARY TABLE (definition -> n, zeroA, zeroB) ===")
for k, v in summary.items():
    p(f"   {k}: n={v[0]} zeroA={v[1]} zeroB={v[2]}")

p("")
p("=== PROVENANCE ===")
p(harness.dump_provenance())

(_HERE / "q29-raw-output.txt").write_text("\n".join(LINES) + "\n", encoding="utf-8")
