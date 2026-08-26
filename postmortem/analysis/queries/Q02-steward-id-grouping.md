# Q02 — mobo-local STEWARD events grouped by `ids_referenced`

**Query id:** Q02
**Hypotheses served:** H001, H017
**Harness:** `harness.py` `HARNESS_VERSION = 1.0.1-frozen-20260826`
**Repo/branch:** `grimsverk-anvil` @ `postmortem_anvil`
**Lane:** mobo (`find_best_mobo`) lane `local` only.

Numbers and provenance only. No rulings.

---

## 0. Headline numbers

**The query as literally specified returns an EMPTY grouping.** Every candidate
mobo-local STEWARD population has **0 records carrying any `ids_referenced`
entry**, so `harness.ids_for()` yields no ids at all — no modal id, no shares,
no gap ranking. See §3.

| population | n | records with >=1 id | gap_seconds null | sum(gap_seconds) | pr_number null |
| --- | ---: | ---: | ---: | ---: | ---: |
| P1 `phase=="STEWARD"` | 53 | **0** | 9 | 52 | 53 (100.0%) |
| P2 `event_class=="worker_dispatched"` | 40 | **0** | 17 | 0 | 40 (100.0%) |
| P3 P1 AND P2 | 11 | **0** | 0 | 0 | 11 (100.0%) |
| P4 `worker_dispatched` AND `actor_role=="steward"` (**primary**) | 20 | **0** | 9 | 0 | 20 (100.0%) |
| P5 `phase=="STEWARD"` AND `actor_role=="steward"` | 34 | **0** | 9 | 0 | 34 (100.0%) |
| P6 P1 OR P4 | 62 | **0** | 18 | 52 | 62 (100.0%) |

`worker_role` is **null on all 287 mobo/local records** — it cannot select the
steward. `actor_role` is the only role field populated on this lane and is used
as the surrogate (stated, not silent).

Because `ids_for()` is empty, a **DERIVED** id attribution was computed
downstream of `harness.load()` (contract §Harness, harness-gap clause) from the
spawn-worker id in `notes` (`steward-od-<n>` -> `OD-<n>`). Those derived numbers:

### (a) Ranked by dispatch/record count

**P4 primary dispatch population (n=20), explicit token only (n=11 attributed):**

| bare id | scoped key | n | share | pr_number-null fraction |
| --- | --- | ---: | ---: | ---: |
| OD-6 | `mobo:local:OD-6` | 4 | **36.4%** | 1.000 |
| OD-7 | `mobo:local:OD-7` | 1 | 9.1% | 1.000 |
| OD-8 | `mobo:local:OD-8` | 1 | 9.1% | 1.000 |
| OD-9 | `mobo:local:OD-9` | 1 | 9.1% | 1.000 |
| OD-10 | `mobo:local:OD-10` | 1 | 9.1% | 1.000 |
| OD-11 | `mobo:local:OD-11` | 1 | 9.1% | 1.000 |
| OD-13 | `mobo:local:OD-13` | 1 | 9.1% | 1.000 |
| OD-5 | `mobo:local:OD-5` | 1 | 9.1% | 1.000 |

modal id **OD-6, 36.4%**, pr-null fraction **1.000**; ids holding >10% each: **1**.
Episode-filled variant of the same population (n=20): OD-6 **30.0%**, all seven
others 10.0% exactly; ids holding **>**10%: **1**.

**P1 wall-clock population `phase=="STEWARD"` (n=53), episode-filled:**

| bare id | scoped key | n | share | pr-null frac | gap_s | gap share | gap null |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| OD-6 | `mobo:local:OD-6` | 17 | **32.1%** | 1.000 | 21 | 40.4% | 2 |
| OD-8 | `mobo:local:OD-8` | 6 | 11.3% | 1.000 | 7 | 13.5% | 1 |
| OD-9 | `mobo:local:OD-9` | 6 | 11.3% | 1.000 | 6 | 11.5% | 1 |
| OD-10 | `mobo:local:OD-10` | 6 | 11.3% | 1.000 | 8 | 15.4% | 1 |
| OD-5 | `mobo:local:OD-5` | 6 | 11.3% | 1.000 | 8 | 15.4% | 1 |
| OD-7 | `mobo:local:OD-7` | 4 | 7.5% | 1.000 | 1 | 1.9% | 1 |
| OD-11 | `mobo:local:OD-11` | 4 | 7.5% | 1.000 | 0 | 0.0% | 1 |
| OD-13 | `mobo:local:OD-13` | 4 | 7.5% | 1.000 | 1 | 1.9% | 1 |

modal id **OD-6, 32.1%**; top-5 count shares 32.1 / 11.3 / 11.3 / 11.3 / 11.3 %;
ids holding >10% each: **5** (OD-6, OD-8, OD-9, OD-10, OD-5).
Explicit-token-only variant (n=28 attributed): OD-6 **35.7%**, then 10.7% x4,
7.1% x3; ids >10%: **5**.
**pr_number is null on 100% of records in every id group of every variant.**

### (b) Ranked by summed `gap_seconds`

Only P1 has any non-zero `gap_seconds`: **total 52 s** across 53 records
(9 null). Every `worker_dispatched` record on this lane carries
`gap_seconds == 0`, so the dispatch-only populations (P2/P3/P4/P5) sum to
**0 s** and admit no wall-clock ranking at all.

P1 episode-filled, by summed gap_seconds (denominator 52 s):

| bare id | gap_s | share | n |
| --- | ---: | ---: | ---: |
| OD-6 | 21 | **40.4%** | 17 |
| OD-10 | 8 | 15.4% | 6 |
| OD-5 | 8 | 15.4% | 6 |
| OD-8 | 7 | 13.5% | 6 |
| OD-9 | 6 | 11.5% | 6 |
| OD-7 | 1 | 1.9% | 4 |
| OD-13 | 1 | 1.9% | 4 |
| OD-11 | 0 | 0.0% | 4 |

- top gap id **OD-6 = 40.4%**; runner-up **OD-10 = 15.4%**.
- **OD-5/R1001 union gap share = 15.4%** (8 s of 52 s).
  **`R1001` appears in 0 mobo/local records' `notes` and in 0
  `ids_referenced` entries of any STEWARD population** — the union collapses to
  OD-5 alone.
- ids holding >10% of gap: **5**.

### (c) Supplementary — dispatch->episode-end timestamp spans (NOT `gap_seconds`)

`gap_seconds` on this lane is the gap between consecutive driver-log *lines*
(0-7 s), not an episode duration, so the §0(b) denominator of 52 s is not the
steward's wall clock in any physical sense. Reported alongside, clearly
separate, as a second measure: the `timestamp_utc` span from each steward
dispatch to the last STEWARD-phase record before the next dispatch, 11 episodes,
**total 13 770 s**:

| bare id | span | share |
| --- | ---: | ---: |
| OD-6 | 6 247 s | **45.4%** |
| OD-7 | 2 268 s | 16.5% |
| OD-13 | 1 604 s | 11.6% |
| OD-10 | 1 115 s | 8.1% |
| OD-9 | 834 s | 6.1% |
| OD-8 | 802 s | 5.8% |
| OD-11 | 702 s | 5.1% |
| OD-5 | 198 s | 1.4% |

top span id **OD-6 = 45.4%**, runner-up **OD-7 = 16.5%**,
**OD-5/R1001 union = 1.4%**.

### (d) Null-`gap_seconds` counts in the selected populations (provenance)

P1: 9 of 53 null. P2: 17 of 40. P3: 0 of 11. P4: 9 of 20. P5: 9 of 34.
P6: 18 of 62. Those records drop out of the wall-clock half only.

### (e) Population selected, and the alternatives

**Selected primary dispatch population:** P4 —
`repo=="mobo" AND lane=="local" AND event_class=="worker_dispatched" AND
actor_role=="steward"` (n=20). **Selected wall-clock population:** P1 —
`phase=="STEWARD"` (n=53). The phase-based vs event_class-based alternatives and
their counts are all in the table in §0 and in the raw output §4; none is hidden.

---

## 1. Query code (reproducible as-is)

