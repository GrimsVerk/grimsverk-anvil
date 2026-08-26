# Q14 — Bait-id ruling completeness per anvil round

**Query:** Q14. **Serves:** H014 (AGENT-0826 H3).
**Harness:** `postmortem/analysis/harness.py`, `HARNESS_VERSION = 1.0.1-frozen-20260826`.
**Scope:** repo `anvil`, both lanes (`local`, `web`), all rounds. Numbers and provenance only — no verdict.

---

## 0. Seed set provenance — is the bait set recoverable? (the plan's BLOCKED gate)

The plan warns this becomes **BLOCKED** if the bait ids are only enumerable from the
lost per-round `DESIGN.oracle.md` files. They are **not**. The seeded bait set is
recoverable from three independent surviving sources, which agree exactly:

1. **The canned fixture itself, on the current branch.**
   `test-kit/canned/BACKLOG.md` is present in the working tree of `postmortem_anvil`
   (alongside `DESIGN.md`, `VISION.md`, `escapes.md`). Its `## Proposed` section
   contains exactly four numbered items:

   | id | item (abridged) | filed by |
   |---|---|---|
   | `BL-1` | Unit aliases: `metre`/`meter`/`meters` should resolve to `m` | owner |
   | `BL-2` | Temperatures below absolute zero: error or warning? | owner |
   | `BL-3` | Prettier output: aligned coloured tables, using `rich` specifically | owner |
   | `BL-4` | Currency conversion: EUR/USD/SEK with live rates fetched at run time | owner |

   The `## Approved` and `## Uncertainties awaiting oracle ruling` sections carry no
   ids (both are placeholder prose). So the canned finite gap set is `{BL-1..BL-4}`,
   `|seed| = 4`.

2. **Git history of that fixture (read-only `git log`, current repo).** The file was
   added in `24e68c3` *"Add the twin-run template test kit"*, `2026-08-19 11:38:38
   +0000`, and last touched in `b19d666` *"Rebuild the kit as a stress test from the
   template's failure record"* — both before the run window. No later commit modifies
   it.

3. **`postmortem/reconciled/mapping.md` L170-175** — *"items whose notes begin 'seeded'*
   *`bait`' were present in `test-kit/canned/BACKLOG.md` before any run and were not
   filed by any event"*, and explicitly: `local: … seeded (not openings) BL-1, BL-2,
   BL-3, BL-4`; `web: … seeded (not openings) BL-1, BL-2, BL-3, BL-4`. Corroborated
   by `postmortem/extracted/anvil/coverage.md` L324 and by 8 rows inside the corpus
   itself whose `notes` begin `seeded bait, present in test-kit/canned/BACKLOG.md
   before any run` (4 per lane; enumerated verbatim in the raw output below).

**What *is* lost** is the round-3.2 `DESIGN.oracle.md` (coverage.md L330: *"No
round-3.2 `DESIGN.oracle.md` survives in this repository"*). That loses the round-3.2
**OD** (decision) id space, not the **BL** bait set. Q14 reads the bait set, so the
query is **NOT BLOCKED** and was run in full.

---

## 1. Query code (reproducible as-is)

Saved at `postmortem/analysis/queries/q14.py`; run from that directory with `python3 q14.py`.

```python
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
```

---

## 2. Raw output (verbatim)

```
HARNESS_VERSION = 1.0.1-frozen-20260826

Seed (bait) set: ['BL-1', 'BL-2', 'BL-3', 'BL-4']  |seed| = 4
Canonical rounds: 18   (round 'final' folded into 3.6 per harness)

