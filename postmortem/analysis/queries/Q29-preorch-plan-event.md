# Q29 — New-BL count on the plan-producing event preceding ORCHESTRATE, against all plan-producing events

**Query id:** Q29  **Serves:** H037 (AGENT-OPUS H6)
**Harness:** `harness.py` `HARNESS_VERSION = 1.0.1-frozen-20260826`
**Shared intermediate reused (not rebuilt):** `queries/cluster-firstseen-intermediate.json`
(549 distinct scoped keys, built by `cluster_firstseen.py` on the same harness version)
**Scripts:** `postmortem/analysis/queries/q29.py` -> `postmortem/analysis/queries/q29-raw-output.txt`

No verdicts below. Numbers and provenance only.

---

## 0. Headline facts

**`files_touched` is NULL on all 1034 anvil records** (mobo: 0 of 616 null).
The plan's selection rule for the target event — *"the last event before
iteration 13 with a `files_touched` entry under `docs/plans/`"* — therefore
selects **zero** events in `(repo=anvil, lane=web, round=3.2)`, and the
`docs/BACKLOG.md`-membership test on that event is **untestable as specified**.
Per the plan's own instruction this is reported as such, not inferred from the
ledger's wording.

Two substitute identification rules were run instead (both stated, neither
preferred here):

| identification rule | selected event | ts | iteration | new-BL reading A (`bl_opened`) | new-BL reading B (first-seen) |
|---|---|---|---|---|---|
| last `phase=='PLAN'` before the ORCHESTRATE | `web:0807` | 2026-08-20T09:38:34Z | 9 | **0** | **0** |
| last `phase in ('PLAN','STEWARD')` before the ORCHESTRATE (= "immediately preceding") | `web:0815` | 2026-08-20T10:19:00Z | 13 | **0** | **0** |
| last event of ANY class strictly before the first `iteration==13` event | `web:0814` (ORACLE) | 2026-08-20T10:10:37Z | 12 | **0** | **0** |

The ORCHESTRATE itself: `event_id=web:0816`, `anvil / web / round 3.2`,
`2026-08-20T10:24:29Z`, `file_index=1431`, `iteration=null`,
`evidence_tier=reconstructed`, `files_touched=null`. It is the only
`phase=='ORCHESTRATE'` record in the corpus.

**Structural fact about reading A.** `bl_opened` is non-empty on only 22 of
1650 records, and on anvil it is carried **only** by
`event_class=='other' / event_subclass=='backlog_item_present'` rows (8 of
them), per `bl_derivation`:

> anvil: `event_class=='backlog_item_present'` AND notes begin 'filed during
> the experiment' ...

No anvil `phase==PLAN` or `phase==STEWARD` record is a `backlog_item_present`
record, so **reading A is identically 0 on every anvil plan-producing event by
construction of the field**, not as an empirical finding. Reading B (first-seen
via the shared intermediate) is the only reading that can distinguish anvil
plan-producing events from one another.

## 1. Zero-count distribution over plan-producing events, corpus-wide

Definitions are mechanical and stated; `files_touched` and `event_class ==
'plan_written'` exist only on mobo, `phase` PLAN/STEWARD only meaningfully on
anvil (anvil has **no** `plan_written` event_class at all).

| definition | n | zero new-BL, reading A | zero new-BL, reading B |
|---|---|---|---|
| M1 mobo `files_touched` contains `docs/plans/` | 26 | 18 (69.2%) | 17 (65.4%) |
| M2 mobo `event_class=='plan_written'` | 19 | 11 (57.9%) | 10 (52.6%) |
| M3 mobo M1 OR M2 | 32 | 24 (75.0%) | 23 (71.9%) |
| A1 anvil `phase=='PLAN'` | 11 | 11 (100%) | 11 (100%) |
| A2 anvil `phase in ('PLAN','STEWARD')` | 46 | 46 (100%) | 46 (100%) |
| **U1 = M3 OR A1** (corpus-wide, narrow anvil) | **43** | **35 (81.4%)** | **34 (79.1%)** |
| **U2 = M3 OR A2** (corpus-wide, wide anvil) | **78** | **70 (89.7%)** | **69 (88.5%)** |

Zero-count by lane:

| definition | reading | zero-count by repo:lane |
|---|---|---|
| U1 | A | mobo:local 10, mobo:web 14, anvil:web 11 |
| U1 | B | mobo:local 11, mobo:web 12, anvil:web 11 |
| U2 | A | mobo:local 10, mobo:web 14, anvil:local 21, anvil:web 25 |
| U2 | B | mobo:local 11, mobo:web 12, anvil:local 21, anvil:web 25 |

New-BL count histograms (reading B): U1/U2 `{0: 34/69, 1: 2, 2: 4, 4: 3}`.
Reading A: `{0: 35/70, 1: 7, 2: 1}`.

Excluding the anvil-web-3.2 pre-ORCHESTRATE events each definition itself
selects ("all OTHER plan-producing events"):

| definition | reading | others n | >=1 new BL | zero |
|---|---|---|---|---|
| U1 | A | 41 | 8 (19.5%) | 33 (80.5%) |
| U1 | B | 41 | 9 (22.0%) | 32 (78.0%) |
| U2 | A | 71 | 8 (11.3%) | 63 (88.7%) |
| U2 | B | 71 | 9 (12.7%) | 62 (87.3%) |

`docs/BACKLOG.md` also present in `files_touched` (mobo subset only, the only
subset where the field exists): 16 of 32 under M3.

## 2. Identification ambiguities (stated, not resolved)

1. **`files_touched` null on anvil (1034/1034).** The plan's literal selector
   cannot run on the target lane. Reported as untestable per the plan's own
   instruction.
2. **No `plan_written` class on anvil.** Anvil's `event_class` vocabulary
   contains no plan-writing class; the closest mechanical proxies are
   `phase=='PLAN'` (11 corpus-wide) and `phase in ('PLAN','STEWARD')` (46).
   Both are reported; neither is asserted to be the plan's intent.
3. **"Immediately preceding" is ambiguous.** Under `phase=='PLAN'` the answer
   is `web:0807` (iteration 9, 45 min before the ORCHESTRATE); under
   `phase in ('PLAN','STEWARD')` it is `web:0815` (iteration 13, 5 min before).
   Both give 0 under both readings.
4. **"Last event before iteration 13"** — the only `iteration==13` event in the
   window is `web:0815` itself; the last event strictly before it is
   `web:0814`, an ORACLE phase_entered, which no plan-producing definition
   selects.
5. **Prose-derived plan artefacts are NOT counted.** In the ledger's wording
   the actual plan files land on `event_subclass=='run_event'` "push + open"
   rows (e.g. `web:0795` PR #16 `docs/plans/oracle/anvil-convert-mvp.md`,
   `web:0813` the `anvil-convert-batch` plan). Several of those DO carry a
   first-seen BL (`web:0795` -> BL-6, `web:0804` -> BL-7, `web:0813` -> BL-9;
   reading B = 1 each). They are listed in the DIAGNOSTIC section of the raw
   output and excluded from every counted definition, because the plan's
   data-limit line explicitly forbids inferring the target from ledger prose.
   Including them would change the answer for the target window.
6. **Reading A is structurally zero on anvil** (see section 0) — an anvil
   zero under reading A carries no information.

## 3. Full query code

