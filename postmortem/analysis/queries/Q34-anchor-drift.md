# Q34 — Web-lane event drift against check-run anchors, and phase-share recomputation on anchored times

**Query:** Q34. **Serves:** H031 (re-opened `PARTIAL` by
`postmortem/analysis/triage.md`). CONVERGENT-adjacent to H010 / H019 / H040,
which are read off other queries.

Numbers and provenance only. No verdicts, no ruling against H031's
CONFIRMS IF / FALSIFIES IF.

## 1. What was computed

Population: `lane == "web"` in both repos, `evidence_tier` in
(`derived`, `reconstructed`), carrying a non-null `pr_number`.

Anchors, per the plan line: for each such event, the **nearest same-PR
anchor** among every check run's `started_at` and `completed_at` plus the
PR's `merged_at`, joined on `(repo, pr_number)` via
`harness.checks_by_pr()`. Delta is signed `event_ts - anchor_ts`; the
threshold is 300 s (">5 minutes").

Phase shares are **wall-clock** shares (the units H010 contrasts with an
event-count share): events in a lane are sorted by time and each event owns
the interval to the next event. Two attribution rules are reported side by
side because the corpus does not fix one:

- **null-phase intervals dropped** — events with `phase == null` own no time.
- **forward-filled phase** — the last non-null phase is carried across
  null-phase events.

Both are reported baseline (current `timestamp_utc`) vs anchored (nearest
anchor substituted for anchored events only, every other event unchanged),
plus the event-count share, which is invariant under re-timing.

**On the "currently 72%" figure in H031's claim.** That number is not
reproducible from `events_unified.jsonl` and its derivation is not in the
post-mortem corpus (grep for `72%` hits only `consolidated-plan.md`). The
anvil-web ORACLE wall-clock baseline computed here is **77.2%** (null-phase
intervals dropped) or **68.6%** (forward-filled); the event-count share is
59.8%. The 72% sits between the two wall-clock variants. Deltas below are
therefore reported against **this file's own baselines**, not against 72%.

## 2. Query code