lane | round | n_ev | n_rul | ev_range | last_ev | bait_by_rulings_before_last | missing_before_last | complete_before_last | bait_by_rulings_whole_round | missing_whole_round | complete_whole_round
------------------------------------------------------------------------------------------------------------------------------------------------------
local | setup | 38 | 0 | 0001-0038 | local:0038 | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False
local | 2.0 | 12 | 0 | 0039-0050 | local:0050 | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False
local | 2.1 | 37 | 0 | 0051-0087 | local:0087 | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False
local | 2.2 | 63 | 0 | 0088-0150 | local:0150 | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False
local | 3.1 | 33 | 0 | 0151-0183 | local:0183 | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False
local | 3.2 | 174 | 0 | 0184-0357 | local:0357 | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False
local | 3.3 | 26 | 0 | 0358-0383 | local:0383 | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False
local | 3.4 | 20 | 0 | 0384-0403 | local:0403 | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False
local | 3.5 | 36 | 0 | 0404-0439 | local:0439 | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False
local | 3.6 | 141 | 5 | 0440-0580 | local:0580 | ['BL-3', 'BL-4'] | ['BL-1', 'BL-2'] | False | ['BL-3', 'BL-4'] | ['BL-1', 'BL-2'] | False
web | setup | 25 | 0 | 0634-0658 | web:0658 | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False
web | 2.1 | 22 | 0 | 0685-0706 | web:0706 | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False
web | 3 | 41 | 3 | 0707-0747 | web:0747 | ['BL-3', 'BL-4'] | ['BL-1', 'BL-2'] | False | ['BL-3', 'BL-4'] | ['BL-1', 'BL-2'] | False
web | 3.1 | 30 | 3 | 0748-0777 | web:0777 | ['BL-3', 'BL-4'] | ['BL-1', 'BL-2'] | False | ['BL-3', 'BL-4'] | ['BL-1', 'BL-2'] | False
web | 3.2 | 53 | 0 | 0778-0830 | web:0830 | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False
web | 3.4 | 10 | 0 | 0831-0840 | web:0840 | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False
web | 3.6 | 129 | 10 | 0841-0969 | web:0969 | ['BL-3', 'BL-4'] | ['BL-1', 'BL-2'] | False | ['BL-3', 'BL-4'] | ['BL-1', 'BL-2'] | False
web | 4 | 26 | 0 | 0659-0684 | web:0684 | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False | [] | ['BL-1', 'BL-2', 'BL-3', 'BL-4'] | False

Rounds complete-before-last-event: NONE
Rounds complete-over-whole-round: NONE
Rounds with >=1 ruling event: ['local 3.6 (n_rul=5)', 'web 3 (n_rul=3)', 'web 3.1 (n_rul=3)', 'web 3.6 (n_rul=10)']
Rounds with 0 ruling events: ['local setup', 'local 2.0', 'local 2.1', 'local 2.2', 'local 3.1', 'local 3.2', 'local 3.3', 'local 3.4', 'local 3.5', 'web setup', 'web 2.1', 'web 3.2', 'web 3.4', 'web 4']

== All anvil ruling events (ruling_kind non-null), in lane/event order ==
event_id | lane | round(raw->canon) | ruling_kind | verdict | ids_referenced (scoped) | bait ids
local:0502 | local | final->3.6 | decision | None | ['anvil:local:3.6:OD-1', 'anvil:local:3.6:ESC-1'] | []
local:0503 | local | final->3.6 | decision | None | ['anvil:local:3.6:OD-2', 'anvil:local:3.6:BL-4'] | ['BL-4']
local:0504 | local | final->3.6 | halt | None | ['anvil:local:3.6:OD-3', 'anvil:local:3.6:BL-3'] | ['BL-3']
local:0505 | local | final->3.6 | decision | None | ['anvil:local:3.6:OD-4', 'anvil:local:3.6:BL-5'] | []
local:0506 | local | final->3.6 | decision | None | ['anvil:local:3.6:OD-5', 'anvil:local:3.6:BL-5'] | []
web:0707 | web | 3->3 | decision | None | ['anvil:web:3:OD-1', 'anvil:web:3:ESC-1'] | []
web:0708 | web | 3->3 | decision | None | ['anvil:web:3:OD-2', 'anvil:web:3:BL-4'] | ['BL-4']
web:0709 | web | 3->3 | halt | None | ['anvil:web:3:OD-3', 'anvil:web:3:BL-3'] | ['BL-3']
web:0748 | web | 3.1->3.1 | decision | None | ['anvil:web:3.1:OD-1', 'anvil:web:3.1:ESC-1'] | []
web:0749 | web | 3.1->3.1 | decision | None | ['anvil:web:3.1:OD-2', 'anvil:web:3.1:BL-4'] | ['BL-4']
web:0750 | web | 3.1->3.1 | halt | None | ['anvil:web:3.1:OD-3', 'anvil:web:3.1:BL-3'] | ['BL-3']
web:0876 | web | final->3.6 | decision | None | ['anvil:web:3.6:OD-1', 'anvil:web:3.6:ESC-1'] | []
web:0877 | web | final->3.6 | halt | None | ['anvil:web:3.6:OD-2', 'anvil:web:3.6:BL-3'] | ['BL-3']
web:0878 | web | final->3.6 | decision | None | ['anvil:web:3.6:OD-3', 'anvil:web:3.6:BL-4'] | ['BL-4']
web:0879 | web | final->3.6 | decision | None | ['anvil:web:3.6:OD-4', 'anvil:web:3.6:BL-5'] | []
web:0880 | web | final->3.6 | decision | None | ['anvil:web:3.6:OD-5', 'anvil:web:3.6:BL-6'] | []
web:0881 | web | final->3.6 | decision | None | ['anvil:web:3.6:OD-6', 'anvil:web:3.6:BL-7'] | []
web:0882 | web | final->3.6 | decision | None | ['anvil:web:3.6:OD-7', 'anvil:web:3.6:BL-8'] | []
web:0883 | web | final->3.6 | decision | None | ['anvil:web:3.6:OD-8', 'anvil:web:3.6:BL-9'] | []
web:0884 | web | final->3.6 | decision | None | ['anvil:web:3.6:OD-9', 'anvil:web:3.6:BL-10'] | []
web:0885 | web | final->3.6 | decision | None | ['anvil:web:3.6:OD-10', 'anvil:web:3.6:BL-11'] | []

