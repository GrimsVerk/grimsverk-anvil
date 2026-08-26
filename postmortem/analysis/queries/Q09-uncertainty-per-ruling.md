# Q09 — New uncertainty ids filed within two iterations after each mobo ruling

**Query id:** Q09
**Hypotheses served:** H007 (AGENT-ROUND2 H7)
**Harness:** `postmortem/analysis/harness.py`, `HARNESS_VERSION = 1.0.1-frozen-20260826`
**Cluster intermediate produced/consumed:** `postmortem/analysis/queries/cluster-firstseen-intermediate.json`
(built by `cluster_firstseen.py` — corpus-wide FIRST-SEEN table of repo-scoped id keys, shared with three other workers)

Numbers and provenance only. No verdicts.

---

## 1. Query code (reproducible as-is)

Two files. Run from `postmortem/analysis/queries/`:
`python3 cluster_firstseen.py` (builds the shared intermediate), then `python3 q09.py`.

### 1a. `cluster_firstseen.py` — shared cluster intermediate (Deliverable 1)

```python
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
```

### 1b. `q09.py` — the query (Deliverable 2)

```python
"""Q09 — New uncertainty ids filed within two iterations after each mobo ruling.

Serves H007. Numbers + provenance only; no verdicts.

Uses the frozen harness (harness.py 1.0.1-frozen-20260826) and the cluster's
shared first-seen intermediate (cluster_firstseen.py / .json).
"""

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

_HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(_HERE.parent))
sys.path.insert(0, str(_HERE))

import harness                    # noqa: E402
from cluster_firstseen import build  # noqa: E402

OUT = []


def p(*a):
    line = " ".join(str(x) for x in a)
    OUT.append(line)
    print(line)


first_seen, fs_meta, _ordered = build()
rows = harness.load()

p("harness:", harness.HARNESS_VERSION)
p("first-seen intermediate: distinct_scoped_keys=%d interpolated_first_seen=%d"
  % (fs_meta["distinct_scoped_keys"],
     fs_meta["first_seen_entries_with_interpolated_anchor"]))
p("")

# ---------------------------------------------------------------- field audit
p("=== FIELD AUDIT: ruling_kind ===")
rk_all = Counter(r.get("ruling_kind") for r in rows)
p("ruling_kind over all 1650 records:", dict(rk_all))
mobo_all = [r for r in rows if r["repo"] == "mobo"]
harness.provenance(rows, mobo_all, 'repo == "mobo" (= find_best_mobo)')
rk_mobo_nonnull = [r for r in mobo_all if r.get("ruling_kind") is not None]
p("mobo records:", len(mobo_all))
p("mobo records with NON-NULL ruling_kind:", len(rk_mobo_nonnull))
p("mobo records with NULL ruling_kind:",
  sum(1 for r in mobo_all if r.get("ruling_kind") is None))
p("=> ruling_kind is NULL on 616/616 mobo rows; the field's 21 non-null values "
  "(decision=17, halt=4) are all repo==anvil. The plan's primary selector is "
  "therefore unusable on mobo; substitute selector = event_class=='ruling_issued'.")
harness.provenance(len(mobo_all), len(rk_mobo_nonnull),
                   "plan's primary selector ruling_kind non-null on mobo: 0 survivors")
p("")

# ------------------------------------------------------------ record selection
rulings = [r for r in mobo_all if r.get("event_class") == "ruling_issued"]
harness.provenance(mobo_all, rulings,
                   'substitute ruling selector: event_class == "ruling_issued" (mobo)')
uncs = [r for r in mobo_all if r.get("event_class") == "uncertainty_opened"]
harness.provenance(mobo_all, uncs,
                   'uncertainty-filing selector: event_class == "uncertainty_opened" (mobo)')

p("=== SELECTED RECORDS ===")
p("mobo rulings (event_class=='ruling_issued'):", len(rulings))
p("  by lane:", dict(Counter(r["lane"] for r in rulings)))
p("mobo uncertainty filings (event_class=='uncertainty_opened'):", len(uncs))
p("  by lane:", dict(Counter(r["lane"] for r in uncs)))
p("")

# ------------------------------------------------------------ iteration audit
rul_it = [r for r in rulings if r.get("iteration") is not None]
unc_it = [r for r in uncs if r.get("iteration") is not None]
p("=== ITERATION COVERAGE (the windowing field) ===")
p("rulings with non-null iteration: %d / %d" % (len(rul_it), len(rulings)))
p("  ruling iteration histogram (incl. None):",
  dict(sorted(Counter(r.get("iteration") for r in rulings).items(),
              key=lambda kv: (kv[0] is not None, kv[0]))))
p("uncertainty filings with non-null iteration: %d / %d" % (len(unc_it), len(uncs)))
p("  uncertainty iteration histogram (incl. None):",
  dict(sorted(Counter(r.get("iteration") for r in uncs).items(),
              key=lambda kv: (kv[0] is not None, kv[0]))))
harness.provenance(rulings, rul_it,
                   "rulings dropped as UNUSABLE: iteration is null, no window definable")
harness.provenance(uncs, unc_it,
                   "uncertainty filings dropped as UNWINDOWABLE: iteration is null")
p("")

p("=== ALL 8 mobo uncertainty_opened RECORDS (full enumeration) ===")
for r in sorted(uncs, key=lambda x: (x["lane"], x["event_id"])):
    ks = harness.ids_for(r)
    new = [k for k in ks if first_seen.get(k, {}).get("event_id") == r["event_id"]]
    p("  %-18s lane=%-12s iter=%-5s ts=%s phase=%-10s id_mentions=%2d "
      "distinct_keys=%2d new_here=%d %s"
      % (r["event_id"], r["lane"], r.get("iteration"), r.get("timestamp_utc"),
         r.get("phase"), len(ks), len(set(ks)), len(set(new)), sorted(set(new))))
p("")

p("=== ALL 28 mobo ruling_issued RECORDS (full enumeration) ===")
for r in sorted(rulings, key=lambda x: (x["lane"], x["event_id"])):
    p("  %-18s lane=%-12s iter=%-5s ts=%s phase=%-10s subclass=%s"
      % (r["event_id"], r["lane"], r.get("iteration"), r.get("timestamp_utc"),
         r.get("phase"), r.get("event_subclass")))
p("")

# ------------------------------------------------------------------ statistic
_PAIR = {"local": "local", "ledger-local": "local", "runner": "local",
         "web": "web", "ledger-web": "web"}


def new_keys_at(rec):
    """Distinct scoped ids on `rec` whose corpus-wide first appearance IS `rec`."""
    return {k for k in harness.ids_for(rec)
            if first_seen.get(k, {}).get("event_id") == rec["event_id"]}


def run(window, lane_mode, label):
    """window: 'strict' = unc.iteration in {r+1, r+2};
              'inclusive' = unc.iteration in {r, r+1, r+2}.
       lane_mode: 'raw' = identical lane string; 'paired' = harness mobo lane pair."""
    per_ruling = []
    for r in rul_it:
        it = r["iteration"]
        lo = it + 1 if window == "strict" else it
        hi = it + 2
        found = set()
        matched = []
        for u in unc_it:
            same = (u["lane"] == r["lane"]) if lane_mode == "raw" else (
                _PAIR.get(u["lane"], u["lane"]) == _PAIR.get(r["lane"], r["lane"]))
            if not same:
                continue
            if not (lo <= u["iteration"] <= hi):
                continue
            matched.append(u["event_id"])
            found |= new_keys_at(u)
        per_ruling.append({
            "event_id": r["event_id"], "lane": r["lane"], "iteration": it,
            "window": [lo, hi], "matched_uncertainty_events": matched,
            "new_id_count": len(found), "new_ids": sorted(found),
        })

    p("--- %s ---" % label)
    p("  usable rulings (non-null iteration): %d ; dropped as unusable: %d"
      % (len(per_ruling), len(rulings) - len(per_ruling)))
    for e in per_ruling:
        p("  %-18s lane=%-6s iter=%-3s window=[%d,%d] matched=%-20s new_ids=%d %s"
          % (e["event_id"], e["lane"], e["iteration"], e["window"][0], e["window"][1],
             ",".join(e["matched_uncertainty_events"]) or "-",
             e["new_id_count"], e["new_ids"] or ""))
    tot = sum(e["new_id_count"] for e in per_ruling)
    mean = tot / len(per_ruling) if per_ruling else float("nan")
    p("  TOTAL new ids = %d over n=%d usable rulings -> MEAN = %.4f"
      % (tot, len(per_ruling), mean))
    by_lane = defaultdict(list)
    for e in per_ruling:
        by_lane[e["lane"]].append(e["new_id_count"])
    for ln in sorted(by_lane):
        v = by_lane[ln]
        p("  lane %-6s n=%d total=%d mean=%.4f" % (ln, len(v), sum(v), sum(v) / len(v)))
    p("")
    return per_ruling, mean


p("=== STATISTIC ===")
primary, mean_primary = run("strict", "raw",
                            "PRIMARY: strictly-after window {iter+1, iter+2}, exact lane match")
alt_incl, mean_incl = run("inclusive", "raw",
                          "ALT-A: inclusive window {iter, iter+1, iter+2}, exact lane match")
alt_pair, mean_pair = run("strict", "paired",
                          "ALT-B: strictly-after window, harness mobo lane PAIR match "
                          "(ledger-local/runner->local, ledger-web->web)")
alt_both, mean_both = run("inclusive", "paired",
                          "ALT-C: inclusive window + lane PAIR match")

p("=== ALTERNATIVE READING: iteration null => UNUSABLE (no time substitution) ===")
p("rulings with null iteration counted as UNUSABLE (not as zero): %d"
  % (len(rulings) - len(rul_it)))
p("uncertainty filings with null iteration, permanently outside every window: %d / %d"
  % (len(uncs) - len(unc_it), len(uncs)))
p("distinct new ids carried by those 7 unwindowable uncertainty filings "
  "(counted nowhere in the means above):")
lost = set()
for u in uncs:
    if u.get("iteration") is None:
        nk = new_keys_at(u)
        lost |= nk
        p("  %-18s lane=%-12s new_ids=%d %s"
          % (u["event_id"], u["lane"], len(nk), sorted(nk)))
p("  union of new ids stranded by null iteration: %d" % len(lost))
p("NO time-window substitute was computed: the plan's window is defined in "
  "iterations, and substituting wall-clock would change the statistic's meaning.")
p("")

p("=== ORDERING / FIRST-SEEN SANITY ===")
p("mobo records with null timestamp_utc: %d / %d (so every mobo first-seen "
  "anchor is 'direct'; the 493 interpolated anchors are all repo==anvil)"
  % (sum(1 for r in mobo_all if r.get("timestamp_utc") is None), len(mobo_all)))
mobo_fs = {k: v for k, v in first_seen.items() if v["repo"] == "mobo"}
p("distinct mobo-scoped keys in the first-seen table: %d (of %d corpus-wide)"
  % (len(mobo_fs), len(first_seen)))
p("interpolated-anchor first-seen entries among mobo keys: %d"
  % sum(1 for v in mobo_fs.values() if v["anchor"] == "interpolated"))
only = harness.ids_for([u for u in unc_it][0])
p("the single windowable uncertainty filing web-0089 carries ids %s; "
  "their first-seen events are:" % sorted(set(only)))
for k in sorted(set(only)):
    e = first_seen[k]
    p("   %s -> first seen at %s (file_index=%d, ts=%s, event_class=%s)"
      % (k, e["event_id"], e["file_index"], e["timestamp_utc"], e["event_class"]))
p("")

p("=== PER-LANE DENOMINATORS ===")
for ln in ("local", "web"):
    n_r = sum(1 for r in rulings if r["lane"] == ln)
    n_ru = sum(1 for r in rul_it if r["lane"] == ln)
    n_u = sum(1 for u in uncs if u["lane"] == ln)
    n_uu = sum(1 for u in unc_it if u["lane"] == ln)
    p("  lane %-6s rulings=%2d usable=%2d | uncertainty filings=%d usable=%d | "
      "per-lane mean = %s"
      % (ln, n_r, n_ru, n_u, n_uu,
         ("%.4f" % (sum(e["new_id_count"] for e in primary if e["lane"] == ln) / n_ru))
         if n_ru else "UNDEFINED (n=0 usable rulings)"))
p("  lane ledger-local carries 1 uncertainty filing and 0 rulings; it is a "
  "ledger lane, folded into 'local' only under ALT-B/ALT-C.")
p("")

p("=== HEADLINE ===")
p("mobo rulings selected (ruling_kind unusable -> event_class=='ruling_issued'): %d" % len(rulings))
p("mobo uncertainty filings (event_class=='uncertainty_opened'): %d" % len(uncs))
p("usable rulings (non-null iteration): %d ; dropped: %d" % (len(rul_it), len(rulings) - len(rul_it)))
p("usable uncertainty filings (non-null iteration): %d ; dropped: %d" % (len(unc_it), len(uncs) - len(unc_it)))
p("MEAN new previously-unseen uncertainty ids per usable ruling (primary): %.4f" % mean_primary)
p("  per lane (primary): " + ", ".join(
    "%s=%.4f" % (ln, sum(v) / len(v)) for ln, v in sorted(
        {e["lane"]: [x["new_id_count"] for x in primary if x["lane"] == e["lane"]]
         for e in primary}.items())))
p("MEAN, ALT-A inclusive window: %.4f" % mean_incl)
p("MEAN, ALT-B lane-pair match:  %.4f" % mean_pair)
p("MEAN, ALT-C inclusive+paired: %.4f" % mean_both)

(_HERE / "q09-raw-output.txt").write_text("\n".join(OUT) + "\n", encoding="utf-8")
(_HERE / "q09-provenance.txt").write_text(harness.dump_provenance() + "\n", encoding="utf-8")
print("\n--- PROVENANCE ---")
print(harness.dump_provenance())
```