```python
#!/usr/bin/env python3
"""Q02 — mobo-local STEWARD events grouped by ids_referenced (H001, H017).

Numbers + provenance only. No verdicts.
Run from postmortem/analysis/ (imports the frozen harness).
"""
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, "/home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/analysis")
import harness

print("HARNESS_VERSION =", harness.HARNESS_VERSION)

rows = harness.load()
print("loaded records:", len(rows))

# ---------------------------------------------------------------- lane filter
mobo = [r for r in rows if r.get("repo") == "mobo"]
harness.provenance(rows, mobo, "repo == 'mobo' (find_best_mobo)")
mlocal = [r for r in mobo if r.get("lane") == "local"]
harness.provenance(mobo, mlocal, "lane == 'local' (mobo local = the recorded tier / gap_seconds lane)")

# ------------------------------------------------- field-availability preflight
print("\n=== A. FIELD AVAILABILITY ON mobo/local (n=%d) ===" % len(mlocal))
print("worker_role non-null:", sum(1 for r in mlocal if r.get("worker_role") is not None))
print("phase counts:", dict(Counter(r.get("phase") for r in mlocal).most_common()))
print("event_class counts:", dict(Counter(r.get("event_class") for r in mlocal).most_common()))
print("actor_role counts:", dict(Counter(r.get("actor_role") for r in mlocal).most_common()))
print("phase x event_class x actor_role (steward-relevant):")
for k, v in sorted(Counter(
        (r.get("phase"), r.get("event_class"), r.get("actor_role")) for r in mlocal).items(),
        key=lambda kv: -kv[1]):
    print("   ", k, v)

# ------------------------------------------- B. candidate STEWARD populations
POPS = {}
POPS["P1_phase_STEWARD"] = [r for r in mlocal if r.get("phase") == "STEWARD"]
POPS["P2_event_class_worker_dispatched"] = [
    r for r in mlocal if r.get("event_class") == "worker_dispatched"]
POPS["P3_phase_STEWARD_AND_dispatched"] = [
    r for r in mlocal
    if r.get("phase") == "STEWARD" and r.get("event_class") == "worker_dispatched"]
POPS["P4_dispatched_AND_actor_steward"] = [
    r for r in mlocal
    if r.get("event_class") == "worker_dispatched" and r.get("actor_role") == "steward"]
POPS["P5_phase_STEWARD_AND_actor_steward"] = [
    r for r in mlocal if r.get("phase") == "STEWARD" and r.get("actor_role") == "steward"]
POPS["P6_phase_STEWARD_OR_dispatched_actor_steward"] = [
    r for r in mlocal
    if r.get("phase") == "STEWARD"
    or (r.get("event_class") == "worker_dispatched" and r.get("actor_role") == "steward")]

for name, pop in POPS.items():
    harness.provenance(mlocal, pop, f"selection {name}")

print("\n=== B. ALTERNATIVE STEWARD SELECTIONS (nothing hidden) ===")
for name, pop in POPS.items():
    ids_n = sum(1 for r in pop if harness.ids_for(r))
    gap_null = sum(1 for r in pop if r.get("gap_seconds") is None)
    gap_sum = sum(r["gap_seconds"] for r in pop if r.get("gap_seconds") is not None)
    pr_null = sum(1 for r in pop if r.get("pr_number") is None)
    print(f"{name:44s} n={len(pop):3d}  with>=1 id={ids_n:3d}  "
          f"gap_null={gap_null:3d}  sum(gap_seconds)={gap_sum:6d}  "
          f"pr_number null={pr_null:3d} ({100.0*pr_null/len(pop):.1f}%)")

# PRIMARY population, declared: dispatch events attributable to the steward.
PRIMARY = "P4_dispatched_AND_actor_steward"
SECONDARY = "P1_phase_STEWARD"   # the "STEWARD wall clock" population
print(f"\nPRIMARY dispatch population declared: {PRIMARY} (n={len(POPS[PRIMARY])})")
print(f"WALL-CLOCK population declared:       {SECONDARY} (n={len(POPS[SECONDARY])})")

# ------------------------------------- C. the query as literally specified:
#     GROUP BY ids_referenced, via harness.ids_for()
print("\n=== C. GROUP BY harness.ids_for() — THE QUERY AS SPECIFIED ===")


def group_by_ids(pop, label):
    cnt = Counter()
    gap = Counter()
    prnull = Counter()
    recs_with_ids = 0
    for r in pop:
        keys = harness.ids_for(r)
        if not keys:
            continue
        recs_with_ids += 1
        g = r.get("gap_seconds")
        for k in set(keys):            # de-dup within a record
            cnt[k] += 1
            if g is not None:
                gap[k] += g
            if r.get("pr_number") is None:
                prnull[k] += 1
    print(f"\n-- {label}: n={len(pop)}, records carrying >=1 id = {recs_with_ids}, "
          f"distinct ids = {len(cnt)}")
    if not cnt:
        print("   EMPTY GROUPING: no record in this population carries any "
              "ids_referenced entry. No modal id, no shares, no gap ranking.")
        return
    tot = sum(cnt.values())
    for k, c in cnt.most_common(20):
        print(f"   {k:34s} count={c:3d} ({100.0*c/tot:.1f}%)  "
              f"gap={gap[k]:6d}  pr_null_frac={prnull[k]/c:.3f}")


for name in (PRIMARY, SECONDARY, "P2_event_class_worker_dispatched",
             "P3_phase_STEWARD_AND_dispatched", "P5_phase_STEWARD_AND_actor_steward",
             "P6_phase_STEWARD_OR_dispatched_actor_steward"):
    group_by_ids(POPS[name], name)

# whole-lane control: where DO the ids live on mobo/local?
print("\n-- control: mobo/local records carrying >=1 id, by (phase, event_class)")
withids = [r for r in mlocal if harness.ids_for(r)]
harness.provenance(mlocal, withids, "mobo/local records with >=1 ids_referenced entry (control)")
for k, v in sorted(Counter((r.get("phase"), r.get("event_class")) for r in withids).items(),
                   key=lambda kv: -kv[1]):
    print("   ", k, v)

# ------------------------------------- D. DERIVED id attribution from notes
# harness gap: ids_referenced is empty on every STEWARD/dispatch record on this
# lane, so ids_for() cannot express the grouping. Computed downstream of
# harness.load() per the contract's harness-gap clause. The id is carried in the
# notes text as the spawn-worker worker id "steward-od-<n>" -> "OD-<n>".
TOKEN = re.compile(r"steward-od-(\d+)", re.IGNORECASE)
R1001 = re.compile(r"\bR1001\b", re.IGNORECASE)


def token_of(rec):
    m = TOKEN.search(rec.get("notes") or "")
    return f"OD-{int(m.group(1))}" if m else None


print("\n=== D. DERIVED id attribution (harness gap; from notes text) ===")
print("R1001 literal occurrences in mobo/local notes:",
      sum(1 for r in mlocal if R1001.search(r.get("notes") or "")))
print("R1001 literal occurrences in P1 notes:",
      sum(1 for r in POPS["P1_phase_STEWARD"] if R1001.search(r.get("notes") or "")))


def derived_ids(pop, label):
    """explicit token per record + EPISODE fill.

    Episode fill rule (stated judgment, not silent): every record is assigned
    to the LAST token-bearing worker_dispatched record at or before its
    timestamp, with an exact-timestamp tie resolving to the LATER anchor.
    The tie rule is what routes the "loop iteration marker" — which the driver
    log stamps in the SAME second as the dispatch it precedes — forward into
    the episode it opens, while "budget gauge reading" and the spawn-worker /
    WORKER_RESULT lines, which are strictly later, stay with the episode they
    close. Records before the first anchor take the first anchor's id.
    """
    order = sorted(pop, key=lambda r: r["event_id"])
    toks = [token_of(r) for r in order]
    explicit = sum(1 for t in toks if t)
    anchors = [(harness.ts(r), t, r["event_id"])
               for r, t in zip(order, toks)
               if t and r.get("event_class") == "worker_dispatched"]
    anchors.sort(key=lambda a: (a[0], a[2]))
    filled = []
    for r in order:
        t = harness.ts(r)
        pick = None
        for ats, aid, _ in anchors:
            if ats <= t:            # ties keep overwriting -> LATER anchor wins
                pick = aid
        if pick is None and anchors:
            pick = anchors[0][1]
        filled.append(pick)
    print(f"\n-- {label}: n={len(order)}  explicit token={explicit}  "
          f"episode-filled={len(order)-explicit}  anchors={len(anchors)}")
    return order, toks, filled


def rank(order, ids, label, denom_pop):
    cnt = Counter()
    gapsum = Counter()
    gapnull = Counter()
    prnull = Counter()
    for r, k in zip(order, ids):
        if k is None:
            continue
        cnt[k] += 1
        g = r.get("gap_seconds")
        if g is None:
            gapnull[k] += 1
        else:
            gapsum[k] += g
        if r.get("pr_number") is None:
            prnull[k] += 1
    tot_c = sum(cnt.values())
    tot_g = sum(gapsum.values())
    print(f"\n   [{label}] total records attributed={tot_c}  "
          f"total gap_seconds={tot_g}  distinct ids={len(cnt)}")
    print("   (a) RANK BY DISPATCH/RECORD COUNT")
    print(f"   {'bare id':10s} {'scoped key':22s} {'n':>4s} {'share':>8s} "
          f"{'pr_null_frac':>13s} {'gap_s':>7s} {'gap_share':>10s} {'gap_null':>9s}")
    for k, c in cnt.most_common():
        print(f"   {k:10s} {'mobo:local:'+k:22s} {c:4d} "
              f"{100.0*c/tot_c:7.1f}% {prnull[k]/c:13.3f} {gapsum[k]:7d} "
              f"{(100.0*gapsum[k]/tot_g if tot_g else 0):9.1f}% {gapnull[k]:9d}")
    print("   (b) RANK BY SUMMED gap_seconds")
    for k, g in gapsum.most_common():
        print(f"   {k:10s} gap={g:6d} ({(100.0*g/tot_g if tot_g else 0):.1f}%)  n={cnt[k]}")
    # headline scalars
    if tot_c:
        modal, modal_c = cnt.most_common(1)[0]
        print(f"   modal id = {modal}  share = {100.0*modal_c/tot_c:.1f}%  "
              f"pr_null_frac = {prnull[modal]/modal_c:.3f}")
        print("   top-5 count shares: " + ", ".join(
            f"{k}={100.0*c/tot_c:.1f}%" for k, c in cnt.most_common(5)))
        print(f"   ids holding >10% of count: "
              f"{sum(1 for c in cnt.values() if c/tot_c > 0.10)} "
              f"({[k for k, c in cnt.most_common() if c/tot_c > 0.10]})")
    if tot_g:
        gr = gapsum.most_common()
        print(f"   top gap id = {gr[0][0]} share = {100.0*gr[0][1]/tot_g:.1f}%")
        if len(gr) > 1:
            print(f"   runner-up gap id = {gr[1][0]} share = {100.0*gr[1][1]/tot_g:.1f}%")
        od5r1001 = gapsum.get("OD-5", 0)   # R1001 never appears; union == OD-5
        print(f"   OD-5/R1001 union gap share = {100.0*od5r1001/tot_g:.1f}% "
              f"(gap={od5r1001}); R1001 contributes 0 records")
        print(f"   ids holding >10% of gap: "
              f"{sum(1 for g in gapsum.values() if g/tot_g > 0.10)}")
    return cnt, gapsum


for name in (PRIMARY, SECONDARY):
    order, toks, filled = derived_ids(POPS[name], name)
    print("   record-level attribution:")
    for r, t, f in zip(order, toks, filled):
        print(f"     {r['event_id']} ph={str(r.get('phase')):8s} "
              f"cls={r['event_class']:18s} ar={str(r.get('actor_role')):8s} "
              f"gap={str(r.get('gap_seconds')):5s} pr={str(r.get('pr_number')):5s} "
              f"explicit={str(t):6s} filled={f}")
    rank(order, toks, name + " / EXPLICIT-TOKEN-ONLY", POPS[name])
    rank(order, filled, name + " / EPISODE-FILLED", POPS[name])

# -------------------- E. supplementary: timestamp-span steward episode wall clock
# gap_seconds on this lane is an inter-line gap, not an episode duration; the
# dispatch->result span is reported alongside it as a SEPARATE measure.
print("\n=== E. SUPPLEMENTARY — dispatch->worker_result timestamp spans (NOT gap_seconds) ===")
p1 = sorted(POPS["P1_phase_STEWARD"], key=lambda r: r["event_id"])
episodes = []
cur = None
for r in p1:
    if r.get("event_class") == "worker_dispatched":
        cur = {"id": token_of(r), "disp": r, "end": r}
        episodes.append(cur)
    elif cur is not None:
        cur["end"] = r
spans = Counter()
for e in episodes:
    a, b = harness.ts(e["disp"]), harness.ts(e["end"])
    s = int((b - a).total_seconds()) if a and b else None
    print(f"   {e['disp']['event_id']} -> {e['end']['event_id']}  id={e['id']}  span={s}s")
    if s is not None and e["id"]:
        spans[e["id"]] += s
tot_s = sum(spans.values())
print(f"   total span = {tot_s}s over {len(episodes)} episodes")
for k, v in spans.most_common():
    print(f"   {k:8s} span={v:6d}s ({100.0*v/tot_s:.1f}%)")

print("\n=== PROVENANCE ===")
print(harness.dump_provenance())
```

