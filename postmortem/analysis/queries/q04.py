#!/usr/bin/env python3
"""Q04 — check-run join on anvil web round 3.2 (serves H005, H023).

NUMBERS AND PROVENANCE ONLY. No verdicts.

Run from postmortem/analysis/ (or with it on sys.path):
    python3 queries/q04.py
"""
import json
import statistics
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import harness  # noqa: E402

ORCH = harness.to_utc("2026-08-20T10:24:29Z")      # ORCHESTRATE anchor (web:0816)
PLAN_RUN_END = harness.to_utc("2026-08-20T10:49:00Z")  # the plan's "~10:49Z"
LAT_PATH = Path(__file__).resolve().parent / "cluster-latency-intermediate.json"

out = []
def p(*a):
    line = " ".join(str(x) for x in a)
    out.append(line)
    print(line)


def fmt(dt):
    return None if dt is None else dt.strftime("%Y-%m-%dT%H:%M:%SZ")


# ---------------------------------------------------------------- events side
rows = harness.load()
p(f"harness {harness.HARNESS_VERSION}; events_unified rows = {len(rows)}")

anvil = [r for r in rows if r["repo"] == "anvil"]
harness.provenance(rows, anvil, "repo == anvil")

web = [r for r in anvil if r["lane"] == "web"]
harness.provenance(anvil, web, "lane == web (anvil)")

r32 = [r for r in web if r.get("round") == "3.2"]
harness.provenance(web, r32, "round == 3.2 (anvil web)")

r32_pr = [r for r in r32 if r.get("pr_number") is not None]
harness.provenance(r32, r32_pr, "anvil web 3.2 records carrying a pr_number")

PRS = sorted({r["pr_number"] for r in r32_pr})
p(f"anvil web round 3.2: {len(r32)} events, {len(PRS)} distinct PRs = {PRS}")

r32_ts = [r for r in r32 if harness.ts(r) is not None]
harness.provenance(r32, r32_ts, "anvil web 3.2 records with non-null timestamp_utc")
last_ev = max(r32_ts, key=harness.ts)
p(f"anvil web 3.2 event time span: {fmt(min(harness.ts(r) for r in r32_ts))} .. "
  f"{fmt(max(harness.ts(r) for r in r32_ts))}")
p(f"LAST TIMESTAMPED anvil web 3.2 record: event_id={last_ev['event_id']} "
  f"ts={fmt(harness.ts(last_ev))} phase={last_ev.get('phase')} "
  f"class={last_ev.get('event_class')}/{last_ev.get('event_subclass')} "
  f"tier={last_ev['evidence_tier']} src={last_ev.get('source_path')}:{last_ev.get('source_line')}")
p(f"  raw: {last_ev.get('raw')!r}")
p(f"  (records after it in file order carry timestamp_utc = null: "
  f"{[r['event_id'] for r in r32 if harness.ts(r) is None]})")
p(f"  distinct evidence_tier over the 53: "
  f"{sorted({r['evidence_tier'] for r in r32})}")

# next anvil web event after round 3.2, for context on where the run resumed
later = [r for r in web if harness.ts(r) is not None and harness.ts(r) > ORCH]
harness.provenance(web, later, "anvil web records timestamped after 10:24:29Z (context)")
if later:
    nxt = min(later, key=harness.ts)
    p(f"next anvil web event after 10:24:29Z: {nxt['event_id']} {fmt(harness.ts(nxt))} "
      f"round={nxt.get('round')} phase={nxt.get('phase')}")

# ledger merge/open prose rows, kept for the API-vs-ledger comparison
ledger_ts = {}
for r in r32_pr:
    txt = (r.get("raw") or "")
    n = r["pr_number"]
    if "MERGED" in txt or "merged" in txt:
        ledger_ts.setdefault(("merge", n), []).append((r["event_id"], r.get("ts_raw") or r.get("timestamp_utc"), txt.strip()))
    if "opened" in txt or "push + open" in txt:
        ledger_ts.setdefault(("open", n), []).append((r["event_id"], r.get("ts_raw") or r.get("timestamp_utc"), txt.strip()))

