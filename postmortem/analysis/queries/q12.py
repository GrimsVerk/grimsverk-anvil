#!/usr/bin/env python3
"""Q12 — plan-less oracle-decision count at every phase-selection event (H012).

Numbers and provenance only. No verdict is reached here.

Run:  python3 postmortem/analysis/queries/q12.py
      (from anywhere; the script adds postmortem/analysis to sys.path)

Reuses postmortem/analysis/queries/cluster-queue-intermediate.json (Q08's
cluster intermediate) for lane ordering, scoped_ids, is_ruling and
is_plan_merge; everything the intermediate does not carry is computed here,
downstream of harness.load(), and documented in Section 0 of the output.
"""

import json
import re
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent            # postmortem/analysis/queries
sys.path.insert(0, str(_HERE.parent))              # postmortem/analysis
import harness  # noqa: E402

INTERMEDIATE = _HERE / "cluster-queue-intermediate.json"

OUT = []


def p(*a):
    OUT.append(" ".join(str(x) for x in a))


# ---------------------------------------------------------------------------
# 0. Load
# ---------------------------------------------------------------------------
rows = harness.load()
harness.provenance(rows, rows, "harness.load() — all 1650 records, no tier filter (Q12 needs every lane and every tier)")

with open(INTERMEDIATE, encoding="utf-8") as fh:
    INT = json.load(fh)
assert INT["harness_version"] == harness.HARNESS_VERSION, INT["harness_version"]
assert INT["record_count"] == len(rows)

PAIRING = INT["pairing"]                       # raw lane -> paired lane
int_by_i = {}
for raw_lane, blk in INT["lanes"].items():
    for ev in blk["events"]:
        ev["_raw_lane"] = raw_lane
        int_by_i[ev["i"]] = ev
assert len(int_by_i) == len(rows)

# ---------------------------------------------------------------------------
# 0a. Re-derive the intermediate's carry-forward ordering (it stores the ORDER
#     but not the carry-forward timestamp itself), then assert our per-raw-lane
#     order reproduces the intermediate's `events` order exactly.
# ---------------------------------------------------------------------------
MINTS = "0000-00-00T00:00:00Z"
carry = {}
last_ts = {}
for i, r in enumerate(rows):
    lane = f"{r['repo']}:{r['lane']}"
    t = r.get("timestamp_utc")
    if t is not None:
        last_ts[lane] = t
    carry[i] = last_ts.get(lane, MINTS)

for raw_lane, blk in INT["lanes"].items():
    mine = sorted((ev["i"] for ev in blk["events"]), key=lambda i: (carry[i], i))
    theirs = [ev["i"] for ev in blk["events"]]
    assert mine == theirs, f"ordering mismatch in {raw_lane}"
p("ordering check: re-derived carry-forward order reproduces the intermediate's")
p("                `events` order in all 7 raw lanes, index for index.")

# paired-lane timelines (4 lanes: mobo:local, mobo:web, anvil:local, anvil:web)
LANES = ["mobo:local", "mobo:web", "anvil:local", "anvil:web"]
_members = {}
for i, r in enumerate(rows):
    _members.setdefault(PAIRING[f"{r['repo']}:{r['lane']}"], []).append(i)
assert sorted(_members) == sorted(LANES)

# TWO orderings are carried all the way through (Q08 ran the same pair):
#   O1 = the intermediate's carry-forward ordering (PRIMARY)
#   O2 = pure file order (sensitivity) — matters here because all 21 anvil
#        ruling records carry the date-only stamp 2026-08-20T00:00:00Z, which
#        under O1 sorts them to the very start of their lane.
ORDERS = {
    "O1": {lane: sorted(v, key=lambda i: (carry[i], i)) for lane, v in _members.items()},
    "O2": {lane: sorted(v) for lane, v in _members.items()},
}
paired = ORDERS["O1"]
harness.provenance(len(rows), sum(len(v) for v in paired.values()),
                   "grouped into the 4 paired lanes via the intermediate's `pairing` map "
                   "(= harness._MOBO_LANE_PAIR): ledger-local+runner -> mobo:local, ledger-web -> mobo:web")

# ---------------------------------------------------------------------------
# 0b. Per-record derived fields THIS query adds on top of the intermediate
# ---------------------------------------------------------------------------
OD_RE = re.compile(r"^OD-\d+$")
ANVIL_PLAN_BRANCH_RE = re.compile(r"oracle-plan-od-(\d+)", re.I)