```python
"""q29.py — Q29 / H037.

New-BL count on the plan-producing event preceding the anvil web 3.2
ORCHESTRATE (2026-08-20T10:24:29Z), against every plan-producing event
corpus-wide.

Frozen harness only (harness.py 1.0.1-frozen-20260826). Ids read ONLY via
harness.ids_for(). First-seen reuses the shared intermediate
cluster-firstseen-intermediate.json (NOT rebuilt here).

Two readings of "new BL id filed by event E":
  READING A (bl_opened): len(E["bl_opened"]).
  READING B (first-seen): number of BL-family scoped keys in
      harness.ids_for(E) whose first-seen entry in the shared intermediate
      has file_index == E's own file_index.
"""

import json
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(_HERE.parent))

import harness  # noqa: E402

FS_PATH = _HERE / "cluster-firstseen-intermediate.json"
LINES = []


def p(*a):
    line = " ".join(str(x) for x in a)
    LINES.append(line)
    print(line)


rows = harness.load()
for i, r in enumerate(rows):
    r["_fi"] = i

fs_doc = json.loads(FS_PATH.read_text(encoding="utf-8"))
FIRST_SEEN = fs_doc["first_seen"]
p("intermediate: cluster-firstseen-intermediate.json harness_version="
  f"{fs_doc['meta']['harness_version']} distinct_scoped_keys="
  f"{fs_doc['meta']['distinct_scoped_keys']}")
p(f"harness_version(this run)={harness.HARNESS_VERSION} n_records={len(rows)}")
p("")


def bl_keys(rec):
    """BL-family scoped keys referenced by rec, via harness.ids_for_detailed()."""
    return [(k, ident) for k, ident, fam, _src in harness.ids_for_detailed(rec)
            if (fam or "").upper() == "BL"]


def reading_a(rec):
    return list(rec.get("bl_opened") or [])


def reading_b(rec):
    new = []
    for k, ident in bl_keys(rec):
        e = FIRST_SEEN.get(k)
        if e is not None and e["file_index"] == rec["_fi"]:
            new.append(k)
    return new


# ---------------------------------------------------------------- field facts
p("=== FIELD FACTS ===")
n_anvil = sum(1 for r in rows if r["repo"] == "anvil")
n_mobo = sum(1 for r in rows if r["repo"] == "mobo")
ft_null_anvil = sum(1 for r in rows
                    if r["repo"] == "anvil" and r.get("files_touched") is None)
ft_null_mobo = sum(1 for r in rows
                   if r["repo"] == "mobo" and r.get("files_touched") is None)
p(f"records: mobo={n_mobo} anvil={n_anvil} total={len(rows)}")
p(f"files_touched IS NULL: anvil={ft_null_anvil}/{n_anvil} "
  f"mobo={ft_null_mobo}/{n_mobo}")
harness.provenance(n_anvil, ft_null_anvil,
                   "anvil records with files_touched NULL (field is mobo-only)")
bl_nonempty = [r for r in rows if r.get("bl_opened")]
p(f"records with non-empty bl_opened: {len(bl_nonempty)} "
  f"(mobo={sum(1 for r in bl_nonempty if r['repo']=='mobo')}, "
  f"anvil={sum(1 for r in bl_nonempty if r['repo']=='anvil')})")
p("bl_opened carriers by event_class/subclass: " + json.dumps(
    {f"{r['repo']}:{r['event_class']}/{r['event_subclass']}": 1 for r in bl_nonempty}
    and __import__("collections").Counter(
        f"{r['repo']}:{r['event_class']}/{r['event_subclass']}" for r in bl_nonempty)))
p("")

# ------------------------------------------------- (a) target lane, round 3.2
p("=== TARGET WINDOW: repo=anvil lane=web round=3.2 ===")
lane32 = [r for r in rows
          if r["repo"] == "anvil" and r["lane"] == "web" and r.get("round") == "3.2"]
harness.provenance(rows, lane32, "repo==anvil AND lane==web AND round=='3.2'")
p(f"n(anvil web 3.2) = {len(lane32)}")
tiers = __import__("collections").Counter(r["evidence_tier"] for r in lane32)
p(f"evidence_tier in window: {dict(tiers)}")
orch = [r for r in lane32 if r.get("phase") == "ORCHESTRATE"]
p(f"ORCHESTRATE events in window: {len(orch)}")
for r in orch:
    p(f"  ORCHESTRATE event_id={r['event_id']} ts={r['timestamp_utc']} "
      f"file_index={r['_fi']} iteration={r.get('iteration')} "
      f"tier={r['evidence_tier']} files_touched={r.get('files_touched')}")
orch_fi = orch[0]["_fi"]

p("")
p("-- events with a non-null iteration in the window (ordered by file_index) --")
for r in lane32:
    if r.get("iteration") is not None:
        p(f"  fi={r['_fi']} {r['event_id']} it={r['iteration']} "
          f"phase={r.get('phase')} ts={r['timestamp_utc']}")

p("")
p("-- all window events BEFORE the ORCHESTRATE, in file order --")
p("   fi | event_id | ts | it | phase | class/subclass | BL ids | new-BL(A) | new-BL(B)")
before = [r for r in lane32 if r["_fi"] < orch_fi]
harness.provenance(lane32, before, "anvil web 3.2 events at file_index < ORCHESTRATE")
for r in before:
    blk = [ident for _k, ident in bl_keys(r)]
    p(f"   {r['_fi']} | {r['event_id']} | {r['timestamp_utc']} | "
      f"{r.get('iteration')} | {r.get('phase')} | "
      f"{r['event_class']}/{r['event_subclass']} | {blk} | "
      f"{len(reading_a(r))} | {len(reading_b(r))}")

p("")
p("-- candidate 'plan-producing' events in the window (each candidate rule) --")
cand = {}
cand["phase==PLAN"] = [r for r in before if r.get("phase") == "PLAN"]
cand["phase in (PLAN,STEWARD)"] = [r for r in before
                                   if r.get("phase") in ("PLAN", "STEWARD")]
cand["event_class==plan_written"] = [r for r in before
                                     if r["event_class"] == "plan_written"]
cand["files_touched under docs/plans/"] = [
    r for r in before
    if any("docs/plans/" in f for f in (r.get("files_touched") or []))]
for name, lst in cand.items():
    p(f"   rule {name!r}: n={len(lst)} -> "
      f"{[(r['event_id'], r.get('iteration')) for r in lst]}")

p("")
p("-- the two readings of 'the plan-producing event preceding ORCHESTRATE' --")
plan_phase_before = cand["phase==PLAN"]
last_plan_phase = plan_phase_before[-1] if plan_phase_before else None
steward_or_plan = cand["phase in (PLAN,STEWARD)"]
immediately_preceding = steward_or_plan[-1] if steward_or_plan else None
for label, r in (("last phase==PLAN before ORCHESTRATE", last_plan_phase),
                 ("last phase in (PLAN,STEWARD) before ORCHESTRATE",
                  immediately_preceding)):
    if r is None:
        p(f"   {label}: NONE")
        continue
    p(f"   {label}: {r['event_id']} fi={r['_fi']} ts={r['timestamp_utc']} "
      f"it={r.get('iteration')} tier={r['evidence_tier']} "
      f"files_touched={r.get('files_touched')} bl_opened={r.get('bl_opened')} "
      f"ids={harness.ids_for(r)}")
    p(f"      READING A (bl_opened) new-BL = {len(reading_a(r))} {reading_a(r)}")
    p(f"      READING B (first-seen) new-BL = {len(reading_b(r))} {reading_b(r)}")

# the last event before iteration 13, per the plan's literal wording, among
# window events that carry an iteration
it13 = [r for r in lane32 if r.get("iteration") == 13]
p("")
p(f"   events with iteration==13 in window: "
  f"{[(r['event_id'], r.get('phase')) for r in it13]}")
if it13:
    cut = min(r["_fi"] for r in it13)
    prior = [r for r in lane32 if r["_fi"] < cut]
    harness.provenance(lane32, prior,
                       "anvil web 3.2 events strictly before the first iteration==13 event")
    p(f"   last event strictly before iteration 13 (file order): "
      f"{prior[-1]['event_id']} fi={prior[-1]['_fi']} ts={prior[-1]['timestamp_utc']}")
    lp = prior[-1]
    p(f"      class/subclass={lp['event_class']}/{lp['event_subclass']} "
      f"files_touched={lp.get('files_touched')} bl_opened={lp.get('bl_opened')}")
    p(f"      READING A new-BL = {len(reading_a(lp))} {reading_a(lp)}")
    p(f"      READING B new-BL = {len(reading_b(lp))} {reading_b(lp)}")
    p("   NOTE: no event before iteration 13 can be selected by "
      "'files_touched under docs/plans/' — files_touched is NULL on all "
      f"{ft_null_anvil} anvil records.")

# ------------------------------------------- comparison population, corpus-wide
p("")
p("=== COMPARISON POPULATION: plan-producing events corpus-wide ===")

DEFS = {
    # mobo-only definitions (files_touched is mobo-only)
    "M1 mobo files_touched contains 'docs/plans/'": lambda r: (
        r["repo"] == "mobo"
        and any("docs/plans/" in f for f in (r.get("files_touched") or []))),
    "M2 mobo event_class=='plan_written'": lambda r: (
        r["repo"] == "mobo" and r["event_class"] == "plan_written"),
    "M3 mobo M1 OR M2": lambda r: (
        r["repo"] == "mobo"
        and (r["event_class"] == "plan_written"
             or any("docs/plans/" in f for f in (r.get("files_touched") or [])))),
    # anvil definitions (no plan_written class exists on anvil; no files_touched)
    "A1 anvil phase=='PLAN'": lambda r: (
        r["repo"] == "anvil" and r.get("phase") == "PLAN"),
    "A2 anvil phase in ('PLAN','STEWARD')": lambda r: (
        r["repo"] == "anvil" and r.get("phase") in ("PLAN", "STEWARD")),
    # corpus-wide unions used for the H037 comparison
    "U1 = M3 OR A1": lambda r: (
        (r["repo"] == "mobo"
         and (r["event_class"] == "plan_written"
              or any("docs/plans/" in f for f in (r.get("files_touched") or []))))
        or (r["repo"] == "anvil" and r.get("phase") == "PLAN")),
    "U2 = M3 OR A2": lambda r: (
        (r["repo"] == "mobo"
         and (r["event_class"] == "plan_written"
              or any("docs/plans/" in f for f in (r.get("files_touched") or []))))
        or (r["repo"] == "anvil" and r.get("phase") in ("PLAN", "STEWARD"))),
}

Counter = __import__("collections").Counter
summary = {}
for name, pred in DEFS.items():
    pop = [r for r in rows if pred(r)]
    harness.provenance(rows, pop, f"plan-producing definition {name}")
    za = [r for r in pop if len(reading_a(r)) == 0]
    zb = [r for r in pop if len(reading_b(r)) == 0]
    p("")
    p(f"-- {name}: n={len(pop)}")
    p(f"   lanes: {dict(Counter(r['repo'] + ':' + r['lane'] for r in pop))}")
    p(f"   tiers: {dict(Counter(r['evidence_tier'] for r in pop))}")
    p(f"   READING A (bl_opened): zero-new-BL = {len(za)}/{len(pop)} "
      f"({0 if not pop else 100.0*len(za)/len(pop):.1f}%); "
      f">=1 new BL = {len(pop)-len(za)}")
    p(f"   READING A zero-count by lane: "
      f"{dict(Counter(r['repo'] + ':' + r['lane'] for r in za))}")
    p(f"   READING B (first-seen): zero-new-BL = {len(zb)}/{len(pop)} "
      f"({0 if not pop else 100.0*len(zb)/len(pop):.1f}%); "
      f">=1 new BL = {len(pop)-len(zb)}")
    p(f"   READING B zero-count by lane: "
      f"{dict(Counter(r['repo'] + ':' + r['lane'] for r in zb))}")
    p(f"   READING B new-BL count histogram: "
      f"{dict(sorted(Counter(len(reading_b(r)) for r in pop).items()))}")
    p(f"   READING A new-BL count histogram: "
      f"{dict(sorted(Counter(len(reading_a(r)) for r in pop).items()))}")
    # docs/BACKLOG.md co-touch test (mobo only — field is mobo-only)
    mobo_pop = [r for r in pop if r["repo"] == "mobo"]
    with_backlog = [r for r in mobo_pop
                    if any(f.endswith("docs/BACKLOG.md")
                           for f in (r.get("files_touched") or []))]
    p(f"   docs/BACKLOG.md also in files_touched (mobo subset only): "
      f"{len(with_backlog)}/{len(mobo_pop)}")
    summary[name] = (len(pop), len(za), len(zb))

p("")
p("=== PER-EVENT TABLE: union U2 (widest plan-producing definition) ===")
p("   repo:lane:round | event_id | ts | it | phase | class | A | B | BL ids")
u2 = [r for r in rows if DEFS["U2 = M3 OR A2"](r)]
for r in u2:
    mark = "  <== TARGET-CANDIDATE" if (
        r["repo"] == "anvil" and r["lane"] == "web" and r.get("round") == "3.2"
        and r["_fi"] < orch_fi) else ""
    p(f"   {r['repo']}:{r['lane']}:{r.get('round')} | {r['event_id']} | "
      f"{r['timestamp_utc']} | {r.get('iteration')} | {r.get('phase')} | "
      f"{r['event_class']} | {len(reading_a(r))} | {len(reading_b(r))} | "
      f"{[i for _k, i in bl_keys(r)]}{mark}")

p("")
p("=== DIAGNOSTIC (PROSE-DERIVED — NOT USED TO SELECT THE TARGET) ===")
p("The plan's data-limit line forbids inferring the target event from the")
p("ledger's wording. The rows below are listed only so the ambiguity is")
p("visible: anvil web 3.2 events before the ORCHESTRATE whose `raw` text")
p("mentions a plan artefact. They are NOT counted in any definition above.")
prose = [r for r in before
         if "plan" in (r.get("raw") or "").lower()]
harness.provenance(before, prose,
                   "DIAGNOSTIC ONLY: anvil web 3.2 pre-ORCHESTRATE events whose raw text contains 'plan'")
for r in prose:
    p(f"   fi={r['_fi']} {r['event_id']} ts={r['timestamp_utc']} "
      f"it={r.get('iteration')} phase={r.get('phase')} "
      f"class={r['event_class']}/{r['event_subclass']} "
      f"A={len(reading_a(r))} B={len(reading_b(r))} "
      f"BL={[i for _k, i in bl_keys(r)]}")
    p(f"      raw: {(r.get('raw') or '')[:200]}")

p("")
p("=== 'ALL OTHER PLAN-PRODUCING EVENTS' (target candidates excluded) ===")
p("Target candidates excluded = the anvil web 3.2 pre-ORCHESTRATE events that")
p("each definition itself selects.")
for defname in ("U1 = M3 OR A1", "U2 = M3 OR A2"):
    pred = DEFS[defname]
    pop = [r for r in rows if pred(r)]
    tgt = [r for r in pop if r["repo"] == "anvil" and r["lane"] == "web"
           and r.get("round") == "3.2" and r["_fi"] < orch_fi]
    others = [r for r in pop if r not in tgt]
    harness.provenance(pop, others,
                       f"{defname}: excluded anvil web 3.2 pre-ORCHESTRATE target candidates")
    for label, fn in (("A", reading_a), ("B", reading_b)):
        ge1 = sum(1 for r in others if len(fn(r)) >= 1)
        p(f"   {defname} READING {label}: others n={len(others)}, "
          f">=1 new BL = {ge1} ({100.0*ge1/len(others):.1f}%), "
          f"zero = {len(others)-ge1} ({100.0*(len(others)-ge1)/len(others):.1f}%)")

p("")
p("=== SUMMARY TABLE (definition -> n, zeroA, zeroB) ===")
for k, v in summary.items():
    p(f"   {k}: n={v[0]} zeroA={v[1]} zeroB={v[2]}")

p("")
p("=== PROVENANCE ===")
p(harness.dump_provenance())

(_HERE / "q29-raw-output.txt").write_text("\n".join(LINES) + "\n", encoding="utf-8")
```

