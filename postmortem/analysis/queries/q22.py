"""Q22 — ids_referenced cardinality histogram over dispatch events, crossed
with reconstructed queue depth at dispatch time.  Serves H027.

Numbers and provenance only; no ruling.

HALF (a) — plain histogram: computed straight off harness.load(), no
reconstruction, fully runnable.

HALF (b) — depth crosstab: REUSES the Q08 cluster intermediate
(queries/cluster-queue-intermediate.json) rather than re-deriving the queue.
Depth at dispatch time is defined exactly as Q08's uncertainty counter, read
immediately BEFORE the dispatch record's own effect is applied:

    open_set = scoped OD/BL keys filed and not yet closed
    filing  = intermediate event's is_filing (Q08 rule F1) -> add filed_ids
    ruling  = intermediate event's is_ruling (Q08 rule R2) -> discard every
              open key in that event's scoped_ids
    depth(dispatch) = len(open_set) just before the dispatch event

The walk order is the intermediate's own documented order: per PAIRED lane
(intermediate['pairing']), merge the raw lanes' events by file-order index 'i',
then re-sort by the carry-forward key (most recent non-null ts at or before the
record in file order, then 'i') — the same two-step Q08 used to build
pair_ordered.  Sensitivity runs: pure file-order pairing, and raw (unpaired)
lane timelines.

Run from postmortem/analysis/queries/.
"""

import collections
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import harness  # noqa: E402

OUT = []


def P(s=""):
    OUT.append(str(s))
    print(s)


P(f"harness {harness.HARNESS_VERSION}")

rows = harness.load()
for i, r in enumerate(rows):
    r["_i"] = i
P(f"records loaded: {len(rows)}")

# =====================================================================
# HALF (a) — plain cardinality histogram (no reconstruction)
# =====================================================================
DISPATCH_CLASS = "worker_dispatched"
disp = [r for r in rows if r.get("event_class") == DISPATCH_CLASS]
harness.provenance(rows, disp,
                   f"event_class == {DISPATCH_CLASS!r} (the dispatch class; "
                   "per mapping.md the anvil subclasses worker_dispatch_log, "
                   "fix_session_dispatched and dispatch_without_outcome all "
                   "map into it and are INCLUDED)")

ODBL = {"OD", "BL"}


def card(r, families=None):
    """Distinct SCOPED-key cardinality of ids_referenced, optionally family-
    restricted.  Ids are read only via harness.ids_for_detailed()."""
    det = harness.ids_for_detailed(r)
    if families is not None:
        det = [t for t in det if t[2] in families]
    return len(set(t[0] for t in det))


def bucket(n):
    return n if n < 3 else 3


BUCKETS = [0, 1, 2, 3]
BLAB = {0: "0", 1: "1", 2: "2", 3: ">=3"}


def hist_table(recs, families, title):
    """Histogram + both denominators, for a set of dispatch records."""
    P(f"\n{title}   (n dispatches = {len(recs)})")
    groups = collections.OrderedDict()
    groups["POOLED (all 4 lanes)"] = recs
    for repo in ("mobo", "anvil"):
        sub = [r for r in recs if r["repo"] == repo]
        groups[f"  repo={repo}"] = sub
    for repo, lane in (("mobo", "local"), ("mobo", "web"),
                       ("anvil", "local"), ("anvil", "web")):
        sub = [r for r in recs if (r["repo"], r["lane"]) == (repo, lane)]
        groups[f"    lane={repo}:{lane}"] = sub
    P(f"{'group':<26} {'n':>4} | " +
      " ".join(f"{BLAB[b]:>5}" for b in BUCKETS) +
      " | %  of ALL dispatches        | % of dispatches with >=1 id")
    P("-" * 118)
    for name, sub in groups.items():
        c = collections.Counter(bucket(card(r, families)) for r in sub)
        n_all = len(sub)
        n_pos = sum(v for k, v in c.items() if k >= 1)
        cnts = " ".join(f"{c.get(b, 0):>5}" for b in BUCKETS)
        pa = " ".join(f"{(100.0 * c.get(b, 0) / n_all):>6.1f}"
                      if n_all else "   n/a" for b in BUCKETS)
        # bucket 0 is excluded from the ">=1 id" denominator by construction
        pp = " ".join("     -" if b == 0 else
                      (f"{(100.0 * c.get(b, 0) / n_pos):>6.1f}"
                       if n_pos else "   n/a") for b in BUCKETS)
        P(f"{name:<26} {n_all:>4} | {cnts} | {pa} (n={n_all:>3}) | {pp} (n={n_pos:>3})")
    return groups


