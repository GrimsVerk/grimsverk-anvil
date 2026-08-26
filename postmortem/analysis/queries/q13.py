#!/usr/bin/env python3
"""Q13 — per-iteration mint rate vs retire rate in both mobo lanes (H013).

Numbers + provenance only. No verdicts.

Reuses the shared intermediate queries/cluster-firstseen-intermediate.json
(corpus-wide first appearance per scoped id key, ordering_rule quoted in the
output). Nothing is rebuilt; the only increment computed here is the same
ordering key applied to mobo *retire* events (the intermediate stores first-
seen events only), which is exact for mobo because 0 of 616 mobo records have
a null timestamp_utc (every mobo anchor is "direct").
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import harness  # noqa: E402

FAMILIES = ("OD", "BL", "R")
INTERMEDIATE = HERE / "cluster-firstseen-intermediate.json"

out = []
def P(*a):
    line = " ".join(str(x) for x in a)
    out.append(line)
    print(line)

# ---------------------------------------------------------------- load
rows = harness.load()
mobo = [r for r in rows if r["repo"] == "mobo"]
harness.provenance(rows, mobo, "repo == 'mobo' (Q13 is mobo-only)")

null_ts = [r for r in mobo if r.get("timestamp_utc") is None]
harness.provenance(mobo, [r for r in mobo if r.get("timestamp_utc")],
                   "mobo rows with non-null timestamp_utc (ordering input)")

PAIR = {"local": "local", "ledger-local": "local", "web": "web",
        "ledger-web": "web", "runner": "local"}  # harness _MOBO_LANE_PAIR

def pair_of(r):
    return PAIR.get(r["lane"], r["lane"])

# ordering: intermediate meta.ordering_rule, applied to mobo (all direct)
order_key = {r["event_id"]: (r["timestamp_utc"], i)
             for i, r in enumerate(rows) if r["repo"] == "mobo"}
mobo_sorted = sorted(mobo, key=lambda r: order_key[r["event_id"]])
ordinal = {r["event_id"]: n for n, r in enumerate(mobo_sorted, 1)}

# ---------------------------------------------------------------- families
fam_of = {}
fam_conflict = Counter()
for r in mobo:
    for key, bare, fam, src in harness.ids_for_detailed(r):
        if key in fam_of and fam_of[key] != fam:
            fam_conflict[(key, fam_of[key], fam)] += 1
        fam_of[key] = fam
P("=" * 78)
P("Q13 — mint vs retire per iteration, mobo lanes (serves H013)")
P("=" * 78)
P(f"harness {harness.HARNESS_VERSION}")
P(f"mobo records: {len(mobo)} of {len(rows)}; null timestamp_utc on mobo: {len(null_ts)}")
P(f"distinct mobo scoped id keys seen on mobo rows: {len(fam_of)}")
P(f"family-tag conflicts across rows for one key: {len(fam_conflict)}")
P(f"family tag counts (mentions, harness.ids_for_detailed): "
  f"{dict(Counter(f for r in mobo for _, _, f, _ in harness.ids_for_detailed(r)).most_common())}")

# ---------------------------------------------------------------- intermediate
inter = json.loads(INTERMEDIATE.read_text())
P("")
P("REUSED INTERMEDIATE: queries/cluster-firstseen-intermediate.json")
P(f"  produced_by      : {inter['meta']['produced_by']}")
P(f"  harness_version  : {inter['meta']['harness_version']}")
P(f"  ordering_rule    : {inter['meta']['ordering_rule']}")
first_seen = inter["first_seen"]
mobo_fs = {k: v for k, v in first_seen.items() if k.startswith("mobo:")}
harness.provenance(len(first_seen), len(mobo_fs),
                   "intermediate first_seen entries scoped to repo mobo")

design = {k: v for k, v in mobo_fs.items() if fam_of.get(k) in FAMILIES}
harness.provenance(len(mobo_fs), len(design),
                   f"mobo first_seen keys whose family tag is in {FAMILIES}")
P("")
P(f"mobo first_seen keys: {len(mobo_fs)}; of family OD/BL/R: {len(design)}")
P(f"  dropped families: "
  f"{dict(Counter(fam_of.get(k) for k in mobo_fs if fam_of.get(k) not in FAMILIES).most_common())}")
P(f"  design keys per lane: {dict(Counter(v['lane'] and PAIR.get(v['lane'], v['lane']) for v in design.values()))}")

# ---------------------------------------------------------------- mint
mint = {k: v for k, v in design.items() if v.get("phase") == "ORACLE"}
harness.provenance(len(design), len(mint),
                   "OD/BL/R keys whose corpus-wide first-seen event has phase == 'ORACLE'")
non_oracle = {k: v for k, v in design.items() if v.get("phase") != "ORACLE"}

P("")
P("--- MINT (first-seen event phase == ORACLE) ---")
P(f"minted (ORACLE first-seen): {len(mint)}")
P(f"NOT minted on ORACLE (context number): {len(non_oracle)}")
P(f"  their first-seen phase: {dict(Counter(str(v.get('phase')) for v in non_oracle.values()).most_common())}")
P(f"  their first-seen lane : {dict(Counter(PAIR.get(v['lane'], v['lane']) for v in non_oracle.values()).most_common())}")
P(f"  their first-seen event_class: {dict(Counter(v['event_class'] for v in non_oracle.values()).most_common())}")

# --- why M1 is small: phase coverage on the rows that carry OD/BL/R ids ---
design_rows = [r for r in mobo
               if any(f in FAMILIES for _, _, f, _ in harness.ids_for_detailed(r))]
harness.provenance(mobo, design_rows, "mobo rows carrying at least one OD/BL/R id mention")
P(f"  CONTEXT — mobo rows carrying >=1 OD/BL/R id: {len(design_rows)}; "
  f"their phase: {dict(Counter(str(r.get('phase')) for r in design_rows).most_common())}")
P(f"  CONTEXT — phase over ALL mobo rows: "
  f"{dict(Counter(str(r.get('phase')) for r in mobo).most_common(6))} (top 6)")

# --- M2: the plan sentence's alternative reading -------------------------
# "first-seen timestamp of each id on ORACLE-phase events" = first appearance
# WITHIN the ORACLE-phase subset, ignoring earlier non-ORACLE mentions.
# INCREMENT computed here (the intermediate stores corpus-wide first-seen
# only); same ordering rule, applied to the ORACLE-phase mobo subset.
oracle_rows = sorted([r for r in mobo if r.get("phase") == "ORACLE"],
                     key=lambda r: order_key[r["event_id"]])
m2 = {}
for r in oracle_rows:
    for key, bare, fam, src in harness.ids_for_detailed(r):
        if fam in FAMILIES and key not in m2:
            m2[key] = {"event_id": r["event_id"], "effective_ts": r["timestamp_utc"],
                       "iteration": r.get("iteration"), "phase": "ORACLE",
                       "lane": r["lane"], "event_class": r["event_class"]}
harness.provenance(len(design), len(m2),
                   "M2: OD/BL/R keys appearing on >=1 ORACLE-phase mobo event "
                   "(first such event = mint event)")
P("")
P("M2 (alternative reading of the plan sentence: first appearance WITHIN the")
P("ORACLE-phase subset, earlier non-ORACLE mentions ignored). INCREMENT computed")
P("here, not in the shared intermediate; same ordering rule.")
P(f"  M2 minted keys: {len(m2)}  lanes "
  f"{dict(Counter(PAIR.get(v['lane'], v['lane']) for v in m2.values()).most_common())}")
P(f"  of which also M1 (corpus-wide first-seen was that ORACLE event): "
  f"{len(set(m2) & set(mint))}")
for lane in ("local", "web"):
    orl = [r for r in oracle_rows if pair_of(r) == lane]
    fams = Counter(f for r in orl for _, _, f, _ in harness.ids_for_detailed(r))
    withid = sum(1 for r in orl if harness.ids_for(r))
    P(f"  CONTEXT lane {lane}: ORACLE rows={len(orl)}, of them carrying ANY id={withid}; "
      f"id families on those rows: {dict(fams.most_common())}")

MINTS = [("M1 corpus-wide first-seen is an ORACLE event (primary, per brief)", mint),
         ("M2 first appearance within ORACLE-phase events (plan-sentence reading)", m2)]

mint_by_lane = {}
for mname, mset in MINTS:
    bl = defaultdict(list)
    it = defaultdict(Counter)
    for k, v in mset.items():
        ln = PAIR.get(v["lane"], v["lane"])
        bl[ln].append(k)
        it[ln][str(v.get("iteration"))] += 1
    mint_by_lane[mname] = bl
    P("")
    P(f"  [{mname}]")
    for lane in ("local", "web"):
        P(f"  lane {lane}: minted={len(bl[lane])} "
          f"families={dict(Counter(fam_of[k] for k in bl[lane]).most_common())}")
        P(f"    mint by mint-event iteration: "
          f"{dict(sorted(it[lane].items(), key=lambda x: (x[0]=='None', x[0])))}")

# ---------------------------------------------------------------- iterations
P("")
P("--- ITERATION DENOMINATORS ---")
iters = {}
for phase in ("ORACLE", "STEWARD"):
    sel = [r for r in mobo if r.get("phase") == phase]
    harness.provenance(mobo, sel, f"mobo rows with phase == '{phase}'")
    for lane in ("local", "web"):
        ln = [r for r in sel if pair_of(r) == lane]
        withit = [r for r in ln if r.get("iteration") is not None]
        harness.provenance(ln, withit,
                           f"{phase} rows in mobo lane-pair {lane} carrying a non-null iteration")
        vals = sorted({int(r["iteration"]) for r in withit})
        iters[(phase, lane)] = vals
        P(f"{phase:<8} lane {lane:<5}: rows={len(ln)} rows_with_iteration={len(withit)} "
          f"rows_iteration_null={len(ln)-len(withit)} distinct_iterations={len(vals)} {vals}")
        P(f"           raw lanes: {dict(Counter(r['lane'] for r in ln))} "
          f"tiers: {dict(Counter(r['evidence_tier'] for r in ln))} "
          f"rows_carrying_any_id: {sum(1 for r in ln if harness.ids_for(r))}")

# ---------------------------------------------------------------- retire
P("")
P("--- RETIRE: what counts as a 'plan' merge ---")
merges = [r for r in mobo if r["event_class"] == "pr_merged"]
harness.provenance(mobo, merges, "mobo rows with event_class == 'pr_merged'")
P(f"mobo pr_merged events: {len(merges)}")
P(f"file_class values over ALL mobo rows: "
  f"{dict(Counter(str(r.get('file_class')) for r in mobo).most_common())}")
P(f"file_class values over mobo pr_merged rows: "
  f"{dict(Counter(str(r.get('file_class')) for r in merges).most_common())}")
P(f"mobo rows with file_class == 'plan' (the plan's literal wording): "
  f"{sum(1 for r in mobo if r.get('file_class') == 'plan')}")
P(f"whole-corpus rows with file_class == 'plan': "
  f"{sum(1 for r in rows if r.get('file_class') == 'plan')}")
P("There is NO 'plan' value in the mobo file_class vocabulary. Three variants")
P("are reported; V2 (path-derived docs/plans/) is the primary reading.")

def is_plan_v1(r):
    return r.get("file_class") == "plan"

def is_plan_v2(r):
    return any(p.startswith("docs/plans/") for p in (r.get("files_touched") or []))

def is_plan_v3(r):
    return r.get("file_class") in ("documents", "mixed")

VARIANTS = [
    ("V1 file_class == 'plan' (literal plan wording)", is_plan_v1),
    ("V2 files_touched has a path under docs/plans/ (primary)", is_plan_v2),
    ("V3 file_class in {documents, mixed} (widest)", is_plan_v3),
]
for name, fn in VARIANTS:
    sel = [r for r in merges if fn(r)]
    harness.provenance(merges, sel, f"pr_merged rows matching plan-merge {name}")
    P(f"  {name}: {len(sel)} merge events; "
      f"file_class counts {dict(Counter(str(r.get('file_class')) for r in sel).most_common())}; "
      f"lane {dict(Counter(pair_of(r) for r in sel).most_common())}")

fn_map = {name: fn for name, fn in VARIANTS}
results = {}
for name, fn in VARIANTS:
    plan_merges = sorted([r for r in merges if fn(r)], key=lambda r: order_key[r["event_id"]])
    # retirement = first plan-merge (in corpus order) carrying the key
    retire_ev = {}
    for r in plan_merges:
        for key in harness.ids_for(r):
            if fam_of.get(key) in FAMILIES and key not in retire_ev:
                retire_ev[key] = r
    results[name] = (plan_merges, retire_ev)

# last corpus-wide appearance of each OD/BL/R key (increment, same ordering)
last_ev = {}
for r in mobo_sorted:
    for key, bare, fam, src in harness.ids_for_detailed(r):
        if fam in FAMILIES:
            last_ev[key] = r

def rlabel(mr, rr):
    if mr == 0 and rr == 0:
        return "undefined (0/0: no mint and no retire)"
    if rr == 0:
        return "INF (retire rate 0, mint rate > 0)"
    return format(mr / rr, ".4f")


P("")
P("--- RATES PER LANE (never pooled) ---")
for mname, mset in MINTS:
    for name, (plan_merges, retire_ev) in results.items():
        P("")
        P(f"[MINT {mname}]")
        P(f"[RETIRE {name}]")
        P(f"  OD/BL/R keys retired anywhere (any lane, minted or not): {len(retire_ev)}")
        for lane in ("local", "web"):
            minted = set(mint_by_lane[mname][lane])
            n_or = len(iters[("ORACLE", lane)])
            n_st = len(iters[("STEWARD", lane)])
            retired_minted = {k: v for k, v in retire_ev.items()
                              if k.startswith(f"mobo:{lane}:") and k in minted}
            retired_all = {k: v for k, v in retire_ev.items()
                           if k.startswith(f"mobo:{lane}:")}
            last_is_plan = {k for k in minted
                            if last_ev.get(k) is not None
                            and fn_map[name](last_ev[k])
                            and last_ev[k]["event_class"] == "pr_merged"}
            before_mint = {k for k, r in retired_minted.items()
                           if order_key[r["event_id"]] < order_key[mset[k]["event_id"]]}
            retired_after = {k: r for k, r in retired_minted.items() if k not in before_mint}
            mint_rate = len(minted) / n_or if n_or else None
            ret_rate = len(retired_minted) / n_st if n_st else None
            ratio = (mint_rate / ret_rate) if (ret_rate not in (None, 0)
                                               and mint_rate is not None) else None
            P(f"  lane {lane}:")
            P(f"    mint (OD/BL/R keys minted in this lane)    = {len(minted)}")
            P(f"    retire (of those minted keys, plan merge)  = {len(retired_minted)}")
            P(f"    retire (ALL OD/BL/R keys of this lane)     = {len(retired_all)}")
            P(f"    minted keys whose LAST corpus event is such a plan merge = {len(last_is_plan)}")
            P(f"    of the retired-minted: retire event PRECEDES the mint event = "
              f"{len(before_mint)} (0 by construction under M1); "
              f"retire at/after mint = {len(retired_after)}")
            ret_rate_g = len(retired_after) / n_st if n_st else None
            P(f"    retire per STEWARD iteration, guarded (retire-after-mint only) = "
              f"{'n/a' if ret_rate_g is None else format(ret_rate_g, '.4f')}; "
              f"ratio guarded = {rlabel(mint_rate, ret_rate_g)}")
            P(f"    ORACLE iterations (distinct, non-null)     = {n_or} {iters[('ORACLE', lane)]}")
            P(f"    STEWARD iterations (distinct, non-null)    = {n_st} {iters[('STEWARD', lane)]}")
            P(f"    mint per ORACLE iteration                  = "
              f"{'n/a' if mint_rate is None else format(mint_rate, '.4f')}")
            P(f"    retire per STEWARD iteration               = "
              f"{'n/a' if ret_rate is None else format(ret_rate, '.4f')}")
            P(f"    ratio (mint-rate / retire-rate)            = {rlabel(mint_rate, ret_rate)}")
            if retired_minted:
                P(f"    iteration of the retiring merge events      : "
                  f"{dict(Counter(str(r.get('iteration')) for r in retired_minted.values()).most_common())}")
                P(f"    phase of the retiring merge events          : "
                  f"{dict(Counter(str(r.get('phase')) for r in retired_minted.values()).most_common())}")

# ---------------------------------------------------------------- curve
P("")
P("--- RUNNING OPEN-COUNT CURVE (per lane; +1 mint event, -1 retire event) ---")
for mname, mset in MINTS:
  for name, (plan_merges, retire_ev) in results.items():
    P("")
    P(f"[MINT {mname} | RETIRE {name}]")
    for lane in ("local", "web"):
        minted = set(mint_by_lane[mname][lane])
        deltas = defaultdict(int)
        evinfo = {}
        for k in minted:
            v = mset[k]
            deltas[v["event_id"]] += 1
            evinfo[v["event_id"]] = (v["effective_ts"], v.get("iteration"), v.get("phase"),
                                     v["event_class"])
        dropped_before = 0
        for k, r in retire_ev.items():
            if k in minted:
                if order_key[r["event_id"]] < order_key[mset[k]["event_id"]]:
                    dropped_before += 1  # retire precedes mint -> not a retirement here
                    continue
                deltas[r["event_id"]] -= 1
                evinfo[r["event_id"]] = (r["timestamp_utc"], r.get("iteration"),
                                         r.get("phase"), r["event_class"])
        pts = sorted(deltas.items(), key=lambda kv: order_key[kv[0]])
        # end of iteration 1 in this lane (last ordinal of any lane row with iteration == 1)
        it1 = [r for r in mobo if pair_of(r) == lane and r.get("iteration") == 1]
        it1_end = max((ordinal[r["event_id"]] for r in it1), default=None)
        P(f"  lane {lane}: {len(pts)} change points; last ordinal of an iteration==1 row = {it1_end}; "
          f"retirements dropped because they precede their mint event = {dropped_before}")
        P(f"    ord    event_id     effective_ts          it   phase     event_class        d  open")
        zeros = []
        open_ct = 0
        for eid, d in pts:
            if d == 0:
                continue
            open_ct += d
            ts_, it_, ph_, ec_ = evinfo[eid]
            P(f"    {ordinal[eid]:<6} {eid:<12} {ts_:<21} {str(it_):<4} {str(ph_):<9} "
              f"{ec_:<18} {d:+d}  {open_ct}")
            if open_ct == 0:
                zeros.append((ordinal[eid], eid, ts_, it_, ph_))
        P(f"    final open count = {open_ct}")
        if not zeros:
            P(f"    zero touches: NONE anywhere on the curve")
        else:
            P(f"    zero touches: {len(zeros)} -> {zeros}")
            after = [z for z in zeros if it1_end is not None and z[0] > it1_end]
            P(f"    zero touches after the last iteration==1 row (ordinal > {it1_end}): "
              f"{len(after)} -> {after}")

P("")
P("--- PROVENANCE ---")
P(harness.dump_provenance())

(HERE / "q13-raw-output.txt").write_text("\n".join(out) + "\n")