---

## 2. Raw output, verbatim

```text
harness: 1.0.1-frozen-20260826
first-seen intermediate: distinct_scoped_keys=549 interpolated_first_seen=125

=== FIELD AUDIT: ruling_kind ===
ruling_kind over all 1650 records: {None: 1629, 'decision': 17, 'halt': 4}
mobo records: 616
mobo records with NON-NULL ruling_kind: 0
mobo records with NULL ruling_kind: 616
=> ruling_kind is NULL on 616/616 mobo rows; the field's 21 non-null values (decision=17, halt=4) are all repo==anvil. The plan's primary selector is therefore unusable on mobo; substitute selector = event_class=='ruling_issued'.

=== SELECTED RECORDS ===
mobo rulings (event_class=='ruling_issued'): 28
  by lane: {'local': 8, 'web': 20}
mobo uncertainty filings (event_class=='uncertainty_opened'): 8
  by lane: {'local': 4, 'web': 3, 'ledger-local': 1}

=== ITERATION COVERAGE (the windowing field) ===
rulings with non-null iteration: 14 / 28
  ruling iteration histogram (incl. None): {None: 14, 1: 2, 2: 2, 3: 3, 4: 2, 5: 3, 7: 1, 8: 1}
uncertainty filings with non-null iteration: 1 / 8
  uncertainty iteration histogram (incl. None): {None: 7, 4: 1}

=== ALL 8 mobo uncertainty_opened RECORDS (full enumeration) ===
  ledger-local-0019  lane=ledger-local iter=None  ts=2026-08-20T08:49:38Z phase=PRE-DRIVER PR id_mentions= 0 distinct_keys= 0 new_here=0 []
  local-0002         lane=local        iter=None  ts=2026-08-20T08:48:54Z phase=None       id_mentions= 3 distinct_keys= 2 new_here=2 ['mobo:local:BL-15', 'mobo:local:ESC-21']
  local-0021         lane=local        iter=None  ts=2026-08-20T09:07:04Z phase=None       id_mentions=10 distinct_keys= 5 new_here=3 ['mobo:local:BL-16', 'mobo:local:BL-8', 'mobo:local:R1002']
  local-0206         lane=local        iter=None  ts=2026-08-20T12:52:55Z phase=None       id_mentions=18 distinct_keys= 9 new_here=1 ['mobo:local:BL-22']
  local-0220         lane=local        iter=None  ts=2026-08-20T12:59:55Z phase=None       id_mentions=24 distinct_keys=19 new_here=1 ['mobo:local:BL-23']
  web-0065           lane=web          iter=None  ts=2026-08-20T10:38:41Z phase=None       id_mentions=10 distinct_keys= 5 new_here=3 ['mobo:web:BL-15', 'mobo:web:BL-8', 'mobo:web:R22']
  web-0089           lane=web          iter=4     ts=2026-08-20T10:55:43Z phase=STEWARD    id_mentions= 1 distinct_keys= 1 new_here=0 []
  web-0172           lane=web          iter=None  ts=2026-08-20T15:43:41Z phase=None       id_mentions=13 distinct_keys=10 new_here=1 ['mobo:web:S3']

=== ALL 28 mobo ruling_issued RECORDS (full enumeration) ===
  local-0011         lane=local        iter=None  ts=2026-08-20T09:01:17Z phase=None       subclass=ruling_issued
  local-0031         lane=local        iter=None  ts=2026-08-20T09:15:51Z phase=None       subclass=ruling_issued
  local-0073         lane=local        iter=None  ts=2026-08-20T10:44:30Z phase=None       subclass=ruling_issued
  local-0099         lane=local        iter=None  ts=2026-08-20T11:06:32Z phase=None       subclass=ruling_issued
  local-0158         lane=local        iter=None  ts=2026-08-20T12:09:51Z phase=None       subclass=ruling_issued
  local-0194         lane=local        iter=None  ts=2026-08-20T12:48:11Z phase=None       subclass=ruling_issued
  local-0221         lane=local        iter=None  ts=2026-08-20T13:00:46Z phase=None       subclass=ruling_issued
  local-0240         lane=local        iter=None  ts=2026-08-20T13:16:45Z phase=None       subclass=ruling_issued
  web-0020           lane=web          iter=1     ts=2026-08-20T08:56:00Z phase=ORACLE     subclass=ruling_issued
  web-0038           lane=web          iter=1     ts=2026-08-20T09:38:04Z phase=ORACLE     subclass=ruling_issued
  web-0054           lane=web          iter=None  ts=2026-08-20T10:30:28Z phase=None       subclass=ruling_issued
  web-0067           lane=web          iter=2     ts=2026-08-20T10:39:00Z phase=STEWARD    subclass=ruling_issued
  web-0074           lane=web          iter=3     ts=2026-08-20T10:43:00Z phase=ORACLE     subclass=ruling_issued
  web-0075           lane=web          iter=None  ts=2026-08-20T10:46:34Z phase=None       subclass=ruling_issued
  web-0077           lane=web          iter=3     ts=2026-08-20T10:47:17Z phase=ORACLE     subclass=ruling_issued
  web-0078           lane=web          iter=3     ts=2026-08-20T10:47:17Z phase=ORACLE     subclass=ruling_issued
  web-0086           lane=web          iter=4     ts=2026-08-20T10:55:00Z phase=STEWARD    subclass=ruling_issued
  web-0092           lane=web          iter=4     ts=2026-08-20T10:58:37Z phase=WAIT       subclass=ruling_issued
  web-0095           lane=web          iter=None  ts=2026-08-20T11:03:12Z phase=None       subclass=ruling_issued
  web-0097           lane=web          iter=5     ts=2026-08-20T11:03:57Z phase=ORACLE     subclass=ruling_issued
  web-0099           lane=web          iter=5     ts=2026-08-20T11:05:51Z phase=WAIT       subclass=ruling_issued
  web-0121           lane=web          iter=None  ts=2026-08-20T12:42:45Z phase=None       subclass=ruling_issued
  web-0123           lane=web          iter=2     ts=2026-08-20T12:44:58Z phase=ORACLE     subclass=ruling_issued
  web-0145           lane=web          iter=None  ts=2026-08-20T13:17:18Z phase=None       subclass=ruling_issued
  web-0147           lane=web          iter=5     ts=2026-08-20T13:20:59Z phase=ORACLE     subclass=ruling_issued
  web-0157           lane=web          iter=None  ts=2026-08-20T13:40:25Z phase=None       subclass=ruling_issued
  web-0159           lane=web          iter=7     ts=2026-08-20T13:41:06Z phase=ORACLE     subclass=ruling_issued
  web-0162           lane=web          iter=8     ts=2026-08-20T13:44:00Z phase=STEWARD    subclass=ruling_issued

=== STATISTIC ===
--- PRIMARY: strictly-after window {iter+1, iter+2}, exact lane match ---
  usable rulings (non-null iteration): 14 ; dropped as unusable: 14
  web-0020           lane=web    iter=1   window=[2,3] matched=-                    new_ids=0 
  web-0038           lane=web    iter=1   window=[2,3] matched=-                    new_ids=0 
  web-0067           lane=web    iter=2   window=[3,4] matched=web-0089             new_ids=0 
  web-0074           lane=web    iter=3   window=[4,5] matched=web-0089             new_ids=0 
  web-0077           lane=web    iter=3   window=[4,5] matched=web-0089             new_ids=0 
  web-0078           lane=web    iter=3   window=[4,5] matched=web-0089             new_ids=0 
  web-0086           lane=web    iter=4   window=[5,6] matched=-                    new_ids=0 
  web-0092           lane=web    iter=4   window=[5,6] matched=-                    new_ids=0 
  web-0097           lane=web    iter=5   window=[6,7] matched=-                    new_ids=0 
  web-0099           lane=web    iter=5   window=[6,7] matched=-                    new_ids=0 
  web-0123           lane=web    iter=2   window=[3,4] matched=web-0089             new_ids=0 
  web-0147           lane=web    iter=5   window=[6,7] matched=-                    new_ids=0 
  web-0159           lane=web    iter=7   window=[8,9] matched=-                    new_ids=0 
  web-0162           lane=web    iter=8   window=[9,10] matched=-                    new_ids=0 
  TOTAL new ids = 0 over n=14 usable rulings -> MEAN = 0.0000
  lane web    n=14 total=0 mean=0.0000

--- ALT-A: inclusive window {iter, iter+1, iter+2}, exact lane match ---
  usable rulings (non-null iteration): 14 ; dropped as unusable: 14
  web-0020           lane=web    iter=1   window=[1,3] matched=-                    new_ids=0 
  web-0038           lane=web    iter=1   window=[1,3] matched=-                    new_ids=0 
  web-0067           lane=web    iter=2   window=[2,4] matched=web-0089             new_ids=0 
  web-0074           lane=web    iter=3   window=[3,5] matched=web-0089             new_ids=0 
  web-0077           lane=web    iter=3   window=[3,5] matched=web-0089             new_ids=0 
  web-0078           lane=web    iter=3   window=[3,5] matched=web-0089             new_ids=0 
  web-0086           lane=web    iter=4   window=[4,6] matched=web-0089             new_ids=0 
  web-0092           lane=web    iter=4   window=[4,6] matched=web-0089             new_ids=0 
  web-0097           lane=web    iter=5   window=[5,7] matched=-                    new_ids=0 
  web-0099           lane=web    iter=5   window=[5,7] matched=-                    new_ids=0 
  web-0123           lane=web    iter=2   window=[2,4] matched=web-0089             new_ids=0 
  web-0147           lane=web    iter=5   window=[5,7] matched=-                    new_ids=0 
  web-0159           lane=web    iter=7   window=[7,9] matched=-                    new_ids=0 
  web-0162           lane=web    iter=8   window=[8,10] matched=-                    new_ids=0 
  TOTAL new ids = 0 over n=14 usable rulings -> MEAN = 0.0000
  lane web    n=14 total=0 mean=0.0000

--- ALT-B: strictly-after window, harness mobo lane PAIR match (ledger-local/runner->local, ledger-web->web) ---
  usable rulings (non-null iteration): 14 ; dropped as unusable: 14
  web-0020           lane=web    iter=1   window=[2,3] matched=-                    new_ids=0 
  web-0038           lane=web    iter=1   window=[2,3] matched=-                    new_ids=0 
  web-0067           lane=web    iter=2   window=[3,4] matched=web-0089             new_ids=0 
  web-0074           lane=web    iter=3   window=[4,5] matched=web-0089             new_ids=0 
  web-0077           lane=web    iter=3   window=[4,5] matched=web-0089             new_ids=0 
  web-0078           lane=web    iter=3   window=[4,5] matched=web-0089             new_ids=0 
  web-0086           lane=web    iter=4   window=[5,6] matched=-                    new_ids=0 
  web-0092           lane=web    iter=4   window=[5,6] matched=-                    new_ids=0 
  web-0097           lane=web    iter=5   window=[6,7] matched=-                    new_ids=0 
  web-0099           lane=web    iter=5   window=[6,7] matched=-                    new_ids=0 
  web-0123           lane=web    iter=2   window=[3,4] matched=web-0089             new_ids=0 
  web-0147           lane=web    iter=5   window=[6,7] matched=-                    new_ids=0 
  web-0159           lane=web    iter=7   window=[8,9] matched=-                    new_ids=0 
  web-0162           lane=web    iter=8   window=[9,10] matched=-                    new_ids=0 
  TOTAL new ids = 0 over n=14 usable rulings -> MEAN = 0.0000
  lane web    n=14 total=0 mean=0.0000

--- ALT-C: inclusive window + lane PAIR match ---
  usable rulings (non-null iteration): 14 ; dropped as unusable: 14
  web-0020           lane=web    iter=1   window=[1,3] matched=-                    new_ids=0 
  web-0038           lane=web    iter=1   window=[1,3] matched=-                    new_ids=0 
  web-0067           lane=web    iter=2   window=[2,4] matched=web-0089             new_ids=0 
  web-0074           lane=web    iter=3   window=[3,5] matched=web-0089             new_ids=0 
  web-0077           lane=web    iter=3   window=[3,5] matched=web-0089             new_ids=0 
  web-0078           lane=web    iter=3   window=[3,5] matched=web-0089             new_ids=0 
  web-0086           lane=web    iter=4   window=[4,6] matched=web-0089             new_ids=0 
  web-0092           lane=web    iter=4   window=[4,6] matched=web-0089             new_ids=0 
  web-0097           lane=web    iter=5   window=[5,7] matched=-                    new_ids=0 
  web-0099           lane=web    iter=5   window=[5,7] matched=-                    new_ids=0 
  web-0123           lane=web    iter=2   window=[2,4] matched=web-0089             new_ids=0 
  web-0147           lane=web    iter=5   window=[5,7] matched=-                    new_ids=0 
  web-0159           lane=web    iter=7   window=[7,9] matched=-                    new_ids=0 
  web-0162           lane=web    iter=8   window=[8,10] matched=-                    new_ids=0 
  TOTAL new ids = 0 over n=14 usable rulings -> MEAN = 0.0000
  lane web    n=14 total=0 mean=0.0000

=== ALTERNATIVE READING: iteration null => UNUSABLE (no time substitution) ===
rulings with null iteration counted as UNUSABLE (not as zero): 14
uncertainty filings with null iteration, permanently outside every window: 7 / 8
distinct new ids carried by those 7 unwindowable uncertainty filings (counted nowhere in the means above):
  local-0002         lane=local        new_ids=2 ['mobo:local:BL-15', 'mobo:local:ESC-21']
  local-0021         lane=local        new_ids=3 ['mobo:local:BL-16', 'mobo:local:BL-8', 'mobo:local:R1002']
  local-0206         lane=local        new_ids=1 ['mobo:local:BL-22']
  local-0220         lane=local        new_ids=1 ['mobo:local:BL-23']
  web-0065           lane=web          new_ids=3 ['mobo:web:BL-15', 'mobo:web:BL-8', 'mobo:web:R22']
  web-0172           lane=web          new_ids=1 ['mobo:web:S3']
  ledger-local-0019  lane=ledger-local new_ids=0 []
  union of new ids stranded by null iteration: 11
NO time-window substitute was computed: the plan's window is defined in iterations, and substituting wall-clock would change the statistic's meaning.

=== ORDERING / FIRST-SEEN SANITY ===
mobo records with null timestamp_utc: 0 / 616 (so every mobo first-seen anchor is 'direct'; the 493 interpolated anchors are all repo==anvil)
distinct mobo-scoped keys in the first-seen table: 322 (of 549 corpus-wide)
interpolated-anchor first-seen entries among mobo keys: 0
the single windowable uncertainty filing web-0089 carries ids ['mobo:web:BL-8']; their first-seen events are:
   mobo:web:BL-8 -> first seen at web-0065 (file_index=351, ts=2026-08-20T10:38:41Z, event_class=uncertainty_opened)

=== PER-LANE DENOMINATORS ===
  lane local  rulings= 8 usable= 0 | uncertainty filings=4 usable=0 | per-lane mean = UNDEFINED (n=0 usable rulings)
  lane web    rulings=20 usable=14 | uncertainty filings=3 usable=1 | per-lane mean = 0.0000
  lane ledger-local carries 1 uncertainty filing and 0 rulings; it is a ledger lane, folded into 'local' only under ALT-B/ALT-C.

=== HEADLINE ===
mobo rulings selected (ruling_kind unusable -> event_class=='ruling_issued'): 28
mobo uncertainty filings (event_class=='uncertainty_opened'): 8
usable rulings (non-null iteration): 14 ; dropped: 14
usable uncertainty filings (non-null iteration): 1 ; dropped: 7
MEAN new previously-unseen uncertainty ids per usable ruling (primary): 0.0000
  per lane (primary): web=0.0000
MEAN, ALT-A inclusive window: 0.0000
MEAN, ALT-B lane-pair match:  0.0000
MEAN, ALT-C inclusive+paired: 0.0000
```

