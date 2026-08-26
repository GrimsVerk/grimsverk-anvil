# Q05 — Plan-artifact yield of mobo-local STEWARD dispatches, and the PLAN phase count

**Query id:** Q05
**Serves hypothesis:** H002 (AGENT-ROUND2 H2)
**Harness:** `postmortem/analysis/harness.py`, `HARNESS_VERSION = 1.0.1-frozen-20260826`
**Run date:** 2026-08-26

Numbers and provenance only. No verdict is offered here; ruling against the
plan's CONFIRMS IF / FALSIFIES IF conditions belongs to the ruling agent.

---

## 1. Headline numbers

| quantity | value |
|---|---|
| STEWARD dispatch events, mobo/local (primary selection P_A) | **11** |
| STRICT ratio — dispatch's own `file_class == 'plan'` / dispatches | **0/11 = 0.0000** |
| LINKED ratio — `file_class == 'plan'` on sequence-attributed follow-on records / dispatches | **0/11 = 0.0000** |
| STRICT ratio (supplementary, path-based) — dispatch's own `files_touched` under `docs/plans/` | **0/11 = 0.0000** |
| LINKED ratio (supplementary, path-based) — `docs/plans/` file in the dispatch's window | **7/11 = 0.6364** |
| `phase == 'PLAN'` records in mobo/local | **0** |
| `phase == 'PLAN'` records in all mobo lanes (context) | 2 — both `lane == 'web'` |
| `event_class == 'plan_written'` records in mobo/local (context) | 7 |

Alternative dispatch selections (reported as required, not merged):

| selection | n | strict `file_class=='plan'` | linked `file_class=='plan'` | linked `docs/plans/` path [suppl.] |
|---|---|---|---|---|
| P_A `phase=='STEWARD'` AND `event_class=='worker_dispatched'` (primary) | 11 | 0 (0.0000) | 0 (0.0000) | 7 (0.6364) |
| P_B `phase=='STEWARD'` (any event_class) | 53 | 0 (0.0000) | 0 (0.0000)* | 7 (0.6364)* |
| P_C `event_class=='worker_dispatched'` (any phase) | 40 | 0 (0.0000) | 0 (0.0000) | 14 (0.3500) |

\* P_B's linked reading is computed over its 11 dispatch-shaped rows only —
a window is undefined for the other 42 STEWARD rows (they are not dispatch
anchors). Logged as provenance.

**P_A is the primary selection.** Rationale: the plan's population is
"STEWARD dispatches", and only rows that are both `phase=='STEWARD'` and
`event_class=='worker_dispatched'` are dispatch *events* in the steward phase.
P_B counts every steward-phase row (mostly `event_class=='other'` narration);
P_C counts every dispatch including ORACLE and WAIT ones.

## 2. The `file_class == 'plan'` vocabulary does not exist in this corpus

The query brief and the harness docstring both anticipate a mobo `file_class`
value of `plan`. The observed vocabulary is:

- mobo/local (n=287): `documents` 80, `mixed` 7, null 200
- all mobo (n=616): `documents` 406, `mixed` 10, null 200

**No mobo record anywhere carries `file_class == 'plan'`.** Every `file_class`
ratio above is therefore 0/n by vocabulary, not by measurement — the numerator
category is unpopulated in the data. Because of that, a second, clearly
separated **path-based supplementary indicator** was computed alongside it:
`any(files_touched path contains "docs/plans/")`. That indicator is *not*
`file_class` and is labelled `[suppl.]` everywhere it appears. The two are
never merged.

## 3. Strict vs linked readings

**STRICT** = the dispatch record's own `files_touched` / `file_class`.
All 11 P_A dispatches have `files_touched == []` and `file_class == null`
(they are recorded-tier driver-log lines; the mobo dispatch event carries no
file payload). Strict numerator is 0 under both indicators.

