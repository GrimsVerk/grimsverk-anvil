# Q03 — Oracle ruling size against position in the ruling sequence

**Query id:** Q03
**Hypotheses served:** H015 (AGENT-0826 H4), H035 (AGENT-OPUS H4)
**Harness:** `postmortem/analysis/harness.py`, `HARNESS_VERSION = 1.0.1-frozen-20260826`
**Run:** 2026-08-26, branch `postmortem_anvil`, script `postmortem/analysis/queries/q03.py`

Numbers and provenance only. No verdicts, no interpretation.

## 0. Two definitional facts that shaped the run

1. **`ruling_kind` is anvil-only on this corpus.** The plan's literal filter
   (`ruling_kind` non-null) selects 21 records, **all anvil, zero mobo**. Every
   mobo ruling has `ruling_kind = null` and is identified by
   `event_class == "ruling_issued"` (28 mobo records). All 21 `ruling_kind`
   rows are also `event_class == "ruling_issued"`, so the operational ruling
   filter used here is `event_class == "ruling_issued"` (49 records: 28 mobo +
   21 anvil) — a strict superset of the plan's literal filter. Both counts are
   emitted in section A of the output. Of the 28 mobo rulings exactly **14**
   carry `oracle_bytes_added`, matching the plan's "mobo has 14 rulings".
2. **`oracle_bytes_added` is a dict, not a scalar.** Its shape on this corpus is
   `{"lines_added": int, "bytes_added": int}`. `bytes_added` is used as the
   size variable throughout; `lines_added` is run as a cross-check (section H).

Neither of these is expressible through the harness API, so both are computed
downstream of `harness.load()` in the query's own code, per the contract's
"if the harness cannot express something you need" clause. No harness patch was
made.

## 1. Query code

```python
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
```

## 2. Raw output (verbatim)