```python
#!/usr/bin/env python3
"""Q34 — web-lane drift against check-run anchors; phase shares on anchored times.

Serves H031. Numbers + provenance only; no verdicts.
Run from postmortem/analysis/ (imports the frozen harness).
"""
import collections
import statistics
import sys

sys.path.insert(0, "/home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/analysis")
import harness

THRESH = 300.0  # 5 minutes, per the plan's ">5 minutes"

print(f"HARNESS_VERSION = {harness.HARNESS_VERSION}")

# ---------------------------------------------------------------- population
rows = harness.load()
web = [r for r in rows if r["lane"] == "web"]
harness.provenance(rows, web, "lane == 'web' (both repos)")

web = harness.filter_tier(web, ("derived", "reconstructed"),
                          "web lanes, evidence_tier in (derived, reconstructed)")

by_repo = {}
for repo in ("anvil", "mobo"):
    lane = [r for r in web if r["repo"] == repo]
    harness.provenance(web, lane, f"repo == '{repo}' (web lane)")
    by_repo[repo] = lane

print("\n=== 1. Population ===")
for repo, lane in by_repo.items():
    tiers = collections.Counter(r["evidence_tier"] for r in lane)
    print(f"{repo} web: n={len(lane)}  tiers={dict(tiers)}  "
          f"with timestamp_utc={sum(1 for r in lane if harness.ts(r))}  "
          f"with phase={sum(1 for r in lane if r.get('phase'))}  "
          f"with pr_number={sum(1 for r in lane if r.get('pr_number') is not None)}")

# ------------------------------------------------------------------ anchors
checks = harness.checks_by_pr()


def anchors_for(repo, pr):
    """(datetime, label) anchors for one PR: every check-run started_at /
    completed_at plus the PR's merged_at. Join on (repo, pr_number)."""
    c = checks.get((repo, pr))
    if c is None:
        return None
    out = []
    for cr in c["check_runs"]:
        for fld in ("started_at", "completed_at"):
            a = harness.to_utc(cr.get(fld))
            if a is not None:
                out.append((a, f"{cr['name']}.{fld}"))
    m = harness.to_utc(c.get("merged_at"))
    if m is not None:
        out.append((m, "merged_at"))
    return out


print("\n=== 2. Anchor join ===")
anchored = {}   # id(record) -> (delta_seconds_signed, anchor_dt, anchor_label)
for repo, lane in by_repo.items():
    prb = [r for r in lane if r.get("pr_number") is not None]
    harness.provenance(lane, prb, f"{repo} web: pr_number is not null")

    joined = [r for r in prb if anchors_for(repo, r["pr_number"])]
    harness.provenance(prb, joined,
                       f"{repo} web: (repo,pr_number) resolves in pr_checks.jsonl "
                       f"with >=1 anchor timestamp")

    timed = [r for r in joined if harness.ts(r) is not None]
    harness.provenance(joined, timed,
                       f"{repo} web: anchored event also has a non-null timestamp_utc")

    for r in timed:
        t = harness.ts(r)
        a_dt, a_lab = min(anchors_for(repo, r["pr_number"]),
                          key=lambda x: abs((x[0] - t).total_seconds()))
        anchored[id(r)] = ((t - a_dt).total_seconds(), a_dt, a_lab)

    n_pr = len(set(r["pr_number"] for r in prb))
    print(f"{repo} web: pr-bearing={len(prb)} over {n_pr} distinct PRs; "
          f"anchor resolved={len(joined)}; of those with timestamp_utc={len(timed)}; "
          f"pr-bearing share of lane={100*len(prb)/len(lane):.1f}%")

# -------------------------------------------------------------------- drift
print("\n=== 3. Drift to nearest same-PR anchor ===")
for repo, lane in by_repo.items():
    ds = [anchored[id(r)] for r in lane if id(r) in anchored]
    if not ds:
        continue
    ab = sorted(abs(d[0]) for d in ds)
    over = [x for x in ab if x > THRESH]
    n = len(ab)
    print(f"\n{repo} web  (n={n} anchored+timed events)")
    print(f"  |delta| > 300 s : {len(over)}/{n} = {100*len(over)/n:.1f}%")
    print(f"  |delta| median={statistics.median(ab):.0f}s  mean={statistics.mean(ab):.0f}s"
          f"  p75={ab[int(.75*(n-1))]:.0f}s  p90={ab[int(.90*(n-1))]:.0f}s  max={ab[-1]:.0f}s")
    print(f"  |delta| <=60s: {sum(1 for x in ab if x<=60)}  <=300s: {sum(1 for x in ab if x<=300)}")
    signed = [d[0] for d in ds]
    print(f"  signed delta (event - anchor): median={statistics.median(signed):+.0f}s  "
          f"ahead(>0)={sum(1 for s in signed if s>0)}  behind(<0)={sum(1 for s in signed if s<0)}  "
          f"exact(0)={sum(1 for s in signed if s==0)}")
    print("  nearest-anchor kind: " + ", ".join(
        f"{k}={v}" for k, v in collections.Counter(d[2] for d in ds).most_common()))
    ph = collections.Counter()
    ph_over = collections.Counter()
    for r in lane:
        if id(r) not in anchored:
            continue
        p = r.get("phase") or "(null)"
        ph[p] += 1
        if abs(anchored[id(r)][0]) > THRESH:
            ph_over[p] += 1
    print("  by phase (anchored / of which >300s): " + ", ".join(
        f"{k}={v}/{ph_over[k]}" for k, v in ph.most_common()))
    ec = collections.Counter()
    ec_over = collections.Counter()
    for r in lane:
        if id(r) not in anchored:
            continue
        ec[r.get("event_class") or "(null)"] += 1
        if abs(anchored[id(r)][0]) > THRESH:
            ec_over[r.get("event_class") or "(null)"] += 1
    print("  by event_class (anchored / of which >300s): " + ", ".join(
        f"{k}={v}/{ec_over[k]}" for k, v in ec.most_common()))

# ------------------------------------------------------- phase-share recompute
def wall_clock_shares(lane, use_anchor, forward_fill, max_shift=None):
    """Wall-clock phase share: each event owns the interval to the next event.

    use_anchor   -- substitute the nearest anchor time for anchored events.
    forward_fill -- carry the last non-null phase over null-phase events
                    (else null-phase events own no time and their interval
                    is discarded).
    max_shift    -- if set, only re-time events whose |delta| <= max_shift
                    seconds (sensitivity against single far-off anchors).
    Returns (shares dict, total seconds, n events used).
    """
    pts = []
    for r in lane:
        t = harness.ts(r)
        if t is None:
            continue
        if use_anchor and id(r) in anchored:
            if max_shift is None or abs(anchored[id(r)][0]) <= max_shift:
                t = anchored[id(r)][1]
        pts.append((t, r))
    pts.sort(key=lambda x: x[0])
    tot = collections.Counter()
    cur = None
    for (t0, r0), (t1, _) in zip(pts, pts[1:]):
        p = r0.get("phase")
        if forward_fill:
            if p:
                cur = p
            p = cur
        if not p:
            continue
        tot[p] += (t1 - t0).total_seconds()
    s = sum(tot.values())
    return ({k: 100 * v / s for k, v in tot.items()}, s, len(pts))


print("\n=== 4. Phase shares: current timestamps vs anchored timestamps ===")
print("(baseline = every event's timestamp_utc; anchored = nearest-anchor time")
print(" substituted for anchored events, all other events unchanged)")
for repo, lane in by_repo.items():
    n_anch = sum(1 for r in lane if id(r) in anchored)
    n_ts = sum(1 for r in lane if harness.ts(r))
    print(f"\n--- {repo} web --- re-timed {n_anch} of {n_ts} timestamped events "
          f"({100*n_anch/n_ts:.1f}%); the rest move only as a residual")
    for ff in (False, True):
        base, bs, bn = wall_clock_shares(lane, False, ff)
        anch, as_, an = wall_clock_shares(lane, True, ff)
        tag = "forward-filled phase" if ff else "null-phase intervals dropped"
        print(f"  [{tag}]  span baseline={bs:.0f}s  anchored={as_:.0f}s")
        keys = sorted(set(base) | set(anch), key=lambda k: -base.get(k, 0))
        for k in keys:
            b, a = base.get(k, 0.0), anch.get(k, 0.0)
            print(f"    {k:<12} baseline={b:5.1f}%  anchored={a:5.1f}%  delta={a-b:+5.1f} pt")
    cnt = collections.Counter(r["phase"] for r in lane if r.get("phase"))
    tc = sum(cnt.values())
    print("  [event-count share, invariant under re-timing] " + ", ".join(
        f"{k}={100*v/tc:.1f}%" for k, v in cnt.most_common()))

    # Sensitivity: re-time only where the nearest anchor is within 1 hour.
    far = [r for r in lane if id(r) in anchored and abs(anchored[id(r)][0]) > 3600]
    print(f"  [sensitivity: re-time only |delta| <= 3600s; {len(far)} event(s) held "
          f"at their original timestamp]")
    for r in far:
        d, a_dt, a_lab = anchored[id(r)]
        print(f"    held: {r['event_id']} PR#{r['pr_number']} phase={r.get('phase')} "
              f"class={r.get('event_class')} ts={r['timestamp_utc']} "
              f"nearest={a_lab}@{a_dt.isoformat()} delta={d:+.0f}s")
    for ff in (False, True):
        base, bs, _ = wall_clock_shares(lane, False, ff)
        anch, as_, _ = wall_clock_shares(lane, True, ff, max_shift=3600)
        tag = "forward-filled phase" if ff else "null-phase intervals dropped"
        print(f"    [{tag}]  span baseline={bs:.0f}s  anchored<=1h={as_:.0f}s")
        keys = sorted(set(base) | set(anch), key=lambda k: -base.get(k, 0))
        for k in keys:
            b, a = base.get(k, 0.0), anch.get(k, 0.0)
            print(f"      {k:<12} baseline={b:5.1f}%  anchored={a:5.1f}%  delta={a-b:+5.1f} pt")

print("\n=== 5. Provenance ===")
print(harness.dump_provenance())
```

