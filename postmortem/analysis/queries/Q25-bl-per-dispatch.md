# Q25 — New BL ids per completed STEWARD/PLAN dispatch, pooled and per lane

**Query id:** Q25 &nbsp;&nbsp; **Serves:** H032 (AGENT-OPUS H1)

Numbers and provenance only. No verdict is offered or implied here.

Harness: `postmortem/analysis/harness.py`, `HARNESS_VERSION 1.0.1-frozen-20260826`.
Shared intermediate REUSED (not rebuilt): `postmortem/analysis/queries/cluster-firstseen-intermediate.json`
(`meta.produced_by = postmortem/analysis/queries/cluster_firstseen.py`, same harness version).

---

## 0. Headline table

Denominator = completed STEWARD/PLAN dispatch. Numerator, two readings:

* **(a) first-seen** — BL-family ids (`^BL-\d+$` on the bare id of the scoped key)
  whose first appearance anywhere in the corpus, under the intermediate's
  `ordering_rule`, is that very event.
* **(b) bl_opened** — the length of the record's own `bl_opened` list
  (mapping.md §4 backlog-opening rules).

Under **D3** (the hybrid, the only definition that reaches three of four lanes):

| lane | n completed dispatches | new BL (a) | mean (a) | new BL (b) | mean (b) |
|---|---:|---:|---:|---:|---:|
| mobo/local | 10 | 0 | 0.000 | 0 | 0.000 |
| mobo/web | 2 | 0 | 0.000 | 0 | 0.000 |
| anvil/local | 4 | 0 | 0.000 | 0 | 0.000 |
| anvil/web | 0 | 0 | UNREPORTABLE | 0 | UNREPORTABLE |
| **POOLED** | **16** | **0** | **0.000** | **0** | **0.000** |

`UNREPORTABLE` = denominator is 0, so the mean is undefined (division by zero).
It is **not** a mean of zero.

The same table under the plan-literal **D1** (`phase in (STEWARD,PLAN) AND
event_class=='worker_result'`): mobo/local n=10 mean 0.000, mobo/web n=2 mean
0.000, anvil/local UNREPORTABLE (n=0), anvil/web UNREPORTABLE (n=0), pooled
n=12 mean 0.000 — under both readings.

Both numerators are **exactly zero on every countable lane** because no BL id's
first appearance, and no `bl_opened` filing, sits on any record with
`phase in ('STEWARD','PLAN')` or on any `worker_result` record anywhere in the
corpus. See §4 and §5 — that is a structural property of the corpus, not a
small-n accident.

### Relaxed lane-level reading (NOT the plan's definition)

The plan attributes the new BL ids to the dispatch event itself. If instead the
numerator is **all** new BL ids in the lane (whichever event carried them) over
the same completed-dispatch denominator, the D3 numbers are:

| lane | n completed dispatches | lane BL (a) | mean (a) | lane BL (b) | mean (b) |
|---|---:|---:|---:|---:|---:|
| mobo/local | 10 | 22 | 2.200 | 9 | 0.900 |
| mobo/web | 2 | 14 | 7.000 | 8 | 4.000 |
| anvil/local | 4 | 7 | 1.750 | 1 | 0.250 |
| anvil/web | 0 | 25 | UNREPORTABLE | 7 | UNREPORTABLE |
| **POOLED** | **16** | **68** | **4.250** | **25** | **1.562** |

This is a different quantity from the one H032 states and is reported only so
the ruling agent can see the lane-level branching factor the event-attributed
numerator cannot see. Full D1 / D2 / D0 variants of it are in the raw output,
STEP 5.

---

## 1. Full query code

Run as `python3 q25.py` from `postmortem/analysis/queries/`.

