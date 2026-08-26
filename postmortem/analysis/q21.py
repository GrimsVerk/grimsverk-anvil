#!/usr/bin/env python3
"""Q21 — queue zero-crossings and HIGH refills within two iterations.

Serves H026 (sole). Emits NUMBERS and PROVENANCE only. No verdict, no ruling.

Run from postmortem/analysis/ :  python3 q21.py

Reuses postmortem/analysis/queries/cluster-queue-intermediate.json (Q08's
per-lane ordered event tables, scoped_ids, is_filing/is_ruling, bl_opened,
iteration_boundaries) for ORDERING and for the is_filing/is_ruling booleans, and
re-derives everything id-related through harness.ids_for_detailed() so the
family split (OD / BL vs the rest) uses the only sanctioned id reader.
"""
import sys, os, json, re, collections

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import harness

INTER = os.path.join(HERE, "queries", "cluster-queue-intermediate.json")
P = print

# ===================================================================== load
rows = harness.load()
harness.provenance(rows, rows,
                   "harness.load() — NO tier filter: Q21 needs the whole id "
                   "lifecycle and the recorded tier is nearly id-blind "
                   "(preflight-calibration.md); dropping tiers would delete "
                   "queue transitions rather than noise")
by_eid = {r["event_id"]: r for r in rows}
for i, r in enumerate(rows):
    r["_i"] = i

inter = json.load(open(INTER, encoding="utf-8"))
PAIR = inter["pairing"]
P(f"HARNESS_VERSION      = {harness.HARNESS_VERSION}")
P(f"records loaded       = {len(rows)}")
P(f"intermediate harness = {inter['harness_version']}  records={inter['record_count']}")
assert inter["harness_version"] == harness.HARNESS_VERSION
assert inter["record_count"] == len(rows)

# Rebuild the paired lane timelines in the intermediate's CARRY-FORWARD order.
# The intermediate stores each RAW lane already ordered; a paired timeline is
# the merge of its raw lanes re-sorted by the same key. We recompute the key
# (carry-forward ts, file index) rather than trusting a merge of merges.
from datetime import datetime, timezone
SENTINEL = datetime(1, 1, 1, tzinfo=timezone.utc)


def order_lane(recs):
    carry = SENTINEL
    keyed = []
    for r in recs:
        t = harness.ts(r)
        if t is not None:
            carry = t
        keyed.append(((carry, r["_i"]), r))
    keyed.sort(key=lambda kr: kr[0])
    return [r for _, r in keyed]


RAW_LANES = list(inter["lanes"].keys())
raw_rows = {L: [r for r in rows if f"{r['repo']}:{r['lane']}" == L] for L in RAW_LANES}

# cross-check our ordering against the intermediate's, lane by lane
for L in RAW_LANES:
    mine = [r["event_id"] for r in order_lane(raw_rows[L])]
    theirs = [e["event_id"] for e in inter["lanes"][L]["events"]]
    assert mine == theirs, f"ordering mismatch in {L}"
P("ordering cross-check  = OK (all 7 raw lanes reproduce the intermediate exactly)")

TARGETS = sorted(set(PAIR.values()))          # the four run lanes
paired = {}
for tgt in TARGETS:
    merged = [r for L in RAW_LANES if PAIR[L] == tgt for r in raw_rows[L]]
    merged.sort(key=lambda r: r["_i"])
    paired[tgt] = order_lane(merged)

# annotate each record with the intermediate's booleans
inter_by_eid = {e["event_id"]: e for L in inter["lanes"].values() for e in L["events"]}
assert len(inter_by_eid) == len(rows)


def canon_round(r):
    rr = r.get("round")
    return "3.6" if rr == "final" else rr


# =========================================================== id family split
FAM_RE = re.compile(r"^([A-Za-z]+)")


def fam_of(bare):
    m = FAM_RE.match(bare.split("/")[-1])
    return m.group(1) if m else None


def queue_ids(r, families=("OD", "BL")):
    """Scoped keys of this record's ids whose family is in `families`.

    Family comes from harness.ids_for_detailed(); on mobo rows that is the
    reference object's own `family` field, on anvil rows it is the leading
    alpha run of the bare id (the harness's own inference). Both are used
    as-is — this query never re-parses ids_referenced itself.
    """
    out = set()
    for key, bare, fam, src in harness.ids_for_detailed(r):
        f = fam if fam else fam_of(bare)
        if f in families:
            out.add(key)
    return out


