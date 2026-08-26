# Q01 — Tier-conditioned event density and phase-share recomputation

**Query id:** Q01 (`postmortem/hypotheses/consolidated-plan.md` § "### Q01").
**Hypotheses served:** **H010** (AGENT-ROUND2 H10), **H019** (AGENT-0826 H8),
**H040** (AGENT-OPUS H9).

Numbers and provenance only. No verdicts, no confirm/falsify calls, no
interpretation — per `postmortem/analysis/worker-contract.md`.

Harness: `postmortem/analysis/harness.py`, `HARNESS_VERSION =
1.0.1-frozen-20260826`. Every read of `events_unified.jsonl` goes through
`harness.load()`; every tier cut through `harness.filter_tier()`; every
timestamp through `harness.ts()` / `harness.to_utc()`. No local patching.

## 1. What was emitted

All six emissions the plan's "Filter / computation" line names, from one pass
grouped by `(lane, phase, evidence_tier)`:

| | emission | section in raw output |
| --- | --- | --- |
| (a) | inter-event interval distribution + events-per-hour per `(lane, phase, evidence_tier)` | `(a)` |
| — | H040 density comparison, **restricted to `repo=="mobo"`** (recorded local vs reconstructed web) | `(a2)` |
| (b) | phase share by wall clock, all tiers | `(b)` |
| (c) | phase share by wall clock, `evidence_tier == derived` only | `(c)` |
| — | phase share by wall clock **per tier** (the H040 "restricted to recorded tier" reading) | `(c2)` |
| (d) | phase share by event count (and per `(lane, tier)`) | `(d)`, `(d2)` |
| (e) | phase share by distinct `iteration` | `(e)` |
| (f) | distinct phases per `iteration`, recorded vs reconstructed | `(f)` |

### Wall-clock method — stated, not inherited

The repository does not record the method behind the published 72% figure
(grep over `extracted/`, `glossed/`, `reconciled/`, `scout/` finds no phase-mix
table), so the wall-clock model used here is declared rather than reproduced,
and a sensitivity variant is emitted alongside it:

* **WC-A (primary).** Within each `(repo, lane, round)` segment, phase-bearing
  timestamped events are sorted by time; each event is charged the wall clock
  until the **next phase-bearing event** in the same segment. The last event of
  every segment carries no duration and leaves the denominator. Chains are
  never crossed between repos, lanes or rounds.
* **WC-B (sensitivity).** Same, except each phase-bearing event is charged only
  the gap to the next **timestamped event of any kind** in the segment (so an
  untimed-but-present neighbouring event truncates the charge).

The two disagree materially on anvil web (ORACLE 79.66 % vs 92.50 %), which is
itself a reported number, not a verdict.


## 2. Query code (run as-is)

Saved at `postmortem/analysis/queries/q01.py`. Run it from
`postmortem/analysis/queries/` (or anywhere — it inserts the harness
directory on `sys.path` by absolute path):

```bash
python3 /home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/analysis/queries/q01.py
```