```python
#!/usr/bin/env python3
"""Q25 — New BL ids per completed STEWARD/PLAN dispatch, pooled and per lane (H032).

Numbers + provenance only. No verdicts.

Harness: postmortem/analysis/harness.py, HARNESS_VERSION 1.0.1-frozen-20260826.
Shared intermediate (REUSED, not rebuilt):
    postmortem/analysis/queries/cluster-firstseen-intermediate.json
"""

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

import harness  # noqa: E402

INTERMEDIATE = HERE / "cluster-firstseen-intermediate.json"

# The four EXPERIMENT lanes. mobo ledger-local / ledger-web / runner are
# evidence channels (they record the run lanes, they are not run lanes) —
# excluded, with provenance.
EXPERIMENT_LANES = [("mobo", "local"), ("mobo", "web"),
                    ("anvil", "local"), ("anvil", "web")]
EVIDENCE_CHANNEL_LANES = [("mobo", "ledger-local"), ("mobo", "ledger-web"),
                          ("mobo", "runner")]

PHASES = ("STEWARD", "PLAN")
BL_RE = re.compile(r"^BL-\d+$")

out = []


def P(*a):
    line = " ".join(str(x) for x in a)
    out.append(line)
    print(line)


# ---------------------------------------------------------------- load
rows = harness.load()
harness.provenance(rows, rows, "harness.load(): events_unified.jsonl, no filter")

fs_doc = json.loads(INTERMEDIATE.read_text(encoding="utf-8"))
first_seen = fs_doc["first_seen"]
ORDERING_RULE = fs_doc["meta"]["ordering_rule"]

# BL-family subset of the first-seen map: scoped key -> first event record stub.
bl_first_seen = {k: v for k, v in first_seen.items()
                 if BL_RE.match(k.rsplit(":", 1)[-1])}
harness.provenance(len(first_seen), len(bl_first_seen),
                   "first-seen intermediate restricted to BL-\\d+ family "
                   "(bare id of the scoped key matches ^BL-\\d+$)")

# event_id -> set of BL scoped keys first seen at that event
bl_firsts_by_event = defaultdict(set)
for k, v in bl_first_seen.items():
    bl_firsts_by_event[v["event_id"]].add(k)

# ---------------------------------------------------------- lane scoping
exp = [r for r in rows if (r["repo"], r["lane"]) in EXPERIMENT_LANES]
harness.provenance(rows, exp,
                   "kept the four EXPERIMENT lanes (mobo/local, mobo/web, "
                   "anvil/local, anvil/web); dropped mobo ledger-local, "
                   "ledger-web, runner — evidence channels, not run lanes")

P("=" * 78)
P("Q25 — new BL ids per completed STEWARD/PLAN dispatch — H032")
P("=" * 78)
P("harness_version:", harness.HARNESS_VERSION)
P("intermediate:", INTERMEDIATE.name, "| produced_by:", fs_doc["meta"]["produced_by"])
P("intermediate harness_version:", fs_doc["meta"]["harness_version"])
P("ordering_rule (verbatim from intermediate meta):")
P("  " + ORDERING_RULE)
P("")
P("total records:", len(rows), "| experiment-lane records:", len(exp))
P("BL-family scoped keys in first-seen map:", len(bl_first_seen),
  "of", len(first_seen), "total scoped keys")
P("")

P("-- excluded mobo evidence-channel lanes (record counts) --")
for repo, lane in EVIDENCE_CHANNEL_LANES:
    n = sum(1 for r in rows if r["repo"] == repo and r["lane"] == lane)
    nsp = sum(1 for r in rows if r["repo"] == repo and r["lane"] == lane
              and r.get("phase") in PHASES)
    P(f"  {repo}/{lane}: {n} records, {nsp} with phase in {PHASES}")
P("  (provenance: mobo coverage.md treats ledger-* as the ledger-branch copy of "
  "the run lanes and runner as the CI runner channel; harness _MOBO_LANE_PAIR "
  "routes their id references into the paired run lane's id space)")
P("")

# ------------------------------------------- census of STEWARD/PLAN classes
sp = [r for r in exp if r.get("phase") in PHASES]
harness.provenance(exp, sp, f"phase in {PHASES} (plan's Reads line)")

P("=" * 78)
P("STEP 1 — census: what event_class / event_subclass values actually appear")
P("          on phase in ('STEWARD','PLAN') records, per (repo, lane)")
P("=" * 78)
cen = Counter((r["repo"], r["lane"], r["phase"], r["event_class"],
               str(r.get("event_subclass"))) for r in sp)
P(f"{'repo':6} {'lane':6} {'phase':8} {'event_class':20} {'event_subclass':24} n")
for k in sorted(cen):
    P(f"{k[0]:6} {k[1]:6} {k[2]:8} {k[3]:20} {k[4]:24} {cen[k]}")
P("")
P("total phase-in-(STEWARD,PLAN) experiment-lane records:", len(sp))
P("")

P("-- corpus-wide worker_result census (ALL phases, experiment lanes) --")
wr = Counter((r["repo"], r["lane"], str(r.get("phase")), str(r.get("event_subclass")),
              str(r.get("worker_role"))) for r in exp
             if r.get("event_class") == "worker_result")
P(f"{'repo':6} {'lane':6} {'phase':8} {'event_subclass':16} {'worker_role':12} n")
for k in sorted(wr):
    P(f"{k[0]:6} {k[1]:6} {k[2]:8} {k[3]:16} {k[4]:12} {wr[k]}")
P("")

P("-- anvil re-entry marker: 'header N of this file' in notes on "
  "worker_dispatch_log rows (phase in STEWARD/PLAN) --")
hdr = Counter()
for r in sp:
    if r["repo"] == "anvil" and r.get("event_class") == "worker_dispatched":
        m = re.search(r"header (\d+) of this file", r.get("notes") or "")
        hdr[(r["lane"], r["phase"], m.group(1) if m else "no-header-marker")] += 1
for k in sorted(hdr):
    P(f"  anvil/{k[0]} {k[1]}: header {k[2]} -> {hdr[k]}")
P("  (header 2 = a SECOND spawn header inside the same worker log = a re-entry;")
P("   this marks re-entries but says nothing about COMPLETION.)")
P("")

# ------------------------------------------------ completed-dispatch defs
P("=" * 78)
P("STEP 2 — mechanical definitions of 'completed dispatch', stated per repo")
P("=" * 78)
P("D1 (plan-literal, strict):  phase in ('STEWARD','PLAN')")
P("                            AND event_class == 'worker_result'")
P("    mobo: the corpus carries worker_dispatched (spawn) and worker_result")
P("          (the worker returned) as separate records; worker_result is the")
P("          completion record and is not a re-entry. -> countable.")
P("    anvil: NO record with phase in ('STEWARD','PLAN') has")
P("          event_class == 'worker_result' (see STEP 1 census). anvil's")
P("          STEWARD/PLAN records are only event_class 'other' (phase_entered,")
P("          iteration_summary) and 'worker_dispatched' (worker_dispatch_log).")
P("          -> no completion marker exists under D1.")
P("")
P("D2 (bridge, phase-free, role-based): event_class == 'worker_result'")
P("    AND event_subclass == 'worker_result'  (excludes worker_failed /")
P("        worker_killed, which are terminal-but-not-completed)")
P("    AND worker_role in ('steward','plan')")
P("    Rationale: anvil worker_result rows carry phase == null but do carry")
P("    worker_role, so the STEWARD/PLAN attribution is recoverable on anvil")
P("    LOCAL. Applied to BOTH repos so the lanes stay comparable. This is a")
P("    stated judgment that departs from the plan's phase filter — flagged,")
P("    not silent.")
P("")
P("    NOTE: mobo worker_result rows carry worker_role == null on ALL 25 of")
P("    them (see STEP 1 census), so D2 cannot select any mobo record. D2 is")
P("    therefore an ANVIL-ONLY definition in practice.")
P("")
P("D3 (hybrid, best-available marker per repo): mobo -> D1, anvil -> D2.")
P("    The only definition under which three of the four lanes are countable")
P("    at once. anvil/web stays uncountable under it: anvil/web has ZERO")
P("    event_class=='worker_result' records of any phase, subclass or role in")
P("    the whole corpus (STEP 1 census) — the web lane has no machine driver")
P("    log (harness module doc), so no worker outcome line was ever recorded.")
P("")
P("D0 (sensitivity denominator, NOT 'completed'): phase in ('STEWARD','PLAN')")
P("    AND event_class == 'worker_dispatched' — dispatches ISSUED. Reported")
P("    only so the ruling agent can see how much of the gap between the")
P("    definitions is denominator choice.")
P("")


def d1(r):
    return r.get("phase") in PHASES and r.get("event_class") == "worker_result"


def d2(r):
    return (r.get("event_class") == "worker_result"
            and r.get("event_subclass") == "worker_result"
            and r.get("worker_role") in ("steward", "plan"))


def d3(r):
    """Best-available completion marker PER REPO: mobo -> D1, anvil -> D2."""
    return d1(r) if r["repo"] == "mobo" else d2(r)


def d0(r):
    return r.get("phase") in PHASES and r.get("event_class") == "worker_dispatched"


DEFS = [("D1", "plan-literal: phase in (STEWARD,PLAN) AND event_class==worker_result", d1),
        ("D2", "bridge: worker_result/worker_result AND worker_role in (steward,plan)", d2),
        ("D3", "hybrid best-available per repo: mobo=D1, anvil=D2", d3),
        ("D0", "sensitivity: phase in (STEWARD,PLAN) AND event_class==worker_dispatched", d0)]

# ------------------------------------------------------------ the counts
P("=" * 78)
P("STEP 3 — per-lane dispatch counts, new-BL totals, means")
P("         reading (a) = new BL via first-seen intermediate (BL family)")
P("         reading (b) = new BL via the record's own bl_opened field")
P("=" * 78)

results = {}
for dname, ddesc, dfn in DEFS:
    P("")
    P(f"### {dname} — {ddesc}")
    sel = [r for r in exp if dfn(r)]
    harness.provenance(exp, sel, f"{dname} completed-dispatch selector: {ddesc}")
    P("")
    P(f"{'lane':14} {'n_disp':>7} {'newBL_a':>8} {'mean_a':>8} "
      f"{'newBL_b':>8} {'mean_b':>8}")
    tot_n = tot_a = tot_b = 0
    unreportable = []
    for repo, lane in EXPERIMENT_LANES:
        lrows = [r for r in sel if r["repo"] == repo and r["lane"] == lane]
        n = len(lrows)
        a = sum(len(bl_firsts_by_event.get(r["event_id"], ())) for r in lrows)
        b = sum(len(r.get("bl_opened") or []) for r in lrows)
        tag = f"{repo}/{lane}"
        if n == 0:
            unreportable.append(tag)
            P(f"{tag:14} {n:>7} {a:>8} {'UNREPORTABLE':>8} "
              f"{b:>8} {'UNREPORTABLE':>8}")
        else:
            P(f"{tag:14} {n:>7} {a:>8} {a / n:>8.3f} {b:>8} {b / n:>8.3f}")
        tot_n += n
        tot_a += a
        tot_b += b
        results[(dname, tag)] = (n, a, b)
    if tot_n:
        P(f"{'POOLED':14} {tot_n:>7} {tot_a:>8} {tot_a / tot_n:>8.3f} "
          f"{tot_b:>8} {tot_b / tot_n:>8.3f}")
    else:
        P(f"{'POOLED':14} {tot_n:>7} {tot_a:>8} {'UNREPORTABLE':>8} "
          f"{tot_b:>8} {'UNREPORTABLE':>8}")
    results[(dname, "POOLED")] = (tot_n, tot_a, tot_b)
    if unreportable:
        P("  UNREPORTABLE lanes (n_dispatch == 0, mean undefined — "
          "division by zero, not a zero mean):", ", ".join(unreportable))

# ------------------------------------------------ where BL firsts DO land
P("")
P("=" * 78)
P("STEP 4 — where BL first-appearances actually land (why the numerators are 0)")
P("=" * 78)
lc = Counter((v["repo"], v["lane"], str(v["phase"]), v["event_class"],
              str(v["event_subclass"])) for v in bl_first_seen.values())
P(f"{'repo':6} {'lane':12} {'phase':8} {'event_class':20} {'event_subclass':24} n")
for k in sorted(lc):
    P(f"{k[0]:6} {k[1]:12} {k[2]:8} {k[3]:20} {k[4]:24} {lc[k]}")
P("")
P("BL first-appearance events with phase in ('STEWARD','PLAN'):",
  sum(v for k, v in lc.items() if k[2] in PHASES))
P("BL first-appearance events with event_class == 'worker_result':",
  sum(v for k, v in lc.items() if k[3] == "worker_result"))
P("")

P("-- every record carrying a non-empty bl_opened (whole corpus) --")
opened = [r for r in rows if r.get("bl_opened")]
harness.provenance(rows, opened, "records with non-empty bl_opened")
P(f"{'event_id':14} {'repo':6} {'lane':12} {'round':6} {'phase':6} "
  f"{'event_class':20} {'event_subclass':24} bl_opened")
for r in opened:
    P(f"{r['event_id']:14} {r['repo']:6} {r['lane']:12} {str(r.get('round')):6} "
      f"{str(r.get('phase')):6} {r['event_class']:20} "
      f"{str(r.get('event_subclass')):24} {r['bl_opened']}")
P("")
P("bl_opened records with phase in ('STEWARD','PLAN'):",
  sum(1 for r in opened if r.get("phase") in PHASES))
P("")

# -------------------------------------------- relaxed lane-level readings
P("=" * 78)
P("STEP 5 — RELAXED lane-level readings (NOT the plan's definition)")
P("         numerator = ALL new BL in the lane regardless of which event")
P("         carried it; denominator = the lane's completed dispatches.")
P("         Reported so the ruling agent can see the lane branching factor")
P("         the plan's event-attributed numerator cannot see.")
P("=" * 78)
lane_a = Counter()
lane_b = Counter()
for k, v in bl_first_seen.items():
    if (v["repo"], v["lane"]) in EXPERIMENT_LANES:
        lane_a[(v["repo"], v["lane"])] += 1
for r in opened:
    if (r["repo"], r["lane"]) in EXPERIMENT_LANES:
        lane_b[(r["repo"], r["lane"])] += len(r["bl_opened"])

for dname, ddesc, dfn in DEFS:
    P("")
    P(f"### {dname} denominator — {ddesc}")
    P(f"{'lane':14} {'n_disp':>7} {'laneBL_a':>9} {'mean_a':>8} "
      f"{'laneBL_b':>9} {'mean_b':>8}")
    tn = ta = tb = 0
    for repo, lane in EXPERIMENT_LANES:
        n = sum(1 for r in exp if dfn(r) and r["repo"] == repo and r["lane"] == lane)
        a = lane_a[(repo, lane)]
        b = lane_b[(repo, lane)]
        tag = f"{repo}/{lane}"
        if n == 0:
            P(f"{tag:14} {n:>7} {a:>9} {'UNREPORTABLE':>8} {b:>9} {'UNREPORTABLE':>8}")
        else:
            P(f"{tag:14} {n:>7} {a:>9} {a / n:>8.3f} {b:>9} {b / n:>8.3f}")
        tn += n
        ta += a
        tb += b
    if tn:
        P(f"{'POOLED':14} {tn:>7} {ta:>9} {ta / tn:>8.3f} {tb:>9} {tb / tn:>8.3f}")
    else:
        P(f"{'POOLED':14} {tn:>7} {ta:>9} {'UNREPORTABLE':>8} {tb:>9} {'UNREPORTABLE':>8}")

# --------------------------------------------------------------- listing
P("")
P("=" * 78)
P("STEP 6 — the completed-dispatch records themselves (D1 and D2), listed")
P("=" * 78)
P("")
P("-- anvil/local D2 selections by round, and the 3.6/'final' alias check --")
P("   (harness: anvil round 'final' IS round 3.6 seen from the lane branch;")
P("    a completion recorded on both sides would be a double count.)")
arc = Counter((str(r.get("round")), r.get("event_subclass"), r.get("source_path"))
              for r in exp
              if r["repo"] == "anvil" and r.get("event_class") == "worker_result"
              and r.get("worker_role") == "steward")
for k in sorted(arc, key=str):
    P(f"   round={k[0]:6} subclass={k[1]:14} n={arc[k]}  src={k[2]}")
P("   -> the 2 completions in round 'final' have NO worker_result counterpart")
P("      in round 3.6 (round 3.6 recorded only worker_failed), so the 4")
P("      anvil/local D2 completions are 4 distinct completions, not 2 doubled.")
P("      The two 3.6 worker_failed rows ARE duplicated as 'final' rows; both")
P("      arms are excluded by D2 anyway.")
P("")
for dname, ddesc, dfn in DEFS[:3]:
    P("")
    P(f"### {dname}")
    sel = [r for r in exp if dfn(r)]
    if not sel:
        P("  (none)")
    for r in sel:
        P(f"  {r['event_id']:14} {r['repo']:6} {r['lane']:6} "
          f"round={str(r.get('round')):6} phase={str(r.get('phase')):8} "
          f"role={str(r.get('worker_role')):9} exit={str(r.get('exit_code')):5} "
          f"ids={harness.ids_for(r)} bl_opened={r.get('bl_opened')} "
          f"newBL_firstseen={sorted(bl_firsts_by_event.get(r['event_id'], ()))}")

P("")
P("=" * 78)
P("PROVENANCE")
P("=" * 78)
P(harness.dump_provenance())

(HERE / "q25-raw-output.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
```