P("\n" + "=" * 118)
P("HALF (a) — PLAIN CARDINALITY HISTOGRAM OVER DISPATCH EVENTS")
P("=" * 118)
P("Buckets are DISTINCT scoped-key cardinality per dispatch record.")
P("Two denominators are given for every row, as required:")
P("  '% of ALL dispatches'          — denominator = every dispatch in the group")
P("  '% of dispatches with >=1 id'  — denominator = dispatches with cardinality >=1")

hist_table(disp, ODBL, "(a1) OD/BL-ONLY cardinality  [family in {OD, BL}]")
hist_table(disp, None, "(a2) ALL-FAMILY cardinality  [no family restriction — "
                       "shown so the OD/BL restriction is visible]")

# --- family census over dispatch ids -------------------------------------
P("\n(a3) family census over all ids carried by dispatch events")
famc = collections.Counter()
for r in disp:
    for k, b, f, s in harness.ids_for_detailed(r):
        famc[(r["repo"], r["lane"], f)] += 1
if not famc:
    P("  (none)")
for k in sorted(famc, key=lambda x: (x[0], x[1], str(x[2]))):
    P(f"  {k[0]}:{k[1]:<6} family={str(k[2]):<6} id-references={famc[k]}")

# --- subclass split -------------------------------------------------------
P("\n(a4) subclass split of the dispatch set, with OD/BL cardinality buckets")
P(f"{'repo':<6} {'lane':<6} {'event_subclass':<26} {'n':>4} | " +
  " ".join(f"{BLAB[b]:>5}" for b in BUCKETS))
sc = collections.defaultdict(list)
for r in disp:
    sc[(r["repo"], r["lane"], r.get("event_subclass"))].append(r)
for k in sorted(sc):
    c = collections.Counter(bucket(card(r, ODBL)) for r in sc[k])
    P(f"{k[0]:<6} {k[1]:<6} {str(k[2]):<26} {len(sc[k]):>4} | " +
      " ".join(f"{c.get(b, 0):>5}" for b in BUCKETS))

# --- worker_role split ----------------------------------------------------
P("\n(a5) worker_role split of the dispatch set, with OD/BL cardinality buckets")
P(f"{'repo':<6} {'worker_role':<12} {'n':>4} | " +
  " ".join(f"{BLAB[b]:>5}" for b in BUCKETS))
wr = collections.defaultdict(list)
for r in disp:
    wr[(r["repo"], r.get("worker_role"))].append(r)
for k in sorted(wr, key=lambda x: (x[0], str(x[1]))):
    c = collections.Counter(bucket(card(r, ODBL)) for r in wr[k])
    P(f"{k[0]:<6} {str(k[1]):<12} {len(wr[k]):>4} | " +
      " ".join(f"{c.get(b, 0):>5}" for b in BUCKETS))

# --- every dispatch carrying >=1 OD/BL id, listed -------------------------
P("\n(a6) every dispatch carrying >=1 OD/BL id (full list — the set is small)")
P(f"{'event_id':<14} {'repo:lane':<12} {'iter':>4} {'round':>6} "
  f"{'subclass':<24} {'odbl':>4} {'all':>4}  bare OD/BL ids")
n_pos_total = 0
for r in disp:
    det = harness.ids_for_detailed(r)
    odbl = sorted(set(b for k, b, f, s in det if f in ODBL))
    if not odbl:
        continue
    n_pos_total += 1
    P(f"{r['event_id']:<14} {r['repo'] + ':' + r['lane']:<12} "
      f"{str(r.get('iteration')):>4} {str(r.get('round')):>6} "
      f"{str(r.get('event_subclass')):<24} {len(odbl):>4} "
      f"{len(set(t[0] for t in det)):>4}  {','.join(odbl)}")
P(f"  -> {n_pos_total} of {len(disp)} dispatches carry >=1 OD/BL id")
harness.provenance(disp, [r for r in disp if card(r, ODBL) >= 1],
                   "dispatch events carrying >=1 OD/BL id (the second "
                   "denominator of half (a))")
harness.provenance(disp, [r for r in disp if card(r, None) >= 1],
                   "dispatch events carrying >=1 id of ANY family")

# --- cardinality by iteration (the plan's `iteration` read) ---------------
P("\n(a7) OD/BL cardinality by (repo, lane, round, iteration) — dispatch events only")
P(f"{'repo:lane':<12} {'round':>7} {'iter':>5} {'n_disp':>7} | " +
  " ".join(f"{BLAB[b]:>5}" for b in BUCKETS))