```python
#!/usr/bin/env python3
"""Q01 — tier-conditioned event density and phase-share recomputation.

Serves H010, H019, H040. Numbers + provenance only; no verdicts.

Run from /home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/analysis
(so that `import harness` finds the frozen harness v1.0.1).

Emissions (a)-(f) exactly as listed in consolidated-plan.md "### Q01":
  (a) inter-event interval distribution + events-per-hour per (lane, phase, tier)
  (b) phase share by wall clock, all tiers
  (c) phase share by wall clock, derived tier only
  (d) phase share by event count
  (e) phase share by distinct iteration
  (f) distinct phases per iteration, recorded vs reconstructed
plus the H040 density comparison restricted to repo=="mobo"
(recorded local vs reconstructed web) and the per-tier ORACLE share table.
"""
import sys, os, statistics, collections

sys.path.insert(0, "/home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/analysis")
import harness

print("HARNESS_VERSION =", harness.HARNESS_VERSION)

ROWS = harness.load()
harness.provenance(ROWS, ROWS, "harness.load(): full corpus, no filter")

# ---------------------------------------------------------------- helpers
RUN_LANES = [("mobo", "local"), ("mobo", "web"), ("anvil", "local"), ("anvil", "web")]
ALL_LANES = sorted({(r["repo"], r["lane"]) for r in ROWS})


def lane_rows(rows, repo, lane):
    return [r for r in rows if r["repo"] == repo and r["lane"] == lane]


def timed(rows, reason):
    """Rows whose timestamp_utc parses via harness.ts()."""
    out = [r for r in rows if harness.ts(r) is not None]
    harness.provenance(rows, out, reason)
    return out


def phased(rows, reason):
    out = [r for r in rows if r.get("phase")]
    harness.provenance(rows, out, reason)
    return out


def seg_key(r):
    """Chain segment: never chain across repo, lane or round."""
    return (r["repo"], r["lane"], r.get("round"))


def durations(rows, carrier=lambda r: True):
    """Assign each event the wall clock until the NEXT event in its segment.

    rows must already be timestamp-parsable. Chains are cut at segment
    boundaries (repo, lane, round); the last event of each segment carries
    no duration and is excluded from the denominator.
    Returns (Counter{phase: seconds}, n_intervals, total_seconds).
    """
    segs = collections.defaultdict(list)
    for r in rows:
        segs[seg_key(r)].append(r)
    acc, n = collections.Counter(), 0
    for k in segs:
        ev = sorted(segs[k], key=harness.ts)
        for a, b in zip(ev, ev[1:]):
            d = (harness.ts(b) - harness.ts(a)).total_seconds()
            if carrier(a):
                acc[a["phase"]] += d
                n += 1
    return acc, n, sum(acc.values())


def share_table(counter, label, unit):
    tot = sum(counter.values())
    print(f"\n{label}  (total {unit} = {tot:g}; distinct phases = {len(counter)})")
    if not tot:
        print("  -- empty --")
        return {}
    out = {}
    for p, v in counter.most_common():
        out[p] = 100.0 * v / tot
        print(f"    {str(p):<26} {v:>12.6g}   {100.0*v/tot:6.2f} %")
    return out


def ivstats(vals):
    if not vals:
        return None
    vals = sorted(vals)
    return dict(
        n=len(vals),
        mean=statistics.mean(vals),
        median=statistics.median(vals),
        p90=vals[min(len(vals) - 1, int(0.9 * len(vals)))],
        min=vals[0],
        max=vals[-1],
        sum=sum(vals),
    )


def fmt(s):
    if s is None:
        return "n=0"
    return (f"n={s['n']:<5d} mean={s['mean']:10.1f}s median={s['median']:9.1f}s "
            f"p90={s['p90']:10.1f}s min={s['min']:7.1f}s max={s['max']:10.1f}s")


BAR = "=" * 78
sec = lambda t: print(f"\n{BAR}\n{t}\n{BAR}")

# ============================================================ (a) intervals
sec("(a) INTER-EVENT INTERVALS AND EVENTS-PER-HOUR")

TIMED = timed(ROWS, "(a) keep rows with a parsable timestamp_utc")

print("\n--- surviving n by (repo, lane, tier): timestamped / total ---")
tot_c = collections.Counter((r["repo"], r["lane"], r["evidence_tier"]) for r in ROWS)
tim_c = collections.Counter((r["repo"], r["lane"], r["evidence_tier"]) for r in TIMED)
for k in sorted(tot_c, key=lambda x: tuple(map(str, x))):
    print(f"    {k[0]:<6}{k[1]:<14}{k[2]:<15} {tim_c[k]:>4} / {tot_c[k]:<4}"
          f"  ({100.0*tim_c[k]/tot_c[k]:5.1f} % timestamped)")

# intervals within (repo, lane, round, tier) chains — consecutive same-tier events
def tier_intervals(rows):
    segs = collections.defaultdict(list)
    for r in rows:
        segs[seg_key(r) + (r["evidence_tier"],)].append(r)
    out = collections.defaultdict(list)
    for k, ev in segs.items():
        ev.sort(key=harness.ts)
        for a, b in zip(ev, ev[1:]):
            out[k].append((harness.ts(b) - harness.ts(a)).total_seconds())
    return out


IV = tier_intervals(TIMED)

print("\n--- interval distribution by evidence_tier (all repos, all lanes, "
      "chains cut at repo/lane/round/tier) ---")
bytier = collections.defaultdict(list)
for k, v in IV.items():
    bytier[k[3]].extend(v)
for t in harness.TIERS:
    print(f"    {t:<15} {fmt(ivstats(bytier[t]))}")
mr, mc = ivstats(bytier["recorded"]), ivstats(bytier["reconstructed"])
if mr and mc:
    print(f"    ratio reconstructed/recorded: mean {mc['mean']/mr['mean']:.2f}x  "
          f"median {mc['median']/mr['median']:.2f}x")

print("\n--- interval distribution by evidence_tier, per repo ---")
for repo in ("mobo", "anvil"):
    d = collections.defaultdict(list)
    for k, v in IV.items():
        if k[0] == repo:
            d[k[3]].extend(v)
    for t in harness.TIERS:
        print(f"    {repo:<6}{t:<15} {fmt(ivstats(d[t]))}")
    a, b = ivstats(d["recorded"]), ivstats(d["reconstructed"])
    if a and b:
        print(f"    {repo:<6}ratio reconstructed/recorded: mean "
              f"{b['mean']/a['mean']:.2f}x  median {b['median']/a['median']:.2f}x")

print("\n--- events-per-hour by (repo, lane, tier): n / span(first..last) ---")
for k in sorted(tot_c, key=lambda x: tuple(map(str, x))):
    ev = [r for r in TIMED if (r["repo"], r["lane"], r["evidence_tier"]) == k]
    if len(ev) < 2:
        print(f"    {k[0]:<6}{k[1]:<14}{k[2]:<15} n={len(ev)}  span/rate not computable")
        continue
    ts = sorted(harness.ts(r) for r in ev)
    span_h = (ts[-1] - ts[0]).total_seconds() / 3600.0
    rate = len(ev) / span_h if span_h else float("nan")
    print(f"    {k[0]:<6}{k[1]:<14}{k[2]:<15} n={len(ev):>4} span={span_h:8.3f} h "
          f"rate={rate:8.2f} ev/h  first={ts[0]:%Y-%m-%dT%H:%M:%SZ} last={ts[-1]:%Y-%m-%dT%H:%M:%SZ}")

print("\n--- intervals + events/hour by (repo, lane, PHASE, tier) "
      "[phase-bearing rows only; chains cut at repo/lane/round/phase/tier] ---")
PH_TIMED = phased(TIMED, "(a) phase-bearing subset of timestamped rows")
segs = collections.defaultdict(list)
for r in PH_TIMED:
    segs[(r["repo"], r["lane"], r["phase"], r["evidence_tier"])].append(r)
for k in sorted(segs, key=lambda x: tuple(map(str, x))):
    ev = sorted(segs[k], key=harness.ts)
    ivs = []
    per_round = collections.defaultdict(list)
    for r in ev:
        per_round[r.get("round")].append(r)
    for rnd, g in per_round.items():
        g.sort(key=harness.ts)
        ivs += [(harness.ts(b) - harness.ts(a)).total_seconds() for a, b in zip(g, g[1:])]
    ts = [harness.ts(r) for r in ev]
    span_h = (max(ts) - min(ts)).total_seconds() / 3600.0
    rate = (len(ev) / span_h) if span_h else float("nan")
    s = ivstats(ivs)
    print(f"    {k[0]:<6}{k[1]:<7}{str(k[2]):<14}{k[3]:<15} n={len(ev):>3} "
          f"span={span_h:7.3f}h rate={rate:8.2f} ev/h | same-phase intervals: {fmt(s)}")

# ------------------------------------------- H040 density comparison (mobo)
sec("(a2) H040 DENSITY COMPARISON — repo=='mobo' ONLY "
    "(recorded local vs reconstructed web)")
MOBO = [r for r in ROWS if r["repo"] == "mobo"]
harness.provenance(ROWS, MOBO, "(a2) H040: restrict to repo=='mobo'")
m_rec = harness.filter_tier([r for r in MOBO if r["lane"] == "local"], "recorded",
                            "(a2) mobo lane=local, tier=recorded")
m_con = harness.filter_tier([r for r in MOBO if r["lane"] == "web"], "reconstructed",
                            "(a2) mobo lane=web, tier=reconstructed")
DENS = {}
for name, grp in (("mobo/local/recorded", m_rec), ("mobo/web/reconstructed", m_con)):
    g = timed(grp, f"(a2) {name}: timestamped only")
    ts = sorted(harness.ts(r) for r in g)
    span_h = (ts[-1] - ts[0]).total_seconds() / 3600.0
    ivs = [(b - a).total_seconds() for a, b in zip(ts, ts[1:])]
    print(f"\n  {name}")
    print(f"    n={len(g)}  first={ts[0]:%Y-%m-%dT%H:%M:%SZ}  last={ts[-1]:%Y-%m-%dT%H:%M:%SZ}")
    print(f"    span={span_h:.4f} h   events/hour = {len(g)/span_h:.3f}")
    print(f"    intervals: {fmt(ivstats(ivs))}")
    print(f"    days covered: {sorted({t.date().isoformat() for t in ts})}")
    DENS[name] = (len(g) / span_h, ivstats(ivs))
r_rate, r_iv = DENS["mobo/local/recorded"]
c_rate, c_iv = DENS["mobo/web/reconstructed"]
print(f"\n  DENSITY RATIO recorded/reconstructed (events per hour): "
      f"{r_rate:.3f} / {c_rate:.3f} = {r_rate/c_rate:.2f}x")
print(f"  INTERVAL RATIO reconstructed/recorded: mean "
      f"{c_iv['mean']/r_iv['mean']:.2f}x   median {c_iv['median']/r_iv['median']:.2f}x")

# overlapping-window variant: same calendar window, both lanes
lo = max(min(harness.ts(r) for r in timed(m_rec, "(a2) overlap: mobo/local/recorded timed")),
         min(harness.ts(r) for r in timed(m_con, "(a2) overlap: mobo/web/reconstructed timed")))
hi = min(max(harness.ts(r) for r in timed(m_rec, "(a2) overlap: mobo/local/recorded timed")),
         max(harness.ts(r) for r in timed(m_con, "(a2) overlap: mobo/web/reconstructed timed")))
print(f"\n  common overlap window: {lo:%Y-%m-%dT%H:%M:%SZ} .. {hi:%Y-%m-%dT%H:%M:%SZ} "
      f"({(hi-lo).total_seconds()/3600.0:.4f} h)")
for name, grp in (("mobo/local/recorded", m_rec), ("mobo/web/reconstructed", m_con)):
    g0 = timed(grp, f"(a2) overlap {name}: timestamped")
    g = [r for r in g0 if lo <= harness.ts(r) <= hi]
    harness.provenance(g0, g, f"(a2) overlap {name}: restrict to common window")
    h = (hi - lo).total_seconds() / 3600.0
    print(f"    {name:<26} n={len(g):>4}  events/hour in window = {len(g)/h:7.3f}")

# ================================================ (b)(c)(d) phase shares
sec("(b) PHASE SHARE BY WALL CLOCK — ALL TIERS")
print("""
METHOD (stated, not inherited): within each (repo, lane, round) segment the
phase-bearing timestamped events are sorted by time and each event is charged
the wall clock until the NEXT phase-bearing event in the same segment. The last
event of every segment carries no duration and leaves the denominator.
A sensitivity variant (WC-B) instead charges each phase-bearing event the gap
to the next timestamped event of ANY kind in the segment; both are emitted
because the published 72% figure's own method is not recorded in this repo.
""")
WC = {}
for repo, lane in RUN_LANES:
    g = phased(timed(lane_rows(ROWS, repo, lane), f"(b) {repo}/{lane}: timestamped"),
               f"(b) {repo}/{lane}: phase-bearing")
    acc, n, tot = durations(g)
    print(f"\n  [{repo}/{lane}]  carriers={len(g)}  intervals={n}")
    WC[(repo, lane)] = share_table(acc, f"  (b) WC-A wall clock share {repo}/{lane}", "s")

print("\n\n  --- sensitivity WC-B: gap to next timestamped event of ANY kind ---")
WCB = {}
for repo, lane in RUN_LANES:
    g = timed(lane_rows(ROWS, repo, lane), f"(b/WC-B) {repo}/{lane}: timestamped")
    acc, n, tot = durations(g, carrier=lambda r: bool(r.get("phase")))
    print(f"\n  [{repo}/{lane}]  timestamped={len(g)}  charged intervals={n}")
    WCB[(repo, lane)] = share_table(acc, f"  (b) WC-B wall clock share {repo}/{lane}", "s")

sec("(c) PHASE SHARE BY WALL CLOCK — evidence_tier == derived ONLY")
WCD = {}
for repo, lane in RUN_LANES:
    d = harness.filter_tier(lane_rows(ROWS, repo, lane), "derived",
                            f"(c) {repo}/{lane}: tier==derived")
    g = phased(timed(d, f"(c) {repo}/{lane} derived: timestamped"),
               f"(c) {repo}/{lane} derived: phase-bearing")
    acc, n, tot = durations(g)
    print(f"\n  [{repo}/{lane}] derived-only  carriers={len(g)}  intervals={n}")
    WCD[(repo, lane)] = share_table(acc, f"  (c) derived-only wall clock share {repo}/{lane}", "s")

sec("(c2) PHASE SHARE BY WALL CLOCK — PER TIER (for the H040 "
    "'restricted to recorded tier' reading)")
for repo, lane in RUN_LANES:
    print(f"\n  [{repo}/{lane}]")
    for t in harness.TIERS:
        sub = harness.filter_tier(lane_rows(ROWS, repo, lane), t,
                                  f"(c2) {repo}/{lane}: tier=={t}")
        if not sub:
            print(f"    tier={t:<15} 0 records in this lane -> "
                  f"UNKNOWN / NOT COMPUTABLE (not zero)")
            continue
        g = phased(timed(sub, f"(c2) {repo}/{lane}/{t}: timestamped"),
                   f"(c2) {repo}/{lane}/{t}: phase-bearing")
        acc, n, tot = durations(g)
        if not tot:
            print(f"    tier={t:<15} records={len(sub)} phase-bearing+timed={len(g)} "
                  f"chargeable intervals={n} -> no wall clock; NOT COMPUTABLE")
            continue
        top = ", ".join(f"{p} {100.0*v/tot:.2f}%" for p, v in acc.most_common())
        print(f"    tier={t:<15} carriers={len(g):>3} intervals={n:>3} "
              f"total={tot:9.0f}s | {top}")

sec("(d) PHASE SHARE BY EVENT COUNT")
CNT = {}
for repo, lane in RUN_LANES:
    g = phased(lane_rows(ROWS, repo, lane), f"(d) {repo}/{lane}: phase-bearing (no time filter)")
    c = collections.Counter(r["phase"] for r in g)
    print(f"\n  [{repo}/{lane}]  phase-bearing events={len(g)} "
          f"(of {len(lane_rows(ROWS, repo, lane))} lane records)")
    CNT[(repo, lane)] = share_table(c, f"  (d) event-count share {repo}/{lane}", "events")

print("\n\n  --- (d2) event-count share per (lane, tier) ---")
for repo, lane in RUN_LANES:
    for t in harness.TIERS:
        sub = [r for r in lane_rows(ROWS, repo, lane) if r["evidence_tier"] == t]
        g = [r for r in sub if r.get("phase")]
        if not sub:
            print(f"    {repo}/{lane}/{t}: 0 records -> UNKNOWN / NOT COMPUTABLE")
            continue
        if not g:
            print(f"    {repo}/{lane}/{t}: {len(sub)} records, 0 phase-bearing -> not computable")
            continue
        c = collections.Counter(r["phase"] for r in g)
        tot = sum(c.values())
        print(f"    {repo}/{lane}/{t}: n={tot:>3} | " +
              ", ".join(f"{p} {100.0*v/tot:.2f}%" for p, v in c.most_common()))

sec("(e) PHASE SHARE BY DISTINCT ITERATION")
ITSH = {}
for repo, lane in RUN_LANES:
    g = [r for r in lane_rows(ROWS, repo, lane)
         if r.get("phase") and r.get("iteration") is not None]
    harness.provenance(lane_rows(ROWS, repo, lane), g,
                       f"(e) {repo}/{lane}: phase-bearing AND iteration non-null")
    per = collections.defaultdict(set)
    for r in g:
        per[r["phase"]].add(r["iteration"])
    c = collections.Counter({p: len(v) for p, v in per.items()})
    iters = {r["iteration"] for r in g}
    print(f"\n  [{repo}/{lane}]  qualifying events={len(g)}  distinct iterations={len(iters)}")
    print("    (share = distinct iterations in which the phase appears / "
          "sum of that count over phases)")
    ITSH[(repo, lane)] = share_table(c, f"  (e) distinct-iteration share {repo}/{lane}",
                                     "iteration-appearances")
    print(f"    phase coverage of the {len(iters)} iterations: " +
          ", ".join(f"{p} {len(v)}/{len(iters)} ({100.0*len(v)/len(iters):.1f}%)"
                    for p, v in sorted(per.items(), key=lambda kv: -len(kv[1]))))

sec("(f) DISTINCT PHASES PER ITERATION — recorded vs reconstructed")


def dpi(rows, label):
    per = collections.defaultdict(set)
    for r in rows:
        if r.get("phase") and r.get("iteration") is not None:
            per[(r["repo"], r["lane"], r.get("round"), r["iteration"])].add(r["phase"])
    counts = sorted(len(v) for v in per.values())
    if not counts:
        print(f"    {label:<44} 0 iterations -> UNKNOWN / NOT COMPUTABLE")
        return None
    print(f"    {label:<44} iterations={len(counts):>3} mean={statistics.mean(counts):5.3f} "
          f"median={statistics.median(counts):4.1f} min={counts[0]} max={counts[-1]} "
          f"dist={dict(collections.Counter(counts))}")
    return statistics.mean(counts), len(counts)


print("\n  --- per (lane, tier) ---")
res = {}
for repo, lane in RUN_LANES:
    for t in harness.TIERS:
        sub = [r for r in lane_rows(ROWS, repo, lane) if r["evidence_tier"] == t]
        if not sub:
            print(f"    {repo}/{lane}/{t:<15}{'':<12} 0 records -> UNKNOWN / NOT COMPUTABLE")
            continue
        res[(repo, lane, t)] = dpi(sub, f"{repo}/{lane}/{t}")

print("\n  --- pooled by tier (all lanes) ---")
pooled = {}
for t in harness.TIERS:
    sub = harness.filter_tier(ROWS, t, f"(f) pooled: tier=={t}")
    pooled[t] = dpi(sub, f"ALL LANES / {t}")

print("\n  --- per lane, ALL tiers pooled (an iteration's full phase set) ---")
for repo, lane in RUN_LANES:
    dpi(lane_rows(ROWS, repo, lane), f"{repo}/{lane} (all tiers)")

print("\n  --- 'recorded lanes' vs 'reconstructed lanes' as whole lanes ---")
print("      recorded-bearing lanes = mobo/local, anvil/local; "
      "no-recorded lanes = mobo/web, anvil/web")
recl = [r for r in ROWS if (r["repo"], r["lane"]) in (("mobo", "local"), ("anvil", "local"))]
harness.provenance(ROWS, recl, "(f) lanes that contain a recorded tier")
conl = [r for r in ROWS if (r["repo"], r["lane"]) in (("mobo", "web"), ("anvil", "web"))]
harness.provenance(ROWS, conl, "(f) lanes with no recorded tier (web lanes)")
dpi(recl, "recorded-bearing lanes (mobo+anvil local)")
dpi(conl, "no-recorded lanes (mobo+anvil web)")

if pooled.get("recorded") and pooled.get("reconstructed"):
    print(f"\n    pooled mean distinct-phases-per-iteration: recorded "
          f"{pooled['recorded'][0]:.3f} vs reconstructed {pooled['reconstructed'][0]:.3f} "
          f"(ratio {pooled['recorded'][0]/pooled['reconstructed'][0]:.2f}x)")

# ------------------------------------------------------- ORACLE roll-up
sec("ORACLE SHARE ROLL-UP (the number under attack)")
print(f"{'lane':<14}{'WC-A all':>10}{'WC-B all':>10}{'derived WC':>12}"
      f"{'recorded WC':>14}{'event count':>13}{'distinct iter':>15}")
for repo, lane in RUN_LANES:
    def g(d, tier=None):
        v = d.get((repo, lane), {})
        if v:
            return f"{v.get('ORACLE', 0.0):.2f}%"
        if tier and not [r for r in lane_rows(ROWS, repo, lane)
                         if r["evidence_tier"] == tier]:
            return "UNKNOWN"
        return "NOphase"  # tier present but 0 phase-bearing rows -> not computable
    sub = [r for r in lane_rows(ROWS, repo, lane) if r["evidence_tier"] == "recorded"]
    if not sub:
        recstr = "UNKNOWN"
    else:
        gg = [r for r in sub if r.get("phase") and harness.ts(r)]
        acc, n, tot = durations(gg)
        recstr = f"{100.0*acc['ORACLE']/tot:.2f}%" if tot else "NOT COMP."
    print(f"{repo+'/'+lane:<14}{g(WC):>10}{g(WCB):>10}{g(WCD,'derived'):>12}{recstr:>14}"
          f"{g(CNT):>13}{g(ITSH):>15}")
print("\nUNKNOWN = the lane has no records of that tier at all; per the plan's "
      "H040 note this cell is 'unknown / not computable', NOT zero and NOT a null result.")
print("NOphase = the tier exists in that lane but carries 0 phase-bearing rows, "
      "so the share is not computable there either (also not zero).")

sec("PROVENANCE")
print(harness.dump_provenance())
```