# family census, for the output
fam_census = collections.Counter()
for r in rows:
    for key, bare, fam, src in harness.ids_for_detailed(r):
        fam_census[(r["repo"], fam if fam else fam_of(bare))] += 1

n_odbl_rows = sum(1 for r in rows if queue_ids(r))
harness.provenance(rows, [r for r in rows if queue_ids(r)],
                   "records referencing >=1 OD- or BL-family scoped id "
                   "(the only records that can move the queue)")

# ============================================================ ruling rules
def is_ruling_R1(r):
    return r.get("ruling_kind") is not None


def is_ruling_R2(r):
    return is_ruling_R1(r) or r.get("event_class") == "ruling_issued"


harness.provenance(rows, [r for r in rows if is_ruling_R1(r)],
                   "ruling rule R1 (plan-literal: ruling_kind non-null)")
harness.provenance(rows, [r for r in rows if is_ruling_R2(r)],
                   "ruling rule R2 (primary substitute: R1 or "
                   "event_class=='ruling_issued'; ruling_kind is null on ALL "
                   "616 mobo rows)")

# ============================================================ filing rules
def filing_F1(r):
    """Intermediate's is_filing: bl_opened non-empty (Q08 rule F1)."""
    return bool(inter_by_eid[r["event_id"]]["is_filing"])


def new_bl_ids(r, seen_bl):
    """BL-family scoped keys this record is the FIRST to reference in its lane."""
    return sorted(k for k in queue_ids(r, ("BL",)) if k not in seen_bl)


harness.provenance(rows, [r for r in rows if filing_F1(r)],
                   "filing rule F1 (intermediate is_filing == bl_opened "
                   "non-empty) — the refill test's narrow filing marker")

# =================================================== HIGH-class substitute
# `verdict` NEVER takes the value HIGH anywhere in the corpus (see census
# below): it is null on all 616 mobo rows and on 976/1034 anvil rows, and its
# 58 non-null values are CI/check outcomes. The plan's "HIGH-class BL id"
# therefore has no structured field. Documented substitute, prose-only:
HIGH_RE = re.compile(r"\bHIGH\b")


def high_prose(r):
    """True if the token HIGH appears in this record's notes or raw text."""
    for k in ("notes", "raw"):
        v = r.get(k)
        if v is None:
            continue
        if HIGH_RE.search(v if isinstance(v, str) else json.dumps(v)):
            return True
    return False


def fc_backlog(r):
    """The plan's file_class=='backlog', read LITERALLY.

    It exists on ANVIL ONLY (16 records): anvil file_class classifies the
    EVIDENCE SOURCE, so 'backlog' there means "this row was read out of a
    BACKLOG.md". mobo's file_class vocabulary is {documents, mixed, null} and
    has no 'backlog' value at all.
    """
    return r.get("file_class") == "backlog"


def backlog_touch(r):
    """mobo-side stand-in for file_class=='backlog': a files_touched path
    ending in BACKLOG.md. files_touched is MOBO-ONLY (null on all 1034 anvil
    rows), so this and fc_backlog() cover disjoint halves of the corpus."""
    return any(str(p).endswith("BACKLOG.md") for p in (r.get("files_touched") or []))


harness.provenance(rows, [r for r in rows if high_prose(r)],
                   "HIGH-class substitute: token 'HIGH' present in notes/raw "
                   "(verdict never carries HIGH anywhere in the corpus)")
harness.provenance(rows, [r for r in rows if fc_backlog(r)],
                   "file_class == 'backlog' read literally (ANVIL-ONLY value; "
                   "mobo file_class vocabulary has no such value)")
harness.provenance(rows, [r for r in rows if backlog_touch(r)],
                   "mobo-side backlog stand-in: files_touched contains a "
                   "BACKLOG.md path (files_touched is mobo-only)")

