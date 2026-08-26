#!/usr/bin/env python3
"""Q03 — Oracle ruling size against position in the ruling sequence.

Serves H015 (Spearman rho per lane + first/last QUARTILE means per lane)
and H035 (first/last TERCILE means per REPOSITORY + slope sign per repo).

Frozen harness v1.0.1 is the only reader of events_unified.jsonl.
"""
import sys
from math import ceil, floor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import harness  # noqa: E402

assert harness.HARNESS_VERSION == "1.0.1-frozen-20260826", harness.HARNESS_VERSION

OUT = []


def p(*a):
    OUT.append(" ".join(str(x) for x in a))


# ---------------------------------------------------------------- statistics
def ranks(xs):
    """Average ranks (1-based), ties averaged."""
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            r[order[k]] = avg
        i = j + 1
    return r


def spearman(xs, ys):
    """Spearman rho via Pearson on average ranks. None if undefined."""
    n = len(xs)
    if n < 3:
        return None
    rx, ry = ranks(xs), ranks(ys)
    mx, my = sum(rx) / n, sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    dx = sum((a - mx) ** 2 for a in rx) ** 0.5
    dy = sum((b - my) ** 2 for b in ry) ** 0.5
    if dx == 0 or dy == 0:
        return None
    return num / (dx * dy)


def ols_slope(xs, ys):
    """Least-squares slope of ys on xs. None if undefined."""
    n = len(xs)
    if n < 2:
        return None
    mx, my = sum(xs) / n, sum(ys) / n
    den = sum((x - mx) ** 2 for x in xs)
    if den == 0:
        return None
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / den


def mean(v):
    return sum(v) / len(v) if v else None


def group_ends(vals, parts, rule):
    """First-group and last-group of an ordinal-ordered list split into
    `parts` near-equal blocks. rule='ceil' -> block size ceil(n/parts),
    rule='floor' -> max(1, floor(n/parts)). Blocks are taken from each end,
    so with small n they may overlap; overlap is reported by the caller."""
    n = len(vals)
    k = ceil(n / parts) if rule == "ceil" else max(1, floor(n / parts))
    k = min(k, n)
    return vals[:k], vals[-k:], k


def fmt(x, nd=4):
    return "n/a" if x is None else f"{x:.{nd}f}"


def ratio(a, b):
    if a is None or b is None or a == 0:
        return None
    return b / a


def sign(x):
    if x is None:
        return "n/a"
    return "positive" if x > 0 else ("negative" if x < 0 else "zero")


# ---------------------------------------------------------------- load
rows = harness.load()
p(f"harness {harness.HARNESS_VERSION}; records loaded = {len(rows)}")

# Ruling filter. The plan says "ruling_kind (non-null)". On this corpus that
# field is populated on ANVIL rows only; every mobo ruling has ruling_kind
# null and is identified by event_class == 'ruling_issued'. The two agree on
# anvil (all 21 ruling_kind rows are event_class 'ruling_issued'), so
# event_class == 'ruling_issued' is used as the operational ruling filter and
# both counts are reported.
by_kind = [r for r in rows if r.get("ruling_kind") is not None]
harness.provenance(rows, by_kind, "plan-literal filter: ruling_kind non-null")
rul = [r for r in rows if r.get("event_class") == "ruling_issued"]
harness.provenance(rows, rul, "operational ruling filter: event_class == 'ruling_issued'")

p("")
p("=== A. what counts as a ruling ===")
p(f"ruling_kind non-null           : n={len(by_kind)} "
  f"(mobo {sum(1 for r in by_kind if r['repo']=='mobo')}, "
  f"anvil {sum(1 for r in by_kind if r['repo']=='anvil')})")
p(f"event_class == ruling_issued   : n={len(rul)} "
  f"(mobo {sum(1 for r in rul if r['repo']=='mobo')}, "
  f"anvil {sum(1 for r in rul if r['repo']=='anvil')})")
p(f"ruling_kind non-null AND ruling_issued: "
  f"n={sum(1 for r in rul if r.get('ruling_kind') is not None)}")
p("-> the plan's literal ruling_kind filter selects ZERO mobo rulings; "
  "event_class is used instead (superset, contains all ruling_kind rows).")


# ---------------------------------------------------------------- byte field
def bytes_of(r):
    """oracle_bytes_added is a DICT {lines_added, bytes_added} on this corpus,
    not a scalar. bytes_added is the y-variable; lines_added kept as a check."""
    v = r.get("oracle_bytes_added")
    if v is None:
        return None
    if isinstance(v, dict):
        return v.get("bytes_added")
    return v


def lines_of(r):
    v = r.get("oracle_bytes_added")
    return v.get("lines_added") if isinstance(v, dict) else None


p("")
p("=== B. byte-measure coverage on ruling events (harness doc: "
  "oracle_bytes_added is MOBO-ONLY) ===")
