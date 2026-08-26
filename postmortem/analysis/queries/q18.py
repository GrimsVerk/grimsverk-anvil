"""q18.py — Q18 / H022.

Iterations where queue depth == 0 AND at least one merged plan has unbuilt
slices, against the phase of the following iteration.

Frozen harness only (harness.py 1.0.1-frozen-20260826). ids read ONLY via
harness.ids_for(). Reuses the cluster intermediate
queries/cluster-queue-intermediate.json (ordering, iteration boundaries,
is_ruling, is_plan_merge, ruling_kind_present) — NOT rebuilt here.

Both conjuncts are computed. Conjunct 1 (queue depth) is run in FOUR variants
because the plan's literal rule ("first-seen OD/BL minus ids closed by events
with ruling_kind set") is not the same rule Q08 used; Q08's rule is carried as
variant QC so the two queries are comparable. Conjunct 2 (merged plan with
unbuilt slices) is run in TWO plan-identification rules x one build rule, with
an explicit UNKNOWN state for every scope where plan-ness is undeterminable.

No verdicts. Numbers and provenance only.
"""

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))  # postmortem/analysis
import harness  # noqa: E402

INTERMEDIATE = HERE / "cluster-queue-intermediate.json"
OUT = []


def p(*a):
    line = " ".join(str(x) for x in a)
    OUT.append(line)
    print(line)


# ---------------------------------------------------------------- load
rows = harness.load()
by_event_id = {r["event_id"]: r for r in rows}
by_index = {i: r for i, r in enumerate(rows)}
harness.provenance(rows, rows, "harness.load(); no tier filter — Q18 samples "
                              "every iteration boundary regardless of tier")

inter = json.loads(INTERMEDIATE.read_text(encoding="utf-8"))
assert inter["harness_version"] == harness.HARNESS_VERSION
assert inter["record_count"] == len(rows)
PAIRING = inter["pairing"]
LANES = inter["lanes"]

n_inter_events = sum(L["n_events"] for L in LANES.values())
harness.provenance(len(rows), n_inter_events,
                   "cluster-queue-intermediate.json reused verbatim: 7 raw "
                   "lanes, every record present")

# ---------------------------------------------------------- paired ordering
# Carry-forward ts within each RAW lane (the intermediate's documented ordering
# rule), then merge raw lanes into their paired lane by (carry-forward ts,
# file-order index). Only mobo actually merges; anvil lanes are 1:1 and every
# mobo record has a non-null timestamp, so the merge is exact there.
SENTINEL = "0000-00-00T00:00:00Z"


def carry_forward(events):
    out = []
    last = None
    for e in events:
        if e["ts"] is not None:
            last = e["ts"]
        out.append((last if last is not None else SENTINEL, e["i"], e))
    return out


paired = defaultdict(list)
for raw_lane, L in LANES.items():
    pl = PAIRING[raw_lane]
    paired[pl].extend(carry_forward(L["events"]))
for pl in paired:
    paired[pl].sort(key=lambda t: (t[0], t[1]))
    paired[pl] = [t[2] for t in paired[pl]]

PAIRED_LANES = ["mobo:local", "mobo:web", "anvil:local", "anvil:web"]
assert set(paired) == set(PAIRED_LANES)
harness.provenance(n_inter_events, sum(len(v) for v in paired.values()),
                   "raw lanes folded into 4 paired lanes via intermediate "
                   "'pairing' (ledger-local+runner->mobo:local, "
                   "ledger-web->mobo:web); no record dropped")

pos = {}          # (paired_lane, event_id) -> position in paired order
for pl, evs in paired.items():
    for k, e in enumerate(evs):
        pos[(pl, e["event_id"])] = k

# ------------------------------------------------------------- helpers
FAM_RE = re.compile(r"^([A-Za-z]+)-")


def family(scoped_key):
    bare = scoped_key.rsplit(":", 1)[-1]
    m = FAM_RE.match(bare)
    return m.group(1) if m else None


def odbl(scoped_ids):
    return [k for k in scoped_ids if family(k) in ("OD", "BL")]


def canon_round(e):
    return e["round_canon"]


def scope_key(pl, e):
    """Plan-state scope: anvil resets per round (the lane is force-rebuilt at
    each round start — 'rebuild and re-render' setup_step rows); mobo has
    round == null on all 616 records, so mobo is lane-cumulative."""
    if pl.startswith("mobo"):
        return (pl, None)
    return (pl, canon_round(e))