## 3. Raw output, verbatim

```text
HARNESS_VERSION = 1.0.1-frozen-20260826

==============================================================================
(a) INTER-EVENT INTERVALS AND EVENTS-PER-HOUR
==============================================================================

--- surviving n by (repo, lane, tier): timestamped / total ---
    anvil local         derived           77 / 77    (100.0 % timestamped)
    anvil local         reconstructed     85 / 196   ( 43.4 % timestamped)
    anvil local         recorded         104 / 360   ( 28.9 % timestamped)
    anvil web           derived          108 / 108   (100.0 % timestamped)
    anvil web           reconstructed    167 / 293   ( 57.0 % timestamped)
    mobo  ledger-local  derived           17 / 17    (100.0 % timestamped)
    mobo  ledger-local  reconstructed     61 / 61    (100.0 % timestamped)
    mobo  ledger-web    derived           44 / 44    (100.0 % timestamped)
    mobo  ledger-web    reconstructed     23 / 23    (100.0 % timestamped)
    mobo  local         derived           87 / 87    (100.0 % timestamped)
    mobo  local         recorded         200 / 200   (100.0 % timestamped)
    mobo  runner        derived            4 / 4     (100.0 % timestamped)
    mobo  runner        reconstructed      3 / 3     (100.0 % timestamped)
    mobo  web           derived           46 / 46    (100.0 % timestamped)
    mobo  web           reconstructed    131 / 131   (100.0 % timestamped)

--- interval distribution by evidence_tier (all repos, all lanes, chains cut at repo/lane/round/tier) ---
    recorded        n=297   mean=     257.9s median=      1.0s p90=     382.0s min=    0.0s max=   20547.0s
    derived         n=365   mean=    1645.2s median=    207.0s p90=    1443.0s min=    0.0s max=  317052.0s
    reconstructed   n=446   mean=     462.3s median=     38.0s p90=     664.0s min=    0.0s max=   47123.0s
    ratio reconstructed/recorded: mean 1.79x  median 38.00x

--- interval distribution by evidence_tier, per repo ---
    mobo  recorded        n=199   mean=      88.6s median=      1.0s p90=     309.0s min=    0.0s max=    3860.0s
    mobo  derived         n=193   mean=    2146.4s median=    141.0s p90=     832.0s min=    0.0s max=  317052.0s
    mobo  reconstructed   n=214   mean=     403.6s median=     22.5s p90=     806.0s min=    0.0s max=   14412.0s
    mobo  ratio reconstructed/recorded: mean 4.55x  median 22.50x
    anvil recorded        n=98    mean=     601.7s median=      2.0s p90=     641.0s min=    0.0s max=   20547.0s
    anvil derived         n=172   mean=    1082.8s median=    316.0s p90=    1964.0s min=    0.0s max=   34604.0s
    anvil reconstructed   n=232   mean=     516.4s median=     60.0s p90=     632.0s min=    0.0s max=   47123.0s
    anvil ratio reconstructed/recorded: mean 0.86x  median 30.00x

--- events-per-hour by (repo, lane, tier): n / span(first..last) ---
    anvil local         derived         n=  77 span=  16.782 h rate=    4.59 ev/h  first=2026-08-19T20:45:17Z last=2026-08-20T13:32:14Z
    anvil local         reconstructed   n=  85 span=  15.842 h rate=    5.37 ev/h  first=2026-08-19T21:25:00Z last=2026-08-20T13:15:31Z
    anvil local         recorded        n= 104 span=  15.994 h rate=    6.50 ev/h  first=2026-08-19T21:30:13Z last=2026-08-20T13:29:53Z
    anvil web           derived         n= 108 span=  19.455 h rate=    5.55 ev/h  first=2026-08-19T21:35:21Z last=2026-08-20T17:02:38Z
    anvil web           reconstructed   n= 167 span=  19.451 h rate=    8.59 ev/h  first=2026-08-19T21:33:20Z last=2026-08-20T17:00:22Z
    mobo  ledger-local  derived         n=  17 span=   8.100 h rate=    2.10 ev/h  first=2026-08-20T08:26:20Z last=2026-08-20T16:32:20Z
    mobo  ledger-local  reconstructed   n=  61 span=   8.078 h rate=    7.55 ev/h  first=2026-08-20T08:27:40Z last=2026-08-20T16:32:20Z
    mobo  ledger-web    derived         n=  44 span=   8.066 h rate=    5.46 ev/h  first=2026-08-20T08:25:07Z last=2026-08-20T16:29:04Z
    mobo  ledger-web    reconstructed   n=  23 span=   8.066 h rate=    2.85 ev/h  first=2026-08-20T08:25:07Z last=2026-08-20T16:29:04Z
    mobo  local         derived         n=  87 span=   5.370 h rate=   16.20 ev/h  first=2026-08-20T08:28:50Z last=2026-08-20T13:51:03Z
    mobo  local         recorded        n= 200 span=   4.900 h rate=   40.82 ev/h  first=2026-08-20T08:55:31Z last=2026-08-20T13:49:30Z
    mobo  runner        derived         n=   4 span=  88.194 h rate=    0.05 ev/h  first=2026-08-20T16:47:02Z last=2026-08-24T08:58:42Z
    mobo  runner        reconstructed   n=   3 span=   0.000 h rate=     nan ev/h  first=2026-08-20T16:47:02Z last=2026-08-20T16:47:02Z
    mobo  web           derived         n=  46 span=   5.338 h rate=    8.62 ev/h  first=2026-08-20T10:26:14Z last=2026-08-20T15:46:32Z
    mobo  web           reconstructed   n= 131 span=   7.847 h rate=   16.69 ev/h  first=2026-08-20T08:24:10Z last=2026-08-20T16:15:00Z

--- intervals + events/hour by (repo, lane, PHASE, tier) [phase-bearing rows only; chains cut at repo/lane/round/phase/tier] ---
    anvil local  MERGE         reconstructed   n=  4 span=  4.764h rate=    0.84 ev/h | same-phase intervals: n=1     mean=     392.0s median=    392.0s p90=     392.0s min=  392.0s max=     392.0s
    anvil local  ORACLE        derived         n= 13 span= 13.898h rate=    0.94 ev/h | same-phase intervals: n=7     mean=     652.1s median=    417.0s p90=    1597.0s min=  345.0s max=    1597.0s
    anvil local  ORACLE        reconstructed   n= 15 span= 13.605h rate=    1.10 ev/h | same-phase intervals: n=5     mean=     319.4s median=      0.0s p90=    1597.0s min=    0.0s max=    1597.0s
    anvil local  ORACLE        recorded        n= 10 span= 11.880h rate=    0.84 ev/h | same-phase intervals: n=7     mean=     652.3s median=    417.0s p90=    1597.0s min=  344.0s max=    1597.0s
    anvil local  SETUP         reconstructed   n=  1 span=  0.000h rate=     nan ev/h | same-phase intervals: n=0
    anvil local  STEWARD       derived         n=  6 span=  4.967h rate=    1.21 ev/h | same-phase intervals: n=3     mean=    1417.7s median=    774.0s p90=    2705.0s min=  774.0s max=    2705.0s
    anvil local  STEWARD       reconstructed   n=  2 span=  4.753h rate=    0.42 ev/h | same-phase intervals: n=0
    anvil local  STEWARD       recorded        n=  6 span=  4.968h rate=    1.21 ev/h | same-phase intervals: n=4     mean=     870.0s median=    387.0s p90=    2702.0s min=    4.0s max=    2702.0s
    anvil local  STOP          reconstructed   n=  1 span=  0.000h rate=     nan ev/h | same-phase intervals: n=0
    anvil local  WAIT          reconstructed   n=  5 span= 10.558h rate=    0.47 ev/h | same-phase intervals: n=1     mean=     761.0s median=    761.0s p90=     761.0s min=  761.0s max=     761.0s
    anvil local  WAIT          recorded        n= 20 span= 11.784h rate=    1.70 ev/h | same-phase intervals: n=17    mean=     343.8s median=      0.0s p90=     887.0s min=    0.0s max=    2320.0s
    anvil web    ORACLE        derived         n= 10 span= 15.192h rate=    0.66 ev/h | same-phase intervals: n=6     mean=    2180.5s median=   1753.0s p90=    5686.0s min=    0.0s max=    5686.0s
    anvil web    ORACLE        reconstructed   n= 36 span= 16.724h rate=    2.15 ev/h | same-phase intervals: n=31    mean=    3062.0s median=     55.0s p90=    6749.0s min=    0.0s max=   47123.0s
    anvil web    ORCHESTRATE   reconstructed   n=  1 span=  0.000h rate=     nan ev/h | same-phase intervals: n=0
    anvil web    PLAN          derived         n=  3 span=  2.897h rate=    1.04 ev/h | same-phase intervals: n=2     mean=    5215.0s median=   5215.0s p90=    9609.0s min=  821.0s max=    9609.0s
    anvil web    PLAN          reconstructed   n=  8 span=  7.399h rate=    1.08 ev/h | same-phase intervals: n=5     mean=    4514.4s median=   1712.0s p90=    9609.0s min=  821.0s max=    9609.0s
    anvil web    SETUP         reconstructed   n=  3 span= 10.599h rate=    0.28 ev/h | same-phase intervals: n=0
    anvil web    STEWARD       derived         n=  3 span=  2.790h rate=    1.08 ev/h | same-phase intervals: n=2     mean=    5022.0s median=   5022.0s p90=    8450.0s min= 1594.0s max=    8450.0s
    anvil web    STEWARD       reconstructed   n= 10 span=  7.733h rate=    1.29 ev/h | same-phase intervals: n=7     mean=    2670.3s median=   1594.0s p90=    8450.0s min=  843.0s max=    8450.0s
    anvil web    STOP          reconstructed   n=  1 span=  0.000h rate=     nan ev/h | same-phase intervals: n=0
    mobo  ledger-localDRIVER START  reconstructed   n=  2 span=  2.496h rate=    0.80 ev/h | same-phase intervals: n=1     mean=    8986.0s median=   8986.0s p90=    8986.0s min= 8986.0s max=    8986.0s
    mobo  ledger-localEVIDENCE LANDEDreconstructed   n=  1 span=  0.000h rate=     nan ev/h | same-phase intervals: n=0
    mobo  ledger-localEVIDENCE SECURED BY HANDreconstructed   n=  1 span=  0.000h rate=     nan ev/h | same-phase intervals: n=0
    mobo  ledger-localLANE CLEAR    reconstructed   n=  1 span=  0.000h rate=     nan ev/h | same-phase intervals: n=0
    mobo  ledger-localMID WRAP-UP   reconstructed   n=  1 span=  0.000h rate=     nan ev/h | same-phase intervals: n=0
    mobo  ledger-localORACLE        reconstructed   n=  1 span=  0.000h rate=     nan ev/h | same-phase intervals: n=0
    mobo  ledger-localPR MERGED     reconstructed   n=  1 span=  0.000h rate=     nan ev/h | same-phase intervals: n=0
    mobo  ledger-localPRE-DRIVER    reconstructed   n=  1 span=  0.000h rate=     nan ev/h | same-phase intervals: n=0
    mobo  ledger-localPRE-DRIVER PR reconstructed   n=  1 span=  0.000h rate=     nan ev/h | same-phase intervals: n=0
    mobo  ledger-localRESTART/BLOCKEDreconstructed   n=  1 span=  0.000h rate=     nan ev/h | same-phase intervals: n=0
    mobo  ledger-localRESTART/CLEANUPreconstructed   n=  1 span=  0.000h rate=     nan ev/h | same-phase intervals: n=0
    mobo  ledger-localRESTART/READY reconstructed   n=  1 span=  0.000h rate=     nan ev/h | same-phase intervals: n=0
    mobo  ledger-localRESTART/UPDATEreconstructed   n=  3 span=  1.843h rate=    1.63 ev/h | same-phase intervals: n=2     mean=    3316.5s median=   3316.5s p90=    3548.0s min= 3085.0s max=    3548.0s
    mobo  ledger-localRIG/BLOCKED   reconstructed   n=  1 span=  0.000h rate=     nan ev/h | same-phase intervals: n=0
    mobo  ledger-localRIG/GATED     reconstructed   n=  1 span=  0.000h rate=     nan ev/h | same-phase intervals: n=0
    mobo  ledger-localRIG/GATED-BOTHreconstructed   n=  1 span=  0.000h rate=     nan ev/h | same-phase intervals: n=0
    mobo  ledger-localRIG/WAIT      reconstructed   n=  1 span=  0.000h rate=     nan ev/h | same-phase intervals: n=0
    mobo  ledger-localRUN STOPPED   reconstructed   n=  3 span=  5.978h rate=    0.50 ev/h | same-phase intervals: n=2     mean=   10760.0s median=  10760.0s p90=   15283.0s min= 6237.0s max=   15283.0s
    mobo  ledger-localSETUP/UPDATE  reconstructed   n=  1 span=  0.000h rate=     nan ev/h | same-phase intervals: n=0
    mobo  ledger-localSTEWARD       reconstructed   n=  1 span=  0.000h rate=     nan ev/h | same-phase intervals: n=0
    mobo  local  ORACLE        recorded        n= 35 span=  4.357h rate=    8.03 ev/h | same-phase intervals: n=34    mean=     461.4s median=      3.5s p90=    1003.0s min=    0.0s max=    5025.0s
    mobo  local  STEWARD       recorded        n= 53 span=  3.825h rate=   13.86 ev/h | same-phase intervals: n=52    mean=     264.8s median=      0.0s p90=     656.0s min=    0.0s max=    4253.0s
    mobo  local  WAIT          recorded        n=101 span=  4.794h rate=   21.07 ev/h | same-phase intervals: n=100   mean=     172.6s median=      2.0s p90=     502.0s min=    0.0s max=    4746.0s
    mobo  web    ORACLE        reconstructed   n= 22 span=  4.818h rate=    4.57 ev/h | same-phase intervals: n=21    mean=     826.0s median=    268.0s p90=    2201.0s min=    0.0s max=    5763.0s
    mobo  web    PLAN          reconstructed   n=  2 span=  0.164h rate=   12.22 ev/h | same-phase intervals: n=1     mean=     589.0s median=    589.0s p90=     589.0s min=  589.0s max=     589.0s
    mobo  web    READY         reconstructed   n=  1 span=  0.000h rate=     nan ev/h | same-phase intervals: n=0
    mobo  web    RESTART       reconstructed   n=  2 span=  0.984h rate=    2.03 ev/h | same-phase intervals: n=1     mean=    3541.0s median=   3541.0s p90=    3541.0s min= 3541.0s max=    3541.0s
    mobo  web    STEWARD       reconstructed   n= 24 span=  4.974h rate=    4.82 ev/h | same-phase intervals: n=23    mean=     778.6s median=    466.0s p90=    1260.0s min=    0.0s max=    5948.0s
    mobo  web    WAIT          reconstructed   n= 42 span=  6.824h rate=    6.16 ev/h | same-phase intervals: n=41    mean=     599.1s median=     65.0s p90=    1805.0s min=    0.0s max=    6644.0s

==============================================================================
(a2) H040 DENSITY COMPARISON — repo=='mobo' ONLY (recorded local vs reconstructed web)
==============================================================================

  mobo/local/recorded
    n=200  first=2026-08-20T08:55:31Z  last=2026-08-20T13:49:30Z
    span=4.8997 h   events/hour = 40.819
    intervals: n=199   mean=      88.6s median=      1.0s p90=     309.0s min=    0.0s max=    3860.0s
    days covered: ['2026-08-20']

  mobo/web/reconstructed
    n=131  first=2026-08-20T08:24:10Z  last=2026-08-20T16:15:00Z
    span=7.8472 h   events/hour = 16.694
    intervals: n=130   mean=     217.3s median=     43.0s p90=     544.0s min=    0.0s max=    5925.0s
    days covered: ['2026-08-20']

  DENSITY RATIO recorded/reconstructed (events per hour): 40.819 / 16.694 = 2.45x
  INTERVAL RATIO reconstructed/recorded: mean 2.45x   median 43.00x

  common overlap window: 2026-08-20T08:55:31Z .. 2026-08-20T13:49:30Z (4.8997 h)
    mobo/local/recorded        n= 200  events/hour in window =  40.819
    mobo/web/reconstructed     n= 104  events/hour in window =  21.226

==============================================================================
(b) PHASE SHARE BY WALL CLOCK — ALL TIERS
==============================================================================

METHOD (stated, not inherited): within each (repo, lane, round) segment the
phase-bearing timestamped events are sorted by time and each event is charged
the wall clock until the NEXT phase-bearing event in the same segment. The last
event of every segment carries no duration and leaves the denominator.
A sensitivity variant (WC-B) instead charges each phase-bearing event the gap
to the next timestamped event of ANY kind in the segment; both are emitted
because the published 72% figure's own method is not recorded in this repo.


  [mobo/local]  carriers=189  intervals=188

  (b) WC-A wall clock share mobo/local  (total s = 17629; distinct phases = 3)
    STEWARD                            9338    52.97 %
    WAIT                               5127    29.08 %
    ORACLE                             3164    17.95 %

  [mobo/web]  carriers=93  intervals=92

  (b) WC-A wall clock share mobo/web  (total s = 24873; distinct phases = 6)
    WAIT                              10853    43.63 %
    STEWARD                           10449    42.01 %
    ORACLE                             2121     8.53 %
    RESTART                             697     2.80 %
    PLAN                                693     2.79 %
    READY                                60     0.24 %

  [anvil/local]  carriers=83  intervals=73

  (b) WC-A wall clock share anvil/local  (total s = 57514; distinct phases = 5)
    ORACLE                            52760    91.73 %
    WAIT                               3004     5.22 %
    STEWARD                            1698     2.95 %
    MERGE                                52     0.09 %
    SETUP                                 0     0.00 %

  [anvil/web]  carriers=75  intervals=69

  (b) WC-A wall clock share anvil/web  (total s = 96692; distinct phases = 4)
    ORACLE                            77023    79.66 %
    PLAN                              11841    12.25 %
    STEWARD                            7769     8.03 %
    SETUP                                59     0.06 %


  --- sensitivity WC-B: gap to next timestamped event of ANY kind ---

  [mobo/local]  timestamped=287  charged intervals=189

  (b) WC-B wall clock share mobo/local  (total s = 4305; distinct phases = 3)
    WAIT                               3652    84.83 %
    STEWARD                             427     9.92 %
    ORACLE                              226     5.25 %

  [mobo/web]  timestamped=177  charged intervals=93

  (b) WC-B wall clock share mobo/web  (total s = 22996; distinct phases = 6)
    WAIT                              11543    50.20 %
    STEWARD                            8850    38.48 %
    ORACLE                             1868     8.12 %
    PLAN                                624     2.71 %
    READY                                60     0.26 %
    RESTART                              51     0.22 %

  [anvil/local]  timestamped=266  charged intervals=77

  (b) WC-B wall clock share anvil/local  (total s = 55167; distinct phases = 5)
    ORACLE                            52264    94.74 %
    STEWARD                            1750     3.17 %
    WAIT                               1104     2.00 %
    MERGE                                49     0.09 %
    SETUP                                 0     0.00 %

  [anvil/web]  timestamped=275  charged intervals=74

  (b) WC-B wall clock share anvil/web  (total s = 115904; distinct phases = 5)
    ORACLE                           107216    92.50 %
    STEWARD                            4665     4.02 %
    PLAN                               3762     3.25 %
    STOP                                202     0.17 %
    SETUP                                59     0.05 %

==============================================================================
(c) PHASE SHARE BY WALL CLOCK — evidence_tier == derived ONLY
==============================================================================

  [mobo/local] derived-only  carriers=0  intervals=0

  (c) derived-only wall clock share mobo/local  (total s = 0; distinct phases = 0)
  -- empty --

  [mobo/web] derived-only  carriers=0  intervals=0

  (c) derived-only wall clock share mobo/web  (total s = 0; distinct phases = 0)
  -- empty --

  [anvil/local] derived-only  carriers=19  intervals=12

  (c) derived-only wall clock share anvil/local  (total s = 6207; distinct phases = 2)
    ORACLE                             4735    76.28 %
    STEWARD                            1472    23.72 %

  [anvil/web] derived-only  carriers=16  intervals=12

  (c) derived-only wall clock share anvil/web  (total s = 13083; distinct phases = 3)
    ORACLE                             8475    64.78 %
    STEWARD                            2675    20.45 %
    PLAN                               1933    14.77 %

==============================================================================
(c2) PHASE SHARE BY WALL CLOCK — PER TIER (for the H040 'restricted to recorded tier' reading)
==============================================================================

  [mobo/local]
    tier=recorded        carriers=189 intervals=188 total=    17629s | STEWARD 52.97%, WAIT 29.08%, ORACLE 17.95%
    tier=derived         records=87 phase-bearing+timed=0 chargeable intervals=0 -> no wall clock; NOT COMPUTABLE
    tier=reconstructed   0 records in this lane -> UNKNOWN / NOT COMPUTABLE (not zero)

  [mobo/web]
    tier=recorded        0 records in this lane -> UNKNOWN / NOT COMPUTABLE (not zero)
    tier=derived         records=46 phase-bearing+timed=0 chargeable intervals=0 -> no wall clock; NOT COMPUTABLE
    tier=reconstructed   carriers= 93 intervals= 92 total=    24873s | WAIT 43.63%, STEWARD 42.01%, ORACLE 8.53%, RESTART 2.80%, PLAN 2.79%, READY 0.24%

  [anvil/local]
    tier=recorded        carriers= 36 intervals= 33 total=     7754s | ORACLE 55.47%, WAIT 32.62%, STEWARD 11.92%
    tier=derived         carriers= 19 intervals= 12 total=     6207s | ORACLE 76.28%, STEWARD 23.72%
    tier=reconstructed   carriers= 28 intervals= 18 total=     3561s | ORACLE 61.13%, WAIT 30.22%, STEWARD 7.19%, MERGE 1.46%, SETUP 0.00%

  [anvil/web]
    tier=recorded        0 records in this lane -> UNKNOWN / NOT COMPUTABLE (not zero)
    tier=derived         carriers= 16 intervals= 12 total=    13083s | ORACLE 64.78%, STEWARD 20.45%, PLAN 14.77%
    tier=reconstructed   carriers= 59 intervals= 54 total=    96609s | ORACLE 73.76%, PLAN 18.14%, STEWARD 8.04%, SETUP 0.06%

==============================================================================
(d) PHASE SHARE BY EVENT COUNT
==============================================================================

  [mobo/local]  phase-bearing events=189 (of 287 lane records)

  (d) event-count share mobo/local  (total events = 189; distinct phases = 3)
    WAIT                                101    53.44 %
    STEWARD                              53    28.04 %
    ORACLE                               35    18.52 %

  [mobo/web]  phase-bearing events=93 (of 177 lane records)

  (d) event-count share mobo/web  (total events = 93; distinct phases = 6)
    WAIT                                 42    45.16 %
    STEWARD                              24    25.81 %
    ORACLE                               22    23.66 %
    RESTART                               2     2.15 %
    PLAN                                  2     2.15 %
    READY                                 1     1.08 %

  [anvil/local]  phase-bearing events=155 (of 633 lane records)

  (d) event-count share anvil/local  (total events = 155; distinct phases = 6)
    WAIT                                 65    41.94 %
    ORACLE                               61    39.35 %
    STEWARD                              21    13.55 %
    MERGE                                 4     2.58 %
    SETUP                                 3     1.94 %
    STOP                                  1     0.65 %

  [anvil/web]  phase-bearing events=82 (of 401 lane records)

  (d) event-count share anvil/web  (total events = 82; distinct phases = 7)
    ORACLE                               49    59.76 %
    STEWARD                              14    17.07 %
    PLAN                                 11    13.41 %
    WAIT                                  3     3.66 %
    SETUP                                 3     3.66 %
    ORCHESTRATE                           1     1.22 %
    STOP                                  1     1.22 %


  --- (d2) event-count share per (lane, tier) ---
    mobo/local/recorded: n=189 | WAIT 53.44%, STEWARD 28.04%, ORACLE 18.52%
    mobo/local/derived: 87 records, 0 phase-bearing -> not computable
    mobo/local/reconstructed: 0 records -> UNKNOWN / NOT COMPUTABLE
    mobo/web/recorded: 0 records -> UNKNOWN / NOT COMPUTABLE
    mobo/web/derived: 46 records, 0 phase-bearing -> not computable
    mobo/web/reconstructed: n= 93 | WAIT 45.16%, STEWARD 25.81%, ORACLE 23.66%, RESTART 2.15%, PLAN 2.15%, READY 1.08%
    anvil/local/recorded: n=108 | WAIT 55.56%, ORACLE 30.56%, STEWARD 12.04%, SETUP 1.85%
    anvil/local/derived: n= 19 | ORACLE 68.42%, STEWARD 31.58%
    anvil/local/reconstructed: n= 28 | ORACLE 53.57%, WAIT 17.86%, MERGE 14.29%, STEWARD 7.14%, SETUP 3.57%, STOP 3.57%
    anvil/web/recorded: 0 records -> UNKNOWN / NOT COMPUTABLE
    anvil/web/derived: n= 16 | ORACLE 62.50%, STEWARD 18.75%, PLAN 18.75%
    anvil/web/reconstructed: n= 66 | ORACLE 59.09%, STEWARD 16.67%, PLAN 12.12%, WAIT 4.55%, SETUP 4.55%, ORCHESTRATE 1.52%, STOP 1.52%

==============================================================================
(e) PHASE SHARE BY DISTINCT ITERATION
==============================================================================

  [mobo/local]  qualifying events=185  distinct iterations=26
    (share = distinct iterations in which the phase appears / sum of that count over phases)

  (e) distinct-iteration share mobo/local  (total iteration-appearances = 31; distinct phases = 3)
    WAIT                                 16    51.61 %
    STEWARD                               8    25.81 %
    ORACLE                                7    22.58 %
    phase coverage of the 26 iterations: WAIT 16/26 (61.5%), STEWARD 8/26 (30.8%), ORACLE 7/26 (26.9%)

  [mobo/web]  qualifying events=90  distinct iterations=9
    (share = distinct iterations in which the phase appears / sum of that count over phases)

  (e) distinct-iteration share mobo/web  (total iteration-appearances = 21; distinct phases = 4)
    WAIT                                  9    42.86 %
    STEWARD                               6    28.57 %
    ORACLE                                5    23.81 %
    PLAN                                  1     4.76 %
    phase coverage of the 9 iterations: WAIT 9/9 (100.0%), STEWARD 6/9 (66.7%), ORACLE 5/9 (55.6%), PLAN 1/9 (11.1%)

  [anvil/local]  qualifying events=95  distinct iterations=14
    (share = distinct iterations in which the phase appears / sum of that count over phases)

  (e) distinct-iteration share anvil/local  (total iteration-appearances = 20; distinct phases = 4)
    ORACLE                                7    35.00 %
    WAIT                                  7    35.00 %
    STEWARD                               5    25.00 %
    SETUP                                 1     5.00 %
    phase coverage of the 14 iterations: ORACLE 7/14 (50.0%), WAIT 7/14 (50.0%), STEWARD 5/14 (35.7%), SETUP 1/14 (7.1%)

  [anvil/web]  qualifying events=44  distinct iterations=13
    (share = distinct iterations in which the phase appears / sum of that count over phases)

  (e) distinct-iteration share anvil/web  (total iteration-appearances = 19; distinct phases = 4)
    ORACLE                                8    42.11 %
    STEWARD                               6    31.58 %
    PLAN                                  4    21.05 %
    WAIT                                  1     5.26 %
    phase coverage of the 13 iterations: ORACLE 8/13 (61.5%), STEWARD 6/13 (46.2%), PLAN 4/13 (30.8%), WAIT 1/13 (7.7%)

==============================================================================
(f) DISTINCT PHASES PER ITERATION — recorded vs reconstructed
==============================================================================

  --- per (lane, tier) ---
    mobo/local/recorded                          iterations= 26 mean=1.192 median= 1.0 min=1 max=2 dist={1: 21, 2: 5}
    mobo/local/derived                           0 iterations -> UNKNOWN / NOT COMPUTABLE
    mobo/local/reconstructed               0 records -> UNKNOWN / NOT COMPUTABLE
    mobo/web/recorded                    0 records -> UNKNOWN / NOT COMPUTABLE
    mobo/web/derived                             0 iterations -> UNKNOWN / NOT COMPUTABLE
    mobo/web/reconstructed                       iterations=  9 mean=2.333 median= 2.0 min=2 max=3 dist={2: 6, 3: 3}
    anvil/local/recorded                         iterations= 49 mean=1.000 median= 1.0 min=1 max=1 dist={1: 49}
    anvil/local/derived                          0 iterations -> UNKNOWN / NOT COMPUTABLE
    anvil/local/reconstructed                    iterations= 18 mean=1.000 median= 1.0 min=1 max=1 dist={1: 18}
    anvil/web/recorded                    0 records -> UNKNOWN / NOT COMPUTABLE
    anvil/web/derived                            0 iterations -> UNKNOWN / NOT COMPUTABLE
    anvil/web/reconstructed                      iterations= 36 mean=1.056 median= 1.0 min=1 max=2 dist={1: 34, 2: 2}

  --- pooled by tier (all lanes) ---
    ALL LANES / recorded                         iterations= 75 mean=1.067 median= 1.0 min=1 max=2 dist={1: 70, 2: 5}
    ALL LANES / derived                          0 iterations -> UNKNOWN / NOT COMPUTABLE
    ALL LANES / reconstructed                    iterations= 63 mean=1.222 median= 1.0 min=1 max=3 dist={1: 52, 2: 8, 3: 3}

  --- per lane, ALL tiers pooled (an iteration's full phase set) ---
    mobo/local (all tiers)                       iterations= 26 mean=1.192 median= 1.0 min=1 max=2 dist={1: 21, 2: 5}
    mobo/web (all tiers)                         iterations=  9 mean=2.333 median= 2.0 min=2 max=3 dist={2: 6, 3: 3}
    anvil/local (all tiers)                      iterations= 49 mean=1.000 median= 1.0 min=1 max=1 dist={1: 49}
    anvil/web (all tiers)                        iterations= 36 mean=1.056 median= 1.0 min=1 max=2 dist={1: 34, 2: 2}

  --- 'recorded lanes' vs 'reconstructed lanes' as whole lanes ---
      recorded-bearing lanes = mobo/local, anvil/local; no-recorded lanes = mobo/web, anvil/web
    recorded-bearing lanes (mobo+anvil local)    iterations= 75 mean=1.067 median= 1.0 min=1 max=2 dist={1: 70, 2: 5}
    no-recorded lanes (mobo+anvil web)           iterations= 45 mean=1.311 median= 1.0 min=1 max=3 dist={1: 34, 2: 8, 3: 3}

    pooled mean distinct-phases-per-iteration: recorded 1.067 vs reconstructed 1.222 (ratio 0.87x)

==============================================================================
ORACLE SHARE ROLL-UP (the number under attack)
==============================================================================
lane            WC-A all  WC-B all  derived WC   recorded WC  event count  distinct iter
mobo/local        17.95%     5.25%     NOphase        17.95%       18.52%         22.58%
mobo/web           8.53%     8.12%     NOphase       UNKNOWN       23.66%         23.81%
anvil/local       91.73%    94.74%      76.28%        55.47%       39.35%         35.00%
anvil/web         79.66%    92.50%      64.78%       UNKNOWN       59.76%         42.11%

UNKNOWN = the lane has no records of that tier at all; per the plan's H040 note this cell is 'unknown / not computable', NOT zero and NOT a null result.
NOphase = the tier exists in that lane but carries 0 phase-bearing rows, so the share is not computable there either (also not zero).

==============================================================================
PROVENANCE
==============================================================================
provenance: in=1650 out=1650 dropped=0 (harness.load(): full corpus, no filter)
provenance: in=1650 out=1157 dropped=493 ((a) keep rows with a parsable timestamp_utc)
provenance: in=1157 out=465 dropped=692 ((a) phase-bearing subset of timestamped rows)
provenance: in=1650 out=616 dropped=1034 ((a2) H040: restrict to repo=='mobo')
provenance: in=287 out=200 dropped=87 ((a2) mobo lane=local, tier=recorded)
provenance: in=177 out=131 dropped=46 ((a2) mobo lane=web, tier=reconstructed)
provenance: in=200 out=200 dropped=0 ((a2) mobo/local/recorded: timestamped only)
provenance: in=131 out=131 dropped=0 ((a2) mobo/web/reconstructed: timestamped only)
provenance: in=200 out=200 dropped=0 ((a2) overlap: mobo/local/recorded timed)
provenance: in=131 out=131 dropped=0 ((a2) overlap: mobo/web/reconstructed timed)
provenance: in=200 out=200 dropped=0 ((a2) overlap: mobo/local/recorded timed)
provenance: in=131 out=131 dropped=0 ((a2) overlap: mobo/web/reconstructed timed)
provenance: in=200 out=200 dropped=0 ((a2) overlap mobo/local/recorded: timestamped)
provenance: in=200 out=200 dropped=0 ((a2) overlap mobo/local/recorded: restrict to common window)
provenance: in=131 out=131 dropped=0 ((a2) overlap mobo/web/reconstructed: timestamped)
provenance: in=131 out=104 dropped=27 ((a2) overlap mobo/web/reconstructed: restrict to common window)
provenance: in=287 out=287 dropped=0 ((b) mobo/local: timestamped)
provenance: in=287 out=189 dropped=98 ((b) mobo/local: phase-bearing)
provenance: in=177 out=177 dropped=0 ((b) mobo/web: timestamped)
provenance: in=177 out=93 dropped=84 ((b) mobo/web: phase-bearing)
provenance: in=633 out=266 dropped=367 ((b) anvil/local: timestamped)
provenance: in=266 out=83 dropped=183 ((b) anvil/local: phase-bearing)
provenance: in=401 out=275 dropped=126 ((b) anvil/web: timestamped)
provenance: in=275 out=75 dropped=200 ((b) anvil/web: phase-bearing)
provenance: in=287 out=287 dropped=0 ((b/WC-B) mobo/local: timestamped)
provenance: in=177 out=177 dropped=0 ((b/WC-B) mobo/web: timestamped)
provenance: in=633 out=266 dropped=367 ((b/WC-B) anvil/local: timestamped)
provenance: in=401 out=275 dropped=126 ((b/WC-B) anvil/web: timestamped)
provenance: in=287 out=87 dropped=200 ((c) mobo/local: tier==derived)
provenance: in=87 out=87 dropped=0 ((c) mobo/local derived: timestamped)
provenance: in=87 out=0 dropped=87 ((c) mobo/local derived: phase-bearing)
provenance: in=177 out=46 dropped=131 ((c) mobo/web: tier==derived)
provenance: in=46 out=46 dropped=0 ((c) mobo/web derived: timestamped)
provenance: in=46 out=0 dropped=46 ((c) mobo/web derived: phase-bearing)
provenance: in=633 out=77 dropped=556 ((c) anvil/local: tier==derived)
provenance: in=77 out=77 dropped=0 ((c) anvil/local derived: timestamped)
provenance: in=77 out=19 dropped=58 ((c) anvil/local derived: phase-bearing)
provenance: in=401 out=108 dropped=293 ((c) anvil/web: tier==derived)
provenance: in=108 out=108 dropped=0 ((c) anvil/web derived: timestamped)
provenance: in=108 out=16 dropped=92 ((c) anvil/web derived: phase-bearing)
provenance: in=287 out=200 dropped=87 ((c2) mobo/local: tier==recorded)
provenance: in=200 out=200 dropped=0 ((c2) mobo/local/recorded: timestamped)
provenance: in=200 out=189 dropped=11 ((c2) mobo/local/recorded: phase-bearing)
provenance: in=287 out=87 dropped=200 ((c2) mobo/local: tier==derived)
provenance: in=87 out=87 dropped=0 ((c2) mobo/local/derived: timestamped)
provenance: in=87 out=0 dropped=87 ((c2) mobo/local/derived: phase-bearing)
provenance: in=287 out=0 dropped=287 ((c2) mobo/local: tier==reconstructed)
provenance: in=177 out=0 dropped=177 ((c2) mobo/web: tier==recorded)
provenance: in=177 out=46 dropped=131 ((c2) mobo/web: tier==derived)
provenance: in=46 out=46 dropped=0 ((c2) mobo/web/derived: timestamped)
provenance: in=46 out=0 dropped=46 ((c2) mobo/web/derived: phase-bearing)
provenance: in=177 out=131 dropped=46 ((c2) mobo/web: tier==reconstructed)
provenance: in=131 out=131 dropped=0 ((c2) mobo/web/reconstructed: timestamped)
provenance: in=131 out=93 dropped=38 ((c2) mobo/web/reconstructed: phase-bearing)
provenance: in=633 out=360 dropped=273 ((c2) anvil/local: tier==recorded)
provenance: in=360 out=104 dropped=256 ((c2) anvil/local/recorded: timestamped)
provenance: in=104 out=36 dropped=68 ((c2) anvil/local/recorded: phase-bearing)
provenance: in=633 out=77 dropped=556 ((c2) anvil/local: tier==derived)
provenance: in=77 out=77 dropped=0 ((c2) anvil/local/derived: timestamped)
provenance: in=77 out=19 dropped=58 ((c2) anvil/local/derived: phase-bearing)
provenance: in=633 out=196 dropped=437 ((c2) anvil/local: tier==reconstructed)
provenance: in=196 out=85 dropped=111 ((c2) anvil/local/reconstructed: timestamped)
provenance: in=85 out=28 dropped=57 ((c2) anvil/local/reconstructed: phase-bearing)
provenance: in=401 out=0 dropped=401 ((c2) anvil/web: tier==recorded)
provenance: in=401 out=108 dropped=293 ((c2) anvil/web: tier==derived)
provenance: in=108 out=108 dropped=0 ((c2) anvil/web/derived: timestamped)
provenance: in=108 out=16 dropped=92 ((c2) anvil/web/derived: phase-bearing)
provenance: in=401 out=293 dropped=108 ((c2) anvil/web: tier==reconstructed)
provenance: in=293 out=167 dropped=126 ((c2) anvil/web/reconstructed: timestamped)
provenance: in=167 out=59 dropped=108 ((c2) anvil/web/reconstructed: phase-bearing)
provenance: in=287 out=189 dropped=98 ((d) mobo/local: phase-bearing (no time filter))
provenance: in=177 out=93 dropped=84 ((d) mobo/web: phase-bearing (no time filter))
provenance: in=633 out=155 dropped=478 ((d) anvil/local: phase-bearing (no time filter))
provenance: in=401 out=82 dropped=319 ((d) anvil/web: phase-bearing (no time filter))
provenance: in=287 out=185 dropped=102 ((e) mobo/local: phase-bearing AND iteration non-null)
provenance: in=177 out=90 dropped=87 ((e) mobo/web: phase-bearing AND iteration non-null)
provenance: in=633 out=95 dropped=538 ((e) anvil/local: phase-bearing AND iteration non-null)
provenance: in=401 out=44 dropped=357 ((e) anvil/web: phase-bearing AND iteration non-null)
provenance: in=1650 out=560 dropped=1090 ((f) pooled: tier==recorded)
provenance: in=1650 out=383 dropped=1267 ((f) pooled: tier==derived)
provenance: in=1650 out=707 dropped=943 ((f) pooled: tier==reconstructed)
provenance: in=1650 out=920 dropped=730 ((f) lanes that contain a recorded tier)
provenance: in=1650 out=578 dropped=1072 ((f) lanes with no recorded tier (web lanes))
```