**LINKED** = follow-on records attributed to the same dispatch.
`worker_id` is **null on 100% of mobo/local records (0 of 287 non-null)**, and
`worker_role` likewise (0 of 287), so worker-id linking is impossible; the
linked reading uses immediate sequence only. Window definition: records
strictly after the dispatch, up to (exclusive) the next
`event_class=='worker_dispatched'` row with a non-null `phase` (the next
recorded-tier dispatch). The derived-tier twin of the same dispatch (phase
null, `files_touched` = the worker log) deliberately falls inside the window.
The result/commit-restricted variant (`event_class` in
{`worker_result`, `plan_written`, `pr_merged`}) gives the identical count
(7/11) for the path indicator, because the `docs/plans/` paths appear only on
`plan_written` and `pr_merged` rows.

Per-dispatch: 7 of the 11 STEWARD dispatches (local-0057, -0085, -0114,
-0128, -0142, -0168, -0180) are each followed two records later by a
`plan_written` row touching one `docs/plans/oracle/*.md` file. The other 4
(local-0019, -0039, -0045, -0204) have no `docs/plans/` file anywhere in their
window. All 7 `plan_written` rows in mobo/local are accounted for by a STEWARD
dispatch window; none is orphaned.

`plan_written` census, mobo/local: count 7, `actor_role` steward ×7,
`phase` null ×7, `file_class` documents ×7, `evidence_tier` derived ×7.

## 4. `phase == 'PLAN'`

Exact count in mobo/local: **0**. The distinct `phase` values present in
mobo/local are `None`, `ORACLE`, `STEWARD`, `WAIT` — no other phase label
occurs in that lane at all. Across all mobo lanes `phase=='PLAN'` occurs
twice, both in `lane == 'web'` (web-0171 `worker_dispatched`
2026-08-20T15:35:00Z, web-0174 `plan_written` 2026-08-20T15:44:49Z), both
reconstructed tier. Those two are outside this query's lane and are reported
for context only.

---

## 5. Query code (reproducible as-is)