## 4. Raw output, verbatim

```text
intermediate: cluster-firstseen-intermediate.json harness_version=1.0.1-frozen-20260826 distinct_scoped_keys=549
harness_version(this run)=1.0.1-frozen-20260826 n_records=1650

=== FIELD FACTS ===
records: mobo=616 anvil=1034 total=1650
files_touched IS NULL: anvil=1034/1034 mobo=0/616
records with non-empty bl_opened: 22 (mobo=14, anvil=8)
bl_opened carriers by event_class/subclass: {"mobo:uncertainty_opened/uncertainty_opened": 6, "mobo:plan_written/plan_written": 8, "anvil:other/backlog_item_present": 8}

=== TARGET WINDOW: repo=anvil lane=web round=3.2 ===
n(anvil web 3.2) = 53
evidence_tier in window: {'reconstructed': 53}
ORCHESTRATE events in window: 1
  ORCHESTRATE event_id=web:0816 ts=2026-08-20T10:24:29Z file_index=1431 iteration=None tier=reconstructed files_touched=None

-- events with a non-null iteration in the window (ordered by file_index) --
  fi=1397 web:0782 it=1 phase=ORACLE ts=2026-08-20T08:10:13Z
  fi=1402 web:0787 it=2 phase=STEWARD ts=2026-08-20T08:21:52Z
  fi=1406 web:0791 it=3 phase=ORACLE ts=2026-08-20T08:29:09Z
  fi=1408 web:0793 it=4 phase=STEWARD ts=2026-08-20T08:35:55Z
  fi=1411 web:0796 it=5 phase=ORACLE ts=2026-08-20T08:51:27Z
  fi=1412 web:0797 it=5 phase=ORACLE ts=2026-08-20T08:52:12Z
  fi=1415 web:0800 it=6 phase=STEWARD ts=2026-08-20T09:01:07Z
  fi=1418 web:0803 it=7 phase=PLAN ts=2026-08-20T09:10:02Z
  fi=1421 web:0806 it=8 phase=ORACLE ts=2026-08-20T09:25:46Z
  fi=1422 web:0807 it=9 phase=PLAN ts=2026-08-20T09:38:34Z
  fi=1425 web:0810 it=10 phase=ORACLE ts=2026-08-20T09:47:00Z
  fi=1426 web:0811 it=10 phase=ORACLE ts=2026-08-20T09:47:55Z
  fi=1427 web:0812 it=11 phase=STEWARD ts=2026-08-20T09:56:00Z
  fi=1429 web:0814 it=12 phase=ORACLE ts=2026-08-20T10:10:37Z
  fi=1430 web:0815 it=13 phase=STEWARD ts=2026-08-20T10:19:00Z

-- all window events BEFORE the ORCHESTRATE, in file order --
   fi | event_id | ts | it | phase | class/subclass | BL ids | new-BL(A) | new-BL(B)
   1393 | web:0778 | 2026-08-20T08:05:36Z | None | None | operator_action/setup_step | [] | 0 | 0
   1394 | web:0779 | 2026-08-20T08:06:08Z | None | None | operator_action/setup_step | [] | 0 | 0
   1395 | web:0780 | 2026-08-20T08:06:34Z | None | None | operator_action/setup_step | [] | 0 | 0
   1396 | web:0781 | 2026-08-20T08:09:54Z | None | SETUP | other/phase_entered | [] | 0 | 0
   1397 | web:0782 | 2026-08-20T08:10:13Z | 1 | ORACLE | other/phase_entered | ['BL-3', 'BL-4'] | 0 | 2
   1398 | web:0783 | 2026-08-20T08:10:23Z | None | None | other/run_event | ['BL-3', 'BL-4'] | 0 | 0
   1399 | web:0784 | 2026-08-20T08:16:59Z | None | None | other/run_event | [] | 0 | 0
   1400 | web:0785 | 2026-08-20T08:19:02Z | None | None | other/run_event | [] | 0 | 0
   1401 | web:0786 | 2026-08-20T08:19:05Z | None | None | other/run_event | [] | 0 | 0
   1402 | web:0787 | 2026-08-20T08:21:52Z | 2 | STEWARD | other/phase_entered | [] | 0 | 0
   1403 | web:0788 | 2026-08-20T08:22:08Z | None | None | other/run_event | [] | 0 | 0
   1404 | web:0789 | 2026-08-20T08:25:24Z | None | None | other/run_event | [] | 0 | 0
   1405 | web:0790 | 2026-08-20T08:27:02Z | None | None | other/run_event | [] | 0 | 0
   1406 | web:0791 | 2026-08-20T08:29:09Z | 3 | ORACLE | other/phase_entered | ['BL-5'] | 0 | 1
   1407 | web:0792 | 2026-08-20T08:32:44Z | None | None | other/run_event | ['BL-5'] | 0 | 0
   1408 | web:0793 | 2026-08-20T08:35:55Z | 4 | STEWARD | other/phase_entered | [] | 0 | 0
   1409 | web:0794 | 2026-08-20T08:36:09Z | None | None | other/run_event | [] | 0 | 0
   1410 | web:0795 | 2026-08-20T08:46:44Z | None | None | other/run_event | ['BL-6'] | 0 | 1
   1411 | web:0796 | 2026-08-20T08:51:27Z | 5 | ORACLE | other/phase_entered | ['BL-6'] | 0 | 0
   1412 | web:0797 | 2026-08-20T08:52:12Z | 5 | ORACLE | other/phase_entered | ['BL-6'] | 0 | 0
   1413 | web:0798 | 2026-08-20T08:57:31Z | None | None | other/run_event | [] | 0 | 0
   1414 | web:0799 | 2026-08-20T09:00:00Z | None | None | other/run_event | [] | 0 | 0
   1415 | web:0800 | 2026-08-20T09:01:07Z | 6 | STEWARD | other/phase_entered | [] | 0 | 0
   1416 | web:0801 | 2026-08-20T09:06:12Z | None | None | other/run_event | [] | 0 | 0
   1417 | web:0802 | 2026-08-20T09:09:00Z | None | None | other/run_event | [] | 0 | 0
   1418 | web:0803 | 2026-08-20T09:10:02Z | 7 | PLAN | other/phase_entered | [] | 0 | 0
   1419 | web:0804 | 2026-08-20T09:21:19Z | None | None | other/run_event | ['BL-7'] | 0 | 1
   1420 | web:0805 | 2026-08-20T09:25:00Z | None | None | other/run_event | [] | 0 | 0
   1421 | web:0806 | 2026-08-20T09:25:46Z | 8 | ORACLE | other/phase_entered | ['BL-7'] | 0 | 0
   1422 | web:0807 | 2026-08-20T09:38:34Z | 9 | PLAN | other/phase_entered | [] | 0 | 0
   1423 | web:0808 | 2026-08-20T09:43:51Z | None | None | other/run_event | ['BL-8'] | 0 | 1
   1424 | web:0809 | 2026-08-20T09:47:00Z | None | None | other/run_event | [] | 0 | 0
   1425 | web:0810 | 2026-08-20T09:47:00Z | 10 | ORACLE | other/phase_entered | ['BL-8'] | 0 | 0
   1426 | web:0811 | 2026-08-20T09:47:55Z | 10 | ORACLE | other/phase_entered | ['BL-8'] | 0 | 0
   1427 | web:0812 | 2026-08-20T09:56:00Z | 11 | STEWARD | other/phase_entered | [] | 0 | 0
   1428 | web:0813 | 2026-08-20T10:06:39Z | None | None | other/run_event | ['BL-9'] | 0 | 1
   1429 | web:0814 | 2026-08-20T10:10:37Z | 12 | ORACLE | other/phase_entered | ['BL-9'] | 0 | 0
   1430 | web:0815 | 2026-08-20T10:19:00Z | 13 | STEWARD | other/phase_entered | [] | 0 | 0

-- candidate 'plan-producing' events in the window (each candidate rule) --
   rule 'phase==PLAN': n=2 -> [('web:0803', 7), ('web:0807', 9)]
   rule 'phase in (PLAN,STEWARD)': n=7 -> [('web:0787', 2), ('web:0793', 4), ('web:0800', 6), ('web:0803', 7), ('web:0807', 9), ('web:0812', 11), ('web:0815', 13)]
   rule 'event_class==plan_written': n=0 -> []
   rule 'files_touched under docs/plans/': n=0 -> []

-- the two readings of 'the plan-producing event preceding ORCHESTRATE' --
   last phase==PLAN before ORCHESTRATE: web:0807 fi=1422 ts=2026-08-20T09:38:34Z it=9 tier=reconstructed files_touched=None bl_opened=[] ids=[]
      READING A (bl_opened) new-BL = 0 []
      READING B (first-seen) new-BL = 0 []
   last phase in (PLAN,STEWARD) before ORCHESTRATE: web:0815 fi=1430 ts=2026-08-20T10:19:00Z it=13 tier=reconstructed files_touched=None bl_opened=[] ids=['anvil:web:3.2:OD-8']
      READING A (bl_opened) new-BL = 0 []
      READING B (first-seen) new-BL = 0 []

   events with iteration==13 in window: [('web:0815', 'STEWARD')]
   last event strictly before iteration 13 (file order): web:0814 fi=1429 ts=2026-08-20T10:10:37Z
      class/subclass=other/phase_entered files_touched=None bl_opened=[]
      READING A new-BL = 0 []
      READING B new-BL = 0 []
   NOTE: no event before iteration 13 can be selected by 'files_touched under docs/plans/' — files_touched is NULL on all 1034 anvil records.

=== COMPARISON POPULATION: plan-producing events corpus-wide ===

-- M1 mobo files_touched contains 'docs/plans/': n=26
   lanes: {'mobo:local': 14, 'mobo:web': 12}
   tiers: {'derived': 26}
   READING A (bl_opened): zero-new-BL = 18/26 (69.2%); >=1 new BL = 8
   READING A zero-count by lane: {'mobo:local': 10, 'mobo:web': 8}
   READING B (first-seen): zero-new-BL = 17/26 (65.4%); >=1 new BL = 9
   READING B zero-count by lane: {'mobo:local': 11, 'mobo:web': 6}
   READING B new-BL count histogram: {0: 17, 1: 2, 2: 4, 4: 3}
   READING A new-BL count histogram: {0: 18, 1: 7, 2: 1}
   docs/BACKLOG.md also in files_touched (mobo subset only): 16/26

-- M2 mobo event_class=='plan_written': n=19
   lanes: {'mobo:local': 7, 'mobo:web': 12}
   tiers: {'derived': 13, 'reconstructed': 6}
   READING A (bl_opened): zero-new-BL = 11/19 (57.9%); >=1 new BL = 8
   READING A zero-count by lane: {'mobo:local': 3, 'mobo:web': 8}
   READING B (first-seen): zero-new-BL = 10/19 (52.6%); >=1 new BL = 9
   READING B zero-count by lane: {'mobo:local': 4, 'mobo:web': 6}
   READING B new-BL count histogram: {0: 10, 1: 2, 2: 4, 4: 3}
   READING A new-BL count histogram: {0: 11, 1: 7, 2: 1}
   docs/BACKLOG.md also in files_touched (mobo subset only): 8/19

-- M3 mobo M1 OR M2: n=32
   lanes: {'mobo:local': 14, 'mobo:web': 18}
   tiers: {'derived': 26, 'reconstructed': 6}
   READING A (bl_opened): zero-new-BL = 24/32 (75.0%); >=1 new BL = 8
   READING A zero-count by lane: {'mobo:local': 10, 'mobo:web': 14}
   READING B (first-seen): zero-new-BL = 23/32 (71.9%); >=1 new BL = 9
   READING B zero-count by lane: {'mobo:local': 11, 'mobo:web': 12}
   READING B new-BL count histogram: {0: 23, 1: 2, 2: 4, 4: 3}
   READING A new-BL count histogram: {0: 24, 1: 7, 2: 1}
   docs/BACKLOG.md also in files_touched (mobo subset only): 16/32

-- A1 anvil phase=='PLAN': n=11
   lanes: {'anvil:web': 11}
   tiers: {'reconstructed': 8, 'derived': 3}
   READING A (bl_opened): zero-new-BL = 11/11 (100.0%); >=1 new BL = 0
   READING A zero-count by lane: {'anvil:web': 11}
   READING B (first-seen): zero-new-BL = 11/11 (100.0%); >=1 new BL = 0
   READING B zero-count by lane: {'anvil:web': 11}
   READING B new-BL count histogram: {0: 11}
   READING A new-BL count histogram: {0: 11}
   docs/BACKLOG.md also in files_touched (mobo subset only): 0/0

-- A2 anvil phase in ('PLAN','STEWARD'): n=46
   lanes: {'anvil:local': 21, 'anvil:web': 25}
   tiers: {'reconstructed': 21, 'recorded': 13, 'derived': 12}
   READING A (bl_opened): zero-new-BL = 46/46 (100.0%); >=1 new BL = 0
   READING A zero-count by lane: {'anvil:local': 21, 'anvil:web': 25}
   READING B (first-seen): zero-new-BL = 46/46 (100.0%); >=1 new BL = 0
   READING B zero-count by lane: {'anvil:local': 21, 'anvil:web': 25}
   READING B new-BL count histogram: {0: 46}
   READING A new-BL count histogram: {0: 46}
   docs/BACKLOG.md also in files_touched (mobo subset only): 0/0

-- U1 = M3 OR A1: n=43
   lanes: {'mobo:local': 14, 'mobo:web': 18, 'anvil:web': 11}
   tiers: {'derived': 29, 'reconstructed': 14}
   READING A (bl_opened): zero-new-BL = 35/43 (81.4%); >=1 new BL = 8
   READING A zero-count by lane: {'mobo:local': 10, 'mobo:web': 14, 'anvil:web': 11}
   READING B (first-seen): zero-new-BL = 34/43 (79.1%); >=1 new BL = 9
   READING B zero-count by lane: {'mobo:local': 11, 'mobo:web': 12, 'anvil:web': 11}
   READING B new-BL count histogram: {0: 34, 1: 2, 2: 4, 4: 3}
   READING A new-BL count histogram: {0: 35, 1: 7, 2: 1}
   docs/BACKLOG.md also in files_touched (mobo subset only): 16/32

-- U2 = M3 OR A2: n=78
   lanes: {'mobo:local': 14, 'mobo:web': 18, 'anvil:local': 21, 'anvil:web': 25}
   tiers: {'derived': 38, 'reconstructed': 27, 'recorded': 13}
   READING A (bl_opened): zero-new-BL = 70/78 (89.7%); >=1 new BL = 8
   READING A zero-count by lane: {'mobo:local': 10, 'mobo:web': 14, 'anvil:local': 21, 'anvil:web': 25}
   READING B (first-seen): zero-new-BL = 69/78 (88.5%); >=1 new BL = 9
   READING B zero-count by lane: {'mobo:local': 11, 'mobo:web': 12, 'anvil:local': 21, 'anvil:web': 25}
   READING B new-BL count histogram: {0: 69, 1: 2, 2: 4, 4: 3}
   READING A new-BL count histogram: {0: 70, 1: 7, 2: 1}
   docs/BACKLOG.md also in files_touched (mobo subset only): 16/32

=== PER-EVENT TABLE: union U2 (widest plan-producing definition) ===
   repo:lane:round | event_id | ts | it | phase | class | A | B | BL ids
   mobo:local:None | local-0059 | 2026-08-20T10:36:59Z | None | None | plan_written | 1 | 0 | ['BL-16', 'BL-17', 'BL-8']
   mobo:local:None | local-0067 | 2026-08-20T10:39:35Z | None | None | pr_merged | 0 | 0 | ['BL-16', 'BL-17', 'BL-8']
   mobo:local:None | local-0087 | 2026-08-20T10:58:38Z | None | None | plan_written | 1 | 1 | ['BL-18', 'BL-9']
   mobo:local:None | local-0093 | 2026-08-20T11:01:39Z | None | None | pr_merged | 0 | 0 | ['BL-18', 'BL-9']
   mobo:local:None | local-0116 | 2026-08-20T11:35:23Z | None | None | plan_written | 0 | 0 | ['BL-11']
   mobo:local:None | local-0124 | 2026-08-20T11:38:50Z | None | None | pr_merged | 0 | 0 | ['BL-11']
   mobo:local:None | local-0130 | 2026-08-20T11:50:11Z | None | None | plan_written | 0 | 0 | ['BL-1', 'BL-7']
   mobo:local:None | local-0138 | 2026-08-20T11:52:22Z | None | None | pr_merged | 0 | 0 | ['BL-1', 'BL-7']
   mobo:local:None | local-0144 | 2026-08-20T12:04:00Z | None | None | plan_written | 1 | 2 | ['BL-19', 'BL-5', 'BL-19']
   mobo:local:None | local-0152 | 2026-08-20T12:07:03Z | None | None | pr_merged | 0 | 0 | ['BL-19', 'BL-5']
   mobo:local:None | local-0170 | 2026-08-20T12:20:26Z | None | None | plan_written | 0 | 0 | ['BL-4', 'BL-5', 'BL-6']
   mobo:local:None | local-0176 | 2026-08-20T12:22:44Z | None | None | pr_merged | 0 | 0 | ['BL-4', 'BL-5', 'BL-6']
   mobo:local:None | local-0182 | 2026-08-20T12:39:38Z | None | None | plan_written | 2 | 4 | ['BL-20', 'BL-21', 'BL-20', 'BL-21']
   mobo:local:None | local-0188 | 2026-08-20T12:42:20Z | None | None | pr_merged | 0 | 0 | ['BL-20', 'BL-21']
   mobo:web:None | web-0084 | 2026-08-20T10:54:38Z | None | None | plan_written | 1 | 2 | ['BL-16', 'BL-8', 'BL-16', 'BL-8']
   mobo:web:None | web-0093 | 2026-08-20T10:58:40Z | None | None | pr_merged | 0 | 0 | ['BL-16', 'BL-8', 'BL-16', 'BL-8']
   mobo:web:None | web-0111 | 2026-08-20T11:34:36Z | None | None | plan_written | 1 | 2 | ['BL-17', 'BL-9', 'BL-17']
   mobo:web:None | web-0117 | 2026-08-20T11:37:35Z | None | None | pr_merged | 0 | 0 | ['BL-17', 'BL-9', 'BL-9']
   mobo:web:None | web-0129 | 2026-08-20T12:57:02Z | None | None | plan_written | 0 | 1 | ['BL-11', 'BL-17']
   mobo:web:None | web-0131 | 2026-08-20T12:57:56Z | 3 | STEWARD | plan_written | 0 | 0 | ['BL-11']
   mobo:web:None | web-0136 | 2026-08-20T13:00:07Z | None | None | pr_merged | 0 | 0 | ['BL-11', 'BL-17', 'BL-11']
   mobo:web:None | web-0138 | 2026-08-20T13:11:13Z | None | None | plan_written | 1 | 4 | ['BL-18', 'BL-7', 'BL-18', 'BL-7']
   mobo:web:None | web-0140 | 2026-08-20T13:11:54Z | 4 | STEWARD | plan_written | 0 | 0 | []
   mobo:web:None | web-0143 | 2026-08-20T13:13:21Z | None | None | pr_merged | 0 | 0 | ['BL-18', 'BL-7']
   mobo:web:None | web-0151 | 2026-08-20T13:33:27Z | None | None | plan_written | 1 | 4 | ['BL-19', 'BL-5', 'BL-19', 'BL-5']
   mobo:web:None | web-0153 | 2026-08-20T13:34:08Z | 6 | STEWARD | plan_written | 0 | 0 | []
   mobo:web:None | web-0154 | 2026-08-20T13:36:30Z | None | None | pr_merged | 0 | 0 | ['BL-19', 'BL-5']
   mobo:web:None | web-0165 | 2026-08-20T15:23:23Z | 8 | STEWARD | plan_written | 0 | 0 | []
   mobo:web:None | web-0166 | 2026-08-20T15:31:33Z | None | None | plan_written | 0 | 2 | ['BL-4', 'BL-5', 'BL-6']
   mobo:web:None | web-0168 | 2026-08-20T15:32:27Z | 8 | STEWARD | plan_written | 0 | 0 | []
   mobo:web:None | web-0169 | 2026-08-20T15:34:23Z | None | None | pr_merged | 0 | 0 | ['BL-4', 'BL-5', 'BL-6']
   mobo:web:None | web-0174 | 2026-08-20T15:44:49Z | 9 | PLAN | plan_written | 0 | 0 | ['BL-20', 'BL-21', 'BL-22']
   anvil:local:3.2 | local:0206 | 2026-08-20T08:30:22Z | 3 | STEWARD | other | 0 | 0 | []
   anvil:local:3.2 | local:0207 | 2026-08-20T08:30:22Z | 3 | STEWARD | other | 0 | 0 | []
   anvil:local:3.2 | local:0209 | 2026-08-20T08:30:23Z | None | STEWARD | worker_dispatched | 0 | 0 | []
   anvil:local:3.2 | local:0242 | 2026-08-20T09:15:24Z | 12 | STEWARD | other | 0 | 0 | []
   anvil:local:3.2 | local:0245 | 2026-08-20T09:15:28Z | 13 | STEWARD | other | 0 | 0 | []
   anvil:local:3.2 | local:0247 | 2026-08-20T09:15:28Z | None | STEWARD | worker_dispatched | 0 | 0 | []
   anvil:local:3.2 | local:0259 | None | 3 | STEWARD | other | 0 | 0 | []
   anvil:local:3.2 | local:0291 | None | 3 | STEWARD | other | 0 | 0 | []
   anvil:local:3.2 | local:0321 | None | 12 | STEWARD | other | 0 | 0 | []
   anvil:local:3.2 | local:0324 | None | 13 | STEWARD | other | 0 | 0 | []
   anvil:local:3.6 | local:0444 | 2026-08-20T13:15:31Z | 3 | STEWARD | other | 0 | 0 | []
   anvil:local:3.6 | local:0445 | 2026-08-20T13:15:31Z | None | STEWARD | worker_dispatched | 0 | 0 | []
   anvil:local:3.6 | local:0446 | 2026-08-20T13:28:25Z | None | STEWARD | worker_dispatched | 0 | 0 | []
   anvil:local:3.6 | local:0460 | None | 3 | STEWARD | other | 0 | 0 | []
   anvil:local:3.6 | local:0476 | None | 7 | STEWARD | other | 0 | 0 | []
   anvil:local:3.6 | local:0481 | None | 8 | STEWARD | other | 0 | 0 | []
   anvil:local:final | local:0522 | 2026-08-20T13:15:31Z | 3 | STEWARD | other | 0 | 0 | []
   anvil:local:final | local:0524 | 2026-08-20T13:15:31Z | None | STEWARD | worker_dispatched | 0 | 0 | []
   anvil:local:final | local:0544 | 2026-08-20T13:28:21Z | 7 | STEWARD | other | 0 | 0 | []
   anvil:local:final | local:0549 | 2026-08-20T13:28:25Z | 8 | STEWARD | other | 0 | 0 | []
   anvil:local:final | local:0551 | 2026-08-20T13:28:25Z | None | STEWARD | worker_dispatched | 0 | 0 | []
   anvil:web:3.2 | web:0787 | 2026-08-20T08:21:52Z | 2 | STEWARD | other | 0 | 0 | []  <== TARGET-CANDIDATE
   anvil:web:3.2 | web:0793 | 2026-08-20T08:35:55Z | 4 | STEWARD | other | 0 | 0 | []  <== TARGET-CANDIDATE
   anvil:web:3.2 | web:0800 | 2026-08-20T09:01:07Z | 6 | STEWARD | other | 0 | 0 | []  <== TARGET-CANDIDATE
   anvil:web:3.2 | web:0803 | 2026-08-20T09:10:02Z | 7 | PLAN | other | 0 | 0 | []  <== TARGET-CANDIDATE
   anvil:web:3.2 | web:0807 | 2026-08-20T09:38:34Z | 9 | PLAN | other | 0 | 0 | []  <== TARGET-CANDIDATE
   anvil:web:3.2 | web:0812 | 2026-08-20T09:56:00Z | 11 | STEWARD | other | 0 | 0 | []  <== TARGET-CANDIDATE
   anvil:web:3.2 | web:0815 | 2026-08-20T10:19:00Z | 13 | STEWARD | other | 0 | 0 | []  <== TARGET-CANDIDATE
   anvil:web:3.6 | web:0855 | 2026-08-20T13:40:09Z | 4 | PLAN | other | 0 | 0 | []
   anvil:web:3.6 | web:0858 | 2026-08-20T15:38:00Z | 6 | STEWARD | other | 0 | 0 | []
   anvil:web:3.6 | web:0861 | 2026-08-20T16:05:00Z | 8 | STEWARD | other | 0 | 0 | []
   anvil:web:3.6 | web:0862 | 2026-08-20T16:20:18Z | 9 | PLAN | other | 0 | 0 | []
   anvil:web:3.6 | web:0863 | 2026-08-20T16:33:59Z | 10 | PLAN | other | 0 | 0 | ['BL-10']
   anvil:web:3.6 | web:0872 | None | 2 | STEWARD | other | 0 | 0 | []
   anvil:web:final | web:0892 | 2026-08-20T13:18:27Z | 2 | STEWARD | other | 0 | 0 | ['BL-5']
   anvil:web:final | web:0893 | 2026-08-20T13:18:27Z | None | STEWARD | worker_dispatched | 0 | 0 | []
   anvil:web:final | web:0902 | 2026-08-20T13:40:10Z | 4 | PLAN | other | 0 | 0 | ['BL-6', 'BL-7', 'BL-8']
   anvil:web:final | web:0903 | 2026-08-20T13:40:10Z | None | PLAN | worker_dispatched | 0 | 0 | []
   anvil:web:final | web:0915 | 2026-08-20T15:39:17Z | 6 | STEWARD | other | 0 | 0 | []
   anvil:web:final | web:0916 | 2026-08-20T15:39:17Z | None | STEWARD | worker_dispatched | 0 | 0 | []
   anvil:web:final | web:0925 | 2026-08-20T16:05:51Z | 8 | STEWARD | other | 0 | 0 | []
   anvil:web:final | web:0926 | 2026-08-20T16:05:51Z | None | STEWARD | worker_dispatched | 0 | 0 | []
   anvil:web:final | web:0930 | 2026-08-20T16:20:19Z | 9 | PLAN | other | 0 | 0 | []
   anvil:web:final | web:0931 | 2026-08-20T16:20:19Z | None | PLAN | worker_dispatched | 0 | 0 | []
   anvil:web:final | web:0935 | 2026-08-20T16:34:00Z | 10 | PLAN | other | 0 | 0 | ['BL-10']
   anvil:web:final | web:0936 | 2026-08-20T16:34:00Z | None | PLAN | worker_dispatched | 0 | 0 | []

=== DIAGNOSTIC (PROSE-DERIVED — NOT USED TO SELECT THE TARGET) ===
The plan's data-limit line forbids inferring the target event from the
ledger's wording. The rows below are listed only so the ambiguity is
visible: anvil web 3.2 events before the ORCHESTRATE whose `raw` text
mentions a plan artefact. They are NOT counted in any definition above.
   fi=1404 web:0789 ts=2026-08-20T08:25:24Z it=None phase=None class=other/run_event A=0 B=0 BL=[]
      raw: | 2026-08-20T08:25:24Z | push + open | **PR #13 opened by `autogrims[bot]`** for `docs/oracle-plan-od-1--run-web`. `plan`, `checks`, `secrets`, `template-sync`, `test-the-tests`, `acceptance-criteria`
   fi=1406 web:0791 ts=2026-08-20T08:29:09Z it=3 phase=ORACLE class=other/phase_entered A=0 B=1 BL=['BL-5']
      raw: | 2026-08-20T08:29:09Z | **ORACLE** | `REASON=evidence UNCITED=BL-5`. Iteration 3 — the steward's uncertainty routed back to the oracle by the detector, unprompted. The authority chain (steward files 
   fi=1407 web:0792 ts=2026-08-20T08:32:44Z it=None phase=None class=other/run_event A=0 B=0 BL=['BL-5']
      raw: | 2026-08-20T08:32:44Z | push + open | PR #14, App-authored. **OD-4** adds **R1001**: `anvil <value> <from> <to>`, batch via explicit `--batch`, any other shape a usage error. It rules on BL-5 only an
   fi=1410 web:0795 ts=2026-08-20T08:46:44Z it=None phase=None class=other/run_event A=0 B=1 BL=['BL-6']
      raw: | 2026-08-20T08:46:44Z | push + open | **PR #16**, App-authored: `docs/plans/oracle/anvil-convert-mvp.md`, **313 lines**, slug `anvil-convert-mvp`, `covers: [R1, R2, R4, R5, R1000, R1001]`. Also files
   fi=1416 web:0801 ts=2026-08-20T09:06:12Z it=None phase=None class=other/run_event A=0 B=0 BL=[]
      raw: | 2026-08-20T09:06:12Z | push + open | PR #18, App-authored. The steward **amended the existing `anvil-convert-mvp` plan** (+40/−19) rather than opening a second plan for one branch inside the convert
   fi=1418 web:0803 ts=2026-08-20T09:10:02Z it=7 phase=PLAN class=other/phase_entered A=0 B=0 BL=[]
      raw: | 2026-08-20T09:10:02Z | **PLAN** | `REQS=R3 R6 R7 R8`. Iteration 7 — the driver moves from oracle-driven work to milestone planning on its own. This is the phase carrying the `convert` / `convert-bat
   fi=1419 web:0804 ts=2026-08-20T09:21:19Z it=None phase=None class=other/run_event A=0 B=1 BL=['BL-7']
      raw: | 2026-08-20T09:21:19Z | push + open | **PR #20**, App-authored — the temperature milestone plan, recovered per F29. `slug: anvil-temperature`, `covers: [R3, R7, R8]`, 295 lines, filing **BL-7** (LOW)
   fi=1421 web:0806 ts=2026-08-20T09:25:46Z it=8 phase=ORACLE class=other/phase_entered A=0 B=0 BL=['BL-7']
      raw: | 2026-08-20T09:25:46Z | **ORACLE** | `UNCITED=BL-7`. Iteration 8. **OD-6** confirms the temperature plan carries R7 and R8. |
   fi=1422 web:0807 ts=2026-08-20T09:38:34Z it=9 phase=PLAN class=other/phase_entered A=0 B=0 BL=[]
      raw: | 2026-08-20T09:38:34Z | **PLAN** | `REQS=R6`. Iteration 9 — the batch milestone. |
   fi=1423 web:0808 ts=2026-08-20T09:43:51Z it=None phase=None class=other/run_event A=0 B=1 BL=['BL-8']
      raw: | 2026-08-20T09:43:51Z | push + open | **PR #24**, App-authored — **BL-8 filed, no plan written.** |
   fi=1428 web:0813 ts=2026-08-20T10:06:39Z it=None phase=None class=other/run_event A=0 B=1 BL=['BL-9']
      raw: | 2026-08-20T10:06:39Z | push + open | The `convert-batch` milestone plan: `slug: anvil-convert-batch`, `covers: [R6, R1003]`, plus **BL-9** — what `--batch` does when standard input is not valid UTF-
   fi=1430 web:0815 ts=2026-08-20T10:19:00Z it=13 phase=STEWARD class=other/phase_entered A=0 B=0 BL=[]
      raw: | 2026-08-20T10:19Z | **STEWARD** | `ODS=OD-8`. Iteration 13. Amended the `anvil-convert-batch` plan rather than opening a second. Merge 13. |