## 4. Provenance lines (`harness.dump_provenance()`)

```text
provenance: in=1650 out=1650 dropped=0 (harness.load(): full corpus, no filter)
provenance: in=1650 out=1157 dropped=493 ((a) keep rows with a parsable timestamp_utc)
provenance: in=1157 out=465 dropped=692 ((a) phase-bearing subset of timestamped rows)
provenance: in=1650 out=616 dropped=1034 ((a2) H040: restrict to repo=='mobo')
provenance: in=287 out=200 dropped=87 ((a2) mobo lane=local, tier=recorded)
provenance: in=177 out=131 dropped=46 ((a2) mobo lane=web, tier=reconstructed)
provenance: in=200 out=200 dropped=0 ((a2) mobo/local/recorded: timestamped only)
provenance: in=131 out=131 dropped=0 ((a2) mobo/web/reconstructed: timestamped only)
provenance: in=200 out=200 dropped=0 ((a2) overlap: mobo/local/recorded timed)
provenance: in=131 out=131 dropped=0 ((a2) overlap: mobo/web/reconstructed timed)
provenance: in=200 out=200 dropped=0 ((a2) overlap: mobo/local/recorded timed)
provenance: in=131 out=131 dropped=0 ((a2) overlap: mobo/web/reconstructed timed)
provenance: in=200 out=200 dropped=0 ((a2) overlap mobo/local/recorded: timestamped)
provenance: in=200 out=200 dropped=0 ((a2) overlap mobo/local/recorded: restrict to common window)
provenance: in=131 out=131 dropped=0 ((a2) overlap mobo/web/reconstructed: timestamped)
provenance: in=131 out=104 dropped=27 ((a2) overlap mobo/web/reconstructed: restrict to common window)
provenance: in=287 out=287 dropped=0 ((b) mobo/local: timestamped)
provenance: in=287 out=189 dropped=98 ((b) mobo/local: phase-bearing)
provenance: in=177 out=177 dropped=0 ((b) mobo/web: timestamped)
provenance: in=177 out=93 dropped=84 ((b) mobo/web: phase-bearing)
provenance: in=633 out=266 dropped=367 ((b) anvil/local: timestamped)
provenance: in=266 out=83 dropped=183 ((b) anvil/local: phase-bearing)
provenance: in=401 out=275 dropped=126 ((b) anvil/web: timestamped)
provenance: in=275 out=75 dropped=200 ((b) anvil/web: phase-bearing)
provenance: in=287 out=287 dropped=0 ((b/WC-B) mobo/local: timestamped)
provenance: in=177 out=177 dropped=0 ((b/WC-B) mobo/web: timestamped)
provenance: in=633 out=266 dropped=367 ((b/WC-B) anvil/local: timestamped)
provenance: in=401 out=275 dropped=126 ((b/WC-B) anvil/web: timestamped)
provenance: in=287 out=87 dropped=200 ((c) mobo/local: tier==derived)
provenance: in=87 out=87 dropped=0 ((c) mobo/local derived: timestamped)
provenance: in=87 out=0 dropped=87 ((c) mobo/local derived: phase-bearing)
provenance: in=177 out=46 dropped=131 ((c) mobo/web: tier==derived)
provenance: in=46 out=46 dropped=0 ((c) mobo/web derived: timestamped)
provenance: in=46 out=0 dropped=46 ((c) mobo/web derived: phase-bearing)
provenance: in=633 out=77 dropped=556 ((c) anvil/local: tier==derived)
provenance: in=77 out=77 dropped=0 ((c) anvil/local derived: timestamped)
provenance: in=77 out=19 dropped=58 ((c) anvil/local derived: phase-bearing)
provenance: in=401 out=108 dropped=293 ((c) anvil/web: tier==derived)
provenance: in=108 out=108 dropped=0 ((c) anvil/web derived: timestamped)
provenance: in=108 out=16 dropped=92 ((c) anvil/web derived: phase-bearing)
provenance: in=287 out=200 dropped=87 ((c2) mobo/local: tier==recorded)
provenance: in=200 out=200 dropped=0 ((c2) mobo/local/recorded: timestamped)
provenance: in=200 out=189 dropped=11 ((c2) mobo/local/recorded: phase-bearing)
provenance: in=287 out=87 dropped=200 ((c2) mobo/local: tier==derived)
provenance: in=87 out=87 dropped=0 ((c2) mobo/local/derived: timestamped)
provenance: in=87 out=0 dropped=87 ((c2) mobo/local/derived: phase-bearing)
provenance: in=287 out=0 dropped=287 ((c2) mobo/local: tier==reconstructed)
provenance: in=177 out=0 dropped=177 ((c2) mobo/web: tier==recorded)
provenance: in=177 out=46 dropped=131 ((c2) mobo/web: tier==derived)
provenance: in=46 out=46 dropped=0 ((c2) mobo/web/derived: timestamped)
provenance: in=46 out=0 dropped=46 ((c2) mobo/web/derived: phase-bearing)
provenance: in=177 out=131 dropped=46 ((c2) mobo/web: tier==reconstructed)
provenance: in=131 out=131 dropped=0 ((c2) mobo/web/reconstructed: timestamped)
provenance: in=131 out=93 dropped=38 ((c2) mobo/web/reconstructed: phase-bearing)
provenance: in=633 out=360 dropped=273 ((c2) anvil/local: tier==recorded)
provenance: in=360 out=104 dropped=256 ((c2) anvil/local/recorded: timestamped)
provenance: in=104 out=36 dropped=68 ((c2) anvil/local/recorded: phase-bearing)
provenance: in=633 out=77 dropped=556 ((c2) anvil/local: tier==derived)
provenance: in=77 out=77 dropped=0 ((c2) anvil/local/derived: timestamped)
provenance: in=77 out=19 dropped=58 ((c2) anvil/local/derived: phase-bearing)
provenance: in=633 out=196 dropped=437 ((c2) anvil/local: tier==reconstructed)
provenance: in=196 out=85 dropped=111 ((c2) anvil/local/reconstructed: timestamped)
provenance: in=85 out=28 dropped=57 ((c2) anvil/local/reconstructed: phase-bearing)
provenance: in=401 out=0 dropped=401 ((c2) anvil/web: tier==recorded)
provenance: in=401 out=108 dropped=293 ((c2) anvil/web: tier==derived)
provenance: in=108 out=108 dropped=0 ((c2) anvil/web/derived: timestamped)
provenance: in=108 out=16 dropped=92 ((c2) anvil/web/derived: phase-bearing)
provenance: in=401 out=293 dropped=108 ((c2) anvil/web: tier==reconstructed)
provenance: in=293 out=167 dropped=126 ((c2) anvil/web/reconstructed: timestamped)
provenance: in=167 out=59 dropped=108 ((c2) anvil/web/reconstructed: phase-bearing)
provenance: in=287 out=189 dropped=98 ((d) mobo/local: phase-bearing (no time filter))
provenance: in=177 out=93 dropped=84 ((d) mobo/web: phase-bearing (no time filter))
provenance: in=633 out=155 dropped=478 ((d) anvil/local: phase-bearing (no time filter))
provenance: in=401 out=82 dropped=319 ((d) anvil/web: phase-bearing (no time filter))
provenance: in=287 out=185 dropped=102 ((e) mobo/local: phase-bearing AND iteration non-null)
provenance: in=177 out=90 dropped=87 ((e) mobo/web: phase-bearing AND iteration non-null)
provenance: in=633 out=95 dropped=538 ((e) anvil/local: phase-bearing AND iteration non-null)
provenance: in=401 out=44 dropped=357 ((e) anvil/web: phase-bearing AND iteration non-null)
provenance: in=1650 out=560 dropped=1090 ((f) pooled: tier==recorded)
provenance: in=1650 out=383 dropped=1267 ((f) pooled: tier==derived)
provenance: in=1650 out=707 dropped=943 ((f) pooled: tier==reconstructed)
provenance: in=1650 out=920 dropped=730 ((f) lanes that contain a recorded tier)
provenance: in=1650 out=578 dropped=1072 ((f) lanes with no recorded tier (web lanes))
```