```python
#!/usr/bin/env python3
"""Q05 — Plan-artifact yield of mobo-local STEWARD dispatches, and the PLAN
phase count. Serves H002. Numbers + provenance only; no verdicts."""

import collections
import sys

sys.path.insert(0, "/home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/analysis")
import harness

print(f"HARNESS_VERSION = {harness.HARNESS_VERSION}")

rows = harness.load()
print(f"loaded records: {len(rows)}")

# ---- population: repo mobo, lane local -------------------------------------
mobo = [r for r in rows if r["repo"] == "mobo"]
harness.provenance(rows, mobo, "repo == 'mobo'")
lane = [r for r in mobo if r["lane"] == "local"]
harness.provenance(mobo, lane, "lane == 'local' (mobo run lane, not ledger-local)")
print(f"\nmobo/local records: {len(lane)}")
print("  evidence_tier:", dict(collections.Counter(r["evidence_tier"] for r in lane)))

# ---- A. phase == PLAN count in that lane (exact) ---------------------------
plan_phase = [r for r in lane if r.get("phase") == "PLAN"]
harness.provenance(lane, plan_phase, "phase == 'PLAN' (mobo/local)")
print("\n=== A. phase == 'PLAN' count, mobo/local ===")
print(f"  phase=='PLAN' in mobo/local : {len(plan_phase)}")
mobo_plan = [r for r in mobo if r.get("phase") == "PLAN"]
harness.provenance(mobo, mobo_plan, "phase == 'PLAN' (all mobo lanes, context only)")
print(f"  phase=='PLAN' in ALL mobo   : {len(mobo_plan)}"
      f"  lanes={dict(collections.Counter(r['lane'] for r in mobo_plan))}")
for r in mobo_plan:
    print(f"    {r['event_id']} lane={r['lane']} ts={r.get('timestamp_utc')} "
          f"event_class={r.get('event_class')} tier={r['evidence_tier']}")
print("  distinct phase values present in mobo/local:",
      sorted(str(p) for p in {r.get("phase") for r in lane}))

# ---- B. file_class vocabulary actually observed ----------------------------
print("\n=== B. file_class vocabulary observed ===")
print("  mobo/local  :", dict(collections.Counter(
    str(r.get("file_class")) for r in lane)))
print("  all mobo    :", dict(collections.Counter(
    str(r.get("file_class")) for r in mobo)))
print("  NOTE: no record in either set carries file_class == 'plan'.")

# path-level plan indicator (supplementary, clearly separate from file_class)
PLAN_PATH = "docs/plans/"


def has_plan_fileclass(rec):
    """Strict, per the plan text: file_class literally indicates a plan doc."""
    return rec.get("file_class") == "plan"


def has_plan_path(rec):
    """Supplementary: files_touched contains a path under docs/plans/."""
    return any(PLAN_PATH in p for p in (rec.get("files_touched") or []))


# ---- C. the three candidate dispatch selections ----------------------------
sel = collections.OrderedDict()
sel["P_A primary: phase=='STEWARD' AND event_class=='worker_dispatched'"] = [
    r for r in lane
    if r.get("phase") == "STEWARD" and r.get("event_class") == "worker_dispatched"]
sel["P_B: phase=='STEWARD' (any event_class)"] = [
    r for r in lane if r.get("phase") == "STEWARD"]
sel["P_C: event_class=='worker_dispatched' (any phase)"] = [
    r for r in lane if r.get("event_class") == "worker_dispatched"]
for name, recs in sel.items():
    harness.provenance(lane, recs, f"selection {name.split(':')[0]}")

print("\n=== C. dispatch-population sizes ===")
for name, recs in sel.items():
    print(f"  {len(recs):3d}  {name}")
print("  worker_id non-null in mobo/local:",
      sum(1 for r in lane if r.get("worker_id")), "of", len(lane),
      "-> worker_id linking IMPOSSIBLE; linked reading uses sequence only")
print("  worker_role non-null in mobo/local:",
      sum(1 for r in lane if r.get("worker_role")), "of", len(lane))

# ---- D. STRICT reading: the dispatch record's own files_touched/file_class --
print("\n=== D. STRICT reading (dispatch record's OWN files_touched/file_class) ===")
strict = {}
for name, recs in sel.items():
    n = len(recs)
    fc = sum(1 for r in recs if has_plan_fileclass(r))
    pp = sum(1 for r in recs if has_plan_path(r))
    empty_ft = sum(1 for r in recs if not (r.get("files_touched") or []))
    strict[name] = (n, fc, pp)
    print(f"  {name}")
    print(f"    total dispatches                      n = {n}")
    print(f"    with file_class == 'plan'                 {fc}"
          f"   ratio = {fc / n if n else float('nan'):.4f}")
    print(f"    with a files_touched path under docs/plans/ {pp}"
          f"   ratio = {pp / n if n else float('nan'):.4f}   [supplementary]")
    print(f"    with EMPTY files_touched                  {empty_ft}"
          f"   ({empty_ft / n if n else float('nan'):.1%} of the population)")
    print("    file_class values on this population:",
          dict(collections.Counter(str(r.get("file_class")) for r in recs)))

# ---- E. LINKED reading: sequence-attributed follow-on records --------------
# Window for a dispatch = records strictly after it, up to (exclusive) the next
# record that is event_class=='worker_dispatched' with a non-null phase (i.e.
# the next recorded-tier dispatch). The derived-tier twin of the same dispatch
# (phase null, files_touched = the worker log) falls INSIDE the window, which
# is intended: it is the same dispatch seen from the commit side.
lane_idx = {r["event_id"]: i for i, r in enumerate(lane)}


def window(rec):
    i = lane_idx[rec["event_id"]]
    out = []
    for r in lane[i + 1:]:
        if r.get("event_class") == "worker_dispatched" and r.get("phase") is not None:
            break
        out.append(r)
    return out


RESULT_CLASSES = {"worker_result", "plan_written", "pr_merged"}

print("\n=== E. LINKED reading (sequence-attributed follow-on records) ===")
print("  link key: worker_id is null on 100% of mobo/local -> sequence only.")
print("  window   = dispatch -> next recorded-tier worker_dispatched (exclusive)")
linked = {}
for name, recs in sel.items():
    if name.startswith("P_B"):
        # P_B contains non-dispatch STEWARD rows; window() is only defined for
        # dispatch anchors, so restrict the anchors and say so.
        anchors = [r for r in recs if r.get("event_class") == "worker_dispatched"]
        harness.provenance(recs, anchors,
                           "P_B linked reading: window anchors must be dispatch rows")
    else:
        anchors = recs
    n = len(anchors)
    fc_all = fc_res = pp_all = pp_res = 0
    for r in anchors:
        w = window(r)
        wr = [x for x in w if x.get("event_class") in RESULT_CLASSES]
        fc_all += any(has_plan_fileclass(x) for x in w)
        fc_res += any(has_plan_fileclass(x) for x in wr)
        pp_all += any(has_plan_path(x) for x in w)
        pp_res += any(has_plan_path(x) for x in wr)
    linked[name] = (n, fc_all, pp_all)
    print(f"  {name}   (anchors n = {n})")
    print(f"    window contains file_class=='plan'  (any record)      {fc_all}"
          f"   ratio = {fc_all / n if n else float('nan'):.4f}")
    print(f"    window contains file_class=='plan'  (result/commit)   {fc_res}"
          f"   ratio = {fc_res / n if n else float('nan'):.4f}")
    print(f"    window has docs/plans/ path (any record)              {pp_all}"
          f"   ratio = {pp_all / n if n else float('nan'):.4f}   [supplementary]")
    print(f"    window has docs/plans/ path (result/commit only)      {pp_res}"
          f"   ratio = {pp_res / n if n else float('nan'):.4f}   [supplementary]")

# ---- F. per-dispatch detail for the primary population --------------------
print("\n=== F. per-dispatch detail, P_A primary (phase==STEWARD & worker_dispatched) ===")
for r in sel[next(iter(sel))]:
    w = window(r)
    plans = sorted({p for x in w for p in (x.get("files_touched") or [])
                    if PLAN_PATH in p})
    pw = [x["event_id"] for x in w if x.get("event_class") == "plan_written"]
    print(f"  {r['event_id']} ts={r.get('timestamp_utc')} own_ft={r.get('files_touched')} "
          f"own_fc={r.get('file_class')}")
    print(f"      window={len(w)} recs ({w[0]['event_id']}..{w[-1]['event_id']})"
          if w else "      window=0 recs")
    print(f"      plan_written in window: {pw or 'none'}")
    print(f"      docs/plans/ files in window: {plans or 'none'}")

# ---- G. event_class == plan_written census --------------------------------
pw_all = [r for r in lane if r.get("event_class") == "plan_written"]
harness.provenance(lane, pw_all, "event_class == 'plan_written' (mobo/local)")
print("\n=== G. event_class == 'plan_written' census, mobo/local ===")
print(f"  count = {len(pw_all)}")
print("  actor_role:", dict(collections.Counter(r.get("actor_role") for r in pw_all)))
print("  phase     :", dict(collections.Counter(str(r.get("phase")) for r in pw_all)))
print("  file_class:", dict(collections.Counter(str(r.get("file_class")) for r in pw_all)))
print("  tier      :", dict(collections.Counter(r["evidence_tier"] for r in pw_all)))

# ---- H. headline ratios ----------------------------------------------------
print("\n=== H. HEADLINE ===")
nA, fcA, ppA = strict[next(iter(sel))]
lA = linked[next(iter(sel))]
print(f"  STEWARD dispatches (P_A, primary)                 : {nA}")
print(f"  STRICT  file_class=='plan' / dispatches           : {fcA}/{nA} = "
      f"{fcA / nA:.4f}")
print(f"  LINKED  file_class=='plan' in window / dispatches  : {lA[1]}/{lA[0]} = "
      f"{lA[1] / lA[0]:.4f}")
print(f"  STRICT  docs/plans/ path / dispatches [suppl.]     : {ppA}/{nA} = "
      f"{ppA / nA:.4f}")
print(f"  LINKED  docs/plans/ path in window / dispatches [suppl.]: {lA[2]}/{lA[0]} = "
      f"{lA[2] / lA[0]:.4f}")
print(f"  phase=='PLAN' count, mobo/local                    : {len(plan_phase)}")

print("\n=== PROVENANCE ===")
print(harness.dump_provenance())
```

