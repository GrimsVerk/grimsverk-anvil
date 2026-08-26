#!/usr/bin/env python3
"""make_shards.py — pass-two step 2 preparation.

Cuts postmortem/reconciled/events_unified.jsonl into worker shards. Sharding unit is
(repo, lane, round); groups are merged into shards of <=150 records without
ever mixing the two repos in one shard, and groups over ~150 are split at an
iteration boundary (never mid-iteration). Records keep file order.

Outputs:
  postmortem/glossed/work/shards-in/<name>.jsonl
  postmortem/glossed/work/shard-manifest.json
"""
import collections
import json
from pathlib import Path

ROOT = Path("/home/loke/code/GrimsVerk/grimsverk-anvil")
OUT = ROOT / "postmortem/glossed/work/shards-in"

# shard name -> list of (lane, round) groups, in file order; repo prefix on
# the name fixes the repo. Groups over 150 records carry a split marker.
PLAN = {
    "mobo": [
        ("mobo-local-a", [("local", None)], "first half"),
        ("mobo-local-b", [("local", None)], "second half"),
        ("mobo-web-a", [("web", None)], "first half"),
        ("mobo-web-b", [("web", None)], "second half"),
        ("mobo-ledger-local", [("ledger-local", None)], None),
        ("mobo-ledger-web", [("ledger-web", None)], None),
        ("mobo-runner", [("runner", None)], None),
    ],
    "anvil": [
        ("anvil-local-rsetup+2.0+2.1+2.2",
         [("local", "setup"), ("local", "2.0"), ("local", "2.1"),
          ("local", "2.2")], None),
        ("anvil-local-r3.1+3.2a",
         [("local", "3.1"), ("local", "3.2")], "3.2 first half"),
        ("anvil-local-r3.2b+3.3",
         [("local", "3.2"), ("local", "3.3")], "3.2 second half"),
        ("anvil-local-r3.4+3.5+3.6",
         [("local", "3.4"), ("local", "3.5"), ("local", "3.6")], None),
        ("anvil-local-rfinal+none",
         [("local", "final"), ("local", None)], None),
        ("anvil-web-rsetup+4+2.1",
         [("web", "setup"), ("web", "4"), ("web", "2.1")], None),
        ("anvil-web-r3+3.1+3.2",
         [("web", "3"), ("web", "3.1"), ("web", "3.2")], None),
        ("anvil-web-r3.4+3.6+final",
         [("web", "3.4"), ("web", "3.6"), ("web", "final")], None),
        ("anvil-web-rnone", [("web", None)], None),
    ],
}


def split_at_iteration_boundary(rows):
    """Split a list of (idx, rec) roughly in half, at a point where the
    iteration value changes (or either side has none). Never mid-iteration."""
    n = len(rows)
    target = n // 2
    best = None
    for cut in range(1, n):
        a, b = rows[cut - 1][1], rows[cut][1]
        ia, ib = a.get("iteration"), b.get("iteration")
        boundary = ia is None or ib is None or ia != ib
        if boundary:
            if best is None or abs(cut - target) < abs(best - target):
                best = cut
    if best is None:
        raise SystemExit("FATAL: no iteration boundary found to split at")
    return rows[:best], rows[best:]


def main():
    recs = [json.loads(l) for l in
            open(ROOT / "postmortem/reconciled/events_unified.jsonl")]
    by_group = collections.defaultdict(list)
    for idx, r in enumerate(recs):
        by_group[(r["repo"], r["lane"], r["round"])].append((idx, r))

    OUT.mkdir(parents=True, exist_ok=True)
    manifest = {}
    seen = set()
    # resolve the two-part splits first
    split_halves = {}
    for repo, lane, rnd, name_a, name_b in [
            ("mobo", "local", None, "mobo-local-a", "mobo-local-b"),
            ("mobo", "web", None, "mobo-web-a", "mobo-web-b"),
            ("anvil", "local", "3.2",
             "anvil-local-r3.1+3.2a", "anvil-local-r3.2b+3.3")]:
        a, b = split_at_iteration_boundary(by_group[(repo, lane, rnd)])
        split_halves[(name_a, (lane, rnd))] = a
        split_halves[(name_b, (lane, rnd))] = b

    for repo, shards in PLAN.items():
        for name, groups, note in shards:
            rows = []
            for lane, rnd in groups:
                key = (name, (lane, rnd))
                if key in split_halves:
                    rows.extend(split_halves[key])
                else:
                    rows.extend(by_group[(repo, lane, rnd)])
            rows.sort(key=lambda t: t[0])   # file order
            path = OUT / f"{name}.jsonl"
            with open(path, "w", encoding="utf-8") as f:
                for _, r in rows:
                    f.write(json.dumps(r, ensure_ascii=False) + "\n")
            for idx, r in rows:
                assert idx not in seen, f"record {idx} in two shards"
                seen.add(idx)
            manifest[name] = {
                "repo": repo,
                "groups": [f"{l}/{rnd if rnd is not None else 'null'}"
                           for l, rnd in groups],
                "note": note,
                "records": len(rows),
                "first_event": rows[0][1]["event_id"],
                "last_event": rows[-1][1]["event_id"],
            }
            print(f"{name:35s} {len(rows):4d}  "
                  f"{rows[0][1]['event_id']} .. {rows[-1][1]['event_id']}")

    assert len(seen) == len(recs) == 1650, (len(seen), len(recs))
    (ROOT / "postmortem/glossed/work/shard-manifest.json").write_text(
        json.dumps(manifest, indent=1, ensure_ascii=False) + "\n",
        encoding="utf-8")
    print(f"total {len(seen)} records in {len(manifest)} shards — OK")


if __name__ == "__main__":
    main()