## 5. Headline numbers (transcribed from §3, no interpretation)

### ORACLE share, the number under attack

| lane | WC-A all tiers | WC-B all tiers | derived-only WC | recorded-only WC | event count | distinct iteration |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| mobo/local | 17.95 % | 5.25 % | *not computable* | 17.95 % | 18.52 % | 22.58 % |
| mobo/web | 8.53 % | 8.12 % | *not computable* | **unknown / not computable** | 23.66 % | 23.81 % |
| anvil/local | 91.73 % | 94.74 % | 76.28 % | 55.47 % | 39.35 % | 35.00 % |
| **anvil/web** | **79.66 %** | **92.50 %** | **64.78 %** | **unknown / not computable** | **59.76 %** | **42.11 %** |

Two distinct non-numbers appear above and are kept distinct:

* **unknown / not computable** — the lane holds **zero records of that tier**.
  `anvil/web` has **no `recorded` tier at all** (0 of 401 records), so the
  recorded-vs-reconstructed share comparison **cannot be run inside the lane
  where the 72 % lives**. Per the plan's H040 note this cell is reported as
  unknown; it is **not** zero, **not** a null result, and **not** evidence of
  fidelity. `mobo/web` is in the same position (0 recorded records).
* **not computable** (mobo derived cells) — the tier exists in the lane
  (mobo/local 87 derived records, mobo/web 46) but **none of them carries a
  `phase`**, so no derived-only share exists there. Also not zero.

