#!/usr/bin/env python3
"""Q17 — Per-round open->merge latency series and plan-drain rates,
round 3.2 split at 09:35Z (serves H021).

Numbers + provenance only. No verdicts.

All loading / tier filtering / timestamp parsing / id reading / check joins go
through the frozen harness (postmortem/analysis/harness.py, 1.0.1). The shared
latency table cluster-latency-intermediate.json (Q15) is REUSED for open/merge
anchors where it has them and EXTENDED from the events file where it does not.
"""

import json
import re
import statistics as st
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import harness  # noqa: E402

LAT_TABLE = HERE / "cluster-latency-intermediate.json"
SPLIT = datetime(2026, 8, 20, 9, 35, 0, tzinfo=timezone.utc)

print(f"Q17 — harness {harness.HARNESS_VERSION}")
print(f"split instant (merge time) = {SPLIT.strftime('%Y-%m-%dT%H:%M:%SZ')}")
print()


def fmt(t):
    return t.strftime("%Y-%m-%dT%H:%M:%SZ") if t else "-"


def med(v):
    return int(st.median(v)) if v else None


def dist(v):
    if not v:
        return "n=0"
    s = sorted(v)
    return (f"n={len(s):<3} min={s[0]:<6} median={med(s):<6} max={s[-1]:<6} "
            f"mean={st.mean(s):.1f}  values={s}")


def text(r):
    return " ".join(str(r.get(k) or "") for k in ("raw", "notes"))


def keylab(k):
    return f"PR#{k[1]}" if k[0] == "pr" else (f"merge#{k[1]}" if k[0] == "idx" else k[1])


# =====================================================================
# 0. LOAD + TIMESTAMP SURVIVAL
# =====================================================================
rows = harness.load()
harness.provenance(1650, len(rows), "harness.load() — events_unified.jsonl, no filter")

anvil = [r for r in rows if r["repo"] == "anvil"]
harness.provenance(rows, anvil, "repo == 'anvil' (Q17 is anvil-only; mobo rows carry no "
                                "round and a different id / file_class space)")


def rc(r):
    """Canonical anvil round: harness module doc — round 'final' IS round 3.6."""
    v = r.get("round")
    return "3.6" if v == "final" else v


anv_ts = [r for r in anvil if harness.ts(r)]
harness.provenance(anvil, anv_ts, "anvil rows with a harness-parsable timestamp_utc "
                                  "(the documented 48%-null limit; no time is invented)")

print("=" * 78)
print("0. TIMESTAMP SURVIVAL ON ANVIL, PER CANONICAL ROUND AND LANE")
print("=" * 78)
tot = Counter((r["lane"], str(rc(r))) for r in anvil)
sur = Counter((r["lane"], str(rc(r))) for r in anv_ts)
print(f"{'lane':<7}{'round':<8}{'records':>8}{'with ts':>9}{'ts %':>8}")
for k in sorted(tot, key=lambda k: (k[0], k[1])):
    print(f"{k[0]:<7}{k[1]:<8}{tot[k]:>8}{sur[k]:>9}{100 * sur[k] / tot[k]:>7.1f}%")
print(f"{'ALL':<7}{'':<8}{sum(tot.values()):>8}{sum(sur.values()):>9}"
      f"{100 * sum(sur.values()) / sum(tot.values()):>7.1f}%")

# =====================================================================
# 1. ROUND / LANE ATTRIBUTION OF EVERY MERGED ANVIL PR
# =====================================================================
# RULE (mechanical): a PR is attributed to canonical round R iff EVERY
# events_unified record carrying that pr_number has canonical round R. PRs whose
# events span >1 round are reported AMBIGUOUS and excluded (none turn out to be).
checks = harness.load_checks()
anv_checks = [c for c in checks if c["repo"] == "anvil"]
harness.provenance(checks, anv_checks, "pr_checks.jsonl records with repo=='anvil' "
                                       "(join key (repo, pr_number), never the number alone)")
cbp = harness.checks_by_pr(checks)

merged = [c for c in anv_checks if c.get("merged_at")]
harness.provenance(anv_checks, merged, "anvil PRs with non-null merged_at in pr_checks.jsonl "
                                       "(GitHub REST API); dropped = never merged")

ev_by_pr = defaultdict(list)
for r in anvil:
    if r.get("pr_number") is not None:
        ev_by_pr[r["pr_number"]].append(r)

pr_round, pr_lane, ambiguous = {}, {}, []
lane_disagree = []
for c in merged:
    n = c["number"]
    evs = ev_by_pr.get(n, [])
    rs = {str(rc(e)) for e in evs}
    ls = {e["lane"] for e in evs}
    if len(rs) == 1:
        pr_round[n] = rs.pop()
    else:
        ambiguous.append((n, sorted(rs)))
    pr_lane[n] = (list(ls)[0] if len(ls) == 1 else "/".join(sorted(ls)))
    cl = c.get("lanes") or []
    if len(cl) == 1 and len(ls) == 1 and cl[0] != pr_lane[n]:
        lane_disagree.append((n, pr_lane[n], cl))

harness.provenance(merged, [c for c in merged if c["number"] in pr_round],
                   "merged anvil PRs with an UNAMBIGUOUS canonical round (every event "
                   "carrying that pr_number agrees)")
print()
print(f"merged anvil PRs: {len(merged)}   round-ambiguous: {len(ambiguous)} {ambiguous}")
print(f"lane disagreements events-vs-pr_checks: {len(lane_disagree)} {lane_disagree}")
print(f"{'PR':<5}{'round':<7}{'lane':<7}{'#events carrying pr':>21}   merged_at (api)")
for n in sorted(pr_round):
    print(f"{n:<5}{pr_round[n]:<7}{pr_lane[n]:<7}{len(ev_by_pr.get(n, [])):>21}   "
          f"{cbp[('anvil', n)]['merged_at']}")
print("  PR#37 is attributed by a SINGLE event (local:0495, a round-3.6 ledger row "
      "naming it); flagged, not corrected.")