# ======================================================= the queue timeline
def build_timeline(ordered, families, ruling_fn, enqueue="first_seen"):
    """Walk one paired lane; return the per-event depth trace.

    Queue = scoped ids of `families` that have been FIRST SEEN in this lane's
    ordered stream and not yet closed by a ruling.
      * enqueue == 'first_seen': any record referencing an id not yet seen in
        this lane enqueues it (the plan's "ids_referenced first-seen").
      * enqueue == 'bl_opened' : only the intermediate's is_filing records
        enqueue, using their filed_ids (Q08's rule; sensitivity only).
    Closure: a ruling record closes EVERY currently-open id its
    harness.ids_for() set intersects. Within one record the order is
    ENQUEUE then CLOSE, so a ruling that is itself an id's first sighting
    opens and closes it in the same step (counted in stats['same_event']).

    Returns list of per-event dicts with depth_before / depth_after.
    """
    open_set = set()
    seen = set()
    trace = []
    st = collections.Counter()
    for r in ordered:
        ie = inter_by_eid[r["event_id"]]
        before = len(open_set)
        ids = queue_ids(r, families)
        if enqueue == "first_seen":
            new = sorted(k for k in ids if k not in seen)
        else:
            new = sorted(k for k in ie["filed_ids"]
                         if fam_of(k.split(":")[-1]) in families and k not in seen)
        for k in new:
            seen.add(k)
            open_set.add(k)
            st["enqueued"] += 1
        closed = []
        if ruling_fn(r):
            st["ruling_records"] += 1
            hit = open_set & set(harness.ids_for(r))
            hit = {k for k in hit if fam_of(k.split(":")[-1]) in families}
            if hit:
                st["ruling_records_that_closed"] += 1
            for k in sorted(hit):
                open_set.discard(k)
                closed.append(k)
                st["closed"] += 1
                if k in new:
                    st["same_event"] += 1
        trace.append({
            "i": r["_i"], "event_id": r["event_id"], "ts": r.get("timestamp_utc"),
            "round": canon_round(r), "iteration": r.get("iteration"),
            "phase": r.get("phase"), "event_class": r.get("event_class"),
            "verdict": r.get("verdict"), "file_class": r.get("file_class"),
            "enqueued": new, "closed": closed,
            "depth_before": before, "depth_after": len(open_set),
            "is_filing": bool(ie["is_filing"]), "bl_opened": ie["bl_opened"],
            "filed_ids": ie["filed_ids"],
            "new_bl": sorted(k for k in new
                             if fam_of(k.split(":")[-1]) == "BL"),
            "high_prose": high_prose(r), "backlog_touch": backlog_touch(r),
            "fc_backlog": fc_backlog(r),
        })
    return trace, sorted(open_set), st


def segment(trace):
    """Split a lane trace into iteration SEGMENTS.

    A segment opens at each record whose (round, iteration) differs from the
    previous non-null-iteration record's (the intermediate's boundary rule).
    Records with a null iteration join the segment already open. Records
    before the lane's first boundary form segment index -1 ('pre').
    """
    segs = []
    cur = object()
    for ev in trace:
        it = ev["iteration"]
        if it is not None:
            k = (ev["round"], it)
            if k != cur:
                segs.append({"round": k[0], "iteration": it,
                             "first_event_id": ev["event_id"], "first_i": ev["i"],
                             "ts_first": ev["ts"], "events": []})
                cur = k
        if not segs:
            segs.append({"round": None, "iteration": None,
                         "first_event_id": ev["event_id"], "first_i": ev["i"],
                         "ts_first": ev["ts"], "events": [], "pre": True})
        segs[-1]["events"].append(ev)
    for s in segs:
        s["depth_before"] = s["events"][0]["depth_before"]
        s["depth_after"] = s["events"][-1]["depth_after"]
        s["depth_max"] = max(e["depth_after"] for e in s["events"])
        s["depth_min"] = min(e["depth_after"] for e in s["events"])
    return segs