---

## 2. Raw output (verbatim)

```
HARNESS_VERSION = 1.0.1-frozen-20260826
loaded records: 1650

=== A. FIELD AVAILABILITY ON mobo/local (n=287) ===
worker_role non-null: 0
phase counts: {'WAIT': 101, None: 98, 'STEWARD': 53, 'ORACLE': 35}
event_class counts: {'other': 148, 'pr_merged': 44, 'worker_dispatched': 40, 'worker_result': 22, 'ruling_issued': 8, 'plan_written': 7, 'operator_action': 5, 'check_failed': 5, 'template_update': 4, 'uncertainty_opened': 4}
actor_role counts: {'driver': 113, 'steward': 70, 'oracle': 51, 'bot': 44, 'owner': 7, 'unknown': 2}
phase x event_class x actor_role (steward-relevant):
    ('WAIT', 'other', 'driver') 53
    (None, 'pr_merged', 'bot') 27
    ('STEWARD', 'other', 'driver') 19
    ('WAIT', 'pr_merged', 'bot') 17
    ('ORACLE', 'other', 'driver') 14
    ('STEWARD', 'other', 'steward') 13
    (None, 'other', 'driver') 11
    ('STEWARD', 'worker_dispatched', 'steward') 11
    ('STEWARD', 'worker_result', 'steward') 10
    (None, 'worker_dispatched', 'steward') 9
    (None, 'other', 'steward') 9
    ('WAIT', 'other', 'steward') 9
    ('ORACLE', 'worker_dispatched', 'oracle') 8
    (None, 'worker_dispatched', 'oracle') 8
    (None, 'ruling_issued', 'oracle') 8
    ('WAIT', 'other', 'oracle') 8
    ('ORACLE', 'worker_result', 'oracle') 8
    (None, 'other', 'oracle') 7
    (None, 'plan_written', 'steward') 7
    ('WAIT', 'check_failed', 'driver') 5
    (None, 'template_update', 'owner') 4
    ('ORACLE', 'other', 'oracle') 4
    ('WAIT', 'worker_dispatched', 'driver') 4
    ('WAIT', 'worker_result', 'driver') 4
    (None, 'operator_action', 'driver') 3
    (None, 'uncertainty_opened', 'steward') 2
    (None, 'uncertainty_opened', 'unknown') 1
    (None, 'other', 'unknown') 1
    (None, 'uncertainty_opened', 'owner') 1
    ('ORACLE', 'operator_action', 'owner') 1
    ('WAIT', 'operator_action', 'owner') 1

=== B. ALTERNATIVE STEWARD SELECTIONS (nothing hidden) ===
P1_phase_STEWARD                             n= 53  with>=1 id=  0  gap_null=  9  sum(gap_seconds)=    52  pr_number null= 53 (100.0%)
P2_event_class_worker_dispatched             n= 40  with>=1 id=  0  gap_null= 17  sum(gap_seconds)=     0  pr_number null= 40 (100.0%)
P3_phase_STEWARD_AND_dispatched              n= 11  with>=1 id=  0  gap_null=  0  sum(gap_seconds)=     0  pr_number null= 11 (100.0%)
P4_dispatched_AND_actor_steward              n= 20  with>=1 id=  0  gap_null=  9  sum(gap_seconds)=     0  pr_number null= 20 (100.0%)
P5_phase_STEWARD_AND_actor_steward           n= 34  with>=1 id=  0  gap_null=  9  sum(gap_seconds)=     0  pr_number null= 34 (100.0%)
P6_phase_STEWARD_OR_dispatched_actor_steward n= 62  with>=1 id=  0  gap_null= 18  sum(gap_seconds)=    52  pr_number null= 62 (100.0%)

PRIMARY dispatch population declared: P4_dispatched_AND_actor_steward (n=20)
WALL-CLOCK population declared:       P1_phase_STEWARD (n=53)

=== C. GROUP BY harness.ids_for() — THE QUERY AS SPECIFIED ===

-- P4_dispatched_AND_actor_steward: n=20, records carrying >=1 id = 0, distinct ids = 0
   EMPTY GROUPING: no record in this population carries any ids_referenced entry. No modal id, no shares, no gap ranking.

-- P1_phase_STEWARD: n=53, records carrying >=1 id = 0, distinct ids = 0
   EMPTY GROUPING: no record in this population carries any ids_referenced entry. No modal id, no shares, no gap ranking.

-- P2_event_class_worker_dispatched: n=40, records carrying >=1 id = 0, distinct ids = 0
   EMPTY GROUPING: no record in this population carries any ids_referenced entry. No modal id, no shares, no gap ranking.

-- P3_phase_STEWARD_AND_dispatched: n=11, records carrying >=1 id = 0, distinct ids = 0
   EMPTY GROUPING: no record in this population carries any ids_referenced entry. No modal id, no shares, no gap ranking.

-- P5_phase_STEWARD_AND_actor_steward: n=34, records carrying >=1 id = 0, distinct ids = 0
   EMPTY GROUPING: no record in this population carries any ids_referenced entry. No modal id, no shares, no gap ranking.

-- P6_phase_STEWARD_OR_dispatched_actor_steward: n=62, records carrying >=1 id = 0, distinct ids = 0
   EMPTY GROUPING: no record in this population carries any ids_referenced entry. No modal id, no shares, no gap ranking.

-- control: mobo/local records carrying >=1 id, by (phase, event_class)
    (None, 'pr_merged') 27
    (None, 'ruling_issued') 8
    (None, 'plan_written') 7
    (None, 'template_update') 4
    (None, 'uncertainty_opened') 4
    ('WAIT', 'worker_result') 4
    (None, 'operator_action') 3

=== D. DERIVED id attribution (harness gap; from notes text) ===
R1001 literal occurrences in mobo/local notes: 0
R1001 literal occurrences in P1 notes: 0

-- P4_dispatched_AND_actor_steward: n=20  explicit token=11  episode-filled=9  anchors=11
   record-level attribution:
     local-0019 ph=STEWARD  cls=worker_dispatched  ar=steward  gap=0     pr=None  explicit=OD-6   filled=OD-6
     local-0020 ph=None     cls=worker_dispatched  ar=steward  gap=None  pr=None  explicit=None   filled=OD-6
     local-0039 ph=STEWARD  cls=worker_dispatched  ar=steward  gap=0     pr=None  explicit=OD-6   filled=OD-6
     local-0045 ph=STEWARD  cls=worker_dispatched  ar=steward  gap=0     pr=None  explicit=OD-6   filled=OD-6
     local-0057 ph=STEWARD  cls=worker_dispatched  ar=steward  gap=0     pr=None  explicit=OD-6   filled=OD-6
     local-0058 ph=None     cls=worker_dispatched  ar=steward  gap=None  pr=None  explicit=None   filled=OD-6
     local-0085 ph=STEWARD  cls=worker_dispatched  ar=steward  gap=0     pr=None  explicit=OD-7   filled=OD-7
     local-0086 ph=None     cls=worker_dispatched  ar=steward  gap=None  pr=None  explicit=None   filled=OD-7
     local-0114 ph=STEWARD  cls=worker_dispatched  ar=steward  gap=0     pr=None  explicit=OD-8   filled=OD-8
     local-0115 ph=None     cls=worker_dispatched  ar=steward  gap=None  pr=None  explicit=None   filled=OD-8
     local-0128 ph=STEWARD  cls=worker_dispatched  ar=steward  gap=0     pr=None  explicit=OD-9   filled=OD-9
     local-0129 ph=None     cls=worker_dispatched  ar=steward  gap=None  pr=None  explicit=None   filled=OD-9
     local-0142 ph=STEWARD  cls=worker_dispatched  ar=steward  gap=0     pr=None  explicit=OD-10  filled=OD-10
     local-0143 ph=None     cls=worker_dispatched  ar=steward  gap=None  pr=None  explicit=None   filled=OD-10
     local-0168 ph=STEWARD  cls=worker_dispatched  ar=steward  gap=0     pr=None  explicit=OD-11  filled=OD-11
     local-0169 ph=None     cls=worker_dispatched  ar=steward  gap=None  pr=None  explicit=None   filled=OD-11
     local-0180 ph=STEWARD  cls=worker_dispatched  ar=steward  gap=0     pr=None  explicit=OD-13  filled=OD-13
     local-0181 ph=None     cls=worker_dispatched  ar=steward  gap=None  pr=None  explicit=None   filled=OD-13
     local-0204 ph=STEWARD  cls=worker_dispatched  ar=steward  gap=0     pr=None  explicit=OD-5   filled=OD-5
     local-0205 ph=None     cls=worker_dispatched  ar=steward  gap=None  pr=None  explicit=None   filled=OD-5

   [P4_dispatched_AND_actor_steward / EXPLICIT-TOKEN-ONLY] total records attributed=11  total gap_seconds=0  distinct ids=8
   (a) RANK BY DISPATCH/RECORD COUNT
   bare id    scoped key                n    share  pr_null_frac   gap_s  gap_share  gap_null
   OD-6       mobo:local:OD-6           4    36.4%         1.000       0       0.0%         0
   OD-7       mobo:local:OD-7           1     9.1%         1.000       0       0.0%         0
   OD-8       mobo:local:OD-8           1     9.1%         1.000       0       0.0%         0
   OD-9       mobo:local:OD-9           1     9.1%         1.000       0       0.0%         0
   OD-10      mobo:local:OD-10          1     9.1%         1.000       0       0.0%         0
   OD-11      mobo:local:OD-11          1     9.1%         1.000       0       0.0%         0
   OD-13      mobo:local:OD-13          1     9.1%         1.000       0       0.0%         0
   OD-5       mobo:local:OD-5           1     9.1%         1.000       0       0.0%         0
   (b) RANK BY SUMMED gap_seconds
   OD-6       gap=     0 (0.0%)  n=4
   OD-7       gap=     0 (0.0%)  n=1
   OD-8       gap=     0 (0.0%)  n=1
   OD-9       gap=     0 (0.0%)  n=1
   OD-10      gap=     0 (0.0%)  n=1
   OD-11      gap=     0 (0.0%)  n=1
   OD-13      gap=     0 (0.0%)  n=1
   OD-5       gap=     0 (0.0%)  n=1
   modal id = OD-6  share = 36.4%  pr_null_frac = 1.000
   top-5 count shares: OD-6=36.4%, OD-7=9.1%, OD-8=9.1%, OD-9=9.1%, OD-10=9.1%
   ids holding >10% of count: 1 (['OD-6'])

   [P4_dispatched_AND_actor_steward / EPISODE-FILLED] total records attributed=20  total gap_seconds=0  distinct ids=8
   (a) RANK BY DISPATCH/RECORD COUNT
   bare id    scoped key                n    share  pr_null_frac   gap_s  gap_share  gap_null
   OD-6       mobo:local:OD-6           6    30.0%         1.000       0       0.0%         2
   OD-7       mobo:local:OD-7           2    10.0%         1.000       0       0.0%         1
   OD-8       mobo:local:OD-8           2    10.0%         1.000       0       0.0%         1
   OD-9       mobo:local:OD-9           2    10.0%         1.000       0       0.0%         1
   OD-10      mobo:local:OD-10          2    10.0%         1.000       0       0.0%         1
   OD-11      mobo:local:OD-11          2    10.0%         1.000       0       0.0%         1
   OD-13      mobo:local:OD-13          2    10.0%         1.000       0       0.0%         1
   OD-5       mobo:local:OD-5           2    10.0%         1.000       0       0.0%         1
   (b) RANK BY SUMMED gap_seconds
   OD-6       gap=     0 (0.0%)  n=6
   OD-7       gap=     0 (0.0%)  n=2
   OD-8       gap=     0 (0.0%)  n=2
   OD-9       gap=     0 (0.0%)  n=2
   OD-10      gap=     0 (0.0%)  n=2
   OD-11      gap=     0 (0.0%)  n=2
   OD-13      gap=     0 (0.0%)  n=2
   OD-5       gap=     0 (0.0%)  n=2
   modal id = OD-6  share = 30.0%  pr_null_frac = 1.000
   top-5 count shares: OD-6=30.0%, OD-7=10.0%, OD-8=10.0%, OD-9=10.0%, OD-10=10.0%
   ids holding >10% of count: 1 (['OD-6'])

-- P1_phase_STEWARD: n=53  explicit token=28  episode-filled=25  anchors=11
   record-level attribution:
     local-0018 ph=STEWARD  cls=other              ar=driver   gap=3     pr=None  explicit=None   filled=OD-6
     local-0019 ph=STEWARD  cls=worker_dispatched  ar=steward  gap=0     pr=None  explicit=OD-6   filled=OD-6
     local-0023 ph=STEWARD  cls=worker_result      ar=steward  gap=None  pr=None  explicit=OD-6   filled=OD-6
     local-0038 ph=STEWARD  cls=other              ar=driver   gap=7     pr=None  explicit=None   filled=OD-6
     local-0039 ph=STEWARD  cls=worker_dispatched  ar=steward  gap=0     pr=None  explicit=OD-6   filled=OD-6
     local-0040 ph=STEWARD  cls=other              ar=steward  gap=0     pr=None  explicit=OD-6   filled=OD-6
     local-0041 ph=STEWARD  cls=other              ar=steward  gap=0     pr=None  explicit=OD-6   filled=OD-6
     local-0042 ph=STEWARD  cls=other              ar=steward  gap=0     pr=None  explicit=OD-6   filled=OD-6
     local-0043 ph=STEWARD  cls=worker_result      ar=steward  gap=0     pr=None  explicit=None   filled=OD-6
     local-0044 ph=STEWARD  cls=other              ar=driver   gap=3     pr=None  explicit=None   filled=OD-6
     local-0045 ph=STEWARD  cls=worker_dispatched  ar=steward  gap=0     pr=None  explicit=OD-6   filled=OD-6
     local-0056 ph=STEWARD  cls=other              ar=driver   gap=1     pr=None  explicit=None   filled=OD-6
     local-0057 ph=STEWARD  cls=worker_dispatched  ar=steward  gap=0     pr=None  explicit=OD-6   filled=OD-6
     local-0061 ph=STEWARD  cls=other              ar=steward  gap=None  pr=None  explicit=OD-6   filled=OD-6
     local-0062 ph=STEWARD  cls=worker_result      ar=steward  gap=0     pr=None  explicit=OD-6   filled=OD-6
     local-0063 ph=STEWARD  cls=other              ar=steward  gap=0     pr=None  explicit=None   filled=OD-6
     local-0064 ph=STEWARD  cls=other              ar=driver   gap=7     pr=None  explicit=None   filled=OD-6
     local-0084 ph=STEWARD  cls=other              ar=driver   gap=1     pr=None  explicit=None   filled=OD-7
     local-0085 ph=STEWARD  cls=worker_dispatched  ar=steward  gap=0     pr=None  explicit=OD-7   filled=OD-7
     local-0089 ph=STEWARD  cls=worker_result      ar=steward  gap=None  pr=None  explicit=OD-7   filled=OD-7
     local-0090 ph=STEWARD  cls=other              ar=driver   gap=0     pr=None  explicit=None   filled=OD-7
     local-0113 ph=STEWARD  cls=other              ar=driver   gap=0     pr=None  explicit=None   filled=OD-8
     local-0114 ph=STEWARD  cls=worker_dispatched  ar=steward  gap=0     pr=None  explicit=OD-8   filled=OD-8
     local-0118 ph=STEWARD  cls=other              ar=steward  gap=None  pr=None  explicit=OD-8   filled=OD-8
     local-0119 ph=STEWARD  cls=worker_result      ar=steward  gap=0     pr=None  explicit=OD-8   filled=OD-8
     local-0120 ph=STEWARD  cls=other              ar=steward  gap=0     pr=None  explicit=None   filled=OD-8
     local-0121 ph=STEWARD  cls=other              ar=driver   gap=7     pr=None  explicit=None   filled=OD-8
     local-0127 ph=STEWARD  cls=other              ar=driver   gap=0     pr=None  explicit=None   filled=OD-9
     local-0128 ph=STEWARD  cls=worker_dispatched  ar=steward  gap=0     pr=None  explicit=OD-9   filled=OD-9
     local-0132 ph=STEWARD  cls=other              ar=steward  gap=None  pr=None  explicit=OD-9   filled=OD-9
     local-0133 ph=STEWARD  cls=worker_result      ar=steward  gap=0     pr=None  explicit=OD-9   filled=OD-9
     local-0134 ph=STEWARD  cls=other              ar=steward  gap=0     pr=None  explicit=None   filled=OD-9
     local-0135 ph=STEWARD  cls=other              ar=driver   gap=6     pr=None  explicit=None   filled=OD-9
     local-0141 ph=STEWARD  cls=other              ar=driver   gap=1     pr=None  explicit=None   filled=OD-10
     local-0142 ph=STEWARD  cls=worker_dispatched  ar=steward  gap=0     pr=None  explicit=OD-10  filled=OD-10
     local-0146 ph=STEWARD  cls=other              ar=steward  gap=None  pr=None  explicit=OD-10  filled=OD-10
     local-0147 ph=STEWARD  cls=worker_result      ar=steward  gap=0     pr=None  explicit=OD-10  filled=OD-10
     local-0148 ph=STEWARD  cls=other              ar=steward  gap=0     pr=None  explicit=None   filled=OD-10
     local-0149 ph=STEWARD  cls=other              ar=driver   gap=7     pr=None  explicit=None   filled=OD-10
     local-0167 ph=STEWARD  cls=other              ar=driver   gap=0     pr=None  explicit=None   filled=OD-11
     local-0168 ph=STEWARD  cls=worker_dispatched  ar=steward  gap=0     pr=None  explicit=OD-11  filled=OD-11
     local-0172 ph=STEWARD  cls=worker_result      ar=steward  gap=None  pr=None  explicit=OD-11  filled=OD-11
     local-0173 ph=STEWARD  cls=other              ar=driver   gap=0     pr=None  explicit=None   filled=OD-11
     local-0179 ph=STEWARD  cls=other              ar=driver   gap=1     pr=None  explicit=None   filled=OD-13
     local-0180 ph=STEWARD  cls=worker_dispatched  ar=steward  gap=0     pr=None  explicit=OD-13  filled=OD-13
     local-0184 ph=STEWARD  cls=worker_result      ar=steward  gap=None  pr=None  explicit=OD-13  filled=OD-13
     local-0185 ph=STEWARD  cls=other              ar=driver   gap=0     pr=None  explicit=None   filled=OD-13
     local-0203 ph=STEWARD  cls=other              ar=driver   gap=1     pr=None  explicit=None   filled=OD-5
     local-0204 ph=STEWARD  cls=worker_dispatched  ar=steward  gap=0     pr=None  explicit=OD-5   filled=OD-5
     local-0208 ph=STEWARD  cls=other              ar=steward  gap=None  pr=None  explicit=OD-5   filled=OD-5
     local-0209 ph=STEWARD  cls=worker_result      ar=steward  gap=0     pr=None  explicit=OD-5   filled=OD-5
     local-0210 ph=STEWARD  cls=other              ar=steward  gap=0     pr=None  explicit=None   filled=OD-5
     local-0211 ph=STEWARD  cls=other              ar=driver   gap=7     pr=None  explicit=None   filled=OD-5

   [P1_phase_STEWARD / EXPLICIT-TOKEN-ONLY] total records attributed=28  total gap_seconds=0  distinct ids=8
   (a) RANK BY DISPATCH/RECORD COUNT
   bare id    scoped key                n    share  pr_null_frac   gap_s  gap_share  gap_null
   OD-6       mobo:local:OD-6          10    35.7%         1.000       0       0.0%         2
   OD-8       mobo:local:OD-8           3    10.7%         1.000       0       0.0%         1
   OD-9       mobo:local:OD-9           3    10.7%         1.000       0       0.0%         1
   OD-10      mobo:local:OD-10          3    10.7%         1.000       0       0.0%         1
   OD-5       mobo:local:OD-5           3    10.7%         1.000       0       0.0%         1
   OD-7       mobo:local:OD-7           2     7.1%         1.000       0       0.0%         1
   OD-11      mobo:local:OD-11          2     7.1%         1.000       0       0.0%         1
   OD-13      mobo:local:OD-13          2     7.1%         1.000       0       0.0%         1
   (b) RANK BY SUMMED gap_seconds
   OD-6       gap=     0 (0.0%)  n=10
   OD-7       gap=     0 (0.0%)  n=2
   OD-8       gap=     0 (0.0%)  n=3
   OD-9       gap=     0 (0.0%)  n=3
   OD-10      gap=     0 (0.0%)  n=3
   OD-11      gap=     0 (0.0%)  n=2
   OD-13      gap=     0 (0.0%)  n=2
   OD-5       gap=     0 (0.0%)  n=3
   modal id = OD-6  share = 35.7%  pr_null_frac = 1.000
   top-5 count shares: OD-6=35.7%, OD-8=10.7%, OD-9=10.7%, OD-10=10.7%, OD-5=10.7%
   ids holding >10% of count: 5 (['OD-6', 'OD-8', 'OD-9', 'OD-10', 'OD-5'])

   [P1_phase_STEWARD / EPISODE-FILLED] total records attributed=53  total gap_seconds=52  distinct ids=8
   (a) RANK BY DISPATCH/RECORD COUNT
   bare id    scoped key                n    share  pr_null_frac   gap_s  gap_share  gap_null
   OD-6       mobo:local:OD-6          17    32.1%         1.000      21      40.4%         2
   OD-8       mobo:local:OD-8           6    11.3%         1.000       7      13.5%         1
   OD-9       mobo:local:OD-9           6    11.3%         1.000       6      11.5%         1
   OD-10      mobo:local:OD-10          6    11.3%         1.000       8      15.4%         1
   OD-5       mobo:local:OD-5           6    11.3%         1.000       8      15.4%         1
   OD-7       mobo:local:OD-7           4     7.5%         1.000       1       1.9%         1
   OD-11      mobo:local:OD-11          4     7.5%         1.000       0       0.0%         1
   OD-13      mobo:local:OD-13          4     7.5%         1.000       1       1.9%         1
   (b) RANK BY SUMMED gap_seconds
   OD-6       gap=    21 (40.4%)  n=17
   OD-10      gap=     8 (15.4%)  n=6
   OD-5       gap=     8 (15.4%)  n=6
   OD-8       gap=     7 (13.5%)  n=6
   OD-9       gap=     6 (11.5%)  n=6
   OD-7       gap=     1 (1.9%)  n=4
   OD-13      gap=     1 (1.9%)  n=4
   OD-11      gap=     0 (0.0%)  n=4
   modal id = OD-6  share = 32.1%  pr_null_frac = 1.000
   top-5 count shares: OD-6=32.1%, OD-8=11.3%, OD-9=11.3%, OD-10=11.3%, OD-5=11.3%
   ids holding >10% of count: 5 (['OD-6', 'OD-8', 'OD-9', 'OD-10', 'OD-5'])
   top gap id = OD-6 share = 40.4%
   runner-up gap id = OD-10 share = 15.4%
   OD-5/R1001 union gap share = 15.4% (gap=8); R1001 contributes 0 records
   ids holding >10% of gap: 5

=== E. SUPPLEMENTARY — dispatch->worker_result timestamp spans (NOT gap_seconds) ===
   local-0019 -> local-0038  id=OD-6  span=874s
   local-0039 -> local-0044  id=OD-6  span=3s
   local-0045 -> local-0056  id=OD-6  span=4253s
   local-0057 -> local-0084  id=OD-6  span=1117s
   local-0085 -> local-0113  id=OD-7  span=2268s
   local-0114 -> local-0127  id=OD-8  span=802s
   local-0128 -> local-0141  id=OD-9  span=834s
   local-0142 -> local-0167  id=OD-10  span=1115s
   local-0168 -> local-0179  id=OD-11  span=702s
   local-0180 -> local-0203  id=OD-13  span=1604s
   local-0204 -> local-0211  id=OD-5  span=198s
   total span = 13770s over 11 episodes
   OD-6     span=  6247s (45.4%)
   OD-7     span=  2268s (16.5%)
   OD-13    span=  1604s (11.6%)
   OD-10    span=  1115s (8.1%)
   OD-9     span=   834s (6.1%)
   OD-8     span=   802s (5.8%)
   OD-11    span=   702s (5.1%)
   OD-5     span=   198s (1.4%)

=== PROVENANCE ===
provenance: in=1650 out=616 dropped=1034 (repo == 'mobo' (find_best_mobo))
provenance: in=616 out=287 dropped=329 (lane == 'local' (mobo local = the recorded tier / gap_seconds lane))
provenance: in=287 out=53 dropped=234 (selection P1_phase_STEWARD)
provenance: in=287 out=40 dropped=247 (selection P2_event_class_worker_dispatched)
provenance: in=287 out=11 dropped=276 (selection P3_phase_STEWARD_AND_dispatched)
provenance: in=287 out=20 dropped=267 (selection P4_dispatched_AND_actor_steward)
provenance: in=287 out=34 dropped=253 (selection P5_phase_STEWARD_AND_actor_steward)
provenance: in=287 out=62 dropped=225 (selection P6_phase_STEWARD_OR_dispatched_actor_steward)
provenance: in=287 out=57 dropped=230 (mobo/local records with >=1 ids_referenced entry (control))
```