it = collections.defaultdict(list)
for r in disp:
    rr = r.get("round")
    it[(r["repo"] + ":" + r["lane"],
        "3.6" if rr == "final" else rr, r.get("iteration"))].append(r)
for k in sorted(it, key=lambda x: (x[0], str(x[1]), str(x[2]))):
    c = collections.Counter(bucket(card(r, ODBL)) for r in it[k])
    P(f"{k[0]:<12} {str(k[1]):>7} {str(k[2]):>5} {len(it[k]):>7} | " +
      " ".join(f"{c.get(b, 0):>5}" for b in BUCKETS))

# =====================================================================
# HALF (b) — depth crosstab, from the Q08 cluster intermediate
# =====================================================================
P("\n\n" + "=" * 118)
P("HALF (b) — CARDINALITY x RECONSTRUCTED QUEUE DEPTH AT DISPATCH TIME")
P("=" * 118)

INTER = Path(__file__).resolve().parent / "cluster-queue-intermediate.json"
inter = json.load(open(INTER, encoding="utf-8"))
P(f"intermediate: {INTER.name}  harness_version={inter['harness_version']}  "
  f"record_count={inter['record_count']}")
if inter["harness_version"] != harness.HARNESS_VERSION:
    raise RuntimeError("intermediate built against a different harness version")
PAIR = inter["pairing"]

# rebuild each PAIRED timeline exactly as Q08 did: merge raw lanes' events by
# file-order 'i', then apply the carry-forward ordering key.
SENTINEL = datetime(1, 1, 1, tzinfo=timezone.utc)


def order_events(evs):
    carry = SENTINEL
    keyed = []
    for e in evs:
        t = harness.to_utc(e.get("ts"))
        if t is not None:
            carry = t
        keyed.append(((carry, e["i"]), e))
    keyed.sort(key=lambda ke: ke[0])
    return [e for _, e in keyed]


paired_raw = collections.defaultdict(list)
for lane_key, lane in inter["lanes"].items():
    for e in lane["events"]:
        e["_raw_lane"] = lane_key
        paired_raw[PAIR[lane_key]].append(e)
pair_ordered = {}
pair_fileorder = {}
for tgt, evs in paired_raw.items():
    evs.sort(key=lambda e: e["i"])
    pair_fileorder[tgt] = list(evs)
    pair_ordered[tgt] = order_events(evs)
raw_ordered = {L: order_events(list(v["events"]))
               for L, v in inter["lanes"].items()}
P("paired timelines rebuilt from the intermediate: " +
  ", ".join(f"{t}(n={len(v)})" for t, v in sorted(pair_ordered.items())))

n_inter_events = sum(len(v["events"]) for v in inter["lanes"].values())
harness.provenance(len(rows), n_inter_events,
                   "events present in the cluster intermediate (all 7 raw "
                   "lanes; nothing dropped) — the depth walk covers them all")


def walk_depth(ordered):
    """Return {event_id: depth_before}, plus the max depth and rule counts.

    depth_before = len(open_set) BEFORE the event's own filing/ruling effect.
    """
    open_set = set()
    depth = {}
    maxd = 0
    stats = collections.Counter()
    for e in ordered:
        depth[e["event_id"]] = len(open_set)
        if e.get("is_filing"):
            stats["filings"] += 1
            for k in e.get("filed_ids") or []:
                if k in open_set:
                    stats["refile"] += 1
                else:
                    open_set.add(k)
                    stats["opened"] += 1
        if e.get("is_ruling"):
            stats["rulings"] += 1
            hit = open_set & set(e.get("scoped_ids") or [])
            for k in hit:
                open_set.discard(k)
                stats["closed"] += 1
        maxd = max(maxd, len(open_set))
    return depth, maxd, stats


P("\n(b1) queue reconstruction per PAIRED lane (Q08 primary rules F1 filing / "
  "R2 ruling, carry-forward ordering)")
P(f"{'paired lane':<14} {'n_events':>8} {'filings':>8} {'rulings':>8} "
  f"{'opened':>7} {'closed':>7} {'max depth':>10} {'depth>=3 ever':>14}")
depth_by_pair = {}
maxd_by_pair = {}
for tgt in sorted(pair_ordered):
    d, mx, st = walk_depth(pair_ordered[tgt])
    depth_by_pair[tgt] = d
    maxd_by_pair[tgt] = mx
    P(f"{tgt:<14} {len(pair_ordered[tgt]):>8} {st['filings']:>8} "
      f"{st['rulings']:>8} {st['opened']:>7} {st['closed']:>7} {mx:>10} "
      f"{('YES' if mx >= 3 else 'no'):>14}")