---

## 3. Provenance

```text
provenance: in=1650 out=616 dropped=1034 (repo == "mobo" (= find_best_mobo))
provenance: in=616 out=0 dropped=616 (plan's primary selector ruling_kind non-null on mobo: 0 survivors)
provenance: in=616 out=28 dropped=588 (substitute ruling selector: event_class == "ruling_issued" (mobo))
provenance: in=616 out=8 dropped=608 (uncertainty-filing selector: event_class == "uncertainty_opened" (mobo))
provenance: in=28 out=14 dropped=14 (rulings dropped as UNUSABLE: iteration is null, no window definable)
provenance: in=8 out=1 dropped=7 (uncertainty filings dropped as UNWINDOWABLE: iteration is null)
```

---

## 4. Cluster intermediate — `cluster-firstseen-intermediate.json` meta

```json
{
  "all_events_anchor_counts": {
    "direct": 1157,
    "interpolated": 493,
    "unanchored": 0
  },
  "distinct_scoped_keys": 549,
  "entry_fields": [
    "event_id",
    "file_index",
    "timestamp_utc",
    "effective_ts",
    "anchor",
    "repo",
    "lane",
    "round",
    "iteration",
    "phase",
    "event_class",
    "event_subclass"
  ],
  "events_with_at_least_one_id": 560,
  "events_with_null_timestamp_utc": 493,
  "first_seen_entries_unanchored": 0,
  "first_seen_entries_with_direct_anchor": 424,
  "first_seen_entries_with_interpolated_anchor": 125,
  "harness_version": "1.0.1-frozen-20260826",
  "key_shapes": {
    "anvil": "anvil:<lane>:<round>:<family>-<n>  (round 'final' -> '3.6')",
    "mobo": "mobo:<lane-pair>:<family>-<n>  (local|ledger-local|runner -> local; web|ledger-web -> web)"
  },
  "notes": [
    "Scoped keys come from harness.ids_for(); ids_referenced was never read raw.",
    "Keys are repo-scoped, so a key never spans repos and per-repo ordering is sufficient for corpus-wide first appearance.",
    "anchor 'unanchored' means the whole (repo, lane) had no timestamped event; such rows sort last within their repo."
  ],
  "ordering_rule": "Events are ordered within each repo by (effective_ts, file_index), where file_index is the record's 0-based position in harness.load() file order; effective_ts is the record's own timestamp_utc when non-null (anchor \"direct\"), and otherwise the timestamp_utc of the nearest PRECEDING timestamped event in the same (repo, lane) in file order, falling back to the nearest FOLLOWING timestamped event in the same (repo, lane) when none precedes it (anchor \"interpolated\"); the first event carrying a scoped id key under that order is that key's first-seen event.",
  "produced_by": "postmortem/analysis/queries/cluster_firstseen.py",
  "total_events": 1650,
  "total_id_mentions": 3738
}
```