for repo in ("mobo", "anvil"):
    rr = [r for r in rul if r["repo"] == repo]
    nb = sum(1 for r in rr if bytes_of(r) is not None)
    nf = sum(1 for r in rr if r.get("files_touched") is not None)
    ng = sum(1 for r in rr if r.get("gap_seconds") is not None)
    p(f"{repo}: rulings={len(rr)}  with oracle_bytes_added={nb}  "
      f"with files_touched={nf}  with gap_seconds={ng}")
    for lane in sorted({r["lane"] for r in rr}):
        lr = [r for r in rr if r["lane"] == lane]
        p(f"    lane {lane:<6} rulings={len(lr):>3}  with bytes="
          f"{sum(1 for r in lr if bytes_of(r) is not None):>3}  "
          f"tiers={sorted({r['evidence_tier'] for r in lr})}")
p("anvil rows carrying ANY byte measure (oracle_bytes_added / files_touched / "
  f"gap_seconds) = "
  f"{sum(1 for r in rul if r['repo']=='anvil' and (bytes_of(r) is not None or r.get('files_touched') is not None or r.get('gap_seconds') is not None))}")

p("")
p("=== C. timestamp coverage on ruling events ===")
for repo in ("mobo", "anvil"):
    rr = [r for r in rul if r["repo"] == repo]
    dated = [r for r in rr if harness.ts(r) is not None]
    harness.provenance(rr, dated, f"{repo} rulings with parseable timestamp_utc")
    prec = {}
    for r in rr:
        prec[r.get("timestamp_precision")] = prec.get(r.get("timestamp_precision"), 0) + 1
    p(f"{repo}: rulings={len(rr)} dated={len(dated)} null_ts={len(rr)-len(dated)} "
      f"precision={prec}")
    distinct = sorted({r.get("timestamp_utc") for r in rr})
    p(f"    distinct timestamp_utc values = {len(distinct)}"
      + (f"  -> {distinct}" if len(distinct) <= 3 else ""))


# ---------------------------------------------------------------- series
def build_series(rr, label):
    """Order rulings by timestamp_utc, keep byte-bearing ones, assign the
    ordinal within the byte-bearing series and the running sum of PRIOR bytes."""
    dated = [r for r in rr if harness.ts(r) is not None]
    harness.provenance(rr, dated, f"{label}: drop rulings with null/unparseable timestamp_utc")
    withb = [r for r in dated if bytes_of(r) is not None]
    harness.provenance(dated, withb, f"{label}: drop rulings with null oracle_bytes_added")
    withb.sort(key=lambda r: (harness.ts(r), r.get("event_id") or ""))
    ser = []
    run = 0
    for i, r in enumerate(withb, start=1):
        b = bytes_of(r)
        ser.append({
            "ordinal": i, "prior_cum": run, "bytes": b, "lines": lines_of(r),
            "ts": r["timestamp_utc"], "tier": r["evidence_tier"],
            "lane": r["lane"], "repo": r["repo"],
        })
        run += b
    return ser


def report(ser, label, parts_list=(4, 3)):
    n = len(ser)
    p(f"--- {label}: n={n} ---")
    if n == 0:
        p("    (empty — nothing computable)")
        return
    p("    ordinal  ts                    tier          prior_cum_bytes  bytes  lines")
    for e in ser:
        p(f"    {e['ordinal']:>7}  {e['ts']:<20}  {e['tier']:<12}  "
          f"{e['prior_cum']:>15}  {e['bytes']:>5}  {e['lines']:>5}")
    ys = [e["bytes"] for e in ser]
    xs_cum = [e["prior_cum"] for e in ser]
    xs_ord = [e["ordinal"] for e in ser]
    rho_cum = spearman(xs_cum, ys)
    rho_ord = spearman(xs_ord, ys)
    p(f"    Spearman rho (bytes vs PRIOR CUMULATIVE bytes) = {fmt(rho_cum)}"
      + ("" if n >= 3 else "   [n<3: undefined]"))
    p(f"    Spearman rho (bytes vs ORDINAL)                = {fmt(rho_ord)}"
      f"   [identity check: {'same' if (rho_cum is None and rho_ord is None) or (rho_cum is not None and rho_ord is not None and abs(rho_cum-rho_ord)<1e-12) else 'DIFFER'}]")
    sl = ols_slope([float(x) for x in xs_ord], [float(y) for y in ys])
    p(f"    OLS slope bytes~ordinal = {fmt(sl, 2)} bytes/ruling  -> sign {sign(sl)}")
    slc = ols_slope([float(x) for x in xs_cum], [float(y) for y in ys])
    p(f"    OLS slope bytes~prior_cum = {fmt(slc, 6)}  -> sign {sign(slc)}")
    p(f"    mean bytes = {fmt(mean(ys), 1)}   min={min(ys)}  max={max(ys)}  "
      f"total={sum(ys)}")
    for parts in parts_list:
        name = {4: "quartile", 3: "tercile"}[parts]
        for rule in ("ceil", "floor"):
            first, last, k = group_ends(ys, parts, rule)
            ov = "OVERLAPPING (n too small for disjoint blocks)" if 2 * k > n else "disjoint"
            mf, ml = mean(first), mean(last)
            p(f"    first/last {name} [block size k={k}, rule={rule}, {ov}]: "
              f"first_mean={fmt(mf,1)} last_mean={fmt(ml,1)} "
              f"ratio_last/first={fmt(ratio(mf, ml), 3)}")
            p(f"        first block bytes={first}  last block bytes={last}")