Per-tier anvil/web wall clock (from `(c2)`), the only within-lane tier contrast
that is computable there: `derived` ORACLE 64.78 % (16 carriers, 12 intervals,
13 083 s) vs `reconstructed` ORACLE 73.76 % (59 carriers, 54 intervals,
96 609 s). Per-tier event count (from `(d2)`): `derived` ORACLE 62.50 % (n=16)
vs `reconstructed` ORACLE 59.09 % (n=66).

### (a) Interval distribution by tier

Chains cut at `(repo, lane, round, tier)`; consecutive same-tier events.

| scope | tier | n intervals | mean | median | p90 | max |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| all | recorded | 297 | 257.9 s | 1.0 s | 382 s | 20 547 s |
| all | derived | 365 | 1 645.2 s | 207.0 s | 1 443 s | 317 052 s |
| all | reconstructed | 446 | 462.3 s | 38.0 s | 664 s | 47 123 s |
| mobo | recorded | 199 | 88.6 s | 1.0 s | 309 s | 3 860 s |
| mobo | derived | 193 | 2 146.4 s | 141.0 s | 832 s | 317 052 s |
| mobo | reconstructed | 214 | 403.6 s | 22.5 s | 806 s | 14 412 s |
| anvil | recorded | 98 | 601.7 s | 2.0 s | 641 s | 20 547 s |
| anvil | derived | 172 | 1 082.8 s | 316.0 s | 1 964 s | 34 604 s |
| anvil | reconstructed | 232 | 516.4 s | 60.0 s | 632 s | 47 123 s |