def od_ids(i):
    """Scoped ids on record i whose BARE id is exactly OD-<n>.

    The intermediate stores `scoped_ids` (= harness.ids_for) but not the bare
    id, so the family test is re-run here through harness.ids_for_detailed().
    Order-preserving, de-duplicated.
    """
    out, seen = [], set()
    for scoped, bare, fam, src in harness.ids_for_detailed(rows[i]):
        if OD_RE.match(bare) and scoped not in seen:
            seen.add(scoped)
            out.append(scoped)
    return out


def anvil_branch_plan_ods(i):
    """VARIANT rule (anvil only). OD ids implied by a merge commit's branch name.

    anvil pr_merged / merge_commit records carry ids_referenced == [] on all 28
    rows, and anvil has no files_touched and no path-shaped file_class, so the
    intermediate sets is_plan_merge=False on every anvil row (its documented
    'no mechanical rule exists'). The one mechanical signal that does exist is
    the merge-commit subject line: 'Merge pull request #46 from
    GrimsVerk/docs/oracle-plan-od-1--run-web'. This function returns OD-<n>
    scoped with harness's own scoping (the merge record's lane + canonical
    round). Used ONLY in variants V2/V4, never in the primary.
    """
    r = rows[i]
    if r["repo"] != "anvil" or r.get("event_class") != "pr_merged":
        return []
    m = ANVIL_PLAN_BRANCH_RE.search(r.get("raw") or "")
    if not m:
        return []
    return [harness.key_for(r, f"OD-{int(m.group(1))}")]


def deround(scoped):
    """Round-blind sensitivity key: anvil:<lane>:<round>:<id> -> anvil:<lane>:<id>."""
    parts = scoped.split(":")
    if parts[0] == "anvil" and len(parts) == 4:
        return f"{parts[0]}:{parts[1]}:{parts[3]}"
    return scoped


# sanity: is_ruling / is_plan_merge recomputed here must equal the intermediate's
mism_r = mism_p = 0
for i, r in enumerate(rows):
    mine_r = bool(r.get("ruling_kind") is not None or r.get("event_class") == "ruling_issued")
    ft = r.get("files_touched") or []
    mine_p = bool(r["repo"] == "mobo"
                  and r.get("event_class") in ("pr_merged", "plan_written")
                  and any(str(x).startswith("docs/plans/") for x in ft))
    if mine_r != int_by_i[i]["is_ruling"]:
        mism_r += 1
    if mine_p != int_by_i[i]["is_plan_merge"]:
        mism_p += 1
p(f"boolean check: independent recompute of is_ruling (R2) and is_plan_merge "
  f"disagrees with the intermediate on {mism_r} / {mism_p} of 1650 records.")

IS_RULING = {i: int_by_i[i]["is_ruling"] for i in range(len(rows))}
IS_PLAN_MERGE = {i: int_by_i[i]["is_plan_merge"] for i in range(len(rows))}

# ---------------------------------------------------------------------------
# 1. Phase-selection events — what actually exists, per lane
# ---------------------------------------------------------------------------
p("")
p("=" * 78)
p("SECTION 1 — what a 'phase-selection event' IS in each lane")
p("=" * 78)

import collections  # noqa: E402

p("")
p("1a. phase field population, per RAW lane")
ph = collections.Counter()
for r in rows:
    ph[(f"{r['repo']}:{r['lane']}", r.get("phase"))] += 1
lanes_raw = sorted({k[0] for k in ph})
for L in lanes_raw:
    tot = sum(v for k, v in ph.items() if k[0] == L)
    nn = sum(v for k, v in ph.items() if k[0] == L and k[1] is not None)
    vals = sorted((k[1], v) for k, v in ph.items() if k[0] == L and k[1] is not None)
    p(f"  {L:<20} n={tot:<5} phase non-null={nn:<5} values={vals}")

p("")
p("1b. candidate phase-selection markers found in the corpus")
marker_counts = collections.Counter()
for r in rows:
    L = f"{r['repo']}:{r['lane']}"
    if (r.get("notes") or "").startswith("loop iteration marker"):
        marker_counts[(L, "notes='loop iteration marker' (driver run.md loop record)")] += 1
    if r.get("event_subclass") == "phase_entered":
        marker_counts[(L, f"event_subclass='phase_entered' [{r.get('file_class')}/{r.get('evidence_tier')}]")] += 1