## 3. Raw output

```
HARNESS_VERSION = 1.0.1-frozen-20260826

=== 1. Population ===
anvil web: n=401  tiers={'reconstructed': 293, 'derived': 108}  with timestamp_utc=275  with phase=82  with pr_number=61
mobo web: n=177  tiers={'reconstructed': 131, 'derived': 46}  with timestamp_utc=177  with phase=93  with pr_number=80

=== 2. Anchor join ===
anvil web: pr-bearing=61 over 26 distinct PRs; anchor resolved=61; of those with timestamp_utc=53; pr-bearing share of lane=15.2%
mobo web: pr-bearing=80 over 21 distinct PRs; anchor resolved=80; of those with timestamp_utc=80; pr-bearing share of lane=45.2%

=== 3. Drift to nearest same-PR anchor ===

anvil web  (n=53 anchored+timed events)
  |delta| > 300 s : 22/53 = 41.5%
  |delta| median=24s  mean=210s  p75=352s  p90=620s  max=707s
  |delta| <=60s: 30  <=300s: 31
  signed delta (event - anchor): median=-4s  ahead(>0)=5  behind(<0)=43  exact(0)=5
  nearest-anchor kind: merged_at=15, plan.completed_at=12, acceptance-criteria.completed_at=8, test-the-tests.completed_at=8, update-open-prs.completed_at=3, review.completed_at=2, acceptance-criteria.started_at=2, template-sync.completed_at=1, plan.started_at=1, template-sync.started_at=1
  by phase (anchored / of which >300s): (null)=33/2, ORACLE=9/9, PLAN=6/6, STEWARD=5/5
  by event_class (anchored / of which >300s): other=41/22, pr_merged=12/0

mobo web  (n=80 anchored+timed events)
  |delta| > 300 s : 4/80 = 5.0%
  |delta| median=3s  mean=1440s  p75=24s  p90=67s  max=106313s
  |delta| <=60s: 70  <=300s: 76
  signed delta (event - anchor): median=-1s  ahead(>0)=12  behind(<0)=41  exact(0)=27
  nearest-anchor kind: merged_at=33, test-the-tests.completed_at=12, plan.completed_at=8, acceptance-criteria.completed_at=7, checks.completed_at=6, plan.started_at=3, delete-merged-branch.completed_at=3, template-sync.completed_at=3, template-sync.started_at=2, secrets.completed_at=1, update-open-prs.completed_at=1, arm-auto-merge.started_at=1
  by phase (anchored / of which >300s): (null)=48/1, WAIT=28/0, STEWARD=2/2, ORACLE=2/1
  by event_class (anchored / of which >300s): pr_merged=35/1, pr_opened=24/0, ruling_issued=7/1, plan_written=6/0, check_failed=2/1, operator_action=2/0, uncertainty_opened=2/0, template_update=1/0, worker_dispatched=1/1

=== 4. Phase shares: current timestamps vs anchored timestamps ===
(baseline = every event's timestamp_utc; anchored = nearest-anchor time
 substituted for anchored events, all other events unchanged)

--- anvil web --- re-timed 53 of 275 timestamped events (19.3%); the rest move only as a residual
  [null-phase intervals dropped]  span baseline=19258s  anchored=18970s
    ORACLE       baseline= 77.2%  anchored= 77.2%  delta= -0.1 pt
    STEWARD      baseline= 14.6%  anchored= 14.3%  delta= -0.3 pt
    PLAN         baseline=  6.1%  anchored=  6.4%  delta= +0.3 pt
    ORCHESTRATE  baseline=  1.3%  anchored=  1.3%  delta= +0.0 pt
    STOP         baseline=  0.5%  anchored=  0.5%  delta= +0.0 pt
    SETUP        baseline=  0.3%  anchored=  0.3%  delta= +0.0 pt
  [forward-filled phase]  span baseline=61358s  anchored=61358s
    ORACLE       baseline= 68.6%  anchored= 68.8%  delta= +0.2 pt
    ORCHESTRATE  baseline= 15.7%  anchored= 15.7%  delta= +0.0 pt
    STEWARD      baseline=  9.6%  anchored=  9.4%  delta= -0.2 pt
    PLAN         baseline=  5.5%  anchored=  5.5%  delta= -0.0 pt
    STOP         baseline=  0.6%  anchored=  0.6%  delta= +0.0 pt
    SETUP        baseline=  0.1%  anchored=  0.1%  delta= +0.0 pt
  [event-count share, invariant under re-timing] ORACLE=59.8%, STEWARD=17.1%, PLAN=13.4%, WAIT=3.7%, SETUP=3.7%, ORCHESTRATE=1.2%, STOP=1.2%
  [sensitivity: re-time only |delta| <= 3600s; 0 event(s) held at their original timestamp]
    [null-phase intervals dropped]  span baseline=19258s  anchored<=1h=18970s
      ORACLE       baseline= 77.2%  anchored= 77.2%  delta= -0.1 pt
      STEWARD      baseline= 14.6%  anchored= 14.3%  delta= -0.3 pt
      PLAN         baseline=  6.1%  anchored=  6.4%  delta= +0.3 pt
      ORCHESTRATE  baseline=  1.3%  anchored=  1.3%  delta= +0.0 pt
      STOP         baseline=  0.5%  anchored=  0.5%  delta= +0.0 pt
      SETUP        baseline=  0.3%  anchored=  0.3%  delta= +0.0 pt
    [forward-filled phase]  span baseline=61358s  anchored<=1h=61358s
      ORACLE       baseline= 68.6%  anchored= 68.8%  delta= +0.2 pt
      ORCHESTRATE  baseline= 15.7%  anchored= 15.7%  delta= +0.0 pt
      STEWARD      baseline=  9.6%  anchored=  9.4%  delta= -0.2 pt
      PLAN         baseline=  5.5%  anchored=  5.5%  delta= -0.0 pt
      STOP         baseline=  0.6%  anchored=  0.6%  delta= +0.0 pt
      SETUP        baseline=  0.1%  anchored=  0.1%  delta= +0.0 pt

--- mobo web --- re-timed 80 of 177 timestamped events (45.2%); the rest move only as a residual
  [null-phase intervals dropped]  span baseline=22996s  anchored=119598s
    WAIT         baseline= 50.2%  anchored=  8.7%  delta=-41.5 pt
    STEWARD      baseline= 38.5%  anchored= 84.7%  delta=+46.2 pt
    ORACLE       baseline=  8.1%  anchored=  6.0%  delta= -2.1 pt
    PLAN         baseline=  2.7%  anchored=  0.5%  delta= -2.2 pt
    READY        baseline=  0.3%  anchored=  0.1%  delta= -0.2 pt
    RESTART      baseline=  0.2%  anchored=  0.0%  delta= -0.2 pt
  [forward-filled phase]  span baseline=26580s  anchored=126473s
    WAIT         baseline= 47.3%  anchored= 10.0%  delta=-37.3 pt
    STEWARD      baseline= 39.3%  anchored= 82.9%  delta=+43.6 pt
    ORACLE       baseline=  8.0%  anchored=  6.0%  delta= -2.0 pt
    RESTART      baseline=  2.6%  anchored=  0.6%  delta= -2.1 pt
    PLAN         baseline=  2.6%  anchored=  0.5%  delta= -2.1 pt
    READY        baseline=  0.2%  anchored=  0.0%  delta= -0.2 pt
  [event-count share, invariant under re-timing] WAIT=45.2%, STEWARD=25.8%, ORACLE=23.7%, RESTART=2.2%, PLAN=2.2%, READY=1.1%
  [sensitivity: re-time only |delta| <= 3600s; 2 event(s) held at their original timestamp]
    held: web-0067 PR#85 phase=STEWARD class=ruling_issued ts=2026-08-20T10:39:00Z nearest=arm-auto-merge.started_at@2026-08-19T05:07:07+00:00 delta=+106313s
    held: web-0112 PR#108 phase=STEWARD class=check_failed ts=2026-08-20T11:34:46Z nearest=delete-merged-branch.completed_at@2026-08-20T10:33:18+00:00 delta=+3688s
    [null-phase intervals dropped]  span baseline=22996s  anchored<=1h=21389s
      WAIT         baseline= 50.2%  anchored= 48.7%  delta= -1.5 pt
      STEWARD      baseline= 38.5%  anchored= 14.3%  delta=-24.2 pt
      ORACLE       baseline=  8.1%  anchored= 33.7%  delta=+25.6 pt
      PLAN         baseline=  2.7%  anchored=  2.8%  delta= +0.0 pt
      READY        baseline=  0.3%  anchored=  0.3%  delta= +0.0 pt
      RESTART      baseline=  0.2%  anchored=  0.2%  delta= +0.0 pt
    [forward-filled phase]  span baseline=26580s  anchored<=1h=26580s
      WAIT         baseline= 47.3%  anchored= 47.6%  delta= +0.3 pt
      STEWARD      baseline= 39.3%  anchored= 18.4%  delta=-20.9 pt
      ORACLE       baseline=  8.0%  anchored= 28.6%  delta=+20.6 pt
      RESTART      baseline=  2.6%  anchored=  2.6%  delta= +0.0 pt
      PLAN         baseline=  2.6%  anchored=  2.6%  delta= +0.0 pt
      READY        baseline=  0.2%  anchored=  0.2%  delta= +0.0 pt

=== 5. Provenance ===
provenance: in=1650 out=578 dropped=1072 (lane == 'web' (both repos))
provenance: in=578 out=578 dropped=0 (web lanes, evidence_tier in (derived, reconstructed))
provenance: in=578 out=401 dropped=177 (repo == 'anvil' (web lane))
provenance: in=578 out=177 dropped=401 (repo == 'mobo' (web lane))
provenance: in=401 out=61 dropped=340 (anvil web: pr_number is not null)
provenance: in=61 out=61 dropped=0 (anvil web: (repo,pr_number) resolves in pr_checks.jsonl with >=1 anchor timestamp)
provenance: in=61 out=53 dropped=8 (anvil web: anchored event also has a non-null timestamp_utc)
provenance: in=177 out=80 dropped=97 (mobo web: pr_number is not null)
provenance: in=80 out=80 dropped=0 (mobo web: (repo,pr_number) resolves in pr_checks.jsonl with >=1 anchor timestamp)
provenance: in=80 out=80 dropped=0 (mobo web: anchored event also has a non-null timestamp_utc)
```