p("")
p("=== D. PER LANE (H015: rho + QUARTILE means) — all tiers ===")
lane_keys = []
for repo in ("mobo", "anvil"):
    for lane in sorted({r["lane"] for r in rul if r["repo"] == repo}):
        lane_keys.append((repo, lane))
for repo, lane in lane_keys:
    rr = [r for r in rul if r["repo"] == repo and r["lane"] == lane]
    report(build_series(rr, f"{repo}/{lane}"), f"lane {repo}/{lane}", parts_list=(4,))

p("")
p("=== E. PER REPOSITORY (H035: TERCILE means + slope sign) — all tiers ===")
for repo in ("mobo", "anvil"):
    rr = [r for r in rul if r["repo"] == repo]
    report(build_series(rr, f"repo {repo}"), f"repo {repo}", parts_list=(3, 4))

p("")
p("=== F. sensitivity: ordinal assigned over ALL dated rulings in the lane ===")
p("(In mobo web, 14 reconstructed rulings carry no bytes but sit in the "
  "sequence. Here the ordinal is the position among ALL dated rulings; the "
  "correlation still uses only byte-bearing ones.)")
for repo, lane in lane_keys:
    rr = [r for r in rul if r["repo"] == repo and r["lane"] == lane]
    dated = [r for r in rr if harness.ts(r) is not None]
    dated.sort(key=lambda r: (harness.ts(r), r.get("event_id") or ""))
    pts = [(i, bytes_of(r)) for i, r in enumerate(dated, 1) if bytes_of(r) is not None]
    if len(pts) < 2:
        p(f"    {repo}/{lane}: n_bytes={len(pts)} — not computable")
        continue
    xs = [float(a) for a, _ in pts]
    ys = [float(b) for _, b in pts]
    p(f"    {repo}/{lane}: n_all_dated={len(dated)} n_bytes={len(pts)} "
      f"ordinals={[a for a,_ in pts]} rho={fmt(spearman(xs, ys))} "
      f"slope={fmt(ols_slope(xs, ys), 2)} sign={sign(ols_slope(xs, ys))}")

p("")
p("=== G. RESTRICTED to recorded+derived tiers (per the data-limit line) ===")
rd = harness.filter_tier(rul, ("recorded", "derived"),
                         "Q03 restriction: ruling events, evidence_tier in (recorded, derived)")
p(f"rulings surviving the recorded+derived restriction: n={len(rd)} "
  f"(mobo {sum(1 for r in rd if r['repo']=='mobo')}, "
  f"anvil {sum(1 for r in rd if r['repo']=='anvil')})")
p("")
p("--- G1. per lane (quartiles) ---")
for repo, lane in lane_keys:
    rr = [r for r in rd if r["repo"] == repo and r["lane"] == lane]
    report(build_series(rr, f"rd {repo}/{lane}"), f"[rec+der] lane {repo}/{lane}",
           parts_list=(4,))
p("")
p("--- G2. per repository (terciles) ---")
for repo in ("mobo", "anvil"):
    rr = [r for r in rd if r["repo"] == repo]
    report(build_series(rr, f"rd repo {repo}"), f"[rec+der] repo {repo}",
           parts_list=(3, 4))

p("")
p("=== H. cross-check on lines_added (same rows, other size measure) ===")
for repo, lane in lane_keys:
    rr = [r for r in rul if r["repo"] == repo and r["lane"] == lane]
    ser = [e for e in build_series(rr, f"lines {repo}/{lane}") if e["lines"] is not None]
    if len(ser) < 2:
        p(f"    {repo}/{lane}: n={len(ser)} — not computable")
        continue
    xs = [float(e["ordinal"]) for e in ser]
    ys = [float(e["lines"]) for e in ser]
    p(f"    {repo}/{lane}: n={len(ser)} rho(lines vs ordinal)={fmt(spearman(xs, ys))} "
      f"slope={fmt(ols_slope(xs, ys), 2)} lines/ruling sign={sign(ols_slope(xs, ys))}")

print("\n".join(OUT))
print("\n===== PROVENANCE =====")
print(harness.dump_provenance())