```
harness 1.0.1-frozen-20260826; records loaded = 1650

=== A. what counts as a ruling ===
ruling_kind non-null           : n=21 (mobo 0, anvil 21)
event_class == ruling_issued   : n=49 (mobo 28, anvil 21)
ruling_kind non-null AND ruling_issued: n=21
-> the plan's literal ruling_kind filter selects ZERO mobo rulings; event_class is used instead (superset, contains all ruling_kind rows).

=== B. byte-measure coverage on ruling events (harness doc: oracle_bytes_added is MOBO-ONLY) ===
mobo: rulings=28  with oracle_bytes_added=14  with files_touched=28  with gap_seconds=0
    lane local  rulings=  8  with bytes=  8  tiers=['derived']
    lane web    rulings= 20  with bytes=  6  tiers=['derived', 'reconstructed']
anvil: rulings=21  with oracle_bytes_added=0  with files_touched=0  with gap_seconds=0
    lane local  rulings=  5  with bytes=  0  tiers=['reconstructed']
    lane web    rulings= 16  with bytes=  0  tiers=['reconstructed']
anvil rows carrying ANY byte measure (oracle_bytes_added / files_touched / gap_seconds) = 0

=== C. timestamp coverage on ruling events ===
mobo: rulings=28 dated=28 null_ts=0 precision={'second': 23, 'minute': 5}
    distinct timestamp_utc values = 27
anvil: rulings=21 dated=21 null_ts=0 precision={'date': 21}
    distinct timestamp_utc values = 1  -> ['2026-08-20T00:00:00Z']

=== D. PER LANE (H015: rho + QUARTILE means) — all tiers ===
--- lane mobo/local: n=8 ---
    ordinal  ts                    tier          prior_cum_bytes  bytes  lines
          1  2026-08-20T09:01:17Z  derived                     0   8076     56
          2  2026-08-20T09:15:51Z  derived                  8076   5349     28
          3  2026-08-20T10:44:30Z  derived                 13425   5196     40
          4  2026-08-20T11:06:32Z  derived                 18621   5513     44
          5  2026-08-20T12:09:51Z  derived                 24134   3318     21
          6  2026-08-20T12:48:11Z  derived                 27452   8455     63
          7  2026-08-20T13:00:46Z  derived                 35907   7060     43
          8  2026-08-20T13:16:45Z  derived                 42967   6739     43
    Spearman rho (bytes vs PRIOR CUMULATIVE bytes) = 0.1905
    Spearman rho (bytes vs ORDINAL)                = 0.1905   [identity check: same]
    OLS slope bytes~ordinal = 80.69 bytes/ruling  -> sign positive
    OLS slope bytes~prior_cum = 0.007701  -> sign positive
    mean bytes = 6213.2   min=3318  max=8455  total=49706
    first/last quartile [block size k=2, rule=ceil, disjoint]: first_mean=6712.5 last_mean=6899.5 ratio_last/first=1.028
        first block bytes=[8076, 5349]  last block bytes=[7060, 6739]
    first/last quartile [block size k=2, rule=floor, disjoint]: first_mean=6712.5 last_mean=6899.5 ratio_last/first=1.028
        first block bytes=[8076, 5349]  last block bytes=[7060, 6739]
--- lane mobo/web: n=6 ---
    ordinal  ts                    tier          prior_cum_bytes  bytes  lines
          1  2026-08-20T10:30:28Z  derived                     0   4500     36
          2  2026-08-20T10:46:34Z  derived                  4500   3307     24
          3  2026-08-20T11:03:12Z  derived                  7807   4383     28
          4  2026-08-20T12:42:45Z  derived                 12190   4048     28
          5  2026-08-20T13:17:18Z  derived                 16238   3994     29
          6  2026-08-20T13:40:25Z  derived                 20232   3496     25
    Spearman rho (bytes vs PRIOR CUMULATIVE bytes) = -0.4286
    Spearman rho (bytes vs ORDINAL)                = -0.4286   [identity check: same]
    OLS slope bytes~ordinal = -94.11 bytes/ruling  -> sign negative
    OLS slope bytes~prior_cum = -0.024969  -> sign negative
    mean bytes = 3954.7   min=3307  max=4500  total=23728
    first/last quartile [block size k=2, rule=ceil, disjoint]: first_mean=3903.5 last_mean=3745.0 ratio_last/first=0.959
        first block bytes=[4500, 3307]  last block bytes=[3994, 3496]
    first/last quartile [block size k=1, rule=floor, disjoint]: first_mean=4500.0 last_mean=3496.0 ratio_last/first=0.777
        first block bytes=[4500]  last block bytes=[3496]
--- lane anvil/local: n=0 ---
    (empty — nothing computable)
--- lane anvil/web: n=0 ---
    (empty — nothing computable)

=== E. PER REPOSITORY (H035: TERCILE means + slope sign) — all tiers ===
--- repo mobo: n=14 ---
    ordinal  ts                    tier          prior_cum_bytes  bytes  lines
          1  2026-08-20T09:01:17Z  derived                     0   8076     56
          2  2026-08-20T09:15:51Z  derived                  8076   5349     28
          3  2026-08-20T10:30:28Z  derived                 13425   4500     36
          4  2026-08-20T10:44:30Z  derived                 17925   5196     40
          5  2026-08-20T10:46:34Z  derived                 23121   3307     24
          6  2026-08-20T11:03:12Z  derived                 26428   4383     28
          7  2026-08-20T11:06:32Z  derived                 30811   5513     44
          8  2026-08-20T12:09:51Z  derived                 36324   3318     21
          9  2026-08-20T12:42:45Z  derived                 39642   4048     28
         10  2026-08-20T12:48:11Z  derived                 43690   8455     63
         11  2026-08-20T13:00:46Z  derived                 52145   7060     43
         12  2026-08-20T13:16:45Z  derived                 59205   6739     43
         13  2026-08-20T13:17:18Z  derived                 65944   3994     29
         14  2026-08-20T13:40:25Z  derived                 69938   3496     25
    Spearman rho (bytes vs PRIOR CUMULATIVE bytes) = -0.1473
    Spearman rho (bytes vs ORDINAL)                = -0.1473   [identity check: same]
    OLS slope bytes~ordinal = -41.11 bytes/ruling  -> sign negative
    OLS slope bytes~prior_cum = -0.011228  -> sign negative
    mean bytes = 5245.3   min=3307  max=8455  total=73434
    first/last tercile [block size k=5, rule=ceil, disjoint]: first_mean=5285.6 last_mean=5948.8 ratio_last/first=1.125
        first block bytes=[8076, 5349, 4500, 5196, 3307]  last block bytes=[8455, 7060, 6739, 3994, 3496]
    first/last tercile [block size k=4, rule=floor, disjoint]: first_mean=5780.2 last_mean=5322.2 ratio_last/first=0.921
        first block bytes=[8076, 5349, 4500, 5196]  last block bytes=[7060, 6739, 3994, 3496]
    first/last quartile [block size k=4, rule=ceil, disjoint]: first_mean=5780.2 last_mean=5322.2 ratio_last/first=0.921
        first block bytes=[8076, 5349, 4500, 5196]  last block bytes=[7060, 6739, 3994, 3496]
    first/last quartile [block size k=3, rule=floor, disjoint]: first_mean=5975.0 last_mean=4743.0 ratio_last/first=0.794
        first block bytes=[8076, 5349, 4500]  last block bytes=[6739, 3994, 3496]
--- repo anvil: n=0 ---
    (empty — nothing computable)

=== F. sensitivity: ordinal assigned over ALL dated rulings in the lane ===
(In mobo web, 14 reconstructed rulings carry no bytes but sit in the sequence. Here the ordinal is the position among ALL dated rulings; the correlation still uses only byte-bearing ones.)
    mobo/local: n_all_dated=8 n_bytes=8 ordinals=[1, 2, 3, 4, 5, 6, 7, 8] rho=0.1905 slope=80.69 sign=positive
    mobo/web: n_all_dated=20 n_bytes=6 ordinals=[3, 6, 11, 14, 16, 18] rho=-0.4286 slope=-22.52 sign=negative
    anvil/local: n_bytes=0 — not computable
    anvil/web: n_bytes=0 — not computable

=== G. RESTRICTED to recorded+derived tiers (per the data-limit line) ===
rulings surviving the recorded+derived restriction: n=14 (mobo 14, anvil 0)

--- G1. per lane (quartiles) ---
--- [rec+der] lane mobo/local: n=8 ---
    ordinal  ts                    tier          prior_cum_bytes  bytes  lines
          1  2026-08-20T09:01:17Z  derived                     0   8076     56
          2  2026-08-20T09:15:51Z  derived                  8076   5349     28
          3  2026-08-20T10:44:30Z  derived                 13425   5196     40
          4  2026-08-20T11:06:32Z  derived                 18621   5513     44
          5  2026-08-20T12:09:51Z  derived                 24134   3318     21
          6  2026-08-20T12:48:11Z  derived                 27452   8455     63
          7  2026-08-20T13:00:46Z  derived                 35907   7060     43
          8  2026-08-20T13:16:45Z  derived                 42967   6739     43
    Spearman rho (bytes vs PRIOR CUMULATIVE bytes) = 0.1905
    Spearman rho (bytes vs ORDINAL)                = 0.1905   [identity check: same]
    OLS slope bytes~ordinal = 80.69 bytes/ruling  -> sign positive
    OLS slope bytes~prior_cum = 0.007701  -> sign positive
    mean bytes = 6213.2   min=3318  max=8455  total=49706
    first/last quartile [block size k=2, rule=ceil, disjoint]: first_mean=6712.5 last_mean=6899.5 ratio_last/first=1.028
        first block bytes=[8076, 5349]  last block bytes=[7060, 6739]
    first/last quartile [block size k=2, rule=floor, disjoint]: first_mean=6712.5 last_mean=6899.5 ratio_last/first=1.028
        first block bytes=[8076, 5349]  last block bytes=[7060, 6739]
--- [rec+der] lane mobo/web: n=6 ---
    ordinal  ts                    tier          prior_cum_bytes  bytes  lines
          1  2026-08-20T10:30:28Z  derived                     0   4500     36
          2  2026-08-20T10:46:34Z  derived                  4500   3307     24
          3  2026-08-20T11:03:12Z  derived                  7807   4383     28
          4  2026-08-20T12:42:45Z  derived                 12190   4048     28
          5  2026-08-20T13:17:18Z  derived                 16238   3994     29
          6  2026-08-20T13:40:25Z  derived                 20232   3496     25
    Spearman rho (bytes vs PRIOR CUMULATIVE bytes) = -0.4286
    Spearman rho (bytes vs ORDINAL)                = -0.4286   [identity check: same]
    OLS slope bytes~ordinal = -94.11 bytes/ruling  -> sign negative
    OLS slope bytes~prior_cum = -0.024969  -> sign negative
    mean bytes = 3954.7   min=3307  max=4500  total=23728
    first/last quartile [block size k=2, rule=ceil, disjoint]: first_mean=3903.5 last_mean=3745.0 ratio_last/first=0.959
        first block bytes=[4500, 3307]  last block bytes=[3994, 3496]
    first/last quartile [block size k=1, rule=floor, disjoint]: first_mean=4500.0 last_mean=3496.0 ratio_last/first=0.777
        first block bytes=[4500]  last block bytes=[3496]
--- [rec+der] lane anvil/local: n=0 ---
    (empty — nothing computable)
--- [rec+der] lane anvil/web: n=0 ---
    (empty — nothing computable)

--- G2. per repository (terciles) ---
--- [rec+der] repo mobo: n=14 ---
    ordinal  ts                    tier          prior_cum_bytes  bytes  lines
          1  2026-08-20T09:01:17Z  derived                     0   8076     56
          2  2026-08-20T09:15:51Z  derived                  8076   5349     28
          3  2026-08-20T10:30:28Z  derived                 13425   4500     36
          4  2026-08-20T10:44:30Z  derived                 17925   5196     40
          5  2026-08-20T10:46:34Z  derived                 23121   3307     24
          6  2026-08-20T11:03:12Z  derived                 26428   4383     28
          7  2026-08-20T11:06:32Z  derived                 30811   5513     44
          8  2026-08-20T12:09:51Z  derived                 36324   3318     21
          9  2026-08-20T12:42:45Z  derived                 39642   4048     28
         10  2026-08-20T12:48:11Z  derived                 43690   8455     63
         11  2026-08-20T13:00:46Z  derived                 52145   7060     43
         12  2026-08-20T13:16:45Z  derived                 59205   6739     43
         13  2026-08-20T13:17:18Z  derived                 65944   3994     29
         14  2026-08-20T13:40:25Z  derived                 69938   3496     25
    Spearman rho (bytes vs PRIOR CUMULATIVE bytes) = -0.1473
    Spearman rho (bytes vs ORDINAL)                = -0.1473   [identity check: same]
    OLS slope bytes~ordinal = -41.11 bytes/ruling  -> sign negative
    OLS slope bytes~prior_cum = -0.011228  -> sign negative
    mean bytes = 5245.3   min=3307  max=8455  total=73434
    first/last tercile [block size k=5, rule=ceil, disjoint]: first_mean=5285.6 last_mean=5948.8 ratio_last/first=1.125
        first block bytes=[8076, 5349, 4500, 5196, 3307]  last block bytes=[8455, 7060, 6739, 3994, 3496]
    first/last tercile [block size k=4, rule=floor, disjoint]: first_mean=5780.2 last_mean=5322.2 ratio_last/first=0.921
        first block bytes=[8076, 5349, 4500, 5196]  last block bytes=[7060, 6739, 3994, 3496]
    first/last quartile [block size k=4, rule=ceil, disjoint]: first_mean=5780.2 last_mean=5322.2 ratio_last/first=0.921
        first block bytes=[8076, 5349, 4500, 5196]  last block bytes=[7060, 6739, 3994, 3496]
    first/last quartile [block size k=3, rule=floor, disjoint]: first_mean=5975.0 last_mean=4743.0 ratio_last/first=0.794
        first block bytes=[8076, 5349, 4500]  last block bytes=[6739, 3994, 3496]
--- [rec+der] repo anvil: n=0 ---
    (empty — nothing computable)

=== H. cross-check on lines_added (same rows, other size measure) ===
    mobo/local: n=8 rho(lines vs ordinal)=0.0599 slope=0.36 lines/ruling sign=positive
    mobo/web: n=6 rho(lines vs ordinal)=-0.2319 slope=-1.14 lines/ruling sign=negative
    anvil/local: n=0 — not computable
    anvil/web: n=0 — not computable

```