## 4. Headline numbers

| lane | anchored+timed n | \|delta\| > 300 s | median \|delta\| | p90 | max |
| --- | --- | --- | --- | --- | --- |
| anvil web | 53 | **22 (41.5%)** | 24 s | 620 s | 707 s |
| mobo web | 80 | **4 (5.0%)** | 3 s | 67 s | 106313 s |

ORACLE wall-clock share, baseline -> anchored:

| lane | attribution | baseline | anchored (all) | anchored (\|delta\| <= 1 h only) |
| --- | --- | --- | --- | --- |
| anvil web | null-phase dropped | 77.2% | 77.2% (-0.1 pt) | 77.2% (-0.1 pt) |
| anvil web | forward-filled | 68.6% | 68.8% (+0.2 pt) | 68.8% (+0.2 pt) |
| mobo web | null-phase dropped | 8.1% | 6.0% (-2.1 pt) | 33.7% (+25.6 pt) |
| mobo web | forward-filled | 8.0% | 6.0% (-2.0 pt) | 28.6% (+20.6 pt) |

Largest mobo movers are STEWARD/WAIT, not ORACLE: STEWARD +46.2 pt / WAIT
-41.5 pt when all 80 events are re-timed, and STEWARD -24.2 pt / WAIT -1.5 pt
under the <= 1 h sensitivity. Both figures are driven by a handful of events
(see §5).

