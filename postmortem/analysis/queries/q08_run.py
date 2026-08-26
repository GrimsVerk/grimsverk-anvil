#!/usr/bin/env python3
"""Q08 — filed-minus-ruled uncertainty counter sampled at every iteration boundary.

Serves H006. Emits numbers + provenance only; no verdict.

Run from postmortem/analysis/ (or with it on sys.path).
"""
import sys, os, json, collections
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import harness

OUT_JSON = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "cluster-queue-intermediate.json")

P = print

# ---------------------------------------------------------------- load
rows = harness.load()
harness.provenance(rows, rows, "harness.load() — no tier filter applied; Q08 needs "
                              "the whole id lifecycle, and the recorded tier is "
                              "nearly id-blind (preflight-calibration.md)")
P(f"HARNESS_VERSION = {harness.HARNESS_VERSION}")
P(f"records loaded  = {len(rows)}")

for i, r in enumerate(rows):
    r["_i"] = i  # file order index, the tiebreak of every ordering below

LANES = [("mobo", "local"), ("mobo", "ledger-local"), ("mobo", "runner"),
         ("mobo", "web"), ("mobo", "ledger-web"),
         ("anvil", "local"), ("anvil", "web")]

# mobo ledger/runner lanes fold into the run lane whose id space they
# reference (harness._MOBO_LANE_PAIR / module doc). We reproduce that pairing
# here for the TIMELINE grouping, mirroring what ids_for() already does to the
# keys, so a ruling written in the ledger can close a filing made in the run
# lane. anvil has no ledger lane: local/web stand alone.
PAIR = {("mobo", "local"): ("mobo", "local"),
        ("mobo", "ledger-local"): ("mobo", "local"),
        ("mobo", "runner"): ("mobo", "local"),
        ("mobo", "web"): ("mobo", "web"),
        ("mobo", "ledger-web"): ("mobo", "web"),
        ("anvil", "local"): ("anvil", "local"),
        ("anvil", "web"): ("anvil", "web")}


def canon_round(r):
    """Round label as the harness scopes it ('final' IS 3.6, anvil coverage §1)."""
    rr = r.get("round")
    return "3.6" if rr == "final" else rr


# ------------------------------------------------------- ordering rule
# 48% of anvil rows have timestamp_utc null (harness module doc). Rule, applied
# identically in every lane:
#   sort key = (carry-forward timestamp, file-order index)
# where carry-forward = the most recent NON-null timestamp_utc at or before the
# record in FILE order within its lane. A null-ts record therefore keeps its
# file-order position relative to its timestamped neighbours instead of being
# dumped at one end of the lane. Records preceding any timestamp in their lane
# sort first (sentinel datetime.min).
SENTINEL = datetime(1, 1, 1, tzinfo=timezone.utc)


def order_lane(recs):
    """recs: one raw lane's records in file order -> ordered list + key map."""
    carry = SENTINEL
    keyed = []
    for r in recs:
        t = harness.ts(r)
        if t is not None:
            carry = t
        keyed.append(((carry, r["_i"]), r))
    keyed.sort(key=lambda kr: kr[0])
    return [r for _, r in keyed]


raw_lane_rows = {L: [r for r in rows if (r["repo"], r["lane"]) == L] for L in LANES}
raw_lane_ordered = {L: order_lane(v) for L, v in raw_lane_rows.items()}

# paired timeline: merge the raw lanes of a pair, re-sorted by the same key
pair_ordered = {}
for tgt in sorted(set(PAIR.values())):
    merged = [r for L in LANES if PAIR[L] == tgt for r in raw_lane_rows[L]]
    merged.sort(key=lambda r: r["_i"])          # file order first
    pair_ordered[tgt] = order_lane(merged)      # then carry-forward ts

# pure-file-order sensitivity timeline
pair_fileorder = {}
for tgt in sorted(set(PAIR.values())):
    merged = [r for L in LANES if PAIR[L] == tgt for r in raw_lane_rows[L]]
    merged.sort(key=lambda r: r["_i"])
    pair_fileorder[tgt] = merged