## 3. Provenance (`harness.dump_provenance()`)

```
provenance: in=1650 out=21 dropped=1629 (plan-literal filter: ruling_kind non-null)
provenance: in=1650 out=49 dropped=1601 (operational ruling filter: event_class == 'ruling_issued')
provenance: in=28 out=28 dropped=0 (mobo rulings with parseable timestamp_utc)
provenance: in=21 out=21 dropped=0 (anvil rulings with parseable timestamp_utc)
provenance: in=8 out=8 dropped=0 (mobo/local: drop rulings with null/unparseable timestamp_utc)
provenance: in=8 out=8 dropped=0 (mobo/local: drop rulings with null oracle_bytes_added)
provenance: in=20 out=20 dropped=0 (mobo/web: drop rulings with null/unparseable timestamp_utc)
provenance: in=20 out=6 dropped=14 (mobo/web: drop rulings with null oracle_bytes_added)
provenance: in=5 out=5 dropped=0 (anvil/local: drop rulings with null/unparseable timestamp_utc)
provenance: in=5 out=0 dropped=5 (anvil/local: drop rulings with null oracle_bytes_added)
provenance: in=16 out=16 dropped=0 (anvil/web: drop rulings with null/unparseable timestamp_utc)
provenance: in=16 out=0 dropped=16 (anvil/web: drop rulings with null oracle_bytes_added)
provenance: in=28 out=28 dropped=0 (repo mobo: drop rulings with null/unparseable timestamp_utc)
provenance: in=28 out=14 dropped=14 (repo mobo: drop rulings with null oracle_bytes_added)
provenance: in=21 out=21 dropped=0 (repo anvil: drop rulings with null/unparseable timestamp_utc)
provenance: in=21 out=0 dropped=21 (repo anvil: drop rulings with null oracle_bytes_added)
provenance: in=49 out=14 dropped=35 (Q03 restriction: ruling events, evidence_tier in (recorded, derived))
provenance: in=8 out=8 dropped=0 (rd mobo/local: drop rulings with null/unparseable timestamp_utc)
provenance: in=8 out=8 dropped=0 (rd mobo/local: drop rulings with null oracle_bytes_added)
provenance: in=6 out=6 dropped=0 (rd mobo/web: drop rulings with null/unparseable timestamp_utc)
provenance: in=6 out=6 dropped=0 (rd mobo/web: drop rulings with null oracle_bytes_added)
provenance: in=0 out=0 dropped=0 (rd anvil/local: drop rulings with null/unparseable timestamp_utc)
provenance: in=0 out=0 dropped=0 (rd anvil/local: drop rulings with null oracle_bytes_added)
provenance: in=0 out=0 dropped=0 (rd anvil/web: drop rulings with null/unparseable timestamp_utc)
provenance: in=0 out=0 dropped=0 (rd anvil/web: drop rulings with null oracle_bytes_added)
provenance: in=14 out=14 dropped=0 (rd repo mobo: drop rulings with null/unparseable timestamp_utc)
provenance: in=14 out=14 dropped=0 (rd repo mobo: drop rulings with null oracle_bytes_added)
provenance: in=0 out=0 dropped=0 (rd repo anvil: drop rulings with null/unparseable timestamp_utc)
provenance: in=0 out=0 dropped=0 (rd repo anvil: drop rulings with null oracle_bytes_added)
provenance: in=8 out=8 dropped=0 (lines mobo/local: drop rulings with null/unparseable timestamp_utc)
provenance: in=8 out=8 dropped=0 (lines mobo/local: drop rulings with null oracle_bytes_added)
provenance: in=20 out=20 dropped=0 (lines mobo/web: drop rulings with null/unparseable timestamp_utc)
provenance: in=20 out=6 dropped=14 (lines mobo/web: drop rulings with null oracle_bytes_added)
provenance: in=5 out=5 dropped=0 (lines anvil/local: drop rulings with null/unparseable timestamp_utc)
provenance: in=5 out=0 dropped=5 (lines anvil/local: drop rulings with null oracle_bytes_added)
provenance: in=16 out=16 dropped=0 (lines anvil/web: drop rulings with null/unparseable timestamp_utc)
provenance: in=16 out=0 dropped=16 (lines anvil/web: drop rulings with null oracle_bytes_added)
```