DEPTH = {}
for tgt, d in depth_by_pair.items():
    DEPTH.update(d)

# which dispatches get a depth, and is that depth OBSERVED or degenerate?
P("\n(b2) depth computability of the 151 dispatch events")
comp, noncomp, degenerate = [], [], []
for r in disp:
    tgt = PAIR[f"{r['repo']}:{r['lane']}"]
    if r["event_id"] not in DEPTH:
        noncomp.append(r)
    elif maxd_by_pair[tgt] == 0:
        degenerate.append(r)
        comp.append(r)
    else:
        comp.append(r)
P(f"  dispatches with a depth value from the walk : {len(comp)}")
P(f"  dispatches with NO depth value              : {len(noncomp)}")
P(f"    (of the {len(comp)} with a value, {len(degenerate)} sit in a paired lane "
  f"whose reconstructed depth is IDENTICALLY 0 for the whole lane —")
P("     i.e. the counter never leaves 0 there, so their depth is a structural "
  "0, not an observed one; per-lane detail:)")
for tgt in sorted(maxd_by_pair):
    n = sum(1 for r in disp if PAIR[f"{r['repo']}:{r['lane']}"] == tgt)
    P(f"       {tgt:<14} dispatches={n:>4}  lane max depth={maxd_by_pair[tgt]}  "
      f"{'DEGENERATE (all depths 0)' if maxd_by_pair[tgt] == 0 else 'non-degenerate'}")
harness.provenance(disp, comp,
                   "dispatch events for which a queue depth is computable from "
                   "the Q08 intermediate (all lanes are walked, so this is the "
                   "full set; see (b2) for the degenerate-lane split)")
harness.provenance(comp, [r for r in comp if r not in degenerate],
                   "of those, dispatches in a paired lane whose reconstructed "
                   "depth is not identically zero (an OBSERVED depth)")


def crosstab(recs, depthmap, families, title, split=3):
    P(f"\n{title}")
    P(f"{'depth bucket':<16} {'n_disp':>7} | " +
      " ".join(f"{BLAB[b]:>5}" for b in BUCKETS) +
      " | % of dispatches in that depth bucket")
    P("-" * 92)
    for lab, pred in ((f"depth < {split}", lambda d: d < split),
                      (f"depth >= {split}", lambda d: d >= split)):
        sub = [r for r in recs if r["event_id"] in depthmap
               and pred(depthmap[r["event_id"]])]
        c = collections.Counter(bucket(card(r, families)) for r in sub)
        n = len(sub)
        pct = " ".join(f"{(100.0 * c.get(b, 0) / n):>6.1f}" if n else "   n/a"
                       for b in BUCKETS)
        P(f"{lab:<16} {n:>7} | " +
          " ".join(f"{c.get(b, 0):>5}" for b in BUCKETS) + f" | {pct}")
    miss = [r for r in recs if r["event_id"] not in depthmap]
    P(f"{'NOT computable':<16} {len(miss):>7} |")


P("\n(b3) EVENT-LEVEL crosstab: OD/BL cardinality x depth at dispatch time")
crosstab(disp, DEPTH, ODBL,
         "     pooled over all four lanes (paired timelines, F1/R2, "
         "carry-forward order)")
for tgt in sorted(pair_ordered):
    sub = [r for r in disp if PAIR[f"{r['repo']}:{r['lane']}"] == tgt]
    if sub:
        crosstab(sub, DEPTH, ODBL, f"     paired lane {tgt}"
                 f"  (lane max depth = {maxd_by_pair[tgt]})")

P("\n(b4) full depth distribution at dispatch time (not just the <3 / >=3 split)")
dd = collections.Counter()
for r in disp:
    if r["event_id"] in DEPTH:
        dd[(PAIR[f"{r['repo']}:{r['lane']}"], DEPTH[r["event_id"]])] += 1
P(f"{'paired lane':<14} {'depth':>6} {'n_dispatches':>13}")
for k in sorted(dd):
    P(f"{k[0]:<14} {k[1]:>6} {dd[k]:>13}")