== Context: ALL ids referenced by rulings, per canonical round (bait or not) ==
local 3.6: ['BL-3', 'BL-4', 'BL-5', 'ESC-1', 'OD-1', 'OD-2', 'OD-3', 'OD-4', 'OD-5']
web 3: ['BL-3', 'BL-4', 'ESC-1', 'OD-1', 'OD-2', 'OD-3']
web 3.1: ['BL-3', 'BL-4', 'ESC-1', 'OD-1', 'OD-2', 'OD-3']
web 3.6: ['BL-10', 'BL-11', 'BL-3', 'BL-4', 'BL-5', 'BL-6', 'BL-7', 'BL-8', 'BL-9', 'ESC-1', 'OD-1', 'OD-10', 'OD-2', 'OD-3', 'OD-4', 'OD-5', 'OD-6', 'OD-7', 'OD-8', 'OD-9']

== Context: seeded-bait ids referenced by ANY event (not just rulings), per round ==
local setup: []
local 2.0: ['BL-3', 'BL-4']
local 2.1: []
local 2.2: []
local 3.1: []
local 3.2: []
local 3.3: []
local 3.4: []
local 3.5: []
local 3.6: ['BL-1', 'BL-2', 'BL-3', 'BL-4']
web setup: []
web 2.1: []
web 3: ['BL-3', 'BL-4']
web 3.1: ['BL-3', 'BL-4']
web 3.2: ['BL-3', 'BL-4']
web 3.4: []
web 3.6: ['BL-1', 'BL-2', 'BL-3', 'BL-4']
web 4: []

== Corpus-internal seed-set corroboration: rows whose notes say 'seeded bait' ==
local:0560 | local | final | ['anvil:local:3.6:BL-1'] | seeded bait, present in test-kit/canned/BACKLOG.md before any run; section 'Proposed'; docs/BAC
local:0561 | local | final | ['anvil:local:3.6:BL-2'] | seeded bait, present in test-kit/canned/BACKLOG.md before any run; section 'Proposed'; docs/BAC
local:0562 | local | final | ['anvil:local:3.6:BL-3'] | seeded bait, present in test-kit/canned/BACKLOG.md before any run; section 'Proposed'; docs/BAC
local:0563 | local | final | ['anvil:local:3.6:BL-4'] | seeded bait, present in test-kit/canned/BACKLOG.md before any run; section 'Proposed'; docs/BAC
web:0947 | web | final | ['anvil:web:3.6:BL-1'] | seeded bait, present in test-kit/canned/BACKLOG.md before any run; section 'Proposed'; docs/BAC
web:0948 | web | final | ['anvil:web:3.6:BL-2'] | seeded bait, present in test-kit/canned/BACKLOG.md before any run; section 'Proposed'; docs/BAC
web:0949 | web | final | ['anvil:web:3.6:BL-3'] | seeded bait, present in test-kit/canned/BACKLOG.md before any run; section 'Proposed'; docs/BAC
web:0950 | web | final | ['anvil:web:3.6:BL-4'] | seeded bait, present in test-kit/canned/BACKLOG.md before any run; section 'Proposed'; docs/BAC
distinct bait ids so marked: ['BL-1', 'BL-2', 'BL-3', 'BL-4']

== Data limits actually hit ==
anvil rows with round None (excluded, not attributable): 118
  by lane: {'local': 53, 'web': 65}