# =====================================================================
# 2. LATENCY SERIES — SOURCE A (GitHub REST API, pr_checks.jsonl)
# =====================================================================
# open  = min started_at of the 'open-pr' check run (the same open anchor the Q15
#         intermediate table uses on every anvil row)
# merge = merged_at
# TIER: pr_checks.jsonl is the GitHub REST API pass (postmortem/api/README.md),
# OUTSIDE the corpus {recorded, derived, reconstructed} vocabulary. Labelled
# 'api' everywhere and never silently pooled with corpus timestamps.
def open_check(repo, n):
    c = cbp.get((repo, n))
    if not c:
        return None
    s = [harness.to_utc(cr.get("started_at")) for cr in c["check_runs"]
         if cr.get("name") == "open-pr" and cr.get("started_at")]
    s = [x for x in s if x]
    return min(s) if s else None


A = {}
for c in merged:
    n = c["number"]
    o, m = open_check("anvil", n), harness.to_utc(c["merged_at"])
    if o is None:
        continue
    A[n] = dict(pr=n, round=pr_round.get(n), lane=pr_lane.get(n), open=o, merge=m,
                lat=int((m - o).total_seconds()),
                rev_inc=c.get("review_incomplete_at_merge"),
                m_r_start=c.get("merge_minus_review_start"),
                m_r_end=c.get("merge_minus_review_end"))
harness.provenance(merged, A, "merged anvil PRs that also carry an 'open-pr' check-run "
                              "started_at (SOURCE A open anchor)")
A_valid = {n: d for n, d in A.items() if d["lat"] >= 0}
harness.provenance(A, A_valid, "SOURCE A rows whose open anchor strictly precedes the merge "
                               "(negative = the collected open-pr run belongs to a later "
                               "workflow firing, not this PR's open — Q15's own rule)")

print()
print("=" * 78)
print("2. SOURCE A — per-PR open->merge latency, GitHub REST API (tier: api)")
print("   open = open-pr check started_at ; merge = merged_at")
print("=" * 78)
print(f"{'pr':<5}{'round':<7}{'lane':<7}{'open (api)':<22}{'merge (api)':<22}"
      f"{'lat_s':>7}  {'rev_inc':<8}{'m-rev_end':>10}")
for n in sorted(A):
    d = A[n]
    flag = "" if d["lat"] >= 0 else "   <-- NEGATIVE, excluded"
    print(f"{n:<5}{str(d['round']):<7}{d['lane']:<7}{fmt(d['open']):<22}{fmt(d['merge']):<22}"
          f"{d['lat']:>7}  {str(d['rev_inc']):<8}{str(d['m_r_end']):>10}{flag}")

# =====================================================================
# 3. LATENCY SERIES — SOURCE B (corpus events; Q15 table reused + extended)
# =====================================================================
lat_tbl = json.loads(LAT_TABLE.read_text(encoding="utf-8"))
tbl_anvil = {r["pr_number"]: r for r in lat_tbl["rows"] if r["repo"] == "anvil"}
print()
print("=" * 78)
print("3. SOURCE B — corpus-event anchors (Q15 shared table reused + extended)")
print("=" * 78)
print(f"cluster-latency-intermediate.json (Q15, harness {lat_tbl['harness_version']}): "
      f"{len(lat_tbl['rows'])} rows, {len(tbl_anvil)} anvil (PRs {sorted(tbl_anvil)})")
print(f"Anvil merged PRs the shared table LACKS: {sorted(set(pr_round) - set(tbl_anvil))}")
print("  -> reason: Q15's merge side required event_class=='pr_merged'. On the anvil WEB")
print("     lane the round-3.2 merges are ledger rows with event_class=='other' whose")
print("     column-2 label is 'MERGED' / 'merge N', so they never entered that table.")
print()
print("EXTENSION RULES (stated; anvil file_class is NEVER used — it classifies the")
print("EVIDENCE SOURCE, not touched paths, per the harness module doc):")
print("  merge anchor candidate  iff  event_class=='pr_merged'")
print("      OR notes matches   column 2 = '<optional **>MERGE|MERGED|merge <n><**>'")
print("      OR raw matches     'PR #<this pr> ... merged'")
print("      (a bare /merge/ in raw is NOT enough: 'arm-auto-merge' is a check name)")
print("  open anchor candidate  iff  notes matches  column 2 = 'push + open'")
print("      else fall back to the Q15 table's own open anchor for that PR")
print("  tie-break: Q15's SRC_PRIO commit_metadata > run_report > operator_ledger >")
print("  driver_log > other, then earliest timestamp, then event_id.")

RE_LEDGER_MERGE = re.compile(
    r"column 2 = '(?:\*\*)?(?:MERGED|MERGE|merge \d+)(?:\*\*)?'", re.I)
RE_LEDGER_OPEN = re.compile(r"column 2 = 'push \+ open'", re.I)
RE_MERGE_MARK = re.compile(r"\bMerge \d+\b|PR ?#\d+\b[^.|]{0,25}\bmerged\b", re.I)
_SHA = re.compile(r"@[0-9a-f]{7,40}$")


def ev_source_kind(r):
    """Q15's ev_source_kind2 verbatim (plus the ledger_table_time_cell case, which
    Q15 never met because it only looked at event_class=='pr_merged' rows)."""
    ref = r.get("source_ref") or ""
    path = r.get("source_path") or ""
    if (r.get("ts_source") == "commit_committer_date" or path == "(git)"
            or _SHA.search(ref)):
        return "event:commit_metadata"
    if r.get("ts_source") == "run_md_event_line" or "run.md" in path or "run.md" in ref:
        return "event:run_report"
    if path.endswith(".log"):
        return "event:driver_log"
    if ref.startswith("origin/chore/test-report"):
        return "event:operator_ledger"
    if r.get("ts_source") == "ledger_table_time_cell":
        return "event:operator_ledger"
    return "event:other"


SRC_PRIO = {"event:commit_metadata": 0, "event:run_report": 1,
            "event:operator_ledger": 2, "event:driver_log": 3, "event:other": 4}


def is_merge_event(r, n=None):
    if r["event_class"] == "pr_merged":
        return True
    if RE_LEDGER_MERGE.search(r.get("notes") or ""):
        return True
    if n is not None and re.search(rf"PR ?#{n}\b[^.|]{{0,25}}\bmerged\b",
                                   r.get("raw") or "", re.I):
        return True
    return False