# ---------------------------------------------------------------- checks side
checks = harness.load_checks()
by_pr = harness.checks_by_pr(checks)
harness.provenance(len(checks), len(by_pr), "load_checks() -> checks_by_pr() keyed (repo, pr_number)")

joined = [n for n in PRS if ("anvil", n) in by_pr]
harness.provenance(PRS, joined, "round-3.2 PRs joined to pr_checks on (repo='anvil', pr_number)")
p(f"joined {len(joined)}/{len(PRS)} round-3.2 PRs to pr_checks.jsonl")

# iteration map — ledger PHASE log, round 3.2 (origin/chore/test-report-web:
# test-kit/reports/web.md lines 2192-2476). DERIVED FROM LEDGER PROSE, not from
# an `iteration` field on the PR record (all round-3.2 PR events have
# iteration == null except web:0811).
ITER = {11: 1, 13: 2, 14: 3, 16: 4, 17: 5, 18: 6, 20: 7, 23: 8, 24: 9, 25: 10}
ITER_SRC = "ledger PHASE log web.md:2192-2476 (iteration N row -> the PR it opened/merged)"

recs = []
for n in joined:
    c = by_pr[("anvil", n)]
    reviews = [k for k in c["check_runs"] if k["name"] == "review" and k["conclusion"] != "skipped"]
    openpr = [k for k in c["check_runs"] if k["name"] == "open-pr"]
    rv = reviews[0] if len(reviews) == 1 else None
    rec = {
        "pr": n,
        "iteration": ITER.get(n),
        "open_ts": harness.to_utc(openpr[0]["started_at"]) if openpr else None,
        "open_source": "check:open-pr.started_at (pr_checks:anvil#%d)" % n if openpr else None,
        "merged_at": harness.to_utc(c["merged_at"]),
        "merge_source": "check:merged_at (pr_checks:anvil#%d)" % n if c["merged_at"] else None,
        "review_start": harness.to_utc(rv["started_at"]) if rv else None,
        "review_end": harness.to_utc(rv["completed_at"]) if rv else None,
        "review_concl": rv["conclusion"] if rv else None,
        "n_review_runs_nonskipped": len(reviews),
        "field_mm_start": c["merge_minus_review_start"],
        "field_mm_end": c["merge_minus_review_end"],
        "field_incomplete": c["review_incomplete_at_merge"],
    }
    if rec["merged_at"] and rec["review_end"]:
        rec["merge_minus_review_end_s"] = int((rec["merged_at"] - rec["review_end"]).total_seconds())
    else:
        rec["merge_minus_review_end_s"] = None
    if rec["merged_at"] and rec["review_start"]:
        rec["merge_minus_review_start_s"] = int((rec["merged_at"] - rec["review_start"]).total_seconds())
    else:
        rec["merge_minus_review_start_s"] = None
    if rec["merged_at"] and rec["open_ts"]:
        rec["open_to_merge_s"] = int((rec["merged_at"] - rec["open_ts"]).total_seconds())
    else:
        rec["open_to_merge_s"] = None
    recs.append(rec)

p("")
p("=== 1. FULL JOINED PER-PR TABLE — anvil web round 3.2 ===")
hdr = ("pr", "iter", "open_anchor", "open_src", "merged_at", "review_start",
       "review_end", "review_concl", "merge-rvw_end_s", "merge-rvw_start_s", "open->merge_s")
p("| " + " | ".join(hdr) + " |")
p("|" + "|".join("---" for _ in hdr) + "|")
for r in recs:
    p("| {pr} | {it} | {o} | {os_} | {m} | {rs} | {re_} | {rc} | {mre} | {mrs} | {o2m} |".format(
        pr=r["pr"], it=r["iteration"], o=fmt(r["open_ts"]), os_="check:open-pr.started_at",
        m=fmt(r["merged_at"]) or "NULL (unmerged)", rs=fmt(r["review_start"]),
        re_=fmt(r["review_end"]), rc=r["review_concl"], mre=r["merge_minus_review_end_s"],
        mrs=r["merge_minus_review_start_s"], o2m=r["open_to_merge_s"]))
