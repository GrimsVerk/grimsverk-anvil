# Q04 — Check-run join on anvil web round 3.2: merge times against review start/conclusion

**Query id:** Q04
**Hypotheses served:** H005, H023
**Harness:** `postmortem/analysis/harness.py` `HARNESS_VERSION = 1.0.1-frozen-20260826`
**Script:** `postmortem/analysis/queries/q04.py` (run from `postmortem/analysis/`)
**Raw output file:** `postmortem/analysis/queries/q04-raw-output.txt`

Numbers and provenance only. No verdict is issued here.

---

## 1. Query code (reproducible as-is)

```python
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
```

---

## 2. Raw output, verbatim

```text
harness 1.0.1-frozen-20260826; events_unified rows = 1650
anvil web round 3.2: 53 events, 11 distinct PRs = [7, 11, 13, 14, 16, 17, 18, 20, 23, 24, 25]
anvil web 3.2 event time span: 2026-08-20T08:05:36Z .. 2026-08-20T10:24:29Z
LAST TIMESTAMPED anvil web 3.2 record: event_id=web:0816 ts=2026-08-20T10:24:29Z phase=ORCHESTRATE class=other/phase_entered tier=reconstructed src=test-kit/reports/web.md:2476
  raw: '| 2026-08-20T10:24:29Z | **ORCHESTRATE** | `SLUG=anvil-convert-batch` — **the design layer is complete enough to build.** Ten phases of oracle/steward/plan work reached code. |'
  (records after it in file order carry timestamp_utc = null: ['web:0817', 'web:0818', 'web:0819', 'web:0820', 'web:0821', 'web:0822', 'web:0823', 'web:0824', 'web:0825', 'web:0826', 'web:0827', 'web:0828', 'web:0829', 'web:0830'])
  distinct evidence_tier over the 53: ['reconstructed']
next anvil web event after 10:24:29Z: web:1011 2026-08-20T10:28:40Z round=None phase=None
joined 11/11 round-3.2 PRs to pr_checks.jsonl

=== 1. FULL JOINED PER-PR TABLE — anvil web round 3.2 ===
| pr | iter | open_anchor | open_src | merged_at | review_start | review_end | review_concl | merge-rvw_end_s | merge-rvw_start_s | open->merge_s |
|---|---|---|---|---|---|---|---|---|---|---|
| 7 | None | 2026-08-20T02:36:28Z | check:open-pr.started_at | NULL (unmerged) | 2026-08-20T02:36:39Z | 2026-08-20T02:38:39Z | success | None | None | None |
| 11 | 1 | 2026-08-20T08:17:06Z | check:open-pr.started_at | 2026-08-20T08:19:05Z | 2026-08-20T08:17:18Z | 2026-08-20T08:19:02Z | success | 3 | 107 | 119 |
| 13 | 2 | 2026-08-20T08:25:30Z | check:open-pr.started_at | 2026-08-20T08:27:02Z | 2026-08-20T08:25:41Z | 2026-08-20T08:26:59Z | success | 3 | 81 | 92 |
| 14 | 3 | 2026-08-20T08:32:50Z | check:open-pr.started_at | 2026-08-20T08:34:26Z | 2026-08-20T08:33:02Z | 2026-08-20T08:34:23Z | success | 3 | 84 | 96 |
| 16 | 4 | 2026-08-20T08:46:51Z | check:open-pr.started_at | 2026-08-20T08:50:06Z | 2026-08-20T08:47:02Z | 2026-08-20T08:50:03Z | success | 3 | 184 | 195 |
| 17 | 5 | 2026-08-20T08:57:36Z | check:open-pr.started_at | 2026-08-20T08:59:17Z | 2026-08-20T08:57:47Z | 2026-08-20T08:59:14Z | success | 3 | 90 | 101 |
| 18 | 6 | 2026-08-20T09:06:18Z | check:open-pr.started_at | 2026-08-20T09:08:20Z | 2026-08-20T09:06:32Z | 2026-08-20T09:08:18Z | success | 2 | 108 | 122 |
| 20 | 7 | 2026-08-20T09:21:27Z | check:open-pr.started_at | 2026-08-20T09:24:00Z | 2026-08-20T09:21:39Z | 2026-08-20T09:23:57Z | success | 3 | 141 | 153 |
| 23 | 8 | 2026-08-20T09:35:00Z | check:open-pr.started_at | 2026-08-20T09:35:21Z | 2026-08-20T09:35:12Z | 2026-08-20T09:36:19Z | success | -58 | 9 | 21 |
| 24 | 9 | 2026-08-20T09:43:57Z | check:open-pr.started_at | 2026-08-20T09:44:14Z | 2026-08-20T09:44:09Z | 2026-08-20T09:45:30Z | success | -76 | 5 | 17 |
| 25 | 10 | 2026-08-20T09:53:10Z | check:open-pr.started_at | 2026-08-20T09:53:28Z | 2026-08-20T09:53:25Z | 2026-08-20T09:54:48Z | success | -80 | 3 | 18 |
iteration source: ledger PHASE log web.md:2192-2476 (iteration N row -> the PR it opened/merged)
merge source for every row above: pr_checks.jsonl `merged_at` (GitHub API).
cross-check vs the file's own precomputed fields (merge_minus_review_start/end, review_incomplete_at_merge):
  #7: recomputed==field start:True end:True incomplete_flag:True (field values None/None/None)
  #11: recomputed==field start:True end:True incomplete_flag:True (field values 107/3/False)
  #13: recomputed==field start:True end:True incomplete_flag:True (field values 81/3/False)
  #14: recomputed==field start:True end:True incomplete_flag:True (field values 84/3/False)
  #16: recomputed==field start:True end:True incomplete_flag:True (field values 184/3/False)
  #17: recomputed==field start:True end:True incomplete_flag:True (field values 90/3/False)
  #18: recomputed==field start:True end:True incomplete_flag:True (field values 108/2/False)
  #20: recomputed==field start:True end:True incomplete_flag:True (field values 141/3/False)
  #23: recomputed==field start:True end:True incomplete_flag:True (field values 9/-58/True)
  #24: recomputed==field start:True end:True incomplete_flag:True (field values 5/-76/True)
  #25: recomputed==field start:True end:True incomplete_flag:True (field values 3/-80/True)

=== 1b. LEDGER-PROSE merge/open times vs API merged_at (both reported; API used) ===
  #11 open: ledger ts_raw='2026-08-20T08:16:59Z' event_id=web:0784
  #11 merge: ledger ts_raw='2026-08-20T08:19:05Z' event_id=web:0786
  #13 open: ledger ts_raw='2026-08-20T08:25:24Z' event_id=web:0789
  #13 merge: ledger ts_raw='2026-08-20T08:27:02Z' event_id=web:0790
  #14 open: ledger ts_raw='2026-08-20T08:32:44Z' event_id=web:0792
  #14 merge: ledger ts_raw='2026-08-20T08:35:5xZ' event_id=web:0822
  #16 open: ledger ts_raw='2026-08-20T08:46:44Z' event_id=web:0795
  #16 merge: ledger ts_raw='2026-08-20T08:51:2xZ' event_id=web:0823
  #17 open: ledger ts_raw='2026-08-20T08:57:31Z' event_id=web:0798
  #17 merge: ledger ts_raw='2026-08-20T09:00Z' event_id=web:0799
  #18 open: ledger ts_raw='2026-08-20T09:06:12Z' event_id=web:0801
  #18 merge: ledger ts_raw='2026-08-20T09:09Z' event_id=web:0802
  #20 open: ledger ts_raw='2026-08-20T09:21:19Z' event_id=web:0804
  #20 merge: ledger ts_raw='2026-08-20T09:25Z' event_id=web:0805
  #23 merge: ledger ts_raw='2026-08-20T09:34:5xZ' event_id=web:0827
  #24 open: ledger ts_raw='2026-08-20T09:43:51Z' event_id=web:0808
  #24 merge: ledger ts_raw='2026-08-20T09:47Z' event_id=web:0809
  #25 merge: ledger ts_raw='2026-08-20T09:47:55Z' event_id=web:0811
  #7: API merged_at=None
  #11: API merged_at=2026-08-20T08:19:05Z
  #13: API merged_at=2026-08-20T08:27:02Z
  #14: API merged_at=2026-08-20T08:34:26Z
  #16: API merged_at=2026-08-20T08:50:06Z
  #17: API merged_at=2026-08-20T08:59:17Z
  #18: API merged_at=2026-08-20T09:08:20Z
  #20: API merged_at=2026-08-20T09:24:00Z
  #23: API merged_at=2026-08-20T09:35:21Z
  #24: API merged_at=2026-08-20T09:44:14Z
  #25: API merged_at=2026-08-20T09:53:28Z

=== 2. EARLIEST MERGE PRECEDING ITS REQUIRED CHECK'S CONCLUSION ===
premature-merge PRs: [23, 24, 25] (n=3 of 11 joined)
  #23 it8: merged 2026-08-20T09:35:21Z, review ended 2026-08-20T09:36:19Z (58 s later), review conclusion=success
  #24 it9: merged 2026-08-20T09:44:14Z, review ended 2026-08-20T09:45:30Z (76 s later), review conclusion=success
  #25 it10: merged 2026-08-20T09:53:28Z, review ended 2026-08-20T09:54:48Z (80 s later), review conclusion=success
EARLIEST premature merge: PR #23 at 2026-08-20T09:35:21Z (iteration 8)
  vs ORCHESTRATE 2026-08-20T10:24:29Z: 2948 s = 49m08s BEFORE the anchor (sign: merge precedes ORCHESTRATE)
merges that concluded review BEFORE merging: [11, 13, 14, 16, 17, 18, 20] (n=7)
joined round-3.2 PRs with merged_at NULL (excluded from every merge stat): [7]

=== 3. OPEN->MERGE MEDIANS ===
all round-3.2 merges before 10:24:29Z, in merge order: [(11, '2026-08-20T08:19:05Z', 119), (13, '2026-08-20T08:27:02Z', 92), (14, '2026-08-20T08:34:26Z', 96), (16, '2026-08-20T08:50:06Z', 195), (17, '2026-08-20T08:59:17Z', 101), (18, '2026-08-20T09:08:20Z', 122), (20, '2026-08-20T09:24:00Z', 153), (23, '2026-08-20T09:35:21Z', 21), (24, '2026-08-20T09:44:14Z', 17), (25, '2026-08-20T09:53:28Z', 18)]
five immediately preceding (by merge time): [18, 20, 23, 24, 25] latencies_s=[122, 153, 21, 17, 18]
five immediately preceding (by OPEN time, sensitivity check): [18, 20, 23, 24, 25] latencies_s=[122, 153, 21, 17, 18]
MEDIAN open->merge, five PRs preceding ORCHESTRATE = 21 s (by-open-order variant: 21 s)
protected window (round 3.2): [11, 13, 14, 16, 17, 18, 20] latencies_s=[119, 92, 96, 195, 101, 122, 153]
MEDIAN open->merge, protected window (round 3.2, n=7) = 119 s
ratio five-PR median / protected median = 21/119 = 0.1765 = 17.65%
inverse (protected / five-PR) = 5.6667x

--- 3c. SECOND BASELINE: anvil web round-final (#43-#57 subset) ---
shared table: query=Q15 serves=['H016'] harness_version=1.0.1-frozen-20260826 rows=61
round-final anvil web PRs in the shared table: [43, 46, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57]
  (per-PR open/merge/latency, verbatim from the shared table)
    #43: open=2026-08-20T13:14:20Z (check:open-pr.started_at) merge=2026-08-20T13:16:17Z (event:commit_metadata/web:0891, tier=derived) latency_s=117 anchor_valid=True
    #46: open=2026-08-20T13:28:15Z (check:open-pr.started_at) merge=2026-08-20T13:30:33Z (event:commit_metadata/web:0896, tier=derived) latency_s=138 anchor_valid=True
    #48: open=2026-08-20T13:36:51Z (check:open-pr.started_at) merge=2026-08-20T13:38:48Z (event:commit_metadata/web:0901, tier=derived) latency_s=117 anchor_valid=True
    #49: open=2026-08-20T13:45:29Z (check:open-pr.started_at) merge=2026-08-20T13:46:59Z (event:commit_metadata/web:0906, tier=derived) latency_s=90 anchor_valid=True
    #50: open=2026-08-20T15:34:25Z (check:open-pr.started_at) merge=2026-08-20T15:36:16Z (event:commit_metadata/web:0914, tier=derived) latency_s=111 anchor_valid=True
    #51: open=2026-08-20T15:49:40Z (check:open-pr.started_at) merge=2026-08-20T15:53:00Z (event:commit_metadata/web:0919, tier=derived) latency_s=200 anchor_valid=True
    #52: open=2026-08-20T16:02:14Z (check:open-pr.started_at) merge=2026-08-20T16:03:59Z (event:commit_metadata/web:0924, tier=derived) latency_s=105 anchor_valid=True
    #53: open=2026-08-20T16:16:50Z (check:open-pr.started_at) merge=2026-08-20T16:18:26Z (event:commit_metadata/web:0929, tier=derived) latency_s=96 anchor_valid=True
    #54: open=2026-08-20T16:30:25Z (check:open-pr.started_at) merge=2026-08-20T16:32:19Z (event:commit_metadata/web:0934, tier=derived) latency_s=114 anchor_valid=True
    #55: open=2026-08-20T16:39:30Z (check:open-pr.started_at) merge=2026-08-20T16:41:35Z (event:commit_metadata/web:0939, tier=derived) latency_s=125 anchor_valid=True
    #56: open=2026-08-20T16:53:55Z (check:open-pr.started_at) merge=2026-08-20T16:55:56Z (event:commit_metadata/web:0944, tier=derived) latency_s=121 anchor_valid=True
    #57: open=2026-08-20T16:58:46Z (check:open-pr.started_at) merge=2026-08-20T17:00:21Z (event:commit_metadata/web:0946, tier=derived) latency_s=95 anchor_valid=True
MEDIAN open->merge, round-final anvil web (n=12, shared table) = 115.5 s
ratio five-PR median / round-final median = 21/115.5 = 18.18%; inverse = 5.5000x
round-final web, pr_checks-derived: [(43, 2, 117), (46, 3, 139), (48, 2, 117), (49, 3, 91), (50, 3, 112), (51, 3, 201), (52, 3, 106), (53, 4, 97), (54, 3, 115), (55, 3, 126), (56, 3, 122), (57, 4, 96)] (pr, merge-review_end s, open->merge s)
round-final web protected subset: [43, 46, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57] (n=12)
MEDIAN open->merge, round-final protected subset (pr_checks-derived) = 116.0 s
round-final web PREMATURE (merge before review end): []

=== 4. AVOIDED WAIT = (review completed_at - merged_at) where merge preceded completion ===
H023 names 7 PRs [23, 24, 25, 26, 27, 28, 30]; covered by data: [23, 24, 25]; absent: [26, 27, 28, 30]
[A] SUM over the covered named PRs — label: "3 of 7 named PRs"
      #23 (iteration 8): avoided wait 58 s
      #24 (iteration 9): avoided wait 76 s
      #25 (iteration 10): avoided wait 80 s
    SUM = 214 s = 3m34s   (n=3 of 7 named)
[B] SUM over ALL covered round-3.2 merges that preceded review completion — label: "all covered round-3.2 merges"
      #23 (iteration 8): avoided wait 58 s
      #24 (iteration 9): avoided wait 76 s
      #25 (iteration 10): avoided wait 80 s
    SUM = 214 s = 3m34s   (n=3 of 11 joined round-3.2 PRs)
[C] SUM restricted to iterations 6-12 (the plan's stated range), covered PRs only
    PRs in it6-12 that are covered at all: [(18, 6), (20, 7), (23, 8), (24, 9), (25, 10)]
    of those, premature: [(23, 8, 58), (24, 9, 76), (25, 10, 80)]
    SUM = 214 s = 3m34s   (iterations 11 and 12 have NO covered PR — their PRs are in the #26-#34 gap)

--- PR #30: git-sourced merge time (no check data) ---
source: postmortem/analysis/preflight-q19.md §2-3 — merge commit 9ae8471bf3af687e78058d01d8f51dacb8937e13, recovered from the git object store
  merge (git author/committer date, GIT-SOURCED): 2026-08-20T10:46:44Z
  review completion 10:49:15Z conclusion=failure — LEDGER-PROSE ONLY (preflight-q19.md §2 F33 table); NOT in pr_checks.jsonl, NOT in events_unified.jsonl
  NOT included in sums [A], [B] or [C]: its review timestamps are not collected data.
  For reference only, ledger-prose avoided wait would be 151 s.

=== 5. MARGIN: ORCHESTRATE -> RUN END, and the sums against it ===
ORCHESTRATE anchor: 2026-08-20T10:24:29Z (events_unified web:0816, phase=ORCHESTRATE, tier=reconstructed, test-kit/reports/web.md:2476)
RUN-END per events_unified.jsonl: the LAST timestamped anvil web round-3.2 record IS web:0816 @ 2026-08-20T10:24:29Z — i.e. the ORCHESTRATE event itself.
  => margin measured from events_unified = 0 s (0.00 min). The events file records NO anvil web round-3.2 event after the ORCHESTRATE.
MARGIN against the plan's "~10:49Z": 1471 s = 24m31s (24.52 min); the plan calls this "~25 minutes".
  (a third anchor, for reference: PR #30's git merge 10:46:44Z -> margin 1335 s = 22.25 min; ledger 10:49:15Z review end -> 1486 s)

  [A] 3 of 7 named PRs: sum=214 s (3.57 min) | vs events margin 0 s: difference +214 s | vs plan's ~25 min margin (1471 s): difference -1257 s, ratio 0.1455 (14.55%)
  [B] all covered round-3.2 merges: sum=214 s (3.57 min) | vs events margin 0 s: difference +214 s | vs plan's ~25 min margin (1471 s): difference -1257 s, ratio 0.1455 (14.55%)
  [C] iterations 6-12, covered PRs: sum=214 s (3.57 min) | vs events margin 0 s: difference +214 s | vs plan's ~25 min margin (1471 s): difference -1257 s, ratio 0.1455 (14.55%)

=== PROVENANCE ===
provenance: in=1650 out=1034 dropped=616 (repo == anvil)
provenance: in=1034 out=401 dropped=633 (lane == web (anvil))
provenance: in=401 out=53 dropped=348 (round == 3.2 (anvil web))
provenance: in=53 out=19 dropped=34 (anvil web 3.2 records carrying a pr_number)
provenance: in=53 out=39 dropped=14 (anvil web 3.2 records with non-null timestamp_utc)
provenance: in=401 out=113 dropped=288 (anvil web records timestamped after 10:24:29Z (context))
provenance: in=91 out=91 dropped=0 (load_checks() -> checks_by_pr() keyed (repo, pr_number))
provenance: in=11 out=11 dropped=0 (round-3.2 PRs joined to pr_checks on (repo='anvil', pr_number))
provenance: in=11 out=3 dropped=8 (round-3.2 PRs whose merged_at < non-skipped review completed_at)
provenance: in=11 out=10 dropped=1 (round-3.2 PRs with both an open-pr anchor and merged_at)
provenance: in=10 out=10 dropped=0 (merged_at strictly before 2026-08-20T10:24:29Z)
provenance: in=10 out=5 dropped=5 (the five latest merges before the ORCHESTRATE anchor)
provenance: in=10 out=7 dropped=3 (PROTECTED WINDOW = round-3.2 merges whose review completed_at <= merged_at)
provenance: in=61 out=12 dropped=49 (cluster-latency-intermediate.json: repo=anvil lane=web)
provenance: in=12 out=12 dropped=0 (shared table round '3.6' (= harness canonicalisation of round 'final'); this is the #43-#57 web subset)
provenance: in=12 out=12 dropped=0 (round-final web PRs re-joined to pr_checks (1 non-skipped review + open-pr + merged_at))
provenance: in=12 out=12 dropped=0 (round-final web PRs that were review-PROTECTED (review completed <= merge))
provenance: in=7 out=3 dropped=4 (H023's named PRs #23-#28,#30 present in the joined table (#26,#27,#28,#30 absent from BOTH pr_checks.jsonl and events_unified.jsonl))
provenance: in=3 out=3 dropped=0 (of the covered named PRs, those whose merge preceded review completion)
provenance: in=3 out=3 dropped=0 (premature merges whose ledger-derived iteration is in 6..12 (the plan's summation range))
```