---

## 6. Raw output, verbatim

```
HARNESS_VERSION = 1.0.1-frozen-20260826
loaded records: 1650

mobo/local records: 287
  evidence_tier: {'derived': 87, 'recorded': 200}

=== A. phase == 'PLAN' count, mobo/local ===
  phase=='PLAN' in mobo/local : 0
  phase=='PLAN' in ALL mobo   : 2  lanes={'web': 2}
    web-0171 lane=web ts=2026-08-20T15:35:00Z event_class=worker_dispatched tier=reconstructed
    web-0174 lane=web ts=2026-08-20T15:44:49Z event_class=plan_written tier=reconstructed
  distinct phase values present in mobo/local: ['None', 'ORACLE', 'STEWARD', 'WAIT']

=== B. file_class vocabulary observed ===
  mobo/local  : {'mixed': 7, 'documents': 80, 'None': 200}
  all mobo    : {'mixed': 10, 'documents': 406, 'None': 200}
  NOTE: no record in either set carries file_class == 'plan'.

=== C. dispatch-population sizes ===
   11  P_A primary: phase=='STEWARD' AND event_class=='worker_dispatched'
   53  P_B: phase=='STEWARD' (any event_class)
   40  P_C: event_class=='worker_dispatched' (any phase)
  worker_id non-null in mobo/local: 0 of 287 -> worker_id linking IMPOSSIBLE; linked reading uses sequence only
  worker_role non-null in mobo/local: 0 of 287

=== D. STRICT reading (dispatch record's OWN files_touched/file_class) ===
  P_A primary: phase=='STEWARD' AND event_class=='worker_dispatched'
    total dispatches                      n = 11
    with file_class == 'plan'                 0   ratio = 0.0000
    with a files_touched path under docs/plans/ 0   ratio = 0.0000   [supplementary]
    with EMPTY files_touched                  11   (100.0% of the population)
    file_class values on this population: {'None': 11}
  P_B: phase=='STEWARD' (any event_class)
    total dispatches                      n = 53
    with file_class == 'plan'                 0   ratio = 0.0000
    with a files_touched path under docs/plans/ 0   ratio = 0.0000   [supplementary]
    with EMPTY files_touched                  53   (100.0% of the population)
    file_class values on this population: {'None': 53}
  P_C: event_class=='worker_dispatched' (any phase)
    total dispatches                      n = 40
    with file_class == 'plan'                 0   ratio = 0.0000
    with a files_touched path under docs/plans/ 0   ratio = 0.0000   [supplementary]
    with EMPTY files_touched                  23   (57.5% of the population)
    file_class values on this population: {'None': 23, 'documents': 17}

=== E. LINKED reading (sequence-attributed follow-on records) ===
  link key: worker_id is null on 100% of mobo/local -> sequence only.
  window   = dispatch -> next recorded-tier worker_dispatched (exclusive)
  P_A primary: phase=='STEWARD' AND event_class=='worker_dispatched'   (anchors n = 11)
    window contains file_class=='plan'  (any record)      0   ratio = 0.0000
    window contains file_class=='plan'  (result/commit)   0   ratio = 0.0000
    window has docs/plans/ path (any record)              7   ratio = 0.6364   [supplementary]
    window has docs/plans/ path (result/commit only)      7   ratio = 0.6364   [supplementary]
  P_B: phase=='STEWARD' (any event_class)   (anchors n = 11)
    window contains file_class=='plan'  (any record)      0   ratio = 0.0000
    window contains file_class=='plan'  (result/commit)   0   ratio = 0.0000
    window has docs/plans/ path (any record)              7   ratio = 0.6364   [supplementary]
    window has docs/plans/ path (result/commit only)      7   ratio = 0.6364   [supplementary]
  P_C: event_class=='worker_dispatched' (any phase)   (anchors n = 40)
    window contains file_class=='plan'  (any record)      0   ratio = 0.0000
    window contains file_class=='plan'  (result/commit)   0   ratio = 0.0000
    window has docs/plans/ path (any record)              14   ratio = 0.3500   [supplementary]
    window has docs/plans/ path (result/commit only)      14   ratio = 0.3500   [supplementary]

=== F. per-dispatch detail, P_A primary (phase==STEWARD & worker_dispatched) ===
  local-0019 ts=2026-08-20T09:03:58Z own_ft=[] own_fc=None
      window=9 recs (local-0020..local-0028)
      plan_written in window: none
      docs/plans/ files in window: none
  local-0039 ts=2026-08-20T09:18:32Z own_ft=[] own_fc=None
      window=5 recs (local-0040..local-0044)
      plan_written in window: none
      docs/plans/ files in window: none
  local-0045 ts=2026-08-20T09:18:35Z own_ft=[] own_fc=None
      window=11 recs (local-0046..local-0056)
      plan_written in window: none
      docs/plans/ files in window: none
  local-0057 ts=2026-08-20T10:29:28Z own_ft=[] own_fc=None
      window=13 recs (local-0058..local-0070)
      plan_written in window: ['local-0059']
      docs/plans/ files in window: ['docs/plans/oracle/caption-split-aliases.md']
  local-0085 ts=2026-08-20T10:48:05Z own_ft=[] own_fc=None
      window=11 recs (local-0086..local-0096)
      plan_written in window: ['local-0087']
      docs/plans/ files in window: ['docs/plans/oracle/itx-chipset-variant.md']
  local-0114 ts=2026-08-20T11:25:53Z own_ft=[] own_fc=None
      window=13 recs (local-0115..local-0127)
      plan_written in window: ['local-0116']
      docs/plans/ files in window: ['docs/plans/oracle/description-signal.md']
  local-0128 ts=2026-08-20T11:39:15Z own_ft=[] own_fc=None
      window=13 recs (local-0129..local-0141)
      plan_written in window: ['local-0130']
      docs/plans/ files in window: ['docs/plans/oracle/refuse-on-missing-artifact.md']
  local-0142 ts=2026-08-20T11:53:09Z own_ft=[] own_fc=None
      window=13 recs (local-0143..local-0155)
      plan_written in window: ['local-0144']
      docs/plans/ files in window: ['docs/plans/oracle/subcommand-flag-forwarding.md']
  local-0168 ts=2026-08-20T12:11:44Z own_ft=[] own_fc=None
      window=11 recs (local-0169..local-0179)
      plan_written in window: ['local-0170']
      docs/plans/ files in window: ['docs/plans/oracle/tracked-alias-table.md']
  local-0180 ts=2026-08-20T12:23:26Z own_ft=[] own_fc=None
      window=11 recs (local-0181..local-0191)
      plan_written in window: ['local-0182']
      docs/plans/ files in window: ['docs/plans/oracle/capped-whole-transcript-path.md']
  local-0204 ts=2026-08-20T12:50:10Z own_ft=[] own_fc=None
      window=13 recs (local-0205..local-0217)
      plan_written in window: none
      docs/plans/ files in window: none

=== G. event_class == 'plan_written' census, mobo/local ===
  count = 7
  actor_role: {'steward': 7}
  phase     : {'None': 7}
  file_class: {'documents': 7}
  tier      : {'derived': 7}

=== H. HEADLINE ===
  STEWARD dispatches (P_A, primary)                 : 11
  STRICT  file_class=='plan' / dispatches           : 0/11 = 0.0000
  LINKED  file_class=='plan' in window / dispatches  : 0/11 = 0.0000
  STRICT  docs/plans/ path / dispatches [suppl.]     : 0/11 = 0.0000
  LINKED  docs/plans/ path in window / dispatches [suppl.]: 7/11 = 0.6364
  phase=='PLAN' count, mobo/local                    : 0

=== PROVENANCE ===
provenance: in=1650 out=616 dropped=1034 (repo == 'mobo')
provenance: in=616 out=287 dropped=329 (lane == 'local' (mobo run lane, not ledger-local))
provenance: in=287 out=0 dropped=287 (phase == 'PLAN' (mobo/local))
provenance: in=616 out=2 dropped=614 (phase == 'PLAN' (all mobo lanes, context only))
provenance: in=287 out=11 dropped=276 (selection P_A primary)
provenance: in=287 out=53 dropped=234 (selection P_B)
provenance: in=287 out=40 dropped=247 (selection P_C)
provenance: in=53 out=11 dropped=42 (P_B linked reading: window anchors must be dispatch rows)
provenance: in=287 out=7 dropped=280 (event_class == 'plan_written' (mobo/local))
```