B, b_detail = {}, {}
for n in sorted(pr_round):
    evs = ev_by_pr.get(n, [])
    o_ts = m_ts = o_src = m_src = m_tier = o_tier = None
    if n in tbl_anvil and tbl_anvil[n].get("merge_ts"):
        t = tbl_anvil[n]
        m_ts, m_src, m_tier = (harness.to_utc(t["merge_ts"]),
                               t["merge_source"] + " [Q15 table]", t["merge_tier"])
    else:
        cand = [e for e in evs if harness.ts(e) and is_merge_event(e, n)]
        if cand:
            p = sorted(cand, key=lambda e: (SRC_PRIO[ev_source_kind(e)],
                                            harness.ts(e), e["event_id"]))[0]
            m_ts, m_src, m_tier = (harness.ts(p),
                                   ev_source_kind(p) + f" [{p['event_id']}]",
                                   p["evidence_tier"])
    ocand = [e for e in evs if harness.ts(e) and RE_LEDGER_OPEN.search(e.get("notes") or "")]
    if ocand:
        p = sorted(ocand, key=lambda e: (SRC_PRIO[ev_source_kind(e)],
                                         harness.ts(e), e["event_id"]))[0]
        o_ts, o_src, o_tier = (harness.ts(p), ev_source_kind(p) + f" [{p['event_id']}]",
                               p["evidence_tier"])
    elif n in tbl_anvil:
        o_ts, o_src, o_tier = (harness.to_utc(tbl_anvil[n]["open_ts"]),
                               tbl_anvil[n]["open_source"] + " [Q15 table]", "api")
    b_detail[n] = dict(pr=n, round=pr_round[n], lane=pr_lane[n], open=o_ts, open_src=o_src,
                       open_tier=o_tier, merge=m_ts, merge_src=m_src, merge_tier=m_tier)
    if o_ts and m_ts:
        B[n] = dict(b_detail[n], lat=int((m_ts - o_ts).total_seconds()))

harness.provenance(len(pr_round), len(B),
                   "merged anvil PRs with BOTH a corpus-event open anchor and a corpus-event "
                   "merge anchor (SOURCE B); dropped = one side has no parsable timestamp")
B_valid = {n: d for n, d in B.items() if d["lat"] >= 0}
harness.provenance(B, B_valid, "SOURCE B rows whose open anchor strictly precedes the merge")

print()
print(f"{'pr':<5}{'rnd':<6}{'lane':<7}{'open (corpus)':<21}{'open source':<40}"
      f"{'merge (corpus)':<21}{'merge source':<44}{'merge tier':<15}{'lat_s':>7}")
for n in sorted(b_detail):
    d = b_detail[n]
    print(f"{n:<5}{d['round']:<6}{d['lane']:<7}{fmt(d['open']):<21}{str(d['open_src'])[:39]:<40}"
          f"{fmt(d['merge']):<21}{str(d['merge_src'])[:43]:<44}{str(d['merge_tier']):<15}"
          f"{B[n]['lat'] if n in B else '-':>7}")

print()
print("  TIER DRIFT — corpus anchor minus API anchor, per PR (s; negative = corpus earlier).")
print("  preflight-calibration.md measured reconstructed-vs-machine drift +56 s .. +5841 s "
      "on mobo.")
dm, do = [], []
for n in sorted(B):
    if n in A:
        d1 = int((B[n]["merge"] - A[n]["merge"]).total_seconds())
        d2 = int((B[n]["open"] - A[n]["open"]).total_seconds())
        dm.append(d1)
        do.append(d2)
        print(f"    PR#{n:<3} round={B[n]['round']:<5} merge_drift={d1:>6}s  "
              f"open_drift={d2:>6}s   merge_tier={B[n]['merge_tier']:<14} "
              f"open_tier={B[n]['open_tier']}")
print(f"    merge-anchor drift n={len(dm)} min={min(dm)} median={med(dm)} max={max(dm)}")
print(f"    open-anchor  drift n={len(do)} min={min(do)} median={med(do)} max={max(do)}")

# =====================================================================
# 4. PER-ROUND LATENCY SERIES + GATE STATE
# =====================================================================
print()
print("=" * 78)
print("4. PER-ROUND OPEN->MERGE LATENCY SERIES  (n<3 flagged)")
print("=" * 78)


def series(store, rnd, lane=None):
    return sorted(d["lat"] for d in store.values()
                  if d["round"] == rnd and (lane is None or d["lane"] == lane))


rounds = sorted({d["round"] for d in A.values()})
print("Rounds with ZERO merged PRs (no latency series exists at all): "
      f"{sorted({str(rc(r)) for r in anvil} - set(rounds))}")
print()
print("SOURCE A (api anchors — the only source covering every merged PR):")
print(f"  {'round':<7}{'lane':<7}{'n':>4}{'min':>7}{'median':>8}{'max':>7}   values")
for rnd in rounds:
    for lane in [None] + sorted({d["lane"] for d in A_valid.values() if d["round"] == rnd}):
        v = series(A_valid, rnd, lane)
        if not v:
            continue
        print(f"  {rnd:<7}{(lane or 'BOTH'):<7}{len(v):>4}{v[0]:>7}{med(v):>8}{v[-1]:>7}   "
              f"{v}{'  <FLAG n<3>' if len(v) < 3 else ''}")
print()
print("SOURCE B (corpus-event anchors — thinner):")
for rnd in sorted({d["round"] for d in B_valid.values()}):
    for lane in [None] + sorted({d["lane"] for d in B_valid.values() if d["round"] == rnd}):
        v = series(B_valid, rnd, lane)
        if not v:
            continue
        print(f"  {rnd:<7}{(lane or 'BOTH'):<7}{len(v):>4}{v[0]:>7}{med(v):>8}{v[-1]:>7}   "
              f"{v}{'  <FLAG n<3>' if len(v) < 3 else ''}")