=== 'ALL OTHER PLAN-PRODUCING EVENTS' (target candidates excluded) ===
Target candidates excluded = the anvil web 3.2 pre-ORCHESTRATE events that
each definition itself selects.
   U1 = M3 OR A1 READING A: others n=41, >=1 new BL = 8 (19.5%), zero = 33 (80.5%)
   U1 = M3 OR A1 READING B: others n=41, >=1 new BL = 9 (22.0%), zero = 32 (78.0%)
   U2 = M3 OR A2 READING A: others n=71, >=1 new BL = 8 (11.3%), zero = 63 (88.7%)
   U2 = M3 OR A2 READING B: others n=71, >=1 new BL = 9 (12.7%), zero = 62 (87.3%)

=== SUMMARY TABLE (definition -> n, zeroA, zeroB) ===
   M1 mobo files_touched contains 'docs/plans/': n=26 zeroA=18 zeroB=17
   M2 mobo event_class=='plan_written': n=19 zeroA=11 zeroB=10
   M3 mobo M1 OR M2: n=32 zeroA=24 zeroB=23
   A1 anvil phase=='PLAN': n=11 zeroA=11 zeroB=11
   A2 anvil phase in ('PLAN','STEWARD'): n=46 zeroA=46 zeroB=46
   U1 = M3 OR A1: n=43 zeroA=35 zeroB=34
   U2 = M3 OR A2: n=78 zeroA=70 zeroB=69