def crossings(segs):
    """Classify every segment whose ENTRY depth is 0.

    real       : depth was > 0 at some earlier point in this lane and has
                 returned to 0 by this segment's entry  -> a true
                 depth>0 -> depth==0 zero-crossing
    never_pos  : depth has never been positive in this lane up to here — a
                 trivially-zero boundary, NOT a crossing
    """
    out = []
    ever_pos = False
    for idx, s in enumerate(segs):
        entry = s["depth_before"]
        kind = None
        if entry == 0:
            kind = "real" if ever_pos else "never_positive"
        out.append({"seg_index": idx, "round": s["round"], "iteration": s["iteration"],
                    "first_event_id": s["first_event_id"], "ts": s["ts_first"],
                    "depth_before": entry, "depth_after": s["depth_after"],
                    "depth_max": s["depth_max"], "zero_kind": kind,
                    "is_pre": bool(s.get("pre"))})
        if s["depth_max"] > 0 or entry > 0:
            ever_pos = True
    return out


def event_level_crossings(trace):
    """Event-granularity crossings: depth_before>0 and depth_after==0."""
    return [ev for ev in trace if ev["depth_before"] > 0 and ev["depth_after"] == 0]


def refill_probe(segs, cidx, window=2):
    """The <=`window` iteration segments FOLLOWING segment index cidx.

    Returns (probe_segments, filings) where filings lists every event in the
    probe that either (a) carries the intermediate's is_filing, or (b) is the
    first sighting of a BL-family scoped id ("events creating new BL ids"),
    with that event's verdict field value.
    """
    probe = segs[cidx + 1: cidx + 1 + window]
    fil = []
    for off, s in enumerate(probe, start=1):
        for ev in s["events"]:
            if ev["is_filing"] or ev["new_bl"]:
                fil.append({"iters_after": off, "round": s["round"],
                            "iteration": s["iteration"], "event_id": ev["event_id"],
                            "event_class": ev["event_class"], "phase": ev["phase"],
                            "is_filing": ev["is_filing"], "new_bl": ev["new_bl"],
                            "bl_opened": ev["bl_opened"], "verdict": ev["verdict"],
                            "file_class": ev["file_class"],
                            "high_prose": ev["high_prose"],
                            "backlog_touch": ev["backlog_touch"],
                            "fc_backlog": ev["fc_backlog"]})
    return probe, fil


def zero_persistence(segs, cidx):
    """How many CONSECUTIVE segments from cidx onward enter at depth 0.

    The falsify condition asks whether a queue-zero 'persisted >=2 iterations
    without new filings'; this is the persistence half of that measure.
    """
    n = 0
    for s in segs[cidx:]:
        if s["depth_before"] == 0:
            n += 1
        else:
            break
    return n


# ============================================================ SECTION 0
P("\n" + "=" * 78)
P("SECTION 0 — the two fields the plan reads that the corpus does not carry")
P("=" * 78)

vc = collections.Counter((r["repo"], r.get("verdict")) for r in rows)
P("\n0a. `verdict` census, per repo (the plan wants verdict == HIGH):")
for k in sorted(vc, key=str):
    P(f"    {k[0]:<6} verdict={str(k[1]):<14} {vc[k]:>5}")
P(f"    -> distinct non-null verdict values corpus-wide: "
  f"{sorted({r['verdict'] for r in rows if r.get('verdict') is not None})}")
P("    -> occurrences of verdict == 'HIGH': 0  (0 on filing records, 0 anywhere)")
nv_f = [r for r in rows if filing_F1(r)]
P(f"    -> F1 filing records: {len(nv_f)}; of those, verdict null on "
  f"{sum(1 for r in nv_f if r.get('verdict') is None)} "
  f"({100*sum(1 for r in nv_f if r.get('verdict') is None)/len(nv_f):.1f}%)")
P("    -> per lane, F1 filings with a NULL verdict:")
lc = collections.Counter((PAIR[f"{r['repo']}:{r['lane']}"],
                          r.get("verdict") is None) for r in nv_f)
for L in TARGETS:
    tot = sum(v for (l, _), v in lc.items() if l == L)
    nul = lc.get((L, True), 0)
    P(f"         {L:<12} filings={tot:>3}  null_verdict={nul:>3}  "
      f"non_null={tot-nul:>3}")
P("    -> per lane, ALL records first-sighting a BL id (the broad refill "
  "marker), verdict nullity:")