# ============================================================ CONJUNCT 1
# Queue depth variants. All four run over the same paired ordering.
#
#   QA  plan-literal : first-seen OD/BL scoped ids, minus ids referenced by a
#                      ruling with ruling_kind non-null (R1).
#   QB  substituted  : first-seen OD/BL, minus ids referenced by is_ruling (R2
#                      = ruling_kind non-null OR event_class=='ruling_issued';
#                      the documented substitution, ruling_kind being null on
#                      all 616 mobo rows).
#   QC  Q08 primary  : bl_opened filings (F1) minus R2 rulings — carried so
#                      Q18 and Q08 are directly comparable.
#   QD  anvil-shaped : first-seen BL ids only, closed by any event that
#                      first-sees an OD id and co-references that BL (on anvil
#                      an OD *is* the ruling on a BL; no ruling_issued row
#                      exists in anvil round 3.2 at all).

VARIANTS = ("QA", "QB", "QC", "QD")


def run_queue(pl, evs):
    """Return per-position dict: state BEFORE applying event k, for each variant."""
    open_sets = {v: set() for v in VARIANTS}
    seen = set()          # scoped ids already first-seen (any family)
    before = []           # before[k][variant] = frozenset
    for k, e in enumerate(evs):
        before.append({v: frozenset(open_sets[v]) for v in VARIANTS})
        ids = e["scoped_ids"]
        new = [i for i in ids if i not in seen]
        new_odbl = odbl(new)
        new_bl = [i for i in new if family(i) == "BL"]
        new_od = [i for i in new if family(i) == "OD"]

        # --- openings
        open_sets["QA"].update(new_odbl)
        open_sets["QB"].update(new_odbl)
        open_sets["QD"].update(new_bl)
        if e["is_filing"]:
            open_sets["QC"].update(e["filed_ids"])

        # --- closings (a ruling closes every open id it references)
        ref = set(ids)
        if e["ruling_kind_present"]:
            open_sets["QA"] -= ref
        if e["is_ruling"]:
            open_sets["QB"] -= ref
            open_sets["QC"] -= ref
        if new_od:
            open_sets["QD"] -= {i for i in ref if family(i) == "BL"}

        seen.update(ids)
    after = []
    for k in range(len(evs)):
        after.append(before[k + 1] if k + 1 < len(before) else
                     {v: frozenset(open_sets[v]) for v in VARIANTS})
    return before, after


QUEUE = {}
for pl in PAIRED_LANES:
    QUEUE[pl] = run_queue(pl, paired[pl])

# ============================================================ CONJUNCT 2
# Plan identification rules.
#
#  PM-M   (mobo, from the intermediate): is_plan_merge — event_class in
#         {pr_merged, plan_written} AND some files_touched path starts with
#         'docs/plans/'. 26 records. mobo file_class has no 'plan' value, so
#         the path test replaces the plan's literal file_class test.
#  PM-A1  (anvil, structural): event_class=='pr_merged' AND
#         event_subclass=='merge_commit' AND branch matches
#         ^docs/(oracle-)?plan- . 'branch' is the ONLY path-shaped field
#         populated on anvil rows (files_touched is null on all 1034).
#  PM-A2  (anvil, ledger prose): event_subclass=='run_event' with a non-null
#         round whose raw/notes names 'docs/plans/' or a 'slug: <x>' /
#         'slug `<x>`' marker. Round-null ledger_commit rows are excluded (they
#         are commit subjects, not lane events). The plan's own data-limits
#         line states round 3.2's plan content survives only on a ledger
#         branch, so this rule is the sanctioned route for that round.

BRANCH_PLAN_RE = re.compile(r"^docs/(oracle-)?plan-")
PATH_PLAN_RE = re.compile(r"docs/plans/")
SLUG_RE = re.compile(r"\bslug[`: ]+`?([A-Za-z0-9._-]+)")
MERGE_RE = re.compile(r"\bmerged?\b", re.I)
MERGE_N_RE = re.compile(r"\bmerge\s+\d+\b", re.I)


def rawtext(r):
    return ((r.get("raw") or "") + " " + (r.get("notes") or ""))