p(f"iteration source: {ITER_SRC}")
p("merge source for every row above: pr_checks.jsonl `merged_at` (GitHub API).")
p("cross-check vs the file's own precomputed fields "
  "(merge_minus_review_start/end, review_incomplete_at_merge):")
for r in recs:
    ok_s = r["merge_minus_review_start_s"] == r["field_mm_start"]
    ok_e = r["merge_minus_review_end_s"] == r["field_mm_end"]
    ok_i = (r["field_incomplete"] if r["field_incomplete"] is not None else None) == (
        None if r["merge_minus_review_end_s"] is None else r["merge_minus_review_end_s"] < 0)
    p(f"  #{r['pr']}: recomputed==field start:{ok_s} end:{ok_e} incomplete_flag:{ok_i} "
      f"(field values {r['field_mm_start']}/{r['field_mm_end']}/{r['field_incomplete']})")

# ledger-prose merge times vs API merged_at
p("")
p("=== 1b. LEDGER-PROSE merge/open times vs API merged_at (both reported; API used) ===")
for n in PRS:
    for kind in ("open", "merge"):
        for eid, traw, txt in ledger_ts.get((kind, n), []):
            p(f"  #{n} {kind}: ledger ts_raw={traw!r} event_id={eid}")
for r in recs:
    p(f"  #{r['pr']}: API merged_at={fmt(r['merged_at'])}")

# ------------------------------------------------- 2. earliest premature merge
p("")
p("=== 2. EARLIEST MERGE PRECEDING ITS REQUIRED CHECK'S CONCLUSION ===")
prem = [r for r in recs if r["merge_minus_review_end_s"] is not None
        and r["merge_minus_review_end_s"] < 0]
harness.provenance(recs, prem, "round-3.2 PRs whose merged_at < non-skipped review completed_at")
p(f"premature-merge PRs: {[r['pr'] for r in prem]} (n={len(prem)} of {len(recs)} joined)")
for r in prem:
    p(f"  #{r['pr']} it{r['iteration']}: merged {fmt(r['merged_at'])}, review ended "
      f"{fmt(r['review_end'])} ({-r['merge_minus_review_end_s']} s later), "
      f"review conclusion={r['review_concl']}")
if prem:
    e = min(prem, key=lambda r: r["merged_at"])
    delta = (ORCH - e["merged_at"]).total_seconds()
    p(f"EARLIEST premature merge: PR #{e['pr']} at {fmt(e['merged_at'])} (iteration {e['iteration']})")
    p(f"  vs ORCHESTRATE 2026-08-20T10:24:29Z: {int(delta)} s = "
      f"{int(delta)//60}m{int(delta)%60:02d}s BEFORE the anchor "
      f"(sign: merge precedes ORCHESTRATE)" if delta > 0 else
      f"  vs ORCHESTRATE: {int(delta)} s (merge AFTER the anchor)")
non_prem = [r for r in recs if r["merge_minus_review_end_s"] is not None
            and r["merge_minus_review_end_s"] >= 0]
p(f"merges that concluded review BEFORE merging: {[r['pr'] for r in non_prem]} "
  f"(n={len(non_prem)})")
unmerged = [r for r in recs if r["merged_at"] is None]
p(f"joined round-3.2 PRs with merged_at NULL (excluded from every merge stat): "
  f"{[r['pr'] for r in unmerged]}")

# ------------------------------------------------------- 3. open->merge medians
p("")
p("=== 3. OPEN->MERGE MEDIANS ===")
merged = [r for r in recs if r["open_to_merge_s"] is not None]
harness.provenance(recs, merged, "round-3.2 PRs with both an open-pr anchor and merged_at")