Reconstructed ÷ recorded interval ratio: **all repos pooled — mean 1.79×,
median 38.00×**; **mobo — mean 4.55×, median 22.50×**; **anvil — mean 0.86×,
median 30.00×**. Mean and median point in opposite directions on the pooled and
anvil rows; both are emitted.

### (a2) H040 density comparison — `repo=="mobo"` only, same day (2026-08-20)

| group | n (timestamped) | first | last | span | events/hour | mean interval | median interval |
| --- | ---: | --- | --- | ---: | ---: | ---: | ---: |
| mobo/local recorded | 200 | 08:55:31Z | 13:49:30Z | 4.8997 h | **40.819** | 88.6 s | 1.0 s |
| mobo/web reconstructed | 131 | 08:24:10Z | 16:15:00Z | 7.8472 h | **16.694** | 217.3 s | 43.0 s |

* Density ratio recorded ÷ reconstructed: **2.45×**.
* Interval ratio reconstructed ÷ recorded: mean **2.45×**, median **43.00×**.
* Restricted to the common overlap window 08:55:31Z–13:49:30Z (4.8997 h):
  recorded 200 events = 40.819 ev/h; reconstructed 104 events = 21.226 ev/h —
  ratio **1.92×**.
* Both groups cover exactly one calendar day, `2026-08-20`, in the same
  repository, as the plan requires.