plan_landings = {}   # (paired_lane, event_id) -> dict
for pl in PAIRED_LANES:
    for e in paired[pl]:
        r = by_event_id[e["event_id"]]
        if r["repo"] == "mobo":
            if e["is_plan_merge"]:
                plan_landings[(pl, e["event_id"])] = dict(
                    rule="PM-M", slug=None, merged=True,
                    merge_evidence="is_plan_merge (event_class in "
                                   "{pr_merged,plan_written} + docs/plans/ path)")
            continue
        # anvil
        br = r.get("branch") or ""
        if r.get("event_class") == "pr_merged" and \
           r.get("event_subclass") == "merge_commit" and BRANCH_PLAN_RE.match(br):
            plan_landings[(pl, e["event_id"])] = dict(
                rule="PM-A1", slug=br, merged=True,
                merge_evidence=f"merge_commit row, branch {br}")
            continue
        txt = rawtext(r)
        if r.get("event_subclass") == "run_event" and r.get("round") is not None \
           and (PATH_PLAN_RE.search(txt) or SLUG_RE.search(txt)):
            m = SLUG_RE.search(txt)
            plan_landings[(pl, e["event_id"])] = dict(
                rule="PM-A2", slug=(m.group(1) if m else None), merged=None,
                merge_evidence=None)

# merge confirmation for PM-A2 landings
for (pl, eid), d in list(plan_landings.items()):
    if d["rule"] != "PM-A2":
        continue
    r = by_event_id[eid]
    txt = rawtext(r)
    if MERGE_N_RE.search(txt):
        d["merged"] = True
        d["merge_evidence"] = ("own row names a numbered merge: "
                               + MERGE_N_RE.search(txt).group(0))
        continue
    prn = r.get("pr_number")
    if prn is not None:
        k0 = pos[(pl, eid)]
        for e2 in paired[pl][k0 + 1:]:
            r2 = by_event_id[e2["event_id"]]
            if r2.get("pr_number") == prn and r2.get("round") == r.get("round") \
               and MERGE_RE.search(rawtext(r2)):
                d["merged"] = True
                d["merge_evidence"] = (f"later lane row {e2['event_id']} same "
                                       f"PR #{prn} names a merge")
                d["merge_event"] = e2["event_id"]
                break
    if d["merged"] is None:
        d["merged"] = False
        d["merge_evidence"] = "no merge row found for this landing"

# Build events.
#  BUILD-1: phase == 'ORCHESTRATE'.
#  BUILD-2: any files_touched path outside the docs/harness/config census
#           (i.e. product code). Computed, not assumed.
DOC_HARNESS_PREFIXES = ("docs/", ".claude/", ".github/", "scripts/")
ROOT_CONFIG = {".pr-request.json", ".copier-answers.yml", ".pre-commit-config.yaml",
               "AGENTS.md", "README.md", "pyproject.toml", "uv.lock"}
build1 = [r["event_id"] for r in rows if r.get("phase") == "ORCHESTRATE"]
build2 = []
for r in rows:
    for path in (r.get("files_touched") or []):
        if not path.startswith(DOC_HARNESS_PREFIXES) and path not in ROOT_CONFIG:
            build2.append((r["event_id"], path))
            break
BUILD_IDS = set(build1) | {e for e, _ in build2}

# Unresolved anvil plan candidates -> UNKNOWN scopes.
anvil_candidates = set(inter["caveats"]["plan_merge_unknown_anvil"])
unresolved = {}
for pl in PAIRED_LANES:
    if pl.startswith("mobo"):
        continue
    for e in paired[pl]:
        eid = e["event_id"]
        if eid in anvil_candidates and (pl, eid) not in plan_landings:
            unresolved[(pl, eid)] = by_event_id[eid]

# ------------------------------------------------- per-position plan state
def run_plan_state(pl, evs, reset_by_round=True):
    """state BEFORE event k: (n_merged_plans_open_unbuilt, n_unresolved,
    built_since_last_plan)."""
    scope_merged = defaultdict(int)
    scope_unresolved = defaultdict(int)
    scope_built_after = defaultdict(bool)
    before = []
    for k, e in enumerate(evs):
        sc = scope_key(pl, e) if reset_by_round else (pl, None)
        before.append((scope_merged[sc], scope_unresolved[sc],
                       scope_built_after[sc]))
        eid = e["event_id"]
        d = plan_landings.get((pl, eid))
        if d and d["merged"]:
            scope_merged[sc] += 1
            scope_built_after[sc] = False
        if (pl, eid) in unresolved:
            scope_unresolved[sc] += 1
        if eid in BUILD_IDS:
            scope_built_after[sc] = True
    return before


