# Q11 — BL/OD id collisions against lane activity windows

**Query id:** Q11
**Hypotheses served:** H009 (`AGENT-ROUND2 H9`, SOLO / SHARP)
**Repo / lanes:** `find_best_mobo` only, both run lanes (`local`, `web`); the
harness's run-lane pairing folds `ledger-local` + `runner` into pair `local` and
`ledger-web` into pair `web`.
**Harness:** `postmortem/analysis/harness.py`, `HARNESS_VERSION`
`1.0.1-frozen-20260826`. Branch `postmortem_anvil`.

Numbers and provenance only. No verdict is offered here and none of the plan's
CONFIRMS/FALSIFIES conditions is evaluated in this file.

---

## 0. What was computed, and the two substitutions it required

The plan's computation line is: *"extract BL/OD ids with issuing lane and
timestamp. Find ids issued in both mobo lanes. Build each lane's active windows
from first/last event per `round`. For each collided id, test whether both
issuance timestamps fall inside a window where both lanes were active."*

Two things in that line cannot be executed literally on this corpus, and both
substitutions are stated in the raw output:

1. **`round` is null on all 616 mobo records.** Per-round windows are not
   constructible for mobo (the field carries anvil's round vocabulary only).
   Substituted, and both reported:
   - **W1 / M1** — lane-pair *activity envelopes*: first event to last event of
     every lane in the pair, intersected across the two pairs.
   - **W2 / M2** — the three machine **run windows** on `lane=local`
     (`recorded` tier run-start marker to run-stop line: `local-0006→local-0046`,
     `local-0053→local-0104`, `local-0110→local-0285`), each intersected with the
     web run lane's envelope.
2. **`run/web` landed no `20260820T*` run directory and no machine log**
   (`postmortem/extracted/mobo/coverage.md`, "Could not parse"). The web lane
   therefore has no run segmentation at all; its window stays the envelope in
   both W1 and W2.

"Issuance" is operationalised as **first appearance of the bare id in
`ids_referenced` inside that run-lane pair**, read through
`harness.ids_for_detailed()`. A "collision" is a bare id whose scoped keys exist
under both `mobo:local:` and `mobo:web:`.

Three passes are reported, because the scoping choice moves the numbers:

| pass | issuance events drawn from | why |
| --- | --- | --- |
| **A** | all five mobo lanes, grouped by the harness's run-lane pair | the harness's own scoping rule |
| **B** | `lane` in (`local`, `web`) only | the brief's "both **run** lanes"; drops the two operator ledgers and the runner |
| **C** | `evidence_tier == derived` only | tier sensitivity: removes the prose-derived web timestamps |

---

## 1. Reconstructed-tier caveat (mandatory statement)

mobo **web is the reconstructed tier**. `run/web` has no machine driver log, so
its issuance times are **prose-derived** — read off the operator's hand-written
`docs/runs/operator/web.md` and off commit metadata, not off a driver log.
Measured tier drift on this corpus (`postmortem/analysis/preflight-calibration.md`,
ledger-vs-machine on the three mobo runs) is **+194 s, +228 s and +5841 s**
(97 min on the third run; 67.7 % of that run's duration). Every web timestamp in
the tables below carries uncertainty of that order, and so do the web-side
window boundaries built from them.

Composition of the web-side first-issuance events actually used in pass A:
**20 `derived` / 16 `reconstructed`**; precision **24 `second` / 9 `minute` /
3 `derived`**. The local side is **36 `derived`, all `second` precision**.

---

## 2. Vacuity check (the plan's explicit instruction)

The plan requires reporting "no collisions found" with the counts if the
collided set is empty. **It is not empty.**

- Pass A: **36** bare BL/OD ids issued in both run-lane pairs
  (18 BL + 18 OD); 9 local-pair-only; 0 web-pair-only.
- Pass B: **35** collided (17 BL + 18 OD); 10 local-only; 0 web-only.
- Pass C: **36** collided.

So the vacuity branch does not fire. The counts are carried in section 4 anyway.

---

## 3. Headline numbers

### Pass A — all mobo lanes, harness run-lane pairing (n = 36 collided ids)

| measure | value |
| --- | --- |
| both first-issuances inside **M1** (pair envelopes intersection) | **36 / 36 (100.0 %)** |
| both first-issuances inside a **M2** window (local run × web envelope) | **22 / 36 (61.1 %)** |
| ids first issued while **only one** lane was inside its envelope | **0 / 36** |
| second issuance inside the first issuer's run-lane envelope | **30 / 36** |
| collided ids with issuances in **non-overlapping** windows, M1 basis | **0** |
| collided ids with issuances in **non-overlapping** windows, M2 basis | **14** |

### Pass B — run lanes `local`/`web` only (n = 35 collided ids)

| measure | value |
| --- | --- |
| both first-issuances inside **M1′** (run-lane envelopes intersection) | **30 / 35 (85.7 %)** |
| both first-issuances inside a **M2** window | **23 / 35 (65.7 %)** |
| ids first issued while only one lane was inside its envelope | **0 / 35** |
| collided ids with issuances in non-overlapping windows, M1′ basis | **5** (BL-4, BL-6, BL-20, BL-21, BL-22) |
| collided ids with issuances in non-overlapping windows, M2 basis | **12** |

### Pass C — derived tier only (n = 36 collided ids)

| measure | value |
| --- | --- |
| both first-issuances inside **M1′** | **30 / 36 (83.3 %)** |
| both first-issuances inside a **M2** window | **22 / 36 (61.1 %)** |

### Windows as built

```
W1 envelope pair=local      : 2026-08-20T08:26:20Z .. 2026-08-24T08:58:42Z  (n=372)
W1 envelope pair=web        : 2026-08-20T08:24:10Z .. 2026-08-20T16:29:04Z  (n=244)
W1' run-lane-only lane=local: 2026-08-20T08:28:50Z .. 2026-08-20T13:51:03Z  (n=287)
W1' run-lane-only lane=web  : 2026-08-20T08:24:10Z .. 2026-08-20T16:15:00Z  (n=177)
W2 local run 20260820T085531Z: 08:55:31Z .. 09:24:57Z  (local-0006 -> local-0046, recorded)
W2 local run 20260820T102917Z: 10:29:17Z .. 11:08:20Z  (local-0053 -> local-0104, recorded)
W2 local run 20260820T112543Z: 11:25:43Z .. 13:49:30Z  (local-0110 -> local-0285, recorded)

M1  (pair envelopes)  : 2026-08-20T08:26:20Z .. 2026-08-20T16:29:04Z  (28964 s)
M1' (run lanes only)  : 2026-08-20T08:28:50Z .. 2026-08-20T13:51:03Z  (19333 s)
M2  = each local run window intersected with the web run-lane envelope
      (1766 s, 2343 s, 8627 s — the run windows lie wholly inside it)
```

### Two collided ids are issued web-FIRST

`OD-5` and `OD-13` (web 08:56:00Z, local 09:01:17Z; Δ = −317 s) and `BL-14`
(web 08:29:00Z, local 09:01:17Z; Δ = −1937 s). All three web-side first
issuances are `reconstructed` tier at **minute** precision (`web-0020`,
`web-0011`) — i.e. inside the drift envelope stated in section 1. The other
33 collided ids are local-first.

### Cross-reference to `extracted/mobo/collision-check.md`

- The 6 OD subject-divergent ids (OD-13…OD-18): **6 / 6** present in the
  collided set.
- The 8 BL subject-divergent ids (BL-15…BL-22): **8 / 8** present.
- Collided in this query but **not** text-divergent in `collision-check.md`:
  **21** — BL-1, BL-4, BL-5, BL-6, BL-7, BL-8, BL-9, BL-11, BL-14, OD-1…OD-12.
  (`collision-check.md` diffs the two branches' *file text*; this query counts
  *events referencing* an id, which includes ids whose text is identical on both
  branches.)

**Note on the brief's ground-truth line.** The task brief states "run/local
defines OD-1..5 vs run/web OD-1..10". The corpus measured here gives local-pair
**OD-1..OD-22** and web-pair **OD-1..OD-18**, with 18 shared and OD-19..OD-22
local-only — which is exactly what `collision-check.md` records ("ids present on
both branches: 18 … `run/local` only: OD-19, OD-20, OD-21, OD-22"). Stated as a
discrepancy in the brief, not resolved here.

---

## 4. Query code (reproducible as-is)

Run from `postmortem/analysis/`:

```python
#!/usr/bin/env python3
"""Q11 — BL/OD id collisions against lane activity windows (find_best_mobo).

Serves H009. Numbers + provenance only; no verdicts.

Run from postmortem/analysis/ (imports the frozen harness there).
"""
import sys, collections
sys.path.insert(0, "/home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/analysis")
import harness

print("HARNESS_VERSION =", harness.HARNESS_VERSION)

# ---------------------------------------------------------------- load
rows = harness.load()
harness.provenance(rows, rows, "harness.load(): events_unified.jsonl, no filter")

mobo = [r for r in rows if r["repo"] == "mobo"]
harness.provenance(rows, mobo, 'repo == "mobo" (Q11 is mobo-only)')

# mobo run-lane pair, exactly as harness._scope() computes it, read back off
# the scoped key rather than re-implemented here.
def pair_of(rec):
    keys = harness.ids_for(rec)
    if keys:
        return keys[0].split(":")[1]
    return harness._MOBO_LANE_PAIR.get(rec["lane"], rec["lane"])

# ------------------------------------------------- id issuance extraction
FAMILIES = ("BL", "OD")

id_rows = [r for r in mobo if r.get("ids_referenced")]
harness.provenance(mobo, id_rows, "mobo rows carrying >=1 id (ids_referenced nonempty)")

# every (scoped_key, bare, family, source, event) triple on those rows
all_refs = []
for r in id_rows:
    for skey, bare, fam, src in harness.ids_for_detailed(r):
        all_refs.append((skey, bare, fam, src, r))
harness.provenance(len(all_refs), len(all_refs),
                   "id-reference rows expanded via harness.ids_for_detailed()")

bl_od = [t for t in all_refs if t[2] in FAMILIES]
harness.provenance(len(all_refs), len(bl_od),
                   f"family in {FAMILIES} (Q11 reads BL-/OD- prefixes only)")

print()
print("== reference-level counts ==")
print(f"mobo records total              : {len(mobo)}")
print(f"mobo records with >=1 id        : {len(id_rows)}")
print(f"id references (all families)    : {len(all_refs)}")
print(f"id references BL/OD             : {len(bl_od)}")
fam_c = collections.Counter(t[2] for t in all_refs)
print("family histogram (all mobo refs):", dict(sorted(fam_c.items())))

# ---------------------------------------------------- issuance index
# key: (pair, bare_id) -> list of (ts, event_id, lane, tier, precision, source)
issue = collections.defaultdict(list)
for skey, bare, fam, src, r in bl_od:
    p = skey.split(":")[1]
    issue[(p, bare)].append(
        (harness.ts(r), r["event_id"], r["lane"], r["evidence_tier"],
         r.get("timestamp_precision"), src, fam)
    )
for k in issue:
    issue[k].sort(key=lambda x: x[0])

# same index restricted to the two RUN lanes only (local, web), i.e. dropping
# the ledger lanes and the runner that the harness folds into a pair.
issue_run = collections.defaultdict(list)
n_runlane_refs = 0
for skey, bare, fam, src, r in bl_od:
    if r["lane"] not in ("local", "web"):
        continue
    n_runlane_refs += 1
    p = skey.split(":")[1]
    issue_run[(p, bare)].append(
        (harness.ts(r), r["event_id"], r["lane"], r["evidence_tier"],
         r.get("timestamp_precision"), src, fam)
    )
for k in issue_run:
    issue_run[k].sort(key=lambda x: x[0])
harness.provenance(len(bl_od), n_runlane_refs,
                   'sensitivity variant: lane in ("local","web") only '
                   "(drops ledger-local / ledger-web / runner references)")

def summarise(idx, label):
    per_pair = collections.defaultdict(set)
    for (p, bare) in idx:
        per_pair[p].add(bare)
    print()
    print(f"== distinct BL/OD ids per run-lane pair [{label}] ==")
    for p in sorted(per_pair):
        bl = sorted(b for b in per_pair[p] if b.startswith("BL-"))
        od = sorted(b for b in per_pair[p] if b.startswith("OD-"))
        print(f"  pair={p:5s}  distinct={len(per_pair[p]):3d}  "
              f"BL={len(bl):3d}  OD={len(od):3d}")
        print(f"     BL: {', '.join(bl)}")
        print(f"     OD: {', '.join(od)}")
    both = sorted(per_pair.get("local", set()) & per_pair.get("web", set()),
                  key=lambda s: (s.split("-")[0], int(s.split("-")[1])))
    only_l = sorted(per_pair.get("local", set()) - per_pair.get("web", set()),
                    key=lambda s: (s.split("-")[0], int(s.split("-")[1])))
    only_w = sorted(per_pair.get("web", set()) - per_pair.get("local", set()),
                    key=lambda s: (s.split("-")[0], int(s.split("-")[1])))
    print(f"  ids issued in BOTH pairs (collisions): {len(both)}")
    print(f"     {', '.join(both) if both else '(none)'}")
    print(f"  local-pair only: {len(only_l)}  -> {', '.join(only_l) if only_l else '(none)'}")
    print(f"  web-pair   only: {len(only_w)}  -> {', '.join(only_w) if only_w else '(none)'}")
    return per_pair, both

per_pair, collided = summarise(issue, "all mobo lanes, harness pairing")
per_pair_run, collided_run = summarise(issue_run, "run lanes local/web only")

# ------------------------------------------------------------- windows
# `round` is null on ALL 616 mobo records, so the plan's "first/last event per
# round" cannot be built as written. Substitutes, both reported:
#   W1 lane-pair envelope: first .. last event of every lane in the pair.
#   W2 run windows: the three machine run start/stop markers on lane=local
#      (tier recorded). run/web landed no run directory and no machine log, so
#      the web lane has no run segmentation -> its window stays the envelope.
n_round_null = sum(1 for r in mobo if r.get("round") is None)
print()
print("== window construction ==")
print(f"mobo records with round == null : {n_round_null} of {len(mobo)}  "
      "(per-round windows are not constructible for mobo)")

def envelope(recs):
    tss = [harness.ts(r) for r in recs]
    tss = [t for t in tss if t is not None]
    return (min(tss), max(tss), len(tss))

env = {}
for p in ("local", "web"):
    recs = [r for r in mobo if pair_of(r) == p]
    env[p] = envelope(recs)
    print(f"  W1 envelope pair={p:5s}: {env[p][0].isoformat()} .. "
          f"{env[p][1].isoformat()}  (n={env[p][2]})")

env_run = {}
for lane in ("local", "web"):
    recs = [r for r in mobo if r["lane"] == lane]
    env_run[lane] = envelope(recs)
    print(f"  W1' run-lane-only lane={lane:5s}: {env_run[lane][0].isoformat()} .. "
          f"{env_run[lane][1].isoformat()}  (n={env_run[lane][2]})")

RUN_WINDOWS = [
    ("20260820T085531Z", "local-0006", "local-0046"),
    ("20260820T102917Z", "local-0053", "local-0104"),
    ("20260820T112543Z", "local-0110", "local-0285"),
]
by_eid = {r["event_id"]: r for r in mobo}
local_runs = []
for stamp, s_eid, e_eid in RUN_WINDOWS:
    a, b = harness.ts(by_eid[s_eid]), harness.ts(by_eid[e_eid])
    local_runs.append((stamp, a, b))
    print(f"  W2 local run {stamp}: {a.isoformat()} .. {b.isoformat()} "
          f"({s_eid} -> {e_eid}, tier recorded)")
print("  W2 web: run/web landed no 20260820T* run directory and no machine log "
      "(mobo coverage.md) -> no run segmentation; web window = its envelope.")

def intersect(a, b):
    lo, hi = max(a[0], b[0]), min(a[1], b[1])
    return (lo, hi) if lo <= hi else None

mutual = intersect((env["local"][0], env["local"][1]),
                   (env["web"][0], env["web"][1]))
mutual_run = intersect((env_run["local"][0], env_run["local"][1]),
                       (env_run["web"][0], env_run["web"][1]))
print()
print("== mutually-active windows ==")
print(f"  M1 (pair envelopes)     : {mutual[0].isoformat()} .. {mutual[1].isoformat()}  "
      f"({(mutual[1]-mutual[0]).total_seconds():.0f} s)")
print(f"  M1' (run-lanes only)    : {mutual_run[0].isoformat()} .. {mutual_run[1].isoformat()}  "
      f"({(mutual_run[1]-mutual_run[0]).total_seconds():.0f} s)")
mutual_runwins = []
for stamp, a, b in local_runs:
    iv = intersect((a, b), (env_run["web"][0], env_run["web"][1]))
    mutual_runwins.append((stamp, iv))
    print(f"  M2 local-run {stamp} x web envelope: "
          + (f"{iv[0].isoformat()} .. {iv[1].isoformat()} "
             f"({(iv[1]-iv[0]).total_seconds():.0f} s)" if iv else "EMPTY"))

def in_iv(t, iv):
    return iv is not None and iv[0] <= t <= iv[1]

def in_any(t, ivs):
    return any(in_iv(t, iv) for _, iv in ivs)

# ---------------------------------------------------- collision timing test
def test(idx, coll, label, m1, runwins):
    print()
    print("=" * 78)
    print(f"== COLLISION TIMING TEST [{label}] ==")
    if not coll:
        print("NO COLLISIONS FOUND.")
        print(f"  distinct BL/OD ids local-pair = "
              f"{len(set(b for (p,b) in idx if p=='local'))}")
        print(f"  distinct BL/OD ids web-pair   = "
              f"{len(set(b for (p,b) in idx if p=='web'))}")
        print("  collided (issued in both pairs) = 0")
        return
    hdr = (f"{'id':7s} {'first@local':21s} {'first@web':21s} "
           f"{'both_M1':8s} {'both_M2':8s} {'d(s)':>8s} "
           f"{'1st_issuer':11s} {'other_active_at_1st':>19s} "
           f"{'1st_lane_active_at_2nd':>23s}")
    print(hdr)
    print("-" * len(hdr))
    n_both_m1 = n_both_m2 = 0
    n_second_while_first_active = 0
    n_other_active_at_first = 0
    detail = []
    for bare in coll:
        tl = idx[("local", bare)][0]
        tw = idx[("web", bare)][0]
        a, b = tl[0], tw[0]
        both1 = in_iv(a, m1) and in_iv(b, m1)
        both2 = in_any(a, runwins) and in_any(b, runwins)
        n_both_m1 += both1
        n_both_m2 += both2
        first_issuer = "local" if a <= b else "web"
        other = "web" if first_issuer == "local" else "local"
        first_t, second_t = min(a, b), max(a, b)
        # H009's "first issued while only one lane was running" arm: was the
        # OTHER run lane already inside its own activity envelope at the
        # earlier of the two issuances?
        other_active = (env_run[other][0] <= first_t <= env_run[other][1])
        n_other_active_at_first += other_active
        # was the FIRST issuer's run lane still active at the later issuance?
        second_inside = (env_run[first_issuer][0] <= second_t <= env_run[first_issuer][1])
        n_second_while_first_active += second_inside
        print(f"{bare:7s} {a.isoformat():21s} {b.isoformat():21s} "
              f"{str(both1):8s} {str(both2):8s} {(b-a).total_seconds():8.0f} "
              f"{first_issuer:11s} {str(other_active):>19s} "
              f"{str(second_inside):>23s}")
        detail.append((bare, tl, tw, both1, both2))
    n = len(coll)
    print()
    print(f"collided ids                                     : {n}")
    print(f"both first-issuances inside M1 (pair envelopes)  : {n_both_m1}/{n} "
          f"({100*n_both_m1/n:.1f}%)")
    print(f"both first-issuances inside a M2 window          : {n_both_m2}/{n} "
          f"({100*n_both_m2/n:.1f}%)")
    print(f"other lane inside its envelope at 1st issuance   : "
          f"{n_other_active_at_first}/{n}")
    print(f"ids first issued while ONLY one lane was active  : "
          f"{n - n_other_active_at_first}/{n}")
    print(f"second issuance inside first lane's active span  : "
          f"{n_second_while_first_active}/{n}")
    print(f"collided ids with issuances in NON-overlapping windows (M1): "
          f"{n - n_both_m1}")
    print(f"collided ids with issuances in NON-overlapping windows (M2): "
          f"{n - n_both_m2}")

    print()
    print(f"-- per-collided-id first-issuance provenance [{label}] --")
    for bare, tl, tw, both1, both2 in detail:
        print(f"{bare}:")
        print(f"   local-pair first: {tl[0].isoformat()}  event={tl[1]} "
              f"lane={tl[2]} tier={tl[3]} precision={tl[4]} id_source={tl[5]}"
              f"  (n_refs={len(idx[('local',bare)])})")
        print(f"   web-pair   first: {tw[0].isoformat()}  event={tw[1]} "
              f"lane={tw[2]} tier={tw[3]} precision={tw[4]} id_source={tw[5]}"
              f"  (n_refs={len(idx[('web',bare)])})")

test(issue, collided, "all mobo lanes, harness pairing", mutual, mutual_runwins)
test(issue_run, collided_run, "run lanes local/web only", mutual_run, mutual_runwins)

# ------------------------------------------- ground-truth cross-reference
GT_OD = ["OD-13", "OD-14", "OD-15", "OD-16", "OD-17", "OD-18"]
GT_BL_TEXT = ["BL-13", "BL-15", "BL-16", "BL-17", "BL-18", "BL-19",
              "BL-20", "BL-21", "BL-22"]
GT_BL_SUBJ = [b for b in GT_BL_TEXT if b != "BL-13"]  # BL-13 headline identical
print()
print("== cross-reference against extracted/mobo/collision-check.md ==")
print(f"  collision-check OD text-differs (6): {', '.join(GT_OD)}")
print(f"  collision-check BL text-differs (9): {', '.join(GT_BL_TEXT)}")
print(f"  of which BL subject-divergences (8): {', '.join(GT_BL_SUBJ)}")
cs = set(collided)
for name, gt in (("OD subject-divergent", GT_OD),
                 ("BL subject-divergent", GT_BL_SUBJ)):
    present = [g for g in gt if g in cs]
    missing = [g for g in gt if g not in cs]
    print(f"  {name}: {len(present)}/{len(gt)} present in this query's collided set"
          + (f"; absent: {', '.join(missing)}" if missing else ""))
extra = sorted(cs - set(GT_OD) - set(GT_BL_TEXT),
               key=lambda s: (s.split("-")[0], int(s.split("-")[1])))
print(f"  collided here but NOT text-divergent in collision-check.md: "
      f"{len(extra)} -> {', '.join(extra) if extra else '(none)'}")

# ------------------------------------------------------- tier composition
print()
print("== tier / precision composition of the first-issuance events used ==")
for p in ("local", "web"):
    tiers = collections.Counter()
    prec = collections.Counter()
    for bare in collided:
        f = issue[(p, bare)][0]
        tiers[f[3]] += 1
        prec[f[4]] += 1
    print(f"  pair={p:5s} first-issuance tiers={dict(tiers)} precision={dict(prec)}")

# ------------------------------------- tier sensitivity: web without prose
# mobo web is the reconstructed tier: its issuance times are prose-derived and
# tier drift on this corpus reaches +5841 s (preflight-calibration.md). Rerun
# the collision timing with web first-issuances taken from DERIVED-tier
# (commit-metadata) events only, which is the commit-backed half of that lane.
print()
print("== tier sensitivity: web first-issuance from derived-tier events only ==")
derived_rows = harness.filter_tier(
    mobo, "derived",
    "tier sensitivity: mobo rows of tier derived only (web prose-derived "
    "reconstructed rows excluded from the web issuance times)")
issue_der = collections.defaultdict(list)
for r in derived_rows:
    if not r.get("ids_referenced"):
        continue
    for skey, bare, fam, src in harness.ids_for_detailed(r):
        if fam not in FAMILIES:
            continue
        issue_der[(skey.split(":")[1], bare)].append((harness.ts(r), r["event_id"]))
for k in issue_der:
    issue_der[k].sort(key=lambda x: x[0])
coll_der = sorted(
    {b for (p, b) in issue_der if p == "local"} & {b for (p, b) in issue_der if p == "web"},
    key=lambda s: (s.split("-")[0], int(s.split("-")[1])))
print(f"  collided ids on derived tier only: {len(coll_der)}")
print(f"     {', '.join(coll_der) if coll_der else '(none)'}")
n1 = n2 = 0
for bare in coll_der:
    a = issue_der[("local", bare)][0][0]
    b = issue_der[("web", bare)][0][0]
    n1 += in_iv(a, mutual_run) and in_iv(b, mutual_run)
    n2 += in_any(a, mutual_runwins) and in_any(b, mutual_runwins)
if coll_der:
    print(f"  both first-issuances inside M1' (run-lane envelopes): "
          f"{n1}/{len(coll_der)} ({100*n1/len(coll_der):.1f}%)")
    print(f"  both first-issuances inside a M2 window             : "
          f"{n2}/{len(coll_der)} ({100*n2/len(coll_der):.1f}%)")
print("  drift note: preflight-calibration.md measures ledger-vs-machine drift "
      "of +194 s / +228 s / +5841 s on the three mobo runs; every reconstructed "
      "web timestamp above carries that order of uncertainty.")

print()
print("== PROVENANCE ==")
print(harness.dump_provenance())
```

---

## 5. Raw output, verbatim

```
HARNESS_VERSION = 1.0.1-frozen-20260826

== reference-level counts ==
mobo records total              : 616
mobo records with >=1 id        : 314
id references (all families)    : 3366
id references BL/OD             : 1501
family histogram (all mobo refs): {'BL': 549, 'ESC': 413, 'F': 382, 'OD': 952, 'R': 839, 'RN': 18, 'S': 71, 'V': 142}

== distinct BL/OD ids per run-lane pair [all mobo lanes, harness pairing] ==
  pair=local  distinct= 45  BL= 23  OD= 22
     BL: BL-1, BL-10, BL-11, BL-12, BL-13, BL-14, BL-15, BL-16, BL-17, BL-18, BL-19, BL-2, BL-20, BL-21, BL-22, BL-23, BL-3, BL-4, BL-5, BL-6, BL-7, BL-8, BL-9
     OD: OD-1, OD-10, OD-11, OD-12, OD-13, OD-14, OD-15, OD-16, OD-17, OD-18, OD-19, OD-2, OD-20, OD-21, OD-22, OD-3, OD-4, OD-5, OD-6, OD-7, OD-8, OD-9
  pair=web    distinct= 36  BL= 18  OD= 18
     BL: BL-1, BL-11, BL-13, BL-14, BL-15, BL-16, BL-17, BL-18, BL-19, BL-20, BL-21, BL-22, BL-4, BL-5, BL-6, BL-7, BL-8, BL-9
     OD: OD-1, OD-10, OD-11, OD-12, OD-13, OD-14, OD-15, OD-16, OD-17, OD-18, OD-2, OD-3, OD-4, OD-5, OD-6, OD-7, OD-8, OD-9
  ids issued in BOTH pairs (collisions): 36
     BL-1, BL-4, BL-5, BL-6, BL-7, BL-8, BL-9, BL-11, BL-13, BL-14, BL-15, BL-16, BL-17, BL-18, BL-19, BL-20, BL-21, BL-22, OD-1, OD-2, OD-3, OD-4, OD-5, OD-6, OD-7, OD-8, OD-9, OD-10, OD-11, OD-12, OD-13, OD-14, OD-15, OD-16, OD-17, OD-18
  local-pair only: 9  -> BL-2, BL-3, BL-10, BL-12, BL-23, OD-19, OD-20, OD-21, OD-22
  web-pair   only: 0  -> (none)

== distinct BL/OD ids per run-lane pair [run lanes local/web only] ==
  pair=local  distinct= 45  BL= 23  OD= 22
     BL: BL-1, BL-10, BL-11, BL-12, BL-13, BL-14, BL-15, BL-16, BL-17, BL-18, BL-19, BL-2, BL-20, BL-21, BL-22, BL-23, BL-3, BL-4, BL-5, BL-6, BL-7, BL-8, BL-9
     OD: OD-1, OD-10, OD-11, OD-12, OD-13, OD-14, OD-15, OD-16, OD-17, OD-18, OD-19, OD-2, OD-20, OD-21, OD-22, OD-3, OD-4, OD-5, OD-6, OD-7, OD-8, OD-9
  pair=web    distinct= 35  BL= 17  OD= 18
     BL: BL-11, BL-13, BL-14, BL-15, BL-16, BL-17, BL-18, BL-19, BL-20, BL-21, BL-22, BL-4, BL-5, BL-6, BL-7, BL-8, BL-9
     OD: OD-1, OD-10, OD-11, OD-12, OD-13, OD-14, OD-15, OD-16, OD-17, OD-18, OD-2, OD-3, OD-4, OD-5, OD-6, OD-7, OD-8, OD-9
  ids issued in BOTH pairs (collisions): 35
     BL-4, BL-5, BL-6, BL-7, BL-8, BL-9, BL-11, BL-13, BL-14, BL-15, BL-16, BL-17, BL-18, BL-19, BL-20, BL-21, BL-22, OD-1, OD-2, OD-3, OD-4, OD-5, OD-6, OD-7, OD-8, OD-9, OD-10, OD-11, OD-12, OD-13, OD-14, OD-15, OD-16, OD-17, OD-18
  local-pair only: 10  -> BL-1, BL-2, BL-3, BL-10, BL-12, BL-23, OD-19, OD-20, OD-21, OD-22
  web-pair   only: 0  -> (none)

== window construction ==
mobo records with round == null : 616 of 616  (per-round windows are not constructible for mobo)
  W1 envelope pair=local: 2026-08-20T08:26:20+00:00 .. 2026-08-24T08:58:42+00:00  (n=372)
  W1 envelope pair=web  : 2026-08-20T08:24:10+00:00 .. 2026-08-20T16:29:04+00:00  (n=244)
  W1' run-lane-only lane=local: 2026-08-20T08:28:50+00:00 .. 2026-08-20T13:51:03+00:00  (n=287)
  W1' run-lane-only lane=web  : 2026-08-20T08:24:10+00:00 .. 2026-08-20T16:15:00+00:00  (n=177)
  W2 local run 20260820T085531Z: 2026-08-20T08:55:31+00:00 .. 2026-08-20T09:24:57+00:00 (local-0006 -> local-0046, tier recorded)
  W2 local run 20260820T102917Z: 2026-08-20T10:29:17+00:00 .. 2026-08-20T11:08:20+00:00 (local-0053 -> local-0104, tier recorded)
  W2 local run 20260820T112543Z: 2026-08-20T11:25:43+00:00 .. 2026-08-20T13:49:30+00:00 (local-0110 -> local-0285, tier recorded)
  W2 web: run/web landed no 20260820T* run directory and no machine log (mobo coverage.md) -> no run segmentation; web window = its envelope.

== mutually-active windows ==
  M1 (pair envelopes)     : 2026-08-20T08:26:20+00:00 .. 2026-08-20T16:29:04+00:00  (28964 s)
  M1' (run-lanes only)    : 2026-08-20T08:28:50+00:00 .. 2026-08-20T13:51:03+00:00  (19333 s)
  M2 local-run 20260820T085531Z x web envelope: 2026-08-20T08:55:31+00:00 .. 2026-08-20T09:24:57+00:00 (1766 s)
  M2 local-run 20260820T102917Z x web envelope: 2026-08-20T10:29:17+00:00 .. 2026-08-20T11:08:20+00:00 (2343 s)
  M2 local-run 20260820T112543Z x web envelope: 2026-08-20T11:25:43+00:00 .. 2026-08-20T13:49:30+00:00 (8627 s)

==============================================================================
== COLLISION TIMING TEST [all mobo lanes, harness pairing] ==
id      first@local           first@web             both_M1  both_M2      d(s) 1st_issuer  other_active_at_1st  1st_lane_active_at_2nd
--------------------------------------------------------------------------------------------------------------------------------------
BL-1    2026-08-20T09:01:17+00:00 2026-08-20T16:29:04+00:00 True     False       26867 local                      True                   False
BL-4    2026-08-20T09:25:04+00:00 2026-08-20T15:31:33+00:00 True     False       21989 local                      True                   False
BL-5    2026-08-20T09:25:04+00:00 2026-08-20T13:33:27+00:00 True     False       14903 local                      True                    True
BL-6    2026-08-20T09:25:04+00:00 2026-08-20T15:31:33+00:00 True     False       21989 local                      True                   False
BL-7    2026-08-20T09:25:04+00:00 2026-08-20T13:11:13+00:00 True     False       13569 local                      True                    True
BL-8    2026-08-20T09:07:04+00:00 2026-08-20T10:38:41+00:00 True     True         5497 local                      True                    True
BL-9    2026-08-20T09:25:04+00:00 2026-08-20T10:46:34+00:00 True     False        4890 local                      True                    True
BL-11   2026-08-20T09:25:04+00:00 2026-08-20T12:57:02+00:00 True     False       12718 local                      True                    True
BL-13   2026-08-20T09:01:17+00:00 2026-08-20T09:38:04+00:00 True     False        2207 local                      True                    True
BL-14   2026-08-20T09:01:17+00:00 2026-08-20T08:29:00+00:00 True     False       -1937 web                        True                    True
BL-15   2026-08-20T08:48:54+00:00 2026-08-20T10:38:41+00:00 True     False        6587 local                      True                    True
BL-16   2026-08-20T09:07:04+00:00 2026-08-20T10:54:38+00:00 True     True         6454 local                      True                    True
BL-17   2026-08-20T10:29:05+00:00 2026-08-20T11:34:36+00:00 True     False        3931 local                      True                    True
BL-18   2026-08-20T10:58:38+00:00 2026-08-20T13:11:13+00:00 True     True         7955 local                      True                    True
BL-19   2026-08-20T12:04:00+00:00 2026-08-20T13:33:27+00:00 True     True         5367 local                      True                    True
BL-20   2026-08-20T12:39:38+00:00 2026-08-20T15:24:29+00:00 True     False        9891 local                      True                   False
BL-21   2026-08-20T12:39:38+00:00 2026-08-20T15:24:29+00:00 True     False        9891 local                      True                   False
BL-22   2026-08-20T12:52:55+00:00 2026-08-20T15:24:29+00:00 True     False        9094 local                      True                   False
OD-1    2026-08-20T09:01:17+00:00 2026-08-20T12:46:42+00:00 True     True        13525 local                      True                    True
OD-2    2026-08-20T09:01:17+00:00 2026-08-20T12:46:42+00:00 True     True        13525 local                      True                    True
OD-3    2026-08-20T09:01:17+00:00 2026-08-20T12:46:42+00:00 True     True        13525 local                      True                    True
OD-4    2026-08-20T09:01:17+00:00 2026-08-20T10:30:28+00:00 True     True         5351 local                      True                    True
OD-5    2026-08-20T09:01:17+00:00 2026-08-20T08:56:00+00:00 True     True         -317 web                        True                    True
OD-6    2026-08-20T09:01:17+00:00 2026-08-20T10:34:00+00:00 True     True         5563 local                      True                    True
OD-7    2026-08-20T09:01:17+00:00 2026-08-20T10:34:00+00:00 True     True         5563 local                      True                    True
OD-8    2026-08-20T09:01:17+00:00 2026-08-20T10:34:00+00:00 True     True         5563 local                      True                    True
OD-9    2026-08-20T09:01:17+00:00 2026-08-20T10:34:00+00:00 True     True         5563 local                      True                    True
OD-10   2026-08-20T09:01:17+00:00 2026-08-20T10:34:00+00:00 True     True         5563 local                      True                    True
OD-11   2026-08-20T09:01:17+00:00 2026-08-20T10:34:00+00:00 True     True         5563 local                      True                    True
OD-12   2026-08-20T09:01:17+00:00 2026-08-20T10:54:38+00:00 True     True         6801 local                      True                    True
OD-13   2026-08-20T09:01:17+00:00 2026-08-20T08:56:00+00:00 True     True         -317 web                        True                    True
OD-14   2026-08-20T09:01:17+00:00 2026-08-20T10:46:34+00:00 True     True         6317 local                      True                    True
OD-15   2026-08-20T09:15:51+00:00 2026-08-20T11:03:12+00:00 True     True         6441 local                      True                    True
OD-16   2026-08-20T10:44:30+00:00 2026-08-20T12:42:45+00:00 True     True         7095 local                      True                    True
OD-17   2026-08-20T11:06:32+00:00 2026-08-20T13:17:18+00:00 True     True         7846 local                      True                    True
OD-18   2026-08-20T12:09:51+00:00 2026-08-20T13:40:25+00:00 True     True         5434 local                      True                    True

collided ids                                     : 36
both first-issuances inside M1 (pair envelopes)  : 36/36 (100.0%)
both first-issuances inside a M2 window          : 22/36 (61.1%)
other lane inside its envelope at 1st issuance   : 36/36
ids first issued while ONLY one lane was active  : 0/36
second issuance inside first lane's active span  : 30/36
collided ids with issuances in NON-overlapping windows (M1): 0
collided ids with issuances in NON-overlapping windows (M2): 14

-- per-collided-id first-issuance provenance [all mobo lanes, harness pairing] --
BL-1:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=27)
   web-pair   first: 2026-08-20T16:29:04+00:00  event=ledger-web-0066 lane=ledger-web tier=derived precision=second id_source=diff  (n_refs=2)
BL-4:
   local-pair first: 2026-08-20T09:25:04+00:00  event=local-0047 lane=local tier=derived precision=second id_source=diff  (n_refs=10)
   web-pair   first: 2026-08-20T15:31:33+00:00  event=web-0166 lane=web tier=derived precision=second id_source=diff  (n_refs=2)
BL-5:
   local-pair first: 2026-08-20T09:25:04+00:00  event=local-0047 lane=local tier=derived precision=second id_source=diff  (n_refs=14)
   web-pair   first: 2026-08-20T13:33:27+00:00  event=web-0151 lane=web tier=derived precision=second id_source=diff  (n_refs=11)
BL-6:
   local-pair first: 2026-08-20T09:25:04+00:00  event=local-0047 lane=local tier=derived precision=second id_source=diff  (n_refs=10)
   web-pair   first: 2026-08-20T15:31:33+00:00  event=web-0166 lane=web tier=derived precision=second id_source=diff  (n_refs=2)
BL-7:
   local-pair first: 2026-08-20T09:25:04+00:00  event=local-0047 lane=local tier=derived precision=second id_source=diff  (n_refs=10)
   web-pair   first: 2026-08-20T13:11:13+00:00  event=web-0138 lane=web tier=derived precision=second id_source=diff  (n_refs=7)
BL-8:
   local-pair first: 2026-08-20T09:07:04+00:00  event=local-0021 lane=local tier=derived precision=second id_source=diff  (n_refs=18)
   web-pair   first: 2026-08-20T10:38:41+00:00  event=web-0065 lane=web tier=derived precision=second id_source=diff  (n_refs=25)
BL-9:
   local-pair first: 2026-08-20T09:25:04+00:00  event=local-0047 lane=local tier=derived precision=second id_source=diff  (n_refs=12)
   web-pair   first: 2026-08-20T10:46:34+00:00  event=web-0075 lane=web tier=derived precision=second id_source=diff  (n_refs=14)
BL-11:
   local-pair first: 2026-08-20T09:25:04+00:00  event=local-0047 lane=local tier=derived precision=second id_source=diff  (n_refs=10)
   web-pair   first: 2026-08-20T12:57:02+00:00  event=web-0129 lane=web tier=derived precision=second id_source=diff  (n_refs=6)
BL-13:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=10)
   web-pair   first: 2026-08-20T09:38:04+00:00  event=web-0038 lane=web tier=reconstructed precision=second id_source=body  (n_refs=2)
BL-14:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=subject  (n_refs=11)
   web-pair   first: 2026-08-20T08:29:00+00:00  event=web-0011 lane=web tier=reconstructed precision=minute id_source=body  (n_refs=21)
BL-15:
   local-pair first: 2026-08-20T08:48:54+00:00  event=local-0002 lane=local tier=derived precision=second id_source=subject  (n_refs=17)
   web-pair   first: 2026-08-20T10:38:41+00:00  event=web-0065 lane=web tier=derived precision=second id_source=subject  (n_refs=38)
BL-16:
   local-pair first: 2026-08-20T09:07:04+00:00  event=local-0021 lane=local tier=derived precision=second id_source=subject  (n_refs=21)
   web-pair   first: 2026-08-20T10:54:38+00:00  event=web-0084 lane=web tier=derived precision=second id_source=diff  (n_refs=28)
BL-17:
   local-pair first: 2026-08-20T10:29:05+00:00  event=ledger-local-0052 lane=ledger-local tier=derived precision=second id_source=diff  (n_refs=15)
   web-pair   first: 2026-08-20T11:34:36+00:00  event=web-0111 lane=web tier=derived precision=second id_source=diff  (n_refs=20)
BL-18:
   local-pair first: 2026-08-20T10:58:38+00:00  event=local-0087 lane=local tier=derived precision=second id_source=diff  (n_refs=9)
   web-pair   first: 2026-08-20T13:11:13+00:00  event=web-0138 lane=web tier=derived precision=second id_source=diff  (n_refs=14)
BL-19:
   local-pair first: 2026-08-20T12:04:00+00:00  event=local-0144 lane=local tier=derived precision=second id_source=diff  (n_refs=8)
   web-pair   first: 2026-08-20T13:33:27+00:00  event=web-0151 lane=web tier=derived precision=second id_source=diff  (n_refs=17)
BL-20:
   local-pair first: 2026-08-20T12:39:38+00:00  event=local-0182 lane=local tier=derived precision=second id_source=diff  (n_refs=13)
   web-pair   first: 2026-08-20T15:24:29+00:00  event=ledger-web-0063 lane=ledger-web tier=reconstructed precision=derived id_source=body  (n_refs=13)
BL-21:
   local-pair first: 2026-08-20T12:39:38+00:00  event=local-0182 lane=local tier=derived precision=second id_source=diff  (n_refs=14)
   web-pair   first: 2026-08-20T15:24:29+00:00  event=ledger-web-0063 lane=ledger-web tier=reconstructed precision=derived id_source=body  (n_refs=12)
BL-22:
   local-pair first: 2026-08-20T12:52:55+00:00  event=local-0206 lane=local tier=derived precision=second id_source=subject  (n_refs=10)
   web-pair   first: 2026-08-20T15:24:29+00:00  event=ledger-web-0063 lane=ledger-web tier=reconstructed precision=derived id_source=body  (n_refs=12)
OD-1:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=23)
   web-pair   first: 2026-08-20T12:46:42+00:00  event=web-0125 lane=web tier=reconstructed precision=second id_source=body  (n_refs=2)
OD-2:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=23)
   web-pair   first: 2026-08-20T12:46:42+00:00  event=web-0125 lane=web tier=reconstructed precision=second id_source=body  (n_refs=2)
OD-3:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=23)
   web-pair   first: 2026-08-20T12:46:42+00:00  event=web-0125 lane=web tier=reconstructed precision=second id_source=body  (n_refs=2)
OD-4:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=25)
   web-pair   first: 2026-08-20T10:30:28+00:00  event=web-0054 lane=web tier=derived precision=second id_source=diff  (n_refs=7)
OD-5:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=subject  (n_refs=34)
   web-pair   first: 2026-08-20T08:56:00+00:00  event=web-0020 lane=web tier=reconstructed precision=minute id_source=body  (n_refs=14)
OD-6:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=37)
   web-pair   first: 2026-08-20T10:34:00+00:00  event=web-0064 lane=web tier=reconstructed precision=minute id_source=body  (n_refs=51)
OD-7:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=30)
   web-pair   first: 2026-08-20T10:34:00+00:00  event=web-0064 lane=web tier=reconstructed precision=minute id_source=body  (n_refs=42)
OD-8:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=32)
   web-pair   first: 2026-08-20T10:34:00+00:00  event=web-0064 lane=web tier=reconstructed precision=minute id_source=body  (n_refs=33)
OD-9:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=32)
   web-pair   first: 2026-08-20T10:34:00+00:00  event=web-0064 lane=web tier=reconstructed precision=minute id_source=body  (n_refs=33)
OD-10:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=33)
   web-pair   first: 2026-08-20T10:34:00+00:00  event=web-0064 lane=web tier=reconstructed precision=minute id_source=body  (n_refs=42)
OD-11:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=38)
   web-pair   first: 2026-08-20T10:34:00+00:00  event=web-0064 lane=web tier=reconstructed precision=minute id_source=body  (n_refs=46)
OD-12:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=38)
   web-pair   first: 2026-08-20T10:54:38+00:00  event=web-0084 lane=web tier=derived precision=second id_source=diff  (n_refs=20)
OD-13:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=subject  (n_refs=34)
   web-pair   first: 2026-08-20T08:56:00+00:00  event=web-0020 lane=web tier=reconstructed precision=minute id_source=body  (n_refs=20)
OD-14:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=subject  (n_refs=24)
   web-pair   first: 2026-08-20T10:46:34+00:00  event=web-0075 lane=web tier=derived precision=second id_source=subject  (n_refs=37)
OD-15:
   local-pair first: 2026-08-20T09:15:51+00:00  event=local-0031 lane=local tier=derived precision=second id_source=subject  (n_refs=29)
   web-pair   first: 2026-08-20T11:03:12+00:00  event=web-0095 lane=web tier=derived precision=second id_source=subject  (n_refs=22)
OD-16:
   local-pair first: 2026-08-20T10:44:30+00:00  event=local-0073 lane=local tier=derived precision=second id_source=subject  (n_refs=20)
   web-pair   first: 2026-08-20T12:42:45+00:00  event=web-0121 lane=web tier=derived precision=second id_source=subject  (n_refs=15)
OD-17:
   local-pair first: 2026-08-20T11:06:32+00:00  event=local-0099 lane=local tier=derived precision=second id_source=subject  (n_refs=16)
   web-pair   first: 2026-08-20T13:17:18+00:00  event=web-0145 lane=web tier=derived precision=second id_source=subject  (n_refs=10)
OD-18:
   local-pair first: 2026-08-20T12:09:51+00:00  event=local-0158 lane=local tier=derived precision=second id_source=subject  (n_refs=12)
   web-pair   first: 2026-08-20T13:40:25+00:00  event=web-0157 lane=web tier=derived precision=second id_source=subject  (n_refs=10)

==============================================================================
== COLLISION TIMING TEST [run lanes local/web only] ==
id      first@local           first@web             both_M1  both_M2      d(s) 1st_issuer  other_active_at_1st  1st_lane_active_at_2nd
--------------------------------------------------------------------------------------------------------------------------------------
BL-4    2026-08-20T09:25:04+00:00 2026-08-20T15:31:33+00:00 False    False       21989 local                      True                   False
BL-5    2026-08-20T09:25:04+00:00 2026-08-20T13:33:27+00:00 True     False       14903 local                      True                    True
BL-6    2026-08-20T09:25:04+00:00 2026-08-20T15:31:33+00:00 False    False       21989 local                      True                   False
BL-7    2026-08-20T09:25:04+00:00 2026-08-20T13:11:13+00:00 True     False       13569 local                      True                    True
BL-8    2026-08-20T09:07:04+00:00 2026-08-20T10:38:41+00:00 True     True         5497 local                      True                    True
BL-9    2026-08-20T09:25:04+00:00 2026-08-20T10:46:34+00:00 True     False        4890 local                      True                    True
BL-11   2026-08-20T09:25:04+00:00 2026-08-20T12:57:02+00:00 True     False       12718 local                      True                    True
BL-13   2026-08-20T09:01:17+00:00 2026-08-20T09:38:04+00:00 True     False        2207 local                      True                    True
BL-14   2026-08-20T09:01:17+00:00 2026-08-20T08:29:00+00:00 True     False       -1937 web                        True                    True
BL-15   2026-08-20T08:48:54+00:00 2026-08-20T10:38:41+00:00 True     False        6587 local                      True                    True
BL-16   2026-08-20T09:07:04+00:00 2026-08-20T10:54:38+00:00 True     True         6454 local                      True                    True
BL-17   2026-08-20T10:36:59+00:00 2026-08-20T11:34:36+00:00 True     True         3457 local                      True                    True
BL-18   2026-08-20T10:58:38+00:00 2026-08-20T13:11:13+00:00 True     True         7955 local                      True                    True
BL-19   2026-08-20T12:04:00+00:00 2026-08-20T13:33:27+00:00 True     True         5367 local                      True                    True
BL-20   2026-08-20T12:39:38+00:00 2026-08-20T15:43:41+00:00 False    False       11043 local                      True                   False
BL-21   2026-08-20T12:39:38+00:00 2026-08-20T15:43:41+00:00 False    False       11043 local                      True                   False
BL-22   2026-08-20T12:52:55+00:00 2026-08-20T15:43:41+00:00 False    False       10246 local                      True                   False
OD-1    2026-08-20T09:01:17+00:00 2026-08-20T12:46:42+00:00 True     True        13525 local                      True                    True
OD-2    2026-08-20T09:01:17+00:00 2026-08-20T12:46:42+00:00 True     True        13525 local                      True                    True
OD-3    2026-08-20T09:01:17+00:00 2026-08-20T12:46:42+00:00 True     True        13525 local                      True                    True
OD-4    2026-08-20T09:01:17+00:00 2026-08-20T10:30:28+00:00 True     True         5351 local                      True                    True
OD-5    2026-08-20T09:01:17+00:00 2026-08-20T08:56:00+00:00 True     True         -317 web                        True                    True
OD-6    2026-08-20T09:01:17+00:00 2026-08-20T10:34:00+00:00 True     True         5563 local                      True                    True
OD-7    2026-08-20T09:01:17+00:00 2026-08-20T10:34:00+00:00 True     True         5563 local                      True                    True
OD-8    2026-08-20T09:01:17+00:00 2026-08-20T10:34:00+00:00 True     True         5563 local                      True                    True
OD-9    2026-08-20T09:01:17+00:00 2026-08-20T10:34:00+00:00 True     True         5563 local                      True                    True
OD-10   2026-08-20T09:01:17+00:00 2026-08-20T10:34:00+00:00 True     True         5563 local                      True                    True
OD-11   2026-08-20T09:01:17+00:00 2026-08-20T10:34:00+00:00 True     True         5563 local                      True                    True
OD-12   2026-08-20T09:01:17+00:00 2026-08-20T10:54:38+00:00 True     True         6801 local                      True                    True
OD-13   2026-08-20T09:01:17+00:00 2026-08-20T08:56:00+00:00 True     True         -317 web                        True                    True
OD-14   2026-08-20T09:01:17+00:00 2026-08-20T10:46:34+00:00 True     True         6317 local                      True                    True
OD-15   2026-08-20T09:15:51+00:00 2026-08-20T11:03:12+00:00 True     True         6441 local                      True                    True
OD-16   2026-08-20T10:44:30+00:00 2026-08-20T12:42:45+00:00 True     True         7095 local                      True                    True
OD-17   2026-08-20T11:06:32+00:00 2026-08-20T13:17:18+00:00 True     True         7846 local                      True                    True
OD-18   2026-08-20T12:09:51+00:00 2026-08-20T13:40:25+00:00 True     True         5434 local                      True                    True

collided ids                                     : 35
both first-issuances inside M1 (pair envelopes)  : 30/35 (85.7%)
both first-issuances inside a M2 window          : 23/35 (65.7%)
other lane inside its envelope at 1st issuance   : 35/35
ids first issued while ONLY one lane was active  : 0/35
second issuance inside first lane's active span  : 30/35
collided ids with issuances in NON-overlapping windows (M1): 5
collided ids with issuances in NON-overlapping windows (M2): 12

-- per-collided-id first-issuance provenance [run lanes local/web only] --
BL-4:
   local-pair first: 2026-08-20T09:25:04+00:00  event=local-0047 lane=local tier=derived precision=second id_source=diff  (n_refs=10)
   web-pair   first: 2026-08-20T15:31:33+00:00  event=web-0166 lane=web tier=derived precision=second id_source=diff  (n_refs=2)
BL-5:
   local-pair first: 2026-08-20T09:25:04+00:00  event=local-0047 lane=local tier=derived precision=second id_source=diff  (n_refs=14)
   web-pair   first: 2026-08-20T13:33:27+00:00  event=web-0151 lane=web tier=derived precision=second id_source=diff  (n_refs=10)
BL-6:
   local-pair first: 2026-08-20T09:25:04+00:00  event=local-0047 lane=local tier=derived precision=second id_source=diff  (n_refs=10)
   web-pair   first: 2026-08-20T15:31:33+00:00  event=web-0166 lane=web tier=derived precision=second id_source=diff  (n_refs=2)
BL-7:
   local-pair first: 2026-08-20T09:25:04+00:00  event=local-0047 lane=local tier=derived precision=second id_source=diff  (n_refs=10)
   web-pair   first: 2026-08-20T13:11:13+00:00  event=web-0138 lane=web tier=derived precision=second id_source=diff  (n_refs=6)
BL-8:
   local-pair first: 2026-08-20T09:07:04+00:00  event=local-0021 lane=local tier=derived precision=second id_source=diff  (n_refs=17)
   web-pair   first: 2026-08-20T10:38:41+00:00  event=web-0065 lane=web tier=derived precision=second id_source=diff  (n_refs=21)
BL-9:
   local-pair first: 2026-08-20T09:25:04+00:00  event=local-0047 lane=local tier=derived precision=second id_source=diff  (n_refs=12)
   web-pair   first: 2026-08-20T10:46:34+00:00  event=web-0075 lane=web tier=derived precision=second id_source=diff  (n_refs=13)
BL-11:
   local-pair first: 2026-08-20T09:25:04+00:00  event=local-0047 lane=local tier=derived precision=second id_source=diff  (n_refs=10)
   web-pair   first: 2026-08-20T12:57:02+00:00  event=web-0129 lane=web tier=derived precision=second id_source=diff  (n_refs=5)
BL-13:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=10)
   web-pair   first: 2026-08-20T09:38:04+00:00  event=web-0038 lane=web tier=reconstructed precision=second id_source=body  (n_refs=1)
BL-14:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=subject  (n_refs=11)
   web-pair   first: 2026-08-20T08:29:00+00:00  event=web-0011 lane=web tier=reconstructed precision=minute id_source=body  (n_refs=12)
BL-15:
   local-pair first: 2026-08-20T08:48:54+00:00  event=local-0002 lane=local tier=derived precision=second id_source=subject  (n_refs=13)
   web-pair   first: 2026-08-20T10:38:41+00:00  event=web-0065 lane=web tier=derived precision=second id_source=subject  (n_refs=21)
BL-16:
   local-pair first: 2026-08-20T09:07:04+00:00  event=local-0021 lane=local tier=derived precision=second id_source=subject  (n_refs=14)
   web-pair   first: 2026-08-20T10:54:38+00:00  event=web-0084 lane=web tier=derived precision=second id_source=diff  (n_refs=17)
BL-17:
   local-pair first: 2026-08-20T10:36:59+00:00  event=local-0059 lane=local tier=derived precision=second id_source=diff  (n_refs=11)
   web-pair   first: 2026-08-20T11:34:36+00:00  event=web-0111 lane=web tier=derived precision=second id_source=diff  (n_refs=13)
BL-18:
   local-pair first: 2026-08-20T10:58:38+00:00  event=local-0087 lane=local tier=derived precision=second id_source=diff  (n_refs=9)
   web-pair   first: 2026-08-20T13:11:13+00:00  event=web-0138 lane=web tier=derived precision=second id_source=diff  (n_refs=11)
BL-19:
   local-pair first: 2026-08-20T12:04:00+00:00  event=local-0144 lane=local tier=derived precision=second id_source=diff  (n_refs=8)
   web-pair   first: 2026-08-20T13:33:27+00:00  event=web-0151 lane=web tier=derived precision=second id_source=diff  (n_refs=11)
BL-20:
   local-pair first: 2026-08-20T12:39:38+00:00  event=local-0182 lane=local tier=derived precision=second id_source=diff  (n_refs=13)
   web-pair   first: 2026-08-20T15:43:41+00:00  event=web-0172 lane=web tier=derived precision=second id_source=subject  (n_refs=8)
BL-21:
   local-pair first: 2026-08-20T12:39:38+00:00  event=local-0182 lane=local tier=derived precision=second id_source=diff  (n_refs=14)
   web-pair   first: 2026-08-20T15:43:41+00:00  event=web-0172 lane=web tier=derived precision=second id_source=subject  (n_refs=8)
BL-22:
   local-pair first: 2026-08-20T12:52:55+00:00  event=local-0206 lane=local tier=derived precision=second id_source=subject  (n_refs=10)
   web-pair   first: 2026-08-20T15:43:41+00:00  event=web-0172 lane=web tier=derived precision=second id_source=subject  (n_refs=8)
OD-1:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=23)
   web-pair   first: 2026-08-20T12:46:42+00:00  event=web-0125 lane=web tier=reconstructed precision=second id_source=body  (n_refs=1)
OD-2:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=23)
   web-pair   first: 2026-08-20T12:46:42+00:00  event=web-0125 lane=web tier=reconstructed precision=second id_source=body  (n_refs=1)
OD-3:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=23)
   web-pair   first: 2026-08-20T12:46:42+00:00  event=web-0125 lane=web tier=reconstructed precision=second id_source=body  (n_refs=1)
OD-4:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=25)
   web-pair   first: 2026-08-20T10:30:28+00:00  event=web-0054 lane=web tier=derived precision=second id_source=diff  (n_refs=5)
OD-5:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=subject  (n_refs=34)
   web-pair   first: 2026-08-20T08:56:00+00:00  event=web-0020 lane=web tier=reconstructed precision=minute id_source=body  (n_refs=9)
OD-6:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=33)
   web-pair   first: 2026-08-20T10:34:00+00:00  event=web-0064 lane=web tier=reconstructed precision=minute id_source=body  (n_refs=36)
OD-7:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=29)
   web-pair   first: 2026-08-20T10:34:00+00:00  event=web-0064 lane=web tier=reconstructed precision=minute id_source=body  (n_refs=26)
OD-8:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=31)
   web-pair   first: 2026-08-20T10:34:00+00:00  event=web-0064 lane=web tier=reconstructed precision=minute id_source=body  (n_refs=20)
OD-9:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=31)
   web-pair   first: 2026-08-20T10:34:00+00:00  event=web-0064 lane=web tier=reconstructed precision=minute id_source=body  (n_refs=21)
OD-10:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=33)
   web-pair   first: 2026-08-20T10:34:00+00:00  event=web-0064 lane=web tier=reconstructed precision=minute id_source=body  (n_refs=31)
OD-11:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=37)
   web-pair   first: 2026-08-20T10:34:00+00:00  event=web-0064 lane=web tier=reconstructed precision=minute id_source=body  (n_refs=35)
OD-12:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=diff  (n_refs=37)
   web-pair   first: 2026-08-20T10:54:38+00:00  event=web-0084 lane=web tier=derived precision=second id_source=diff  (n_refs=19)
OD-13:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=subject  (n_refs=32)
   web-pair   first: 2026-08-20T08:56:00+00:00  event=web-0020 lane=web tier=reconstructed precision=minute id_source=body  (n_refs=12)
OD-14:
   local-pair first: 2026-08-20T09:01:17+00:00  event=local-0011 lane=local tier=derived precision=second id_source=subject  (n_refs=24)
   web-pair   first: 2026-08-20T10:46:34+00:00  event=web-0075 lane=web tier=derived precision=second id_source=subject  (n_refs=28)
OD-15:
   local-pair first: 2026-08-20T09:15:51+00:00  event=local-0031 lane=local tier=derived precision=second id_source=subject  (n_refs=27)
   web-pair   first: 2026-08-20T11:03:12+00:00  event=web-0095 lane=web tier=derived precision=second id_source=subject  (n_refs=18)
OD-16:
   local-pair first: 2026-08-20T10:44:30+00:00  event=local-0073 lane=local tier=derived precision=second id_source=subject  (n_refs=20)
   web-pair   first: 2026-08-20T12:42:45+00:00  event=web-0121 lane=web tier=derived precision=second id_source=subject  (n_refs=12)
OD-17:
   local-pair first: 2026-08-20T11:06:32+00:00  event=local-0099 lane=local tier=derived precision=second id_source=subject  (n_refs=16)
   web-pair   first: 2026-08-20T13:17:18+00:00  event=web-0145 lane=web tier=derived precision=second id_source=subject  (n_refs=8)
OD-18:
   local-pair first: 2026-08-20T12:09:51+00:00  event=local-0158 lane=local tier=derived precision=second id_source=subject  (n_refs=12)
   web-pair   first: 2026-08-20T13:40:25+00:00  event=web-0157 lane=web tier=derived precision=second id_source=subject  (n_refs=7)

== cross-reference against extracted/mobo/collision-check.md ==
  collision-check OD text-differs (6): OD-13, OD-14, OD-15, OD-16, OD-17, OD-18
  collision-check BL text-differs (9): BL-13, BL-15, BL-16, BL-17, BL-18, BL-19, BL-20, BL-21, BL-22
  of which BL subject-divergences (8): BL-15, BL-16, BL-17, BL-18, BL-19, BL-20, BL-21, BL-22
  OD subject-divergent: 6/6 present in this query's collided set
  BL subject-divergent: 8/8 present in this query's collided set
  collided here but NOT text-divergent in collision-check.md: 21 -> BL-1, BL-4, BL-5, BL-6, BL-7, BL-8, BL-9, BL-11, BL-14, OD-1, OD-2, OD-3, OD-4, OD-5, OD-6, OD-7, OD-8, OD-9, OD-10, OD-11, OD-12

== tier / precision composition of the first-issuance events used ==
  pair=local first-issuance tiers={'derived': 36} precision={'second': 36}
  pair=web   first-issuance tiers={'derived': 20, 'reconstructed': 16} precision={'second': 24, 'minute': 9, 'derived': 3}

== tier sensitivity: web first-issuance from derived-tier events only ==
  collided ids on derived tier only: 36
     BL-1, BL-4, BL-5, BL-6, BL-7, BL-8, BL-9, BL-11, BL-13, BL-14, BL-15, BL-16, BL-17, BL-18, BL-19, BL-20, BL-21, BL-22, OD-1, OD-2, OD-3, OD-4, OD-5, OD-6, OD-7, OD-8, OD-9, OD-10, OD-11, OD-12, OD-13, OD-14, OD-15, OD-16, OD-17, OD-18
  both first-issuances inside M1' (run-lane envelopes): 30/36 (83.3%)
  both first-issuances inside a M2 window             : 22/36 (61.1%)
  drift note: preflight-calibration.md measures ledger-vs-machine drift of +194 s / +228 s / +5841 s on the three mobo runs; every reconstructed web timestamp above carries that order of uncertainty.

== PROVENANCE ==
provenance: in=1650 out=1650 dropped=0 (harness.load(): events_unified.jsonl, no filter)
provenance: in=1650 out=616 dropped=1034 (repo == "mobo" (Q11 is mobo-only))
provenance: in=616 out=314 dropped=302 (mobo rows carrying >=1 id (ids_referenced nonempty))
provenance: in=3366 out=3366 dropped=0 (id-reference rows expanded via harness.ids_for_detailed())
provenance: in=3366 out=1501 dropped=1865 (family in ('BL', 'OD') (Q11 reads BL-/OD- prefixes only))
provenance: in=1501 out=1275 dropped=226 (sensitivity variant: lane in ("local","web") only (drops ledger-local / ledger-web / runner references))
provenance: in=616 out=198 dropped=418 (tier sensitivity: mobo rows of tier derived only (web prose-derived reconstructed rows excluded from the web issuance times))
```

---

## 6. Provenance lines (`harness.dump_provenance()`)

```
provenance: in=1650 out=1650 dropped=0 (harness.load(): events_unified.jsonl, no filter)
provenance: in=1650 out=616 dropped=1034 (repo == "mobo" (Q11 is mobo-only))
provenance: in=616 out=314 dropped=302 (mobo rows carrying >=1 id (ids_referenced nonempty))
provenance: in=3366 out=3366 dropped=0 (id-reference rows expanded via harness.ids_for_detailed())
provenance: in=3366 out=1501 dropped=1865 (family in ('BL', 'OD') (Q11 reads BL-/OD- prefixes only))
provenance: in=1501 out=1275 dropped=226 (sensitivity variant: lane in ("local","web") only (drops ledger-local / ledger-web / runner references))
provenance: in=616 out=198 dropped=418 (tier sensitivity: mobo rows of tier derived only (web prose-derived reconstructed rows excluded from the web issuance times))
```

---

## 7. Data-limit notes — what dropped out, and surviving n

| limit | how it bit |
| --- | --- |
| **id coverage ~34 % corpus-wide** | On mobo it is far better: **314 of 616** mobo records (51.0 %) carry ≥1 id; 302 dropped as `ids_referenced == []`. Per lane (preflight §"By (repo, lane)"): local 57/287 (19.9 %), web 130/177 (73.4 %), ledger-local 56/78, ledger-web 65/67, runner 6/7. |
| **the `recorded` tier is nearly id-blind** | Only 4 of 200 mobo `recorded` rows carry any id, so **no** first-issuance in this query rests on a `recorded` event. Every local-side first issuance is `derived` (commit metadata / worker logs); the `recorded` tier contributes only the three run-window boundaries (W2), which are the highest-quality timestamps in the whole computation. |
| **mobo web = reconstructed tier** | 16 of 36 web-side first issuances are `reconstructed`, 9 of them at **minute** precision and 3 at `derived` precision. Section 1 states the drift magnitude (+194 / +228 / +5841 s). Pass C removes them entirely and the M1′ figure moves 85.7 % → 83.3 %, the M2 figure stays 61.1 %. |
| **`round` null on all 616 mobo rows** | The plan's per-round windows are not constructible; W1/W2 substituted (section 0). This is a stated substitution, not a result. |
| **`run/web` has no machine log and no run directory** | The web lane cannot be segmented into runs at all, so M2 is asymmetric: local run windows × the whole web envelope. Any web-side "was the web lane *actually* running" question is unanswerable from this corpus. |
| **`run/web`'s history was reset mid-experiment** (`git checkout -B run/web origin/main` at 09:29Z) | Commit-derived web events begin at **10:26:14Z** while the reconstructed web timeline begins at **08:24:10Z**. Pass C's web envelope therefore starts ~2 h later than pass A's, which is why 6 ids move out of M1′ under the derived-only restriction. |
| **ESC ids do not resolve** | Not needed: this query reads BL/OD prefixes and issuance timestamps, never the register. 413 ESC references were dropped by the family filter along with 1452 others (R, F, V, S, RN). |
| **ledger lanes folded into run-lane pairs** | Pass A vs pass B is exactly this difference: 226 of 1501 BL/OD references come from `ledger-local` / `ledger-web` / `runner`. Dropping them removes BL-1 from the collided set (35 vs 36) and moves three web first-issuances later (BL-20/21/22: 15:24:29Z → 15:43:41Z) and one local first-issuance later (BL-17: 10:29:05Z → 10:36:59Z). |

### Surviving n per group

| group | n |
| --- | ---: |
| mobo records loaded | 616 |
| mobo records with ≥1 id | 314 |
| id references expanded (all families) | 3366 |
| id references, family BL/OD | 1501 |
| … of which from run lanes `local`/`web` only | 1275 |
| distinct BL/OD ids, pair `local` (pass A) | 45 (23 BL + 22 OD) |
| distinct BL/OD ids, pair `web` (pass A) | 36 (18 BL + 18 OD) |
| **collided (both pairs), pass A** | **36** |
| **collided, pass B (run lanes only)** | **35** |
| **collided, pass C (derived tier only)** | **36** |
| mobo rows of tier `derived` (pass C base) | 198 |

### Harness gaps encountered

`harness.py` has no window/interval helper and no accessor for the run-lane pair
of a *record* (only of an id key). Per the contract this was **not** patched:
the pair is read back off `harness.ids_for(record)[0]`, falling back to the
harness's own `_MOBO_LANE_PAIR` table, and all window arithmetic is done
downstream of `harness.load()` in this query's own code. No other gap was hit.