---

## 3. Provenance lines (`harness.dump_provenance()`)

```text
provenance: in=1650 out=1034 dropped=616 (repo == anvil)
provenance: in=1034 out=401 dropped=633 (lane == web (anvil))
provenance: in=401 out=53 dropped=348 (round == 3.2 (anvil web))
provenance: in=53 out=19 dropped=34 (anvil web 3.2 records carrying a pr_number)
provenance: in=53 out=39 dropped=14 (anvil web 3.2 records with non-null timestamp_utc)
provenance: in=401 out=113 dropped=288 (anvil web records timestamped after 10:24:29Z (context))
provenance: in=91 out=91 dropped=0 (load_checks() -> checks_by_pr() keyed (repo, pr_number))
provenance: in=11 out=11 dropped=0 (round-3.2 PRs joined to pr_checks on (repo='anvil', pr_number))
provenance: in=11 out=3 dropped=8 (round-3.2 PRs whose merged_at < non-skipped review completed_at)
provenance: in=11 out=10 dropped=1 (round-3.2 PRs with both an open-pr anchor and merged_at)
provenance: in=10 out=10 dropped=0 (merged_at strictly before 2026-08-20T10:24:29Z)
provenance: in=10 out=5 dropped=5 (the five latest merges before the ORCHESTRATE anchor)
provenance: in=10 out=7 dropped=3 (PROTECTED WINDOW = round-3.2 merges whose review completed_at <= merged_at)
provenance: in=61 out=12 dropped=49 (cluster-latency-intermediate.json: repo=anvil lane=web)
provenance: in=12 out=12 dropped=0 (shared table round '3.6' (= harness canonicalisation of round 'final'); this is the #43-#57 web subset)
provenance: in=12 out=12 dropped=0 (round-final web PRs re-joined to pr_checks (1 non-skipped review + open-pr + merged_at))
provenance: in=12 out=12 dropped=0 (round-final web PRs that were review-PROTECTED (review completed <= merge))
provenance: in=7 out=3 dropped=4 (H023's named PRs #23-#28,#30 present in the joined table (#26,#27,#28,#30 absent from BOTH pr_checks.jsonl and events_unified.jsonl))
provenance: in=3 out=3 dropped=0 (of the covered named PRs, those whose merge preceded review completion)
provenance: in=3 out=3 dropped=0 (premature merges whose ledger-derived iteration is in 6..12 (the plan's summation range))
```