PLAN_STATE = {pl: run_plan_state(pl, paired[pl]) for pl in PAIRED_LANES}
PLAN_STATE_NORESET = {pl: run_plan_state(pl, paired[pl], reset_by_round=False)
                      for pl in PAIRED_LANES}


def slice_verdict(state):
    n_merged, n_unres, built = state
    if n_merged > 0 and not built:
        return "TRUE", "merged plan(s) landed in scope; no build event since"
    if n_merged > 0 and built:
        return "FALSE", "merged plan(s) landed but a build event consumed them"
    if n_unres > 0:
        return "UNKNOWN", "no rule-matched plan landing, but unresolved " \
                          "plan-candidate row(s) in scope"
    return "FALSE", "no plan landing and no unresolved candidate in scope"


# ------------------------------------------------------- sample points
samples = []   # dicts
for pl in PAIRED_LANES:
    bnds = []
    for raw_lane, L in LANES.items():
        if PAIRING[raw_lane] != pl:
            continue
        bnds.extend(L["iteration_boundaries"])
    bnds.sort(key=lambda b: pos[(pl, b["first_event_id"])])
    for bi, b in enumerate(bnds):
        eid = b["first_event_id"]
        k = pos[(pl, eid)]
        e = paired[pl][k]
        nxt = bnds[bi + 1] if bi + 1 < len(bnds) else None
        nxt_e = paired[pl][pos[(pl, nxt["first_event_id"])]] if nxt else None
        # next phase-bearing event of ANY kind after this boundary
        nxt_any = None
        for e2 in paired[pl][k + 1:]:
            if e2["phase"]:
                nxt_any = e2
                break
        samples.append(dict(
            paired_lane=pl, kind="boundary", event_id=eid, k=k,
            round=b["round_canon"], iteration=b["iteration"], ts=b["ts_first"],
            phase=e["phase"],
            next_iter=(f"{nxt['round_canon']}/it{nxt['iteration']}" if nxt else None),
            next_iter_phase=(nxt_e["phase"] if nxt_e else None),
            next_phase_any=(f"{nxt_any['phase']} ({nxt_any['event_id']})"
                            if nxt_any else None),
        ))

# the ORCHESTRATE record, sampled explicitly (iteration is null on it)
for eid in build1:
    r = by_event_id[eid]
    pl = PAIRING[f"{r['repo']}:{r['lane']}"]
    k = pos[(pl, eid)]
    e = paired[pl][k]
    nxt_any = None
    for e2 in paired[pl][k + 1:]:
        if e2["phase"]:
            nxt_any = e2
            break
    samples.append(dict(
        paired_lane=pl, kind="ORCHESTRATE", event_id=eid, k=k,
        round=e["round_canon"], iteration=e["iteration"], ts=e["ts"],
        phase=e["phase"], next_iter=None, next_iter_phase=None,
        next_phase_any=(f"{nxt_any['phase']} ({nxt_any['event_id']})"
                        if nxt_any else None)))

harness.provenance(sum(len(v) for v in paired.values()), len(samples),
                   "sample points = every iteration boundary in the "
                   "intermediate (177) + the single ORCHESTRATE record")

def _round_attributable(keys):
    """Drop anvil round-null keys (':None:'): harness module doc says an id on a
    ledger-branch commit is NOT attributable to a round."""
    return {k for k in keys if ":None:" not in k}


for s in samples:
    pl, k = s["paired_lane"], s["k"]
    for v in VARIANTS:
        s[f"depth_{v}"] = len(QUEUE[pl][0][k][v])
        s[f"depthafter_{v}"] = len(QUEUE[pl][1][k][v])
        s[f"depthRA_{v}"] = len(_round_attributable(QUEUE[pl][0][k][v]))
    s["plan_state"] = PLAN_STATE[pl][k]
    s["slice"], s["slice_reason"] = slice_verdict(PLAN_STATE[pl][k])
    s["plan_state_noreset"] = PLAN_STATE_NORESET[pl][k]
    s["slice_noreset"], _ = slice_verdict(PLAN_STATE_NORESET[pl][k])

