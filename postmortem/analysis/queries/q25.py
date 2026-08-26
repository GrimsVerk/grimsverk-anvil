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