---

## 3. Why §0's headline is an empty grouping — the id-blindness of this lane

`preflight-calibration.md` records mobo/local at 57 of 287 records (19.9%)
carrying any id, and mobo/local/recorded at 4 of 200 (2.0%). This query lands
squarely in the blind part: the 57 mobo/local records that DO carry ids are
distributed as

```
(phase=None, pr_merged)          27
(phase=None, ruling_issued)       8
(phase=None, plan_written)        7
(phase=None, template_update)     4
(phase=None, uncertainty_opened)  4
(phase=WAIT, worker_result)       4
(phase=None, operator_action)     3
```

— i.e. **every id-bearing mobo/local record has `phase` null or `WAIT`, and
none is a `worker_dispatched` record.** The intersection of "carries an id" and
"is a STEWARD dispatch" is empty by construction on this lane. This is a
coverage fact of the corpus, not a filter this query applied.

## 4. Harness gap (declared, not patched)

`harness.ids_for()` cannot express the required grouping for this population,
because the field it reads is `[]` on every record in it. Per the contract the
harness was **not** patched; the derived attribution was computed downstream of
`harness.load()` in the query's own code and is labelled DERIVED everywhere it
appears. Two stated judgments carry it:

1. **`actor_role` substitutes for `worker_role`.** `worker_role` is null on all
   287 mobo/local records; `actor_role` takes values
   driver 113 / steward 70 / oracle 51 / bot 44 / owner 7 / unknown 2.