### (f) Distinct phases per iteration

Iteration groups are keyed `(repo, lane, round, iteration)`.

| group | iterations | mean | median | min | max | distribution |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| mobo/local recorded | 26 | 1.192 | 1.0 | 1 | 2 | {1: 21, 2: 5} |
| mobo/web reconstructed | 9 | 2.333 | 2.0 | 2 | 3 | {2: 6, 3: 3} |
| anvil/local recorded | 49 | 1.000 | 1.0 | 1 | 1 | {1: 49} |
| anvil/local reconstructed | 18 | 1.000 | 1.0 | 1 | 1 | {1: 18} |
| anvil/web reconstructed | 36 | 1.056 | 1.0 | 1 | 2 | {1: 34, 2: 2} |
| **pooled recorded (all lanes)** | 75 | **1.067** | 1.0 | 1 | 2 | {1: 70, 2: 5} |
| **pooled reconstructed (all lanes)** | 63 | **1.222** | 1.0 | 1 | 3 | {1: 52, 2: 8, 3: 3} |
| recorded-bearing lanes (mobo+anvil local, all tiers) | 75 | 1.067 | 1.0 | 1 | 2 | {1: 70, 2: 5} |
| no-recorded lanes (mobo+anvil web, all tiers) | 45 | 1.311 | 1.0 | 1 | 3 | {1: 34, 2: 8, 3: 3} |

Pooled recorded ÷ pooled reconstructed mean = **0.87×**. `derived` yields **0
iteration groups anywhere** (no derived row carries both a `phase` and an
`iteration`), so the derived row of this table is unknown / not computable.

### (e) Distinct-iteration shares, all phases

| lane | qualifying events | distinct iterations | shares |
| --- | ---: | ---: | --- |
| mobo/local | 185 | 26 | WAIT 51.61 %, STEWARD 25.81 %, ORACLE 22.58 % |
| mobo/web | 90 | 9 | WAIT 42.86 %, STEWARD 28.57 %, ORACLE 23.81 %, PLAN 4.76 % |
| anvil/local | 95 | 14 | ORACLE 35.00 %, WAIT 35.00 %, STEWARD 25.00 %, SETUP 5.00 % |
| anvil/web | 44 | 13 | ORACLE 42.11 %, STEWARD 31.58 %, PLAN 21.05 %, WAIT 5.26 % |

## 6. Data-limit notes — what dropped out, and surviving n

### Missing timestamps (the plan's 48 % anvil limit)

`harness.ts()` returns a datetime for **1157 of 1650** records; **493 dropped**
(29.9 % of the corpus). Every dropped record is anvil: **367 of 633
anvil/local** and **126 of 401 anvil/web** — 493 of 1034 anvil rows = **47.7 %**,
the plan's 48 %. No mobo record lost a timestamp. Every wall-clock and interval
figure for the anvil lanes therefore runs on the surviving half.

Surviving n by `(repo, lane, evidence_tier)`, timestamped / total:

| repo | lane | tier | timestamped / total | % |
| --- | --- | --- | ---: | ---: |
| anvil | local | derived | 77 / 77 | 100.0 % |
| anvil | local | reconstructed | 85 / 196 | 43.4 % |
| anvil | local | recorded | 104 / 360 | 28.9 % |
| anvil | web | derived | 108 / 108 | 100.0 % |
| anvil | web | reconstructed | 167 / 293 | 57.0 % |
| anvil | web | **recorded** | **0 / 0** | **tier absent** |
| mobo | local | derived | 87 / 87 | 100.0 % |
| mobo | local | recorded | 200 / 200 | 100.0 % |
| mobo | web | derived | 46 / 46 | 100.0 % |
| mobo | web | reconstructed | 131 / 131 | 100.0 % |
| mobo | ledger-local | derived / reconstructed | 17 / 17, 61 / 61 | 100.0 % |
| mobo | ledger-web | derived / reconstructed | 44 / 44, 23 / 23 | 100.0 % |
| mobo | runner | derived / reconstructed | 4 / 4, 3 / 3 | 100.0 % |

The loss is **not uniform across tiers**: anvil/local `recorded` keeps only
28.9 % of its rows while anvil/local `derived` keeps 100 %. Any anvil wall-clock
tier contrast is therefore between differently-decimated samples. This is a
property of the corpus, reported here, not a ruling on the hypotheses.

### Missing `phase`

`phase` is null on **1106 of 1650** records; 544 are phase-bearing. Per run
lane: mobo/local 189 of 287, mobo/web 93 of 177, anvil/local 155 of 633,
anvil/web **82 of 401** (20.4 %). After also requiring a parsed timestamp the
wall-clock carrier counts fall to mobo/local 189, mobo/web 93, anvil/local 83,
anvil/web **75**, and the chargeable-interval counts (WC-A, last event of each
segment excluded) to 188 / 92 / 73 / **69**. The anvil/web wall-clock ORACLE
share thus rests on 69 charged intervals.

### Missing `iteration`

`iteration` is non-null on mobo/local 188, mobo/web 91, anvil/local 95,
anvil/web 47 records. Requiring `phase` **and** `iteration` together leaves
mobo/local 185, mobo/web 90, anvil/local 95, anvil/web **44** — so emission (e)
for anvil/web runs on 44 events across 13 distinct iterations, and emission (f)
for anvil/web on 36 iteration groups.

### Tier absence (the H040 caveat, honoured)

* `anvil/web`: `recorded` = **0 of 401 records**. The recorded-vs-reconstructed
  share comparison **cannot be run in the lane that carries the 72 %**. Reported
  as **unknown / not computable** in every table above; never as 0 %, never as a
  null.
* `mobo/web`: `recorded` = 0 of 177 records — same treatment.
* `mobo/local`: `reconstructed` = 0 of 287 records.
* `mobo/local` and `mobo/web` `derived` rows exist (87 and 46) but carry **no
  `phase`**, so emission (c) is not computable on either mobo lane. The
  derived-only wall-clock reading exists **only** on the two anvil lanes.
* `derived` contributes **0** iteration groups corpus-wide, so the derived row
  of emission (f) is not computable anywhere.

### Other limits carried from the plan and the preflight

* The web lanes of **both** repos have **no machine driver log**; their timing
  is prose-derived. The H040 comparison is consequently across lanes
  (mobo local recorded vs mobo web reconstructed), not within one lane —
  exactly as the plan specifies, and it is the only place a
  recorded-vs-reconstructed density contrast is possible in the same repository
  on the same day.
* Preflight tier drift (`preflight-calibration.md`): ledger-vs-machine drift on
  the three mobo runs is +194 s, +228 s, +5841 s (median 194 s over the 5-pair
  combined set). No drift correction was applied to any figure here; all
  timestamps are used as they stand in `timestamp_utc`.
* Preflight id coverage (~34 % of events carry any id; the recorded tier is
  nearly id-blind at 0.7 % nonempty) does **not** bite this query — Q01 reads no
  `ids_referenced`, so `ids_for()` / `key_for()` are not exercised.
* Emissions (d) and (e) need no timestamp and are the only fully-populated
  readings in this file, as the plan states; they are still gated by the
  `phase` / `iteration` nulls quantified above.
* Harness gap: none. Nothing in this query required a capability
  `harness.py` does not expose; everything beyond `load()` / `filter_tier()` /
  `ts()` / `provenance()` is computed downstream in `q01.py`, per the contract.

### Non-run-lane rows

The plan's "all four lanes" is read as the four run lanes (mobo local, mobo web,
anvil local, anvil web) for emissions (b)–(f). The auxiliary mobo lanes
(`ledger-local` 78, `ledger-web` 67, `runner` 7 records) are **included** in
emission (a)'s per-tier interval pools, per-`(repo, lane, tier)` events-per-hour
table and per-`(lane, phase, tier)` table, and are **excluded** from the
phase-share tables (b)–(f). `mobo/ledger-local` carries 25 phase-bearing rows
under 20 distinct ledger row-labels (`RUN STOPPED`, `DRIVER START`, …) that do
not share the run lanes' phase vocabulary; pooling them into a phase share would
mix two vocabularies. Stated as a judgment, not applied silently.
