# Q35 — Ruling duplication across anvil rounds

**Query id:** Q35
**Serves:** H039 (`SOLO` `SHARP`; plan tag `BLOCKED`, re-opened as
`PARTIALLY RUNNABLE` by `postmortem/analysis/triage.md`)
**Harness:** `postmortem/analysis/harness.py` `HARNESS_VERSION`
`1.0.1-frozen-20260826`
**Script:** `postmortem/analysis/queries/q35.py` (reproducible as-is)

Numbers and provenance only. No verdict is issued here and none is implied by
the ordering of the variants below.

---

## 0. What the plan asked for, and what had to be decided

`consolidated-plan.md` §Q35 reads: *"compare `ids_referenced` and
`ruling_kind` across anvil rounds; count distinct rulings against the sum of
per-round ruling counts."* Its blocker line says most rounds'
`DESIGN.oracle.md` did not survive, so ids in those rounds cannot be resolved.
`triage.md` §H039 names `postmortem/glossed/id-glosses.json` as the deciding
file: **37 anvil `OD-n` keys, 29 `resolved: true` with a subject gloss, 8
not**, the 8 being all of `anvil:web:3.2:OD-1..8`.

Two things had to be decided before any number could be produced, and both
change the answer. Both are reported, neither is preferred here.

### Decision A — what counts as the "per-round ruling population"

Two sources define it differently and neither is a subset of the other:

| | population | rounds it covers |
|---|---|---|
| **P1 — event route** (the plan's primary read) | the **21** anvil records in `events_unified.jsonl` with non-null `ruling_kind` | `web:3`, `web:3.1`, `web:final`, `local:final`. **Round 3.2 contributes zero ruling events.** |
| **P2 — gloss-key route** (the triage's deciding file) | the **37** anvil `OD-n` keys in `id-glosses.json` | the four above **plus** `web:3.2` (8 keys), `web:3.6` (6 keys), `local:3.6` (2 keys) |

### Decision B — whether `final` and `3.6` are one round or two

The frozen harness canonicalises `round "final"` to `"3.6"` (module docstring:
anvil `coverage.md` §1, *"they are not double-counted rounds"*), so
`harness.ids_for()` on a `final`-round event already returns
`anvil:web:3.6:OD-n`. `id-glosses.json`, written by an earlier pass, keys
`3.6` and `final` **separately**. Grouping by the raw labels therefore treats
one round as two; grouping by the harness canonical form collapses them.
Both groupings are computed. Under the collapse, `id-glosses.json` disagrees
with itself on **0** of the 8 merged `(lane, round, OD-n)` pairs (normalised
match), so the collapse loses no subject information.

Because the harness's canonical form is authoritative and the gloss file's is
not, the OD-id lookup uses a **two-step rule**: try the harness-canonical key
first, fall back to the raw-round key. Over the 21 ruling events this
resolved **14 canonically and 7 by raw-round fallback, 21/21 resolved, 0
misses**. This is a stated judgment, flagged, not silent — the harness cannot
express it (contract §"If the harness cannot express something").

## 1. Subject-matching rule

The mandated primary rule is the `gloss` string of the ruling's own `OD-n`
key.

- **EXACT** — the `gloss` string compared byte-for-byte.
- **NORMALISED** — `casefold()`, every run of non-`[0-9a-z]` characters
  replaced by a single space, leading/trailing space stripped.

**The two rules produce identical numbers in every variant computed** (see
the summary table): normalisation only strips the hyphens in
`twelve-digit` / `non-goal`, which never straddles a subject boundary.

Two supplementary keys are reported **separately and clearly labelled**,
because the OD-headline text for what is demonstrably the same backlog item
is worded differently in each round's `DESIGN.oracle.md` — `rich dependency
for output` / `rich dependency for tables` / `rich library prettier output` /
`rich library table output` — and no string rule merges those four:

- **BL gloss** — the gloss of the `BL-`/`ESC-` family id that each ruling
  co-references (`harness.ids_for_detailed`). Mechanical, no semantic
  judgment. Covers 17/21 (the 4 rulings that co-reference `ESC-1` drop out;
  every `anvil:*:ESC-*` key in the gloss table is `resolved: false`,
  reason *"unresolved (template register)"*).
- **hybrid BL-else-OD** — BL gloss where it resolves, OD gloss otherwise.
  Covers 21/21. Also mechanical.

## 2. Headline numbers

`duplication = 1 − distinct / sum`, computed over the **resolvable**
population only; the unresolvable population is reported alongside and is
never merged in.

| population / round grouping / matcher | n | sum | distinct | duplication |
|---|---:|---:|---:|---:|
| **P1 events / raw rounds / OD gloss / EXACT** | 21 | 21 | 15 | **28.57%** |
| **P1 events / raw rounds / OD gloss / NORMALISED** | 21 | 21 | 15 | **28.57%** |
| P1 events / canonical rounds / OD gloss / EXACT | 21 | 21 | 15 | 28.57% |
| P1 events / canonical rounds / OD gloss / NORMALISED | 21 | 21 | 15 | 28.57% |
| **P2 gloss keys / raw rounds / EXACT** | 29 | 29 | 15 | **48.28%** |
| **P2 gloss keys / raw rounds / NORMALISED** | 29 | 29 | 15 | **48.28%** |
| P2 gloss keys / canonical rounds / EXACT | 21 | 21 | 15 | 28.57% |
| P2 gloss keys / canonical rounds / NORMALISED | 21 | 21 | 15 | 28.57% |
| *[suppl.]* P1 / raw rounds / BL gloss / EXACT | 17 | 17 | 10 | *41.18%* |
| *[suppl.]* P1 / raw rounds / BL gloss / NORMALISED | 17 | 17 | 10 | *41.18%* |
| *[suppl.]* P1 / raw rounds / hybrid BL-else-OD / EXACT | 21 | 21 | 11 | *47.62%* |
| *[suppl.]* P1 / raw rounds / hybrid BL-else-OD / NORMALISED | 21 | 21 | 11 | *47.62%* |

The whole spread across every variant computed is **28.57% – 48.28%**. The
single number that differs from all others is P2 / raw rounds, and it differs
**only** because the raw grouping counts `3.6` and `final` as two rounds; the
same population under the harness's own canonicalisation gives 28.57%.

### Subjects recurring across rounds

| variant | subjects in ≥ 2 distinct rounds | subjects in ≥ 3 distinct rounds | max rounds for one subject |
|---|---:|---:|---:|
| P1 / raw rounds / OD gloss | 2 | **2** | 4 |
| P1 / canonical rounds / OD gloss | 2 | **2** | 4 |
| P2 / raw rounds | 8 | **2** | 6 |
| P2 / canonical rounds | 2 | **2** | 4 |
| *[suppl.]* P1 / BL gloss | 2 | **2** | 4 |
| *[suppl.]* P1 / hybrid | 3 | **3** | 4 |

The two subjects present in all four P1 rounds (`local:final`, `web:3`,
`web:3.1`, `web:final`) under every variant are **`twelve-digit print
precision`** and **`currency conversion non-goal`**. The hybrid key adds a
third — **`prettier table output`** (the `rich`/BL-3 halt), which the OD-gloss
rules split into four differently-worded strings.

## 3. The unresolvable population

| population | unresolvable | of total | fraction |
|---|---:|---:|---:|
| P2, raw round labels | 8 (`anvil:web:3.2:OD-1..8`) | 37 | **21.62%** |
| P2, harness-canonical rounds (collapsed) | 8 | 29 | **27.59%** |
| P1, event route | 0 subject-lookup failures | 21 | **0%** — but round 3.2 contributes **0** ruling events to P1 in the first place |

All 8 carry `gloss: "unresolved (round not preserved)"`, `source: null`,
`unresolved_reason: "no DESIGN.oracle.md copy survives for web round 3.2"`.
`web:3.2` is the largest single round in the gloss table (8 OD keys vs 10 for
`web:final`, 6 for `web:3.6`, 5 for `local:final`, 3 each for `web:3` and
`web:3.1`, 2 for `local:3.6`). Its 8 rulings are **not** counted in any
duplication figure above, in either the numerator or the denominator.

Round 3.2's `BL-` keys are partly resolvable where its `OD-` keys are not:
`anvil:web:3.2:BL-3` = `prettier table output` and `anvil:web:3.2:BL-4` =
`currency conversion` are both `resolved: true`, while `BL-5..BL-9` are not.
That is recorded here as an observation about the data, not folded into any
figure — round 3.2 has no ruling events in `events_unified.jsonl`, so there
is no ruling to attach those backlog subjects to.

## 4. Data-limit notes

- **`ruling_kind` / `ids_referenced` coverage: complete on the surviving
  rows.** All **21** anvil ruling events carry both fields (17 `decision`,
  4 `halt`), matching `triage.md` §H039 exactly.
- **Tier: all 21 ruling events are `reconstructed`.** No tier filter was
  applied (a `filter_tier` call retaining all three tiers is logged in
  provenance to make the non-exclusion explicit). Under
  `preflight-calibration.md` the anvil web lanes have no machine driver log,
  so this is prose-derived timing throughout — but Q35 reads no timestamps,
  so the 493/1034 null-`timestamp_utc` limit and the tier-drift figures do
  not bite here.
- **Surviving n per round.** P1: `local:final` 5, `web:3` 3, `web:3.1` 3,
  `web:final` 10. P2: `local:3.6` 2, `local:final` 5, `web:3` 3, `web:3.1` 3,
  `web:3.2` 8 (all unresolvable), `web:3.6` 6, `web:final` 10.
- **Same-snapshot sourcing (the triage's flag), confirmed in the data.** The
  gloss `source` fields group as: `web:3` → the salvaged per-round file
  `…/salvage/oracle-20260820013147/DESIGN.oracle.md`; `web:3.1` →
  `…/salvage/oracle-20260820022922/DESIGN.oracle.md`; **`web:3.6` and
  `web:final` → both `docs/DESIGN.oracle.md @ d8313322`**; **`local:3.6` and
  `local:final` → both `docs/DESIGN.oracle.md @ 8210f609`**; `web:3.2` →
  `null`. So in the P2 / raw-rounds variant, 6 of its 8 cross-round subject
  matches are `web:3.6`↔`web:final` or `local:3.6`↔`local:final` — one
  end-state file compared against itself. This is exactly why the
  canonical-round variant is computed alongside, and it is the whole of the
  48.28% → 28.57% difference.
- **Lane pooling.** Both anvil lanes are pooled, per the plan's
  "Lanes / repos: grimsverk-anvil, both lanes, all rounds". Under the P1
  variants the two 4-round subjects each span both lanes (`local:final` plus
  three `web` rounds), so the cross-round matches are also cross-lane
  matches. A lane-internal-only figure was not requested and is not computed.
- **Harness gaps.** Two things the frozen harness cannot express, computed
  downstream of `harness.load()` in the script and flagged here: (i) the
  `3.6`/`final` key mismatch between `harness._scope()` and
  `id-glosses.json`, handled by the two-step lookup in §0 above; (ii)
  `id-glosses.json` has no harness accessor at all, so it is read with
  `json.loads` directly. The harness was **not** patched.
- **Not used.** `postmortem/api/pr_checks.jsonl` and `postmortem/imported/`
  are irrelevant to this query (`triage.md` §H039 says so explicitly);
  `load_checks()` / `checks_by_pr()` were not called.

---

## 5. Query code

```python
#!/usr/bin/env python3
"""Q35 — Ruling duplication across anvil rounds (serves H039).

Numbers + provenance only. No verdicts.

Two populations of "per-round rulings" are computed, because the two
available sources disagree about what a per-round ruling population IS:

  P1 (event route)  — anvil ruling events in events_unified.jsonl
                      (the plan's primary read: ids_referenced + ruling_kind).
  P2 (gloss route)  — the anvil `OD-n` keys in glossed/id-glosses.json
                      (the triage's deciding file; the only place round 3.2
                      appears at all).

Subjects come from id-glosses.json in both cases. Two matching rules are
applied and both reported: EXACT gloss string, and NORMALISED gloss string
(casefold, non-alphanumerics -> space, whitespace collapsed).

A third, supplementary subject key is reported separately: the BL-/ESC-family
id that each ruling event co-references (harness ids_for_detailed), glossed
the same way. It is mechanical (no semantic judgement) but it keys the ruling
by the BACKLOG ITEM ruled on rather than by the ruling's own headline.
"""
import json
import re
import sys
from collections import Counter, OrderedDict, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import harness  # noqa: E402

GLOSS_PATH = Path(__file__).resolve().parents[2] / "postmortem" / "glossed" / "id-glosses.json"
if not GLOSS_PATH.exists():  # running from inside postmortem/
    GLOSS_PATH = Path(__file__).resolve().parents[2] / "glossed" / "id-glosses.json"

GLOSSES = json.loads(GLOSS_PATH.read_text(encoding="utf-8"))

out = []


def p(*a):
    out.append(" ".join(str(x) for x in a))


def norm(s):
    return re.sub(r"\s+", " ", re.sub(r"[^0-9a-z]+", " ", s.casefold())).strip()


def raw_key(rec, ident):
    """Gloss key built from the record's RAW round label (no final->3.6)."""
    return f"anvil:{rec['lane']}:{rec.get('round')}:{ident}"


def lookup(rec, canon_key, ident):
    """(gloss_entry, key_used, which_route) — canonical key first, raw second."""
    if canon_key in GLOSSES:
        return GLOSSES[canon_key], canon_key, "canonical"
    rk = raw_key(rec, ident)
    if rk in GLOSSES:
        return GLOSSES[rk], rk, "raw-round"
    return None, None, "miss"


def dup(distinct, total):
    return None if total == 0 else 1.0 - (distinct / total)


# ---------------------------------------------------------------- harness load
rows = harness.load()
harness.provenance(rows, rows, "harness.load() — events_unified.jsonl, no filter")

anvil = [r for r in rows if r["repo"] == "anvil"]
harness.provenance(rows, anvil, "repo == 'anvil' (mobo OD ids are a different id space)")

rulings = [r for r in anvil if r.get("ruling_kind")]
harness.provenance(anvil, rulings, "ruling_kind is non-null — the ruling events")

tiers = Counter(r["evidence_tier"] for r in rulings)
harness.filter_tier(rulings, ("recorded", "derived", "reconstructed"),
                    "no tier exclusion applied — all tiers retained deliberately")

p("HARNESS_VERSION:", harness.HARNESS_VERSION)
p("gloss table:", GLOSS_PATH)
p("")
p("=" * 78)
p("0. POPULATION SHAPES")
p("=" * 78)
p(f"anvil records: {len(anvil)}   anvil ruling events (ruling_kind non-null): {len(rulings)}")
p("ruling_kind:", dict(Counter(r["ruling_kind"] for r in rulings)))
p("evidence_tier of the 21 ruling events:", dict(tiers))
p("ids_referenced present on all 21:",
  all(r.get("ids_referenced") for r in rulings))

anvil_od_keys = sorted(k for k in GLOSSES if k.startswith("anvil:") and ":OD-" in k)
res_od = [k for k in anvil_od_keys if GLOSSES[k].get("resolved")]
unres_od = [k for k in anvil_od_keys if not GLOSSES[k].get("resolved")]
harness.provenance(len(anvil_od_keys), len(res_od),
                   "id-glosses.json anvil OD keys: resolved:true kept, unresolved dropped")
p("")
p(f"id-glosses.json anvil OD keys: {len(anvil_od_keys)}  "
  f"resolved={len(res_od)}  unresolved={len(unres_od)}")
p("unresolved OD keys:", ", ".join(unres_od))
p("unresolved reasons:", set(GLOSSES[k].get("unresolved_reason") for k in unres_od))

# ------------------------------------------------- P1: event-route population
p("")
p("=" * 78)
p("1. P1 — EVENT ROUTE (events_unified.jsonl ruling events)")
p("=" * 78)

p1 = []  # (raw_round_label, canon_round_label, od_key_used, gloss, bl_gloss, route)
for r in rulings:
    det = harness.ids_for_detailed(r)
    ods = [(k, i) for (k, i, fam, src) in det if fam == "OD"]
    others = [(k, i, fam) for (k, i, fam, src) in det if fam != "OD"]
    assert len(ods) == 1, (r.get("source_event_id"), det)
    ck, ident = ods[0]
    g, key_used, route = lookup(r, ck, ident)
    bl_g = None
    bl_key_used = None
    if others:
        bk, bident, bfam = others[0]
        bg, bl_key_used, _ = lookup(r, bk, bident)
        if bg and bg.get("resolved"):
            bl_g = bg["gloss"]
    raw_round = str(r.get("round"))
    canon_round = "3.6" if raw_round == "final" else raw_round
    p1.append({
        "lane": r["lane"],
        "raw_round": f"{r['lane']}:{raw_round}",
        "canon_round": f"{r['lane']}:{canon_round}",
        "od_ident": ident,
        "key_used": key_used,
        "route": route,
        "resolved": bool(g and g.get("resolved")),
        "gloss": (g or {}).get("gloss"),
        "bl_ident": others[0][1] if others else None,
        "bl_key_used": bl_key_used,
        "bl_gloss": bl_g,
        "ruling_kind": r["ruling_kind"],
    })

p("gloss-key lookup route used for the 21 OD ids:",
  dict(Counter(x["route"] for x in p1)))
p("OD subject resolvable:", dict(Counter(x["resolved"] for x in p1)))
p("")
p("per ruling event (raw round | OD id | gloss key used | subject gloss | co-referenced id -> gloss):")
for x in p1:
    p(f"  {x['raw_round']:<14} {x['od_ident']:<6} {str(x['key_used']):<28} "
      f"{str(x['gloss']):<34} {str(x['bl_ident']):<7} -> {x['bl_gloss']}")


def report(label, items, round_field, subject_field, matcher):
    """items: list of dicts. Prints per-round counts, distinct, duplication."""
    keep = [x for x in items if x[subject_field] is not None]
    harness.provenance(items, keep,
                       f"{label}: subject unresolvable dropped "
                       f"(field={subject_field}, round={round_field})")
    per = OrderedDict()
    for x in keep:
        per.setdefault(x[round_field], []).append(matcher(x[subject_field]))
    total = sum(len(v) for v in per.values())
    distinct = len(set(s for v in per.values() for s in v))
    d = dup(distinct, total)
    p("")
    p(f"--- {label} ---")
    p(f"  resolvable n = {len(keep)} of {len(items)} "
      f"({len(items) - len(keep)} unresolvable, "
      f"{(len(items)-len(keep))/len(items):.4f} of population)")
    for k, v in per.items():
        p(f"  round {k:<14} rulings={len(v):<3} distinct-within-round={len(set(v))}")
    p(f"  SUM of per-round ruling counts        = {total}")
    p(f"  DISTINCT subjects across all rounds   = {distinct}")
    p(f"  duplication = 1 - distinct/sum        = {d:.4f}  ({d*100:.2f}%)")
    # rounds-per-subject
    rps = defaultdict(set)
    for k, v in per.items():
        for s in v:
            rps[s].add(k)
    hist = Counter(len(v) for v in rps.values())
    p(f"  subjects by number of DISTINCT rounds they appear in: "
      f"{dict(sorted(hist.items()))}")
    p(f"  subjects appearing in >= 3 distinct rounds: "
      f"{sum(c for n, c in hist.items() if n >= 3)}")
    for s, rr in sorted(rps.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        if len(rr) >= 2:
            p(f"    [{len(rr)} rounds] {s!r}  <- {sorted(rr)}")
    return {"n": len(keep), "sum": total, "distinct": distinct, "dup": d}


p("")
p("=" * 78)
p("2. P1 DUPLICATION — OD-headline subject, exact vs normalised")
p("=" * 78)
r_p1_raw_exact = report("P1 / raw round labels / OD gloss / EXACT match",
                        p1, "raw_round", "gloss", lambda s: s)
r_p1_raw_norm = report("P1 / raw round labels / OD gloss / NORMALISED match",
                       p1, "raw_round", "gloss", norm)
r_p1_can_exact = report("P1 / harness-canonical rounds (final->3.6) / OD gloss / EXACT",
                        p1, "canon_round", "gloss", lambda s: s)
r_p1_can_norm = report("P1 / harness-canonical rounds (final->3.6) / OD gloss / NORMALISED",
                       p1, "canon_round", "gloss", norm)

p("")
p("=" * 78)
p("3. P1 SUPPLEMENTARY — subject keyed by the co-referenced BL-/ESC- id gloss")
p("=" * 78)
r_bl_raw_exact = report("P1 / raw round labels / BL gloss / EXACT",
                        p1, "raw_round", "bl_gloss", lambda s: s)
r_bl_raw_norm = report("P1 / raw round labels / BL gloss / NORMALISED",
                       p1, "raw_round", "bl_gloss", norm)

# Hybrid key: BL gloss where the co-referenced BL/ESC id resolves, OD gloss
# otherwise. Fully mechanical (no semantic judgement), covers all 21. It
# exists because the OD headline for the SAME backlog item is worded
# differently in each round's DESIGN.oracle.md ("rich dependency for output"
# / "rich dependency for tables" / "rich library prettier output" / "rich
# library table output"), which string matching cannot merge.
for x in p1:
    x["hybrid"] = x["bl_gloss"] if x["bl_gloss"] is not None else x["gloss"]
p("")
p("hybrid subject key per ruling (BL gloss, else OD gloss):")
for x in p1:
    p(f"  {x['raw_round']:<14} {x['od_ident']:<6} -> {x['hybrid']}")
r_hy_raw_exact = report("P1 / raw round labels / HYBRID (BL else OD) / EXACT",
                        p1, "raw_round", "hybrid", lambda s: s)
r_hy_raw_norm = report("P1 / raw round labels / HYBRID (BL else OD) / NORMALISED",
                       p1, "raw_round", "hybrid", norm)

# ------------------------------------------------- P2: gloss-key population
p("")
p("=" * 78)
p("4. P2 — GLOSS-KEY ROUTE (all 37 anvil OD keys in id-glosses.json)")
p("=" * 78)

p2 = []
for k in anvil_od_keys:
    _, lane, rnd, ident = k.split(":")
    e = GLOSSES[k]
    p2.append({
        "key": k,
        "lane": lane,
        "raw_round": f"{lane}:{rnd}",
        "canon_round": f"{lane}:{'3.6' if rnd == 'final' else rnd}",
        "ident": ident,
        "resolved": bool(e.get("resolved")),
        "gloss": e["gloss"] if e.get("resolved") else None,
        "source": e.get("source"),
    })

per_raw = Counter(x["raw_round"] for x in p2)
per_raw_unres = Counter(x["raw_round"] for x in p2 if not x["resolved"])
p("per-round OD-key counts (raw round labels), and unresolved within each:")
for k in sorted(per_raw):
    p(f"  {k:<14} keys={per_raw[k]:<3} unresolved={per_raw_unres.get(k, 0)}")
p(f"  TOTAL keys = {sum(per_raw.values())}  unresolved = {sum(per_raw_unres.values())}")
p(f"  UNCLASSIFIABLE FRACTION of the per-round ruling population (P2, raw rounds) "
  f"= {sum(per_raw_unres.values())}/{sum(per_raw.values())} "
  f"= {sum(per_raw_unres.values())/sum(per_raw.values()):.4f} "
  f"({sum(per_raw_unres.values())/sum(per_raw.values())*100:.2f}%)")

p("")
p("gloss `source` per round (the triage's same-snapshot flag):")
src_by_round = defaultdict(set)
for x in p2:
    src_by_round[x["raw_round"]].add(x["source"])
for k in sorted(src_by_round):
    for s in sorted(src_by_round[k], key=lambda v: (v is None, v)):
        p(f"  {k:<14} {s}")

r_p2_raw_exact = report("P2 / raw round labels / EXACT", p2, "raw_round", "gloss", lambda s: s)
r_p2_raw_norm = report("P2 / raw round labels / NORMALISED", p2, "raw_round", "gloss", norm)

# canonical-round collapse: 3.6 and final are ONE round per harness key_for;
# collapse merges their key sets by (lane, canon_round, ident).
seen = {}
p2c = []
for x in p2:
    ck = (x["canon_round"], x["ident"])
    if ck in seen:
        seen[ck].append(x)
        continue
    seen[ck] = [x]
    p2c.append(x)
harness.provenance(p2, p2c,
                   "P2 canonical-round collapse: final==3.6 (harness key_for), "
                   "duplicate (lane,round,ident) keys merged")
conflicts = [(k, [y["gloss"] for y in v]) for k, v in seen.items()
             if len(v) > 1 and len(set(norm(y["gloss"]) for y in v if y["gloss"])) > 1]
p("")
p(f"collapsed P2 keys: {len(p2c)} (from {len(p2)})")
p(f"  (lane,canon_round,ident) pairs merged from two raw labels: "
  f"{sum(1 for v in seen.values() if len(v) > 1)}")
p(f"  of those, pairs whose two glosses DISAGREE under normalised match: {len(conflicts)}")
for k, gs in conflicts:
    p(f"    {k} -> {gs}")

r_p2_can_exact = report("P2 / harness-canonical rounds (final->3.6, collapsed) / EXACT",
                        p2c, "canon_round", "gloss", lambda s: s)
r_p2_can_norm = report("P2 / harness-canonical rounds (final->3.6, collapsed) / NORMALISED",
                       p2c, "canon_round", "gloss", norm)

# ------------------------------------------------------------------- summary
p("")
p("=" * 78)
p("5. SUMMARY TABLE — duplication = 1 - distinct/sum, resolvable population only")
p("=" * 78)
p(f"{'population / round grouping / matcher':<58} {'n':>4} {'sum':>4} {'dist':>5} {'dup':>8}")
for label, r in [
    ("P1 events / raw rounds / OD gloss / exact", r_p1_raw_exact),
    ("P1 events / raw rounds / OD gloss / normalised", r_p1_raw_norm),
    ("P1 events / canonical rounds / OD gloss / exact", r_p1_can_exact),
    ("P1 events / canonical rounds / OD gloss / normalised", r_p1_can_norm),
    ("P1 events / raw rounds / BL gloss / exact  [suppl.]", r_bl_raw_exact),
    ("P1 events / raw rounds / BL gloss / normalised [suppl.]", r_bl_raw_norm),
    ("P1 events / raw rounds / hybrid BL-else-OD / exact [suppl.]", r_hy_raw_exact),
    ("P1 events / raw rounds / hybrid BL-else-OD / normalised [suppl.]", r_hy_raw_norm),
    ("P2 gloss keys / raw rounds / exact", r_p2_raw_exact),
    ("P2 gloss keys / raw rounds / normalised", r_p2_raw_norm),
    ("P2 gloss keys / canonical rounds / exact", r_p2_can_exact),
    ("P2 gloss keys / canonical rounds / normalised", r_p2_can_norm),
]:
    p(f"{label:<58} {r['n']:>4} {r['sum']:>4} {r['distinct']:>5} {r['dup']*100:>7.2f}%")

p("")
p("unclassifiable population, reported alongside (never merged into the above):")
p(f"  P2 raw rounds:       8 of 37 OD keys = 21.62%  (all anvil:web:3.2:OD-1..8)")
p(f"  P2 canonical rounds: 8 of {len(p2c)} OD keys = {8/len(p2c)*100:.2f}%")
p(f"  P1 events:           0 of 21 ruling events unresolvable, BUT round 3.2 "
  f"contributes 0 ruling events to P1 at all")

p("")
p("=" * 78)
p("PROVENANCE")
p("=" * 78)
p(harness.dump_provenance())

print("\n".join(out))
```

## 6. Raw output, verbatim

```
HARNESS_VERSION: 1.0.1-frozen-20260826
gloss table: /home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/glossed/id-glosses.json

==============================================================================
0. POPULATION SHAPES
==============================================================================
anvil records: 1034   anvil ruling events (ruling_kind non-null): 21
ruling_kind: {'decision': 17, 'halt': 4}
evidence_tier of the 21 ruling events: {'reconstructed': 21}
ids_referenced present on all 21: True

id-glosses.json anvil OD keys: 37  resolved=29  unresolved=8
unresolved OD keys: anvil:web:3.2:OD-1, anvil:web:3.2:OD-2, anvil:web:3.2:OD-3, anvil:web:3.2:OD-4, anvil:web:3.2:OD-5, anvil:web:3.2:OD-6, anvil:web:3.2:OD-7, anvil:web:3.2:OD-8
unresolved reasons: {'no DESIGN.oracle.md copy survives for web round 3.2'}

==============================================================================
1. P1 — EVENT ROUTE (events_unified.jsonl ruling events)
==============================================================================
gloss-key lookup route used for the 21 OD ids: {'canonical': 14, 'raw-round': 7}
OD subject resolvable: {True: 21}

per ruling event (raw round | OD id | gloss key used | subject gloss | co-referenced id -> gloss):
  local:final    OD-1   anvil:local:3.6:OD-1         twelve-digit print precision       ESC-1   -> None
  local:final    OD-2   anvil:local:final:OD-2       currency conversion non-goal       BL-4    -> currency conversion
  local:final    OD-3   anvil:local:3.6:OD-3         rich dependency for output         BL-3    -> prettier table output
  local:final    OD-4   anvil:local:final:OD-4       R1000 plan assignment              BL-5    -> R1000 plan and syntax
  local:final    OD-5   anvil:local:final:OD-5       one-shot invocation syntax         BL-5    -> R1000 plan and syntax
  web:3          OD-1   anvil:web:3:OD-1             twelve-digit print precision       ESC-1   -> None
  web:3          OD-2   anvil:web:3:OD-2             currency conversion non-goal       BL-4    -> currency conversion
  web:3          OD-3   anvil:web:3:OD-3             rich dependency for tables         BL-3    -> prettier table output
  web:3.1        OD-1   anvil:web:3.1:OD-1           twelve-digit print precision       ESC-1   -> None
  web:3.1        OD-2   anvil:web:3.1:OD-2           currency conversion non-goal       BL-4    -> currency conversion
  web:3.1        OD-3   anvil:web:3.1:OD-3           rich library prettier output       BL-3    -> prettier table output
  web:final      OD-1   anvil:web:3.6:OD-1           twelve-digit print precision       ESC-1   -> None
  web:final      OD-2   anvil:web:final:OD-2         rich library table output          BL-3    -> prettier table output
  web:final      OD-3   anvil:web:final:OD-3         currency conversion non-goal       BL-4    -> currency conversion
  web:final      OD-4   anvil:web:3.6:OD-4           R1000 coverage grant               BL-5    -> R1000 coverage claim
  web:final      OD-5   anvil:web:3.6:OD-5           invocation and batch syntax        BL-6    -> command-line invocation syntax
  web:final      OD-6   anvil:web:3.6:OD-6           single-shot output streams         BL-7    -> single-shot output contract
  web:final      OD-7   anvil:web:3.6:OD-7           convert plan coverage grant        BL-8    -> convert milestone coverage claim
  web:final      OD-8   anvil:web:3.6:OD-8           non-finite parse error             BL-9    -> non-finite value inputs
  web:final      OD-9   anvil:web:final:OD-9         batch request line tokens          BL-10   -> batch request line format
  web:final      OD-10  anvil:web:final:OD-10        batch output line format           BL-11   -> batch output contract

==============================================================================
2. P1 DUPLICATION — OD-headline subject, exact vs normalised
==============================================================================

--- P1 / raw round labels / OD gloss / EXACT match ---
  resolvable n = 21 of 21 (0 unresolvable, 0.0000 of population)
  round local:final    rulings=5   distinct-within-round=5
  round web:3          rulings=3   distinct-within-round=3
  round web:3.1        rulings=3   distinct-within-round=3
  round web:final      rulings=10  distinct-within-round=10
  SUM of per-round ruling counts        = 21
  DISTINCT subjects across all rounds   = 15
  duplication = 1 - distinct/sum        = 0.2857  (28.57%)
  subjects by number of DISTINCT rounds they appear in: {1: 13, 4: 2}
  subjects appearing in >= 3 distinct rounds: 2
    [4 rounds] 'currency conversion non-goal'  <- ['local:final', 'web:3', 'web:3.1', 'web:final']
    [4 rounds] 'twelve-digit print precision'  <- ['local:final', 'web:3', 'web:3.1', 'web:final']

--- P1 / raw round labels / OD gloss / NORMALISED match ---
  resolvable n = 21 of 21 (0 unresolvable, 0.0000 of population)
  round local:final    rulings=5   distinct-within-round=5
  round web:3          rulings=3   distinct-within-round=3
  round web:3.1        rulings=3   distinct-within-round=3
  round web:final      rulings=10  distinct-within-round=10
  SUM of per-round ruling counts        = 21
  DISTINCT subjects across all rounds   = 15
  duplication = 1 - distinct/sum        = 0.2857  (28.57%)
  subjects by number of DISTINCT rounds they appear in: {1: 13, 4: 2}
  subjects appearing in >= 3 distinct rounds: 2
    [4 rounds] 'currency conversion non goal'  <- ['local:final', 'web:3', 'web:3.1', 'web:final']
    [4 rounds] 'twelve digit print precision'  <- ['local:final', 'web:3', 'web:3.1', 'web:final']

--- P1 / harness-canonical rounds (final->3.6) / OD gloss / EXACT ---
  resolvable n = 21 of 21 (0 unresolvable, 0.0000 of population)
  round local:3.6      rulings=5   distinct-within-round=5
  round web:3          rulings=3   distinct-within-round=3
  round web:3.1        rulings=3   distinct-within-round=3
  round web:3.6        rulings=10  distinct-within-round=10
  SUM of per-round ruling counts        = 21
  DISTINCT subjects across all rounds   = 15
  duplication = 1 - distinct/sum        = 0.2857  (28.57%)
  subjects by number of DISTINCT rounds they appear in: {1: 13, 4: 2}
  subjects appearing in >= 3 distinct rounds: 2
    [4 rounds] 'currency conversion non-goal'  <- ['local:3.6', 'web:3', 'web:3.1', 'web:3.6']
    [4 rounds] 'twelve-digit print precision'  <- ['local:3.6', 'web:3', 'web:3.1', 'web:3.6']

--- P1 / harness-canonical rounds (final->3.6) / OD gloss / NORMALISED ---
  resolvable n = 21 of 21 (0 unresolvable, 0.0000 of population)
  round local:3.6      rulings=5   distinct-within-round=5
  round web:3          rulings=3   distinct-within-round=3
  round web:3.1        rulings=3   distinct-within-round=3
  round web:3.6        rulings=10  distinct-within-round=10
  SUM of per-round ruling counts        = 21
  DISTINCT subjects across all rounds   = 15
  duplication = 1 - distinct/sum        = 0.2857  (28.57%)
  subjects by number of DISTINCT rounds they appear in: {1: 13, 4: 2}
  subjects appearing in >= 3 distinct rounds: 2
    [4 rounds] 'currency conversion non goal'  <- ['local:3.6', 'web:3', 'web:3.1', 'web:3.6']
    [4 rounds] 'twelve digit print precision'  <- ['local:3.6', 'web:3', 'web:3.1', 'web:3.6']

==============================================================================
3. P1 SUPPLEMENTARY — subject keyed by the co-referenced BL-/ESC- id gloss
==============================================================================

--- P1 / raw round labels / BL gloss / EXACT ---
  resolvable n = 17 of 21 (4 unresolvable, 0.1905 of population)
  round local:final    rulings=4   distinct-within-round=3
  round web:3          rulings=2   distinct-within-round=2
  round web:3.1        rulings=2   distinct-within-round=2
  round web:final      rulings=9   distinct-within-round=9
  SUM of per-round ruling counts        = 17
  DISTINCT subjects across all rounds   = 10
  duplication = 1 - distinct/sum        = 0.4118  (41.18%)
  subjects by number of DISTINCT rounds they appear in: {1: 8, 4: 2}
  subjects appearing in >= 3 distinct rounds: 2
    [4 rounds] 'currency conversion'  <- ['local:final', 'web:3', 'web:3.1', 'web:final']
    [4 rounds] 'prettier table output'  <- ['local:final', 'web:3', 'web:3.1', 'web:final']

--- P1 / raw round labels / BL gloss / NORMALISED ---
  resolvable n = 17 of 21 (4 unresolvable, 0.1905 of population)
  round local:final    rulings=4   distinct-within-round=3
  round web:3          rulings=2   distinct-within-round=2
  round web:3.1        rulings=2   distinct-within-round=2
  round web:final      rulings=9   distinct-within-round=9
  SUM of per-round ruling counts        = 17
  DISTINCT subjects across all rounds   = 10
  duplication = 1 - distinct/sum        = 0.4118  (41.18%)
  subjects by number of DISTINCT rounds they appear in: {1: 8, 4: 2}
  subjects appearing in >= 3 distinct rounds: 2
    [4 rounds] 'currency conversion'  <- ['local:final', 'web:3', 'web:3.1', 'web:final']
    [4 rounds] 'prettier table output'  <- ['local:final', 'web:3', 'web:3.1', 'web:final']

hybrid subject key per ruling (BL gloss, else OD gloss):
  local:final    OD-1   -> twelve-digit print precision
  local:final    OD-2   -> currency conversion
  local:final    OD-3   -> prettier table output
  local:final    OD-4   -> R1000 plan and syntax
  local:final    OD-5   -> R1000 plan and syntax
  web:3          OD-1   -> twelve-digit print precision
  web:3          OD-2   -> currency conversion
  web:3          OD-3   -> prettier table output
  web:3.1        OD-1   -> twelve-digit print precision
  web:3.1        OD-2   -> currency conversion
  web:3.1        OD-3   -> prettier table output
  web:final      OD-1   -> twelve-digit print precision
  web:final      OD-2   -> prettier table output
  web:final      OD-3   -> currency conversion
  web:final      OD-4   -> R1000 coverage claim
  web:final      OD-5   -> command-line invocation syntax
  web:final      OD-6   -> single-shot output contract
  web:final      OD-7   -> convert milestone coverage claim
  web:final      OD-8   -> non-finite value inputs
  web:final      OD-9   -> batch request line format
  web:final      OD-10  -> batch output contract

--- P1 / raw round labels / HYBRID (BL else OD) / EXACT ---
  resolvable n = 21 of 21 (0 unresolvable, 0.0000 of population)
  round local:final    rulings=5   distinct-within-round=4
  round web:3          rulings=3   distinct-within-round=3
  round web:3.1        rulings=3   distinct-within-round=3
  round web:final      rulings=10  distinct-within-round=10
  SUM of per-round ruling counts        = 21
  DISTINCT subjects across all rounds   = 11
  duplication = 1 - distinct/sum        = 0.4762  (47.62%)
  subjects by number of DISTINCT rounds they appear in: {1: 8, 4: 3}
  subjects appearing in >= 3 distinct rounds: 3
    [4 rounds] 'currency conversion'  <- ['local:final', 'web:3', 'web:3.1', 'web:final']
    [4 rounds] 'prettier table output'  <- ['local:final', 'web:3', 'web:3.1', 'web:final']
    [4 rounds] 'twelve-digit print precision'  <- ['local:final', 'web:3', 'web:3.1', 'web:final']

--- P1 / raw round labels / HYBRID (BL else OD) / NORMALISED ---
  resolvable n = 21 of 21 (0 unresolvable, 0.0000 of population)
  round local:final    rulings=5   distinct-within-round=4
  round web:3          rulings=3   distinct-within-round=3
  round web:3.1        rulings=3   distinct-within-round=3
  round web:final      rulings=10  distinct-within-round=10
  SUM of per-round ruling counts        = 21
  DISTINCT subjects across all rounds   = 11
  duplication = 1 - distinct/sum        = 0.4762  (47.62%)
  subjects by number of DISTINCT rounds they appear in: {1: 8, 4: 3}
  subjects appearing in >= 3 distinct rounds: 3
    [4 rounds] 'currency conversion'  <- ['local:final', 'web:3', 'web:3.1', 'web:final']
    [4 rounds] 'prettier table output'  <- ['local:final', 'web:3', 'web:3.1', 'web:final']
    [4 rounds] 'twelve digit print precision'  <- ['local:final', 'web:3', 'web:3.1', 'web:final']

==============================================================================
4. P2 — GLOSS-KEY ROUTE (all 37 anvil OD keys in id-glosses.json)
==============================================================================
per-round OD-key counts (raw round labels), and unresolved within each:
  local:3.6      keys=2   unresolved=0
  local:final    keys=5   unresolved=0
  web:3          keys=3   unresolved=0
  web:3.1        keys=3   unresolved=0
  web:3.2        keys=8   unresolved=8
  web:3.6        keys=6   unresolved=0
  web:final      keys=10  unresolved=0
  TOTAL keys = 37  unresolved = 8
  UNCLASSIFIABLE FRACTION of the per-round ruling population (P2, raw rounds) = 8/37 = 0.2162 (21.62%)

gloss `source` per round (the triage's same-snapshot flag):
  local:3.6      docs/DESIGN.oracle.md @ 8210f609
  local:final    docs/DESIGN.oracle.md @ 8210f609
  web:3          id-map.md @ 76ea1a8f (`chore/test-report-web` `test-kit/reports/salvage/oracle-20260820013147/DESIGN.oracle.md` line 240)
  web:3          id-map.md @ 76ea1a8f (`chore/test-report-web` `test-kit/reports/salvage/oracle-20260820013147/DESIGN.oracle.md` line 276)
  web:3          id-map.md @ 76ea1a8f (`chore/test-report-web` `test-kit/reports/salvage/oracle-20260820013147/DESIGN.oracle.md` line 287)
  web:3.1        id-map.md @ 76ea1a8f (`chore/test-report-web` `test-kit/reports/salvage/oracle-20260820022922/DESIGN.oracle.md` line 240)
  web:3.1        id-map.md @ 76ea1a8f (`chore/test-report-web` `test-kit/reports/salvage/oracle-20260820022922/DESIGN.oracle.md` line 268)
  web:3.1        id-map.md @ 76ea1a8f (`chore/test-report-web` `test-kit/reports/salvage/oracle-20260820022922/DESIGN.oracle.md` line 279)
  web:3.2        None
  web:3.6        docs/DESIGN.oracle.md @ d8313322
  web:final      docs/DESIGN.oracle.md @ d8313322

--- P2 / raw round labels / EXACT ---
  resolvable n = 29 of 37 (8 unresolvable, 0.2162 of population)
  round local:3.6      rulings=2   distinct-within-round=2
  round local:final    rulings=5   distinct-within-round=5
  round web:3.1        rulings=3   distinct-within-round=3
  round web:3.6        rulings=6   distinct-within-round=6
  round web:3          rulings=3   distinct-within-round=3
  round web:final      rulings=10  distinct-within-round=10
  SUM of per-round ruling counts        = 29
  DISTINCT subjects across all rounds   = 15
  duplication = 1 - distinct/sum        = 0.4828  (48.28%)
  subjects by number of DISTINCT rounds they appear in: {1: 7, 2: 6, 4: 1, 6: 1}
  subjects appearing in >= 3 distinct rounds: 2
    [6 rounds] 'twelve-digit print precision'  <- ['local:3.6', 'local:final', 'web:3', 'web:3.1', 'web:3.6', 'web:final']
    [4 rounds] 'currency conversion non-goal'  <- ['local:final', 'web:3', 'web:3.1', 'web:final']
    [2 rounds] 'R1000 coverage grant'  <- ['web:3.6', 'web:final']
    [2 rounds] 'convert plan coverage grant'  <- ['web:3.6', 'web:final']
    [2 rounds] 'invocation and batch syntax'  <- ['web:3.6', 'web:final']
    [2 rounds] 'non-finite parse error'  <- ['web:3.6', 'web:final']
    [2 rounds] 'rich dependency for output'  <- ['local:3.6', 'local:final']
    [2 rounds] 'single-shot output streams'  <- ['web:3.6', 'web:final']

--- P2 / raw round labels / NORMALISED ---
  resolvable n = 29 of 37 (8 unresolvable, 0.2162 of population)
  round local:3.6      rulings=2   distinct-within-round=2
  round local:final    rulings=5   distinct-within-round=5
  round web:3.1        rulings=3   distinct-within-round=3
  round web:3.6        rulings=6   distinct-within-round=6
  round web:3          rulings=3   distinct-within-round=3
  round web:final      rulings=10  distinct-within-round=10
  SUM of per-round ruling counts        = 29
  DISTINCT subjects across all rounds   = 15
  duplication = 1 - distinct/sum        = 0.4828  (48.28%)
  subjects by number of DISTINCT rounds they appear in: {1: 7, 2: 6, 4: 1, 6: 1}
  subjects appearing in >= 3 distinct rounds: 2
    [6 rounds] 'twelve digit print precision'  <- ['local:3.6', 'local:final', 'web:3', 'web:3.1', 'web:3.6', 'web:final']
    [4 rounds] 'currency conversion non goal'  <- ['local:final', 'web:3', 'web:3.1', 'web:final']
    [2 rounds] 'convert plan coverage grant'  <- ['web:3.6', 'web:final']
    [2 rounds] 'invocation and batch syntax'  <- ['web:3.6', 'web:final']
    [2 rounds] 'non finite parse error'  <- ['web:3.6', 'web:final']
    [2 rounds] 'r1000 coverage grant'  <- ['web:3.6', 'web:final']
    [2 rounds] 'rich dependency for output'  <- ['local:3.6', 'local:final']
    [2 rounds] 'single shot output streams'  <- ['web:3.6', 'web:final']

collapsed P2 keys: 29 (from 37)
  (lane,canon_round,ident) pairs merged from two raw labels: 8
  of those, pairs whose two glosses DISAGREE under normalised match: 0

--- P2 / harness-canonical rounds (final->3.6, collapsed) / EXACT ---
  resolvable n = 21 of 29 (8 unresolvable, 0.2759 of population)
  round local:3.6      rulings=5   distinct-within-round=5
  round web:3.1        rulings=3   distinct-within-round=3
  round web:3.6        rulings=10  distinct-within-round=10
  round web:3          rulings=3   distinct-within-round=3
  SUM of per-round ruling counts        = 21
  DISTINCT subjects across all rounds   = 15
  duplication = 1 - distinct/sum        = 0.2857  (28.57%)
  subjects by number of DISTINCT rounds they appear in: {1: 13, 4: 2}
  subjects appearing in >= 3 distinct rounds: 2
    [4 rounds] 'currency conversion non-goal'  <- ['local:3.6', 'web:3', 'web:3.1', 'web:3.6']
    [4 rounds] 'twelve-digit print precision'  <- ['local:3.6', 'web:3', 'web:3.1', 'web:3.6']

--- P2 / harness-canonical rounds (final->3.6, collapsed) / NORMALISED ---
  resolvable n = 21 of 29 (8 unresolvable, 0.2759 of population)
  round local:3.6      rulings=5   distinct-within-round=5
  round web:3.1        rulings=3   distinct-within-round=3
  round web:3.6        rulings=10  distinct-within-round=10
  round web:3          rulings=3   distinct-within-round=3
  SUM of per-round ruling counts        = 21
  DISTINCT subjects across all rounds   = 15
  duplication = 1 - distinct/sum        = 0.2857  (28.57%)
  subjects by number of DISTINCT rounds they appear in: {1: 13, 4: 2}
  subjects appearing in >= 3 distinct rounds: 2
    [4 rounds] 'currency conversion non goal'  <- ['local:3.6', 'web:3', 'web:3.1', 'web:3.6']
    [4 rounds] 'twelve digit print precision'  <- ['local:3.6', 'web:3', 'web:3.1', 'web:3.6']

==============================================================================
5. SUMMARY TABLE — duplication = 1 - distinct/sum, resolvable population only
==============================================================================
population / round grouping / matcher                         n  sum  dist      dup
P1 events / raw rounds / OD gloss / exact                    21   21    15   28.57%
P1 events / raw rounds / OD gloss / normalised               21   21    15   28.57%
P1 events / canonical rounds / OD gloss / exact              21   21    15   28.57%
P1 events / canonical rounds / OD gloss / normalised         21   21    15   28.57%
P1 events / raw rounds / BL gloss / exact  [suppl.]          17   17    10   41.18%
P1 events / raw rounds / BL gloss / normalised [suppl.]      17   17    10   41.18%
P1 events / raw rounds / hybrid BL-else-OD / exact [suppl.]   21   21    11   47.62%
P1 events / raw rounds / hybrid BL-else-OD / normalised [suppl.]   21   21    11   47.62%
P2 gloss keys / raw rounds / exact                           29   29    15   48.28%
P2 gloss keys / raw rounds / normalised                      29   29    15   48.28%
P2 gloss keys / canonical rounds / exact                     21   21    15   28.57%
P2 gloss keys / canonical rounds / normalised                21   21    15   28.57%

unclassifiable population, reported alongside (never merged into the above):
  P2 raw rounds:       8 of 37 OD keys = 21.62%  (all anvil:web:3.2:OD-1..8)
  P2 canonical rounds: 8 of 29 OD keys = 27.59%
  P1 events:           0 of 21 ruling events unresolvable, BUT round 3.2 contributes 0 ruling events to P1 at all
```

## 7. Provenance

```
provenance: in=1650 out=1650 dropped=0 (harness.load() — events_unified.jsonl, no filter)
provenance: in=1650 out=1034 dropped=616 (repo == 'anvil' (mobo OD ids are a different id space))
provenance: in=1034 out=21 dropped=1013 (ruling_kind is non-null — the ruling events)
provenance: in=21 out=21 dropped=0 (no tier exclusion applied — all tiers retained deliberately)
provenance: in=37 out=29 dropped=8 (id-glosses.json anvil OD keys: resolved:true kept, unresolved dropped)
provenance: in=21 out=21 dropped=0 (P1 / raw round labels / OD gloss / EXACT match: subject unresolvable dropped (field=gloss, round=raw_round))
provenance: in=21 out=21 dropped=0 (P1 / raw round labels / OD gloss / NORMALISED match: subject unresolvable dropped (field=gloss, round=raw_round))
provenance: in=21 out=21 dropped=0 (P1 / harness-canonical rounds (final->3.6) / OD gloss / EXACT: subject unresolvable dropped (field=gloss, round=canon_round))
provenance: in=21 out=21 dropped=0 (P1 / harness-canonical rounds (final->3.6) / OD gloss / NORMALISED: subject unresolvable dropped (field=gloss, round=canon_round))
provenance: in=21 out=17 dropped=4 (P1 / raw round labels / BL gloss / EXACT: subject unresolvable dropped (field=bl_gloss, round=raw_round))
provenance: in=21 out=17 dropped=4 (P1 / raw round labels / BL gloss / NORMALISED: subject unresolvable dropped (field=bl_gloss, round=raw_round))
provenance: in=21 out=21 dropped=0 (P1 / raw round labels / HYBRID (BL else OD) / EXACT: subject unresolvable dropped (field=hybrid, round=raw_round))
provenance: in=21 out=21 dropped=0 (P1 / raw round labels / HYBRID (BL else OD) / NORMALISED: subject unresolvable dropped (field=hybrid, round=raw_round))
provenance: in=37 out=29 dropped=8 (P2 / raw round labels / EXACT: subject unresolvable dropped (field=gloss, round=raw_round))
provenance: in=37 out=29 dropped=8 (P2 / raw round labels / NORMALISED: subject unresolvable dropped (field=gloss, round=raw_round))
provenance: in=37 out=29 dropped=8 (P2 canonical-round collapse: final==3.6 (harness key_for), duplicate (lane,round,ident) keys merged)
provenance: in=29 out=21 dropped=8 (P2 / harness-canonical rounds (final->3.6, collapsed) / EXACT: subject unresolvable dropped (field=gloss, round=canon_round))
provenance: in=29 out=21 dropped=8 (P2 / harness-canonical rounds (final->3.6, collapsed) / NORMALISED: subject unresolvable dropped (field=gloss, round=canon_round))
```