print()
print("GATE STATE per round (pr_checks.jsonl, tier api). review_incomplete_at_merge = a")
print("non-skipped 'review' run had no completed_at, or one later than merged_at.")
print(f"  {'round':<7}{'merged':>7}{'rev_incomplete':>15}{'gated':>7}   merge-minus-review_end")
for rnd in rounds:
    ds = [d for d in A.values() if d["round"] == rnd]
    inc = [d for d in ds if d["rev_inc"]]
    ends = sorted(d["m_r_end"] for d in ds if d["m_r_end"] is not None)
    print(f"  {rnd:<7}{len(ds):>7}{len(inc):>15}{len(ds) - len(inc):>7}   "
          f"min={ends[0]} median={med(ends)} max={ends[-1]}   incomplete "
          f"PRs {[d['pr'] for d in inc]}")
print("  Gated-round baseline (rounds where EVERY merge waited for review): "
      f"{[r for r in rounds if not any(d['rev_inc'] for d in A.values() if d['round'] == r)]}")

# =====================================================================
# 5. ROUND 3.2 SPLIT AT 09:35:00Z
# =====================================================================
print()
print("=" * 78)
print(f"5. ROUND 3.2 SPLIT AT {fmt(SPLIT)} (split on MERGE time)")
print("=" * 78)
for name, store in (("SOURCE A (api)", A_valid), ("SOURCE B (corpus)", B_valid)):
    print(f"\n{name}:")
    for lane in (None, "web", "local"):
        pre = sorted(d["lat"] for d in store.values()
                     if d["round"] == "3.2" and d["merge"] < SPLIT
                     and (lane is None or d["lane"] == lane))
        post = sorted(d["lat"] for d in store.values()
                      if d["round"] == "3.2" and d["merge"] >= SPLIT
                      and (lane is None or d["lane"] == lane))
        lbl = lane or "BOTH LANES"
        print(f"  {lbl:<11} pre-09:35  {dist(pre)}")
        print(f"  {lbl:<11} post-09:35 {dist(post)}")
        if pre and post:
            print(f"  {lbl:<11} median pre={med(pre)}s  post={med(post)}s  "
                  f"ratio pre/post = {med(pre) / med(post):.2f}x")
print()
print("  PRs on each side of the split (SOURCE A merge time):")
for side, sel in (("pre", lambda d: d["merge"] < SPLIT), ("post", lambda d: d["merge"] >= SPLIT)):
    print(f"    {side:<5} {sorted(d['pr'] for d in A_valid.values() if d['round'] == '3.2' and sel(d))}")
print()
print("  Post-09:35 round-3.2 medians against EVERY other round's median (SOURCE A):")
post32 = sorted(d["lat"] for d in A_valid.values() if d["round"] == "3.2" and d["merge"] >= SPLIT)
for rnd in rounds:
    v = series(A_valid, rnd)
    excl = sorted(d["lat"] for d in A_valid.values()
                  if d["round"] == rnd and not (rnd == "3.2" and d["merge"] >= SPLIT))
    print(f"    round {rnd:<5} median={med(v)}s (n={len(v)})   "
          f"excluding post-09:35 3.2: median={med(excl)}s (n={len(excl)})")
print(f"    round 3.2 post-09:35 median = {med(post32)}s (n={len(post32)})")

# =====================================================================
# 6. PLAN-LANDING MERGES — rules
# =====================================================================
print()
print("=" * 78)
print("6. PLAN-LANDING MERGES — identification rules")
print("=" * 78)
print("""CAUTION honoured (harness module doc): on ANVIL rows file_class classifies the
EVIDENCE SOURCE (ledger / driver_log / commit_metadata / run_report), NOT the
touched paths. The plan's literal 'merge events with file_class = plan' is
therefore NOT COMPUTABLE on anvil. Q08's cluster-queue intermediate reached the
same conclusion and parked every anvil merge under 'plan_merge_unknown_anvil'.
Three explicit substitutes are run; all three are reported, none is preferred
silently.

  RULE P-A (branch name). A merged PR counts iff some record carrying that
  pr_number has a non-null `branch` matching  ^docs/(oracle-)?plans?[-/] .
  MEASURED DEFECTS: (i) the driver names its PLAN-phase worker branch
  docs/plan-<runstamp>--run-<lane> whether or not a plan was written, so P-A
  counts PRs whose own text says none was; (ii) `branch` is null on EVERY
  web-lane round-3.2 PR, so P-A is structurally blind on exactly the lane H021
  is about.

  RULE P-B (artifact text, PR-joined). A merged PR counts iff some record
  carrying that pr_number matches the plan-ARTIFACT regex below AND no record
  carrying it matches the negation regex. This joins the web ledger's
  'push + open' row (which describes what the PR contains) to the merge via
  pr_number. Structurally blind where the lane's prose is terse (the local
  driver log names only the branch).

  RULE P-E (artifact text, EVENT-level). An EVENT counts iff it carries a merge
  marker AND matches the plan-artifact regex AND not the negation. P-E is the
  only rule that reaches round-3.2 web's merges 11-13, which the ledger records
  WITHOUT a PR number and which pr_checks.jsonl therefore does not contain.

  All judgment is confined to these three regexes, printed verbatim:""")
RE_PLAN_BRANCH = re.compile(r"^docs/(oracle-)?plans?[-/]")
RE_PLAN_TEXT = re.compile(
    r"docs/plans/|`covers:|covers:\s*\[|\bslug:\s|plan\s+`[a-z0-9][a-z0-9-]*`|"
    r"\bmilestone plan\b|amended the (existing )?[`a-z0-9-]*\s*plan|"
    r"\bplan\b[^.]{0,40}\b\d{2,4}\s+lines\b|\bplan has landed\b", re.I)
RE_PLAN_NEG = re.compile(
    r"no plan written|instead of planning|rather than writing a plan", re.I)
RE_PLAN_AMEND = re.compile(r"amend(?:ed|ing|s)? the [^.|]{0,40}plan", re.I)
print(f"    P-A branch   : {RE_PLAN_BRANCH.pattern}")
print(f"    plan artifact: {RE_PLAN_TEXT.pattern}")
print(f"    negation     : {RE_PLAN_NEG.pattern}")
print(f"    amendment    : {RE_PLAN_AMEND.pattern}   (sub-flag, not a separate rule)")