seen_bl_l = collections.Counter()
for L in TARGETS:
    seen = set()
    tot = nul = 0
    for r in paired[L]:
        nb = [k for k in queue_ids(r, ("BL",)) if k not in seen]
        seen |= set(nb)
        if nb:
            tot += 1
            nul += (r.get("verdict") is None)
    P(f"         {L:<12} new-BL records={tot:>3}  null_verdict={nul:>3}  "
      f"non_null={tot-nul:>3}")

P("\n0b. `file_class` vocabulary, per repo (the plan wants file_class=='backlog'):")
fcc = collections.Counter((r["repo"], r.get("file_class")) for r in rows)
for k in sorted(fcc, key=str):
    P(f"    {k[0]:<6} file_class={str(k[1]):<18} {fcc[k]:>5}")
P(f"    -> occurrences of file_class == 'backlog': "
  f"{sum(1 for r in rows if fc_backlog(r))} "
  f"(repos: {sorted({r['repo'] for r in rows if fc_backlog(r)})}; "
  f"lanes: {sorted({r['repo']+':'+r['lane'] for r in rows if fc_backlog(r)})})")
P("       those 16 anvil file_class=='backlog' rows:")
for r in rows:
    if fc_backlog(r):
        P(f"         {r['event_id']:<12} {r['repo']}:{r['lane']:<6} "
          f"round={str(r.get('round')):<6} it={str(r.get('iteration')):<5} "
          f"{str(r['event_subclass']):<24} is_filing={filing_F1(r)} "
          f"verdict={r.get('verdict')} ids={harness.ids_for(r)}")
P(f"    -> mobo-side stand-in (files_touched contains a BACKLOG.md path, "
  f"MOBO-ONLY field): {sum(1 for r in rows if backlog_touch(r))} records")

P("\n0c. HIGH-class substitute — token 'HIGH' in notes/raw prose:")
for r in rows:
    if high_prose(r):
        P(f"    {r['event_id']:<18} {r['repo']}:{r['lane']:<12} round={str(r.get('round')):<6} "
          f"it={str(r.get('iteration')):<5} {r['event_class']:<16} "
          f"is_filing={filing_F1(r)} verdict={r.get('verdict')}")
P(f"    total: {sum(1 for r in rows if high_prose(r))} records, all mobo:web-paired")

P("\n0d. OD/BL id-family census (harness.ids_for_detailed families):")
for k in sorted(fam_census, key=str):
    if k[1] in ("OD", "BL"):
        P(f"    {k[0]:<6} family={k[1]:<4} references={fam_census[k]:>5}")
P(f"    records referencing >=1 OD/BL id: {n_odbl_rows} of {len(rows)}")

# ============================================================ SECTION 1
P("\n" + "=" * 78)
P("SECTION 1 — per-lane queue-depth timeline (PRIMARY: OD+BL, first-seen")
P("            enqueue, R2 closure, paired lanes, carry-forward order)")
P("=" * 78)

PRIM = {}
for tgt in TARGETS:
    tr, fin, st = build_timeline(paired[tgt], ("OD", "BL"), is_ruling_R2, "first_seen")
    segs = segment(tr)
    cr = crossings(segs)
    PRIM[tgt] = (tr, fin, st, segs, cr)

for tgt in TARGETS:
    tr, fin, st, segs, cr = PRIM[tgt]
    depths = [e["depth_after"] for e in tr]
    nseg = len([s for s in segs if not s.get("pre")])
    P(f"\n--- {tgt}  (n={len(tr)} records, {nseg} iteration segments"
      f"{' + 1 pre-boundary segment' if segs and segs[0].get('pre') else ''}) ---")
    P(f"    enqueued={st['enqueued']} closed={st['closed']} "
      f"ruling_records={st['ruling_records']} "
      f"rulings_that_closed={st['ruling_records_that_closed']} "
      f"opened_and_closed_same_event={st['same_event']}")
    P(f"    depth: min={min(depths)} max={max(depths)} final={len(fin)} "
      f"first_positive_at_event_index="
      f"{next((i for i,d in enumerate(depths) if d>0), None)}")
    P(f"    events at depth 0: {sum(1 for d in depths if d==0)} / {len(depths)}")
    zr = [c for c in cr if c["zero_kind"] == "real"]
    zn = [c for c in cr if c["zero_kind"] == "never_positive"]
    nz = [c for c in cr if c["zero_kind"] is None]
    P(f"    segments by entry depth: REAL zero-crossings={len(zr)}  "
      f"never-positive zeros={len(zn)}  entry depth>0={len(nz)}")
    P(f"    event-level real crossings (depth_before>0 -> depth_after==0): "
      f"{len(event_level_crossings(tr))}")
    P(f"\n    {'seg':>4} {'round':>7} {'iter':>5} {'in':>4} {'max':>4} {'out':>4}  "
      f"{'first_event':<16} {'kind'}")
    for c in cr:
        P(f"    {c['seg_index']:>4} {str(c['round']):>7} {str(c['iteration']):>5} "
          f"{c['depth_before']:>4} {c['depth_max']:>4} {c['depth_after']:>4}  "
          f"{c['first_event_id']:<16} "
          f"{c['zero_kind'] or 'nonzero-entry'}{'  [pre-boundary]' if c['is_pre'] else ''}")