for k, v in sorted(marker_counts.items()):
    p(f"  {k[0]:<20} {k[1]:<62} {v}")

# ---- sample-point builders -------------------------------------------------
SAMPLES = {}          # lane -> list of dicts
SAMPLE_KIND = {}      # lane -> label


def build_samples(order="O1"):
    paired = ORDERS[order]
    # mobo:local — GENUINE driver loop records
    s = []
    for i in paired["mobo:local"]:
        r = rows[i]
        if (r.get("notes") or "").startswith("loop iteration marker"):
            s.append(dict(i=i, kind="GENUINE", src="driver loop iteration marker"))
    SAMPLES["mobo:local"] = s
    SAMPLE_KIND["mobo:local"] = ("GENUINE", "mobo run.md driver-loop records "
                                 "(notes='loop iteration marker'; phase+iteration on every one)")

    # anvil:local / anvil:web — phase_entered subclass
    for lane in ("anvil:local", "anvil:web"):
        s = []
        for i in paired[lane]:
            r = rows[i]
            if r.get("event_subclass") == "phase_entered":
                s.append(dict(i=i, kind="GENUINE", src=f"phase_entered [{r.get('file_class')}]"))
        SAMPLES[lane] = s
    SAMPLE_KIND["anvil:local"] = ("GENUINE", "anvil event_subclass='phase_entered' "
                                  "(51 driver_log/recorded, 26 run_report/recorded, 18 ledger/reconstructed)")
    SAMPLE_KIND["anvil:web"] = ("GENUINE", "anvil event_subclass='phase_entered' "
                                "(all 34 ledger/reconstructed — the web ledger's phase rows; "
                                "there is no machine driver log in this lane)")

    # mobo:web — NO genuine selection event exists. SUBSTITUTE: ledger phase rows,
    # sampled at each phase TRANSITION in lane order.
    s = []
    prev = None
    for i in paired["mobo:web"]:
        r = rows[i]
        f = r.get("phase")
        if f is None:
            continue
        if f != prev:
            s.append(dict(i=i, kind="SUBSTITUTED", src="ledger phase-row transition"))
            prev = f
    SAMPLES["mobo:web"] = s
    SAMPLE_KIND["mobo:web"] = ("SUBSTITUTED", "mobo web has no driver log and no phase_entered "
                               "subclass; its phase values live on hand-typed ledger table rows "
                               "(notes='hand-typed ledger table row: <iter> | <PHASE> | ...'). "
                               "Sample point = first row of each new phase run in lane order.")


build_samples("O1")
SAMPLES_O1 = {k: list(v) for k, v in SAMPLES.items()}
build_samples("O2")
SAMPLES_O2 = {k: list(v) for k, v in SAMPLES.items()}
SAMPLES = SAMPLES_O1
SAMPLES_BY_ORDER = {"O1": SAMPLES_O1, "O2": SAMPLES_O2}
n_samples = sum(len(v) for v in SAMPLES.values())
harness.provenance(sum(len(v) for v in paired.values()), n_samples,
                   "kept only phase-selection sample points (per-lane rule in Section 1c of the output)")

# iteration-boundary substitution (Q08's sampling) — run for ALL four lanes
BSAMPLES = {}
for lane in LANES:
    bs = []
    for raw_lane, blk in INT["lanes"].items():
        if PAIRING[raw_lane] != lane:
            continue
        for b in blk["iteration_boundaries"]:
            bs.append(dict(i=b["first_event_i"], kind="SUBSTITUTED",
                           src=f"iteration boundary ({b['round_canon']},{b['iteration']}) [{raw_lane}]",
                           it_round=b["round_canon"], it=b["iteration"]))
    bs.sort(key=lambda d: (carry[d["i"]], d["i"]))
    BSAMPLES[lane] = bs
BSAMPLES_BY_ORDER = {"O1": BSAMPLES, "O2": BSAMPLES}
harness.provenance(sum(len(v) for v in paired.values()), sum(len(v) for v in BSAMPLES.values()),
                   "SUBSTITUTED sampling: iteration boundaries taken verbatim from the "
                   "intermediate's `iteration_boundaries` (= Q08's sampling)")

p("")
p("1c. sample sets actually used")
for lane in LANES:
    k, why = SAMPLE_KIND[lane]
    p(f"  {lane:<12} PRIMARY   {k:<12} n={len(SAMPLES[lane]):<4} {why}")
    p(f"  {'':<12} FALLBACK  SUBSTITUTED  n={len(BSAMPLES[lane]):<4} iteration boundaries (Q08 sampling)")