## 4. Headline numbers

### Spearman ρ (ruling `bytes_added` vs prior cumulative bytes), all tiers

| scope | n | ρ vs prior-cum | ρ vs ordinal | identity |
|---|---|---|---|---|
| lane mobo/local | 8 | **+0.1905** | +0.1905 | same |
| lane mobo/web | 6 | **−0.4286** | −0.4286 | same |
| lane anvil/local | 0 | n/a | n/a | — |
| lane anvil/web | 0 | n/a | n/a | — |
| repo mobo (lanes pooled, time-ordered) | 14 | **−0.1473** | −0.1473 | same |
| repo anvil | 0 | n/a | n/a | — |

The plan's identity claim holds exactly: because every `bytes_added` is
positive, the prior-cumulative series is strictly increasing in ordinal and the
two rank correlations are numerically identical in every computable scope.

### First- vs last-QUARTILE mean ruling size, per lane (H015's aggregation)

| lane | n | block k | first-quartile mean | last-quartile mean | last/first |
|---|---|---|---|---|---|
| mobo/local | 8 | 2 (ceil = floor) | 6712.5 | 6899.5 | **1.028** |
| mobo/web | 6 | 2 (ceil) | 3903.5 | 3745.0 | **0.959** |
| mobo/web | 6 | 1 (floor) | 4500.0 | 3496.0 | **0.777** |
| anvil/local, anvil/web | 0 | — | n/a | n/a | n/a |