## 5. Data limits — what bit, and how

**Coverage, stated as the triage states it.** Anchors resolve for **61/61
anvil-web and 80/80 mobo-web pr-bearing events, 0 missing on either side**,
but pr-bearing events are only **61 of 401 anvil web events (15.2%)** and
**80 of 177 mobo web events (45.2%)**. **Events without a `pr_number` are
never re-timed; their share moves only as a residual** — i.e. their intervals
change only because a neighbouring anchored event moved. In the anvil web
lane only **53 of 275 timestamped events (19.3%)** are re-timed at all, so
80.7% of that lane's timeline is untouched by the anchoring and the ORACLE
delta of +/-0.2 pt should be read as "the anchored fifth barely moved the
whole", not as a corrected timeline.

**Anvil null timestamps.** 8 of the 61 anchored anvil-web events have a null
`timestamp_utc` and have nothing to drift, so the drift arm runs on 53. More
broadly 126 of 401 anvil web events (31% of this lane; 48% of anvil overall
per `preflight-calibration.md`) have no timestamp and are absent from every
wall-clock figure here.

**Tier filter is a no-op on this population.** All 578 web-lane events in both
repos are already `derived` (154) or `reconstructed` (424) — 0 `recorded` —
so `filter_tier` dropped nothing. Anvil web: 293 reconstructed / 108 derived.
Mobo web: 131 reconstructed / 46 derived.

