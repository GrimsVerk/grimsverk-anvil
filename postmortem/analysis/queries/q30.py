#!/usr/bin/env python3
"""Q30 — MAX(iteration) per (repo, lane, round) x terminal event class. Serves H038.

Numbers + provenance only. No verdicts.
Run from postmortem/analysis/queries/ (adds ../ to sys.path for the frozen harness).
"""
import sys, os, re, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import harness

print(f"harness {harness.HARNESS_VERSION}")
rows = harness.load()
harness.provenance(1650, len(rows), "harness.load() — full corpus, no tier filter "
                   "(iteration is populated across all three tiers; Q30 needs every round)")

# ---------------------------------------------------------------- field state
n_iter = sum(1 for r in rows if r["iteration"] is not None)
harness.provenance(rows, n_iter, "records with iteration NOT null (the population "
                                 "MAX(iteration) can be computed over)")
n_runid = sum(1 for r in rows if r["run_id"] is not None)
harness.provenance(rows, n_runid, "records with run_id NOT null (run_id is null on "
                                  "ALL 616 mobo records — mobo cannot be split per run "
                                  "by run_id)")
n_round = sum(1 for r in rows if r["round"] is not None)
harness.provenance(rows, n_round, "records with round NOT null (round is null on ALL "
                                  "616 mobo records and on 118 anvil records)")

def canon_round(r):
    """harness module doc / anvil coverage.md §1: round 'final' IS round 3.6 seen from
    the lane branch, not a separate round. key_for() canonicalises it; do the same here."""
    rnd = r["round"]
    return "3.6" if rnd == "final" else (str(rnd) if rnd is not None else "None")

def sort_key(i_r):
    i, r = i_r
    return (r["timestamp_utc"] is None, r["timestamp_utc"] or "", i)

# ------------------------------------------------- terminal-event marker rules
# Mechanical, stated in full so the ruling agent can re-derive them. A marker is
# a regex over (event_subclass, phase, notes, raw). No event is "classified" into
# exactly one bucket here — every marker it matches is reported.
MARKERS = {
    "STOP": re.compile(r"\bSTOPPED\b|\bstopping\b|\bRun stopped\b|\bStopped 20|"
                       r"\bRUN STOPPED\b|\bexit code \d", re.I),
    "RESTART": re.compile(r"\brestart", re.I),
    "OWNER_INTERRUPTION": re.compile(r"\bowner (instruction|restarts|edit|attached)|"
                                     r"SIGTERM|\bTerminated\b|worker_killed|"
                                     r"killed by the web harness", re.I),
    "USAGE_LIMIT_PAUSE": re.compile(r"usage[- ]limit|usage limit|Run paused", re.I),
    "ORCHESTRATE": re.compile(r"\bORCHESTRATE\b"),
}
TERMINAL_SUBCLASSES = {"run_stopped", "run_stop_reason", "run_started",
                       "livelock_counter", "worker_killed", "operator_action"}

def markers_of(r):
    blob = " ".join(str(r.get(f) or "") for f in
                    ("event_subclass", "phase", "notes", "raw"))
    return {name for name, pat in MARKERS.items() if pat.search(blob)}

# --------------------------------------------------------------- aggregation A
def aggregate(keyfn, label):
    g = collections.defaultdict(list)
    for i, r in enumerate(rows):
        g[keyfn(r)].append((i, r))
    out = []
    for k, members in g.items():
        its = [r["iteration"] for _, r in members if r["iteration"] is not None]
        members.sort(key=sort_key)
        # terminal evidence: every event carrying a terminal subclass or a marker,
        # plus the last 3 events in (timestamp, file-order) order.
        term = [r for _, r in members
                if r["event_subclass"] in TERMINAL_SUBCLASSES or markers_of(r)]
        mark = collections.Counter()
        for r in term:
            mark.update(markers_of(r))
        last = [r for _, r in members][-3:]
        last_ts = [r for _, r in members if r["timestamp_utc"]][-3:]
        out.append({
            "key": k,
            "n_events": len(members),
            "n_iter_bearing": len(its),
            "iter_pct": 100.0 * len(its) / len(members),
            "max_iteration": max(its) if its else None,
            "distinct_iterations": len(set(its)),
            "iter_range": (min(its), max(its)) if its else None,
            "markers": dict(mark),
            "terminal_subclasses": dict(collections.Counter(
                r["event_subclass"] for r in term
                if r["event_subclass"] in TERMINAL_SUBCLASSES)),
            "last_events": [(r["timestamp_utc"], r["iteration"], r["event_class"],
                             r["event_subclass"], str(r["raw"] or r["notes"] or "")[:110])
                            for r in last],
            "last_ts_events": [(r["timestamp_utc"], r["iteration"], r["event_class"],
                                r["event_subclass"], sorted(markers_of(r)),
                                str(r["raw"] or r["notes"] or "")[:110])
                               for r in last_ts],
            "n_ts_null": sum(1 for _, r in members if r["timestamp_utc"] is None),
            "orchestrate_events": sum(1 for _, r in members if "ORCHESTRATE" in markers_of(r)),
        })
    out.sort(key=lambda d: (d["max_iteration"] is None, -(d["max_iteration"] or 0), d["key"]))
    return out, label