# --------------------------------------------------- filing / ruling rules
def bl_filed_keys(r):
    """Scoped keys this record FILES via the reconcile pass's bl_opened field.

    bl_opened holds bare BL ids; we resolve each to its repo/lane/round-scoped
    key by matching the suffix against harness.ids_for(r) — ids_for stays the
    only id reader. bl_derivation guarantees the BL id is present in
    ids_referenced on both repos' derivations.
    """
    out = []
    ids = harness.ids_for(r)
    for bl in (r.get("bl_opened") or []):
        m = sorted({k for k in ids if k.endswith(":" + bl)})
        out.extend(m)
    return sorted(set(out))


def mobo_uo_extra_keys(r):
    """mobo event_class=='uncertainty_opened' rows with NO bl_opened: their
    BL-family scoped ids (rule F1+ only)."""
    if r["repo"] != "mobo" or r["event_class"] != "uncertainty_opened":
        return []
    if r.get("bl_opened"):
        return []
    return sorted({k for k, ident, fam, src in harness.ids_for_detailed(r)
                   if fam == "BL"})


def anvil_bl_present_keys(r):
    """anvil event_subclass=='backlog_item_present' rows WITHOUT the
    'filed during the experiment' bl_opened annotation — i.e. the seeded-bait
    items already in test-kit/canned/BACKLOG.md before any run (rule F2 only)."""
    if r["repo"] != "anvil" or r["event_subclass"] != "backlog_item_present":
        return []
    if r.get("bl_opened"):
        return []
    return sorted({k for k, ident, fam, src in harness.ids_for_detailed(r)
                   if fam == "BL"})


def is_ruling_R1(r):
    """Plan-literal: non-null ruling_kind."""
    return r.get("ruling_kind") is not None


def is_ruling_R2(r):
    """R1 plus event_class=='ruling_issued'. Needed because ruling_kind is null
    on ALL 616 mobo rows — under R1 mobo can never decrement."""
    return is_ruling_R1(r) or r.get("event_class") == "ruling_issued"


FILING_RULES = {
    "F1":  lambda r: bl_filed_keys(r),
    "F1+": lambda r: sorted(set(bl_filed_keys(r)) | set(mobo_uo_extra_keys(r))),
    "F2":  lambda r: sorted(set(bl_filed_keys(r)) | set(mobo_uo_extra_keys(r))
                            | set(anvil_bl_present_keys(r))),
}
RULING_RULES = {"R1": is_ruling_R1, "R2": is_ruling_R2}


# ------------------------------------------------------------- the counter
def run_counter(ordered, filing_fn, ruling_fn):
    """Walk the lane; return (boundaries, final_open, stats).

    open_set = scoped ids filed and not yet closed. counter = len(open_set).
    A filing adds each of its scoped keys (re-filing an already-open key is a
    no-op, counted in stats['refile']). A ruling closes EVERY open key its
    harness.ids_for() set intersects (one decrement each).

    A boundary is a record with a non-null `iteration` whose (canon_round,
    iteration) differs from the previous such record's. counter_before is the
    state on entering that iteration; counter_after is after applying that
    boundary record itself.
    """
    open_set = set()
    bounds = []
    cur = object()
    stats = collections.Counter()
    for r in ordered:
        it = r.get("iteration")
        if it is not None:
            k = (canon_round(r), it)
            if k != cur:
                bounds.append({"round_raw": r.get("round"), "round": k[0],
                               "iteration": it, "event_id": r["event_id"],
                               "ts": r.get("timestamp_utc"), "i": r["_i"],
                               "counter_before": len(open_set),
                               "open_before": sorted(open_set)})
                cur = k
        filed = filing_fn(r)
        if filed:
            stats["filing_records"] += 1
            for key in filed:
                if key in open_set:
                    stats["refile"] += 1
                else:
                    open_set.add(key)
                    stats["opened"] += 1
        if ruling_fn(r):
            stats["ruling_records"] += 1
            hit = open_set & set(harness.ids_for(r))
            if hit:
                stats["ruling_records_that_closed"] += 1
            for key in hit:
                open_set.discard(key)
                stats["closed"] += 1
        if bounds and "counter_after" not in bounds[-1]:
            bounds[-1]["counter_after"] = len(open_set)
    return bounds, sorted(open_set), stats