P("\n(b4b) mean OD/BL cardinality per depth value (does cardinality rise with depth?)")
P(f"{'scope':<14} {'depth':>6} {'n_disp':>7} {'mean odbl card':>15} {'max odbl card':>14}")
for scope, sel in (("POOLED", lambda r: True),
                   ("mobo:web", lambda r: PAIR[f"{r['repo']}:{r['lane']}"] == "mobo:web")):
    byd = collections.defaultdict(list)
    for r in disp:
        if sel(r) and r["event_id"] in DEPTH:
            byd[DEPTH[r["event_id"]]].append(card(r, ODBL))
    for d in sorted(byd):
        v = byd[d]
        P(f"{scope:<14} {d:>6} {len(v):>7} {sum(v) / len(v):>15.2f} {max(v):>14}")

# --- iteration-level depth (H027 phrases it per ITERATION) ----------------
P("\n(b5) ITERATION-LEVEL depth: max reconstructed depth reached inside each")
P("     (paired lane, canonical round, iteration) block, crossed with the OD/BL")
P("     cardinality of the dispatches in that block.")
it_depth = {}
for tgt in sorted(pair_ordered):
    open_set = set()
    cur = None
    for e in pair_ordered[tgt]:
        if e.get("iteration") is not None:
            k = (tgt, e.get("round_canon"), e["iteration"])
            if k != cur:
                cur = k
                it_depth.setdefault(cur, 0)
        if cur is not None:
            it_depth[cur] = max(it_depth[cur], len(open_set))
        if e.get("is_filing"):
            for kk in e.get("filed_ids") or []:
                open_set.add(kk)
        if e.get("is_ruling"):
            for kk in open_set & set(e.get("scoped_ids") or []):
                open_set.discard(kk)
        if cur is not None:
            it_depth[cur] = max(it_depth[cur], len(open_set))
P(f"  iteration blocks with a max depth: {len(it_depth)}; "
  f"blocks with max depth >=3: {sum(1 for v in it_depth.values() if v >= 3)}; "
  f"max over all blocks: {max(it_depth.values()) if it_depth else 'n/a'}")


def block_of(r):
    rr = r.get("round")
    return (PAIR[f"{r['repo']}:{r['lane']}"],
            "3.6" if rr == "final" else rr, r.get("iteration"))


P(f"{'depth bucket':<24} {'n_disp':>7} | " + " ".join(f"{BLAB[b]:>5}" for b in BUCKETS))
for lab, pred in (("block max depth < 3", lambda d: d < 3),
                  ("block max depth >= 3", lambda d: d >= 3)):
    sub = [r for r in disp if block_of(r) in it_depth and pred(it_depth[block_of(r)])]
    c = collections.Counter(bucket(card(r, ODBL)) for r in sub)
    P(f"{lab:<24} {len(sub):>7} | " + " ".join(f"{c.get(b, 0):>5}" for b in BUCKETS))
nb = [r for r in disp if block_of(r) not in it_depth]
P(f"{'no iteration block':<24} {len(nb):>7} |   (dispatch has null iteration/round "
  "or its block never opened)")

# --- sensitivity ----------------------------------------------------------
P("\n(b6) SENSITIVITY — does a different timeline change any depth at dispatch?")
variants = {"paired + carry-forward ts (primary)": pair_ordered,
            "paired + pure file order": pair_fileorder}
for name, tl in variants.items():
    D = {}
    mx_all = 0
    for tgt in sorted(tl):
        d, mx, _ = walk_depth(tl[tgt])
        D.update(d)
        mx_all = max(mx_all, mx)
    n_ge3 = sum(1 for r in disp if D.get(r["event_id"], 0) >= 3)
    n_nz = sum(1 for r in disp if D.get(r["event_id"], 0) > 0)
    P(f"  {name:<38} max lane depth={mx_all}  dispatches at depth>0: {n_nz}  "
      f"at depth>=3: {n_ge3}")
D = {}
mx_all = 0
for L in sorted(raw_ordered):
    d, mx, _ = walk_depth(raw_ordered[L])
    D.update(d)
    mx_all = max(mx_all, mx)
n_ge3 = sum(1 for r in disp if D.get(r["event_id"], 0) >= 3)
n_nz = sum(1 for r in disp if D.get(r["event_id"], 0) > 0)
P(f"  {'raw (unpaired) lane timelines':<38} max lane depth={mx_all}  "
  f"dispatches at depth>0: {n_nz}  at depth>=3: {n_ge3}")

P("\n\n" + "=" * 118)
P("PROVENANCE")
P("=" * 118)
P(harness.dump_provenance())

Path("q22-raw-output.txt").write_text("\n".join(OUT) + "\n", encoding="utf-8")