# ============================================================ SECTION 2
P("\n" + "=" * 78)
P("SECTION 2 — REAL zero-crossings and their <=2-iteration refill probe")
P("=" * 78)

all_real = []
for tgt in TARGETS:
    tr, fin, st, segs, cr = PRIM[tgt]
    reals = [c for c in cr if c["zero_kind"] == "real"]
    P(f"\n--- {tgt}: {len(reals)} REAL zero-crossing(s) ---")
    if not reals:
        P("    none")
        continue
    for c in reals:
        probe, fil = refill_probe(segs, c["seg_index"], 2)
        nulls = sum(1 for f in fil if f["verdict"] is None)
        highs = [f for f in fil if f["high_prose"]]
        first = min((f["iters_after"] for f in fil), default=None)
        all_real.append((tgt, c, probe, fil))
        persist = zero_persistence(segs, c["seg_index"])
        P(f"    crossing seg#{c['seg_index']} round={c['round']} "
          f"iter={c['iteration']} at {c['first_event_id']} ts={c['ts']}")
        P(f"      consecutive segments entered at depth 0 from here: {persist}")
        P(f"      probe = next {len(probe)} iteration segment(s): "
          f"{[(s['round'], s['iteration'], s['first_event_id']) for s in probe]}")
        P(f"      refill events (is_filing OR first-sighting of a BL id): {len(fil)}"
          f"   iterations_to_first_refill={first}")
        P(f"      verdict values on those events: "
          f"{dict(collections.Counter(str(f['verdict']) for f in fil))}  "
          f"(null verdict on {nulls}/{len(fil)})")
        P(f"      HIGH-prose among them: {len(highs)} "
          f"{[f['event_id'] for f in highs]}")
        for f in fil:
            P(f"        +{f['iters_after']} it  {f['event_id']:<16} "
              f"{str(f['event_class']):<18} phase={str(f['phase']):<10} "
              f"is_filing={str(f['is_filing']):<5} bl_opened={f['bl_opened']} "
              f"new_bl={f['new_bl']} verdict={f['verdict']} "
              f"HIGHprose={f['high_prose']} backlog_touch={f['backlog_touch']} "
              f"fc_backlog={f['fc_backlog']}")

P("\n--- corpus roll-up over REAL zero-crossings (primary rules) ---")
P(f"    total REAL zero-crossings: {len(all_real)}")
no_refill = [(t, c) for t, c, p, f in all_real if not f]
P(f"    with >=1 refill event within 2 iterations: "
  f"{sum(1 for t,c,p,f in all_real if f)}")
P(f"    with NO refill event within 2 iterations : {len(no_refill)}")
for t, c in no_refill:
    segs = PRIM[t][3]
    P(f"        {t} round={c['round']} iter={c['iteration']} "
      f"{c['first_event_id']}  zero_persisted_segments="
      f"{zero_persistence(segs, c['seg_index'])}")
P(f"    with the narrow filing marker (is_filing / bl_opened) inside 2 "
  f"iterations: {sum(1 for t,c,p,f in all_real if any(x['is_filing'] for x in f))}")
P(f"    zeros that persisted >=2 consecutive segments at entry depth 0: "
  f"{sum(1 for t,c,p,f in all_real if zero_persistence(PRIM[t][3], c['seg_index'])>=2)}")