---

## 5. Data-limit notes — what dropped out and why, surviving n per group

### 5a. `ruling_kind` is unusable on find_best_mobo (plan's primary selector fails)

The plan's "Reads" line names `ruling_kind` and its computation says "for each
record with non-null `ruling_kind` in find_best_mobo". Counted directly:

- `ruling_kind` over all 1650 unified records: `{None: 1629, 'decision': 17, 'halt': 4}`.
- **`ruling_kind` is NULL on 616 of 616 `repo=="mobo"` rows** — all 21 non-null
  values are `repo=="anvil"`.
- Applying the plan's selector verbatim to mobo yields **n = 0 rulings**
  (`provenance: in=616 out=0 dropped=616`).

Substitute selector actually used, as instructed: **`event_class == "ruling_issued"`
on mobo → 28 records** (lane web 20, lane local 8). Both the count used (28) and
the failure of `ruling_kind` are reported here per the brief.

### 5b. Uncertainty-filing records

`event_class == "uncertainty_opened"` on mobo → **8 records** (local 4, web 3,
ledger-local 1). All 8 are enumerated verbatim in §2 with their id mentions,
distinct scoped keys, and how many of those keys are corpus-first-seen at that
record.

### 5c. `iteration` coverage — the binding constraint

| group | total | non-null `iteration` | dropped as unusable |
|---|---|---|---|
| mobo rulings (`ruling_issued`) | 28 | **14** | 14 |
| mobo uncertainty filings (`uncertainty_opened`) | 8 | **1** | 7 |

