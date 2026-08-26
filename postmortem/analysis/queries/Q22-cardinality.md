# Q22 — `ids_referenced` cardinality histogram over dispatch events, crossed with reconstructed queue depth

**Query id:** Q22. **Hypotheses served:** H027 (sole).

Numbers and provenance only. No ruling is made here on H027's CONFIRMS /
FALSIFIES conditions; that is a different agent's job.

**Harness:** `postmortem/analysis/harness.py`, `HARNESS_VERSION =
1.0.1-frozen-20260826`. All 1650 records read via `harness.load()`; every id
read via `harness.ids_for_detailed()`; every timestamp via `harness.to_utc()`.
Script: `postmortem/analysis/queries/q22.py`; raw output also at
`postmortem/analysis/queries/q22-raw-output.txt`.

**Reuse:** the depth half REUSES `postmortem/analysis/queries/cluster-queue-intermediate.json`
(Q08's cluster intermediate) rather than re-deriving the queue. Nothing was
re-reconstructed.

---

## 0. Definitions this query had to fix, and how

### 0a. What is a dispatch

`event_class == "worker_dispatched"` — **151 records**. Per
`postmortem/reconciled/mapping.md` (lines 51 / 58 / 89) the anvil source
subclasses `worker_dispatch_log` (34), `fix_session_dispatched` (12) and
`dispatch_without_outcome` (1) all map into this one class; all three are
**included**, and the subclass split is reported in section (a4) of the raw
output. All `worker_role`s are included (section (a5)): anvil `oracle` 56,
`steward` 22, `plan` 3, null 12; mobo carries no `worker_role` at all (null on
all 58).

### 0b. What "cardinality" counts

The number of **distinct scoped keys** in the record's `ids_referenced`, read
through `harness.ids_for_detailed()`. Two variants are reported side by side:

- **(a1) OD/BL-only** — family restricted to `{OD, BL}` (the query's primary).
- **(a2) all-family** — no restriction, so the effect of the restriction is
  visible. On dispatch events the two differ only through mobo `ESC` (5
  references), `F` (5) and `R` (12); see the family census (a3).

Distinct-key counting makes no difference here: no dispatch record repeats an
id (raw reference count equals distinct-key count on all 14 id-bearing
dispatches).

### 0c. Queue depth at dispatch time

Depth is Q08's uncertainty counter — the **open filed-and-not-yet-ruled scoped
id set** — read **immediately before** the dispatch record's own effect:

```
open_set = scoped ids filed and not yet closed
filing  = intermediate event's is_filing   (Q08 rule F1) -> add its filed_ids
ruling  = intermediate event's is_ruling   (Q08 rule R2) -> discard every open
                                            key in that event's scoped_ids
depth(dispatch) = len(open_set) just before that dispatch event
```

`is_filing`, `filed_ids`, `is_ruling` and `scoped_ids` are taken verbatim from
the intermediate; the query recomputes nothing about the queue. F1 (primary
filing rule, `bl_opened` non-empty) and R2 (primary ruling rule,
`ruling_kind` non-null **or** `event_class == "ruling_issued"`) are the Q08
primaries — R2 is used because `ruling_kind` is null on all 616 mobo rows.

**Walk order** is the intermediate's own documented order, rebuilt from it: per
*paired* lane (`intermediate["pairing"]` — `ledger-local` + `runner` fold into
`mobo:local`, `ledger-web` into `mobo:web`), merge the raw lanes' events by
file-order index `i`, then re-sort by the carry-forward key (most recent
non-null `ts` at or before the record in file order, then `i`). This reproduces
Q08's `pair_ordered`. Sensitivity section (b6) reruns the walk on pure file
order and on raw unpaired lanes.

---

## 1. Headline numbers

### Half (a) — plain histogram (fully runnable, no reconstruction)

OD/BL-only cardinality over all **151** dispatches, pooled across all four
lanes:

| bucket | count | % of ALL dispatches (n=151) | % of dispatches with >=1 OD/BL id (n=14) |
|---|---|---|---|
| 0 | 137 | 90.7% | — (excluded by construction) |
| 1 | 5 | 3.3% | 35.7% |
| 2 | 2 | 1.3% | 14.3% |
| >=3 | 7 | 4.6% | 50.0% |

**14 of 151 dispatches (9.3%) carry any OD/BL id at all**, and all 14 are in
`mobo:web`. `mobo:local` (40), `anvil:local` (77) and `anvil:web` (16) dispatch
events carry **zero** ids of any family. Highest observed OD/BL cardinality on
a single dispatch: **6** (`web-0064`, `web-0102`, `web-0109`).

All-family cardinality pooled: 0 -> 133 (88.1%), 1 -> 6 (4.0%), 2 -> 3 (2.0%),
>=3 -> 9 (6.0%); 18 of 151 (11.9%) carry >=1 id of any family.

### Half (b) — depth crosstab (inherits the queue reconstruction's limits)

Reconstructed max depth per paired lane: `anvil:local` 1, `anvil:web` 7,
`mobo:local` 2, `mobo:web` 3. A depth value exists for **all 151** dispatches
(0 not computable), and no paired lane is degenerate (every lane's counter
leaves 0 at some point) — but only **22 of 151** dispatches sit at depth > 0
and only **1** at depth >= 3.

Event-level, pooled:

| depth bucket | n dispatches | card 0 | 1 | 2 | >=3 |
|---|---|---|---|---|---|
| depth < 3 | 150 | 136 | 5 | 2 | 7 |
| depth >= 3 | 1 | 1 | 0 | 0 | 0 |
| not computable | 0 | | | | |

The single depth->=3 dispatch is in `mobo:web` and carries **0** OD/BL ids.
Iteration-level (max depth inside each `(paired lane, canonical round,
iteration)` block): 102 blocks, 3 with max depth >= 3; dispatches in blocks
with max depth >= 3: **1** (cardinality 0); dispatches in blocks with max
depth < 3: 38; dispatches with no iteration block at all: 112.

Mean OD/BL cardinality by depth (pooled): depth 0 -> 0.27 (n=129), depth 1 ->
0.42 (n=19), depth 2 -> 0.00 (n=2), depth 3 -> 0.00 (n=1). Restricted to
`mobo:web`, the only lane with id-bearing dispatches: depth 0 -> 2.92 (n=12),
depth 1 -> 1.60 (n=5), depth 3 -> 0.00 (n=1).

Sensitivity (b6): paired+carry-forward, paired+file-order and raw unpaired
timelines all give max lane depth 7, 22 dispatches at depth > 0 and 1 at
depth >= 3 — the ordering choice moves nothing here.

---

## 2. Query code

```python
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
```

---

## 3. Raw output (verbatim)

```
harness 1.0.1-frozen-20260826
records loaded: 1650

======================================================================================================================
HALF (a) — PLAIN CARDINALITY HISTOGRAM OVER DISPATCH EVENTS
======================================================================================================================
Buckets are DISTINCT scoped-key cardinality per dispatch record.
Two denominators are given for every row, as required:
  '% of ALL dispatches'          — denominator = every dispatch in the group
  '% of dispatches with >=1 id'  — denominator = dispatches with cardinality >=1

(a1) OD/BL-ONLY cardinality  [family in {OD, BL}]   (n dispatches = 151)
group                         n |     0     1     2   >=3 | %  of ALL dispatches        | % of dispatches with >=1 id
----------------------------------------------------------------------------------------------------------------------
POOLED (all 4 lanes)        151 |   137     5     2     7 |   90.7    3.3    1.3    4.6 (n=151) |      -   35.7   14.3   50.0 (n= 14)
  repo=mobo                  58 |    44     5     2     7 |   75.9    8.6    3.4   12.1 (n= 58) |      -   35.7   14.3   50.0 (n= 14)
  repo=anvil                 93 |    93     0     0     0 |  100.0    0.0    0.0    0.0 (n= 93) |      -    n/a    n/a    n/a (n=  0)
    lane=mobo:local          40 |    40     0     0     0 |  100.0    0.0    0.0    0.0 (n= 40) |      -    n/a    n/a    n/a (n=  0)
    lane=mobo:web            18 |     4     5     2     7 |   22.2   27.8   11.1   38.9 (n= 18) |      -   35.7   14.3   50.0 (n= 14)
    lane=anvil:local         77 |    77     0     0     0 |  100.0    0.0    0.0    0.0 (n= 77) |      -    n/a    n/a    n/a (n=  0)
    lane=anvil:web           16 |    16     0     0     0 |  100.0    0.0    0.0    0.0 (n= 16) |      -    n/a    n/a    n/a (n=  0)

(a2) ALL-FAMILY cardinality  [no family restriction — shown so the OD/BL restriction is visible]   (n dispatches = 151)
group                         n |     0     1     2   >=3 | %  of ALL dispatches        | % of dispatches with >=1 id
----------------------------------------------------------------------------------------------------------------------
POOLED (all 4 lanes)        151 |   133     6     3     9 |   88.1    4.0    2.0    6.0 (n=151) |      -   33.3   16.7   50.0 (n= 18)
  repo=mobo                  58 |    40     6     3     9 |   69.0   10.3    5.2   15.5 (n= 58) |      -   33.3   16.7   50.0 (n= 18)
  repo=anvil                 93 |    93     0     0     0 |  100.0    0.0    0.0    0.0 (n= 93) |      -    n/a    n/a    n/a (n=  0)
    lane=mobo:local          40 |    40     0     0     0 |  100.0    0.0    0.0    0.0 (n= 40) |      -    n/a    n/a    n/a (n=  0)
    lane=mobo:web            18 |     0     6     3     9 |    0.0   33.3   16.7   50.0 (n= 18) |      -   33.3   16.7   50.0 (n= 18)
    lane=anvil:local         77 |    77     0     0     0 |  100.0    0.0    0.0    0.0 (n= 77) |      -    n/a    n/a    n/a (n=  0)
    lane=anvil:web           16 |    16     0     0     0 |  100.0    0.0    0.0    0.0 (n= 16) |      -    n/a    n/a    n/a (n=  0)

(a3) family census over all ids carried by dispatch events
  mobo:web    family=BL     id-references=9
  mobo:web    family=ESC    id-references=5
  mobo:web    family=F      id-references=5
  mobo:web    family=OD     id-references=34
  mobo:web    family=R      id-references=12

(a4) subclass split of the dispatch set, with OD/BL cardinality buckets
repo   lane   event_subclass                n |     0     1     2   >=3
anvil  local  fix_session_dispatched       12 |    12     0     0     0
anvil  local  worker_dispatch_log          19 |    19     0     0     0
anvil  local  worker_dispatched            46 |    46     0     0     0
anvil  web    dispatch_without_outcome      1 |     1     0     0     0
anvil  web    worker_dispatch_log          15 |    15     0     0     0
mobo   local  worker_dispatched            40 |    40     0     0     0
mobo   web    worker_dispatched            18 |     4     5     2     7

(a5) worker_role split of the dispatch set, with OD/BL cardinality buckets
repo   worker_role     n |     0     1     2   >=3
anvil  None           12 |    12     0     0     0
anvil  oracle         56 |    56     0     0     0
anvil  plan            3 |     3     0     0     0
anvil  steward        22 |    22     0     0     0
mobo   None           58 |    44     5     2     7

(a6) every dispatch carrying >=1 OD/BL id (full list — the set is small)
event_id       repo:lane    iter  round subclass                 odbl  all  bare OD/BL ids
web-0011       mobo:web     None   None worker_dispatched           1    1  BL-14
web-0019       mobo:web        1   None worker_dispatched           1    1  BL-14
web-0037       mobo:web        1   None worker_dispatched           1    1  BL-14
web-0064       mobo:web        2   None worker_dispatched           6    7  OD-10,OD-11,OD-6,OD-7,OD-8,OD-9
web-0080       mobo:web        4   None worker_dispatched           2    3  OD-14,OD-6
web-0091       mobo:web        5   None worker_dispatched           1    1  BL-16
web-0102       mobo:web        6   None worker_dispatched           6    6  OD-10,OD-11,OD-6,OD-7,OD-8,OD-9
web-0109       mobo:web        1   None worker_dispatched           6    6  OD-10,OD-11,OD-6,OD-7,OD-8,OD-9
web-0120       mobo:web        2   None worker_dispatched           4    7  BL-15,BL-16,BL-17,OD-7
web-0128       mobo:web        3   None worker_dispatched           5    5  OD-10,OD-11,OD-7,OD-8,OD-9
web-0134       mobo:web        4   None worker_dispatched           4    4  OD-10,OD-11,OD-8,OD-9
web-0141       mobo:web        5   None worker_dispatched           1    1  BL-18
web-0150       mobo:web        6   None worker_dispatched           3    3  OD-10,OD-11,OD-9
web-0156       mobo:web        7   None worker_dispatched           2    2  BL-19,OD-10
  -> 14 of 151 dispatches carry >=1 OD/BL id

(a7) OD/BL cardinality by (repo, lane, round, iteration) — dispatch events only
repo:lane      round  iter  n_disp |     0     1     2   >=3
anvil:local      2.0  None       2 |     2     0     0     0
anvil:local      2.1  None       4 |     4     0     0     0
anvil:local      2.2  None       7 |     7     0     0     0
anvil:local      3.1  None       3 |     3     0     0     0
anvil:local      3.2  None      39 |    39     0     0     0
anvil:local      3.3  None       1 |     1     0     0     0
anvil:local      3.4  None       3 |     3     0     0     0
anvil:local      3.5  None       2 |     2     0     0     0
anvil:local      3.6  None      16 |    16     0     0     0
anvil:web          3  None       1 |     1     0     0     0
anvil:web        3.1  None       1 |     1     0     0     0
anvil:web        3.4  None       1 |     1     0     0     0
anvil:web        3.6  None      13 |    13     0     0     0
mobo:local      None     1       3 |     3     0     0     0
mobo:local      None    11       1 |     1     0     0     0
mobo:local      None    13       1 |     1     0     0     0
mobo:local      None    15       1 |     1     0     0     0
mobo:local      None    17       1 |     1     0     0     0
mobo:local      None    20       1 |     1     0     0     0
mobo:local      None    22       1 |     1     0     0     0
mobo:local      None    23       1 |     1     0     0     0
mobo:local      None    24       1 |     1     0     0     0
mobo:local      None    25       1 |     1     0     0     0
mobo:local      None     3       3 |     3     0     0     0
mobo:local      None     5       3 |     3     0     0     0
mobo:local      None     7       3 |     3     0     0     0
mobo:local      None     8       1 |     1     0     0     0
mobo:local      None     9       1 |     1     0     0     0
mobo:local      None  None      17 |    17     0     0     0
mobo:web        None     1       4 |     1     2     0     1
mobo:web        None     2       2 |     0     0     0     2
mobo:web        None     3       1 |     0     0     0     1
mobo:web        None     4       2 |     0     0     1     1
mobo:web        None     5       3 |     1     2     0     0
mobo:web        None     6       2 |     0     0     0     2
mobo:web        None     7       1 |     0     0     1     0
mobo:web        None     9       1 |     1     0     0     0
mobo:web        None  None       2 |     1     1     0     0


======================================================================================================================
HALF (b) — CARDINALITY x RECONSTRUCTED QUEUE DEPTH AT DISPATCH TIME
======================================================================================================================
intermediate: cluster-queue-intermediate.json  harness_version=1.0.1-frozen-20260826  record_count=1650
paired timelines rebuilt from the intermediate: anvil:local(n=633), anvil:web(n=401), mobo:local(n=372), mobo:web(n=244)

(b1) queue reconstruction per PAIRED lane (Q08 primary rules F1 filing / R2 ruling, carry-forward ordering)
paired lane    n_events  filings  rulings  opened  closed  max depth  depth>=3 ever
anvil:local         633        1        5       1       0          1             no
anvil:web           401        7       16       7       0          7            YES
mobo:local          372        8        8       9       9          2             no
mobo:web            244        6       20       8       5          3            YES

(b2) depth computability of the 151 dispatch events
  dispatches with a depth value from the walk : 151
  dispatches with NO depth value              : 0
    (of the 151 with a value, 0 sit in a paired lane whose reconstructed depth is IDENTICALLY 0 for the whole lane —
     i.e. the counter never leaves 0 there, so their depth is a structural 0, not an observed one; per-lane detail:)
       anvil:local    dispatches=  77  lane max depth=1  non-degenerate
       anvil:web      dispatches=  16  lane max depth=7  non-degenerate
       mobo:local     dispatches=  40  lane max depth=2  non-degenerate
       mobo:web       dispatches=  18  lane max depth=3  non-degenerate

(b3) EVENT-LEVEL crosstab: OD/BL cardinality x depth at dispatch time

     pooled over all four lanes (paired timelines, F1/R2, carry-forward order)
depth bucket      n_disp |     0     1     2   >=3 | % of dispatches in that depth bucket
--------------------------------------------------------------------------------------------
depth < 3            150 |   136     5     2     7 |   90.7    3.3    1.3    4.7
depth >= 3             1 |     1     0     0     0 |  100.0    0.0    0.0    0.0
NOT computable         0 |

     paired lane anvil:local  (lane max depth = 1)
depth bucket      n_disp |     0     1     2   >=3 | % of dispatches in that depth bucket
--------------------------------------------------------------------------------------------
depth < 3             77 |    77     0     0     0 |  100.0    0.0    0.0    0.0
depth >= 3             0 |     0     0     0     0 |    n/a    n/a    n/a    n/a
NOT computable         0 |

     paired lane anvil:web  (lane max depth = 7)
depth bucket      n_disp |     0     1     2   >=3 | % of dispatches in that depth bucket
--------------------------------------------------------------------------------------------
depth < 3             16 |    16     0     0     0 |  100.0    0.0    0.0    0.0
depth >= 3             0 |     0     0     0     0 |    n/a    n/a    n/a    n/a
NOT computable         0 |

     paired lane mobo:local  (lane max depth = 2)
depth bucket      n_disp |     0     1     2   >=3 | % of dispatches in that depth bucket
--------------------------------------------------------------------------------------------
depth < 3             40 |    40     0     0     0 |  100.0    0.0    0.0    0.0
depth >= 3             0 |     0     0     0     0 |    n/a    n/a    n/a    n/a
NOT computable         0 |

     paired lane mobo:web  (lane max depth = 3)
depth bucket      n_disp |     0     1     2   >=3 | % of dispatches in that depth bucket
--------------------------------------------------------------------------------------------
depth < 3             17 |     3     5     2     7 |   17.6   29.4   11.8   41.2
depth >= 3             1 |     1     0     0     0 |  100.0    0.0    0.0    0.0
NOT computable         0 |

(b4) full depth distribution at dispatch time (not just the <3 / >=3 split)
paired lane     depth  n_dispatches
anvil:local         0            77
anvil:web           0            16
mobo:local          0            24
mobo:local          1            14
mobo:local          2             2
mobo:web            0            12
mobo:web            1             5
mobo:web            3             1

(b4b) mean OD/BL cardinality per depth value (does cardinality rise with depth?)
scope           depth  n_disp  mean odbl card  max odbl card
POOLED              0     129            0.27              6
POOLED              1      19            0.42              4
POOLED              2       2            0.00              0
POOLED              3       1            0.00              0
mobo:web            0      12            2.92              6
mobo:web            1       5            1.60              4
mobo:web            3       1            0.00              0

(b5) ITERATION-LEVEL depth: max reconstructed depth reached inside each
     (paired lane, canonical round, iteration) block, crossed with the OD/BL
     cardinality of the dispatches in that block.
  iteration blocks with a max depth: 102; blocks with max depth >=3: 3; max over all blocks: 7
depth bucket              n_disp |     0     1     2   >=3
block max depth < 3           38 |    25     4     2     7
block max depth >= 3           1 |     1     0     0     0
no iteration block           112 |   (dispatch has null iteration/round or its block never opened)

(b6) SENSITIVITY — does a different timeline change any depth at dispatch?
  paired + carry-forward ts (primary)    max lane depth=7  dispatches at depth>0: 22  at depth>=3: 1
  paired + pure file order               max lane depth=7  dispatches at depth>0: 22  at depth>=3: 1
  raw (unpaired) lane timelines          max lane depth=7  dispatches at depth>0: 22  at depth>=3: 1


======================================================================================================================
PROVENANCE
======================================================================================================================
provenance: in=1650 out=151 dropped=1499 (event_class == 'worker_dispatched' (the dispatch class; per mapping.md the anvil subclasses worker_dispatch_log, fix_session_dispatched and dispatch_without_outcome all map into it and are INCLUDED))
provenance: in=151 out=14 dropped=137 (dispatch events carrying >=1 OD/BL id (the second denominator of half (a)))
provenance: in=151 out=18 dropped=133 (dispatch events carrying >=1 id of ANY family)
provenance: in=1650 out=1650 dropped=0 (events present in the cluster intermediate (all 7 raw lanes; nothing dropped) — the depth walk covers them all)
provenance: in=151 out=151 dropped=0 (dispatch events for which a queue depth is computable from the Q08 intermediate (all lanes are walked, so this is the full set; see (b2) for the degenerate-lane split))
provenance: in=151 out=151 dropped=0 (of those, dispatches in a paired lane whose reconstructed depth is not identically zero (an OBSERVED depth))
```

---

## 4. Provenance

```
provenance: in=1650 out=151 dropped=1499 (event_class == 'worker_dispatched' (the dispatch class; per mapping.md the anvil subclasses worker_dispatch_log, fix_session_dispatched and dispatch_without_outcome all map into it and are INCLUDED))
provenance: in=151 out=14 dropped=137 (dispatch events carrying >=1 OD/BL id (the second denominator of half (a)))
provenance: in=151 out=18 dropped=133 (dispatch events carrying >=1 id of ANY family)
provenance: in=1650 out=1650 dropped=0 (events present in the cluster intermediate (all 7 raw lanes; nothing dropped) — the depth walk covers them all)
provenance: in=151 out=151 dropped=0 (dispatch events for which a queue depth is computable from the Q08 intermediate (all lanes are walked, so this is the full set; see (b2) for the degenerate-lane split))
provenance: in=151 out=151 dropped=0 (of those, dispatches in a paired lane whose reconstructed depth is not identically zero (an OBSERVED depth))
```

---

## 5. Data-limit notes

**Half (a) — the histogram is fully runnable but the id-bearing n is tiny.**
The plan calls half (a) "fully runnable", and it is: no reconstruction, no
tier filter, all 151 dispatch events survive. But the corpus's id coverage
collapses the informative n. `preflight-calibration.md` records that only ~34%
of events carry any id; on the dispatch slice it is worse and it is
**lane-shaped, not random**:

| paired lane | dispatches | carrying >=1 OD/BL id | carrying >=1 id of ANY family |
|---|---|---|---|
| mobo:local | 40 | 0 | 0 |
| mobo:web | 18 | 14 | 18 |
| anvil:local | 77 | 0 | 0 |
| anvil:web | 16 | 0 | 0 |
| **all four** | **151** | **14** | **18** |

So the "% of dispatches with >=1 OD/BL id" denominator is **14 records, all
from one lane (`mobo:web`)**. Three of the four lanes contribute only to the
cardinality-0 bucket. Both denominators are printed on every row of (a1)/(a2)
precisely because they tell opposite stories at these n.

Whether a zero means "this dispatch referenced nothing" or "the extractor did
not record what it referenced" is **not decidable from the corpus**: on anvil
`ids_referenced` is a plain-string list and 788 of 1034 anvil rows carry no ids
at all; on mobo 302 of 616 carry none. This query reports the zeros as
observed and does not impute.

**Half (b) — the depth half inherits Q08's reconstruction and the anvil id
gaps.** Every dispatch does get a depth number (0 not computable), but that is
weaker than it looks:

- The counter can only move where filings and rulings exist. Per paired lane
  the walk sees: `anvil:local` 1 filing / 5 rulings, `anvil:web` 7 / 16,
  `mobo:local` 8 / 8, `mobo:web` 6 / 20 — 22 filings corpus-wide (Q08's F1).
  A depth of 0 at a dispatch therefore also encodes "nothing had been filed
  yet in this lane", not only "the queue was empty".
- Only **22 of 151** dispatches sit at depth > 0, and only **1** at depth >= 3
  (`mobo:web`). The depth->=3 cell of the crosstab has **n = 1**. Every
  per-lane depth->=3 cell outside `mobo:web` has **n = 0**.
- The two cells the hypothesis needs to compare are also disjoint in coverage:
  the 14 id-bearing dispatches are all `mobo:web`, and 13 of them sit at depth
  0 or 1; the single depth->=3 dispatch carries no ids.
- 493 of 1034 anvil records have null `timestamp_utc` (harness module doc), so
  the anvil walk order rests on the intermediate's carry-forward rule rather
  than on clock order. (b6) shows the alternatives do not change any dispatch's
  depth bucket.
- `iteration` is null on **112 of 151** dispatches (all 93 anvil dispatches —
  anvil dispatch rows carry `round` but never `iteration` — plus 17 mobo:local
  and 2 mobo:web), so the iteration-level crosstab (b5) runs on 39 dispatches.

**Surviving n per group, in one place:** dispatch events 151 (mobo:local 40,
mobo:web 18, anvil:local 77, anvil:web 16); dispatches with >=1 OD/BL id 14
(all mobo:web); dispatches with >=1 id of any family 18 (all mobo:web);
dispatches with a computed depth 151; at depth > 0 22; at depth >= 3 1;
dispatches inside an iteration block 39, of which in a block with max depth
>= 3 1.

**Harness gaps:** none. Everything this query needed was expressible through
`harness.load()`, `harness.ids_for_detailed()`, `harness.to_utc()` and
`harness.provenance()`; the harness was not patched.