# ==================================================================== OUTPUT
p("=" * 78)
p("Q18 — queue depth zero AND a merged plan with unbuilt slices (H022)")
p("harness", harness.HARNESS_VERSION, "| intermediate", INTERMEDIATE.name)
p("=" * 78)

p("\n--- SECTION 0. Rule populations ---")
p(f"queue variants: {VARIANTS}")
p(f"  QA plan-literal  first-seen OD/BL minus ruling_kind-non-null rulings "
  f"(R1: {sum(1 for r in rows if r.get('ruling_kind') is not None)} records, "
  f"anvil only)")
nR2 = sum(1 for L in LANES.values() for e in L["events"] if e["is_ruling"])
p(f"  QB substituted   first-seen OD/BL minus is_ruling (R2: {nR2} records)")
nF1 = sum(1 for L in LANES.values() for e in L["events"] if e["is_filing"])
p(f"  QC Q08 primary   bl_opened filings (F1: {nF1} records) minus R2")
p(f"  QD anvil-shaped  first-seen BL minus BLs co-referenced by an OD-first-"
  f"seeing event")
tot_odbl = set()
for pl in PAIRED_LANES:
    for e in paired[pl]:
        tot_odbl.update(odbl(e["scoped_ids"]))
p(f"distinct OD/BL scoped keys corpus-wide: {len(tot_odbl)}")
allkeys = set()
for pl in PAIRED_LANES:
    for e in paired[pl]:
        allkeys.update(e["scoped_ids"])
p(f"distinct scoped keys of any family: {len(allkeys)} "
  f"(cluster-firstseen-intermediate.json reports 549 — cross-check)")

p("\nplan-identification rules:")
byrule = Counter(d["rule"] for d in plan_landings.values())
for rule in ("PM-M", "PM-A1", "PM-A2"):
    n = byrule.get(rule, 0)
    nm = sum(1 for d in plan_landings.values() if d["rule"] == rule and d["merged"])
    p(f"  {rule}: {n} landing(s), {nm} confirmed merged")
p(f"  anvil is_plan_merge in the intermediate: "
  f"{sum(1 for L in LANES.values() for e in L['events'] if e['is_plan_merge'] and e['event_id'] in by_event_id and by_event_id[e['event_id']]['repo'] == 'anvil')}"
  f" (False on every anvil row by the intermediate's own rule)")
p(f"  unresolved anvil plan candidates (caveats.plan_merge_unknown_anvil not "
  f"matched by PM-A1/PM-A2): {len(unresolved)} of {len(anvil_candidates)}")

p("\nbuild-event rules:")
p(f"  BUILD-1 phase=='ORCHESTRATE': {len(build1)} record(s) -> {build1}")
p(f"  BUILD-2 files_touched path outside docs/.claude/.github/scripts/ + root "
  f"config: {len(build2)} record(s) -> {build2}")
p(f"  BUILD set used: {sorted(BUILD_IDS)}")

p("\n--- SECTION 1. Every plan landing found, with its merge evidence ---")
p(f"{'paired_lane':<12} {'event_id':<12} {'rule':<6} {'round':<6} {'ts':<21} "
  f"{'merged':<7} slug / evidence")
for pl in PAIRED_LANES:
    for e in paired[pl]:
        d = plan_landings.get((pl, e["event_id"]))
        if not d:
            continue
        p(f"{pl:<12} {e['event_id']:<12} {d['rule']:<6} "
          f"{str(e['round_canon']):<6} {str(e['ts']):<21} "
          f"{str(d['merged']):<7} {d.get('slug') or ''} | {d['merge_evidence']}")

p("\n--- SECTION 2. FULL FLAG TABLE (all 4 paired lanes) ---")
p("depth_* = queue depth BEFORE the sample record. slice = merged plan with "
  "unbuilt slices in scope.")
hdr = (f"{'repo:lane':<12} {'round':<6} {'it':<4} {'ts':<21} {'phase':<12} "
       f"{'QA':>4} {'QB':>4} {'QC':>4} {'QD':>4} {'slice':<8} "
       f"{'next_iter':<12} {'next_it_phase':<13} next_phase_any")