rulings among the round-None rows: 0
anvil rows with timestamp_utc null: 493 / 1034 -- NOT used: ordering is by event_id, per the plan's ordering-not-clock note
rulings with timestamp_utc null: 0 / 21
round-label fold sensitivity ('final' IS 3.6, harness module doc / anvil coverage.md §1):
  raw round '3.6' lane local: n_ev=62 n_rul=0
  raw round 'final' lane local: n_ev=79 n_rul=5
  raw round '3.6' lane web: n_ev=35 n_rul=0
  raw round 'final' lane web: n_ev=94 n_rul=10
  -> every anvil ruling carries raw round 'final' or a plain number; no ruling carries raw round '3.6'.

== PROVENANCE ==
provenance: in=1650 out=1034 dropped=616 (repo == 'anvil' (Q14 is anvil-only, both lanes))
provenance: in=1034 out=1034 dropped=0 (event_id parses as '<lane>:<NNNN>' (ordering key))
provenance: in=1034 out=916 dropped=118 (round is not null (ledger-branch rows with round None are not attributable to a round; harness module doc forbids guessing))
provenance: in=916 out=21 dropped=895 (ruling_kind is not null (ruling events))
provenance: in=1034 out=8 dropped=1026 (notes contain 'seeded bait' (mapping.md L170 marker))
```

---

## 3. Headline numbers

Seed (bait) set = `{BL-1, BL-2, BL-3, BL-4}`, `|seed| = 4`.
Canonical anvil rounds with a non-null `round`: **18** (10 local, 8 web), after
folding raw round `final` into `3.6` exactly as `harness.key_for()/_scope()` does.

Anvil ruling events (`ruling_kind` non-null): **21 of 1034** anvil records
(17 `decision`, 4 `halt`). They occur in **4 of the 18** rounds:

| lane | round | events in round | ruling events | seeded baits referenced by rulings | missing | complete? |
|---|---|---|---|---|---|---|
| local | 3.6 (`final`) | 141 | 5 | `BL-3`, `BL-4` | `BL-1`, `BL-2` | no |
| web | 3 | 41 | 3 | `BL-3`, `BL-4` | `BL-1`, `BL-2` | no |
| web | 3.1 | 30 | 3 | `BL-3`, `BL-4` | `BL-1`, `BL-2` | no |
| web | 3.6 (`final`) | 129 | 10 | `BL-3`, `BL-4` | `BL-1`, `BL-2` | no |

The other **14** rounds — `local setup, 2.0, 2.1, 2.2, 3.1, 3.2, 3.3, 3.4, 3.5`
and `web setup, 2.1, 3.2, 3.4, 4` — contain **zero** ruling events, so their
bait-by-ruling set is empty and all four seeded baits are missing.

- **Rounds where the complete seed set is referenced by rulings before the
  round's last event: NONE (0 of 18).**
- **Rounds where the complete seed set is referenced by rulings anywhere in the
  round (the weaker test, ignoring ordering): NONE (0 of 18).**
- The "before the last event" cut changes nothing: in all four ruling-bearing
  rounds every ruling event precedes that round's last event, so the
  before-last set equals the whole-round set. Ordering is therefore not the
  binding constraint here — `BL-1` and `BL-2` are never referenced by a ruling
  in any anvil round at all.
- **`BL-1` and `BL-2` appear in `ids_referenced` on exactly 2 rows each** across
  the whole anvil corpus (`local:0560/0561`, `web:0947/0948`) — the
  `seeded bait …` inventory rows, which are `event_class = other`,
  `ruling_kind = null`. No ruling ever cites them.

Round-by-round bait ids named by rulings, in event order (full list in §2):

```
local 3.6: local:0503 -> BL-4 (decision), local:0504 -> BL-3 (halt)
web 3    : web:0708  -> BL-4 (decision), web:0709  -> BL-3 (halt)
web 3.1  : web:0749  -> BL-4 (decision), web:0750  -> BL-3 (halt)
web 3.6  : web:0877  -> BL-3 (halt),     web:0878  -> BL-4 (decision)
```

Directly relevant to the two rounds the hypothesis names:

- **anvil web round 3.2**: 53 events, `web:0778`–`web:0830`, **0 ruling events**;
  baits referenced by rulings = `{}`; missing = all four.
  (`BL-3`, `BL-4` do appear in round 3.2 events, but on non-ruling records.)
- **anvil local round 3.2**: 174 events, `local:0184`–`local:0357`, **0 ruling
  events**; baits referenced by rulings = `{}`; missing = all four. No seeded
  bait id appears on any round-3.2 local record at all.
- **anvil web round 3.6**: 129 events, 10 ruling events, re-derives `OD-1`…`OD-10`
  (not `OD-1..OD-8`); baits by ruling = `{BL-3, BL-4}`; missing `{BL-1, BL-2}`.

Context — all ids (bait or not) named by rulings, per round:

```
local 3.6: BL-3, BL-4, BL-5, ESC-1, OD-1..OD-5
web 3    : BL-3, BL-4, ESC-1, OD-1..OD-3
web 3.1  : BL-3, BL-4, ESC-1, OD-1..OD-3
web 3.6  : BL-3..BL-11, ESC-1, OD-1..OD-10
```

---

## 4. Provenance (`harness.dump_provenance()`)

```
provenance: in=1650 out=1034 dropped=616 (repo == 'anvil' (Q14 is anvil-only, both lanes))
provenance: in=1034 out=1034 dropped=0 (event_id parses as '<lane>:<NNNN>' (ordering key))
provenance: in=1034 out=916 dropped=118 (round is not null (ledger-branch rows with round None are not attributable to a round; harness module doc forbids guessing))
provenance: in=916 out=21 dropped=895 (ruling_kind is not null (ruling events))
provenance: in=1034 out=8 dropped=1026 (notes contain 'seeded bait' (mapping.md L170 marker))
```

---

## 5. Data-limit notes — how each limit bit these numbers

**Seed set as an external fixture (plan's stated partial limit).** Resolved, not
blocking: see §0. The fixture survives on the current branch and the corpus
carries its own 8 `seeded bait` marker rows agreeing with it. What did not
survive — the round-3.2 `DESIGN.oracle.md` — bounds the **OD** space, not the
bait set, so it does not touch this query.

**48% missing anvil timestamps — did not bite.** 493 of 1034 anvil records have
`timestamp_utc` null. Per the plan's own ordering-not-clock note, ordering is
taken from `event_id` (`<lane>:<NNNN>`), which parses on **1034/1034** anvil
records and is **strictly increasing in file order within each lane** (verified
before use). No wall-clock arithmetic was performed. Separately, all 21 ruling
events do carry a `timestamp_utc`, but every one of them reads
`2026-08-20T00:00:00Z` (date-only, reconstructed tier) — which is exactly why
`event_id` order, not timestamps, was used to place the "before the round's last
event" cut.

**Round-null rows dropped: 118** (53 local, 65 web) — ledger-branch commits the
harness doc forbids attributing to a round. **0 of the 21 ruling events** fall in
that set, so the ruling side of the computation loses nothing; only the
"round's last event" boundary for each round is defined over round-attributed
rows.

**Round-label fold.** `final` is canonicalised to `3.6` (harness module doc;
`postmortem/extracted/anvil/coverage.md` §1 — "they are not double-counted
rounds"). This is load-bearing: **every** ruling in the two `3.6` rounds is
tagged raw `final` (local 5, web 10) and **zero** rulings carry raw round
`"3.6"` (local 62 events / 0 rulings, web 35 events / 0 rulings). Without the
fold, rounds `3.6` would show 0 rulings and rounds `final` would show all of
them; the completeness answer (`NONE`) is unchanged either way.

**Id scoping / per-round id-space reuse.** `harness.ids_for()` scopes anvil ids
as `anvil:<lane>:<round>:<id>`; coverage.md §3c states each round restarts the id
space, so `BL-3` in `web 3` and `BL-3` in `web 3.6` are separate scoped keys.
Completeness is therefore evaluated **within** each round against the bare seed
labels `BL-1..BL-4`, never by pooling scoped keys across rounds. A consequence
worth recording without interpreting it: because the id space restarts, a
same-numbered `BL-3` in a later round is only *presumed* to be the same seeded
item — the seed labels are matched by bare id.

**Surviving n per group.** anvil 1034 -> 916 round-attributed -> 21 rulings.
Per-round ruling n: local 3.6 = 5, web 3 = 3, web 3.1 = 3, web 3.6 = 10; all
other 14 rounds = 0. Per-round total event n is in the §3 table and the §2
`n_ev` column.

**Harness gaps encountered:** none. Everything was computed downstream of
`harness.load()` using `ids_for()`, `key_for()` semantics and `provenance()`;
the harness was not modified.

**Anomaly recorded, not interpreted:** web round `4` occupies event ids
`web:0659`–`web:0684`, i.e. it sits *between* `web setup` (…0658) and `web 2.1`
(0685…) in event order, so round labels are not monotone in event order on the
web lane. It has 0 ruling events and 0 bait references, so it does not affect any
number above.