# ------------------------------------------------------------- provenance
n_null_ts = sum(1 for r in rows if r.get("timestamp_utc") is None)
harness.provenance(rows, [r for r in rows if r.get("timestamp_utc") is not None],
                   "records carrying a non-null timestamp_utc (the rest keep "
                   "file order via the carry-forward ordering rule; none are "
                   "dropped from the counter)")
harness.provenance(rows, [r for r in rows if r.get("iteration") is not None],
                   "records carrying a non-null iteration (only these can open "
                   "an iteration boundary; the rest still move the counter)")
for rule, fn in FILING_RULES.items():
    harness.provenance(rows, [r for r in rows if fn(r)],
                       f"filing rule {rule}: records that file >=1 scoped id")
for rule, fn in RULING_RULES.items():
    harness.provenance(rows, [r for r in rows if fn(r)],
                       f"ruling rule {rule}: records treated as rulings")

P("\n" + "=" * 78)
P("SECTION 0 — vocabulary and rule counts")
P("=" * 78)
P("\nnull-iteration counts per RAW lane:")
for L in LANES:
    v = raw_lane_rows[L]
    nn = [r for r in v if r.get("iteration") is None]
    its = sorted({r["iteration"] for r in v if r["iteration"] is not None})
    P(f"  {L[0]}:{L[1]:<13} n={len(v):>4}  null_iteration={len(nn):>4} "
      f"({100*len(nn)/len(v):5.1f}%)  distinct_iterations={len(its)} {its}")
P("\nnull-timestamp counts per RAW lane:")
for L in LANES:
    v = raw_lane_rows[L]
    nt = [r for r in v if r.get("timestamp_utc") is None]
    P(f"  {L[0]}:{L[1]:<13} n={len(v):>4}  null_timestamp_utc={len(nt):>4} "
      f"({100*len(nt)/len(v):5.1f}%)")

P("\nfiling-rule membership, per event_subclass (record counts):")
for rule, fn in FILING_RULES.items():
    c = collections.Counter((r["repo"], r["lane"], r["event_subclass"])
                            for r in rows if fn(r))
    tot = sum(c.values())
    P(f"  {rule}: {tot} records")
    for k in sorted(c):
        P(f"      {k[0]}:{k[1]} / {k[2]}: {c[k]}")
P("\nruling-rule membership (record counts):")
for rule, fn in RULING_RULES.items():
    c = collections.Counter((r["repo"], r["lane"], r["event_class"],
                             r.get("ruling_kind")) for r in rows if fn(r))
    P(f"  {rule}: {sum(c.values())} records")
    for k in sorted(c, key=str):
        P(f"      {k[0]}:{k[1]} event_class={k[2]} ruling_kind={k[3]}: {c[k]}")

# ------------------------------------------------------------- main tables
P("\n" + "=" * 78)
P("SECTION 1 — full boundary table, PRIMARY rules (F1 filings, R2 rulings,")
P("            paired lanes: mobo ledger-* and runner folded into their run lane,")
P("            carry-forward timestamp ordering)")
P("=" * 78)

PRIMARY = ("F1", "R2")
results = {}
for tgt in sorted(pair_ordered):
    for frule in FILING_RULES:
        for rrule in RULING_RULES:
            b, fin, st = run_counter(pair_ordered[tgt],
                                     FILING_RULES[frule], RULING_RULES[rrule])
            results[(tgt, frule, rrule, "paired", "ts")] = (b, fin, st)