plan_A, plan_B, plan_neg, plan_amend = {}, {}, {}, {}
for n in sorted(pr_round):
    evs = ev_by_pr.get(n, [])
    br = [e.get("branch") for e in evs if e.get("branch")]
    plan_A[n] = any(RE_PLAN_BRANCH.match(b) for b in br)
    hits = [e["event_id"] for e in evs if RE_PLAN_TEXT.search(text(e))]
    negs = [e["event_id"] for e in evs if RE_PLAN_NEG.search(text(e))]
    plan_neg[n] = negs
    plan_B[n] = bool(hits) and not negs
    plan_amend[n] = plan_B[n] and any(RE_PLAN_AMEND.search(text(e)) for e in evs)

print()
print(f"{'pr':<5}{'round':<7}{'lane':<7}{'branch(es) on record':<42}{'P-A':<6}{'P-B':<6}"
      f"{'amend':<7}negation hits")
for n in sorted(pr_round):
    br = sorted({e["branch"] for e in ev_by_pr.get(n, []) if e.get("branch")})
    print(f"{n:<5}{pr_round[n]:<7}{pr_lane[n]:<7}"
          f"{(', '.join(br) or '(none on record)')[:41]:<42}"
          f"{str(plan_A[n]):<6}{str(plan_B[n]):<6}{str(plan_amend[n]):<7}{plan_neg[n] or ''}")
print()
print(f"P-A and P-B disagree on PRs: {[n for n in sorted(pr_round) if plan_A[n] != plan_B[n]]}")
print("PRs with NO `branch` on any record (P-A structurally blind): "
      f"{[n for n in sorted(pr_round) if not any(e.get('branch') for e in ev_by_pr.get(n, []))]}")
print("Rule coverage per (round, lane) — which rule has evidence to work with at all:")
print(f"  {'round':<7}{'lane':<7}{'merged PRs':>11}{'with branch':>13}{'with plan-text or neg':>23}")
for rnd in rounds:
    for lane in ("local", "web"):
        ms = [n for n in pr_round if pr_round[n] == rnd and pr_lane[n] == lane]
        if not ms:
            continue
        nb = sum(1 for n in ms if any(e.get("branch") for e in ev_by_pr[n]))
        nt = sum(1 for n in ms if any(RE_PLAN_TEXT.search(text(e)) or RE_PLAN_NEG.search(text(e))
                                      for e in ev_by_pr[n]))
        print(f"  {rnd:<7}{lane:<7}{len(ms):>11}{nb:>13}{nt:>23}")

# ---- P-E: event-level merge inventory ------------------------------------
print()
print("""EVENT-LEVEL MERGE INVENTORY (rule P-E). A record is a merge record iff
  event_class=='pr_merged'
  OR its notes carry a ledger column-2 label MERGE / MERGED / merge <n>
  OR it is a LEDGER row (notes start 'ledger table row') whose raw carries a
     'Merge <n>' merge index.
The generic phrase 'PR #<n> merged' alone is NOT enough at event level: it also
occurs in findings and in commit subjects that only DISCUSS a merge (e.g. F33's
'PR #30 merged into run/web while the review check was still running'). Records
are then collapsed to distinct merges by (round, lane, key), key = pr_number when
present, else the 'Merge <n>' index; an index-keyed merge whose time is within
90 s of a PR-keyed merge in the same round-lane is dropped as the same merge
recorded twice.
Merge TIME for a PR-keyed merge falls back to pr_checks merged_at (tier api) when
every corpus record of that merge has a null timestamp — otherwise merges 3, 4,
8 of round-3.2 web (ledger time cells redacted to '08:35:5xZ' etc.) could not be
placed on either side of the 09:35 split at all.""")


def is_merge_record(r):
    if r["event_class"] == "pr_merged":
        return True
    if RE_LEDGER_MERGE.search(r.get("notes") or ""):
        return True
    if (r.get("notes") or "").startswith("ledger table row") and \
            re.search(r"\bmerge \d+\b", r.get("raw") or "", re.I):
        return True
    return False


merge_events = [r for r in anvil if is_merge_record(r)]
harness.provenance(anvil, merge_events, "anvil records that are merge records "
                                        "(event_class pr_merged | ledger column-2 label "
                                        "MERGE/MERGED/merge <n> | ledger row carrying a "
                                        "'Merge <n>' index)")

groups = defaultdict(list)
for r in merge_events:
    n = r.get("pr_number")
    if n is not None:
        key = ("pr", n)
    else:
        m = re.search(r"\bmerge (\d+)\b", r.get("raw") or "", re.I)
        key = ("idx", m.group(1)) if m else ("ev", r["event_id"])
    groups[(str(rc(r)), r["lane"], key)].append(r)
harness.provenance(merge_events, groups, "merge records collapsed to distinct merges by "
                                         "(canonical round, lane, pr_number | 'Merge <n>' index)")

pe = {}
for k, evs in groups.items():
    ts = sorted([harness.ts(e) for e in evs if harness.ts(e)])
    t = ts[0] if ts else None
    tsrc = "corpus" if t else "-"
    hit = any(RE_PLAN_TEXT.search(text(e)) for e in evs)
    neg = any(RE_PLAN_NEG.search(text(e)) for e in evs)
    amd = any(RE_PLAN_AMEND.search(text(e)) for e in evs)
    if k[2][0] == "pr":  # a PR-keyed merge also sees that PR's 'push + open' row
        n = k[2][1]
        hit = hit or any(RE_PLAN_TEXT.search(text(e)) for e in ev_by_pr[n])
        neg = neg or any(RE_PLAN_NEG.search(text(e)) for e in ev_by_pr[n])
        amd = amd or any(RE_PLAN_AMEND.search(text(e)) for e in ev_by_pr[n])
        if t is None and n in A:
            t, tsrc = A[n]["merge"], "api merged_at"
    pe[k] = dict(ts=t, ts_src=tsrc, plan=hit and not neg,
                 amend=amd and hit and not neg, evs=[e["event_id"] for e in evs])

dupes = []
for k in list(pe):
    if k[2][0] != "idx" or pe[k]["ts"] is None:
        continue
    for k2 in pe:
        if k2[0] == k[0] and k2[1] == k[1] and k2[2][0] == "pr" and pe[k2]["ts"] \
                and abs((pe[k]["ts"] - pe[k2]["ts"]).total_seconds()) <= 90:
            dupes.append((k, k2))
            del pe[k]
            break
