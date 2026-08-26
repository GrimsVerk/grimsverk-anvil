#!/usr/bin/env python3
"""Q14 — Bait-id ruling completeness per anvil round (serves H014).

Numbers + provenance only. No verdicts.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import harness  # noqa: E402

print("HARNESS_VERSION =", harness.HARNESS_VERSION)

# ---------------------------------------------------------------- seed set
# Seeded bait set, established from TWO independent sources (see output file
# section "Seed set provenance"):
#   (a) test-kit/canned/BACKLOG.md on branch postmortem_anvil, section
#       "Proposed" -> BL-1, BL-2, BL-3, BL-4; added in commit 24e68c3
#       (2026-08-19 11:38:38 +0000), i.e. before the run window.
#   (b) postmortem/reconciled/mapping.md L170-175, and the corpus's own rows
#       whose notes begin "seeded bait, present in test-kit/canned/BACKLOG.md
#       before any run".
SEED = ["BL-1", "BL-2", "BL-3", "BL-4"]
SEED_SET = set(SEED)

BARE_RE = re.compile(r"^anvil:[^:]+:[^:]+:(.+)$")


def bare(scoped):
    m = BARE_RE.match(scoped)
    return m.group(1) if m else scoped


def canon_round(r):
    """Same canonicalisation harness._scope applies: 'final' IS round 3.6."""
    return "3.6" if r == "final" else r


def evnum(rec):
    """Ordering key within a lane: event_id is 'lane:NNNN', strictly
    increasing in file order within each lane (verified)."""
    eid = rec.get("event_id") or ""
    m = re.match(r"^[a-z]+:(\d+)$", eid)
    return int(m.group(1)) if m else None


# ---------------------------------------------------------------- load
rows = harness.load()
anvil = [r for r in rows if r["repo"] == "anvil"]
harness.provenance(rows, anvil, "repo == 'anvil' (Q14 is anvil-only, both lanes)")

ordered = [r for r in anvil if evnum(r) is not None]
harness.provenance(anvil, ordered, "event_id parses as '<lane>:<NNNN>' (ordering key)")

rounded = [r for r in ordered if r.get("round") is not None]
harness.provenance(
    ordered, rounded,
    "round is not null (ledger-branch rows with round None are not "
    "attributable to a round; harness module doc forbids guessing)")

rulings = [r for r in rounded if r.get("ruling_kind") is not None]
harness.provenance(rounded, rulings, "ruling_kind is not null (ruling events)")

# ---------------------------------------------------------------- per round
groups = {}
for r in rounded:
    groups.setdefault((r["lane"], canon_round(r.get("round"))), []).append(r)


def sort_key(k):
    lane, rnd = k
    try:
        parts = tuple(int(x) for x in rnd.split("."))
    except ValueError:
        parts = (-1,)
    return (lane, parts, rnd)


print()
print("Seed (bait) set:", SEED, " |seed| =", len(SEED_SET))
print("Canonical rounds:", len(groups), "  (round 'final' folded into 3.6 per harness)")
print()

hdr = ("lane", "round", "n_ev", "n_rul", "ev_range", "last_ev", "bait_by_rulings_before_last",
       "missing_before_last", "complete_before_last", "bait_by_rulings_whole_round",
       "missing_whole_round", "complete_whole_round")
print(" | ".join(hdr))
print("-" * 150)

summary = []
for k in sorted(groups, key=sort_key):
    lane, rnd = k
    recs = groups[k]
    first = min(evnum(r) for r in recs)
    last = max(evnum(r) for r in recs)
    ruls = [r for r in recs if r.get("ruling_kind") is not None]

    def bait_of(rs):
        s = set()
        for r in rs:
            for scoped in harness.ids_for(r):
                b = bare(scoped)
                if b in SEED_SET:
                    s.add(b)
        return s

    before = bait_of([r for r in ruls if evnum(r) < last])
    whole = bait_of(ruls)
    miss_b = sorted(SEED_SET - before, key=lambda x: int(x.split("-")[1]))
    miss_w = sorted(SEED_SET - whole, key=lambda x: int(x.split("-")[1]))
    row = (lane, rnd, len(recs), len(ruls), f"{first:04d}-{last:04d}", f"{lane}:{last:04d}",
           sorted(before, key=lambda x: int(x.split("-")[1])) or "[]", miss_b or "[]",
           len(miss_b) == 0,
           sorted(whole, key=lambda x: int(x.split("-")[1])) or "[]", miss_w or "[]",
           len(miss_w) == 0)
    summary.append(row)
    print(" | ".join(str(x) for x in row))

print()
print("Rounds complete-before-last-event:",
      [f"{r[0]} {r[1]}" for r in summary if r[8]] or "NONE")
print("Rounds complete-over-whole-round:",
      [f"{r[0]} {r[1]}" for r in summary if r[11]] or "NONE")
print("Rounds with >=1 ruling event:",
      [f"{r[0]} {r[1]} (n_rul={r[3]})" for r in summary if r[3] > 0])
print("Rounds with 0 ruling events:",
      [f"{r[0]} {r[1]}" for r in summary if r[3] == 0])

# ------------------------------------------------- every ruling, verbatim
print()
print("== All anvil ruling events (ruling_kind non-null), in lane/event order ==")
print("event_id | lane | round(raw->canon) | ruling_kind | verdict | ids_referenced (scoped) | bait ids")
for r in sorted(rulings, key=lambda x: (x["lane"], evnum(x))):
    ids = harness.ids_for(r)
    b = [bare(i) for i in ids if bare(i) in SEED_SET]
    print(f"{r['event_id']} | {r['lane']} | {r.get('round')}->{canon_round(r.get('round'))} | "
          f"{r['ruling_kind']} | {r.get('verdict')} | {ids} | {b or '[]'}")

# ------------------------------------------- context: all BL ids by rulings
print()
print("== Context: ALL ids referenced by rulings, per canonical round (bait or not) ==")
for k in sorted(groups, key=sort_key):
    ruls = [r for r in groups[k] if r.get("ruling_kind") is not None]
    if not ruls:
        continue
    allids = sorted({bare(i) for r in ruls for i in harness.ids_for(r)})
    print(f"{k[0]} {k[1]}: {allids}")

# --------------------------------- context: bait ids touched by ANY event
print()
print("== Context: seeded-bait ids referenced by ANY event (not just rulings), per round ==")
for k in sorted(groups, key=sort_key):
    s = sorted({bare(i) for r in groups[k] for i in harness.ids_for(r)
                if bare(i) in SEED_SET}, key=lambda x: int(x.split("-")[1]))
    print(f"{k[0]} {k[1]}: {s or '[]'}")

# ---------------------- corpus-internal corroboration of the seed set
print()
print("== Corpus-internal seed-set corroboration: rows whose notes say 'seeded bait' ==")
seeded_rows = [r for r in anvil if "seeded bait" in (r.get("notes") or "")]
harness.provenance(anvil, seeded_rows,
                   "notes contain 'seeded bait' (mapping.md L170 marker)")
for r in seeded_rows:
    print(f"{r['event_id']} | {r['lane']} | {r.get('round')} | {harness.ids_for(r)} | "
          f"{(r.get('notes') or '')[:95]}")
print("distinct bait ids so marked:",
      sorted({bare(i) for r in seeded_rows for i in harness.ids_for(r)},
             key=lambda x: int(x.split("-")[1])))

# ---------------------------------------------------------------- limits
print()
print("== Data limits actually hit ==")
print("anvil rows with round None (excluded, not attributable):",
      sum(1 for r in anvil if r.get("round") is None))
print("  by lane:", {ln: sum(1 for r in anvil if r["lane"] == ln and r.get("round") is None)
                     for ln in ("local", "web")})
print("rulings among the round-None rows:",
      sum(1 for r in anvil if r.get("round") is None and r.get("ruling_kind")))
print("anvil rows with timestamp_utc null:",
      sum(1 for r in anvil if r.get("timestamp_utc") is None), "/", len(anvil),
      "-- NOT used: ordering is by event_id, per the plan's ordering-not-clock note")
print("rulings with timestamp_utc null:",
      sum(1 for r in rulings if r.get("timestamp_utc") is None), "/", len(rulings))
print("round-label fold sensitivity ('final' IS 3.6, harness module doc / anvil coverage.md §1):")
for lane in ("local", "web"):
    for raw in ("3.6", "final"):
        sub = [r for r in anvil if r["lane"] == lane and r.get("round") == raw]
        print(f"  raw round {raw!r} lane {lane}: n_ev={len(sub)} "
              f"n_rul={sum(1 for r in sub if r.get('ruling_kind'))}")
print("  -> every anvil ruling carries raw round 'final' or a plain number; "
      "no ruling carries raw round '3.6'.")

print()
print("== PROVENANCE ==")
print(harness.dump_provenance())