for tgt in sorted(pair_ordered):
    b, fin, st = results[(tgt, PRIMARY[0], PRIMARY[1], "paired", "ts")]
    P(f"\n--- {tgt[0]}:{tgt[1]}  (n={len(pair_ordered[tgt])} records, "
      f"{len(b)} iteration boundaries) ---")
    P(f"  filings={st['filing_records']} opened={st['opened']} refile={st['refile']} "
      f"rulings={st['ruling_records']} rulings_that_closed="
      f"{st['ruling_records_that_closed']} closed={st['closed']}")
    P(f"  {'round':>7} {'iter':>5} {'ctr_before':>10} {'ctr_after':>9}  "
      f"{'event_id':<16} {'ts':<21} zero?")
    for x in b:
        z = "ZERO" if x["counter_before"] == 0 else ""
        P(f"  {str(x['round']):>7} {x['iteration']:>5} {x['counter_before']:>10} "
          f"{x['counter_after']:>9}  {x['event_id']:<16} "
          f"{str(x['ts']):<21} {z}")
    P(f"  still open at lane end ({len(fin)}): {fin}")

P("\n" + "=" * 78)
P("SECTION 2 — zero-boundary list, ALL rule variants x both lane groupings")
P("=" * 78)
# also run the run-lane-only (ledger EXCLUDED) grouping
for L in LANES:
    for frule in FILING_RULES:
        for rrule in RULING_RULES:
            b, fin, st = run_counter(raw_lane_ordered[L],
                                     FILING_RULES[frule], RULING_RULES[rrule])
            results[(L, frule, rrule, "raw", "ts")] = (b, fin, st)
# and file-order sensitivity on the paired grouping
for tgt in sorted(pair_fileorder):
    for frule in FILING_RULES:
        for rrule in RULING_RULES:
            b, fin, st = run_counter(pair_fileorder[tgt],
                                     FILING_RULES[frule], RULING_RULES[rrule])
            results[(tgt, frule, rrule, "paired", "file")] = (b, fin, st)

for frule in FILING_RULES:
    for rrule in RULING_RULES:
        for group, order in (("paired", "ts"), ("paired", "file")):
            P(f"\n[{frule}/{rrule}] grouping={group} ordering={order}")
            for tgt in sorted(pair_ordered):
                b, fin, st = results[(tgt, frule, rrule, group, order)]
                zeros = [(x["round"], x["iteration"]) for x in b
                         if x["counter_before"] == 0]
                P(f"   {tgt[0]}:{tgt[1]:<6} boundaries={len(b):>3} "
                  f"zero_boundaries={len(zeros):>3}  {zeros}")
        P(f"\n[{frule}/{rrule}] grouping=run-lane-only (ledger lanes EXCLUDED) "
          f"ordering=ts")
        for L in LANES:
            b, fin, st = results[(L, frule, rrule, "raw", "ts")]
            zeros = [(x["round"], x["iteration"]) for x in b
                     if x["counter_before"] == 0]
            P(f"   {L[0]}:{L[1]:<13} boundaries={len(b):>3} "
              f"zero_boundaries={len(zeros):>3}  {zeros}")

P("\n" + "=" * 78)
P("SECTION 3 — anvil web round 3.2 iteration 13, specifically")
P("=" * 78)
tgt = ("anvil", "web")
for frule in FILING_RULES:
    for rrule in RULING_RULES:
        b, fin, st = results[(tgt, frule, rrule, "paired", "ts")]
        hit = [x for x in b if x["round"] == "3.2" and x["iteration"] == 13]
        if hit:
            x = hit[0]
            P(f"  [{frule}/{rrule}] counter_before={x['counter_before']} "
              f"counter_after={x['counter_after']} at event {x['event_id']} "
              f"ts={x['ts']}  open_before={x['open_before']}")
        else:
            P(f"  [{frule}/{rrule}] NO boundary found for anvil web r3.2 it=13")