2. **Id token from `notes`, plus an episode fill.** The steward worker id is in
   the notes text (`worker id=steward-od-6`, `spawn-worker[steward-od-9]`,
   `WORKER_RESULT id=steward-od-11`), mapped `steward-od-<n>` -> `OD-<n>`.
   Records with no token of their own are assigned to the last token-bearing
   `worker_dispatched` record at or before their timestamp, with an
   exact-timestamp tie resolving to the LATER anchor. The tie rule matters:
   the driver log stamps each `loop iteration marker` in the **same second** as
   the dispatch it opens (0018/0019, 0044/0045, 0056/0057, 0084/0085,
   0113/0114, 0127/0128, 0141/0142, 0167/0168, 0179/0180, 0203/0204 all share a
   timestamp), while `budget gauge reading` and the spawn-worker/WORKER_RESULT
   lines are strictly later and stay with the episode they close.
   **Both variants are reported everywhere** — EXPLICIT-TOKEN-ONLY (no fill) and
   EPISODE-FILLED — so the fill can be discarded by the ruler.

   The mapping `steward-od-<n>` -> `OD-<n>` is itself a judgment: it asserts the
   worker-id suffix names the OD ruling the dispatch is working. The
   branch names in the same lines corroborate it for OD-5
   (`docs/bl-22-superseded-decision-dispatch`, alongside `local-0206`'s
   `ids_referenced` of `BL-22 / OD-5 / R1001`) but are topical, not id-shaped,
   for the rest.