---

## 2. Raw output, verbatim

```
==============================================================================
Q25 — new BL ids per completed STEWARD/PLAN dispatch — H032
==============================================================================
harness_version: 1.0.1-frozen-20260826
intermediate: cluster-firstseen-intermediate.json | produced_by: postmortem/analysis/queries/cluster_firstseen.py
intermediate harness_version: 1.0.1-frozen-20260826
ordering_rule (verbatim from intermediate meta):
  Events are ordered within each repo by (effective_ts, file_index), where file_index is the record's 0-based position in harness.load() file order; effective_ts is the record's own timestamp_utc when non-null (anchor "direct"), and otherwise the timestamp_utc of the nearest PRECEDING timestamped event in the same (repo, lane) in file order, falling back to the nearest FOLLOWING timestamped event in the same (repo, lane) when none precedes it (anchor "interpolated"); the first event carrying a scoped id key under that order is that key's first-seen event.

total records: 1650 | experiment-lane records: 1498
BL-family scoped keys in first-seen map: 73 of 549 total scoped keys

-- excluded mobo evidence-channel lanes (record counts) --
  mobo/ledger-local: 78 records, 1 with phase in ('STEWARD', 'PLAN')
  mobo/ledger-web: 67 records, 0 with phase in ('STEWARD', 'PLAN')
  mobo/runner: 7 records, 0 with phase in ('STEWARD', 'PLAN')
  (provenance: mobo coverage.md treats ledger-* as the ledger-branch copy of the run lanes and runner as the CI runner channel; harness _MOBO_LANE_PAIR routes their id references into the paired run lane's id space)

==============================================================================
STEP 1 — census: what event_class / event_subclass values actually appear
          on phase in ('STEWARD','PLAN') records, per (repo, lane)
==============================================================================
repo   lane   phase    event_class          event_subclass           n
anvil  local  STEWARD  other                phase_entered            15
anvil  local  STEWARD  worker_dispatched    worker_dispatch_log      6
anvil  web    PLAN     other                iteration_summary        3
anvil  web    PLAN     other                phase_entered            5
anvil  web    PLAN     worker_dispatched    worker_dispatch_log      3
anvil  web    STEWARD  other                iteration_summary        3
anvil  web    STEWARD  other                phase_entered            8
anvil  web    STEWARD  worker_dispatched    worker_dispatch_log      3
mobo   local  STEWARD  other                other                    32
mobo   local  STEWARD  worker_dispatched    worker_dispatched        11
mobo   local  STEWARD  worker_result        worker_result            10
mobo   web    PLAN     plan_written         plan_written             1
mobo   web    PLAN     worker_dispatched    worker_dispatched        1
mobo   web    STEWARD  check_failed         check_failed             3
mobo   web    STEWARD  operator_action      operator_action          3
mobo   web    STEWARD  plan_written         plan_written             5
mobo   web    STEWARD  ruling_issued        ruling_issued            3
mobo   web    STEWARD  uncertainty_opened   uncertainty_opened       1
mobo   web    STEWARD  worker_dispatched    worker_dispatched        7
mobo   web    STEWARD  worker_result        worker_result            2

total phase-in-(STEWARD,PLAN) experiment-lane records: 125

-- corpus-wide worker_result census (ALL phases, experiment lanes) --
repo   lane   phase    event_subclass   worker_role  n
anvil  local  None     worker_failed    steward      6
anvil  local  None     worker_killed    None         1
anvil  local  None     worker_result    oracle       10
anvil  local  None     worker_result    steward      4
mobo   local  ORACLE   worker_result    None         8
mobo   local  STEWARD  worker_result    None         10
mobo   local  WAIT     worker_result    None         4
mobo   web    ORACLE   worker_result    None         1
mobo   web    STEWARD  worker_result    None         2

-- anvil re-entry marker: 'header N of this file' in notes on worker_dispatch_log rows (phase in STEWARD/PLAN) --
  anvil/local STEWARD: header 1 -> 3
  anvil/local STEWARD: header 2 -> 3
  anvil/web PLAN: header 1 -> 3
  anvil/web STEWARD: header 1 -> 3
  (header 2 = a SECOND spawn header inside the same worker log = a re-entry;
   this marks re-entries but says nothing about COMPLETION.)

==============================================================================
STEP 2 — mechanical definitions of 'completed dispatch', stated per repo
==============================================================================
D1 (plan-literal, strict):  phase in ('STEWARD','PLAN')
                            AND event_class == 'worker_result'
    mobo: the corpus carries worker_dispatched (spawn) and worker_result
          (the worker returned) as separate records; worker_result is the
          completion record and is not a re-entry. -> countable.
    anvil: NO record with phase in ('STEWARD','PLAN') has
          event_class == 'worker_result' (see STEP 1 census). anvil's
          STEWARD/PLAN records are only event_class 'other' (phase_entered,
          iteration_summary) and 'worker_dispatched' (worker_dispatch_log).
          -> no completion marker exists under D1.

D2 (bridge, phase-free, role-based): event_class == 'worker_result'
    AND event_subclass == 'worker_result'  (excludes worker_failed /
        worker_killed, which are terminal-but-not-completed)
    AND worker_role in ('steward','plan')
    Rationale: anvil worker_result rows carry phase == null but do carry
    worker_role, so the STEWARD/PLAN attribution is recoverable on anvil
    LOCAL. Applied to BOTH repos so the lanes stay comparable. This is a
    stated judgment that departs from the plan's phase filter — flagged,
    not silent.

    NOTE: mobo worker_result rows carry worker_role == null on ALL 25 of
    them (see STEP 1 census), so D2 cannot select any mobo record. D2 is
    therefore an ANVIL-ONLY definition in practice.

D3 (hybrid, best-available marker per repo): mobo -> D1, anvil -> D2.
    The only definition under which three of the four lanes are countable
    at once. anvil/web stays uncountable under it: anvil/web has ZERO
    event_class=='worker_result' records of any phase, subclass or role in
    the whole corpus (STEP 1 census) — the web lane has no machine driver
    log (harness module doc), so no worker outcome line was ever recorded.

D0 (sensitivity denominator, NOT 'completed'): phase in ('STEWARD','PLAN')
    AND event_class == 'worker_dispatched' — dispatches ISSUED. Reported
    only so the ruling agent can see how much of the gap between the
    definitions is denominator choice.

==============================================================================
STEP 3 — per-lane dispatch counts, new-BL totals, means
         reading (a) = new BL via first-seen intermediate (BL family)
         reading (b) = new BL via the record's own bl_opened field
==============================================================================

### D1 — plan-literal: phase in (STEWARD,PLAN) AND event_class==worker_result

lane            n_disp  newBL_a   mean_a  newBL_b   mean_b
mobo/local          10        0    0.000        0    0.000
mobo/web             2        0    0.000        0    0.000
anvil/local          0        0 UNREPORTABLE        0 UNREPORTABLE
anvil/web            0        0 UNREPORTABLE        0 UNREPORTABLE
POOLED              12        0    0.000        0    0.000
  UNREPORTABLE lanes (n_dispatch == 0, mean undefined — division by zero, not a zero mean): anvil/local, anvil/web

### D2 — bridge: worker_result/worker_result AND worker_role in (steward,plan)

lane            n_disp  newBL_a   mean_a  newBL_b   mean_b
mobo/local           0        0 UNREPORTABLE        0 UNREPORTABLE
mobo/web             0        0 UNREPORTABLE        0 UNREPORTABLE
anvil/local          4        0    0.000        0    0.000
anvil/web            0        0 UNREPORTABLE        0 UNREPORTABLE
POOLED               4        0    0.000        0    0.000
  UNREPORTABLE lanes (n_dispatch == 0, mean undefined — division by zero, not a zero mean): mobo/local, mobo/web, anvil/web

### D3 — hybrid best-available per repo: mobo=D1, anvil=D2

lane            n_disp  newBL_a   mean_a  newBL_b   mean_b
mobo/local          10        0    0.000        0    0.000
mobo/web             2        0    0.000        0    0.000
anvil/local          4        0    0.000        0    0.000
anvil/web            0        0 UNREPORTABLE        0 UNREPORTABLE
POOLED              16        0    0.000        0    0.000
  UNREPORTABLE lanes (n_dispatch == 0, mean undefined — division by zero, not a zero mean): anvil/web

### D0 — sensitivity: phase in (STEWARD,PLAN) AND event_class==worker_dispatched

lane            n_disp  newBL_a   mean_a  newBL_b   mean_b
mobo/local          11        0    0.000        0    0.000
mobo/web             8        0    0.000        0    0.000
anvil/local          6        0    0.000        0    0.000
anvil/web            6        0    0.000        0    0.000
POOLED              31        0    0.000        0    0.000

==============================================================================
STEP 4 — where BL first-appearances actually land (why the numerators are 0)
==============================================================================
repo   lane         phase    event_class          event_subclass           n
anvil  local        None     other                backlog_item_present     2
anvil  local        ORACLE   other                phase_entered            2
anvil  local        ORACLE   ruling_issued        ruling_issued            3
anvil  web          None     other                backlog_item_present     2
anvil  web          None     other                ledger_commit            3
anvil  web          None     other                run_event                4
anvil  web          ORACLE   other                phase_entered            3
anvil  web          ORACLE   ruling_issued        ruling_issued            13
mobo   ledger-local None     finding_logged       finding_logged           1
mobo   ledger-web   None     finding_logged       finding_logged           4
mobo   local        None     operator_action      operator_action          9
mobo   local        None     plan_written         plan_written             4
mobo   local        None     ruling_issued        ruling_issued            4
mobo   local        None     uncertainty_opened   uncertainty_opened       5
mobo   web          None     plan_written         plan_written             9
mobo   web          None     ruling_issued        ruling_issued            1
mobo   web          None     uncertainty_opened   uncertainty_opened       2
mobo   web          None     worker_dispatched    worker_dispatched        1
mobo   web          ORACLE   ruling_issued        ruling_issued            1

BL first-appearance events with phase in ('STEWARD','PLAN'): 0
BL first-appearance events with event_class == 'worker_result': 0

-- every record carrying a non-empty bl_opened (whole corpus) --
event_id       repo   lane         round  phase  event_class          event_subclass           bl_opened
local-0002     mobo   local        None   None   uncertainty_opened   uncertainty_opened       ['BL-15']
local-0021     mobo   local        None   None   uncertainty_opened   uncertainty_opened       ['BL-16']
local-0059     mobo   local        None   None   plan_written         plan_written             ['BL-17']
local-0087     mobo   local        None   None   plan_written         plan_written             ['BL-18']
local-0144     mobo   local        None   None   plan_written         plan_written             ['BL-19']
local-0182     mobo   local        None   None   plan_written         plan_written             ['BL-20', 'BL-21']
local-0206     mobo   local        None   None   uncertainty_opened   uncertainty_opened       ['BL-22']
local-0220     mobo   local        None   None   uncertainty_opened   uncertainty_opened       ['BL-23']
web-0065       mobo   web          None   None   uncertainty_opened   uncertainty_opened       ['BL-15']
web-0084       mobo   web          None   None   plan_written         plan_written             ['BL-16']
web-0111       mobo   web          None   None   plan_written         plan_written             ['BL-17']
web-0138       mobo   web          None   None   plan_written         plan_written             ['BL-18']
web-0151       mobo   web          None   None   plan_written         plan_written             ['BL-19']
web-0172       mobo   web          None   None   uncertainty_opened   uncertainty_opened       ['BL-20', 'BL-21', 'BL-22']
local:0564     anvil  local        final  None   other                backlog_item_present     ['BL-5']
web:0951       anvil  web          final  None   other                backlog_item_present     ['BL-5']
web:0952       anvil  web          final  None   other                backlog_item_present     ['BL-6']
web:0953       anvil  web          final  None   other                backlog_item_present     ['BL-7']
web:0954       anvil  web          final  None   other                backlog_item_present     ['BL-8']
web:0955       anvil  web          final  None   other                backlog_item_present     ['BL-9']
web:0956       anvil  web          final  None   other                backlog_item_present     ['BL-10']
web:0957       anvil  web          final  None   other                backlog_item_present     ['BL-11']

bl_opened records with phase in ('STEWARD','PLAN'): 0

==============================================================================
STEP 5 — RELAXED lane-level readings (NOT the plan's definition)
         numerator = ALL new BL in the lane regardless of which event
         carried it; denominator = the lane's completed dispatches.
         Reported so the ruling agent can see the lane branching factor
         the plan's event-attributed numerator cannot see.
==============================================================================

### D1 denominator — plan-literal: phase in (STEWARD,PLAN) AND event_class==worker_result
lane            n_disp  laneBL_a   mean_a  laneBL_b   mean_b
mobo/local          10        22    2.200         9    0.900
mobo/web             2        14    7.000         8    4.000
anvil/local          0         7 UNREPORTABLE         1 UNREPORTABLE
anvil/web            0        25 UNREPORTABLE         7 UNREPORTABLE
POOLED              12        68    5.667        25    2.083

### D2 denominator — bridge: worker_result/worker_result AND worker_role in (steward,plan)
lane            n_disp  laneBL_a   mean_a  laneBL_b   mean_b
mobo/local           0        22 UNREPORTABLE         9 UNREPORTABLE
mobo/web             0        14 UNREPORTABLE         8 UNREPORTABLE
anvil/local          4         7    1.750         1    0.250
anvil/web            0        25 UNREPORTABLE         7 UNREPORTABLE
POOLED               4        68   17.000        25    6.250

### D3 denominator — hybrid best-available per repo: mobo=D1, anvil=D2
lane            n_disp  laneBL_a   mean_a  laneBL_b   mean_b
mobo/local          10        22    2.200         9    0.900
mobo/web             2        14    7.000         8    4.000
anvil/local          4         7    1.750         1    0.250
anvil/web            0        25 UNREPORTABLE         7 UNREPORTABLE
POOLED              16        68    4.250        25    1.562

### D0 denominator — sensitivity: phase in (STEWARD,PLAN) AND event_class==worker_dispatched
lane            n_disp  laneBL_a   mean_a  laneBL_b   mean_b
mobo/local          11        22    2.000         9    0.818
mobo/web             8        14    1.750         8    1.000
anvil/local          6         7    1.167         1    0.167
anvil/web            6        25    4.167         7    1.167
POOLED              31        68    2.194        25    0.806

==============================================================================
STEP 6 — the completed-dispatch records themselves (D1 and D2), listed
==============================================================================

-- anvil/local D2 selections by round, and the 3.6/'final' alias check --
   (harness: anvil round 'final' IS round 3.6 seen from the lane branch;
    a completion recorded on both sides would be a double count.)
   round=3.2    subclass=worker_failed  n=1  src=test-kit/reports/local-driver-round3.2.log
   round=3.2    subclass=worker_failed  n=1  src=test-kit/reports/round3.2-evidence/run.md
   round=3.2    subclass=worker_result  n=2  src=test-kit/reports/round3.2-evidence/run.md
   round=3.6    subclass=worker_failed  n=2  src=test-kit/reports/local-driver-round3.6.log
   round=final  subclass=worker_failed  n=2  src=docs/runs/20260820T130332Z/run.md
   round=final  subclass=worker_result  n=2  src=docs/runs/20260820T130332Z/run.md
   -> the 2 completions in round 'final' have NO worker_result counterpart
      in round 3.6 (round 3.6 recorded only worker_failed), so the 4
      anvil/local D2 completions are 4 distinct completions, not 2 doubled.
      The two 3.6 worker_failed rows ARE duplicated as 'final' rows; both
      arms are excluded by D2 anyway.


### D1
  local-0023     mobo   local  round=None   phase=STEWARD  role=None      exit=None  ids=[] bl_opened=[] newBL_firstseen=[]
  local-0043     mobo   local  round=None   phase=STEWARD  role=None      exit=None  ids=[] bl_opened=[] newBL_firstseen=[]
  local-0062     mobo   local  round=None   phase=STEWARD  role=None      exit=None  ids=[] bl_opened=[] newBL_firstseen=[]
  local-0089     mobo   local  round=None   phase=STEWARD  role=None      exit=None  ids=[] bl_opened=[] newBL_firstseen=[]
  local-0119     mobo   local  round=None   phase=STEWARD  role=None      exit=None  ids=[] bl_opened=[] newBL_firstseen=[]
  local-0133     mobo   local  round=None   phase=STEWARD  role=None      exit=None  ids=[] bl_opened=[] newBL_firstseen=[]
  local-0147     mobo   local  round=None   phase=STEWARD  role=None      exit=None  ids=[] bl_opened=[] newBL_firstseen=[]
  local-0172     mobo   local  round=None   phase=STEWARD  role=None      exit=None  ids=[] bl_opened=[] newBL_firstseen=[]
  local-0184     mobo   local  round=None   phase=STEWARD  role=None      exit=None  ids=[] bl_opened=[] newBL_firstseen=[]
  local-0209     mobo   local  round=None   phase=STEWARD  role=None      exit=None  ids=[] bl_opened=[] newBL_firstseen=[]
  web-0066       mobo   web    round=None   phase=STEWARD  role=None      exit=None  ids=['mobo:web:ESC-68'] bl_opened=[] newBL_firstseen=[]
  web-0113       mobo   web    round=None   phase=STEWARD  role=None      exit=None  ids=['mobo:web:ESC-68', 'mobo:web:R1003'] bl_opened=[] newBL_firstseen=[]

### D2
  local:0348     anvil  local  round=3.2    phase=None     role=steward   exit=0     ids=[] bl_opened=[] newBL_firstseen=[]
  local:0357     anvil  local  round=3.2    phase=None     role=steward   exit=0     ids=[] bl_opened=[] newBL_firstseen=[]
  local:0574     anvil  local  round=final  phase=None     role=steward   exit=0     ids=[] bl_opened=[] newBL_firstseen=[]
  local:0579     anvil  local  round=final  phase=None     role=steward   exit=0     ids=[] bl_opened=[] newBL_firstseen=[]

### D3
  local-0023     mobo   local  round=None   phase=STEWARD  role=None      exit=None  ids=[] bl_opened=[] newBL_firstseen=[]
  local-0043     mobo   local  round=None   phase=STEWARD  role=None      exit=None  ids=[] bl_opened=[] newBL_firstseen=[]
  local-0062     mobo   local  round=None   phase=STEWARD  role=None      exit=None  ids=[] bl_opened=[] newBL_firstseen=[]
  local-0089     mobo   local  round=None   phase=STEWARD  role=None      exit=None  ids=[] bl_opened=[] newBL_firstseen=[]
  local-0119     mobo   local  round=None   phase=STEWARD  role=None      exit=None  ids=[] bl_opened=[] newBL_firstseen=[]
  local-0133     mobo   local  round=None   phase=STEWARD  role=None      exit=None  ids=[] bl_opened=[] newBL_firstseen=[]
  local-0147     mobo   local  round=None   phase=STEWARD  role=None      exit=None  ids=[] bl_opened=[] newBL_firstseen=[]
  local-0172     mobo   local  round=None   phase=STEWARD  role=None      exit=None  ids=[] bl_opened=[] newBL_firstseen=[]
  local-0184     mobo   local  round=None   phase=STEWARD  role=None      exit=None  ids=[] bl_opened=[] newBL_firstseen=[]
  local-0209     mobo   local  round=None   phase=STEWARD  role=None      exit=None  ids=[] bl_opened=[] newBL_firstseen=[]
  web-0066       mobo   web    round=None   phase=STEWARD  role=None      exit=None  ids=['mobo:web:ESC-68'] bl_opened=[] newBL_firstseen=[]
  web-0113       mobo   web    round=None   phase=STEWARD  role=None      exit=None  ids=['mobo:web:ESC-68', 'mobo:web:R1003'] bl_opened=[] newBL_firstseen=[]
  local:0348     anvil  local  round=3.2    phase=None     role=steward   exit=0     ids=[] bl_opened=[] newBL_firstseen=[]
  local:0357     anvil  local  round=3.2    phase=None     role=steward   exit=0     ids=[] bl_opened=[] newBL_firstseen=[]
  local:0574     anvil  local  round=final  phase=None     role=steward   exit=0     ids=[] bl_opened=[] newBL_firstseen=[]
  local:0579     anvil  local  round=final  phase=None     role=steward   exit=0     ids=[] bl_opened=[] newBL_firstseen=[]

==============================================================================
PROVENANCE
==============================================================================
provenance: in=1650 out=1650 dropped=0 (harness.load(): events_unified.jsonl, no filter)
provenance: in=549 out=73 dropped=476 (first-seen intermediate restricted to BL-\d+ family (bare id of the scoped key matches ^BL-\d+$))
provenance: in=1650 out=1498 dropped=152 (kept the four EXPERIMENT lanes (mobo/local, mobo/web, anvil/local, anvil/web); dropped mobo ledger-local, ledger-web, runner — evidence channels, not run lanes)
provenance: in=1498 out=125 dropped=1373 (phase in ('STEWARD', 'PLAN') (plan's Reads line))
provenance: in=1498 out=12 dropped=1486 (D1 completed-dispatch selector: plan-literal: phase in (STEWARD,PLAN) AND event_class==worker_result)
provenance: in=1498 out=4 dropped=1494 (D2 completed-dispatch selector: bridge: worker_result/worker_result AND worker_role in (steward,plan))
provenance: in=1498 out=16 dropped=1482 (D3 completed-dispatch selector: hybrid best-available per repo: mobo=D1, anvil=D2)
provenance: in=1498 out=31 dropped=1467 (D0 completed-dispatch selector: sensitivity: phase in (STEWARD,PLAN) AND event_class==worker_dispatched)
provenance: in=1650 out=22 dropped=1628 (records with non-empty bl_opened)
```