# ---------------------------------------------------------------------------
# 2. The counter
# ---------------------------------------------------------------------------
VARIANTS = {
    "V1": dict(anvil_branch=False, roundblind=False,
               desc="PRIMARY. plan-merge = intermediate is_plan_merge (mobo path test docs/plans/); "
                    "anvil has NO plan-merge rule -> no anvil OD is ever closed (see UNKNOWN note)."),
    "V2": dict(anvil_branch=True, roundblind=False,
               desc="V1 + anvil merge-commit branch-name rule (raw ~ 'oracle-plan-od-<n>')."),
    "V3": dict(anvil_branch=False, roundblind=True,
               desc="V1 with anvil ids pooled ACROSS rounds within a lane (deliberate, flagged "
                    "violation of the harness anvil scoping rule; sensitivity only)."),
    "V4": dict(anvil_branch=True, roundblind=True, desc="V2 + V3 together."),
}


def run(lane, samples, anvil_branch, roundblind, order="O1"):
    """Walk the lane; return per-sample rows plus the end state."""
    key = deround if roundblind else (lambda x: x)
    opened = {}     # scoped OD id -> i of first ruling appearance
    planned = {}    # scoped OD id -> i of first landed-plan appearance
    want = {d["i"]: d for d in samples}
    out = []
    for i in ORDERS[order][lane]:
        d = want.get(i)
        if d is not None:
            before = sorted(k for k in opened if k not in planned)
            # apply the record itself, then read the after-state
        if IS_RULING[i]:
            for s in od_ids(i):
                opened.setdefault(key(s), i)
        if IS_PLAN_MERGE[i]:
            for s in od_ids(i):
                planned.setdefault(key(s), i)
        if anvil_branch:
            for s in anvil_branch_plan_ods(i):
                planned.setdefault(key(s), i)
        if d is not None:
            after = sorted(k for k in opened if k not in planned)
            r = rows[i]
            out.append(dict(i=i, event_id=r["event_id"], repo=r["repo"], lane=lane,
                            raw_lane=f"{r['repo']}:{r['lane']}",
                            round=int_by_i[i]["round_canon"], iteration=r.get("iteration"),
                            ts=r.get("timestamp_utc"), phase=r.get("phase"),
                            tier=r.get("evidence_tier"),
                            kind=d["kind"], src=d["src"],
                            before=len(before), after=len(after),
                            before_ids=before, after_ids=after))
    return out, opened, planned


p("")
p("=" * 78)
p("SECTION 2 — OD-id first appearance on RULING events, and landed plans")
p("=" * 78)

for lane in LANES:
    firsts, plans = {}, {}
    for i in paired[lane]:
        if IS_RULING[i]:
            for s in od_ids(i):
                firsts.setdefault(s, i)
        if IS_PLAN_MERGE[i]:
            for s in od_ids(i):
                plans.setdefault(s, i)
    p("")
    p(f"  {lane}: ruling records in lane = {sum(1 for i in paired[lane] if IS_RULING[i])}, "
      f"of which carrying >=1 OD id = {sum(1 for i in paired[lane] if IS_RULING[i] and od_ids(i))}")
    p(f"    distinct scoped OD ids first-seen on a ruling: {len(firsts)}")
    for s, i in sorted(firsts.items(), key=lambda kv: paired[lane].index(kv[1])):
        pl = plans.get(s)
        p(f"      {s:<28} first ruling {rows[i]['event_id']:<12} "
          f"ts={rows[i].get('timestamp_utc')}  landed-plan={'-' if pl is None else rows[pl]['event_id']}")
    p(f"    plan-merge records in lane (is_plan_merge) = {sum(1 for i in paired[lane] if IS_PLAN_MERGE[i])}, "
      f"distinct scoped OD ids they carry = {len({s for i in paired[lane] if IS_PLAN_MERGE[i] for s in od_ids(i)})}")
    if lane.startswith("anvil"):
        cand = [i for i in paired[lane] if rows[i].get("event_class") == "pr_merged"]
        br = [i for i in cand if anvil_branch_plan_ods(i)]
        p(f"    anvil UNKNOWN plan-linkage: {len(cand)} pr_merged/merge_commit records in this lane "
          f"carry ids_referenced==[] and no path evidence -> plan linkage UNKNOWN, never counted as "
          f"planned or unplanned in V1.")
        p(f"    of those, {len(br)} have an 'oracle-plan-od-<n>' branch name (used only in V2/V4): "
          f"{[ (rows[i]['event_id'], anvil_branch_plan_ods(i)) for i in br ]}")