### First- vs last-TERCILE mean ruling size, per REPOSITORY (H035's aggregation)

| repo | n | block k | first-tercile mean | last-tercile mean | last/first |
|---|---|---|---|---|---|
| mobo | 14 | 5 (ceil) | 5285.6 | 5948.8 | **1.125** |
| mobo | 14 | 4 (floor) | 5780.2 | 5322.2 | **0.921** |
| anvil | 0 | — | n/a | n/a | n/a |

Both tercile split rules are reported because n = 14 is not divisible by 3 and
the two defensible block sizes (5 and 4) put the ratio on opposite sides of
1.0. Repo-level quartiles are also in the output (k=4: 0.921; k=3: 0.794).

### Sign of the slope, per repository (H035's cross-repo condition)

| repo | n | OLS slope bytes~ordinal | sign | OLS slope bytes~prior-cum | sign |
|---|---|---|---|---|---|
| mobo | 14 | −41.11 bytes/ruling | **negative** | −0.011228 | negative |
| anvil | 0 | n/a | **not computable** | n/a | n/a |

Per-lane slopes: mobo/local **+80.69** bytes/ruling (positive); mobo/web
**−94.11** bytes/ruling (negative).

### n of rulings with non-null `oracle_bytes_added`, and dropouts

| scope | rulings | with bytes | dropped: null bytes | dropped: null/unparseable ts |
|---|---|---|---|---|
| mobo total | 28 | **14** | 14 | 0 |
| mobo/local | 8 | 8 | 0 | 0 |
| mobo/web | 20 | 6 | 14 | 0 |
| anvil total | 21 | **0** | 21 | 0 |
| anvil/local | 5 | 0 | 5 | 0 |
| anvil/web | 16 | 0 | 16 | 0 |