def show(agg, label):
    print(f"\n{'='*78}\n{label}\n{'='*78}")
    print(f"{'rank':>4} {'repo':<6} {'lane':<13} {'round':<7} {'n_ev':>5} "
          f"{'n_iter':>6} {'iter%':>6} {'MAX(iter)':>9} {'distinct':>8}  markers")
    rank = 0
    for d in agg:
        repo, lane, rnd = d["key"]
        if d["max_iteration"] is None:
            mx = "UNKNOWN"
            rk = "-"
        else:
            rank += 1
            mx = str(d["max_iteration"])
            rk = str(rank)
        mk = ",".join(f"{k}:{v}" for k, v in sorted(d["markers"].items())) or "-"
        print(f"{rk:>4} {repo:<6} {lane:<13} {rnd:<7} {d['n_events']:>5} "
              f"{d['n_iter_bearing']:>6} {d['iter_pct']:>5.1f}% {mx:>9} "
              f"{d['distinct_iterations']:>8}  {mk}")

aggA, lblA = aggregate(lambda r: (r["repo"], r["lane"], str(r["round"])),
                       "A. MAX(iteration) by (repo, lane, RAW round) — rounds with "
                       "iteration entirely null reported as UNKNOWN")
show(aggA, lblA)

aggB, lblB = aggregate(lambda r: (r["repo"], r["lane"], canon_round(r)),
                       "B. Same, with anvil round 'final' canonicalised to '3.6' "
                       "(harness doc / anvil coverage.md §1)")
show(aggB, lblB)

# ---------------------------------------------- iteration population, verbatim
print(f"\n{'='*78}\nC. Iteration-bearing event COUNT per round (the plan's mandatory "
      f"caveat)\n{'='*78}")
print("Rounds where iteration is ENTIRELY NULL -> UNKNOWN, never 'low':")
for d in aggA:
    if d["max_iteration"] is None:
        print(f"  UNKNOWN  {d['key']}  n_events={d['n_events']}  n_iter_bearing=0")
print("\nRounds with a populated iteration field:")
for d in aggA:
    if d["max_iteration"] is not None:
        print(f"  {d['key']}  n_events={d['n_events']}  n_iter_bearing="
              f"{d['n_iter_bearing']} ({d['iter_pct']:.1f}%)  MAX={d['max_iteration']}  "
              f"range={d['iter_range']}  distinct={d['distinct_iterations']}")

# ------------------------------- target round: anvil web 3.2, event-by-event
print(f"\n{'='*78}\nD. TARGET ROUND anvil/web/3.2 (reconstructed tier) — every "
      f"iteration-bearing event\n{'='*78}")
tgt = sorted([(i, r) for i, r in enumerate(rows)
              if r["repo"] == "anvil" and r["lane"] == "web" and str(r["round"]) == "3.2"],
             key=sort_key)
harness.provenance(rows, tgt, "target round: repo==anvil and lane==web and round=='3.2'")
tiers = collections.Counter(r["evidence_tier"] for _, r in tgt)
print(f"n_events={len(tgt)}  evidence_tier={dict(tiers)}")
ib = [(i, r) for i, r in tgt if r["iteration"] is not None]
print(f"iteration-bearing={len(ib)} of {len(tgt)} ({100.0*len(ib)/len(tgt):.1f}%)  "
      f"values={sorted(set(r['iteration'] for _, r in ib))}")
for _, r in ib:
    print(f"  it={r['iteration']:>2}  {str(r['timestamp_utc']):<21} "
          f"{r['event_subclass']:<16} {str(r['raw'] or '')[:88]}")
print("  terminal event (last by timestamp):")
for _, r in tgt[-1:] if tgt[-1][1]["timestamp_utc"] else []:
    pass
lastts = [r for _, r in tgt if r["timestamp_utc"]]
r = lastts[-1]
print(f"    {r['timestamp_utc']}  it={r['iteration']}  {r['event_class']}/"
      f"{r['event_subclass']}  phase={r['phase']}  markers={sorted(markers_of(r))}")
print(f"    raw: {str(r['raw'] or '')[:200]}")

# --------------------- E. mobo: round is null; segment by iteration reset
print(f"\n{'='*78}\nE. mobo has NO round and NO run_id — lane-level pooling, plus a "
      f"derived\n   segmentation by iteration RESET (computed downstream of "
      f"harness.load();\n   the harness has no run-segmentation primitive — gap noted)."
      f"\n{'='*78}")