**Phase sparsity.** `phase` is null on 319 of 401 anvil web (79.6%) and 84 of
177 mobo web (47.5%) events. That is why both attribution rules are reported;
the two disagree by 8.6 pt on the anvil ORACLE baseline alone (77.2 vs 68.6),
which is comparable to the +/-10 pt band H031's second clause turns on. The
choice of rule is not settled by the data.

**The mobo share swing is a two-event artifact, and is reported as such.**
The all-anchored mobo recompute stretches the lane span from 22996 s to
119598 s because one event, `web-0067` (PR #85, phase STEWARD,
`ruling_issued`), sits 106313 s (29.5 h) from its nearest anchor: PR #85 is
one of the 13 PRs with no `merged_at`, and its check runs are from
2026-08-19 while the ledger row is dated 2026-08-20. The second held event is
`web-0112` (PR #108, +3688 s). Excluding those two from re-timing (the
`|delta| <= 3600 s` sensitivity) reverses the sign of the mobo ORACLE move
(-2.1 pt -> +25.6 pt). Both variants are printed; neither is privileged here.

**Nearest-anchor semantics.** The join is purely temporal: no attempt is made
to match an event's `event_class` to a semantically corresponding check
(e.g. `pr_merged` -> `merged_at`). Under this rule the anvil drifts fall
entirely on phase-bearing events (ORACLE 9/9, PLAN 6/6, STEWARD 5/5 over
300 s) and none on the 12 `pr_merged` events, which all land within 300 s of
an anchor. A semantically constrained join would produce different deltas and
was not run.