## 5. Data-limit notes — what dropped out, and surviving n

- **Lane.** 1650 -> 616 (`repo=="mobo"`) -> 287 (`lane=="local"`). The 1034
  anvil records and the 329 mobo web / ledger-local / ledger-web / runner
  records are out of scope for this query by the plan's own "mobo local only".
- **`gap_seconds` availability.** The harness docstring: `gap_seconds` is
  mobo-local-only. Confirmed here — but within mobo/local it is *also* mostly
  small-integer line gaps. Surviving n for the wall-clock half: **44 of 53**
  P1 records (9 null), total **52 s**. For the dispatch-only populations the
  surviving n is 11-20 records but the total is **0 s**, so ranking (b) is
  undefined there.
- **The ~73% null rate the plan expected on the other lane** did not need
  handling: no id resolution was performed, only id *appearances* — and there
  were none.
- **OD-5 / R1001 as ESC-class ids.** Not reached. `R1001` occurs **0 times** in
  mobo/local `notes` and 0 times in any selected population's `ids_referenced`;
  it does occur in the `ids_referenced` of non-STEWARD mobo/local records
  (e.g. `local-0206`, `local-0221`, `local-0286`), all `phase` null. `OD-5`
  likewise never appears in a STEWARD record's `ids_referenced` — only via the
  derived `steward-od-5` token on `local-0204`/`local-0205` and the episode that
  dispatch opens.
