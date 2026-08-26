#!/usr/bin/env python3
"""Q10 — mobo STEWARD pr_number yield by quartile of cumulative oracle_bytes_added (H008)."""

import sys, statistics, collections
sys.path.insert(0, "/home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/analysis")
import harness

print(f"HARNESS_VERSION = {harness.HARNESS_VERSION}")

rows = harness.load()
print(f"loaded {len(rows)} records")

# ---- 1. mobo only -------------------------------------------------------
mobo = [r for r in rows if r["repo"] == "mobo"]
print(harness.provenance(rows, mobo, "repo == 'mobo' (find_best_mobo)"))

# ---- 2. the oracle-prose axis: mobo ruling commits carrying bytes -------
bytes_rows = [r for r in mobo if r.get("oracle_bytes_added") is not None]
print(harness.provenance(mobo, bytes_rows,
                         "oracle_bytes_added is not null (mobo ruling commits)"))
bytes_ts_ok = [r for r in bytes_rows if harness.ts(r) is not None]
print(harness.provenance(bytes_rows, bytes_ts_ok,
                         "bytes-bearing rows with non-null timestamp_utc"))

print("\n--- oracle_bytes_added carriers (the x-axis increments) ---")
by_lane_bytes = collections.defaultdict(list)
for r in sorted(bytes_ts_ok, key=harness.ts):
    b = r["oracle_bytes_added"]["bytes_added"]
    by_lane_bytes[r["lane"]].append((harness.ts(r), b, r["event_id"]))
for lane in sorted(by_lane_bytes):
    tot = 0
    for t, b, eid in by_lane_bytes[lane]:
        tot += b
        print(f"  {lane:6s} {t:%H:%M:%S} {eid:12s} bytes_added={b:6d} cum={tot:6d}")
    print(f"  {lane:6s} TOTAL n={len(by_lane_bytes[lane])} cum_bytes={tot}")

def cum_bytes(lane_key, t):
    """Running sum of bytes_added in that lane at (and including) time t."""
    return sum(b for (bt, b, _) in by_lane_bytes.get(lane_key, []) if bt <= t)

# mobo lane pairing (harness._MOBO_LANE_PAIR): ledger lanes read their run
# lane's stream; bytes exist only on lanes 'local' and 'web'.
PAIR = dict(harness._MOBO_LANE_PAIR)

# ---- 3. STEWARD rows ----------------------------------------------------
steward = [r for r in mobo if r.get("phase") == "STEWARD"]
print(harness.provenance(mobo, steward, "phase == 'STEWARD'"))
steward_ts = [r for r in steward if harness.ts(r) is not None]
print(harness.provenance(steward, steward_ts,
                         "STEWARD rows with non-null timestamp_utc"))
print(f"\nSTEWARD rows dropped for null timestamp_utc: "
      f"{len(steward) - len(steward_ts)}")
print("STEWARD rows by (lane, event_class):")
for k, n in sorted(collections.Counter(
        (r["lane"], r.get("event_class")) for r in steward_ts).items()):
    print(f"  {k}: {n}")

# ---- 4. three dispatch definitions --------------------------------------
# D1 (primary, literal): a STEWARD dispatch event = event_class 'worker_dispatched'.
D1 = [r for r in steward_ts if r.get("event_class") == "worker_dispatched"]
print(harness.provenance(steward_ts, D1,
                         "D1: event_class == 'worker_dispatched' (literal dispatch row)"))

# D2 (widest): every STEWARD-phase row treated as a dispatch event.
D2 = list(steward_ts)
print(harness.provenance(steward_ts, D2, "D2: all STEWARD rows kept (no event_class filter)"))

# D3 (episode): each D1 row plus every later STEWARD row in the same lane up to
# the next D1 row in that lane; the episode counts as pr-bearing if ANY of its
# rows carries a non-null pr_number. Same n as D1, different y.
D3 = []
for lane in sorted({r["lane"] for r in D1}):
    lane_disp = sorted([r for r in D1 if r["lane"] == lane], key=harness.ts)
    lane_all = sorted([r for r in steward_ts if r["lane"] == lane], key=harness.ts)
    for i, d in enumerate(lane_disp):
        t0 = harness.ts(d)
        t1 = harness.ts(lane_disp[i + 1]) if i + 1 < len(lane_disp) else None
        members = [r for r in lane_all
                   if harness.ts(r) >= t0 and (t1 is None or harness.ts(r) < t1)]
        prs = [r.get("pr_number") for r in members if r.get("pr_number") is not None]
        D3.append({"lane": lane, "ts": t0, "event_id": d["event_id"],
                   "n_members": len(members),
                   "pr_number": prs[0] if prs else None})
print(harness.provenance(D1, D3, "D3: dispatch episodes built from D1 rows (1:1)"))

# ---- 5. quartile binning ------------------------------------------------
def q_bounds(vals):
    return statistics.quantiles(sorted(vals), n=4, method="inclusive")

def bin_by_value(v, b):
    if v <= b[0]:
        return 1
    if v <= b[1]:
        return 2
    if v <= b[2]:
        return 3
    return 4