**Anvil PR-range gap.** `pr_checks.jsonl` lacks anvil #26-#34, #36, #38-#41
(triage §"what it actually covers"). No anvil web event references those
numbers, so the gap dropped 0 rows here (the 61/61 resolution above).

**Anvil rounds.** Wall-clock intervals are computed over the anvil web lane as
one time-ordered sequence, not segmented per round; a round-segmented variant
was not run.

**Harness gaps.** None. Everything was expressible with `harness.load()`,
`filter_tier`, `ts` / `to_utc`, `checks_by_pr` and `provenance`; the phase-share
aggregation is worker code downstream of `load()`, as the contract allows.

## 6. Provenance

```
provenance: in=1650 out=578 dropped=1072 (lane == 'web' (both repos))
provenance: in=578 out=578 dropped=0 (web lanes, evidence_tier in (derived, reconstructed))
provenance: in=578 out=401 dropped=177 (repo == 'anvil' (web lane))
provenance: in=578 out=177 dropped=401 (repo == 'mobo' (web lane))
provenance: in=401 out=61 dropped=340 (anvil web: pr_number is not null)
provenance: in=61 out=61 dropped=0 (anvil web: (repo,pr_number) resolves in pr_checks.jsonl with >=1 anchor timestamp)
provenance: in=61 out=53 dropped=8 (anvil web: anchored event also has a non-null timestamp_utc)
provenance: in=177 out=80 dropped=97 (mobo web: pr_number is not null)
provenance: in=80 out=80 dropped=0 (mobo web: (repo,pr_number) resolves in pr_checks.jsonl with >=1 anchor timestamp)
provenance: in=80 out=80 dropped=0 (mobo web: anchored event also has a non-null timestamp_utc)
```

Harness version: `1.0.1-frozen-20260826`.