# ---------------------------------------------------------------------------
# 3. Full table
# ---------------------------------------------------------------------------
ALL = {}          # ALL[variant][lane][sampling]        — ordering O1 (primary)
ALLO = {}         # ALLO[order][variant][lane][sampling] — both orderings
for order in ("O1", "O2"):
    ALLO[order] = {}
    for vname, v in VARIANTS.items():
        ALLO[order][vname] = {}
        for lane in LANES:
            ALLO[order][vname][lane] = dict(
                primary=run(lane, SAMPLES_BY_ORDER[order][lane], v["anvil_branch"],
                            v["roundblind"], order)[0],
                boundary=run(lane, BSAMPLES_BY_ORDER[order][lane], v["anvil_branch"],
                             v["roundblind"], order)[0],
            )
ALL = ALLO["O1"]

HDR = (f"{'repo':<6} {'lane':<6} {'round':<7} {'it':<4} {'sample point':<14} "
       f"{'ts':<21} {'phase':<12} {'kind':<12} {'count':>5} {'after':>6}")


def table(recs):
    p(HDR)
    p("-" * len(HDR))
    for r in recs:
        p(f"{r['repo']:<6} {r['lane'].split(':')[1]:<6} {str(r['round']):<7} "
          f"{str(r['iteration']):<4} {r['event_id']:<14} {str(r['ts']):<21} "
          f"{str(r['phase']):<12} {r['kind']:<12} {r['before']:>5} {r['after']:>6}")


p("")
p("=" * 78)
p("SECTION 3 — FULL TABLE, PRIMARY sampling, variant V1 (primary)")
p("  'count' = open-unplanned OD ids BEFORE applying the sample record;")
p("  'after' = same count after applying it.")
p("=" * 78)
for lane in LANES:
    k, why = SAMPLE_KIND[lane]
    p("")
    p(f"--- {lane}  [{k}] n={len(ALL['V1'][lane]['primary'])} ---")
    table(ALL["V1"][lane]["primary"])

p("")
p("=" * 78)
p("SECTION 4 — FULL TABLE, SUBSTITUTED sampling (iteration boundaries), V1")
p("  every row here is SUBSTITUTED (Q08's sampling)")
p("=" * 78)
for lane in LANES:
    p("")
    p(f"--- {lane}  n={len(ALL['V1'][lane]['boundary'])} ---")
    table(ALL["V1"][lane]["boundary"])

# ---------------------------------------------------------------------------
# 4. Headline cuts
# ---------------------------------------------------------------------------
p("")
p("=" * 78)
p("SECTION 5 — the ORCHESTRATE (anvil web:0816, round 3.2, 2026-08-20T10:24:29Z)")
p("=" * 78)
orch_i = [i for i in range(len(rows)) if rows[i].get("phase") == "ORCHESTRATE"]
p(f"  ORCHESTRATE records in the whole corpus: {len(orch_i)} -> "
  f"{[rows[i]['event_id'] for i in orch_i]}")
for order in ("O1", "O2"):
    for vname in VARIANTS:
        hit = [r for r in ALLO[order][vname]["anvil:web"]["primary"] if r["event_id"] == "web:0816"]
        for r in hit:
            p(f"  [{order}] {vname}: count(before)={r['before']} count(after)={r['after']} "
              f"open-unplanned ids={r['before_ids']}")
        if not hit:
            p(f"  [{order}] {vname}: web:0816 not in the sample set (unexpected)")

p("")
p("  Its position among anvil:web phase-selection samples:")
seq = ALL["V1"]["anvil:web"]["primary"]
for n, r in enumerate(seq):
    if r["event_id"] == "web:0816":
        for m in range(max(0, n - 3), min(len(seq), n + 4)):
            q = seq[m]
            mark = "  <<<" if q["event_id"] == "web:0816" else ""
            p(f"    #{m:<3} {q['event_id']:<10} r{q['round']:<5} it={str(q['iteration']):<5} "
              f"{str(q['phase']):<12} count={q['before']}{mark}")