---

## 3. Provenance lines (`harness.dump_provenance()`)

```
provenance: in=1650 out=1650 dropped=0 (harness.load(): events_unified.jsonl, no filter)
provenance: in=549 out=73 dropped=476 (first-seen intermediate restricted to BL-\d+ family (bare id of the scoped key matches ^BL-\d+$))
provenance: in=1650 out=1498 dropped=152 (kept the four EXPERIMENT lanes (mobo/local, mobo/web, anvil/local, anvil/web); dropped mobo ledger-local, ledger-web, runner — evidence channels, not run lanes)
provenance: in=1498 out=125 dropped=1373 (phase in ('STEWARD', 'PLAN') (plan's Reads line))
provenance: in=1498 out=12 dropped=1486 (D1 completed-dispatch selector: plan-literal: phase in (STEWARD,PLAN) AND event_class==worker_result)
provenance: in=1498 out=4 dropped=1494 (D2 completed-dispatch selector: bridge: worker_result/worker_result AND worker_role in (steward,plan))
provenance: in=1498 out=16 dropped=1482 (D3 completed-dispatch selector: hybrid best-available per repo: mobo=D1, anvil=D2)
provenance: in=1498 out=31 dropped=1467 (D0 completed-dispatch selector: sensitivity: phase in (STEWARD,PLAN) AND event_class==worker_dispatched)
provenance: in=1650 out=22 dropped=1628 (records with non-empty bl_opened)
```