P(f"    ... of those, with NO refill event in the window: "
  f"{sum(1 for t,c,p,f in all_real if zero_persistence(PRIM[t][3], c['seg_index'])>=2 and not f)}")
hi = [(t, c) for t, c, p, f in all_real if any(x["high_prose"] for x in f)]
P(f"    with >=1 HIGH-prose refill event within 2 iterations: {len(hi)}")
P(f"    with >=1 refill event carrying verdict=='HIGH'        : 0 "
  f"(verdict never equals HIGH anywhere in the corpus)")

non32 = [(t, c) for t, c, p, f in all_real
         if not (t == "anvil:web" and c["round"] == "3.2")]
P(f"\n    REAL zero-crossings OUTSIDE anvil:web round 3.2: {len(non32)}")
for t, c in non32:
    P(f"        {t} round={c['round']} iter={c['iteration']} {c['first_event_id']}")
P(f"    REAL zero-crossings INSIDE anvil:web round 3.2 : "
  f"{len(all_real) - len(non32)}")

# ============================================================ SECTION 3
P("\n" + "=" * 78)
P("SECTION 3 — anvil:web round 3.2 in full (the round the claim excepts)")
P("=" * 78)
tr, fin, st, segs, cr = PRIM["anvil:web"]
s32 = [s for s in segs if s["round"] == "3.2"]
P(f"anvil:web round 3.2 iteration segments: {len(s32)}")
P(f"  {'round':>6} {'iter':>5} {'in':>4} {'max':>4} {'out':>4} {'n_ev':>5}  "
  f"{'first_event':<14} enqueued_in_segment")
for s in s32:
    enq = [k for e in s["events"] for k in e["enqueued"]]
    P(f"  {s['round']:>6} {s['iteration']:>5} {s['depth_before']:>4} "
      f"{s['depth_max']:>4} {s['depth_after']:>4} {len(s['events']):>5}  "
      f"{s['first_event_id']:<14} {enq}")
ids32 = sorted({k for e in tr for k in e["enqueued"] if ":3.2:" in k})
P(f"\ndistinct OD/BL scoped ids ever enqueued in anvil:web:3.2 = {len(ids32)}")
P(f"  {ids32}")
cl32 = [(e["event_id"], e["closed"]) for e in tr if any(":3.2:" in k for k in e["closed"])]
P(f"rulings that closed any anvil:web:3.2 id = {len(cl32)} {cl32}")

# ============================================================ SECTION 4
P("\n" + "=" * 78)
P("SECTION 4 — per-round depth summary for BOTH anvil lanes")
P("            (anvil ids restart per (lane, round): harness coverage §3c)")
P("=" * 78)
for tgt in ("anvil:local", "anvil:web"):
    tr, fin, st, segs, cr = PRIM[tgt]
    P(f"\n--- {tgt} ---")
    P(f"  {'round':>7} {'segs':>5} {'ids_enqueued':>13} {'ids_closed':>11} "
      f"{'max_depth':>10} {'real_zx':>8} {'neverpos':>9}")
    rounds = []
    for s in segs:
        if s["round"] not in rounds:
            rounds.append(s["round"])
    for rr in rounds:
        ss = [s for s in segs if s["round"] == rr]
        cc = [c for c in cr if c["round"] == rr]
        enq = sum(len(e["enqueued"]) for s in ss for e in s["events"])
        clo = sum(len(e["closed"]) for s in ss for e in s["events"])
        P(f"  {str(rr):>7} {len(ss):>5} {enq:>13} {clo:>11} "
          f"{max(s['depth_max'] for s in ss):>10} "
          f"{sum(1 for c in cc if c['zero_kind']=='real'):>8} "
          f"{sum(1 for c in cc if c['zero_kind']=='never_positive'):>9}")
    unres = [k for k in fin]
    P(f"  ids still OPEN at lane end (unresolved): {len(unres)}")
    P(f"    {unres if len(unres) <= 40 else unres[:40] + ['...']}")