---

## 7. Provenance

```
provenance: in=1650 out=616 dropped=1034 (repo == 'mobo')
provenance: in=616 out=287 dropped=329 (lane == 'local' (mobo run lane, not ledger-local))
provenance: in=287 out=0 dropped=287 (phase == 'PLAN' (mobo/local))
provenance: in=616 out=2 dropped=614 (phase == 'PLAN' (all mobo lanes, context only))
provenance: in=287 out=11 dropped=276 (selection P_A primary)
provenance: in=287 out=53 dropped=234 (selection P_B)
provenance: in=287 out=40 dropped=247 (selection P_C)
provenance: in=53 out=11 dropped=42 (P_B linked reading: window anchors must be dispatch rows)
provenance: in=287 out=7 dropped=280 (event_class == 'plan_written' (mobo/local))
```

---

## 8. Data-limit notes

The plan calls this query **runnable in full**, "assuming `file_class` is
populated on recorded-tier records". That assumption does **not** hold, and it
is the dominant limit on this result:

1. **`file_class` is null on every recorded-tier mobo/local record.** Of the
   287 mobo/local rows, 200 are recorded tier and all 200 have
   `file_class == null` and `files_touched == []`; the 87 populated
   `file_class` values (`documents` 80, `mixed` 7) sit exclusively on
   derived-tier rows. The STEWARD dispatch events are all recorded tier, so
   the strict reading has a structurally empty numerator *and* an empty
   denominator-side field. Surviving n for the strict reading: 11 dispatches,
   0 of which carry any `file_class` at all.