- Ruling `iteration` histogram: `{None: 14, 1: 2, 2: 2, 3: 3, 4: 2, 5: 3, 7: 1, 8: 1}`.
- Uncertainty `iteration` histogram: `{None: 7, 4: 1}`.
- The 14 rulings that survive are **all lane `web`**; **all 8 lane-`local`
  rulings have null `iteration`**, so the local-lane mean is **UNDEFINED
  (n = 0 usable rulings)**, not 0.
- The one windowable uncertainty filing is `web-0089` (lane web, iteration 4),
  which carries a single id, `mobo:web:BL-8`. That key's corpus-wide first
  appearance is `web-0065` (file_index 351, 2026-08-20T10:38:41Z), i.e. it is
  **not previously-unseen** at `web-0089`. Hence every per-ruling count is 0.
- Numeric coincidence worth flagging without interpretation: the plan states
  "n = 14 rulings"; 14 is also exactly the count of `ruling_issued` mobo records
  carrying a non-null `iteration` (and exactly the count carrying a null one).

### 5d. Alternative reading required by the brief — iteration null ⇒ unusable

No wall-clock substitute was computed. Rulings with null `iteration` are counted
as **unusable (14)**, not as zeros. The 7 uncertainty filings with null
`iteration` can never fall inside any iteration window; between them they carry
**11 distinct previously-unseen scoped ids** that are counted nowhere in any
mean above:

| uncertainty event | lane | new (first-seen-here) ids |
|---|---|---|
| `local-0002` | local | 2 — `mobo:local:BL-15`, `mobo:local:ESC-21` |
| `local-0021` | local | 3 — `mobo:local:BL-16`, `mobo:local:BL-8`, `mobo:local:R1002` |
| `local-0206` | local | 1 — `mobo:local:BL-22` |
| `local-0220` | local | 1 — `mobo:local:BL-23` |
| `web-0065` | web | 3 — `mobo:web:BL-15`, `mobo:web:BL-8`, `mobo:web:R22` |
| `web-0172` | web | 1 — `mobo:web:S3` |
| `ledger-local-0019` | ledger-local | 0 (record carries no ids at all) |

Union across the 7: **11 distinct new scoped ids stranded**.

### 5e. Window and lane-match readings (all four computed)

| reading | window | lane match | mean | n usable rulings |
|---|---|---|---|---|
| **PRIMARY** | `{i+1, i+2}` | exact lane string | **0.0000** | 14 |
| ALT-A | `{i, i+1, i+2}` | exact lane string | 0.0000 | 14 |
| ALT-B | `{i+1, i+2}` | harness mobo lane pair | 0.0000 | 14 |
| ALT-C | `{i, i+1, i+2}` | harness mobo lane pair | 0.0000 | 14 |