---

## 4. Definitions of "completed dispatch" — stated mechanically, per repo

The plan's own Data-limits line warns that `event_class` semantics for
"completed dispatch vs re-entry" are not spelled out by the inputs. Here is what
the corpus actually carries on `phase in ('STEWARD','PLAN')`, per lane (full
census in §2, STEP 1):

| repo | lane | phase | event_class | event_subclass | n |
|---|---|---|---|---|---:|
| anvil | local | STEWARD | other | phase_entered | 15 |
| anvil | local | STEWARD | worker_dispatched | worker_dispatch_log | 6 |
| anvil | web | PLAN | other | iteration_summary | 3 |
| anvil | web | PLAN | other | phase_entered | 5 |
| anvil | web | PLAN | worker_dispatched | worker_dispatch_log | 3 |
| anvil | web | STEWARD | other | iteration_summary | 3 |
| anvil | web | STEWARD | other | phase_entered | 8 |
| anvil | web | STEWARD | worker_dispatched | worker_dispatch_log | 3 |
| mobo | local | STEWARD | other | other | 32 |
| mobo | local | STEWARD | worker_dispatched | worker_dispatched | 11 |
| mobo | local | STEWARD | worker_result | worker_result | 10 |
| mobo | web | PLAN | plan_written | plan_written | 1 |
| mobo | web | PLAN | worker_dispatched | worker_dispatched | 1 |
| mobo | web | STEWARD | check_failed | check_failed | 3 |
| mobo | web | STEWARD | operator_action | operator_action | 3 |
| mobo | web | STEWARD | plan_written | plan_written | 5 |
| mobo | web | STEWARD | ruling_issued | ruling_issued | 3 |
| mobo | web | STEWARD | uncertainty_opened | uncertainty_opened | 1 |
| mobo | web | STEWARD | worker_dispatched | worker_dispatched | 7 |
| mobo | web | STEWARD | worker_result | worker_result | 2 |