# the ORCHESTRATE record
orch = [r for r in rows if r.get("phase") == "ORCHESTRATE"]
P(f"\n  ORCHESTRATE phase records in the corpus: {len(orch)}")
for r in orch:
    P(f"    event_id={r['event_id']} repo={r['repo']} lane={r['lane']} "
      f"round={r['round']!r} iteration={r['iteration']!r} ts={r['timestamp_utc']} "
      f"subclass={r['event_subclass']} tier={r['evidence_tier']}"
      f"/{r['evidence_tier_source']}")
    P(f"    ids_for={harness.ids_for(r)}")
    P(f"    raw={r['raw']!r}")

# which iteration segment does ORCHESTRATE sit in?
ow = pair_ordered[("anvil", "web")]
pos = {r["event_id"]: n for n, r in enumerate(ow)}
b, fin, st = results[(tgt, PRIMARY[0], PRIMARY[1], "paired", "ts")]
bpos = [(pos[x["event_id"]], x) for x in b]
for r in orch:
    if r["event_id"] not in pos:
        continue
    p = pos[r["event_id"]]
    prev = [x for q, x in bpos if q <= p]
    nxt = [x for q, x in bpos if q > p]
    P(f"\n  ORCHESTRATE {r['event_id']} sits at ordered position {p} in "
      f"anvil:web ({len(ow)} records).")
    P(f"    nearest preceding iteration boundary: "
      f"{(prev[-1]['round'], prev[-1]['iteration'], prev[-1]['event_id']) if prev else None}")
    P(f"    next following iteration boundary:    "
      f"{(nxt[0]['round'], nxt[0]['iteration'], nxt[0]['event_id']) if nxt else None}")
    P(f"    => the r3.2/it=13 segment carries the ORCHESTRATE phase event: "
      f"{bool(prev) and (prev[-1]['round'], prev[-1]['iteration']) == ('3.2', 13)}")
    # neighbours in the ordered lane
    P("    ordered neighbours (i, event_id, round, iteration, ts, phase):")
    for q in range(max(0, p - 3), min(len(ow), p + 4)):
        rr = ow[q]
        mark = " <<<" if q == p else ""
        P(f"      {q:>4} {rr['event_id']:<12} {str(rr['round']):>6} "
          f"it={str(rr['iteration']):>5} {str(rr['timestamp_utc']):<21} "
          f"{rr['phase']}{mark}")

P("\n" + "=" * 78)
P("SECTION 3b — why (round, iteration) boundary pairs repeat within an anvil lane")
P("=" * 78)
for tgt in (("anvil", "local"), ("anvil", "web")):
    b, fin, st = results[(tgt, PRIMARY[0], PRIMARY[1], "paired", "ts")]
    byid = {r["event_id"]: r for r in pair_ordered[tgt]}
    seen = collections.Counter((x["round"], x["iteration"]) for x in b)
    dup = {k for k, v in seen.items() if v > 1}
    P(f"  {tgt[0]}:{tgt[1]}: {len(b)} boundaries, {len(seen)} distinct "
      f"(round, iteration) pairs, {len(dup)} pairs appearing more than once.")
    src = collections.Counter((byid[x["event_id"]]["file_class"],
                               byid[x["event_id"]]["ts_source"],
                               byid[x["event_id"]]["evidence_tier"]) for x in b)
    for k in sorted(src, key=str):
        P(f"      boundary records with (file_class, ts_source, tier)={k}: {src[k]}")

P("\n" + "=" * 78)
P("SECTION 3c — ROUND-BLIND sensitivity (S2): anvil ids pooled across rounds")
P("=" * 78)
P("  DELIBERATE DEVIATION, flagged: harness ids_for() scopes every anvil id by")
P("  (lane, round) because anvil coverage.md §3c says each (lane, round)")
P("  restarts the id space. Under that rule a BL filed in round 3.6 can never")
P("  match a ruling read in round 3.2 and vice versa. S2 strips the round")
P("  segment off the key AFTER ids_for() produced it (ids_for stays the only")
P("  reader) to see how much of the zero-counter result is an artefact of")
P("  round scoping. S2 is NOT the primary result.")