### Byte measures on anvil ruling events (harness docstring: mobo-only field)

Anvil ruling events carrying **any** byte measure: **0 of 21**.
`oracle_bytes_added` = 0/21, `files_touched` = 0/21, `gap_seconds` = 0/21.
Mobo rulings: `oracle_bytes_added` 14/28, `files_touched` 28/28,
`gap_seconds` 0/28. The docstring's mobo-only statement is confirmed for
`oracle_bytes_added` on the ruling subset, exactly as expected.

### Restricted to recorded + derived tiers (the data-limit line's request)

The restriction keeps **14 of 49** rulings: mobo 14, anvil **0**. All 14
byte-bearing mobo rulings are already `derived` tier, and all 21 anvil rulings
are `reconstructed`, so:

* every mobo number above is **unchanged** by the restriction (sections G1/G2
  reproduce D and E digit-for-digit);
* the restriction removes the 14 reconstructed mobo/web rulings that carried no
  bytes anyway, and removes the entire anvil side.

### Cross-check on `lines_added` (same rows, other size measure)

mobo/local ρ = +0.0599, slope +0.36 lines/ruling (positive);
mobo/web ρ = −0.2319, slope −1.14 lines/ruling (negative).
Same signs as the `bytes_added` result in both lanes.

### Sensitivity: ordinal taken over ALL dated rulings in the lane