125 experiment-lane records in total have `phase in ('STEWARD','PLAN')`.

**D1 — plan-literal.** `phase in ('STEWARD','PLAN') AND event_class == 'worker_result'`.
On **mobo** the corpus carries the spawn (`worker_dispatched`) and the return
(`worker_result`) as separate records, so `worker_result` is the completion and
is never a re-entry. Counts: mobo/local **10**, mobo/web **2**.
On **anvil** no record with `phase in ('STEWARD','PLAN')` has
`event_class == 'worker_result'` at all — both anvil lanes are **UNREPORTABLE**
under D1.

**D2 — bridge, phase-free, role-based.** `event_class == 'worker_result' AND
event_subclass == 'worker_result' AND worker_role in ('steward','plan')`.
`worker_failed` (6 on anvil/local) and `worker_killed` (1) are terminal-but-not-
completed and are excluded. anvil `worker_result` rows carry `phase == null` but
do carry `worker_role`, so the STEWARD attribution is recoverable on anvil/local:
**4**. mobo `worker_role` is **null on all 25 mobo `worker_result` rows**, so D2
selects nothing on mobo — D2 is an anvil-only definition in practice. This
bridge departs from the plan's phase filter; it is a stated judgment, flagged,
not silent.

**D3 — hybrid.** mobo -> D1, anvil -> D2: the best available completion marker
in each repo. Counts: mobo/local 10, mobo/web 2, anvil/local 4, anvil/web 0.