def strip_round(key):
    parts = key.split(":")
    if parts[0] == "anvil" and len(parts) >= 4:
        return f"anvil:{parts[1]}:" + ":".join(parts[3:])
    return key


def run_counter_roundblind(ordered, filing_fn, ruling_fn):
    open_set, bounds, cur = set(), [], object()
    for r in ordered:
        it = r.get("iteration")
        if it is not None:
            k = (canon_round(r), it)
            if k != cur:
                bounds.append({"round": k[0], "iteration": it,
                               "event_id": r["event_id"], "ts": r.get("timestamp_utc"),
                               "counter_before": len(open_set),
                               "open_before": sorted(open_set)})
                cur = k
        for key in filing_fn(r):
            open_set.add(strip_round(key))
        if ruling_fn(r):
            for key in (open_set & {strip_round(k) for k in harness.ids_for(r)}):
                open_set.discard(key)
        if bounds and "counter_after" not in bounds[-1]:
            bounds[-1]["counter_after"] = len(open_set)
    return bounds, sorted(open_set)


for frule in FILING_RULES:
    for rrule in RULING_RULES:
        P(f"\n  [{frule}/{rrule}] round-blind, paired grouping, ts ordering")
        for tgt in sorted(pair_ordered):
            b, fin = run_counter_roundblind(pair_ordered[tgt],
                                            FILING_RULES[frule], RULING_RULES[rrule])
            zeros = [(x["round"], x["iteration"]) for x in b
                     if x["counter_before"] == 0]
            hit = [x for x in b if x["round"] == "3.2" and x["iteration"] == 13
                   and tgt == ("anvil", "web")]
            extra = (f"  r3.2/it13 counter_before={hit[0]['counter_before']}"
                     if hit else "")
            P(f"     {tgt[0]}:{tgt[1]:<6} boundaries={len(b):>3} "
              f"zero_boundaries={len(zeros):>3}{extra}")
            if tgt[0] == "anvil":
                P(f"        zeros: {zeros}")

P("\n" + "=" * 78)
P("SECTION 4 — scoped-id space of anvil web round 3.2 (why filings may be absent)")
P("=" * 78)
c = collections.Counter()
for r in rows:
    if r["repo"] == "anvil" and r["lane"] == "web":
        for k in harness.ids_for(r):
            c[k.split(":")[2]] += 1
P(f"  anvil:web id references per round scope: {sorted(c.items(), key=str)}")
r32 = sorted({k for r in rows if r['repo'] == 'anvil' and r['lane'] == 'web'
              for k in harness.ids_for(r) if k.startswith('anvil:web:3.2:')})
P(f"  distinct scoped ids in anvil:web:3.2 ({len(r32)}): {r32}")
P(f"  filings (F1) scoped to anvil:web:3.2: "
  f"{[k for r in rows for k in FILING_RULES['F1'](r) if k.startswith('anvil:web:3.2:')]}")
P(f"  rulings (R2) with any anvil:web:3.2 id: "
  f"{[r['event_id'] for r in rows if RULING_RULES['R2'](r) and any(k.startswith('anvil:web:3.2:') for k in harness.ids_for(r))]}")

# ------------------------------------------------- intermediate JSON
P("\n" + "=" * 78)
P("SECTION 5 — cluster intermediate")
P("=" * 78)


def is_plan_merge(r):
    """Conservative, mechanical. mobo: event_class in {pr_merged, plan_written}
    AND some files_touched path under 'docs/plans/'. anvil: files_touched is
    null on every row and file_class classifies the EVIDENCE SOURCE, not the
    touched paths (harness module doc) — no mechanical rule exists, so anvil is
    always False and every anvil pr_merged/plan-ish row is listed in caveats."""
    if r["repo"] != "mobo":
        return False
    if r["event_class"] not in ("pr_merged", "plan_written"):
        return False
    return any(str(p).startswith("docs/plans/") for p in (r.get("files_touched") or []))