p(hdr)
p("-" * len(hdr))
for s in samples:
    itcol = str(s["iteration"]) if s["kind"] == "boundary" else "ORCH"
    p(f"{s['paired_lane']:<12} {str(s['round']):<6} {itcol:<4} "
      f"{str(s['ts']):<21} {str(s['phase']):<12} "
      f"{s['depth_QA']:>4} {s['depth_QB']:>4} {s['depth_QC']:>4} "
      f"{s['depth_QD']:>4} {s['slice']:<8} {str(s['next_iter']):<12} "
      f"{str(s['next_iter_phase']):<13} {s['next_phase_any']}")

p("\n--- SECTION 3. BOTH-CONDITIONS-TRUE sample points, per queue variant ---")
for v in VARIANTS:
    hits = [s for s in samples if s[f"depth_{v}"] == 0 and s["slice"] == "TRUE"]
    p(f"\n[{v}] depth==0 AND slice==TRUE : {len(hits)} sample point(s)")
    for s in hits:
        p(f"    {s['paired_lane']} round {s['round']} it "
          f"{s['iteration'] if s['kind'] == 'boundary' else 'ORCHESTRATE'} "
          f"{s['event_id']} {s['ts']} phase={s['phase']} "
          f"-> next iter {s['next_iter']} phase={s['next_iter_phase']} "
          f"| next phase-bearing event: {s['next_phase_any']}")
        p(f"        slice reason: {s['slice_reason']}")
    unk = [s for s in samples if s[f"depth_{v}"] == 0 and s["slice"] == "UNKNOWN"]
    p(f"    depth==0 AND slice==UNKNOWN: {len(unk)} sample point(s)")
    nz = [s for s in samples if s[f"depth_{v}"] > 0 and s["slice"] == "TRUE"]
    p(f"    depth>0  AND slice==TRUE   : {len(nz)} sample point(s)")
    if v != "QC":
        z = [s for s in samples if s[f"depth_{v}"] == 0]
        p(f"    every depth==0 sample point under {v} ({len(z)}), with its "
          f"slice state:")
        for s in z:
            p(f"        {s['paired_lane']} r{s['round']} it"
              f"{s['iteration'] if s['kind'] == 'boundary' else 'ORCH'} "
              f"{s['event_id']} {s['ts']} phase={s['phase']} "
              f"slice={s['slice']} next_iter={s['next_iter']} "
              f"next_it_phase={s['next_iter_phase']}")

p("\n--- SECTION 4. Marginals ---")
p(f"{'variant':<8} {'depth==0':>9} {'depth>0':>9} {'depth==0 (round-attributable ids only)':>40}")
for v in VARIANTS:
    z = sum(1 for s in samples if s[f"depth_{v}"] == 0)
    zr = sum(1 for s in samples if s[f"depthRA_{v}"] == 0)
    p(f"{v:<8} {z:>9} {len(samples) - z:>9} {zr:>40}")
p("\nboth-conditions-true counts, summary:")
p(f"{'variant':<8} {'depth0 & slice TRUE':>20} {'depth0 & UNKNOWN':>18} "
  f"{'depth>0 & slice TRUE':>21}")
for v in VARIANTS:
    a = sum(1 for s in samples if s[f"depth_{v}"] == 0 and s["slice"] == "TRUE")
    b = sum(1 for s in samples if s[f"depth_{v}"] == 0 and s["slice"] == "UNKNOWN")
    c = sum(1 for s in samples if s[f"depth_{v}"] > 0 and s["slice"] == "TRUE")
    p(f"{v:<8} {a:>20} {b:>18} {c:>21}")
p("\ndepth==0 sample points per lane, per variant:")
for v in VARIANTS:
    c = Counter(s["paired_lane"] for s in samples if s[f"depth_{v}"] == 0)
    p(f"  {v}: {dict(c)}")
p("")
sl = Counter(s["slice"] for s in samples)
p(f"slice state over all {len(samples)} sample points: {dict(sl)}")
p(f"UNKNOWN slice states: {sl['UNKNOWN']}")
sl2 = Counter(s["slice_noreset"] for s in samples)
p(f"slice state, no per-round reset (sensitivity): {dict(sl2)}")

p("\nper-lane slice-state breakdown:")
for pl in PAIRED_LANES:
    c = Counter(s["slice"] for s in samples if s["paired_lane"] == pl)
    p(f"  {pl:<12} {dict(c)}")

p("\nper-(lane,round) UNKNOWN scopes:")
unk_scope = Counter()
for s in samples:
    if s["slice"] == "UNKNOWN":
        unk_scope[(s["paired_lane"], s["round"])] += 1
