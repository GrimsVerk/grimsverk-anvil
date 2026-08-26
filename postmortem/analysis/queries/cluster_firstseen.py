"""cluster_firstseen.py — shared cluster intermediate: corpus-wide FIRST-SEEN
table of repo-scoped id keys.

Built on the frozen harness (harness.py, HARNESS_VERSION 1.0.1-frozen-20260826).
Ids are read ONLY through harness.ids_for(); ids_referenced is never touched raw.

ORDERING RULE (verbatim, also stored in the JSON's meta.ordering_rule):

    Events are ordered WITHIN EACH REPO by (effective_ts, file_index), where
    file_index is the record's 0-based position in harness.load() file order.
    effective_ts is the record's own timestamp_utc when that is non-null
    (anchor="direct"); when timestamp_utc is null, effective_ts is the
    timestamp_utc of the nearest PRECEDING timestamped event in the same
    (repo, lane) in file order, or, if no timestamped event precedes it in
    that (repo, lane), of the nearest FOLLOWING one (anchor="interpolated").

Output: cluster-firstseen-intermediate.json next to this file.

Reuse from another worker:

    from cluster_firstseen import build
    table, meta, ordered = build()          # or json.load the .json file
    entry = table["mobo:local:BL-15"]       # first-seen record for that key

`ordered` is [(repo, file_index, effective_ts_iso, anchor), ...] in ordering
order, provided for workers that need the same ordering for other purposes.
"""

import json
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(_HERE.parent))  # postmortem/analysis

import harness  # noqa: E402

OUT_PATH = _HERE / "cluster-firstseen-intermediate.json"

ORDERING_RULE = (
    "Events are ordered within each repo by (effective_ts, file_index), where "
    "file_index is the record's 0-based position in harness.load() file order; "
    "effective_ts is the record's own timestamp_utc when non-null (anchor "
    "\"direct\"), and otherwise the timestamp_utc of the nearest PRECEDING "
    "timestamped event in the same (repo, lane) in file order, falling back to "
    "the nearest FOLLOWING timestamped event in the same (repo, lane) when none "
    "precedes it (anchor \"interpolated\"); the first event carrying a scoped id "
    "key under that order is that key's first-seen event."
)

_CARRY = (
    "event_id", "repo", "lane", "round", "iteration", "phase",
    "event_class", "event_subclass",
)


def _effective(rows):
    """Attach _file_index, _eff_ts (iso str or None) and _anchor to every row."""
    for i, r in enumerate(rows):
        r["_file_index"] = i

    by_lane = {}
    for r in rows:
        by_lane.setdefault((r["repo"], r["lane"]), []).append(r)

    for group in by_lane.values():
        # group is already in file order (rows enumerated in file order)
        n = len(group)
        prev = [None] * n
        last = None
        for i, r in enumerate(group):
            prev[i] = last
            if r.get("timestamp_utc") is not None:
                last = r["timestamp_utc"]
        nxt = [None] * n
        following = None
        for i in range(n - 1, -1, -1):
            nxt[i] = following
            if group[i].get("timestamp_utc") is not None:
                following = group[i]["timestamp_utc"]
        for i, r in enumerate(group):
            own = r.get("timestamp_utc")
            if own is not None:
                r["_eff_ts"], r["_anchor"] = own, "direct"
            elif prev[i] is not None:
                r["_eff_ts"], r["_anchor"] = prev[i], "interpolated"
            elif nxt[i] is not None:
                r["_eff_ts"], r["_anchor"] = nxt[i], "interpolated"
            else:
                # no timestamped event anywhere in this (repo, lane)
                r["_eff_ts"], r["_anchor"] = None, "unanchored"
    return rows


def _sort_key(r):
    # unanchored rows sort last within their repo, by file order
    eff = r["_eff_ts"]
    return (1, "", r["_file_index"]) if eff is None else (0, eff, r["_file_index"])


def build():
    rows = _effective(harness.load())

    per_repo = {}
    for r in rows:
        per_repo.setdefault(r["repo"], []).append(r)
    ordered_rows = []
    for repo in sorted(per_repo):
        ordered_rows.extend(sorted(per_repo[repo], key=_sort_key))

    table = {}
    n_with_ids = 0
    n_id_mentions = 0
    for r in ordered_rows:
        keys = harness.ids_for(r)
        if keys:
            n_with_ids += 1
            n_id_mentions += len(keys)
        for k in keys:
            if k not in table:
                entry = {f: r.get(f) for f in _CARRY}
                entry["file_index"] = r["_file_index"]
                entry["timestamp_utc"] = r.get("timestamp_utc")
                entry["effective_ts"] = r["_eff_ts"]
                entry["anchor"] = r["_anchor"]
                table[k] = entry

    anchors = {"direct": 0, "interpolated": 0, "unanchored": 0}
    for r in rows:
        anchors[r["_anchor"]] += 1
    fs_anchors = {"direct": 0, "interpolated": 0, "unanchored": 0}
    for e in table.values():
        fs_anchors[e["anchor"]] += 1

    meta = {
        "produced_by": "postmortem/analysis/queries/cluster_firstseen.py",
        "harness_version": harness.HARNESS_VERSION,
        "ordering_rule": ORDERING_RULE,
        "total_events": len(rows),
        "events_with_at_least_one_id": n_with_ids,
        "total_id_mentions": n_id_mentions,
        "distinct_scoped_keys": len(table),
        "first_seen_entries_with_interpolated_anchor": fs_anchors["interpolated"],
        "first_seen_entries_with_direct_anchor": fs_anchors["direct"],
        "first_seen_entries_unanchored": fs_anchors["unanchored"],
        "all_events_anchor_counts": anchors,
        "events_with_null_timestamp_utc": sum(
            1 for r in rows if r.get("timestamp_utc") is None
        ),
        "entry_fields": ["event_id", "file_index", "timestamp_utc", "effective_ts",
                         "anchor", "repo", "lane", "round", "iteration", "phase",
                         "event_class", "event_subclass"],
        "key_shapes": {
            "anvil": "anvil:<lane>:<round>:<family>-<n>  (round 'final' -> '3.6')",
            "mobo": "mobo:<lane-pair>:<family>-<n>  (local|ledger-local|runner -> local; web|ledger-web -> web)",
        },
        "notes": [
            "Scoped keys come from harness.ids_for(); ids_referenced was never read raw.",
            "Keys are repo-scoped, so a key never spans repos and per-repo ordering is sufficient for corpus-wide first appearance.",
            "anchor 'unanchored' means the whole (repo, lane) had no timestamped event; such rows sort last within their repo.",
        ],
    }

    ordered = [
        (r["repo"], r["_file_index"], r["_eff_ts"], r["_anchor"]) for r in ordered_rows
    ]
    return table, meta, ordered


def main():
    table, meta, ordered = build()
    harness.provenance(
        meta["total_events"], meta["events_with_at_least_one_id"],
        "first-seen build: events carrying >=1 scoped id via harness.ids_for()",
    )
    OUT_PATH.write_text(
        json.dumps({"meta": meta, "first_seen": table}, indent=1, sort_keys=True),
        encoding="utf-8",
    )
    print(json.dumps(meta, indent=2))
    print("wrote", OUT_PATH)


if __name__ == "__main__":
    main()