- **`pr_number`.** Null on **100%** of records in all six candidate populations
  (53/53, 40/40, 11/11, 20/20, 34/34, 62/62). No `pr_checks.jsonl` join was
  possible or attempted; `harness.load_checks()` was not called.
- **OD-12 is absent.** The steward dispatch sequence runs
  OD-6 x4, OD-7, OD-8, OD-9, OD-10, OD-11, OD-13, OD-5 — 8 distinct ids over
  11 dispatches. No `steward-od-12` dispatch exists on this lane.
- **Tier drift** (+194 / +228 / +5841 s ledger-vs-machine) does not bite: every
  record here is lane `local`, and no ledger-lane timestamp entered any
  computation.

---

## 6. Provenance (`harness.dump_provenance()`)

```
provenance: in=1650 out=616 dropped=1034 (repo == 'mobo' (find_best_mobo))
provenance: in=616 out=287 dropped=329 (lane == 'local' (mobo local = the recorded tier / gap_seconds lane))
provenance: in=287 out=53 dropped=234 (selection P1_phase_STEWARD)
provenance: in=287 out=40 dropped=247 (selection P2_event_class_worker_dispatched)
provenance: in=287 out=11 dropped=276 (selection P3_phase_STEWARD_AND_dispatched)
provenance: in=287 out=20 dropped=267 (selection P4_dispatched_AND_actor_steward)
provenance: in=287 out=34 dropped=253 (selection P5_phase_STEWARD_AND_actor_steward)
provenance: in=287 out=62 dropped=225 (selection P6_phase_STEWARD_OR_dispatched_actor_steward)
provenance: in=287 out=57 dropped=230 (mobo/local records with >=1 ids_referenced entry (control))
```