# 3a — the five PRs immediately preceding 10:24:29Z
before = sorted([r for r in merged if r["merged_at"] < ORCH], key=lambda r: r["merged_at"])
harness.provenance(merged, before, "merged_at strictly before 2026-08-20T10:24:29Z")
five = before[-5:]
harness.provenance(before, five, "the five latest merges before the ORCHESTRATE anchor")
five_open = sorted(before, key=lambda r: r["open_ts"])[-5:]
p(f"all round-3.2 merges before 10:24:29Z, in merge order: "
  f"{[(r['pr'], fmt(r['merged_at']), r['open_to_merge_s']) for r in before]}")
p(f"five immediately preceding (by merge time): {[r['pr'] for r in five]} "
  f"latencies_s={[r['open_to_merge_s'] for r in five]}")
p(f"five immediately preceding (by OPEN time, sensitivity check): "
  f"{[r['pr'] for r in five_open]} latencies_s={[r['open_to_merge_s'] for r in five_open]}")
med_five = statistics.median([r["open_to_merge_s"] for r in five])
med_five_open = statistics.median([r["open_to_merge_s"] for r in five_open])
p(f"MEDIAN open->merge, five PRs preceding ORCHESTRATE = {med_five} s "
  f"(by-open-order variant: {med_five_open} s)")

# 3b — protected window: round-3.2 merges whose review completed BEFORE merge
prot = [r for r in merged if r["merge_minus_review_end_s"] is not None
        and r["merge_minus_review_end_s"] >= 0]
harness.provenance(merged, prot, "PROTECTED WINDOW = round-3.2 merges whose review "
                                 "completed_at <= merged_at")
p(f"protected window (round 3.2): {[r['pr'] for r in prot]} "
  f"latencies_s={[r['open_to_merge_s'] for r in prot]}")
med_prot = statistics.median([r["open_to_merge_s"] for r in prot])
p(f"MEDIAN open->merge, protected window (round 3.2, n={len(prot)}) = {med_prot} s")
p(f"ratio five-PR median / protected median = {med_five}/{med_prot} = "
  f"{med_five/med_prot:.4f} = {100*med_five/med_prot:.2f}%")
p(f"inverse (protected / five-PR) = {med_prot/med_five:.4f}x")

# 3c — second baseline: anvil web round-final PRs, from the shared latency table
p("")
p("--- 3c. SECOND BASELINE: anvil web round-final (#43-#57 subset) ---")
lat = json.loads(LAT_PATH.read_text())
p(f"shared table: query={lat['query']} serves={lat['serves']} "
  f"harness_version={lat['harness_version']} rows={len(lat['rows'])}")
lw = [r for r in lat["rows"] if r["repo"] == "anvil" and r["lane"] == "web"]
harness.provenance(lat["rows"], lw, "cluster-latency-intermediate.json: repo=anvil lane=web")
lwf = [r for r in lw if r["round"] == "3.6"]
harness.provenance(lw, lwf, "shared table round '3.6' (= harness canonicalisation of "
                            "round 'final'); this is the #43-#57 web subset")
p(f"round-final anvil web PRs in the shared table: {[r['pr_number'] for r in lwf]}")
p("  (per-PR open/merge/latency, verbatim from the shared table)")
for r in sorted(lwf, key=lambda r: r["pr_number"]):
    p(f"    #{r['pr_number']}: open={r['open_ts']} ({r['open_source']}) "
      f"merge={r['merge_ts']} ({r['merge_source']}/{r['merge_source_detail']}, "
      f"tier={r['merge_tier']}) latency_s={r['latency_s']} anchor_valid={r['anchor_valid']}")
lat_f = [r["latency_s"] for r in lwf]
med_final = statistics.median(lat_f)
p(f"MEDIAN open->merge, round-final anvil web (n={len(lat_f)}, shared table) = {med_final} s")
p(f"ratio five-PR median / round-final median = {med_five}/{med_final} = "
  f"{100*med_five/med_final:.2f}%; inverse = {med_final/med_five:.4f}x")