p("")
p("SECTION 5b — every sample point at anvil web round 3.2 (the ORCHESTRATE's round),")
p("             all variants x both orderings. H012 names iteration 13 specifically.")
for order in ("O1", "O2"):
    for vname in VARIANTS:
        rs = [r for r in ALLO[order][vname]["anvil:web"]["primary"] if r["round"] == "3.2"]
        p(f"  [{order}] {vname}: " + "; ".join(
            f"{r['event_id']}(it={r['iteration']},{r['phase']})={r['before']}" for r in rs))
p("  same, SUBSTITUTED (iteration boundary) sampling:")
for order in ("O1", "O2"):
    for vname in ("V1", "V3"):
        rs = [r for r in ALLO[order][vname]["anvil:web"]["boundary"] if r["round"] == "3.2"]
        p(f"  [{order}] {vname}: " + "; ".join(
            f"{r['event_id']}(it={r['iteration']},{r['phase']})={r['before']}" for r in rs))

p("")
p("=" * 78)
p("SECTION 6 — every ZERO-count sample point, with the phase it selected")
p("=" * 78)
for vname in VARIANTS:
    p("")
    p(f"### variant {vname}: {VARIANTS[vname]['desc']}")
    for samp in ("primary", "boundary"):
        tot = z = 0
        byphase = collections.Counter()
        rowsz = []
        for lane in LANES:
            for r in ALL[vname][lane][samp]:
                tot += 1
                if r["before"] == 0:
                    z += 1
                    byphase[(lane, r["phase"])] += 1
                    rowsz.append(r)
        label = "PRIMARY sampling" if samp == "primary" else "SUBSTITUTED (iteration boundary) sampling"
        p(f"  {label}: {z} zero-count of {tot} sample points")
        for k, v in sorted(byphase.items(), key=lambda kv: (kv[0][0], str(kv[0][1]))):
            p(f"      {k[0]:<12} phase={str(k[1]):<12} {v}")
        p(f"      -- every zero-count sample point, listed --")
        for r in rowsz:
            p(f"      {r['lane']:<12} {r['event_id']:<12} r{str(r['round']):<6} "
              f"it={str(r['iteration']):<5} ts={str(r['ts']):<21} phase={str(r['phase']):<12} "
              f"{r['kind']:<12} after={r['after']}  src={r['src']}")
    p(f"  NON-zero (count>=1) phases, PRIMARY sampling:")
    nz = collections.Counter()
    for lane in LANES:
        for r in ALL[vname][lane]["primary"]:
            if r["before"] >= 1:
                nz[(lane, r["phase"])] += 1
    for k, v in sorted(nz.items(), key=lambda kv: (kv[0][0], str(kv[0][1]))):
        p(f"      {k[0]:<12} phase={str(k[1]):<12} {v}")

p("")
p("=" * 78)
p("SECTION 7 — totals")
p("=" * 78)
p(f"{'variant':<8} {'sampling':<12} {'lane':<12} {'n':>5} {'zero':>6} {'>=1':>6} "
  f"{'max':>5} {'phases at count>=1'}")
for vname in VARIANTS:
    for samp in ("primary", "boundary"):
        for lane in LANES:
            rs = ALL[vname][lane][samp]
            z = sum(1 for r in rs if r["before"] == 0)
            nz = len(rs) - z
            mx = max([r["before"] for r in rs], default=0)
            phs = sorted({str(r["phase"]) for r in rs if r["before"] >= 1})
            p(f"{vname:<8} {samp:<12} {lane:<12} {len(rs):>5} {z:>6} {nz:>6} {mx:>5} {','.join(phs)}")

p("")
p("SECTION 7a — ORDERING SENSITIVITY. Same totals under O2 = pure file order.")
p("  (All 21 anvil ruling records carry the date-only stamp 2026-08-20T00:00:00Z,")
p("   so under O1 they sort to the head of their lane; under O2 they sit where the")
p("   extractor placed them. mobo is unaffected — 0 null timestamps on mobo.)")
p(f"{'order':<6} {'variant':<8} {'sampling':<12} {'lane':<12} {'n':>5} {'zero':>6} {'>=1':>6} {'max':>5}")
for order in ("O1", "O2"):
    for vname in ("V1", "V3"):
        for samp in ("primary", "boundary"):
            for lane in LANES:
                rs = ALLO[order][vname][lane][samp]
                z = sum(1 for r in rs if r["before"] == 0)
                mx = max([r["before"] for r in rs], default=0)
                p(f"{order:<6} {vname:<8} {samp:<12} {lane:<12} {len(rs):>5} {z:>6} "
                  f"{len(rs) - z:>6} {mx:>5}")