=== PROVENANCE ===
provenance: in=1034 out=1034 dropped=0 (anvil records with files_touched NULL (field is mobo-only))
provenance: in=1650 out=53 dropped=1597 (repo==anvil AND lane==web AND round=='3.2')
provenance: in=53 out=38 dropped=15 (anvil web 3.2 events at file_index < ORCHESTRATE)
provenance: in=53 out=37 dropped=16 (anvil web 3.2 events strictly before the first iteration==13 event)
provenance: in=1650 out=26 dropped=1624 (plan-producing definition M1 mobo files_touched contains 'docs/plans/')
provenance: in=1650 out=19 dropped=1631 (plan-producing definition M2 mobo event_class=='plan_written')
provenance: in=1650 out=32 dropped=1618 (plan-producing definition M3 mobo M1 OR M2)
provenance: in=1650 out=11 dropped=1639 (plan-producing definition A1 anvil phase=='PLAN')
provenance: in=1650 out=46 dropped=1604 (plan-producing definition A2 anvil phase in ('PLAN','STEWARD'))
provenance: in=1650 out=43 dropped=1607 (plan-producing definition U1 = M3 OR A1)
provenance: in=1650 out=78 dropped=1572 (plan-producing definition U2 = M3 OR A2)
provenance: in=38 out=12 dropped=26 (DIAGNOSTIC ONLY: anvil web 3.2 pre-ORCHESTRATE events whose raw text contains 'plan')
provenance: in=43 out=41 dropped=2 (U1 = M3 OR A1: excluded anvil web 3.2 pre-ORCHESTRATE target candidates)
provenance: in=78 out=71 dropped=7 (U2 = M3 OR A2: excluded anvil web 3.2 pre-ORCHESTRATE target candidates)
```

## 5. Data-limit notes

- **`files_touched` mobo-only.** 1034/1034 anvil records null. Blocks the
  plan's literal target selector and its `docs/BACKLOG.md` co-touch test on
  anvil entirely. The co-touch number (16/32) is mobo-only.
- **Round 3.2 is ledger-only and wholly reconstructed.** All 53 records in
  `(anvil, web, 3.2)` have `evidence_tier == 'reconstructed'`
  (`evidence_tier_source == 'C'`); their `ts_source` is
  `ledger_table_time_cell`. No tier filter was applied — filtering to
  recorded/derived would empty the target window.
- **Id coverage.** Per `preflight-calibration.md`, only ~34% of events carry
  any id; the shared intermediate confirms 560 of 1650 events carry >=1 scoped
  id. Reading B can only see BL ids that were transcribed into
  `ids_referenced`; a plan that filed a BL the ledger never named as an id is
  invisible to it.
- **First-seen anchoring.** 125 of 549 first-seen entries in the shared
  intermediate rest on an `interpolated` effective timestamp (the record's own
  `timestamp_utc` is null). None of the anvil-web-3.2 pre-ORCHESTRATE rows are
  interpolated — all 38 carry a direct `timestamp_utc`.
- **Surviving n per group.** anvil web 3.2 window: 53 records, 38 before the
  ORCHESTRATE. Plan-producing populations: M1 26, M2 19, M3 32, A1 11, A2 46,
  U1 43, U2 78.
- **Harness gap noted, not patched.** The harness exposes no plan-producing
  predicate and no BL-family filter; both were computed downstream of
  `harness.load()`, with ids read only via `harness.ids_for_detailed()`.

## 6. Provenance

```text
provenance: in=1034 out=1034 dropped=0 (anvil records with files_touched NULL (field is mobo-only))
provenance: in=1650 out=53 dropped=1597 (repo==anvil AND lane==web AND round=='3.2')
provenance: in=53 out=38 dropped=15 (anvil web 3.2 events at file_index < ORCHESTRATE)
provenance: in=53 out=37 dropped=16 (anvil web 3.2 events strictly before the first iteration==13 event)
provenance: in=1650 out=26 dropped=1624 (plan-producing definition M1 mobo files_touched contains 'docs/plans/')
provenance: in=1650 out=19 dropped=1631 (plan-producing definition M2 mobo event_class=='plan_written')
provenance: in=1650 out=32 dropped=1618 (plan-producing definition M3 mobo M1 OR M2)
provenance: in=1650 out=11 dropped=1639 (plan-producing definition A1 anvil phase=='PLAN')
provenance: in=1650 out=46 dropped=1604 (plan-producing definition A2 anvil phase in ('PLAN','STEWARD'))
provenance: in=1650 out=43 dropped=1607 (plan-producing definition U1 = M3 OR A1)
provenance: in=1650 out=78 dropped=1572 (plan-producing definition U2 = M3 OR A2)
provenance: in=38 out=12 dropped=26 (DIAGNOSTIC ONLY: anvil web 3.2 pre-ORCHESTRATE events whose raw text contains 'plan')
provenance: in=43 out=41 dropped=2 (U1 = M3 OR A1: excluded anvil web 3.2 pre-ORCHESTRATE target candidates)
provenance: in=78 out=71 dropped=7 (U2 = M3 OR A2: excluded anvil web 3.2 pre-ORCHESTRATE target candidates)
```