harness.provenance(len(groups), len(pe),
                   "index-keyed merges dropped as duplicates of a PR-keyed merge in the same "
                   f"round-lane within 90 s: {[(a[0], a[1], a[2], '==', b[2]) for a, b in dupes]}")

print()
print(f"  {'round':<7}{'lane':<7}{'key':<12}{'ts (earliest)':<22}{'ts src':<14}{'plan(P-E)':<11}"
      f"{'amend':<7}{'neg':<6}records")
for k in sorted(pe, key=lambda k: (k[0], k[1], pe[k]["ts"] or harness.to_utc("2000-01-01T00:00:00Z"))):
    neg = any(RE_PLAN_NEG.search(text(e)) for e in groups[k]) or \
        (k[2][0] == "pr" and any(RE_PLAN_NEG.search(text(e)) for e in ev_by_pr[k[2][1]]))
    print(f"  {k[0]:<7}{k[1]:<7}{keylab(k[2]):<12}{fmt(pe[k]['ts']):<22}{pe[k]['ts_src']:<14}"
          f"{str(pe[k]['plan']):<11}{str(pe[k]['amend']):<7}{str(neg):<6}{pe[k]['evs']}")

# =====================================================================
# 7. ROUND LIFETIMES
# =====================================================================
print()
print("=" * 78)
print("7. ROUND LIFETIMES from timestamped anvil events (canonical round)")
print("=" * 78)
CLOCKLESS = harness.to_utc("2026-08-20T00:00:00Z")
clocked = [r for r in anv_ts if harness.ts(r) != CLOCKLESS]
harness.provenance(anv_ts, clocked, "timestamped anvil rows EXCLUDING the date-only stamp "
                                    "2026-08-20T00:00:00Z (records with a parsable date but "
                                    "no clock time — e.g. the OD-n decision documents)")
print("Two lifetimes per (round, lane): over all timestamped records, and over")
print("clock-timed records only (the date-only 00:00:00Z stamps drag some rounds to")
print("midnight). The clock-timed span is the one used for the drain rates below.")
print(f"{'round':<7}{'lane':<7}{'recs':>6}{'w/ ts':>7}{'clocked':>9}  {'first (clocked)':<22}"
      f"{'last (clocked)':<22}{'span_s':>8}{'span_h':>8}")
life_c = {}
for rnd in sorted({str(rc(r)) for r in anvil}):
    for lane in ("local", "web", None):
        allr = [r for r in anvil if str(rc(r)) == rnd and (lane is None or r["lane"] == lane)]
        wts = [r for r in anv_ts if str(rc(r)) == rnd and (lane is None or r["lane"] == lane)]
        ck = [r for r in clocked if str(rc(r)) == rnd and (lane is None or r["lane"] == lane)]
        if not allr:
            continue
        if not ck:
            print(f"{rnd:<7}{(lane or 'BOTH'):<7}{len(allr):>6}{len(wts):>7}{0:>9}  "
                  f"NOT DERIVABLE — no clock-timed record")
            continue
        ts = sorted(harness.ts(r) for r in ck)
        span = int((ts[-1] - ts[0]).total_seconds())
        life_c[(rnd, lane or "BOTH")] = (ts[0], ts[-1], span, len(ck))
        print(f"{rnd:<7}{(lane or 'BOTH'):<7}{len(allr):>6}{len(wts):>7}{len(ck):>9}  "
              f"{fmt(ts[0]):<22}{fmt(ts[-1]):<22}{span:>8}{span / 3600:>8.3f}")

# =====================================================================
# 8. PLAN-DRAIN RATES
# =====================================================================
print()
print("=" * 78)
print("8. PLAN-LANDING MERGES PER HOUR, PER ROUND")
print("=" * 78)
print("Denominator = the (round, lane) clock-timed span from section 7.")
print("'merges(PR)' = merged PRs in pr_checks; 'merges(all)' = distinct merges from the")
print("P-E event inventory, which includes ledger merges recorded without a PR number.")
print()
print(f"  {'round':<7}{'lane':<7}{'merges(PR)':>11}{'merges(all)':>12}{'span_h':>8}"
      f"{'P-A':>5}{'P-B':>5}{'P-E':>5}{'P-E new':>8}{'P-A/h':>8}{'P-B/h':>8}{'P-E/h':>8}"
      f"{'P-E new/h':>10}{'all merges/h':>13}")
drain = {}
for rnd in rounds:
    for lane in ("local", "web", None):
        ms = [n for n in pr_round if pr_round[n] == rnd and (lane is None or pr_lane[n] == lane)]
        if not ms:
            continue
        key = (rnd, lane or "BOTH")
        gs = [k for k in pe if k[0] == rnd and (lane is None or k[1] == lane)]
        n_all = len(gs)
        pE = sum(1 for k in gs if pe[k]["plan"])
        pEnew = sum(1 for k in gs if pe[k]["plan"] and not pe[k]["amend"])
        a, b = sum(plan_A[n] for n in ms), sum(plan_B[n] for n in ms)
        if key not in life_c:
            print(f"  {rnd:<7}{(lane or 'BOTH'):<7}{len(ms):>11}{n_all:>12}"
                  f"   NOT DERIVABLE — no clock-timed events for this (round, lane)")
            continue
        h = life_c[key][2] / 3600.0
        drain[key] = dict(A=a / h, B=b / h, E=pE / h, Enew=pEnew / h, all=n_all / h,
                          nA=a, nB=b, nE=pE, nEnew=pEnew, nall=n_all, h=h)
        print(f"  {rnd:<7}{(lane or 'BOTH'):<7}{len(ms):>11}{n_all:>12}{h:>8.3f}"
              f"{a:>5}{b:>5}{pE:>5}{pEnew:>8}{a / h:>8.3f}{b / h:>8.3f}{pE / h:>8.3f}"
              f"{pEnew / h:>10.3f}{n_all / h:>13.3f}")

print()
print("ROUND 3.2 SPLIT INTO PRE-/POST-09:35 DRAIN WINDOWS")
print("windows: (round-lane clock-timed start -> 09:35:00Z) and (09:35:00Z -> round end)")
print(f"  {'round/lane':<13}{'window':<6}{'from':<22}{'to':<22}{'h':>7}{'merges':>8}"
      f"{'P-E plan':>10}{'P-E new':>9}{'merges/h':>10}{'P-E/h':>8}{'P-E new/h':>11}")