# the same round-final PRs, but restricted to those that were review-protected,
# recomputed from pr_checks so the "protected" predicate is applied identically
fin_prot = []
for r in lwf:
    n = r["pr_number"]
    c = by_pr.get(("anvil", n))
    if not c:
        continue
    rv = [k for k in c["check_runs"] if k["name"] == "review" and k["conclusion"] != "skipped"]
    op = [k for k in c["check_runs"] if k["name"] == "open-pr"]
    if len(rv) != 1 or not op or not c["merged_at"]:
        continue
    m = harness.to_utc(c["merged_at"]); e = harness.to_utc(rv[0]["completed_at"])
    o = harness.to_utc(op[0]["started_at"])
    fin_prot.append({"pr": n, "d": int((m - e).total_seconds()),
                     "o2m": int((m - o).total_seconds())})
harness.provenance(lwf, fin_prot, "round-final web PRs re-joined to pr_checks "
                                  "(1 non-skipped review + open-pr + merged_at)")
p(f"round-final web, pr_checks-derived: "
  f"{[(r['pr'], r['d'], r['o2m']) for r in sorted(fin_prot, key=lambda x: x['pr'])]} "
  f"(pr, merge-review_end s, open->merge s)")
fp = [r for r in fin_prot if r["d"] >= 0]
harness.provenance(fin_prot, fp, "round-final web PRs that were review-PROTECTED "
                                 "(review completed <= merge)")
p(f"round-final web protected subset: {[r['pr'] for r in fp]} (n={len(fp)})")
if fp:
    p(f"MEDIAN open->merge, round-final protected subset (pr_checks-derived) = "
      f"{statistics.median([r['o2m'] for r in fp])} s")
p(f"round-final web PREMATURE (merge before review end): "
  f"{[(r['pr'], r['d']) for r in fin_prot if r['d'] < 0]}")

# ------------------------------------------------------------ 4. avoided wait
p("")
p("=== 4. AVOIDED WAIT = (review completed_at - merged_at) where merge preceded completion ===")
NAMED = [23, 24, 25, 26, 27, 28, 30]
covered_named = [r for r in recs if r["pr"] in NAMED]
harness.provenance(NAMED, covered_named, "H023's named PRs #23-#28,#30 present in the "
                                         "joined table (#26,#27,#28,#30 absent from BOTH "
                                         "pr_checks.jsonl and events_unified.jsonl)")
p(f"H023 names {len(NAMED)} PRs {NAMED}; covered by data: "
  f"{[r['pr'] for r in covered_named]}; absent: "
  f"{[n for n in NAMED if n not in [r['pr'] for r in covered_named]]}")

named_prem = [r for r in covered_named if r["merge_minus_review_end_s"] is not None
              and r["merge_minus_review_end_s"] < 0]
harness.provenance(covered_named, named_prem, "of the covered named PRs, those whose "
                                              "merge preceded review completion")
s_named = sum(-r["merge_minus_review_end_s"] for r in named_prem)
p("[A] SUM over the covered named PRs — label: \"3 of 7 named PRs\"")
for r in named_prem:
    p(f"      #{r['pr']} (iteration {r['iteration']}): avoided wait "
      f"{-r['merge_minus_review_end_s']} s")
p(f"    SUM = {s_named} s = {s_named//60}m{s_named%60:02d}s   (n={len(named_prem)} of 7 named)")

s_all = sum(-r["merge_minus_review_end_s"] for r in prem)
p("[B] SUM over ALL covered round-3.2 merges that preceded review completion — "
  "label: \"all covered round-3.2 merges\"")
for r in prem:
    p(f"      #{r['pr']} (iteration {r['iteration']}): avoided wait "
      f"{-r['merge_minus_review_end_s']} s")
p(f"    SUM = {s_all} s = {s_all//60}m{s_all%60:02d}s   (n={len(prem)} of "
  f"{len(recs)} joined round-3.2 PRs)")

it_612 = [r for r in prem if r["iteration"] is not None and 6 <= r["iteration"] <= 12]
harness.provenance(prem, it_612, "premature merges whose ledger-derived iteration is in 6..12 "
                                 "(the plan's summation range)")
s_612 = sum(-r["merge_minus_review_end_s"] for r in it_612)
p("[C] SUM restricted to iterations 6-12 (the plan's stated range), covered PRs only")
p(f"    PRs in it6-12 that are covered at all: "
  f"{[(r['pr'], r['iteration']) for r in recs if r['iteration'] and 6 <= r['iteration'] <= 12]}")
