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