2. **`file_class == 'plan'` is not in the observed vocabulary** (§2). Both the
   strict and linked `file_class` ratios are 0/11 for that reason alone. The
   `[suppl.]` path-based indicator exists solely so the question is answerable
   at all; it is a different measurement and is kept separate.
3. **No worker_id linking.** 0 of 287 mobo/local rows carry `worker_id` (and 0
   carry `worker_role`), so the linked reading rests entirely on record
   sequence. Sequence order is file order from `harness.load()` (reconcile.py's
   input order), which for mobo/local is monotonic in `event_id`. A dispatch
   whose output landed after the next dispatch opened would be missed by this
   window; nothing in the 11 windows shows that pattern (all 7 `plan_written`
   rows land 2 records after their dispatch), but the risk is stated.
4. **Tier drift** (preflight-calibration.md: +194 s / +228 s / +5841 s
   ledger-vs-machine on the three mobo runs) does not bite: no wall-clock
   arithmetic is performed here, only ordinal sequence and counts. Timestamps
   appear in the output for identification only.
5. **Id coverage** (~34% of events carry any id; recorded tier nearly
   id-blind) does not bite: no `ids_for()` / `key_for()` join is used.
6. **Lane scoping.** `lane == 'local'` selects the mobo run lane only;
   `ledger-local` (78 rows) and `runner` (7 rows) are excluded, per the plan's
   "Lanes / repos: mobo local". No tier filter was applied — all three tiers
   present in mobo/local (recorded 200, derived 87; no reconstructed rows
   exist in this lane) are retained, so the counts are over the full lane.
7. **Harness gap noted, not patched.** The harness has no accessor for
   `files_touched` / `file_class` / `phase` / `event_class`; those are read
   directly off the dicts returned by `harness.load()`, downstream of the
   loader, as the contract permits.