def report(name, items):
    """items: list of dicts with keys lane, ts, event_id, pr_number."""
    print(f"\n{'='*72}\n{name}  (n={len(items)})\n{'='*72}")
    for it in items:
        it["cum"] = cum_bytes(PAIR.get(it["lane"], it["lane"]), it["ts"])
    items = sorted(items, key=lambda x: x["ts"])
    print(" # lane   time     event_id     cum_bytes  pr_number")
    for i, it in enumerate(items, 1):
        print(f"{i:2d} {it['lane']:6s} {it['ts']:%H:%M:%S} {it['event_id']:18s} "
              f"{it['cum']:8d}  {it['pr_number']}")
    n_zero = sum(1 for it in items if it["cum"] == 0)
    print(f"dispatches preceding ANY bytes in their lane (cum==0): {n_zero} / {len(items)}")

    vals = [it["cum"] for it in items]
    b = q_bounds(vals)
    print(f"cum_bytes: min={min(vals)} max={max(vals)} "
          f"distinct={len(set(vals))}")
    print(f"quartile boundaries (inclusive/linear-interp percentiles) "
          f"q25={b[0]:.1f} q50(median)={b[1]:.1f} q75={b[2]:.1f}")

    for label, assign in (
        ("BINNING A — quartile of the cumulative-bytes VALUE",
         lambda items: [(it, bin_by_value(it["cum"], b)) for it in items]),
        ("BINNING B — equal-count split of the time-ordered dispatch list",
         lambda items: [(it, min(4, 1 + (i * 4) // len(items)))
                        for i, it in enumerate(items)]),
    ):
        print(f"\n{label}")
        assigned = assign(items)
        rates = []
        print("  quartile  n  non-null pr_number  rate   cum_bytes range")
        for q in (1, 2, 3, 4):
            grp = [it for it, qq in assigned if qq == q]
            k = sum(1 for it in grp if it["pr_number"] is not None)
            rate = (k / len(grp)) if grp else None
            rates.append(rate)
            rng = (f"[{min(it['cum'] for it in grp)}, "
                   f"{max(it['cum'] for it in grp)}]") if grp else "-"
            lanes = collections.Counter(it["lane"] for it in grp)
            print(f"  Q{q}  n={len(grp):2d}  non_null={k:2d}  "
                  f"rate={'None' if rate is None else f'{rate:.4f}'}  {rng}  "
                  f"lanes={dict(lanes)}")
        seq = ", ".join("None" if r is None else f"{r:.4f}" for r in rates)
        print(f"  rate sequence Q1..Q4: [{seq}]")
        rr = [r for r in rates if r is not None]
        mono = (len(rr) == 4 and all(rr[i] >= rr[i + 1] for i in range(3)))
        strict = (len(rr) == 4 and all(rr[i] > rr[i + 1] for i in range(3)))
        print(f"  non-increasing across Q1..Q4: {mono}   strictly decreasing: {strict}")
        if len(rr) == 4:
            if rr[0] == 0:
                print("  Q4 vs 0.5*Q1: Q1 rate is 0.0 — ratio undefined; "
                      f"Q4={rr[3]:.4f}, 0.5*Q1=0.0")
            else:
                print(f"  Q4={rr[3]:.4f}  0.5*Q1={0.5*rr[0]:.4f}  "
                      f"Q4 < 0.5*Q1: {rr[3] < 0.5*rr[0]}")

def as_items(rs):
    return [{"lane": r["lane"], "ts": harness.ts(r), "event_id": r["event_id"],
             "pr_number": r.get("pr_number")} for r in rs]

report("D1 (PRIMARY) — phase=STEWARD AND event_class=worker_dispatched", as_items(D1))
report("D2 (SENSITIVITY) — every phase=STEWARD row", as_items(D2))
report("D3 (SENSITIVITY) — dispatch episodes (D1 row + its trailing STEWARD rows)", D3)

# ---- 6. context: where non-null pr_number sits on mobo STEWARD rows -----
print(f"\n{'='*72}\ncontext\n{'='*72}")
pr_rows = [r for r in steward_ts if r.get("pr_number") is not None]
print(f"mobo STEWARD rows with non-null pr_number: {len(pr_rows)} of {len(steward_ts)}")
for r in sorted(pr_rows, key=harness.ts):
    print(f"  {r['event_id']:12s} {r['lane']:6s} {r['timestamp_utc']} "
          f"class={r.get('event_class')} actor={r.get('actor_role')} "
          f"pr={r['pr_number']} tier={r['evidence_tier']}")
print("mobo pr_number non-null over ALL mobo rows: "
      f"{sum(1 for r in mobo if r.get('pr_number') is not None)} of {len(mobo)}")
print("tier composition of D1: "
      f"{dict(collections.Counter(r['evidence_tier'] for r in D1))}")
print("tier composition of D2: "
      f"{dict(collections.Counter(r['evidence_tier'] for r in D2))}")

print(f"\n{'='*72}\nPROVENANCE\n{'='*72}")
print(harness.dump_provenance())