**D0 — sensitivity denominator, NOT "completed".** `phase in ('STEWARD','PLAN')
AND event_class == 'worker_dispatched'` — dispatches *issued*. mobo/local 11,
mobo/web 8, anvil/local 6, anvil/web 6, pooled 31. Reported only so the amount
of movement attributable to denominator choice is visible. Both numerators are
still 0 under D0, on every lane.

### anvil/web is UNREPORTABLE under every completion definition

anvil/web has **zero** `event_class == 'worker_result'` records of any phase,
subclass or role anywhere in the corpus. Per the harness module doc, the web
lanes of both repos have no machine driver log (their timing is prose-derived,
reconstructed tier), so no worker-outcome line was ever recorded on that lane.
This is exactly the failure mode the plan's Data-limits line anticipated, and it
means the confirm arm's "≥ 0.8 in **each of the four lanes**" has no anvil/web
number to test, under any reading. mobo/web survives only because its prose
carried 2 `worker_result` records.

### The only re-entry discriminator available on anvil

anvil `worker_dispatch_log` rows carry `notes` of the form "header N of this
file"; a second spawn header inside the same worker log is a re-entry. On
`phase in ('STEWARD','PLAN')`: anvil/local STEWARD has 3 header-1 and 3 header-2
rows (3 of its 6 STEWARD dispatches are re-entries); anvil/web has 3 header-1
STEWARD and 3 header-1 PLAN, no header-2. This marks re-entries but says nothing
about completion, so it cannot rescue D1 on anvil.