p(f"    of those, premature: {[(r['pr'], r['iteration'], -r['merge_minus_review_end_s']) for r in it_612]}")
p(f"    SUM = {s_612} s = {s_612//60}m{s_612%60:02d}s   (iterations 11 and 12 have NO "
  f"covered PR — their PRs are in the #26-#34 gap)")

# git-sourced PR #30
p("")
p("--- PR #30: git-sourced merge time (no check data) ---")
p("source: postmortem/analysis/preflight-q19.md §2-3 — merge commit "
  "9ae8471bf3af687e78058d01d8f51dacb8937e13, recovered from the git object store")
pr30_merge = harness.to_utc("2026-08-20T10:46:44Z")
p(f"  merge (git author/committer date, GIT-SOURCED): {fmt(pr30_merge)}")
p("  review completion 10:49:15Z conclusion=failure — LEDGER-PROSE ONLY "
  "(preflight-q19.md §2 F33 table); NOT in pr_checks.jsonl, NOT in events_unified.jsonl")
p("  NOT included in sums [A], [B] or [C]: its review timestamps are not collected data.")
p("  For reference only, ledger-prose avoided wait would be "
  f"{int((harness.to_utc('2026-08-20T10:49:15Z') - pr30_merge).total_seconds())} s.")

# -------------------------------------------------------------- 5. the margin
p("")
p("=== 5. MARGIN: ORCHESTRATE -> RUN END, and the sums against it ===")
p(f"ORCHESTRATE anchor: 2026-08-20T10:24:29Z (events_unified web:0816, "
  f"phase=ORCHESTRATE, tier=reconstructed, "
  f"{last_ev.get('source_path')}:{[r.get('source_line') for r in r32 if r['event_id']=='web:0816'][0]})")
p(f"RUN-END per events_unified.jsonl: the LAST timestamped anvil web round-3.2 record IS "
  f"{last_ev['event_id']} @ {fmt(harness.ts(last_ev))} — i.e. the ORCHESTRATE event itself.")
margin_events = (harness.ts(last_ev) - ORCH).total_seconds()
p(f"  => margin measured from events_unified = {int(margin_events)} s "
  f"({int(margin_events)/60:.2f} min). The events file records NO anvil web round-3.2 "
  f"event after the ORCHESTRATE.")
margin_plan = (PLAN_RUN_END - ORCH).total_seconds()
p(f"MARGIN against the plan's \"~10:49Z\": {int(margin_plan)} s = "
  f"{int(margin_plan)//60}m{int(margin_plan)%60:02d}s ({margin_plan/60:.2f} min); "
  f"the plan calls this \"~25 minutes\".")
p(f"  (a third anchor, for reference: PR #30's git merge 10:46:44Z -> margin "
  f"{int((pr30_merge - ORCH).total_seconds())} s = {(pr30_merge-ORCH).total_seconds()/60:.2f} min; "
  f"ledger 10:49:15Z review end -> "
  f"{int((harness.to_utc('2026-08-20T10:49:15Z') - ORCH).total_seconds())} s)")
p("")
for label, s in (("[A] 3 of 7 named PRs", s_named),
                 ("[B] all covered round-3.2 merges", s_all),
                 ("[C] iterations 6-12, covered PRs", s_612)):
    p(f"  {label}: sum={s} s ({s/60:.2f} min) | vs events margin {int(margin_events)} s: "
      f"difference {s - int(margin_events):+d} s | vs plan's ~25 min margin "
      f"({int(margin_plan)} s): difference {s - int(margin_plan):+d} s, "
      f"ratio {s/margin_plan:.4f} ({100*s/margin_plan:.2f}%)")

# ------------------------------------------------------------------ provenance
p("")
p("=== PROVENANCE ===")
p(harness.dump_provenance())

Path(__file__).with_name("q04-raw-output.txt").write_text("\n".join(out) + "\n")