p("")
p("  O2 zero-count sample points that are NOT zero under O1 (V1, PRIMARY sampling):")
for lane in LANES:
    o1 = {r["event_id"]: r for r in ALLO["O1"]["V1"][lane]["primary"]}
    for r in ALLO["O2"]["V1"][lane]["primary"]:
        if r["before"] == 0 and o1.get(r["event_id"], {}).get("before", 0) != 0:
            p(f"    {lane:<12} {r['event_id']:<12} phase={str(r['phase']):<12} "
              f"O1={o1[r['event_id']]['before']} O2=0")
p("")
p("SECTION 7b — routing question: phases selected when count>=1 vs count==0 "
  "(PRIMARY sampling, V1), pooled over all four lanes")
for label, test in (("count>=1", lambda r: r["before"] >= 1), ("count==0", lambda r: r["before"] == 0)):
    c = collections.Counter()
    for lane in LANES:
        for r in ALL["V1"][lane]["primary"]:
            if test(r):
                c[str(r["phase"])] += 1
    tot = sum(c.values())
    p(f"  {label}: n={tot}  " + ", ".join(f"{k}={v}" for k, v in sorted(c.items())))

p("")
p("SECTION 7c — same, SUBSTITUTED (iteration boundary) sampling, V1")
for label, test in (("count>=1", lambda r: r["before"] >= 1), ("count==0", lambda r: r["before"] == 0)):
    c = collections.Counter()
    for lane in LANES:
        for r in ALL["V1"][lane]["boundary"]:
            if test(r):
                c[str(r["phase"])] += 1
    tot = sum(c.values())
    p(f"  {label}: n={tot}  " + ", ".join(f"{k}={v}" for k, v in sorted(c.items())))

# ---------------------------------------------------------------------------
# 5. Data limits realised as numbers
# ---------------------------------------------------------------------------
p("")
p("=" * 78)
p("SECTION 8 — data limits, as numbers")
p("=" * 78)
n_od_scoped = len({s for i in range(len(rows)) for s in od_ids(i)})
p(f"  distinct scoped OD ids anywhere in the corpus: {n_od_scoped}")
for lane in LANES:
    ids_all = {s for i in paired[lane] for s in od_ids(i)}
    ids_rule = {s for i in paired[lane] if IS_RULING[i] for s in od_ids(i)}
    ids_plan = {s for i in paired[lane] if IS_PLAN_MERGE[i] for s in od_ids(i)}
    p(f"  {lane:<12} OD ids seen on any event={len(ids_all):<4} on a ruling={len(ids_rule):<4} "
      f"on a plan-merge={len(ids_plan):<4} ruled-but-never-planned={len(ids_rule - ids_plan)}")
p("")
p("  anvil:web round 3.2 (the ORCHESTRATE's round) — scoped id space:")
r32 = {s for i in paired["anvil:web"] for s in od_ids(i) if s.startswith("anvil:web:3.2:")}
r32r = {s for i in paired["anvil:web"] if IS_RULING[i] for s in od_ids(i) if s.startswith("anvil:web:3.2:")}
p(f"    OD ids referenced by ANY anvil:web:3.2 event: {len(r32)} -> {sorted(r32)}")
p(f"    OD ids referenced by a RULING event in 3.2:  {len(r32r)} -> {sorted(r32r)}")
p(f"    ruling records with round_canon=='3.2' in anvil:web: "
  f"{sum(1 for i in paired['anvil:web'] if IS_RULING[i] and int_by_i[i]['round_canon'] == '3.2')}")
p("")
nullts = sum(1 for r in rows if r.get("timestamp_utc") is None)
p(f"  null timestamp_utc: {nullts}/1650 (all anvil). Ordering therefore uses the "
  f"intermediate's carry-forward rule, re-derived and asserted equal above.")
p(f"  null iteration on the PRIMARY sample points: " + ", ".join(
    f"{lane}={sum(1 for r in ALL['V1'][lane]['primary'] if r['iteration'] is None)}/"
    f"{len(ALL['V1'][lane]['primary'])}" for lane in LANES))

print("\n".join(OUT))
print()
print("PROVENANCE")
print(harness.dump_provenance())