Lane-pair matching (ALT-B/C) folds `ledger-local`/`runner` → `local` and
`ledger-web` → `web` per `harness._MOBO_LANE_PAIR`. It changes nothing here
because the only windowable uncertainty filing is already lane `web`.

### 5f. Plan's own "Data limits — partial" line

> "first-appearance detection is corpus-wide, so it inherits the anvil's
> id-resolution gaps only insofar as an id appears in both repos; within mobo it
> is clean."

Confirmed numerically as a data property: ids are repo-scoped by
`harness.ids_for()` (`mobo:<lane-pair>:<family>-<n>` vs
`anvil:<lane>:<round>:<family>-<n>`), so **no key can span repos** and the
anvil's gaps cannot leak into a mobo first-appearance. Of the 549 distinct
scoped keys in the corpus, **322 are mobo-scoped**, and **0 of those 322 have an
interpolated ordering anchor** — 0 of 616 mobo records have a null
`timestamp_utc`, so mobo's ordering is entirely on its own recorded timestamps.
All 125 interpolated first-seen anchors are anvil-side and cannot affect Q09.

### 5g. Preflight-calibration limits (`preflight-calibration.md`)

- **Id coverage ~34%:** confirmed here — 560 of 1650 records carry ≥1 id
  (33.9%). Any uncertainty filing whose ids were not extracted contributes 0 by
  construction; `ledger-local-0019` is a concrete instance (0 ids).
- **Tier drift (+194 s / +228 s / +5841 s ledger-vs-machine):** does not touch
  Q09 — the window is defined in `iteration`, not wall-clock, and no time
  arithmetic was performed.

### 5h. Harness gaps noted (not patched)

`harness.py` has no ordering/first-appearance primitive and no iteration-window
helper. Both were computed downstream of `harness.load()` in
`cluster_firstseen.py` / `q09.py`, per the contract. The harness was used
exclusively for loading, id scoping (`ids_for`), and provenance.
