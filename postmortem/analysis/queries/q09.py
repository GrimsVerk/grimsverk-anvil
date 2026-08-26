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