---

## 4. Data-limit notes — what dropped out, and surviving n

### Scope filters and surviving n

| step | in | out | dropped |
| --- | --- | --- | --- |
| `events_unified.jsonl` (harness.load) | 1650 | 1650 | 0 |
| `repo == anvil` | 1650 | 1034 | 616 |
| `lane == web` | 1034 | 401 | 633 |
| `round == 3.2` | 401 | **53** | 348 |
| of those 53, carrying a `pr_number` | 53 | 19 | 34 |
| of those 53, with a non-null `timestamp_utc` | 53 | **39** | 14 |
| round-3.2 PR numbers joined to `pr_checks.jsonl` on `(repo, pr_number)` | 11 | **11** | 0 |
| joined PRs usable for merge statistics (`merged_at` non-null) | 11 | **10** | 1 (#7) |
| joined PRs with BOTH an `open-pr` anchor and `merged_at` | 11 | **10** | 1 (#7) |

- **Tier.** All 53 anvil web round-3.2 event records are `evidence_tier =
  reconstructed` — a single tier, so no tier filter was applied. Round 3.2
  survives only on the ledger branch `origin/chore/test-report-web`
  (`test-kit/reports/web.md`), exactly as the plan's data-limit line warned.
  **Every check-run timestamp used below is NOT from that tier** — it comes
  from `postmortem/api/pr_checks.jsonl` (GitHub API), which is why the join was
  possible at all.
- **Null timestamps.** 14 of the 53 round-3.2 web records carry
  `timestamp_utc = null` (`web:0817`–`web:0830`); their ledger time cells are
  redacted to the shape `2026-08-20T08:35:5xZ`. Four of those 14 are the only
  *events-side* merge rows for PRs #14, #16, #23 (and the #7 close row). None of
  them were used for arithmetic: **all merge times in the joined table come from
  `pr_checks.jsonl` `merged_at`.**
- **PR #7** joins to `pr_checks` but has `merged_at = null` (it was *closed* as
  superseded at the round-3.2 restart, ledger row `web:0818`). Its single
  non-skipped `review` run is at 02:36:39Z→02:38:39Z, i.e. from the round-3.1
  life of the branch, ~5.5 h before round 3.2 opened. It is carried in the
  per-PR table for completeness and **excluded from every median, every
  premature-merge test and every sum**. Surviving n for all merge statistics is
  therefore **10**, not 11.
- **`iteration` is null on every round-3.2 PR-bearing event** (only
  `phase_entered` records carry it). The `iteration` column in the table is
  **derived from ledger prose**, not read off the PR record: the round-3.2 PHASE
  log (`origin/chore/test-report-web:test-kit/reports/web.md`, lines 2192–2476)
  numbers each phase and names the PR it opened/merged. Mapping used:
  1→#11, 2→#13, 3→#14, 4→#16, 5→#17, 6→#18, 7→#20, 8→#23, 9→#24, 10→#25.
  **Iterations 11, 12 and 13 have PRs the ledger describes but never numbers**
  ("Merge 11", "Merge 12", "Merge 13") — those PR numbers fall in the
  #26–#34 gap and are absent from both data files, so iterations 11 and 12
  contribute **nothing** to the 6–12 sum.
- **H023's named PR set.** 3 of 7 covered (#23, #24, #25); **#26, #27, #28 and
  #30 are in NEITHER `pr_checks.jsonl` NOR `events_unified.jsonl`** (the anvil
  `pr_number` set jumps #25 → #35 in both). Per the brief, sums [A] and [B] are
  reported separately and neither substitutes for the other; they happen to be
  numerically equal (214 s) because the only covered round-3.2 premature merges
  are exactly #23/#24/#25.
- **PR #30 is git-sourced only.** Merge commit
  `9ae8471bf3af687e78058d01d8f51dacb8937e13`, author/committer date
  **2026-08-20T10:46:44Z**, recovered from the git object store
  (`postmortem/analysis/preflight-q19.md` §2–3). Its review start/completion
  (10:46:37Z / 10:49:15Z, conclusion `failure`) exist **only as ledger prose**
  in the F33 table. #30 is therefore **excluded from sums [A]/[B]/[C]** and its
  151 s figure is reported for reference with the source labelled.
- **Ledger-prose vs API merge times diverge.** §1b of the raw output lists both.
  The ledger's minute-precision rows round up (#17 `09:00Z` vs API 08:59:17Z;
  #18 `09:09Z` vs 09:08:20Z; #20 `09:25Z` vs 09:24:00Z), and three diverge by
  more than rounding: #14 ledger `08:35:5xZ` vs API 08:34:26Z; #16 ledger
  `08:51:2xZ` vs API 08:50:06Z; #24 ledger `09:47Z` vs API 09:44:14Z; #25's
  merge is narrated inside the 09:47:55Z ORACLE row while the API records
  09:53:28Z. **The API `merged_at` was used throughout.** Using the ledger
  times instead would not change which PRs are premature (the ledger has no
  review-completion times at all for #23/#24/#25).
- **Cross-check.** For all 11 joined PRs, the recomputed
  `merge − review_start` / `merge − review_end` / `review_incomplete_at_merge`
  values match the precomputed fields already in `pr_checks.jsonl` exactly.
- **Second baseline (round-final).** Taken from the shared table
  `postmortem/analysis/queries/cluster-latency-intermediate.json` (Q15, same
  harness version) rather than re-derived: 12 anvil web PRs at round `3.6`
  (the harness canonicalisation of round `final`) — #43, #46, #48, #49, #50–#57.
  Note its merge anchors are `event:commit_metadata` (derived tier), not
  `merged_at`; the pr_checks-derived recomputation is shown alongside and
  differs by 0–1 s per PR. **#44, #45, #47 are anvil *local* lane and are
  excluded.** All 12 round-final web PRs were review-protected (0 premature).
- **Run-end anchor.** `events_unified.jsonl` records **no anvil web round-3.2
  event after the ORCHESTRATE**: the last timestamped round-3.2 web record *is*
  `web:0816` @ 2026-08-20T10:24:29Z, `phase=ORCHESTRATE`, tier `reconstructed`,
  source `test-kit/reports/web.md:2476`. Margin measured from the events file is
  therefore **0 s**. The next timestamped anvil web record of any round is
  `web:1011` @ 10:28:40Z — a `ledger_commit` on `origin/chore/test-report-web`
  with `round = null` ("test-kit: web lane ledger — ORCHESTRATE reached, F31
  SLUG parsing defect"), i.e. a ledger-branch write, not a run event; it is not
  attributable to round 3.2 by the harness's own round rule. Margins against the
  other candidate anchors are all reported: plan's ~10:49Z → **1471 s**;
  PR #30 git merge 10:46:44Z → 1335 s; ledger review-end 10:49:15Z → 1486 s.
- **Harness gaps encountered:** none requiring a patch. `harness.load_checks()`
  / `checks_by_pr()` supplied the join; the per-check-run selection (non-skipped
  `review`, `open-pr`) and all arithmetic were done downstream in `q04.py`, as
  the contract directs.

---

## 5. Headline numbers (verbatim from §2)

| quantity | value |
| --- | --- |
| round-3.2 anvil web PRs joined to check data | 11 of 11 (10 with a merge) |
| PRs whose merge preceded the required `review` conclusion | **#23, #24, #25** (3 of 10 merged) |
| earliest such merge | **PR #23 @ 2026-08-20T09:35:21Z**, iteration 8 |
| its position vs ORCHESTRATE 10:24:29Z | **2948 s (49m08s) before** the anchor |
| median open→merge, five PRs preceding 10:24:29Z (#18,#20,#23,#24,#25) | **21 s** |
| median open→merge, protected window (round 3.2, n=7) | **119 s** |
| ratio | **17.65 %** (inverse 5.67×) |
| median open→merge, round-final anvil web baseline (n=12, shared table) | **115.5 s** (pr_checks-derived protected subset: 116.0 s, n=12) |
| ratio vs round-final baseline | **18.18 %** (inverse 5.50×) |
| [A] summed avoided wait, "3 of 7 named PRs" (#23+#24+#25) | **214 s = 3m34s** |
| [B] summed avoided wait, "all covered round-3.2 merges" | **214 s = 3m34s** (n=3) |
| [C] summed avoided wait, iterations 6–12, covered PRs | **214 s = 3m34s** (it 11–12 uncovered) |
| margin from events_unified run-end anchor | **0 s** (last round-3.2 web record IS the ORCHESTRATE) |
| margin against the plan's "~10:49Z" | **1471 s = 24m31s** |
| sum vs plan margin | 214 s of 1471 s = **14.55 %**, difference **−1257 s** |