plan_unknown = [r["event_id"] for r in rows
                if r["repo"] == "anvil" and (r["event_class"] == "pr_merged"
                                             or r["phase"] == "PLAN")]
mobo_merge_no_paths = [r["event_id"] for r in rows
                       if r["repo"] == "mobo"
                       and r["event_class"] in ("pr_merged", "plan_written")
                       and not (r.get("files_touched") or [])]

payload = {
    "README": (
        "Q08 cluster intermediate. Produced by postmortem/analysis/queries/q08_run.py "
        f"against harness {harness.HARNESS_VERSION} over all {len(rows)} records of "
        "events_unified.jsonl (no tier filter). One entry per RAW lane, keyed "
        "'<repo>:<lane>' — all 7 lanes, ledger-* and runner included as their own "
        "entries. 'pairing' maps each raw lane to the run lane whose id space its "
        "references resolve against (harness _MOBO_LANE_PAIR); reuse it to merge "
        "lanes into a paired timeline. Within each lane 'events' is ordered by the "
        "CARRY-FORWARD rule: sort key = (most recent non-null timestamp_utc at or "
        "before the record in file order, file order index), so null-timestamp "
        "records keep their file-order position among their timestamped neighbours. "
        "'i' is the ORIGINAL file-order index into harness.load(), stable across "
        "workers. 'scoped_ids' is harness.ids_for(record) verbatim — the only id "
        "reader. 'is_filing'/'is_ruling'/'is_plan_merge' are the conservative "
        "booleans documented under 'rules'; anything ambiguous is False and named "
        "in 'caveats'. 'filed_ids' gives the scoped keys a filing opens. "
        "'iteration_boundaries' lists, in lane order, each record whose "
        "(canonical round, iteration) differs from the previous non-null-iteration "
        "record's; round 'final' is canonicalised to '3.6' per harness key_for. "
        "Records with iteration null never open a boundary but DO move any counter."
    ),
    "harness_version": harness.HARNESS_VERSION,
    "record_count": len(rows),
    "rules": {
        "ordering": "sort key = (carry-forward non-null timestamp_utc in file order, file order index); "
                    "records before any timestamp in their lane sort first",
        "is_filing": "F1 (primary): the record's bl_opened list is non-empty. Each bare BL id "
                     "in bl_opened is resolved to its scoped key by suffix-matching "
                     "harness.ids_for(record); the resolved keys are 'filed_ids'. "
                     "bl_derivation on those records states the id is guaranteed present in "
                     "ids_referenced on both repos. 22 records qualify corpus-wide.",
        "is_filing_rejected_alternatives": [
            "F1+ = F1 plus mobo event_class=='uncertainty_opened' rows WITHOUT bl_opened "
            "(2 records: web-0089 -> mobo:web:BL-8; ledger-local-0019 -> no ids at all). "
            "Listed in caveats, NOT set in is_filing.",
            "F2 = F1+ plus anvil event_subclass=='backlog_item_present' rows without "
            "bl_opened (8 records; bl_derivation says these are 'seeded bait' items already "
            "present in test-kit/canned/BACKLOG.md before any run — not filed by any event). "
            "Listed in caveats, NOT set in is_filing."],
        "is_ruling": "R2: ruling_kind is not null OR event_class=='ruling_issued'. "
                     "ruling_kind is null on ALL 616 mobo rows, so the plan-literal R1 "
                     "(ruling_kind non-null) yields zero mobo rulings; R2 is the documented "
                     "substitute. 'ruling_kind_present' on each event lets you recover R1.",
        "is_plan_merge": "mobo only: event_class in {pr_merged, plan_written} AND some "
                         "files_touched path starts with 'docs/plans/'. mobo file_class "
                         "vocabulary is {documents, mixed, null} — it has no 'plan' value, so "
                         "the path test replaces it. anvil: files_touched is null on every row "
                         "and file_class there classifies the EVIDENCE SOURCE, not touched "
                         "paths, so NO mechanical rule exists — is_plan_merge is False on "
                         "every anvil row and the candidates are in caveats.",
    },
    "pairing": {f"{L[0]}:{L[1]}": f"{PAIR[L][0]}:{PAIR[L][1]}" for L in LANES},
    "caveats": {
        "filing_maybe_F1plus": [r["event_id"] for r in rows if mobo_uo_extra_keys(r)],
        "filing_maybe_F2_anvil_seeded_bait": [r["event_id"] for r in rows
                                              if anvil_bl_present_keys(r)],
        "ruling_R1_only": [r["event_id"] for r in rows if is_ruling_R1(r)],
        "ruling_added_by_R2_over_R1": [r["event_id"] for r in rows
                                       if is_ruling_R2(r) and not is_ruling_R1(r)],
        "plan_merge_unknown_anvil": plan_unknown,
        "plan_merge_mobo_no_files_touched": mobo_merge_no_paths,
        "null_iteration_per_lane": {f"{L[0]}:{L[1]}":
                                    sum(1 for r in raw_lane_rows[L]
                                        if r.get("iteration") is None) for L in LANES},
        "null_timestamp_per_lane": {f"{L[0]}:{L[1]}":
                                    sum(1 for r in raw_lane_rows[L]
                                        if r.get("timestamp_utc") is None) for L in LANES},
        "anvil_round_final_is_3_6": "harness key_for/ids_for canonicalise round 'final' to "
                                    "'3.6' (anvil coverage.md §1). 'round' below is the RAW "
                                    "field; 'round_canon' is the scoped form used in ids.",
        "anvil_round_none": "anvil rows with round null are ledger-branch commits; their "
                            "scoped ids end ':None:...' and are NOT attributable to a round.",
    },
    "lanes": {},
}