If the ordinal counts every ruling in the lane (including the 14 mobo/web
reconstructed rulings that carry no bytes) rather than only byte-bearing ones:
mobo/local is unchanged (ρ = +0.1905, slope +80.69); mobo/web keeps ρ = −0.4286
(rank-preserving) with slope −22.52 bytes/ruling, still negative. No sign flips.

## 5. Data-limit notes

* **The anvil half of this query is empty, and not for the reason the plan
  anticipated.** The plan expected the 48%-null `timestamp_utc` limit to bite.
  It did not: **all 21 anvil ruling events are dated** (0 dropped for null or
  unparseable timestamps). They are instead unusable for two other reasons:
  1. **No byte measure exists.** `oracle_bytes_added` is null on all 21, as the
     harness docstring states for the whole anvil repo. There is no substitute
     — `files_touched` and `gap_seconds` are null on all 21 too. The y-variable
     of both hypotheses does not exist on anvil, so ρ, quartile means, tercile
     means and the slope sign are all **not computable** for anvil, and no
     restriction or reordering can recover them.
  2. **No ordering exists either.** All 21 anvil rulings share the single
     timestamp `2026-08-20T00:00:00Z` with `timestamp_precision = "date"`
     (1 distinct value across 21 records). Even with a size variable, the
     ordinal could not be assigned from timestamps within or across rounds.
* **H035's cross-repository sign condition therefore has no anvil input.** The
  mobo slope sign is reported (negative, −41.11 bytes/ruling); the anvil slope
  sign is reported as not computable, not as any particular sign.
* **Small n.** mobo/local n = 8 and mobo/web n = 6 are the two lane series
  H015 reads. At n = 6 a "quartile" is 1–2 records depending on the rounding
  rule, and the two rules give last/first ratios of 0.959 and 0.777; both are
  reported rather than a single choice. At n = 14 the tercile block is 4 or 5
  records and the two rules give 0.921 and 1.125; both are reported. No
  significance test is attached to any ρ at these n.
* **Tier composition.** Every byte-bearing mobo ruling is `derived` tier; no
  ruling anywhere is `recorded` tier. The mobo/web lane mixes 6 derived
  (byte-bearing) and 14 reconstructed (byte-less) rulings — the reconstructed
  ones are the entire mobo dropout for null bytes.
* **Tier drift** (+194 s / +228 s / +5841 s ledger-vs-machine, per
  `preflight-calibration.md`) is not load-bearing here: the ordering used is
  within a single lane's own ruling commits, and no ledger-lane rulings enter
  the series (mobo ruling events are lanes `local` and `web` only, no
  `ledger-local` / `ledger-web` / `runner` rulings exist).
* **Id coverage** (~34% of events carry any id) is not load-bearing here: the
  query reads no ids, so `ids_for()` / `key_for()` were not needed.
* **Harness gaps noted, not patched:** (a) no accessor for `ruling_kind` /
  `event_class` ruling selection, and the plan's named field is anvil-only;
  (b) no accessor for `oracle_bytes_added`, whose dict shape is not documented
  in the module docstring (the docstring calls it a mobo-only field without
  stating it is `{lines_added, bytes_added}`). Both were handled downstream of
  `harness.load()` in the query code above.