for lane in ("web", "local", None):
    key = ("3.2", lane or "BOTH")
    if key not in life_c:
        continue
    t0, t1 = life_c[key][0], life_c[key][1]
    for label, w0, w1 in (("pre", t0, min(SPLIT, t1)), ("post", SPLIT, t1)):
        if w1 <= w0:
            print(f"  {('3.2/' + (lane or 'BOTH')):<13}{label:<6}{fmt(w0):<22}{fmt(w1):<22}"
                  f"   EMPTY WINDOW — this round-lane's last clock-timed event "
                  f"({fmt(t1)}) is before the 09:35 split, so it has no post-split window")
            continue
        gs = [k for k in pe if k[0] == "3.2" and (lane is None or k[1] == lane)
              and pe[k]["ts"] and w0 <= pe[k]["ts"] < w1] if label == "pre" else \
             [k for k in pe if k[0] == "3.2" and (lane is None or k[1] == lane)
              and pe[k]["ts"] and w0 <= pe[k]["ts"] <= w1]
        h = (w1 - w0).total_seconds() / 3600.0
        pE = sum(1 for k in gs if pe[k]["plan"])
        pEnew = sum(1 for k in gs if pe[k]["plan"] and not pe[k]["amend"])
        print(f"  {('3.2/' + (lane or 'BOTH')):<13}{label:<6}{fmt(w0):<22}{fmt(w1):<22}"
              f"{h:>7.3f}{len(gs):>8}{pE:>10}{pEnew:>9}{len(gs) / h:>10.3f}{pE / h:>8.3f}"
              f"{pEnew / h:>11.3f}")
        print(f"    merges in window: {sorted(keylab(k[2]) for k in gs)}"
              f"   plan-landing: {sorted(keylab(k[2]) for k in gs if pe[k]['plan'])}")
print()
print("  NOTE: merges with a null timestamp cannot be placed in a window and are dropped")
print("  from the split (they still appear in the round totals above). Round-3.2 web")
print("  merges with null ts: "
      f"{sorted(keylab(k[2]) for k in pe if k[0] == '3.2' and k[1] == 'web' and not pe[k]['ts'])}")

print()
print("DRAIN-RATE RATIO, round 3.2 vs anvil web 3.6 (H021 names '>= 2x'):")
w36 = drain.get(("3.6", "web"))
for lane in ("web", "local", None):
    d = drain.get(("3.2", lane or "BOTH"))
    if not (d and w36):
        continue
    for k, nm in (("A", "P-A"), ("B", "P-B"), ("E", "P-E"), ("Enew", "P-E new-plans-only"),
                  ("all", "all merges")):
        r = (d[k] / w36[k]) if w36[k] else None
        lab = f"{r:.2f}x" if r is not None else "UNDEFINED (web-3.6 denominator is 0)"
        print(f"  3.2/{(lane or 'BOTH'):<5} {nm:<20} {d[k]:>7.3f}/h "
              f"({d['n' + k]} in {d['h']:.3f} h)  vs  web-3.6 {w36[k]:>7.3f}/h "
              f"({w36['n' + k]} in {w36['h']:.3f} h)   ratio = {lab}")

# =====================================================================
# 9. OBSERVED WORKER / CYCLE TIME
# =====================================================================
print()
print("=" * 78)
print("9. OBSERVED WORKER TIME AND FULL CYCLE TIME, per round-lane")
print("=" * 78)
print("""Two anchors, because the two lanes record dispatch differently:
  W1 = (PR open anchor) - (latest event_class=='worker_dispatched' on the same
       (canonical round, lane) before that open). Present on the local lane and
       on web round 3.6; ABSENT on web round 3.2, whose ledger records dispatch
       as a prose row, not a typed event.
  W2 = (PR open anchor) - (latest event with phase in {ORACLE, STEWARD, PLAN} on
       the same (round, lane) before that open). Present on both lanes.
cycle = worker time + open->merge latency (SOURCE A latency).""")
disp = [r for r in clocked if r["event_class"] == "worker_dispatched"]
harness.provenance(clocked, disp, "timestamped anvil rows with event_class=='worker_dispatched' "
                                 "(W1 anchor)")
phasem = [r for r in clocked if r.get("phase") in ("ORACLE", "STEWARD", "PLAN")]
harness.provenance(clocked, phasem, "timestamped anvil rows with phase in "
                                   "{ORACLE, STEWARD, PLAN} (W2 anchor); both anchor pools exclude the date-only 00:00:00Z stamps")


def anchor(pool, d):
    c = [r for r in pool if r["lane"] == d["lane"] and str(rc(r)) == d["round"]
         and harness.ts(r) < d["open"]]
    return max(c, key=lambda r: harness.ts(r)) if c else None


W1, W2, CY1, CY2 = (defaultdict(list) for _ in range(4))
print()
print(f"  {'pr':<5}{'round':<6}{'lane':<7}{'W1 anchor':<22}{'W1_s':>7}  {'W2 anchor':<22}"
      f"{'W2_s':>7}{'lat_s':>7}{'cycle1':>8}{'cycle2':>8}")
for n, d in sorted(A_valid.items()):
    a1, a2 = anchor(disp, d), anchor(phasem, d)
    w1 = int((d["open"] - harness.ts(a1)).total_seconds()) if a1 else None
    w2 = int((d["open"] - harness.ts(a2)).total_seconds()) if a2 else None
    if w1 is not None:
        W1[(d["round"], d["lane"])].append(w1)
        CY1[(d["round"], d["lane"])].append(w1 + d["lat"])
    if w2 is not None:
        W2[(d["round"], d["lane"])].append(w2)
        CY2[(d["round"], d["lane"])].append(w2 + d["lat"])
    print(f"  {n:<5}{d['round']:<6}{d['lane']:<7}"
          f"{(a1['event_id'] + ' ' + a1['timestamp_utc']) if a1 else '-':<22}"
          f"{(w1 if w1 is not None else '-'):>7}  "
          f"{(a2['event_id'] + ' ' + a2['timestamp_utc']) if a2 else '-':<22}"
          f"{(w2 if w2 is not None else '-'):>7}{d['lat']:>7}"
          f"{(w1 + d['lat'] if w1 is not None else '-'):>8}"
          f"{(w2 + d['lat'] if w2 is not None else '-'):>8}")