for lane in ("local", "web"):
    sel = sorted([(i, r) for i, r in enumerate(rows)
                  if r["repo"] == "mobo" and r["lane"] == lane
                  and r["iteration"] is not None], key=sort_key)
    harness.provenance([r for r in rows if r["repo"] == "mobo" and r["lane"] == lane],
                       sel, f"mobo/{lane}: iteration NOT null")
    # split ONLY on a reset to iteration == 1 (a decrement of one step is not a
    # restart — it is same-timestamp events landing out of order; both are shown)
    segs, cur, prev = [], [], None
    decs = []
    for i, r in sel:
        if prev is not None and r["iteration"] < prev:
            decs.append((r["timestamp_utc"], prev, r["iteration"]))
            if r["iteration"] == 1:
                segs.append(cur); cur = []
        cur.append(r); prev = r["iteration"]
    if cur:
        segs.append(cur)
    print(f"  mobo/{lane}: pooled MAX(iteration)={max(r['iteration'] for _, r in sel)} "
          f"over n_iter_bearing={len(sel)}; {len(segs)} segments (split only where "
          f"iteration returns to 1):")
    for n, s in enumerate(segs, 1):
        print(f"    segment {n}: {s[0]['timestamp_utc']} .. {s[-1]['timestamp_utc']}  "
              f"n={len(s)}  MAX(iteration)={max(x['iteration'] for x in s)}")
    print(f"    all iteration decrements observed (ts, from, to): {decs}")

print("\n  mobo ledger rows naming each run's iteration count (verbatim, scanning "
      "raw+notes;\n  NOT derived from the iteration field — these are hand-typed "
      "ledger text):")
for r in rows:
    blob = f"{r['raw'] or ''} {r['notes'] or ''}"
    if r["repo"] == "mobo" and re.search(r"RUN STOPPED|\d+ (clean )?iterations", blob):
        print(f"    {r['lane']:<13} {str(r['timestamp_utc']):<21} {blob.strip()[:150]}")

# --------------------------------------- F. terminal event detail per round
print(f"\n{'='*78}\nF. Terminal-event evidence per round (subclasses "
      f"{sorted(TERMINAL_SUBCLASSES)}\n   + regex markers over event_subclass/phase/"
      f"notes/raw; every matched marker reported,\n   no single-bucket "
      f"classification)\n{'='*78}")
for d in aggA:
    repo, lane, rnd = d["key"]
    mx = "UNKNOWN" if d["max_iteration"] is None else d["max_iteration"]
    print(f"\n-- {repo}/{lane}/{rnd}  MAX(iter)={mx}  n_iter_bearing={d['n_iter_bearing']}")
    print(f"   terminal subclasses present: {d['terminal_subclasses'] or '{}'}")
    print(f"   markers: {d['markers'] or '{}'}   ORCHESTRATE events: "
          f"{d['orchestrate_events']}")
    print(f"   last 3 TIMESTAMPED events ({d['n_ts_null']} of {d['n_events']} events "
          f"in this round have timestamp_utc null and cannot be ordered):")
    for ts_, it_, ec, es, mk, txt in d["last_ts_events"]:
        print(f"     {str(ts_):<21} it={str(it_):<5} {ec}/{es} {mk}: {txt}")
    print("   last 3 events in (timestamp asc, nulls last, file-order) sequence:")
    for ts_, it_, ec, es, txt in d["last_events"]:
        print(f"     {str(ts_):<21} it={str(it_):<5} {ec}/{es}: {txt}")

# ------------------------------------------------------ G. ORCHESTRATE census
print(f"\n{'='*78}\nG. ORCHESTRATE census (phase field and raw/notes text) — the "
      f"falsifier's other half\n{'='*78}")
orc_phase = collections.Counter((r["repo"], r["lane"], str(r["round"]))
                                for r in rows if str(r["phase"]).upper() == "ORCHESTRATE")
orc_text = collections.Counter((r["repo"], r["lane"], str(r["round"]))
                               for r in rows if "ORCHESTRATE" in str(r["raw"] or "") + str(r["notes"] or ""))
print(f"  phase == 'ORCHESTRATE': {dict(orc_phase) or '{}'}")
print(f"  'ORCHESTRATE' anywhere in raw/notes: {dict(orc_text) or '{}'}")

# --------------------------------------------------------------- H. ranking
print(f"\n{'='*78}\nH. RANKED maxima (canonicalised rounds, aggregation B)\n{'='*78}")
known = [d for d in aggB if d["max_iteration"] is not None]
unknown = [d for d in aggB if d["max_iteration"] is None]
for n, d in enumerate(known, 1):
    repo, lane, rnd = d["key"]
    print(f"  {n:>2}. {repo}/{lane}/{rnd:<7} MAX(iteration)={d['max_iteration']:>3}  "
          f"(n_iter_bearing={d['n_iter_bearing']})")
print(f"  -- UNKNOWN (iteration entirely null, {len(unknown)} groups): "
      f"{[d['key'] for d in unknown]}")

print(f"\n{'='*78}\nPROVENANCE\n{'='*78}")
print(harness.dump_provenance())
