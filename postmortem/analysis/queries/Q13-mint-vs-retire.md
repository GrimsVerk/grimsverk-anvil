# Q13 — Per-iteration mint rate against retire rate in both mobo lanes

**Query:** Q13. **Serves:** H013 (AGENT-0826 H2).
**Harness:** `postmortem/analysis/harness.py` `1.0.1-frozen-20260826` (frozen; no local patch).
**Shared intermediate reused:** `postmortem/analysis/queries/cluster-firstseen-intermediate.json`
(corpus-wide first appearance per scoped id key; its `meta.ordering_rule` is quoted verbatim in
the raw output below and is the ordering used everywhere here). It was **not** rebuilt.

**Increments computed in this worker's own code** (the intermediate does not carry them; stated
per the contract's "note the gap" rule):

1. the same ordering key applied to mobo **retire** events and to a corpus-wide **last-seen**
   event per key — exact for mobo because 0 of 616 mobo rows have a null `timestamp_utc`, so
   every mobo anchor in the intermediate is `direct`;
2. mint variant **M2** — first appearance of a key *within the ORACLE-phase subset* (see below).

## Definitional choices forced by the data (read before the numbers)

**"merge event with `file_class` = plan" does not exist in this corpus.** mobo `file_class` is
path-derived and its full vocabulary over all 616 mobo rows is
`{documents: 406, None: 200, mixed: 10}`; over the 82 `pr_merged` rows it is
`{documents: 61, None: 17, mixed: 4}`. Rows with `file_class == 'plan'`: **0 on mobo, 0 in the
whole 1650-row corpus.** Three retire variants are therefore reported side by side:

| variant | rule | matching `pr_merged` events | file_class of those | lane split |
|---|---|---|---|---|
| V1 | `file_class == 'plan'` (the plan's literal wording) | 0 | — | — |
| V2 (primary) | any `files_touched` path under `docs/plans/` | 13 | documents 13 | local 7, web 6 |
| V3 (widest) | `file_class in {documents, mixed}` | 65 | documents 61, mixed 4 | web 35, local 30 |

**Mint has two readings, both reported.** The brief's rule (M1) is "the id's *corpus-wide* first
appearance is on an ORACLE-phase event of that lane". The plan sentence ("first-seen timestamp of
each id on ORACLE-phase events") also admits M2, "first appearance within the ORACLE-phase
subset". M1 is primary; M2 is labelled everywhere it appears.

Under M2 a key can be first mentioned on a non-ORACLE event and be carried by a plan merge
*before* its ORACLE mint event. Those cases are counted and reported (`retire event PRECEDES the
mint event`), and the open-count curve **drops** them (a retirement is only applied at/after that
key's mint event) so the curve cannot go negative. A guarded retire rate/ratio is printed
alongside the unguarded one. Under M1 the count is 0 by construction.

Retirement of a key = its **first** appearance (in corpus order) on a matching plan merge. The
claim's stricter "last event = plan-landing merge" reading is reported separately as
`minted keys whose LAST corpus event is such a plan merge`.

## Headline numbers (per lane, never pooled)

Primary reading = mint M1 (corpus-wide first-seen is an ORACLE event) x retire V2 (`docs/plans/`):

| lane | mint | retire | ORACLE its | STEWARD its | mint/ORACLE-it | retire/STEWARD-it | ratio | curve touches zero after iteration 1? |
|---|---|---|---|---|---|---|---|---|
| local | 0 | 0 | 7 | 8 | 0.0000 | 0.0000 | undefined (0/0) | curve is flat at 0 for its whole length (0 change points) — nothing ever minted |
| web | 5 | 0 | 5 | 6 | 1.0000 | 0.0000 | INF (retire rate 0, mint rate > 0) | no — 2 change points, both mints, open count 4 then 5, never returns to 0 |

All other (mint x retire) combinations, same lanes:

| mint | retire | lane | mint | retire | mint/OR-it | retire/ST-it | ratio | zero touch after it.1 |
|---|---|---|---|---|---|---|---|---|
| M1 | V1 | local | 0 | 0 | 0.0000 | 0.0000 | undefined (0/0) | flat at 0, no change points |
| M1 | V1 | web | 5 | 0 | 1.0000 | 0.0000 | INF | no |
| M1 | V3 | local | 0 | 0 | 0.0000 | 0.0000 | undefined (0/0) | flat at 0, no change points |
| M1 | V3 | web | 5 | 3 | 1.0000 | 0.5000 | 2.0000 | no (min open count 2) |
| M2 | V1 | local | 0 | 0 | 0.0000 | 0.0000 | undefined (0/0) | flat at 0, no change points |
| M2 | V1 | web | 25 | 0 | 5.0000 | 0.0000 | INF | no (monotone up to 25) |
| M2 | V2 | local | 0 | 0 | 0.0000 | 0.0000 | undefined (0/0) | flat at 0, no change points |
| M2 | V2 | web | 25 | 17 (8 at/after mint) | 5.0000 | 2.8333 (guarded 1.3333) | 1.7647 (guarded 3.7500) | no (min open count 1 at the first mint) |
| M2 | V3 | local | 0 | 0 | 0.0000 | 0.0000 | undefined (0/0) | flat at 0, no change points |
| M2 | V3 | web | 25 | 23 (11 at/after mint) | 5.0000 | 3.8333 (guarded 1.8333) | 1.3043 (guarded 2.7273) | no (min open count 1 at the first mint) |

Zero-touch scan: across **all six** (mint x retire) combinations, the mobo **web** open-count
curve never returns to 0 after its first mint (first mint at ordinal 56 or 68, both inside
iteration 1; the last row carrying `iteration == 1` in the web lane is ordinal 355). The mobo
**local** curve has no change points at all — it is identically 0 over the whole run because no
OD/BL/R id is ever minted there, which is an id-coverage fact about the lane, not a queue
returning to empty.

## Full query code

```python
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
```

## Raw output (verbatim)

```
==============================================================================
Q13 — mint vs retire per iteration, mobo lanes (serves H013)
==============================================================================
harness 1.0.1-frozen-20260826
mobo records: 616 of 1650; null timestamp_utc on mobo: 0
distinct mobo scoped id keys seen on mobo rows: 322
family-tag conflicts across rows for one key: 0
family tag counts (mentions, harness.ids_for_detailed): {'OD': 952, 'R': 839, 'BL': 549, 'ESC': 413, 'F': 382, 'V': 142, 'S': 71, 'RN': 18}

REUSED INTERMEDIATE: queries/cluster-firstseen-intermediate.json
  produced_by      : postmortem/analysis/queries/cluster_firstseen.py
  harness_version  : 1.0.1-frozen-20260826
  ordering_rule    : Events are ordered within each repo by (effective_ts, file_index), where file_index is the record's 0-based position in harness.load() file order; effective_ts is the record's own timestamp_utc when non-null (anchor "direct"), and otherwise the timestamp_utc of the nearest PRECEDING timestamped event in the same (repo, lane) in file order, falling back to the nearest FOLLOWING timestamped event in the same (repo, lane) when none precedes it (anchor "interpolated"); the first event carrying a scoped id key under that order is that key's first-seen event.

mobo first_seen keys: 322; of family OD/BL/R: 156
  dropped families: {'ESC': 75, 'F': 58, 'V': 19, 'S': 11, 'RN': 3}
  design keys per lane: {'local': 85, 'web': 71}

--- MINT (first-seen event phase == ORACLE) ---
minted (ORACLE first-seen): 5
NOT minted on ORACLE (context number): 151
  their first-seen phase: {'None': 142, 'STEWARD': 6, 'WAIT': 3}
  their first-seen lane : {'local': 85, 'web': 66}
  their first-seen event_class: {'ruling_issued': 50, 'operator_action': 38, 'plan_written': 22, 'check_failed': 20, 'uncertainty_opened': 9, 'worker_dispatched': 7, 'finding_logged': 5}
  CONTEXT — mobo rows carrying >=1 OD/BL/R id: 187; their phase: {'None': 140, 'STEWARD': 17, 'ORACLE': 15, 'WAIT': 12, 'PLAN': 2, 'MID WRAP-UP': 1}
  CONTEXT — phase over ALL mobo rows: {'None': 309, 'WAIT': 143, 'STEWARD': 78, 'ORACLE': 58, 'RUN STOPPED': 3, 'RESTART/UPDATE': 3} (top 6)

M2 (alternative reading of the plan sentence: first appearance WITHIN the
ORACLE-phase subset, earlier non-ORACLE mentions ignored). INCREMENT computed
here, not in the shared intermediate; same ordering rule.
  M2 minted keys: 25  lanes {'web': 25}
  of which also M1 (corpus-wide first-seen was that ORACLE event): 5
  CONTEXT lane local: ORACLE rows=36, of them carrying ANY id=0; id families on those rows: {}
  CONTEXT lane web: ORACLE rows=22, of them carrying ANY id=19; id families on those rows: {'BL': 18, 'OD': 14, 'ESC': 11, 'R': 8, 'F': 3, 'V': 1}

  [M1 corpus-wide first-seen is an ORACLE event (primary, per brief)]
  lane local: minted=0 families={}
    mint by mint-event iteration: {}
  lane web: minted=5 families={'OD': 2, 'R': 2, 'BL': 1}
    mint by mint-event iteration: {'1': 5}

  [M2 first appearance within ORACLE-phase events (plan-sentence reading)]
  lane local: minted=0 families={}
    mint by mint-event iteration: {}
  lane web: minted=25 families={'BL': 10, 'OD': 10, 'R': 5}
    mint by mint-event iteration: {'1': 6, '2': 4, '3': 4, '5': 7, '7': 4}

--- ITERATION DENOMINATORS ---
ORACLE   lane local: rows=36 rows_with_iteration=35 rows_iteration_null=1 distinct_iterations=7 [1, 3, 5, 7, 13, 17, 20]
           raw lanes: {'local': 35, 'ledger-local': 1} tiers: {'recorded': 35, 'reconstructed': 1} rows_carrying_any_id: 0
ORACLE   lane web  : rows=22 rows_with_iteration=22 rows_iteration_null=0 distinct_iterations=5 [1, 2, 3, 5, 7]
           raw lanes: {'web': 22} tiers: {'reconstructed': 22} rows_carrying_any_id: 19
STEWARD  lane local: rows=54 rows_with_iteration=53 rows_iteration_null=1 distinct_iterations=8 [1, 3, 5, 7, 8, 9, 11, 15]
           raw lanes: {'local': 53, 'ledger-local': 1} tiers: {'recorded': 53, 'reconstructed': 1} rows_carrying_any_id: 0
STEWARD  lane web  : rows=24 rows_with_iteration=24 rows_iteration_null=0 distinct_iterations=6 [1, 2, 3, 4, 6, 8]
           raw lanes: {'web': 24} tiers: {'reconstructed': 24} rows_carrying_any_id: 22

--- RETIRE: what counts as a 'plan' merge ---
mobo pr_merged events: 82
file_class values over ALL mobo rows: {'documents': 406, 'None': 200, 'mixed': 10}
file_class values over mobo pr_merged rows: {'documents': 61, 'None': 17, 'mixed': 4}
mobo rows with file_class == 'plan' (the plan's literal wording): 0
whole-corpus rows with file_class == 'plan': 0
There is NO 'plan' value in the mobo file_class vocabulary. Three variants
are reported; V2 (path-derived docs/plans/) is the primary reading.
  V1 file_class == 'plan' (literal plan wording): 0 merge events; file_class counts {}; lane {}
  V2 files_touched has a path under docs/plans/ (primary): 13 merge events; file_class counts {'documents': 13}; lane {'local': 7, 'web': 6}
  V3 file_class in {documents, mixed} (widest): 65 merge events; file_class counts {'documents': 61, 'mixed': 4}; lane {'web': 35, 'local': 30}

--- RATES PER LANE (never pooled) ---

[MINT M1 corpus-wide first-seen is an ORACLE event (primary, per brief)]
[RETIRE V1 file_class == 'plan' (literal plan wording)]
  OD/BL/R keys retired anywhere (any lane, minted or not): 0
  lane local:
    mint (OD/BL/R keys minted in this lane)    = 0
    retire (of those minted keys, plan merge)  = 0
    retire (ALL OD/BL/R keys of this lane)     = 0
    minted keys whose LAST corpus event is such a plan merge = 0
    of the retired-minted: retire event PRECEDES the mint event = 0 (0 by construction under M1); retire at/after mint = 0
    retire per STEWARD iteration, guarded (retire-after-mint only) = 0.0000; ratio guarded = undefined (0/0: no mint and no retire)
    ORACLE iterations (distinct, non-null)     = 7 [1, 3, 5, 7, 13, 17, 20]
    STEWARD iterations (distinct, non-null)    = 8 [1, 3, 5, 7, 8, 9, 11, 15]
    mint per ORACLE iteration                  = 0.0000
    retire per STEWARD iteration               = 0.0000
    ratio (mint-rate / retire-rate)            = undefined (0/0: no mint and no retire)
  lane web:
    mint (OD/BL/R keys minted in this lane)    = 5
    retire (of those minted keys, plan merge)  = 0
    retire (ALL OD/BL/R keys of this lane)     = 0
    minted keys whose LAST corpus event is such a plan merge = 0
    of the retired-minted: retire event PRECEDES the mint event = 0 (0 by construction under M1); retire at/after mint = 0
    retire per STEWARD iteration, guarded (retire-after-mint only) = 0.0000; ratio guarded = INF (retire rate 0, mint rate > 0)
    ORACLE iterations (distinct, non-null)     = 5 [1, 2, 3, 5, 7]
    STEWARD iterations (distinct, non-null)    = 6 [1, 2, 3, 4, 6, 8]
    mint per ORACLE iteration                  = 1.0000
    retire per STEWARD iteration               = 0.0000
    ratio (mint-rate / retire-rate)            = INF (retire rate 0, mint rate > 0)

[MINT M1 corpus-wide first-seen is an ORACLE event (primary, per brief)]
[RETIRE V2 files_touched has a path under docs/plans/ (primary)]
  OD/BL/R keys retired anywhere (any lane, minted or not): 92
  lane local:
    mint (OD/BL/R keys minted in this lane)    = 0
    retire (of those minted keys, plan merge)  = 0
    retire (ALL OD/BL/R keys of this lane)     = 51
    minted keys whose LAST corpus event is such a plan merge = 0
    of the retired-minted: retire event PRECEDES the mint event = 0 (0 by construction under M1); retire at/after mint = 0
    retire per STEWARD iteration, guarded (retire-after-mint only) = 0.0000; ratio guarded = undefined (0/0: no mint and no retire)
    ORACLE iterations (distinct, non-null)     = 7 [1, 3, 5, 7, 13, 17, 20]
    STEWARD iterations (distinct, non-null)    = 8 [1, 3, 5, 7, 8, 9, 11, 15]
    mint per ORACLE iteration                  = 0.0000
    retire per STEWARD iteration               = 0.0000
    ratio (mint-rate / retire-rate)            = undefined (0/0: no mint and no retire)
  lane web:
    mint (OD/BL/R keys minted in this lane)    = 5
    retire (of those minted keys, plan merge)  = 0
    retire (ALL OD/BL/R keys of this lane)     = 41
    minted keys whose LAST corpus event is such a plan merge = 0
    of the retired-minted: retire event PRECEDES the mint event = 0 (0 by construction under M1); retire at/after mint = 0
    retire per STEWARD iteration, guarded (retire-after-mint only) = 0.0000; ratio guarded = INF (retire rate 0, mint rate > 0)
    ORACLE iterations (distinct, non-null)     = 5 [1, 2, 3, 5, 7]
    STEWARD iterations (distinct, non-null)    = 6 [1, 2, 3, 4, 6, 8]
    mint per ORACLE iteration                  = 1.0000
    retire per STEWARD iteration               = 0.0000
    ratio (mint-rate / retire-rate)            = INF (retire rate 0, mint rate > 0)

[MINT M1 corpus-wide first-seen is an ORACLE event (primary, per brief)]
[RETIRE V3 file_class in {documents, mixed} (widest)]
  OD/BL/R keys retired anywhere (any lane, minted or not): 143
  lane local:
    mint (OD/BL/R keys minted in this lane)    = 0
    retire (of those minted keys, plan merge)  = 0
    retire (ALL OD/BL/R keys of this lane)     = 85
    minted keys whose LAST corpus event is such a plan merge = 0
    of the retired-minted: retire event PRECEDES the mint event = 0 (0 by construction under M1); retire at/after mint = 0
    retire per STEWARD iteration, guarded (retire-after-mint only) = 0.0000; ratio guarded = undefined (0/0: no mint and no retire)
    ORACLE iterations (distinct, non-null)     = 7 [1, 3, 5, 7, 13, 17, 20]
    STEWARD iterations (distinct, non-null)    = 8 [1, 3, 5, 7, 8, 9, 11, 15]
    mint per ORACLE iteration                  = 0.0000
    retire per STEWARD iteration               = 0.0000
    ratio (mint-rate / retire-rate)            = undefined (0/0: no mint and no retire)
  lane web:
    mint (OD/BL/R keys minted in this lane)    = 5
    retire (of those minted keys, plan merge)  = 3
    retire (ALL OD/BL/R keys of this lane)     = 58
    minted keys whose LAST corpus event is such a plan merge = 0
    of the retired-minted: retire event PRECEDES the mint event = 0 (0 by construction under M1); retire at/after mint = 3
    retire per STEWARD iteration, guarded (retire-after-mint only) = 0.5000; ratio guarded = 2.0000
    ORACLE iterations (distinct, non-null)     = 5 [1, 2, 3, 5, 7]
    STEWARD iterations (distinct, non-null)    = 6 [1, 2, 3, 4, 6, 8]
    mint per ORACLE iteration                  = 1.0000
    retire per STEWARD iteration               = 0.5000
    ratio (mint-rate / retire-rate)            = 2.0000
    iteration of the retiring merge events      : {'None': 3}
    phase of the retiring merge events          : {'None': 3}

[MINT M2 first appearance within ORACLE-phase events (plan-sentence reading)]
[RETIRE V1 file_class == 'plan' (literal plan wording)]
  OD/BL/R keys retired anywhere (any lane, minted or not): 0
  lane local:
    mint (OD/BL/R keys minted in this lane)    = 0
    retire (of those minted keys, plan merge)  = 0
    retire (ALL OD/BL/R keys of this lane)     = 0
    minted keys whose LAST corpus event is such a plan merge = 0
    of the retired-minted: retire event PRECEDES the mint event = 0 (0 by construction under M1); retire at/after mint = 0
    retire per STEWARD iteration, guarded (retire-after-mint only) = 0.0000; ratio guarded = undefined (0/0: no mint and no retire)
    ORACLE iterations (distinct, non-null)     = 7 [1, 3, 5, 7, 13, 17, 20]
    STEWARD iterations (distinct, non-null)    = 8 [1, 3, 5, 7, 8, 9, 11, 15]
    mint per ORACLE iteration                  = 0.0000
    retire per STEWARD iteration               = 0.0000
    ratio (mint-rate / retire-rate)            = undefined (0/0: no mint and no retire)
  lane web:
    mint (OD/BL/R keys minted in this lane)    = 25
    retire (of those minted keys, plan merge)  = 0
    retire (ALL OD/BL/R keys of this lane)     = 0
    minted keys whose LAST corpus event is such a plan merge = 0
    of the retired-minted: retire event PRECEDES the mint event = 0 (0 by construction under M1); retire at/after mint = 0
    retire per STEWARD iteration, guarded (retire-after-mint only) = 0.0000; ratio guarded = INF (retire rate 0, mint rate > 0)
    ORACLE iterations (distinct, non-null)     = 5 [1, 2, 3, 5, 7]
    STEWARD iterations (distinct, non-null)    = 6 [1, 2, 3, 4, 6, 8]
    mint per ORACLE iteration                  = 5.0000
    retire per STEWARD iteration               = 0.0000
    ratio (mint-rate / retire-rate)            = INF (retire rate 0, mint rate > 0)

[MINT M2 first appearance within ORACLE-phase events (plan-sentence reading)]
[RETIRE V2 files_touched has a path under docs/plans/ (primary)]
  OD/BL/R keys retired anywhere (any lane, minted or not): 92
  lane local:
    mint (OD/BL/R keys minted in this lane)    = 0
    retire (of those minted keys, plan merge)  = 0
    retire (ALL OD/BL/R keys of this lane)     = 51
    minted keys whose LAST corpus event is such a plan merge = 0
    of the retired-minted: retire event PRECEDES the mint event = 0 (0 by construction under M1); retire at/after mint = 0
    retire per STEWARD iteration, guarded (retire-after-mint only) = 0.0000; ratio guarded = undefined (0/0: no mint and no retire)
    ORACLE iterations (distinct, non-null)     = 7 [1, 3, 5, 7, 13, 17, 20]
    STEWARD iterations (distinct, non-null)    = 8 [1, 3, 5, 7, 8, 9, 11, 15]
    mint per ORACLE iteration                  = 0.0000
    retire per STEWARD iteration               = 0.0000
    ratio (mint-rate / retire-rate)            = undefined (0/0: no mint and no retire)
  lane web:
    mint (OD/BL/R keys minted in this lane)    = 25
    retire (of those minted keys, plan merge)  = 17
    retire (ALL OD/BL/R keys of this lane)     = 41
    minted keys whose LAST corpus event is such a plan merge = 1
    of the retired-minted: retire event PRECEDES the mint event = 9 (0 by construction under M1); retire at/after mint = 8
    retire per STEWARD iteration, guarded (retire-after-mint only) = 1.3333; ratio guarded = 3.7500
    ORACLE iterations (distinct, non-null)     = 5 [1, 2, 3, 5, 7]
    STEWARD iterations (distinct, non-null)    = 6 [1, 2, 3, 4, 6, 8]
    mint per ORACLE iteration                  = 5.0000
    retire per STEWARD iteration               = 2.8333
    ratio (mint-rate / retire-rate)            = 1.7647
    iteration of the retiring merge events      : {'None': 17}
    phase of the retiring merge events          : {'None': 17}

[MINT M2 first appearance within ORACLE-phase events (plan-sentence reading)]
[RETIRE V3 file_class in {documents, mixed} (widest)]
  OD/BL/R keys retired anywhere (any lane, minted or not): 143
  lane local:
    mint (OD/BL/R keys minted in this lane)    = 0
    retire (of those minted keys, plan merge)  = 0
    retire (ALL OD/BL/R keys of this lane)     = 85
    minted keys whose LAST corpus event is such a plan merge = 0
    of the retired-minted: retire event PRECEDES the mint event = 0 (0 by construction under M1); retire at/after mint = 0
    retire per STEWARD iteration, guarded (retire-after-mint only) = 0.0000; ratio guarded = undefined (0/0: no mint and no retire)
    ORACLE iterations (distinct, non-null)     = 7 [1, 3, 5, 7, 13, 17, 20]
    STEWARD iterations (distinct, non-null)    = 8 [1, 3, 5, 7, 8, 9, 11, 15]
    mint per ORACLE iteration                  = 0.0000
    retire per STEWARD iteration               = 0.0000
    ratio (mint-rate / retire-rate)            = undefined (0/0: no mint and no retire)
  lane web:
    mint (OD/BL/R keys minted in this lane)    = 25
    retire (of those minted keys, plan merge)  = 23
    retire (ALL OD/BL/R keys of this lane)     = 58
    minted keys whose LAST corpus event is such a plan merge = 6
    of the retired-minted: retire event PRECEDES the mint event = 12 (0 by construction under M1); retire at/after mint = 11
    retire per STEWARD iteration, guarded (retire-after-mint only) = 1.8333; ratio guarded = 2.7273
    ORACLE iterations (distinct, non-null)     = 5 [1, 2, 3, 5, 7]
    STEWARD iterations (distinct, non-null)    = 6 [1, 2, 3, 4, 6, 8]
    mint per ORACLE iteration                  = 5.0000
    retire per STEWARD iteration               = 3.8333
    ratio (mint-rate / retire-rate)            = 1.3043
    iteration of the retiring merge events      : {'None': 23}
    phase of the retiring merge events          : {'None': 23}

--- RUNNING OPEN-COUNT CURVE (per lane; +1 mint event, -1 retire event) ---

[MINT M1 corpus-wide first-seen is an ORACLE event (primary, per brief) | RETIRE V1 file_class == 'plan' (literal plan wording)]
  lane local: 0 change points; last ordinal of an iteration==1 row = 351; retirements dropped because they precede their mint event = 0
    ord    event_id     effective_ts          it   phase     event_class        d  open
    final open count = 0
    zero touches: NONE anywhere on the curve
  lane web: 2 change points; last ordinal of an iteration==1 row = 355; retirements dropped because they precede their mint event = 0
    ord    event_id     effective_ts          it   phase     event_class        d  open
    68     web-0020     2026-08-20T08:56:00Z  1    ORACLE    ruling_issued      +4  4
    150    web-0038     2026-08-20T09:38:04Z  1    ORACLE    ruling_issued      +1  5
    final open count = 5
    zero touches: NONE anywhere on the curve

[MINT M1 corpus-wide first-seen is an ORACLE event (primary, per brief) | RETIRE V2 files_touched has a path under docs/plans/ (primary)]
  lane local: 0 change points; last ordinal of an iteration==1 row = 351; retirements dropped because they precede their mint event = 0
    ord    event_id     effective_ts          it   phase     event_class        d  open
    final open count = 0
    zero touches: NONE anywhere on the curve
  lane web: 2 change points; last ordinal of an iteration==1 row = 355; retirements dropped because they precede their mint event = 0
    ord    event_id     effective_ts          it   phase     event_class        d  open
    68     web-0020     2026-08-20T08:56:00Z  1    ORACLE    ruling_issued      +4  4
    150    web-0038     2026-08-20T09:38:04Z  1    ORACLE    ruling_issued      +1  5
    final open count = 5
    zero touches: NONE anywhere on the curve

[MINT M1 corpus-wide first-seen is an ORACLE event (primary, per brief) | RETIRE V3 file_class in {documents, mixed} (widest)]
  lane local: 0 change points; last ordinal of an iteration==1 row = 351; retirements dropped because they precede their mint event = 0
    ord    event_id     effective_ts          it   phase     event_class        d  open
    final open count = 0
    zero touches: NONE anywhere on the curve
  lane web: 3 change points; last ordinal of an iteration==1 row = 355; retirements dropped because they precede their mint event = 0
    ord    event_id     effective_ts          it   phase     event_class        d  open
    68     web-0020     2026-08-20T08:56:00Z  1    ORACLE    ruling_issued      +4  4
    150    web-0038     2026-08-20T09:38:04Z  1    ORACLE    ruling_issued      +1  5
    199    web-0061     2026-08-20T10:33:09Z  None None      pr_merged          -3  2
    final open count = 2
    zero touches: NONE anywhere on the curve

[MINT M2 first appearance within ORACLE-phase events (plan-sentence reading) | RETIRE V1 file_class == 'plan' (literal plan wording)]
  lane local: 0 change points; last ordinal of an iteration==1 row = 351; retirements dropped because they precede their mint event = 0
    ord    event_id     effective_ts          it   phase     event_class        d  open
    final open count = 0
    zero touches: NONE anywhere on the curve
  lane web: 14 change points; last ordinal of an iteration==1 row = 355; retirements dropped because they precede their mint event = 0
    ord    event_id     effective_ts          it   phase     event_class        d  open
    56     web-0019     2026-08-20T08:52:00Z  1    ORACLE    worker_dispatched  +1  1
    68     web-0020     2026-08-20T08:56:00Z  1    ORACLE    ruling_issued      +4  5
    150    web-0038     2026-08-20T09:38:04Z  1    ORACLE    ruling_issued      +1  6
    231    web-0074     2026-08-20T10:43:00Z  3    ORACLE    ruling_issued      +1  7
    242    web-0077     2026-08-20T10:47:17Z  3    ORACLE    ruling_issued      +2  9
    243    web-0078     2026-08-20T10:47:17Z  3    ORACLE    ruling_issued      +1  10
    265    web-0091     2026-08-20T10:58:00Z  5    ORACLE    worker_dispatched  +1  11
    284    web-0097     2026-08-20T11:03:57Z  5    ORACLE    ruling_issued      +1  12
    423    web-0120     2026-08-20T12:40:16Z  2    ORACLE    worker_dispatched  +2  14
    433    web-0123     2026-08-20T12:44:58Z  2    ORACLE    ruling_issued      +2  16
    502    web-0141     2026-08-20T13:13:00Z  5    ORACLE    worker_dispatched  +1  17
    526    web-0147     2026-08-20T13:20:59Z  5    ORACLE    ruling_issued      +4  21
    552    web-0156     2026-08-20T13:37:00Z  7    ORACLE    worker_dispatched  +2  23
    556    web-0159     2026-08-20T13:41:06Z  7    ORACLE    ruling_issued      +2  25
    final open count = 25
    zero touches: NONE anywhere on the curve

[MINT M2 first appearance within ORACLE-phase events (plan-sentence reading) | RETIRE V2 files_touched has a path under docs/plans/ (primary)]
  lane local: 0 change points; last ordinal of an iteration==1 row = 351; retirements dropped because they precede their mint event = 0
    ord    event_id     effective_ts          it   phase     event_class        d  open
    final open count = 0
    zero touches: NONE anywhere on the curve
  lane web: 19 change points; last ordinal of an iteration==1 row = 355; retirements dropped because they precede their mint event = 9
    ord    event_id     effective_ts          it   phase     event_class        d  open
    56     web-0019     2026-08-20T08:52:00Z  1    ORACLE    worker_dispatched  +1  1
    68     web-0020     2026-08-20T08:56:00Z  1    ORACLE    ruling_issued      +4  5
    150    web-0038     2026-08-20T09:38:04Z  1    ORACLE    ruling_issued      +1  6
    231    web-0074     2026-08-20T10:43:00Z  3    ORACLE    ruling_issued      +1  7
    242    web-0077     2026-08-20T10:47:17Z  3    ORACLE    ruling_issued      +2  9
    243    web-0078     2026-08-20T10:47:17Z  3    ORACLE    ruling_issued      +1  10
    265    web-0091     2026-08-20T10:58:00Z  5    ORACLE    worker_dispatched  +1  11
    269    web-0093     2026-08-20T10:58:40Z  None None      pr_merged          -4  7
    284    web-0097     2026-08-20T11:03:57Z  5    ORACLE    ruling_issued      +1  8
    354    web-0117     2026-08-20T11:37:35Z  None None      pr_merged          -1  7
    423    web-0120     2026-08-20T12:40:16Z  2    ORACLE    worker_dispatched  +2  9
    433    web-0123     2026-08-20T12:44:58Z  2    ORACLE    ruling_issued      +2  11
    476    web-0136     2026-08-20T13:00:07Z  None None      pr_merged          -1  10
    502    web-0141     2026-08-20T13:13:00Z  5    ORACLE    worker_dispatched  +1  11
    504    web-0143     2026-08-20T13:13:21Z  None None      pr_merged          -1  10
    526    web-0147     2026-08-20T13:20:59Z  5    ORACLE    ruling_issued      +4  14
    550    web-0154     2026-08-20T13:36:30Z  None None      pr_merged          -1  13
    552    web-0156     2026-08-20T13:37:00Z  7    ORACLE    worker_dispatched  +2  15
    556    web-0159     2026-08-20T13:41:06Z  7    ORACLE    ruling_issued      +2  17
    final open count = 17
    zero touches: NONE anywhere on the curve

[MINT M2 first appearance within ORACLE-phase events (plan-sentence reading) | RETIRE V3 file_class in {documents, mixed} (widest)]
  lane local: 0 change points; last ordinal of an iteration==1 row = 351; retirements dropped because they precede their mint event = 0
    ord    event_id     effective_ts          it   phase     event_class        d  open
    final open count = 0
    zero touches: NONE anywhere on the curve
  lane web: 22 change points; last ordinal of an iteration==1 row = 355; retirements dropped because they precede their mint event = 12
    ord    event_id     effective_ts          it   phase     event_class        d  open
    56     web-0019     2026-08-20T08:52:00Z  1    ORACLE    worker_dispatched  +1  1
    68     web-0020     2026-08-20T08:56:00Z  1    ORACLE    ruling_issued      +4  5
    150    web-0038     2026-08-20T09:38:04Z  1    ORACLE    ruling_issued      +1  6
    199    web-0061     2026-08-20T10:33:09Z  None None      pr_merged          -4  2
    231    web-0074     2026-08-20T10:43:00Z  3    ORACLE    ruling_issued      +1  3
    242    web-0077     2026-08-20T10:47:17Z  3    ORACLE    ruling_issued      +2  5
    243    web-0078     2026-08-20T10:47:17Z  3    ORACLE    ruling_issued      +1  6
    254    web-0082     2026-08-20T10:49:08Z  None None      pr_merged          -1  5
    265    web-0091     2026-08-20T10:58:00Z  5    ORACLE    worker_dispatched  +1  6
    269    web-0093     2026-08-20T10:58:40Z  None None      pr_merged          -1  5
    284    web-0097     2026-08-20T11:03:57Z  5    ORACLE    ruling_issued      +1  6
    287    web-0100     2026-08-20T11:05:54Z  None None      pr_merged          -1  5
    423    web-0120     2026-08-20T12:40:16Z  2    ORACLE    worker_dispatched  +2  7
    433    web-0123     2026-08-20T12:44:58Z  2    ORACLE    ruling_issued      +2  9
    436    web-0126     2026-08-20T12:46:46Z  None None      pr_merged          -1  8
    502    web-0141     2026-08-20T13:13:00Z  5    ORACLE    worker_dispatched  +1  9
    504    web-0143     2026-08-20T13:13:21Z  None None      pr_merged          -1  8
    526    web-0147     2026-08-20T13:20:59Z  5    ORACLE    ruling_issued      +4  12
    528    web-0148     2026-08-20T13:22:59Z  None None      pr_merged          -1  11
    552    web-0156     2026-08-20T13:37:00Z  7    ORACLE    worker_dispatched  +2  13
    556    web-0159     2026-08-20T13:41:06Z  7    ORACLE    ruling_issued      +2  15
    557    web-0160     2026-08-20T13:43:38Z  None None      pr_merged          -1  14
    final open count = 14
    zero touches: NONE anywhere on the curve

--- PROVENANCE ---
provenance: in=1650 out=616 dropped=1034 (repo == 'mobo' (Q13 is mobo-only))
provenance: in=616 out=616 dropped=0 (mobo rows with non-null timestamp_utc (ordering input))
provenance: in=549 out=322 dropped=227 (intermediate first_seen entries scoped to repo mobo)
provenance: in=322 out=156 dropped=166 (mobo first_seen keys whose family tag is in ('OD', 'BL', 'R'))
provenance: in=156 out=5 dropped=151 (OD/BL/R keys whose corpus-wide first-seen event has phase == 'ORACLE')
provenance: in=616 out=187 dropped=429 (mobo rows carrying at least one OD/BL/R id mention)
provenance: in=156 out=25 dropped=131 (M2: OD/BL/R keys appearing on >=1 ORACLE-phase mobo event (first such event = mint event))
provenance: in=616 out=58 dropped=558 (mobo rows with phase == 'ORACLE')
provenance: in=36 out=35 dropped=1 (ORACLE rows in mobo lane-pair local carrying a non-null iteration)
provenance: in=22 out=22 dropped=0 (ORACLE rows in mobo lane-pair web carrying a non-null iteration)
provenance: in=616 out=78 dropped=538 (mobo rows with phase == 'STEWARD')
provenance: in=54 out=53 dropped=1 (STEWARD rows in mobo lane-pair local carrying a non-null iteration)
provenance: in=24 out=24 dropped=0 (STEWARD rows in mobo lane-pair web carrying a non-null iteration)
provenance: in=616 out=82 dropped=534 (mobo rows with event_class == 'pr_merged')
provenance: in=82 out=0 dropped=82 (pr_merged rows matching plan-merge V1 file_class == 'plan' (literal plan wording))
provenance: in=82 out=13 dropped=69 (pr_merged rows matching plan-merge V2 files_touched has a path under docs/plans/ (primary))
provenance: in=82 out=65 dropped=17 (pr_merged rows matching plan-merge V3 file_class in {documents, mixed} (widest))
```

## Provenance lines

```
provenance: in=1650 out=616 dropped=1034 (repo == 'mobo' (Q13 is mobo-only))
provenance: in=616 out=616 dropped=0 (mobo rows with non-null timestamp_utc (ordering input))
provenance: in=549 out=322 dropped=227 (intermediate first_seen entries scoped to repo mobo)
provenance: in=322 out=156 dropped=166 (mobo first_seen keys whose family tag is in ('OD', 'BL', 'R'))
provenance: in=156 out=5 dropped=151 (OD/BL/R keys whose corpus-wide first-seen event has phase == 'ORACLE')
provenance: in=616 out=187 dropped=429 (mobo rows carrying at least one OD/BL/R id mention)
provenance: in=156 out=25 dropped=131 (M2: OD/BL/R keys appearing on >=1 ORACLE-phase mobo event (first such event = mint event))
provenance: in=616 out=58 dropped=558 (mobo rows with phase == 'ORACLE')
provenance: in=36 out=35 dropped=1 (ORACLE rows in mobo lane-pair local carrying a non-null iteration)
provenance: in=22 out=22 dropped=0 (ORACLE rows in mobo lane-pair web carrying a non-null iteration)
provenance: in=616 out=78 dropped=538 (mobo rows with phase == 'STEWARD')
provenance: in=54 out=53 dropped=1 (STEWARD rows in mobo lane-pair local carrying a non-null iteration)
provenance: in=24 out=24 dropped=0 (STEWARD rows in mobo lane-pair web carrying a non-null iteration)
provenance: in=616 out=82 dropped=534 (mobo rows with event_class == 'pr_merged')
provenance: in=82 out=0 dropped=82 (pr_merged rows matching plan-merge V1 file_class == 'plan' (literal plan wording))
provenance: in=82 out=13 dropped=69 (pr_merged rows matching plan-merge V2 files_touched has a path under docs/plans/ (primary))
provenance: in=82 out=65 dropped=17 (pr_merged rows matching plan-merge V3 file_class in {documents, mixed} (widest))
```

## Data-limit notes

- **mobo local ORACLE and STEWARD rows are completely id-blind.** All 36 local-pair ORACLE rows
  (35 `local` recorded tier + 1 `ledger-local`) and all 54 local-pair STEWARD rows carry **zero**
  `ids_referenced` entries of any family. Consequently mint = 0 in the local lane under **both**
  mint readings and under every retire variant, and the local ratio is `0/0 = undefined`, not a
  measured value. This is the preflight's "the recorded tier is nearly id-blind" limit landing
  squarely on this query: the local lane's phase-labelled rows come from the machine driver log,
  which does not quote ids. 85 local-pair OD/BL/R keys do exist in the corpus — they first appear
  on rows whose `phase` is null (ruling/operator/plan-written/check-failed rows), which no
  phase-based mint rule can attribute to an ORACLE iteration.
- **mobo web is reconstructed tier throughout.** All 22 web ORACLE rows and all 24 web STEWARD
  rows are `evidence_tier == reconstructed` (prose-derived, no machine driver log), so every web
  per-iteration attribution below inherits that. Per the plan's data-limits line the lanes are
  never pooled; the web figure stands alone and the local figure is a non-measurement.
- **Iteration nullity (every drop provenanced):** ORACLE local 36 rows → 35 carry a non-null
  `iteration` (1 dropped, the `ledger-local` row); ORACLE web 22 → 22 (0 dropped); STEWARD local
  54 → 53 (1 dropped, `ledger-local`); STEWARD web 24 → 24 (0 dropped). Distinct iterations:
  ORACLE local 7 `[1,3,5,7,13,17,20]`, ORACLE web 5 `[1,2,3,5,7]`, STEWARD local 8
  `[1,3,5,7,8,9,11,15]`, STEWARD web 6 `[1,2,3,4,6,8]`. Iteration numbers are **not** contiguous
  in either lane; the denominator used is the count of *distinct observed* iterations, not max(it).
- **Lane pairing is the harness's, not a choice made here:** scoped keys are
  `mobo:<lane-pair>:<id>` with `local|ledger-local|runner → local` and `web|ledger-web → web`
  (harness module doc). One `ledger-local` row appears in each of the local ORACLE/STEWARD row
  sets for that reason; raw-lane counts are printed alongside.
- **Id-family filter:** of the 322 mobo scoped keys in the intermediate, 156 are OD/BL/R
  (local 85, web 71). Dropped: ESC 75, F 58, V 19, S 11, RN 3. Family tags come from
  `harness.ids_for_detailed` (needed because `R1`..`R28` are undashed and cannot be parsed off
  the key); 0 keys had conflicting family tags across rows.
- **Retiring merges carry no phase or iteration.** All 17 (V2) / 23 (V3) retiring merge events
  for web-minted keys have `phase == None` and `iteration == None`, so retirements cannot be
  attributed to a specific STEWARD iteration; the retire *rate* uses the count of distinct
  STEWARD iterations in the lane as its denominator, as the plan specifies, but no per-iteration
  retire histogram is recoverable.
- **Context number requested by the brief:** OD/BL/R keys whose corpus-wide first appearance is
  **not** on an ORACLE event = **151 of 156** (phase of that first event: null 142, STEWARD 6,
  WAIT 3; lanes: local 85, web 66; event classes: ruling_issued 50, operator_action 38,
  plan_written 22, check_failed 20, uncertainty_opened 9, worker_dispatched 7, finding_logged 5).