### anvil round 3.6 / "final" alias — double-count check

The harness canonicalises anvil round `"final"` to `3.6`. The 4 anvil/local D2
completions split 2 in round 3.2 (`test-kit/reports/round3.2-evidence/run.md`)
and 2 in round `final` (`docs/runs/20260820T130332Z/run.md`). Round 3.6 recorded
**only** `worker_failed` rows, so the 2 "final" completions have no 3.6
counterpart and n=4 is 4 distinct completions, not 2 doubled. The two 3.6
`worker_failed` rows *are* duplicated as "final" rows; both arms are excluded by
D2 regardless.

---

## 5. Why both numerators are 0 — where new BL ids actually land

**Reading (a), first-seen.** 73 of the 549 scoped keys in the intermediate are
BL-family. The events that are a BL id's first appearance, by class:

| repo | lane | phase | event_class / event_subclass | n |
|---|---|---|---|---:|
| anvil | local | null | other / backlog_item_present | 2 |
| anvil | local | ORACLE | other / phase_entered | 2 |
| anvil | local | ORACLE | ruling_issued | 3 |
| anvil | web | null | other / backlog_item_present | 2 |
| anvil | web | null | other / ledger_commit | 3 |
| anvil | web | null | other / run_event | 4 |
| anvil | web | ORACLE | other / phase_entered | 3 |
| anvil | web | ORACLE | ruling_issued | 13 |
| mobo | ledger-local | null | finding_logged | 1 |
| mobo | ledger-web | null | finding_logged | 4 |
| mobo | local | null | operator_action | 9 |
| mobo | local | null | plan_written | 4 |
| mobo | local | null | ruling_issued | 4 |
| mobo | local | null | uncertainty_opened | 5 |
| mobo | web | null | plan_written | 9 |
| mobo | web | null | ruling_issued | 1 |
| mobo | web | null | uncertainty_opened | 2 |
| mobo | web | null | worker_dispatched | 1 |
| mobo | web | ORACLE | ruling_issued | 1 |

BL first-appearance events with `phase in ('STEWARD','PLAN')`: **0**.
BL first-appearance events with `event_class == 'worker_result'`: **0**.
Exactly one BL first-appearance sits on a `worker_dispatched` record at all
(mobo/web, `phase == null`, therefore outside the plan's phase filter).

**Reading (b), bl_opened.** Only **22** records in the whole 1650-record corpus
carry a non-empty `bl_opened`, and **0** of them have
`phase in ('STEWARD','PLAN')`. On mobo they are `uncertainty_opened` (6 records,
8 ids) and `plan_written` (8 records, 9 ids), all with `phase == null`; on anvil
they are the 8 `backlog_item_present` records the anvil extraction emitted while
reading `docs/BACKLOG.md`, which are inventory records, not dispatch records.
Full listing in §2, STEP 4. Under mapping.md's own anvil rule the anvil
`bl_opened` records are therefore structurally incapable of coinciding with a
dispatch.

---

## 6. Data-limit notes — how each limit bit these numbers

1. **"Completed vs re-entry not spelled out" (the plan's own warning).** Bit
   hardest on anvil: no `worker_result` exists on any STEWARD/PLAN-phase anvil
   record, so the plan-literal D1 leaves **both** anvil lanes with n=0. The D2
   bridge recovers anvil/local (n=4) at the cost of dropping the phase filter;
   nothing recovers anvil/web.
2. **anvil/web has no machine driver log.** Zero `worker_result` records of any
   kind. anvil/web is UNREPORTABLE under D1, D2 and D3. The confirm arm's
   four-lane requirement has no anvil/web number to test, under any reading.
3. **`phase` is sparse.** Only 544 of 1650 records carry a non-null `phase`
   (1106 null: 797 anvil, 309 mobo). Every `bl_opened` record on mobo and every
   mobo BL first-appearance record has `phase == null`, so the plan's
   `phase in ('STEWARD','PLAN')` filter and the BL-opening evidence are
   **disjoint by construction** on mobo. This is the single largest driver of
   the zero numerators, and it is a coverage artefact of the `phase` field, not
   evidence that stewards filed no backlog items.
4. **Id coverage ~34%** (preflight-calibration.md): only 560 of 1650 records
   carry any id at all; the recorded tier is nearly id-blind. All 12 D1
   completions and all 4 D2 completions carry `ids_referenced` that is empty or
   ESC/R-family only — the two mobo/web completions carry `mobo:web:ESC-68` and
   `mobo:web:R1003`, no BL. A `worker_result` record is a one-line
   `WORKER_RESULT id=... exit=... commits=...` string; it structurally cannot
   carry the BL ids its worker filed.
5. **anvil id scoping restarts per (lane, round)** (harness module doc, anvil
   coverage.md §3c). A BL id reused in a later anvil round counts as a *new*
   scoped key and so as a new first-appearance. This inflates the anvil
   lane-level (a) totals in the relaxed reading (anvil/web 25, anvil/local 7)
   relative to a per-lane-deduplicated count. It does not affect the headline
   numbers, which are 0.
6. **anvil round "final" == 3.6.** Checked explicitly for the anvil/local D2
   denominator; no double counting (see §4).
7. **Tier drift (+194 s / +228 s / +5841 s ledger-vs-machine on the three mobo
   runs)** and the **493 null `timestamp_utc`** anvil records feed the
   intermediate's `effective_ts` interpolation (125 of 549 first-seen entries are
   `interpolated`, 424 `direct`). Since no dispatch event is a BL first-seen
   under any ordering, no re-ordering of the interpolated events moves the
   headline numerators off 0 — but the relaxed lane-level (a) totals do depend on
   the ordering rule, quoted verbatim in §2.
8. **Evidence-channel lanes excluded.** mobo `ledger-local` (78 records, 1 with
   phase in STEWARD/PLAN), `ledger-web` (67, 0) and `runner` (7, 0) are dropped:
   they are the ledger-branch copy of the run lanes and the CI runner channel,
   not experiment lanes (mobo coverage.md; the harness `_MOBO_LANE_PAIR` table
   routes their id references into the paired run lane's id space). 152 records
   dropped in total. Note that 5 BL first-appearances land on ledger-* lanes
   (`finding_logged`); they are excluded from the lane-level (a) totals above.

### Surviving n per group

| definition | mobo/local | mobo/web | anvil/local | anvil/web | pooled |
|---|---:|---:|---:|---:|---:|
| D1 (plan-literal) | 10 | 2 | 0 | 0 | 12 |
| D2 (role bridge) | 0 | 0 | 4 | 0 | 4 |
| D3 (hybrid) | 10 | 2 | 4 | 0 | 16 |
| D0 (dispatches issued) | 11 | 8 | 6 | 6 | 31 |

### Harness gaps noted (not patched)

The harness has no accessor for `phase`, `event_class`, `event_subclass`,
`worker_role`, `exit_code` or `bl_opened`; those were read downstream of
`harness.load()` in this query's own code, as the contract directs. All id
access went through `harness.ids_for()`; `ids_referenced` was never read raw.