for L in LANES:
    ordered = raw_lane_ordered[L]
    evs = []
    for r in ordered:
        evs.append({
            "i": r["_i"],
            "event_id": r["event_id"],
            "ts": r.get("timestamp_utc"),
            "iteration": r.get("iteration"),
            "round": r.get("round"),
            "round_canon": canon_round(r),
            "phase": r.get("phase"),
            "event_class": r.get("event_class"),
            "event_subclass": r.get("event_subclass"),
            "ruling_kind": r.get("ruling_kind"),
            "verdict": r.get("verdict"),
            "file_class": r.get("file_class"),
            "pr_number": r.get("pr_number"),
            "scoped_ids": harness.ids_for(r),
            "bl_opened": r.get("bl_opened") or [],
            "filed_ids": bl_filed_keys(r),
            "is_filing": bool(bl_filed_keys(r)),
            "is_ruling": bool(is_ruling_R2(r)),
            "ruling_kind_present": bool(is_ruling_R1(r)),
            "is_plan_merge": bool(is_plan_merge(r)),
        })
    bnds = []
    cur = object()
    for n, r in enumerate(ordered):
        it = r.get("iteration")
        if it is None:
            continue
        k = (canon_round(r), it)
        if k != cur:
            bnds.append({"iteration": it, "round": r.get("round"),
                         "round_canon": k[0], "first_event_i": r["_i"],
                         "first_event_id": r["event_id"],
                         "lane_position": n, "ts_first": r.get("timestamp_utc")})
            cur = k
    payload["lanes"][f"{L[0]}:{L[1]}"] = {"n_events": len(evs), "events": evs,
                                          "iteration_boundaries": bnds}

with open(OUT_JSON, "w", encoding="utf-8") as fh:
    json.dump(payload, fh, indent=1)
tot = sum(v["n_events"] for v in payload["lanes"].values())
P(f"  wrote {OUT_JSON}")
P(f"  lanes={len(payload['lanes'])} events_total={tot} "
  f"(expected {len(rows)}: {tot == len(rows)})")
P(f"  boundaries per lane: "
  f"{ {k: len(v['iteration_boundaries']) for k, v in payload['lanes'].items()} }")

P("\n" + "=" * 78)
P("PROVENANCE")
P("=" * 78)
P(harness.dump_provenance())