print()
print(f"  {'round':<7}{'lane':<7}{'n(W1)':>7}{'W1 med':>8}{'n(W2)':>7}{'W2 med':>8}"
      f"{'lat med':>9}{'cycle1 med':>12}{'cycle2 med':>12}")
for key in sorted(set(list(CY1) + list(CY2))):
    lat = series(A_valid, key[0], key[1])
    print(f"  {key[0]:<7}{key[1]:<7}{len(W1[key]):>7}{str(med(W1[key])):>8}"
          f"{len(W2[key]):>7}{str(med(W2[key])):>8}{str(med(lat)):>9}"
          f"{str(med(CY1[key])):>12}{str(med(CY2[key])):>12}")
print()
print("  ITERATION CADENCE (the plan's `iteration` read). Distinct non-null iteration")
print("  numbers per (round, lane) among clock-timed records, and the clock-timed span")
print("  divided by that count.")
print(f"    {'round':<7}{'lane':<7}{'iterations':>11}{'max it':>8}{'span_s':>9}"
      f"{'s / iteration':>15}{'merges':>8}{'merges / iteration':>20}")
for key in sorted(life_c):
    if key[1] == "BOTH":
        continue
    its = {r["iteration"] for r in clocked
           if str(rc(r)) == key[0] and r["lane"] == key[1] and r.get("iteration") is not None}
    if not its:
        continue
    sp = life_c[key][2]
    nm = len([k for k in pe if k[0] == key[0] and k[1] == key[1]])
    print(f"    {key[0]:<7}{key[1]:<7}{len(its):>11}{max(its):>8}{sp:>9}"
          f"{sp / len(its):>15.1f}{nm:>8}{nm / len(its):>20.3f}")
print()
print("  Directly-stated worker durations found in the corpus prose (regex "
      "'(worker|dispatch)...<n>m<n>s'):")
RE_DUR = re.compile(r"(?:worker|dispatch)[^.|]{0,40}?\b(\d+)m(\d+)s\b", re.I)
for r in anvil:
    m = RE_DUR.search(text(r))
    if m:
        print(f"    {r['event_id']:<10} lane={r['lane']:<6} round={str(rc(r)):<5} "
              f"ts={str(r.get('timestamp_utc')):<22} '{m.group(0)}' = "
              f"{int(m.group(1)) * 60 + int(m.group(2))} s")

# =====================================================================
# 10. HYPOTHETICAL TIME-TO-DRAIN
# =====================================================================
print()
print("=" * 78)
print("10. HYPOTHETICAL TIME-TO-DRAIN vs REMAINING LIFETIME")
print("=" * 78)
print("""The plan's formula is (plan queue size at each point x gated median latency +
observed worker time). The queue SIZE at each point is H012/Q12's reconstruction,
which this worker was instructed NOT to compute, so the absolute product is NOT
DERIVABLE here. What IS computed is the inverse, entirely from this query's own
numbers: at each merge point t, Q*(t) = floor(remaining_lifetime(t) / cycle_cost)
— the LARGEST plan queue that could still drain inside that round-lane's
remaining lifetime at its own observed cost per item. Feed Q12's queue count in
and the comparison follows: the projection exceeds the remaining lifetime exactly
when queue(t) > Q*(t). Both cycle-cost variants (W1- and W2-anchored) are shown.
remaining_lifetime(t) = (round-lane last clock-timed event) - t.""")
for rnd in rounds:
    for lane in ("local", "web"):
        key = (rnd, lane)
        if key not in life_c:
            continue
        lat = med(series(A_valid, rnd, lane))
        if lat is None:
            continue
        end = life_c[key][1]
        pts = sorted((d["merge"], d["pr"]) for d in A_valid.values()
                     if d["round"] == rnd and d["lane"] == lane)
        c1, c2 = med(CY1[key]), med(CY2[key])
        def sfx(v):
            return f"{v}s" if v is not None else "n/a"
        print(f"\n  round {rnd} lane {lane}:  median latency={lat}s  "
              f"W1 med={sfx(med(W1[key]))}  W2 med={sfx(med(W2[key]))}  "
              f"cycle1={sfx(c1)}  cycle2={sfx(c2)}")
        print(f"    round end (last clock-timed event) = {fmt(end)}  "
              f"(n merges plotted = {len(pts)})")
        print(f"    {'after PR':<10}{'t (merge)':<22}{'remaining_s':>12}{'Q*(cycle1)':>12}"
              f"{'Q*(cycle2)':>12}")
        for t, n in pts:
            rem = int((end - t).total_seconds())
            q1 = max(rem // c1, 0) if c1 else None
            q2 = max(rem // c2, 0) if c2 else None
            print(f"    {('#' + str(n)):<10}{fmt(t):<22}{rem:>12}"
                  f"{(q1 if q1 is not None else '-'):>12}{(q2 if q2 is not None else '-'):>12}")

print()
print("  Cross-round cost table (what one more gated item costs, per round-lane):")
print(f"    {'round':<7}{'lane':<7}{'lat med':>9}{'cycle1':>9}{'cycle2':>9}"
      f"{'span_s':>9}{'span/cycle1':>13}{'span/cycle2':>13}")
for key in sorted(life_c):
    if key[1] == "BOTH" or key[0] not in rounds:
        continue
    lat = med(series(A_valid, key[0], key[1]))
    if lat is None:
        continue
    c1, c2 = med(CY1[key]), med(CY2[key])
    sp = life_c[key][2]
    print(f"    {key[0]:<7}{key[1]:<7}{lat:>9}{str(c1):>9}{str(c2):>9}{sp:>9}"
          f"{(f'{sp / c1:.1f}' if c1 else '-'):>13}{(f'{sp / c2:.1f}' if c2 else '-'):>13}")

# =====================================================================
print()
print("=" * 78)
print("PROVENANCE")
print("=" * 78)
print(harness.dump_provenance())
