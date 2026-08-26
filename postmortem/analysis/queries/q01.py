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