for k, n in sorted(unk_scope.items()):
    p(f"  {k}: {n} sample point(s)")
p(f"  distinct (lane, round) scopes with UNKNOWN slice state: {len(unk_scope)}")

p("\n--- SECTION 5. The anvil web 3.2 iteration-13 record, in detail ---")
tgt = [s for s in samples if s["event_id"] in ("web:0815", "web:0816")]
for s in tgt:
    p(f"\n{s['event_id']} ({s['kind']}) round {s['round']} it {s['iteration']} "
      f"{s['ts']} phase={s['phase']}")
    for v in VARIANTS:
        p(f"    depth_{v} before={s[f'depth_{v}']} after={s[f'depthafter_{v}']} "
          f"round-attributable-only={s[f'depthRA_{v}']}")
    st = QUEUE[s['paired_lane']][0][s['k']]
    for v in VARIANTS:
        p(f"    open_{v} before = {sorted(st[v])}")
    p(f"    plan_state (n_merged, n_unresolved, built_since) = {s['plan_state']}")
    p(f"    slice = {s['slice']} — {s['slice_reason']}")
    p(f"    next iteration = {s['next_iter']} phase={s['next_iter_phase']}")
    p(f"    next phase-bearing event = {s['next_phase_any']}")

p("\nDIAGNOSTIC — round-null ('...:None:...') keys open at web:0815, and where "
  "they were first seen (harness: such ids are NOT attributable to a round):")
k815 = pos[("anvil:web", "web:0815")]
for key in sorted(QUEUE["anvil:web"][0][k815]["QA"]):
    if ":None:" not in key:
        continue
    for e in paired["anvil:web"][:k815]:
        if key in e["scoped_ids"]:
            p(f"    {key} first seen at {e['event_id']} ts={e['ts']} "
              f"round={e['round']} class={e['event_class']}/{e['event_subclass']}")
            break

p("\nDIAGNOSTIC — anvil:web round 3.2, every event carrying an OD/BL id "
  "(shows why QD leaves ids open: the OD-introducing rows do not always "
  "co-reference the BL they rule on):")
for e in paired["anvil:web"]:
    if e["round_canon"] != "3.2":
        continue
    ob = odbl(e["scoped_ids"])
    if ob:
        p(f"    {e['event_id']} it={e['iteration']} phase={e['phase']} "
          f"ids={[k.rsplit(':', 1)[-1] for k in ob]}")

p("\nanvil:web round 3.2 — rulings present? "
  f"{[e['event_id'] for e in paired['anvil:web'] if e['round_canon'] == '3.2' and e['is_ruling']]}")
p("anvil:web round 3.2 — ruling_kind non-null? "
  f"{[e['event_id'] for e in paired['anvil:web'] if e['round_canon'] == '3.2' and e['ruling_kind_present']]}")
p("anvil:web round 3.2 — filings (F1)? "
  f"{[e['event_id'] for e in paired['anvil:web'] if e['round_canon'] == '3.2' and e['is_filing']]}")

p("\n--- SECTION 6. Per-sample slice-state determination provenance ---")
p("how each sample point's slice state was determined (grouped by scope):")
seen_scope = {}
for s in samples:
    sc = (s["paired_lane"], s["round"])
    if sc in seen_scope:
        continue
    seen_scope[sc] = True
for sc in seen_scope:
    pts = [s for s in samples if (s["paired_lane"], s["round"]) == sc]
    states = Counter((s["slice"], s["slice_reason"]) for s in pts)
    lands = [e["event_id"] for e in paired[sc[0]]
             if (sc[0], e["event_id"]) in plan_landings
             and (e["round_canon"] == sc[1] or sc[0].startswith("mobo"))]
    unres = [eid for (pl2, eid) in unresolved if pl2 == sc[0]
             and by_event_id[eid].get("round") in (sc[1], "final" if sc[1] == "3.6" else sc[1])]
    p(f"  {sc}: {len(pts)} sample point(s); landings in scope={lands or 'none'}; "
      f"unresolved candidates={len(unres)}")
    for (st, why), n in states.items():
        p(f"      {n} x {st}: {why}")

p("\n--- PROVENANCE ---")
p(harness.dump_provenance())

(HERE / "q18-raw-output.txt").write_text("\n".join(OUT) + "\n", encoding="utf-8")