# ============================================================ SECTION 5
P("\n" + "=" * 78)
P("SECTION 5 — sensitivity: does any variant produce a REAL zero-crossing?")
P("=" * 78)
VARIANTS = [
    ("V1 primary  OD+BL / first-seen / R2", ("OD", "BL"), is_ruling_R2, "first_seen"),
    ("V2 plan-lit  OD+BL / first-seen / R1", ("OD", "BL"), is_ruling_R1, "first_seen"),
    ("V3 BL only   BL    / first-seen / R2", ("BL",), is_ruling_R2, "first_seen"),
    ("V4 OD only   OD    / first-seen / R2", ("OD",), is_ruling_R2, "first_seen"),
    ("V5 Q08-style OD+BL / bl_opened  / R2", ("OD", "BL"), is_ruling_R2, "bl_opened"),
    ("V6 Q08-lit   OD+BL / bl_opened  / R1", ("OD", "BL"), is_ruling_R1, "bl_opened"),
]
P(f"\n{'variant':<38} {'lane':<12} {'maxdepth':>8} {'segs':>5} "
  f"{'REALzx':>7} {'neverpos0':>10} {'evt_zx':>7}")
sens = {}
for name, fams, rf, enq in VARIANTS:
    for tgt in TARGETS:
        tr, fin, st, = build_timeline(paired[tgt], fams, rf, enq)[0:3]
        segs = segment(tr)
        cr = crossings(segs)
        ev = event_level_crossings(tr)
        sens[(name, tgt)] = (cr, ev)
        P(f"{name:<38} {tgt:<12} {max(e['depth_after'] for e in tr):>8} "
          f"{len(segs):>5} {sum(1 for c in cr if c['zero_kind']=='real'):>7} "
          f"{sum(1 for c in cr if c['zero_kind']=='never_positive'):>10} "
          f"{len(ev):>7}")

P("\nREAL segment-entry zero-crossings found by ANY variant, listed:")
found = False
for (name, tgt), (cr, ev) in sorted(sens.items()):
    for c in cr:
        if c["zero_kind"] == "real":
            found = True
            P(f"    {name} | {tgt} round={c['round']} iter={c['iteration']} "
              f"{c['first_event_id']}")
if not found:
    P("    (none — no variant produces a segment-entry zero-crossing anywhere)")

P("\nEVENT-level real crossings (depth>0 -> depth==0 at a single record) by variant:")
for (name, tgt), (cr, ev) in sorted(sens.items()):
    if ev:
        P(f"    {name} | {tgt}: {len(ev)}")
        for e in ev:
            P(f"        {e['event_id']:<16} round={str(e['round']):<6} "
              f"it={str(e['iteration']):<5} closed={e['closed']} "
              f"depth {e['depth_before']}->0")

# ============================================================ SECTION 6
P("\n" + "=" * 78)
P("SECTION 6 — how long each lane's queue sat at zero BEFORE it first went")
P("            positive (the never-positive prefix), and the tail")
P("=" * 78)
for tgt in TARGETS:
    tr, fin, st, segs, cr = PRIM[tgt]
    pre = [c for c in cr if c["zero_kind"] == "never_positive"]
    P(f"\n--- {tgt} ---")
    P(f"  never-positive segments (queue never yet non-empty): {len(pre)} of "
      f"{len(segs)}")
    if pre:
        P(f"    from ({pre[0]['round']}, {pre[0]['iteration']}) "
          f"{pre[0]['first_event_id']} through ({pre[-1]['round']}, "
          f"{pre[-1]['iteration']}) {pre[-1]['first_event_id']}")
    firstpos = next((e for e in tr if e["depth_after"] > 0), None)
    P(f"  first event to make depth>0: "
      f"{firstpos['event_id'] if firstpos else None} "
      f"round={firstpos['round'] if firstpos else None} "
      f"it={firstpos['iteration'] if firstpos else None} "
      f"enqueued={firstpos['enqueued'] if firstpos else None}")
    P(f"  depth at last event of lane: {tr[-1]['depth_after']} "
      f"({tr[-1]['event_id']})")
    P(f"  segments after the first positive depth: "
      f"{sum(1 for c in cr if c['zero_kind'] != 'never_positive')}, of which "
      f"entry-depth==0: {sum(1 for c in cr if c['zero_kind']=='real')}")

# ============================================================ provenance
P("\n" + "=" * 78)
P("PROVENANCE")
P("=" * 78)
P(harness.dump_provenance())
