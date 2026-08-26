# Q23 — `exit_code` × `event_subclass` crosstab on worker failures

**Query:** Q23  **Serves:** H028 (AGENT-BASE H7, SOLO SHARP)
**Harness:** `postmortem/analysis/harness.py` v1.0.1-frozen-20260826 (unmodified)
**Corpus:** `postmortem/reconciled/events_unified.jsonl`, 1650 records, branch `postmortem_anvil`
**Script:** `postmortem/analysis/queries/q23.py` (run: `cd postmortem/analysis/queries && python3 q23.py`)

Numbers and provenance only. No verdicts, no interpretation.

---

## 1. Inclusion rule (part of the numbers)

### 1a. What `exit_code` is, per repo

`exit_code` is populated on **19 of 1650** records, **all of them `repo=="anvil"`,
`lane=="local"`, `evidence_tier=="recorded"`** — 14×`0`, 2×`2`, 2×`3`, 1×`5`.
It is `null` on all 616 mobo records and on the other 1015 anvil records.
**`exit_code == 1` never occurs in the field, anywhere in the corpus (0 rows).**

`event_subclass` is informative on anvil only: anvil has 50 distinct subclass
values and `subclass == class` on 93/1034 rows; **mobo has 12 distinct values and
`subclass == class` on 616/616 rows** — mobo's `event_subclass` is a pure echo of
`event_class` and carries no failure taxonomy. This is why the query also
crosstabs against `source_ref`/raw-text categories, as the plan's Q23 line
requires.

Text also lives in different fields per repo: on mobo `raw` is empty on 616/616
rows and the log line is in `notes`; on anvil `raw` is non-empty on 1034/1034.
Every regex here runs over `raw + " || " + notes` so one rule serves both.

### 1b. The failure population — three candidate rules, stated exactly

The plan named three candidates (`worker_failed` / `worker_result` with nonzero
exit / `check_failed`). They were evaluated separately and the third was
**excluded** from the failure population:

**RULE A — machine-typed worker failure, fields only (repo-agnostic).**

```
event_class == "worker_result"
AND ( event_subclass in {"worker_failed", "worker_killed"}
      OR (exit_code is not None and exit_code != 0) )
```

Yield: **7 rows**, all `repo=anvil`, `lane=local`, `tier=recorded`. Rule A yields
**zero mobo rows** — mobo's driver never emits a typed failure subclass and never
writes `exit_code`.

**RULE B — text-asserted worker/dispatch failure, any `event_class`.** Applied
because Rule A is structurally blind to three of the four lanes. Ten patterns,
each a separate documented clause (`RULE_B_PATTERNS` in the code):
`worker_failed_phrase`, `failed_with_exit`, `engine_death`, `worker_died`,
`worker_killed`, `terminated`, `session_usage_limit`, `spawn_setup_failed`,
`dispatch_refused`, `spawn_branch_collision`. Sweep hits: **28 rows**.

**RULE B exclusions — 10 event_ids listed, 6 of which the sweep actually caught**
(each printed with its reason in output section S2b): four *finding* rows
(F20/F29/F28/F37) and two *ledger-commit subject lines* that **describe** a
failure class rather than being one; one `sweep-branches` line matched on an
unrelated word; one `engine exited 0 but committed nothing` line (exit 0); one
readiness check reporting `EXIT=0 GREEN`; one platform setup-script failure
(exit 8) that is not a worker dispatch.

**FAILURE POPULATION = Rule A ∪ Rule B(after exclusions) = 22 rows.**

**RULE C — `event_class == "check_failed"` (44 rows) is reported separately in
S8 and kept OUT.** Reason: these are PR/CI check outcomes, not worker-process
exits. **0/44 carry an `exit_code` field, 0/44 yield an exit code from text, and
0/44 intersect the failure population** — including them would add 44 rows of
pure `exit=null` and change every percentage without adding one exit code.

Run-level stops that carry an exit code (`run stop, exit code 0/3`, `Stopped …
with exit code 5`) are also excluded and listed for contrast in S9 — 6 rows.

### 1c. `exit_effective` — how an exit code is attributed to a row

Field first, text second, in this order:

1. `exit_code` field if non-null → source `field`
2. else first match of `exit\s*=\s*(\d+)`, `exit\s+code\s+(\d+)`,
   `exit(?:ed)?\s+(\d+)\b`, `\(exit\s+(\d+)\)` over `raw||notes` → source `text`
3. else `None` → source `absent`

### 1d. Three counting units are reported, because they differ

| unit | n | what it counts |
| --- | ---: | --- |
| **rows** | 22 | one per corpus record in the population |
| **deduped rows** | 16 | mechanical collapse of identical normalised text within `(repo, lane, canonical round, worker_role, exit_effective)` — the same driver line extracted off two source branches (`round "final"` ≡ `3.6`) |
| **incidents** | 9 | one per physical dispatch that ended badly; hand-assigned, every member id and its `source_path`+`source_line` printed in S7b/S7c so the grouping is checkable |

## 2. Query code (reproducible as-is)

```python
#!/usr/bin/env python3
"""Q23 — exit_code x event_subclass crosstab on worker failures (serves H028).

Numbers and provenance only. No verdicts.
"""
import re
import sys
import collections

sys.path.insert(0, "/home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/analysis")
import harness

OUT = []
def p(*a):
    OUT.append(" ".join(str(x) for x in a))

rows = harness.load()
p(f"harness {harness.HARNESS_VERSION}; loaded {len(rows)} records")
harness.provenance(rows, rows, "harness.load() — no filter, full corpus")

# ---------------------------------------------------------------- field state
p("")
p("=== S0. FIELD STATE: exit_code is anvil-only ===")
c = collections.Counter((r["repo"], "null" if r["exit_code"] is None else r["exit_code"])
                        for r in rows)
p(f"{'repo':6} {'exit_code':>10} {'n':>5}")
for (repo, v), n in sorted(c.items(), key=lambda x: (x[0][0], str(x[0][1]))):
    p(f"{repo:6} {str(v):>10} {n:>5}")
nonnull = [r for r in rows if r["exit_code"] is not None]
harness.provenance(rows, nonnull, "exit_code field non-null (any value, any class)")
p(f"exit_code non-null: {len(nonnull)}/{len(rows)}  "
  f"repos={sorted({r['repo'] for r in nonnull})}  "
  f"lanes={sorted({r['lane'] for r in nonnull})}  "
  f"tiers={sorted({r['evidence_tier'] for r in nonnull})}")
p(f"exit_code==1 anywhere in the FIELD: "
  f"{sum(1 for r in rows if r['exit_code'] == 1)}")

p("")
p("=== S0b. event_subclass informativeness per repo ===")
for repo in ("mobo", "anvil"):
    sub = {r["event_subclass"] for r in rows if r["repo"] == repo}
    same = sum(1 for r in rows
               if r["repo"] == repo and r["event_subclass"] == r["event_class"])
    tot = sum(1 for r in rows if r["repo"] == repo)
    p(f"{repo}: {len(sub)} distinct event_subclass values; "
      f"subclass==class on {same}/{tot} rows")

# ---------------------------------------------- text field used for all regex
def text(r):
    """Full searchable text of a record. mobo rows carry '' in `raw` and put
    the log line in `notes`; anvil rows carry the log line in `raw`. Both are
    concatenated so one regex serves both repos."""
    return ((r.get("raw") or "") + " || " + (r.get("notes") or "")).strip()

p("")
p("=== S0c. where the log text lives, per repo ===")
for repo in ("mobo", "anvil"):
    rr = [r for r in rows if r["repo"] == repo]
    p(f"{repo}: raw non-empty on {sum(1 for r in rr if (r.get('raw') or '').strip())}/{len(rr)}, "
      f"notes non-empty on {sum(1 for r in rr if (r.get('notes') or '').strip())}/{len(rr)}")

# --------------------------------------------------------- INCLUSION RULE A
# Rule A (machine-typed worker failure, field-only, repo-agnostic):
#   event_class == "worker_result"
#   AND ( event_subclass in {"worker_failed","worker_killed"}
#         OR (exit_code is not None and exit_code != 0) )
RULE_A_SUBCLASSES = {"worker_failed", "worker_killed"}

def rule_a(r):
    if r["event_class"] != "worker_result":
        return False
    if r["event_subclass"] in RULE_A_SUBCLASSES:
        return True
    return r["exit_code"] is not None and r["exit_code"] != 0

wr = [r for r in rows if r["event_class"] == "worker_result"]
harness.provenance(rows, wr, "event_class == 'worker_result'")
A = [r for r in rows if rule_a(r)]
harness.provenance(wr, A, "RULE A: worker_result AND (subclass in {worker_failed,"
                          "worker_killed} OR exit_code not in {None,0})")

# --------------------------------------------------------- INCLUSION RULE B
# Rule B (text-asserted worker/dispatch failure), applied to EVERY event_class
# because mobo's event_subclass is a pure echo of event_class and its web /
# ledger lanes carry failures only as ledger prose. Patterns, each one a
# separate documented clause:
RULE_B_PATTERNS = [
    ("worker_failed_phrase",  r"worker[^.|]{0,80}?fail(?:ed|ure)"),
    ("failed_with_exit",      r"fail\w*\s+with\s+exit"),
    ("engine_death",          r"engine\s+(?:did not finish|exited|died)"),
    ("worker_died",           r"worker\s+died"),
    ("worker_killed",         r"(?:worker|dispatch)[^.|]{0,80}?kill(?:ed)?"),
    ("terminated",            r"^Terminated\b"),
    ("session_usage_limit",   r"(?:session|usage)\s+limit"),
    ("spawn_setup_failed",    r"setup failed \(exit \d+\)"),
    ("dispatch_refused",      r"dispatch[^.|]{0,60}?Refused, exit"),
    ("spawn_branch_collision", r"spawn-worker: branch '[^']+' already exists"),
]
RULE_B_RE = [(name, re.compile(pat, re.I | re.M)) for name, pat in RULE_B_PATTERNS]

def rule_b_hits(r):
    t = text(r)
    return [name for name, rx in RULE_B_RE if rx.search(t)]

B_all = [r for r in rows if rule_b_hits(r)]
harness.provenance(rows, B_all, "RULE B raw sweep: >=1 of 9 worker-failure text "
                                "patterns in raw||notes, any event_class")

# Rule B EXCLUSIONS — rows the sweep catches that are not a worker failing.
# Each exclusion is by event_id, and each carries its stated reason.
B_EXCLUDE = {
    # meta/finding rows: they DESCRIBE a failure class, they are not a failure
    "local:0380": "finding F20 text — describes a worker death, is a finding row",
    "local:0500": "finding F29 text — describes a mis-reported failure, is a finding row",
    "web:0824":   "finding F28 text — describes the 10-min kill rule, is a finding row",
    "web:0873":   "finding F37 text — describes the usage-limit exit-1 rule, is a finding row",
    "local:0621": "ledger_commit subject line quoting F21/F22 (pkill), not a worker result",
    "web:1031":   "ledger_commit subject line quoting F37, not a worker result",
    "local:0491": "sweep-branches line ('0 refused'), matched on an unrelated word",
    "local:0580": "spawn_worker_note: 'engine exited 0 but committed nothing' — exit 0",
    "web:0718":   "setup readiness check reporting EXIT=0 GREEN — a pass, not a failure",
    "web:0637":   "platform setup-script failure (exit 8) — not a worker dispatch",
}
B_fired = sorted({r["event_id"] for r in B_all} & set(B_EXCLUDE))
B = [r for r in B_all if r["event_id"] not in B_EXCLUDE]
harness.provenance(B_all, B, f"RULE B exclusions: {len(B_fired)} of {len(B_EXCLUDE)} listed "
                             "exclusion ids actually matched the sweep and were removed "
                             "(finding/ledger-commit prose ABOUT failures, exit-0 lines, "
                             "non-worker setup failures); each id+reason printed in S2b")

# Union population used for the crosstab.
seen = set()
POP = []
for r in rows:                       # keep corpus order
    if (rule_a(r) or r in B) and r["event_id"] not in seen:
        seen.add(r["event_id"])
        POP.append(r)
harness.provenance(rows, POP, "FAILURE POPULATION = Rule A UNION Rule B(after exclusions)")

# ------------------------------------------------ exit code, field then text
EXIT_TEXT_RE = [
    re.compile(r"exit\s*=\s*(\d+)", re.I),
    re.compile(r"exit\s+code\s+(\d+)", re.I),
    re.compile(r"exit(?:ed)?\s+(\d+)\b", re.I),
    re.compile(r"\(exit\s+(\d+)\)", re.I),
]

def exit_effective(r):
    """(value, source). Field wins; else first text regex that matches."""
    if r["exit_code"] is not None:
        return r["exit_code"], "field"
    t = text(r)
    for rx in EXIT_TEXT_RE:
        m = rx.search(t)
        if m:
            return int(m.group(1)), "text"
    return None, "absent"

# --------------------------------------------------- mechanical failure kind
# Ordered; first match wins. Derived from raw/notes text only.
KIND_RULES = [
    ("session/usage limit",  r"(?:session|usage)\s+limit"),
    ("harness/timeout kill", r"^Terminated\b|killed by the web harness|10-minute ceiling"),
    ("setup/branch collision (spawn-worker exit 2)", r"setup failed \(exit \d+\)|already exists"),
    ("engine death (did not finish)", r"engine did not finish|engine (?:exited|died)|worker died"),
    ("unspecified worker failure", r"worker[^.|]{0,80}?fail"),
]
KIND_RE = [(k, re.compile(v, re.I | re.M)) for k, v in KIND_RULES]

def kind(r):
    t = text(r)
    for k, rx in KIND_RE:
        if rx.search(t):
            return k
    return "unclassified"

# ------------------------------------------------------------------ printing
def dump(pop, title):
    p("")
    p(f"=== {title}  (n={len(pop)}) ===")
    if not pop:
        p("(empty)")
        return
    p(f"{'event_id':14} {'repo':5} {'lane':13} {'round':6} {'tier':14} "
      f"{'subclass':28} {'exit':>5} {'src':6} {'kind':46} source_ref")
    for r in pop:
        ev, src = exit_effective(r)
        p(f"{r['event_id']:14} {r['repo']:5} {r['lane']:13} {str(r['round']):6} "
          f"{r['evidence_tier']:14} {str(r['event_subclass']):28} "
          f"{str(ev):>5} {src:6} {kind(r):46} {str(r['source_ref'])[:44]}")

def crosstab(pop, title, exit_src="effective"):
    p("")
    p(f"--- CROSSTAB {title} (n={len(pop)}) ---")
    if not pop:
        p("(empty)")
        return
    tab = collections.Counter()
    subs, exits = set(), set()
    for r in pop:
        if exit_src == "field":
            ev = r["exit_code"]
        else:
            ev, _ = exit_effective(r)
        ev = "null" if ev is None else ev
        sub = r["event_subclass"]
        tab[(sub, ev)] += 1
        subs.add(sub)
        exits.add(ev)
    order = sorted(exits, key=lambda x: (x == "null", x))
    p(f"{'event_subclass':30} " + " ".join(f"{'exit='+str(e):>10}" for e in order) + f" {'TOT':>6}")
    for s in sorted(subs):
        rowc = [tab[(s, e)] for e in order]
        p(f"{s:30} " + " ".join(f"{v:>10}" for v in rowc) + f" {sum(rowc):>6}")
    tots = [sum(tab[(s, e)] for s in subs) for e in order]
    p(f"{'TOTAL':30} " + " ".join(f"{v:>10}" for v in tots) + f" {sum(tots):>6}")

def kindtab(pop, title):
    p("")
    p(f"--- CROSSTAB (kind x exit_effective) {title} (n={len(pop)}) ---")
    if not pop:
        p("(empty)")
        return
    tab = collections.Counter()
    kinds, exits = set(), set()
    for r in pop:
        ev, _ = exit_effective(r)
        ev = "null" if ev is None else ev
        tab[(kind(r), ev)] += 1
        kinds.add(kind(r))
        exits.add(ev)
    order = sorted(exits, key=lambda x: (x == "null", x))
    p(f"{'failure kind':46} " + " ".join(f"{'exit='+str(e):>10}" for e in order) + f" {'TOT':>6}")
    for k in sorted(kinds):
        rowc = [tab[(k, e)] for e in order]
        p(f"{k:46} " + " ".join(f"{v:>10}" for v in rowc) + f" {sum(rowc):>6}")

# ---------------------------------------------------------------- S1 Rule A
dump(A, "S1. RULE A population (machine-typed worker failure, field-only)")
crosstab(A, "RULE A — exit_code FIELD x event_subclass", exit_src="field")
for tier in harness.TIERS:
    sub = [r for r in A if r["evidence_tier"] == tier]
    harness.provenance(A, sub, f"RULE A split: evidence_tier == '{tier}'")
    crosstab(sub, f"RULE A tier={tier} — exit_code FIELD x event_subclass", exit_src="field")

# ------------------------------------------------------------ S2 population
dump(POP, "S2. FULL FAILURE POPULATION (Rule A UNION Rule B)")

p("")
p("=== S2b. Rule B exclusions (event_id -> reason; 'FIRED' = the sweep had caught it) ===")
for k, v in sorted(B_EXCLUDE.items()):
    p(f"  {'FIRED ' if k in B_fired else 'unused'} {k:14} {v}")
p(f"Rule B sweep hits: {len(B_all)}; exclusions that fired: {len(B_fired)}; "
  f"Rule B kept: {len(B)}")
p("")
p("Which Rule B pattern matched which kept row:")
for r in B:
    p(f"  {r['event_id']:14} {r['repo']:5} {','.join(rule_b_hits(r))}")

# ------------------------------------------------ S3 crosstabs split by tier
crosstab(POP, "FULL POPULATION, both repos pooled — exit_effective x event_subclass")
for tier in harness.TIERS:
    sub = [r for r in POP if r["evidence_tier"] == tier]
    harness.provenance(POP, sub, f"FULL POP split: evidence_tier == '{tier}'")
    crosstab(sub, f"FULL POPULATION tier={tier} — exit_effective x event_subclass")

for repo in ("mobo", "anvil"):
    rp = [r for r in POP if r["repo"] == repo]
    harness.provenance(POP, rp, f"FULL POP split: repo == '{repo}'")
    crosstab(rp, f"repo={repo} — exit_effective x event_subclass")
    for tier in harness.TIERS:
        sub = [r for r in rp if r["evidence_tier"] == tier]
        harness.provenance(rp, sub, f"repo={repo} split: evidence_tier == '{tier}'")
        crosstab(sub, f"repo={repo} tier={tier} — exit_effective x event_subclass")

# ------------------------------------------------------ S4 kind crosstabs
kindtab(POP, "FULL POPULATION, pooled")
for tier in harness.TIERS:
    sub = [r for r in POP if r["evidence_tier"] == tier]
    kindtab(sub, f"tier={tier}")
for repo in ("mobo", "anvil"):
    rp = [r for r in POP if r["repo"] == repo]
    kindtab(rp, f"repo={repo}")

# ------------------------------------------------------ S5 per (repo,lane)
p("")
p("=== S5. FULL POPULATION per (repo, lane, tier) ===")
c = collections.Counter((r["repo"], r["lane"], r["evidence_tier"]) for r in POP)
allc = collections.Counter((r["repo"], r["lane"]) for r in rows)
p(f"{'repo':6} {'lane':14} {'tier':14} {'failures':>9} {'lane total rows':>16}")
for k in sorted(c):
    p(f"{k[0]:6} {k[1]:14} {k[2]:14} {c[k]:>9} {allc[(k[0],k[1])]:>16}")
p("Failure rows per lane of the four-lane frame (0 = the lane contributes nothing):")
FOUR = [("mobo", "local"), ("mobo", "web"), ("anvil", "local"), ("anvil", "web")]
for repo, lane in FOUR:
    n = sum(1 for r in POP if r["repo"] == repo and r["lane"] == lane)
    p(f"  {repo}/{lane}: {n}")
for lane in ("ledger-local", "ledger-web", "runner"):
    n = sum(1 for r in POP if r["repo"] == "mobo" and r["lane"] == lane)
    p(f"  mobo/{lane} (mobo-only companion lane, outside the four-lane frame): {n}")

# ------------------------------------------------------ S6 headline fractions
p("")
p("=== S6. HEADLINE FRACTIONS (H028 reads these) ===")
def frac(pop, label):
    if not pop:
        p(f"{label}: n=0")
        return
    ev = [exit_effective(r)[0] for r in pop]
    n1 = sum(1 for v in ev if v == 1)
    nn = sum(1 for v in ev if v is None)
    dist = collections.Counter("null" if v is None else v for v in ev)
    kinds = {kind(r) for r in pop}
    subs = {r["event_subclass"] for r in pop}
    p(f"{label}: n={len(pop)}  exit==1: {n1} ({100*n1/len(pop):.1f}%)  "
      f"exit unknown: {nn} ({100*nn/len(pop):.1f}%)  "
      f"distinct exit values(non-null): {sorted({v for v in ev if v is not None})}  "
      f"distribution={dict(sorted(dist.items(), key=lambda x:(x[0]=='null',str(x[0]))))}")
    p(f"    distinct event_subclass: {len(subs)} {sorted(subs)}")
    p(f"    distinct failure kinds:  {len(kinds)} {sorted(kinds)}")
    known = [v for v in ev if v is not None]
    if known:
        k1 = sum(1 for v in known if v == 1)
        p(f"    among the {len(known)} with a KNOWN exit code: exit==1 = {k1} ({100*k1/len(known):.1f}%)")

frac(A, "RULE A (field-only) pooled")
frac(POP, "FULL POPULATION pooled")
for tier in harness.TIERS:
    frac([r for r in POP if r["evidence_tier"] == tier], f"FULL POPULATION tier={tier}")
for repo in ("mobo", "anvil"):
    frac([r for r in POP if r["repo"] == repo], f"FULL POPULATION repo={repo}")
    for tier in harness.TIERS:
        frac([r for r in POP if r["repo"] == repo and r["evidence_tier"] == tier],
             f"FULL POPULATION repo={repo} tier={tier}")

# ------------------------------------------- S7 duplicate physical events
p("")
p("=== S7. DUPLICATE OBSERVATIONS OF ONE LINE inside the failure population ===")
p("anvil round 'final' IS round 3.6 (harness key_for canonicalisation); the same")
p("driver line is extracted once off origin/chore/test-report-local and once off")
p("origin/run/local. Grouping the population on (repo, lane, CANONICAL round,")
p("worker_role, exit_effective, normalised text):")
def canon_round(r):
    return "3.6" if r.get("round") == "final" else str(r.get("round"))
def norm(r):
    # anvil puts the log line in raw; mobo leaves raw empty and puts it in notes
    # behind a "spawn-worker notice:" prefix and in front of extractor boilerplate.
    t = (r.get("raw") or "").strip() or (r.get("notes") or "")
    t = re.split(r"\s*\|\s*(?:timestamp_utc bounded|files_touched is empty"
                 r"|file_class is null)", t)[0]
    t = re.sub(r"^-?\s*\d{2}:\d{2}:\d{2}Z\s*", "", t)
    t = re.sub(r"^(?:deliver-loop:|spawn-worker notice:)\s*", "", t)
    return re.sub(r"\s+", " ", t).strip().lower()
g = collections.defaultdict(list)
for r in POP:
    g[(r["repo"], r["lane"], canon_round(r), str(r["worker_role"]),
       str(exit_effective(r)[0]), norm(r))].append(r)
dupes = {k: v for k, v in g.items() if len(v) > 1}
p(f"groups with >1 member: {len(dupes)}")
for k, v in dupes.items():
    p(f"  exit={k[4]:>4} rows={[x['event_id'] for x in v]} "
      f"rounds={[x['round'] for x in v]} refs={[x['source_ref'] for x in v]}")
    p(f"      text: {k[5][:110]}")
dedup = [v[0] for v in g.values()]
harness.provenance(POP, dedup, "DEDUP variant: collapse same-text/same-exit rows that are "
                               "one physical driver line seen from two source branches")
crosstab(dedup, "DEDUPED population — exit_effective x event_subclass")
frac(dedup, "DEDUPED population pooled")

# ------------------------------------------- S7b incident-level grouping
p("")
p("=== S7b. INCIDENT-LEVEL GROUPING (hand-assigned; grouping stated per incident) ===")
p("A worker-failure INCIDENT = one dispatch that ended badly. The corpus records")
p("each incident on several lines (spawn-worker stderr, the driver's own report,")
p("the run.md copy, the ledger row, the worker log). Grouping below is by")
p("(repo, lane, canonical round, dispatch line number / timestamp) read off the")
p("adjacency printed in S7c. Every member id is listed so the grouping is checkable.")
INCIDENTS = [
    ("I1", "mobo",  "local", "-",   "steward-od-6 @09:18:32Z",
     ["local-0040", "local-0041", "local-0043"],
     "spawn-worker: branch 'worker/steward-od-6' already exists -> setup failed (exit 2) "
     "-> driver: 'worker failed' (NO exit code printed)"),
    ("I2", "mobo",  "web",   "-",   "STEWARD, ledger row 8",
     ["web-0163"],
     "ledger prose: exit=1 commits=0, cause 'You've hit your session limit'"),
    ("I3", "anvil", "local", "3.2", "steward-od-1 @09:15:24Z dispatch",
     ["local:0355", "local:0356", "local:0244", "local:0323"],
     "branch already exists -> setup failed (exit 2) -> driver: 'steward worker failed' "
     "(NO exit code printed on this round)"),
    ("I4", "anvil", "local", "3.3", "spawn-worker timeout wrapper",
     ["local:0370"],
     "shell 'Terminated' from the SESSION_TIMEOUT wrapper; no exit code recorded"),
    ("I5", "anvil", "local", "3.6", "steward-od-1 @13:28:21Z dispatch (iteration 7)",
     ["local:0577", "local:0578", "local:0478", "local:0546", "local:0447"],
     "branch already exists -> setup failed (exit 2) -> driver: 'failed with exit code 2 "
     "- its engine did not finish' (cause string contradicts the spawn-worker line)"),
    ("I6", "anvil", "local", "3.6", "steward-od-1 @13:28:25Z dispatch (iteration 8)",
     ["local:0579", "local:0580", "local:0483", "local:0552", "local:0448"],
     "WORKER_RESULT exit=0 commits=0 -> spawn-worker: 'the engine exited 0 but committed "
     "nothing' -> driver: 'failed with exit code 3 - its engine did not finish' "
     "(the engine DID finish, at exit 0)"),
    ("I7", "anvil", "web",   "3.2", "STEWARD dispatch @08:36:09Z",
     ["web:0794"],
     "dispatch call killed by the web harness at its 10-minute ceiling; result line lost, "
     "no exit code"),
    ("I8", "anvil", "web",   "3.6", "STEWARD dispatch @13:17:41Z",
     ["web:0851"],
     "ledger prose: 'Refused, exit 2, correctly: branch already exists ... setup failed "
     "(exit 2)'"),
    ("I9", "anvil", "web",   "3.6", "ORACLE dispatch @13:49:15Z (oracle-20260820134915)",
     ["web:0856", "web:0908", "web:0909"],
     "ledger: 'Failed on the account's usage limit'; worker log body is the single line "
     "'You've hit your session limit'; F37 states the driver sees only 'engine exited 1'"),
]
by_id = {r["event_id"]: r for r in rows}
p("")
p(f"{'inc':4} {'repo':5} {'lane':6} {'rnd':4} {'exits seen on member rows':28} "
  f"{'tiers':34} members")
inc_rows_in_pop = 0
for iid, repo, lane, rnd, anchor, members, story in INCIDENTS:
    evs, tiers = [], []
    for m in members:
        r = by_id[m]
        v, s = exit_effective(r)
        evs.append(f"{v}({s[0]})")
        tiers.append(r["evidence_tier"])
        if m in seen:
            inc_rows_in_pop += 1
    p(f"{iid:4} {repo:5} {lane:6} {rnd:4} {','.join(evs):28} "
      f"{','.join(sorted(set(tiers))):34} {' '.join(members)}")
    p(f"       anchor: {anchor}")
    p(f"       chain:  {story}")
    p(f"       in failure population: {[m for m in members if m in seen]}")
    p(f"       NOT in population:     {[m for m in members if m not in seen]}")
p("")
p(f"incidents: {len(INCIDENTS)}; member rows listed: "
  f"{sum(len(i[5]) for i in INCIDENTS)}; of those inside the failure population: "
  f"{inc_rows_in_pop} (population size {len(POP)})")
notcov = [r['event_id'] for r in POP
          if r['event_id'] not in {m for i in INCIDENTS for m in i[5]}]
p(f"population rows NOT assigned to an incident: {notcov}")

p("")
p("--- incident-level exit-code / kind table (one row per physical failure) ---")
INC_EXIT = {  # exit code the DRIVER attached to the incident, or None if it printed none
    "I1": None, "I2": 1, "I3": None, "I4": None,
    "I5": 2, "I6": 3, "I7": None, "I8": 2, "I9": None,
}
INC_KIND = {
    "I1": "setup/branch collision", "I2": "session/usage limit",
    "I3": "setup/branch collision", "I4": "harness/timeout kill",
    "I5": "setup/branch collision", "I6": "engine exit 0, no commits (no-op)",
    "I7": "harness/timeout kill",   "I8": "setup/branch collision",
    "I9": "session/usage limit",
}
p(f"{'inc':4} {'repo':5} {'lane':6} {'driver exit':>11}  kind")
for iid, repo, lane, rnd, *_ in INCIDENTS:
    p(f"{iid:4} {repo:5} {lane:6} {str(INC_EXIT[iid]):>11}  {INC_KIND[iid]}")
ce = collections.Counter("null" if INC_EXIT[i[0]] is None else INC_EXIT[i[0]] for i in INCIDENTS)
p(f"incident-level exit distribution: "
  f"{dict(sorted(ce.items(), key=lambda x:(x[0]=='null', str(x[0]))))}")
ck = collections.Counter(INC_KIND[i[0]] for i in INCIDENTS)
p(f"incident-level kind distribution:  {dict(sorted(ck.items()))}")
known = [INC_EXIT[i[0]] for i in INCIDENTS if INC_EXIT[i[0]] is not None]
p(f"incidents with a driver-printed exit code: {len(known)}/{len(INCIDENTS)}; "
  f"of those, exit==1: {sum(1 for v in known if v == 1)} "
  f"({100*sum(1 for v in known if v == 1)/len(known):.1f}%)")
p("kinds appearing under each incident-level exit code:")
m = collections.defaultdict(set)
for i in INCIDENTS:
    m["null" if INC_EXIT[i[0]] is None else INC_EXIT[i[0]]].add(INC_KIND[i[0]])
for k in sorted(m, key=lambda x: (x == "null", str(x))):
    p(f"  exit={k}: {len(m[k])} kind(s) {sorted(m[k])}")

# ------------------------------------------- S7c adjacency evidence
p("")
p("=== S7c. ADJACENCY EVIDENCE for the S7b grouping (source_path + source_line) ===")
for iid, repo, lane, rnd, anchor, members, story in INCIDENTS:
    p(f"-- {iid} ({repo}/{lane} round {rnd}) --")
    for m in members:
        r = by_id[m]
        p(f"   {m:14} {str(r['source_path'])[:52]:52} line={str(r['source_line']):>5} "
          f"ts={str(r['timestamp_utc']):22} {str(r['event_subclass']):24} "
          f"{text(r).split(' || ')[0][:78]}")

# ------------------------------------------- S8 check_failed (3rd candidate)
p("")
p("=== S8. THIRD CANDIDATE — event_class == 'check_failed', reported SEPARATELY ===")
cf = [r for r in rows if r["event_class"] == "check_failed"]
harness.provenance(rows, cf, "CANDIDATE C: event_class == 'check_failed' (kept OUT of the "
                             "failure population — these are PR/CI check outcomes, not "
                             "worker-process exits)")
c = collections.Counter((r["repo"], r["lane"], r["evidence_tier"], r["event_subclass"]) for r in cf)
p(f"{'repo':6} {'lane':14} {'tier':14} {'subclass':16} {'n':>4}")
for k in sorted(c):
    p(f"{k[0]:6} {k[1]:14} {k[2]:14} {k[3]:16} {c[k]:>4}")
p(f"check_failed rows with a non-null exit_code FIELD: "
  f"{sum(1 for r in cf if r['exit_code'] is not None)}/{len(cf)}")
ce = collections.Counter(exit_effective(r)[0] for r in cf)
p(f"check_failed exit_effective distribution (field-or-text): "
  f"{dict(sorted(ce.items(), key=lambda x:(x[0] is None, str(x[0]))))}")
p(f"check_failed rows intersecting the failure population: "
  f"{len([r for r in cf if r['event_id'] in seen])}")

# ------------------------------------------- S9 run-level exits (context)
p("")
p("=== S9. RUN-LEVEL exits (NOT workers; listed so they are not mistaken for them) ===")
runex = [r for r in rows
         if r["event_id"] not in seen
         and re.search(r"run stop|run_stopped|Stopped \d{4}-", text(r) + str(r["event_subclass"]), re.I)
         and exit_effective(r)[0] is not None]
harness.provenance(rows, runex, "run-level stop lines carrying an exit code (context only, "
                                "excluded from the worker-failure population)")
for r in runex:
    ev, src = exit_effective(r)
    p(f"  {r['event_id']:14} {r['repo']:5} {r['lane']:13} {r['evidence_tier']:14} "
      f"{str(r['event_subclass']):18} exit={ev} ({src})  {text(r)[:95]}")

print("\n".join(OUT))
print()
print("### PROVENANCE ###")
print(harness.dump_provenance())
```

## 3. Raw output (verbatim)

```
harness 1.0.1-frozen-20260826; loaded 1650 records

=== S0. FIELD STATE: exit_code is anvil-only ===
repo    exit_code     n
anvil           0    14
anvil           2     2
anvil           3     2
anvil           5     1
anvil        null  1015
mobo         null   616
exit_code non-null: 19/1650  repos=['anvil']  lanes=['local']  tiers=['recorded']
exit_code==1 anywhere in the FIELD: 0

=== S0b. event_subclass informativeness per repo ===
mobo: 12 distinct event_subclass values; subclass==class on 616/616 rows
anvil: 50 distinct event_subclass values; subclass==class on 93/1034 rows

=== S0c. where the log text lives, per repo ===
mobo: raw non-empty on 0/616, notes non-empty on 616/616
anvil: raw non-empty on 1034/1034, notes non-empty on 947/1034

=== S1. RULE A population (machine-typed worker failure, field-only)  (n=7) ===
event_id       repo  lane          round  tier           subclass                      exit src    kind                                           source_ref
local:0244     anvil local         3.2    recorded       worker_failed                 None absent unspecified worker failure                     origin/chore/test-report-local
local:0323     anvil local         3.2    recorded       worker_failed                 None absent unspecified worker failure                     origin/chore/test-report-local
local:0370     anvil local         3.3    recorded       worker_killed                 None absent harness/timeout kill                           origin/chore/test-report-local
local:0478     anvil local         3.6    recorded       worker_failed                    2 field  engine death (did not finish)                  origin/chore/test-report-local
local:0483     anvil local         3.6    recorded       worker_failed                    3 field  engine death (did not finish)                  origin/chore/test-report-local
local:0546     anvil local         final  recorded       worker_failed                    2 field  engine death (did not finish)                  origin/run/local
local:0552     anvil local         final  recorded       worker_failed                    3 field  engine death (did not finish)                  origin/run/local

--- CROSSTAB RULE A — exit_code FIELD x event_subclass (n=7) ---
event_subclass                     exit=2     exit=3  exit=null    TOT
worker_failed                           2          2          2      6
worker_killed                           0          0          1      1
TOTAL                                   2          2          3      7

--- CROSSTAB RULE A tier=recorded — exit_code FIELD x event_subclass (n=7) ---
event_subclass                     exit=2     exit=3  exit=null    TOT
worker_failed                           2          2          2      6
worker_killed                           0          0          1      1
TOTAL                                   2          2          3      7

--- CROSSTAB RULE A tier=derived — exit_code FIELD x event_subclass (n=0) ---
(empty)

--- CROSSTAB RULE A tier=reconstructed — exit_code FIELD x event_subclass (n=0) ---
(empty)

=== S2. FULL FAILURE POPULATION (Rule A UNION Rule B)  (n=22) ===
event_id       repo  lane          round  tier           subclass                      exit src    kind                                           source_ref
local-0040     mobo  local         None   recorded       other                         None absent setup/branch collision (spawn-worker exit 2)   run/local:docs/runs/20260820T085531Z/run.md:
local-0041     mobo  local         None   recorded       other                            2 text   setup/branch collision (spawn-worker exit 2)   run/local:docs/runs/20260820T085531Z/run.md:
local-0043     mobo  local         None   recorded       worker_result                 None absent unspecified worker failure                     run/local:docs/runs/20260820T085531Z/run.md:
web-0163       mobo  web           None   reconstructed  operator_action                  1 text   session/usage limit                            origin/chore/test-report-web:docs/runs/opera
local:0244     anvil local         3.2    recorded       worker_failed                 None absent unspecified worker failure                     origin/chore/test-report-local
local:0323     anvil local         3.2    recorded       worker_failed                 None absent unspecified worker failure                     origin/chore/test-report-local
local:0355     anvil local         3.2    recorded       spawn_worker_note             None absent setup/branch collision (spawn-worker exit 2)   origin/chore/test-report-local
local:0356     anvil local         3.2    recorded       spawn_worker_note                2 text   setup/branch collision (spawn-worker exit 2)   origin/chore/test-report-local
local:0370     anvil local         3.3    recorded       worker_killed                 None absent harness/timeout kill                           origin/chore/test-report-local
local:0447     anvil local         3.6    recorded       evidence_unrecoverable           2 text   engine death (did not finish)                  origin/run/local
local:0448     anvil local         3.6    recorded       evidence_unrecoverable           3 text   engine death (did not finish)                  origin/run/local
local:0478     anvil local         3.6    recorded       worker_failed                    2 field  engine death (did not finish)                  origin/chore/test-report-local
local:0483     anvil local         3.6    recorded       worker_failed                    3 field  engine death (did not finish)                  origin/chore/test-report-local
local:0546     anvil local         final  recorded       worker_failed                    2 field  engine death (did not finish)                  origin/run/local
local:0552     anvil local         final  recorded       worker_failed                    3 field  engine death (did not finish)                  origin/run/local
local:0577     anvil local         final  recorded       spawn_worker_note             None absent setup/branch collision (spawn-worker exit 2)   origin/run/local
local:0578     anvil local         final  recorded       spawn_worker_note                2 text   setup/branch collision (spawn-worker exit 2)   origin/run/local
web:0794       anvil web           3.2    reconstructed  run_event                     None absent harness/timeout kill                           origin/chore/test-report-web
web:0851       anvil web           3.6    reconstructed  run_event                        2 text   setup/branch collision (spawn-worker exit 2)   origin/chore/test-report-web
web:0856       anvil web           3.6    reconstructed  run_event                     None absent session/usage limit                            origin/chore/test-report-web
web:0908       anvil web           final  derived        worker_log_body_minimal       None absent session/usage limit                            origin/run/web
web:0909       anvil web           final  derived        dispatch_without_outcome      None absent session/usage limit                            origin/run/web

=== S2b. Rule B exclusions (event_id -> reason; 'FIRED' = the sweep had caught it) ===
  FIRED  local:0380     finding F20 text — describes a worker death, is a finding row
  unused local:0491     sweep-branches line ('0 refused'), matched on an unrelated word
  FIRED  local:0500     finding F29 text — describes a mis-reported failure, is a finding row
  FIRED  local:0580     spawn_worker_note: 'engine exited 0 but committed nothing' — exit 0
  unused local:0621     ledger_commit subject line quoting F21/F22 (pkill), not a worker result
  FIRED  web:0637       platform setup-script failure (exit 8) — not a worker dispatch
  unused web:0718       setup readiness check reporting EXIT=0 GREEN — a pass, not a failure
  FIRED  web:0824       finding F28 text — describes the 10-min kill rule, is a finding row
  FIRED  web:0873       finding F37 text — describes the usage-limit exit-1 rule, is a finding row
  unused web:1031       ledger_commit subject line quoting F37, not a worker result
Rule B sweep hits: 28; exclusions that fired: 6; Rule B kept: 22

Which Rule B pattern matched which kept row:
  local-0040     mobo  spawn_branch_collision
  local-0041     mobo  worker_failed_phrase,spawn_setup_failed
  local-0043     mobo  worker_failed_phrase
  web-0163       mobo  worker_failed_phrase,session_usage_limit
  local:0244     anvil worker_failed_phrase
  local:0323     anvil worker_failed_phrase
  local:0355     anvil spawn_branch_collision
  local:0356     anvil worker_failed_phrase,spawn_setup_failed
  local:0370     anvil terminated
  local:0447     anvil worker_failed_phrase,failed_with_exit,engine_death
  local:0448     anvil worker_failed_phrase,failed_with_exit,engine_death
  local:0478     anvil worker_failed_phrase,failed_with_exit,engine_death
  local:0483     anvil worker_failed_phrase,failed_with_exit,engine_death
  local:0546     anvil worker_failed_phrase,failed_with_exit,engine_death
  local:0552     anvil worker_failed_phrase,failed_with_exit,engine_death
  local:0577     anvil spawn_branch_collision
  local:0578     anvil worker_failed_phrase,spawn_setup_failed
  web:0794       anvil worker_killed
  web:0851       anvil worker_failed_phrase,spawn_setup_failed,spawn_branch_collision
  web:0856       anvil session_usage_limit
  web:0908       anvil session_usage_limit
  web:0909       anvil session_usage_limit

--- CROSSTAB FULL POPULATION, both repos pooled — exit_effective x event_subclass (n=22) ---
event_subclass                     exit=1     exit=2     exit=3  exit=null    TOT
dispatch_without_outcome                0          0          0          1      1
evidence_unrecoverable                  0          1          1          0      2
operator_action                         1          0          0          0      1
other                                   0          1          0          1      2
run_event                               0          1          0          2      3
spawn_worker_note                       0          2          0          2      4
worker_failed                           0          2          2          2      6
worker_killed                           0          0          0          1      1
worker_log_body_minimal                 0          0          0          1      1
worker_result                           0          0          0          1      1
TOTAL                                   1          7          3         11     22

--- CROSSTAB FULL POPULATION tier=recorded — exit_effective x event_subclass (n=16) ---
event_subclass                     exit=2     exit=3  exit=null    TOT
evidence_unrecoverable                  1          1          0      2
other                                   1          0          1      2
spawn_worker_note                       2          0          2      4
worker_failed                           2          2          2      6
worker_killed                           0          0          1      1
worker_result                           0          0          1      1
TOTAL                                   6          3          7     16

--- CROSSTAB FULL POPULATION tier=derived — exit_effective x event_subclass (n=2) ---
event_subclass                  exit=null    TOT
dispatch_without_outcome                1      1
worker_log_body_minimal                 1      1
TOTAL                                   2      2

--- CROSSTAB FULL POPULATION tier=reconstructed — exit_effective x event_subclass (n=4) ---
event_subclass                     exit=1     exit=2  exit=null    TOT
operator_action                         1          0          0      1
run_event                               0          1          2      3
TOTAL                                   1          1          2      4

--- CROSSTAB repo=mobo — exit_effective x event_subclass (n=4) ---
event_subclass                     exit=1     exit=2  exit=null    TOT
operator_action                         1          0          0      1
other                                   0          1          1      2
worker_result                           0          0          1      1
TOTAL                                   1          1          2      4

--- CROSSTAB repo=mobo tier=recorded — exit_effective x event_subclass (n=3) ---
event_subclass                     exit=2  exit=null    TOT
other                                   1          1      2
worker_result                           0          1      1
TOTAL                                   1          2      3

--- CROSSTAB repo=mobo tier=derived — exit_effective x event_subclass (n=0) ---
(empty)

--- CROSSTAB repo=mobo tier=reconstructed — exit_effective x event_subclass (n=1) ---
event_subclass                     exit=1    TOT
operator_action                         1      1
TOTAL                                   1      1

--- CROSSTAB repo=anvil — exit_effective x event_subclass (n=18) ---
event_subclass                     exit=2     exit=3  exit=null    TOT
dispatch_without_outcome                0          0          1      1
evidence_unrecoverable                  1          1          0      2
run_event                               1          0          2      3
spawn_worker_note                       2          0          2      4
worker_failed                           2          2          2      6
worker_killed                           0          0          1      1
worker_log_body_minimal                 0          0          1      1
TOTAL                                   6          3          9     18

--- CROSSTAB repo=anvil tier=recorded — exit_effective x event_subclass (n=13) ---
event_subclass                     exit=2     exit=3  exit=null    TOT
evidence_unrecoverable                  1          1          0      2
spawn_worker_note                       2          0          2      4
worker_failed                           2          2          2      6
worker_killed                           0          0          1      1
TOTAL                                   5          3          5     13

--- CROSSTAB repo=anvil tier=derived — exit_effective x event_subclass (n=2) ---
event_subclass                  exit=null    TOT
dispatch_without_outcome                1      1
worker_log_body_minimal                 1      1
TOTAL                                   2      2

--- CROSSTAB repo=anvil tier=reconstructed — exit_effective x event_subclass (n=3) ---
event_subclass                     exit=2  exit=null    TOT
run_event                               1          2      3
TOTAL                                   1          2      3

--- CROSSTAB (kind x exit_effective) FULL POPULATION, pooled (n=22) ---
failure kind                                       exit=1     exit=2     exit=3  exit=null    TOT
engine death (did not finish)                           0          3          3          0      6
harness/timeout kill                                    0          0          0          2      2
session/usage limit                                     1          0          0          3      4
setup/branch collision (spawn-worker exit 2)            0          4          0          3      7
unspecified worker failure                              0          0          0          3      3

--- CROSSTAB (kind x exit_effective) tier=recorded (n=16) ---
failure kind                                       exit=2     exit=3  exit=null    TOT
engine death (did not finish)                           3          3          0      6
harness/timeout kill                                    0          0          1      1
setup/branch collision (spawn-worker exit 2)            3          0          3      6
unspecified worker failure                              0          0          3      3

--- CROSSTAB (kind x exit_effective) tier=derived (n=2) ---
failure kind                                    exit=null    TOT
session/usage limit                                     2      2

--- CROSSTAB (kind x exit_effective) tier=reconstructed (n=4) ---
failure kind                                       exit=1     exit=2  exit=null    TOT
harness/timeout kill                                    0          0          1      1
session/usage limit                                     1          0          1      2
setup/branch collision (spawn-worker exit 2)            0          1          0      1

--- CROSSTAB (kind x exit_effective) repo=mobo (n=4) ---
failure kind                                       exit=1     exit=2  exit=null    TOT
session/usage limit                                     1          0          0      1
setup/branch collision (spawn-worker exit 2)            0          1          1      2
unspecified worker failure                              0          0          1      1

--- CROSSTAB (kind x exit_effective) repo=anvil (n=18) ---
failure kind                                       exit=2     exit=3  exit=null    TOT
engine death (did not finish)                           3          3          0      6
harness/timeout kill                                    0          0          2      2
session/usage limit                                     0          0          3      3
setup/branch collision (spawn-worker exit 2)            3          0          2      5
unspecified worker failure                              0          0          2      2

=== S5. FULL POPULATION per (repo, lane, tier) ===
repo   lane           tier            failures  lane total rows
anvil  local          recorded              13              633
anvil  web            derived                2              401
anvil  web            reconstructed          3              401
mobo   local          recorded               3              287
mobo   web            reconstructed          1              177
Failure rows per lane of the four-lane frame (0 = the lane contributes nothing):
  mobo/local: 3
  mobo/web: 1
  anvil/local: 13
  anvil/web: 5
  mobo/ledger-local (mobo-only companion lane, outside the four-lane frame): 0
  mobo/ledger-web (mobo-only companion lane, outside the four-lane frame): 0
  mobo/runner (mobo-only companion lane, outside the four-lane frame): 0

=== S6. HEADLINE FRACTIONS (H028 reads these) ===
RULE A (field-only) pooled: n=7  exit==1: 0 (0.0%)  exit unknown: 3 (42.9%)  distinct exit values(non-null): [2, 3]  distribution={2: 2, 3: 2, 'null': 3}
    distinct event_subclass: 2 ['worker_failed', 'worker_killed']
    distinct failure kinds:  3 ['engine death (did not finish)', 'harness/timeout kill', 'unspecified worker failure']
    among the 4 with a KNOWN exit code: exit==1 = 0 (0.0%)
FULL POPULATION pooled: n=22  exit==1: 1 (4.5%)  exit unknown: 11 (50.0%)  distinct exit values(non-null): [1, 2, 3]  distribution={1: 1, 2: 7, 3: 3, 'null': 11}
    distinct event_subclass: 10 ['dispatch_without_outcome', 'evidence_unrecoverable', 'operator_action', 'other', 'run_event', 'spawn_worker_note', 'worker_failed', 'worker_killed', 'worker_log_body_minimal', 'worker_result']
    distinct failure kinds:  5 ['engine death (did not finish)', 'harness/timeout kill', 'session/usage limit', 'setup/branch collision (spawn-worker exit 2)', 'unspecified worker failure']
    among the 11 with a KNOWN exit code: exit==1 = 1 (9.1%)
FULL POPULATION tier=recorded: n=16  exit==1: 0 (0.0%)  exit unknown: 7 (43.8%)  distinct exit values(non-null): [2, 3]  distribution={2: 6, 3: 3, 'null': 7}
    distinct event_subclass: 6 ['evidence_unrecoverable', 'other', 'spawn_worker_note', 'worker_failed', 'worker_killed', 'worker_result']
    distinct failure kinds:  4 ['engine death (did not finish)', 'harness/timeout kill', 'setup/branch collision (spawn-worker exit 2)', 'unspecified worker failure']
    among the 9 with a KNOWN exit code: exit==1 = 0 (0.0%)
FULL POPULATION tier=derived: n=2  exit==1: 0 (0.0%)  exit unknown: 2 (100.0%)  distinct exit values(non-null): []  distribution={'null': 2}
    distinct event_subclass: 2 ['dispatch_without_outcome', 'worker_log_body_minimal']
    distinct failure kinds:  1 ['session/usage limit']
FULL POPULATION tier=reconstructed: n=4  exit==1: 1 (25.0%)  exit unknown: 2 (50.0%)  distinct exit values(non-null): [1, 2]  distribution={1: 1, 2: 1, 'null': 2}
    distinct event_subclass: 2 ['operator_action', 'run_event']
    distinct failure kinds:  3 ['harness/timeout kill', 'session/usage limit', 'setup/branch collision (spawn-worker exit 2)']
    among the 2 with a KNOWN exit code: exit==1 = 1 (50.0%)
FULL POPULATION repo=mobo: n=4  exit==1: 1 (25.0%)  exit unknown: 2 (50.0%)  distinct exit values(non-null): [1, 2]  distribution={1: 1, 2: 1, 'null': 2}
    distinct event_subclass: 3 ['operator_action', 'other', 'worker_result']
    distinct failure kinds:  3 ['session/usage limit', 'setup/branch collision (spawn-worker exit 2)', 'unspecified worker failure']
    among the 2 with a KNOWN exit code: exit==1 = 1 (50.0%)
FULL POPULATION repo=mobo tier=recorded: n=3  exit==1: 0 (0.0%)  exit unknown: 2 (66.7%)  distinct exit values(non-null): [2]  distribution={2: 1, 'null': 2}
    distinct event_subclass: 2 ['other', 'worker_result']
    distinct failure kinds:  2 ['setup/branch collision (spawn-worker exit 2)', 'unspecified worker failure']
    among the 1 with a KNOWN exit code: exit==1 = 0 (0.0%)
FULL POPULATION repo=mobo tier=derived: n=0
FULL POPULATION repo=mobo tier=reconstructed: n=1  exit==1: 1 (100.0%)  exit unknown: 0 (0.0%)  distinct exit values(non-null): [1]  distribution={1: 1}
    distinct event_subclass: 1 ['operator_action']
    distinct failure kinds:  1 ['session/usage limit']
    among the 1 with a KNOWN exit code: exit==1 = 1 (100.0%)
FULL POPULATION repo=anvil: n=18  exit==1: 0 (0.0%)  exit unknown: 9 (50.0%)  distinct exit values(non-null): [2, 3]  distribution={2: 6, 3: 3, 'null': 9}
    distinct event_subclass: 7 ['dispatch_without_outcome', 'evidence_unrecoverable', 'run_event', 'spawn_worker_note', 'worker_failed', 'worker_killed', 'worker_log_body_minimal']
    distinct failure kinds:  5 ['engine death (did not finish)', 'harness/timeout kill', 'session/usage limit', 'setup/branch collision (spawn-worker exit 2)', 'unspecified worker failure']
    among the 9 with a KNOWN exit code: exit==1 = 0 (0.0%)
FULL POPULATION repo=anvil tier=recorded: n=13  exit==1: 0 (0.0%)  exit unknown: 5 (38.5%)  distinct exit values(non-null): [2, 3]  distribution={2: 5, 3: 3, 'null': 5}
    distinct event_subclass: 4 ['evidence_unrecoverable', 'spawn_worker_note', 'worker_failed', 'worker_killed']
    distinct failure kinds:  4 ['engine death (did not finish)', 'harness/timeout kill', 'setup/branch collision (spawn-worker exit 2)', 'unspecified worker failure']
    among the 8 with a KNOWN exit code: exit==1 = 0 (0.0%)
FULL POPULATION repo=anvil tier=derived: n=2  exit==1: 0 (0.0%)  exit unknown: 2 (100.0%)  distinct exit values(non-null): []  distribution={'null': 2}
    distinct event_subclass: 2 ['dispatch_without_outcome', 'worker_log_body_minimal']
    distinct failure kinds:  1 ['session/usage limit']
FULL POPULATION repo=anvil tier=reconstructed: n=3  exit==1: 0 (0.0%)  exit unknown: 2 (66.7%)  distinct exit values(non-null): [2]  distribution={2: 1, 'null': 2}
    distinct event_subclass: 1 ['run_event']
    distinct failure kinds:  3 ['harness/timeout kill', 'session/usage limit', 'setup/branch collision (spawn-worker exit 2)']
    among the 1 with a KNOWN exit code: exit==1 = 0 (0.0%)

=== S7. DUPLICATE OBSERVATIONS OF ONE LINE inside the failure population ===
anvil round 'final' IS round 3.6 (harness key_for canonicalisation); the same
driver line is extracted once off origin/chore/test-report-local and once off
origin/run/local. Grouping the population on (repo, lane, CANONICAL round,
worker_role, exit_effective, normalised text):
groups with >1 member: 4
  exit=None rows=['local:0244', 'local:0323'] rounds=['3.2', '3.2'] refs=['origin/chore/test-report-local', 'origin/chore/test-report-local']
      text: steward worker failed — see .claude/orchestration-logs/steward-od-1.log
  exit=   2 rows=['local:0447', 'local:0478', 'local:0546'] rounds=['3.6', '3.6', 'final'] refs=['origin/run/local', 'origin/chore/test-report-local', 'origin/run/local']
      text: the steward worker (steward-od-1) failed with exit code 2 — its engine did not finish — see .claude/orchestrat
  exit=   3 rows=['local:0448', 'local:0483', 'local:0552'] rounds=['3.6', '3.6', 'final'] refs=['origin/run/local', 'origin/chore/test-report-local', 'origin/run/local']
      text: the steward worker (steward-od-1) failed with exit code 3 — its engine did not finish — see .claude/orchestrat
  exit=None rows=['web:0908', 'web:0909'] rounds=['final', 'final'] refs=['origin/run/web', 'origin/run/web']
      text: you've hit your session limit · resets 3:20pm (utc)

--- CROSSTAB DEDUPED population — exit_effective x event_subclass (n=16) ---
event_subclass                     exit=1     exit=2     exit=3  exit=null    TOT
evidence_unrecoverable                  0          1          1          0      2
operator_action                         1          0          0          0      1
other                                   0          1          0          1      2
run_event                               0          1          0          2      3
spawn_worker_note                       0          2          0          2      4
worker_failed                           0          0          0          1      1
worker_killed                           0          0          0          1      1
worker_log_body_minimal                 0          0          0          1      1
worker_result                           0          0          0          1      1
TOTAL                                   1          5          1          9     16
DEDUPED population pooled: n=16  exit==1: 1 (6.2%)  exit unknown: 9 (56.2%)  distinct exit values(non-null): [1, 2, 3]  distribution={1: 1, 2: 5, 3: 1, 'null': 9}
    distinct event_subclass: 9 ['evidence_unrecoverable', 'operator_action', 'other', 'run_event', 'spawn_worker_note', 'worker_failed', 'worker_killed', 'worker_log_body_minimal', 'worker_result']
    distinct failure kinds:  5 ['engine death (did not finish)', 'harness/timeout kill', 'session/usage limit', 'setup/branch collision (spawn-worker exit 2)', 'unspecified worker failure']
    among the 7 with a KNOWN exit code: exit==1 = 1 (14.3%)

=== S7b. INCIDENT-LEVEL GROUPING (hand-assigned; grouping stated per incident) ===
A worker-failure INCIDENT = one dispatch that ended badly. The corpus records
each incident on several lines (spawn-worker stderr, the driver's own report,
the run.md copy, the ledger row, the worker log). Grouping below is by
(repo, lane, canonical round, dispatch line number / timestamp) read off the
adjacency printed in S7c. Every member id is listed so the grouping is checkable.

inc  repo  lane   rnd  exits seen on member rows    tiers                              members
I1   mobo  local  -    None(a),2(t),None(a)         recorded                           local-0040 local-0041 local-0043
       anchor: steward-od-6 @09:18:32Z
       chain:  spawn-worker: branch 'worker/steward-od-6' already exists -> setup failed (exit 2) -> driver: 'worker failed' (NO exit code printed)
       in failure population: ['local-0040', 'local-0041', 'local-0043']
       NOT in population:     []
I2   mobo  web    -    1(t)                         reconstructed                      web-0163
       anchor: STEWARD, ledger row 8
       chain:  ledger prose: exit=1 commits=0, cause 'You've hit your session limit'
       in failure population: ['web-0163']
       NOT in population:     []
I3   anvil local  3.2  None(a),2(t),None(a),None(a) recorded                           local:0355 local:0356 local:0244 local:0323
       anchor: steward-od-1 @09:15:24Z dispatch
       chain:  branch already exists -> setup failed (exit 2) -> driver: 'steward worker failed' (NO exit code printed on this round)
       in failure population: ['local:0355', 'local:0356', 'local:0244', 'local:0323']
       NOT in population:     []
I4   anvil local  3.3  None(a)                      recorded                           local:0370
       anchor: spawn-worker timeout wrapper
       chain:  shell 'Terminated' from the SESSION_TIMEOUT wrapper; no exit code recorded
       in failure population: ['local:0370']
       NOT in population:     []
I5   anvil local  3.6  None(a),2(t),2(f),2(f),2(t)  recorded                           local:0577 local:0578 local:0478 local:0546 local:0447
       anchor: steward-od-1 @13:28:21Z dispatch (iteration 7)
       chain:  branch already exists -> setup failed (exit 2) -> driver: 'failed with exit code 2 - its engine did not finish' (cause string contradicts the spawn-worker line)
       in failure population: ['local:0577', 'local:0578', 'local:0478', 'local:0546', 'local:0447']
       NOT in population:     []
I6   anvil local  3.6  0(f),0(t),3(f),3(f),3(t)     recorded                           local:0579 local:0580 local:0483 local:0552 local:0448
       anchor: steward-od-1 @13:28:25Z dispatch (iteration 8)
       chain:  WORKER_RESULT exit=0 commits=0 -> spawn-worker: 'the engine exited 0 but committed nothing' -> driver: 'failed with exit code 3 - its engine did not finish' (the engine DID finish, at exit 0)
       in failure population: ['local:0483', 'local:0552', 'local:0448']
       NOT in population:     ['local:0579', 'local:0580']
I7   anvil web    3.2  None(a)                      reconstructed                      web:0794
       anchor: STEWARD dispatch @08:36:09Z
       chain:  dispatch call killed by the web harness at its 10-minute ceiling; result line lost, no exit code
       in failure population: ['web:0794']
       NOT in population:     []
I8   anvil web    3.6  2(t)                         reconstructed                      web:0851
       anchor: STEWARD dispatch @13:17:41Z
       chain:  ledger prose: 'Refused, exit 2, correctly: branch already exists ... setup failed (exit 2)'
       in failure population: ['web:0851']
       NOT in population:     []
I9   anvil web    3.6  None(a),None(a),None(a)      derived,reconstructed              web:0856 web:0908 web:0909
       anchor: ORACLE dispatch @13:49:15Z (oracle-20260820134915)
       chain:  ledger: 'Failed on the account's usage limit'; worker log body is the single line 'You've hit your session limit'; F37 states the driver sees only 'engine exited 1'
       in failure population: ['web:0856', 'web:0908', 'web:0909']
       NOT in population:     []

incidents: 9; member rows listed: 24; of those inside the failure population: 22 (population size 22)
population rows NOT assigned to an incident: []

--- incident-level exit-code / kind table (one row per physical failure) ---
inc  repo  lane   driver exit  kind
I1   mobo  local         None  setup/branch collision
I2   mobo  web              1  session/usage limit
I3   anvil local         None  setup/branch collision
I4   anvil local         None  harness/timeout kill
I5   anvil local            2  setup/branch collision
I6   anvil local            3  engine exit 0, no commits (no-op)
I7   anvil web           None  harness/timeout kill
I8   anvil web              2  setup/branch collision
I9   anvil web           None  session/usage limit
incident-level exit distribution: {1: 1, 2: 2, 3: 1, 'null': 5}
incident-level kind distribution:  {'engine exit 0, no commits (no-op)': 1, 'harness/timeout kill': 2, 'session/usage limit': 2, 'setup/branch collision': 4}
incidents with a driver-printed exit code: 4/9; of those, exit==1: 1 (25.0%)
kinds appearing under each incident-level exit code:
  exit=1: 1 kind(s) ['session/usage limit']
  exit=2: 1 kind(s) ['setup/branch collision']
  exit=3: 1 kind(s) ['engine exit 0, no commits (no-op)']
  exit=null: 3 kind(s) ['harness/timeout kill', 'session/usage limit', 'setup/branch collision']

=== S7c. ADJACENCY EVIDENCE for the S7b grouping (source_path + source_line) ===
-- I1 (mobo/local round -) --
   local-0040     None                                                 line= None ts=2026-08-20T09:18:32Z   other                    || spawn-worker notice: spawn-worker: branch 'worker/steward-od-6' already exi
   local-0041     None                                                 line= None ts=2026-08-20T09:18:32Z   other                    || spawn-worker notice: spawn-worker[steward-od-6]: setup failed (exit 2) — cl
   local-0043     None                                                 line= None ts=2026-08-20T09:18:32Z   worker_result            || worker failed; see the spawn-worker lines above it | files_touched is empty
-- I2 (mobo/web round -) --
   web-0163       None                                                 line= None ts=2026-08-20T13:44:15Z   operator_action          || hand-typed ledger table row: 8 | STEWARD | **First worker failure of the ru
-- I3 (anvil/local round 3.2) --
   local:0355     test-kit/reports/round3.2-evidence/run.md            line=   85 ts=None                   spawn_worker_note        spawn-worker: branch 'worker/steward-od-1' already exists — pick a fresh --id 
   local:0356     test-kit/reports/round3.2-evidence/run.md            line=   86 ts=None                   spawn_worker_note        spawn-worker[steward-od-1]: setup failed (exit 2) — cleaning up
   local:0244     test-kit/reports/round3.2-evidence/run.md            line=   88 ts=2026-08-20T09:15:25Z   worker_failed            - 09:15:25Z steward worker failed — see .claude/orchestration-logs/steward-od-
   local:0323     test-kit/reports/local-driver-round3.2.log           line=  109 ts=None                   worker_failed            deliver-loop: steward worker failed — see .claude/orchestration-logs/steward-o
-- I4 (anvil/local round 3.3) --
   local:0370     test-kit/reports/local-driver-round3.3.log           line=   44 ts=None                   worker_killed            Terminated                 timeout "$SESSION_TIMEOUT" "$SPAWN" --id "$id" --ro
-- I5 (anvil/local round 3.6) --
   local:0577     docs/runs/20260820T130332Z/run.md                    line=   38 ts=None                   spawn_worker_note        spawn-worker: branch 'worker/steward-od-1' already exists — pick a fresh --id 
   local:0578     docs/runs/20260820T130332Z/run.md                    line=   39 ts=None                   spawn_worker_note        spawn-worker[steward-od-1]: setup failed (exit 2) — cleaning up
   local:0478     test-kit/reports/local-driver-round3.6.log           line=   84 ts=None                   worker_failed            deliver-loop: the steward worker (steward-od-1) failed with exit code 2 — its 
   local:0546     docs/runs/20260820T130332Z/run.md                    line=   41 ts=2026-08-20T13:28:22Z   worker_failed            - 13:28:22Z the steward worker (steward-od-1) failed with exit code 2 — its en
   local:0447     .claude/orchestration-logs/steward-od-1.log          line= None ts=None                   evidence_unrecoverable   the steward worker (steward-od-1) failed with exit code 2 — its engine did not
-- I6 (anvil/local round 3.6) --
   local:0579     docs/runs/20260820T130332Z/run.md                    line=   46 ts=None                   worker_result            WORKER_RESULT id=steward-od-1 branch=worker/steward-od-1 worktree=/home/loke/c
   local:0580     docs/runs/20260820T130332Z/run.md                    line=   47 ts=None                   spawn_worker_note        spawn-worker[steward-od-1]: the engine exited 0 but committed nothing.
   local:0483     test-kit/reports/local-driver-round3.6.log           line=   89 ts=None                   worker_failed            deliver-loop: the steward worker (steward-od-1) failed with exit code 3 — its 
   local:0552     docs/runs/20260820T130332Z/run.md                    line=   57 ts=2026-08-20T13:29:53Z   worker_failed            - 13:29:53Z the steward worker (steward-od-1) failed with exit code 3 — its en
   local:0448     .claude/orchestration-logs/steward-od-1.log          line= None ts=None                   evidence_unrecoverable   the steward worker (steward-od-1) failed with exit code 3 — its engine did not
-- I7 (anvil/web round 3.2) --
   web:0794       test-kit/reports/web.md                              line= 2268 ts=2026-08-20T08:36:09Z   run_event                | 2026-08-20T08:36:09Z | dispatch | Steward worker. **The dispatch call was ki
-- I8 (anvil/web round 3.6) --
   web:0851       test-kit/reports/web.md                              line= 3146 ts=2026-08-20T13:17:41Z   run_event                | 2026-08-20T13:17:41Z | STEWARD dispatch | **Refused, exit 2, correctly:** `s
-- I9 (anvil/web round 3.6) --
   web:0856       test-kit/reports/web.md                              line= 3212 ts=2026-08-20T13:49:15Z   run_event                | 2026-08-20T13:49:15Z | ORACLE dispatch | **Failed on the account's usage lim
   web:0908       docs/runs/20260820T130509Z/workers/oracle-2026082013 line=    3 ts=2026-08-20T13:49:16Z   worker_log_body_minimal  You've hit your session limit · resets 3:20pm (UTC)
   web:0909       docs/runs/20260820T130509Z/workers/oracle-2026082013 line=    3 ts=2026-08-20T13:49:16Z   dispatch_without_outcome You've hit your session limit · resets 3:20pm (UTC)

=== S8. THIRD CANDIDATE — event_class == 'check_failed', reported SEPARATELY ===
repo   lane           tier           subclass            n
anvil  local          recorded       pr_red             12
mobo   ledger-local   reconstructed  check_failed        5
mobo   local          recorded       check_failed        5
mobo   web            reconstructed  check_failed       22
check_failed rows with a non-null exit_code FIELD: 0/44
check_failed exit_effective distribution (field-or-text): {None: 44}
check_failed rows intersecting the failure population: 0

=== S9. RUN-LEVEL exits (NOT workers; listed so they are not mistaken for them) ===
  local-0046     mobo  local         recorded       other              exit=0 (text)  || run stop, exit code 0. | files_touched is empty and file_class is null: this event is a log 
  local-0104     mobo  local         recorded       other              exit=0 (text)  || run stop, exit code 0. | files_touched is empty and file_class is null: this event is a log 
  local-0285     mobo  local         recorded       other              exit=3 (text)  || run stop, exit code 3: the same checks failed three times on docs/r26-fifteen-percent (plan 
  ledger-local-0069 mobo  ledger-local  reconstructed  operator_action    exit=3 (text)  || hand-typed ledger table row: RUN STOPPED | v0.4.42 run 20260820T112543Z: 26 iterations, exit
  local:0380     anvil local         reconstructed  finding_recorded   exit=0 (text)  F20 — the run stopped at **exit code 0** with no reason given, after its only worker died; the 
  local:0557     anvil local         recorded       run_stopped        exit=5 (field)  Stopped 2026-08-20T13:29:53Z with exit code 5: 2 dispatches in a row produced no pull request —
```

## 4. Provenance (`harness.dump_provenance()`)

```
provenance: in=1650 out=1650 dropped=0 (harness.load() — no filter, full corpus)
provenance: in=1650 out=19 dropped=1631 (exit_code field non-null (any value, any class))
provenance: in=1650 out=46 dropped=1604 (event_class == 'worker_result')
provenance: in=46 out=7 dropped=39 (RULE A: worker_result AND (subclass in {worker_failed,worker_killed} OR exit_code not in {None,0}))
provenance: in=1650 out=28 dropped=1622 (RULE B raw sweep: >=1 of 9 worker-failure text patterns in raw||notes, any event_class)
provenance: in=28 out=22 dropped=6 (RULE B exclusions: 6 of 10 listed exclusion ids actually matched the sweep and were removed (finding/ledger-commit prose ABOUT failures, exit-0 lines, non-worker setup failures); each id+reason printed in S2b)
provenance: in=1650 out=22 dropped=1628 (FAILURE POPULATION = Rule A UNION Rule B(after exclusions))
provenance: in=7 out=7 dropped=0 (RULE A split: evidence_tier == 'recorded')
provenance: in=7 out=0 dropped=7 (RULE A split: evidence_tier == 'derived')
provenance: in=7 out=0 dropped=7 (RULE A split: evidence_tier == 'reconstructed')
provenance: in=22 out=16 dropped=6 (FULL POP split: evidence_tier == 'recorded')
provenance: in=22 out=2 dropped=20 (FULL POP split: evidence_tier == 'derived')
provenance: in=22 out=4 dropped=18 (FULL POP split: evidence_tier == 'reconstructed')
provenance: in=22 out=4 dropped=18 (FULL POP split: repo == 'mobo')
provenance: in=4 out=3 dropped=1 (repo=mobo split: evidence_tier == 'recorded')
provenance: in=4 out=0 dropped=4 (repo=mobo split: evidence_tier == 'derived')
provenance: in=4 out=1 dropped=3 (repo=mobo split: evidence_tier == 'reconstructed')
provenance: in=22 out=18 dropped=4 (FULL POP split: repo == 'anvil')
provenance: in=18 out=13 dropped=5 (repo=anvil split: evidence_tier == 'recorded')
provenance: in=18 out=2 dropped=16 (repo=anvil split: evidence_tier == 'derived')
provenance: in=18 out=3 dropped=15 (repo=anvil split: evidence_tier == 'reconstructed')
provenance: in=22 out=16 dropped=6 (DEDUP variant: collapse same-text/same-exit rows that are one physical driver line seen from two source branches)
provenance: in=1650 out=44 dropped=1606 (CANDIDATE C: event_class == 'check_failed' (kept OUT of the failure population — these are PR/CI check outcomes, not worker-process exits))
provenance: in=1650 out=6 dropped=1644 (run-level stop lines carrying an exit code (context only, excluded from the worker-failure population))
```

## 5. Data-limit notes — what dropped out, and surviving n per group

### 5a. The plan's stated limit ("partial")

The plan's Q23 line: *"failure subclasses on the web lanes come from prose with
no machine driver log, so the '≥3 distinct kinds' count on those rows depends on
how the ledger author phrased each failure. Report the crosstab split by
`evidence_tier` so the recorded rows can be read alone."*

How it bit: **every** web-lane row in the population is prose. Surviving n by
tier — recorded **16**, derived **2**, reconstructed **4** (population 22). The
recorded block is entirely `repo=anvil, lane=local` (13 rows) plus
`repo=mobo, lane=local` (3 rows); **there is not one recorded-tier row from
either web lane**, so the recorded-only crosstab is a *local-lane* crosstab.
Both derived rows and three of the four reconstructed rows are the same two web
lanes. The tier split is printed pooled, per tier, per repo, and per (repo,tier).

### 5b. Surviving n per lane

| repo | lane | tier | failure rows | lane total rows |
| --- | --- | --- | ---: | ---: |
| anvil | local | recorded | 13 | 633 |
| anvil | web | derived | 2 | 401 |
| anvil | web | reconstructed | 3 | 401 |
| mobo | local | recorded | 3 | 287 |
| mobo | web | reconstructed | 1 | 177 |

mobo's three companion lanes (`ledger-local` 78, `ledger-web` 67, `runner` 7)
contribute **0** failure rows: their ledger prose records run stops and findings,
never a per-worker failure line. All four lanes of the plan's frame are
represented, but at n=3 and n=1 on the mobo side.

### 5c. The failure population is tiny, and it is 9 incidents

22 rows is 1.3 % of the corpus; deduped it is 16; as physical incidents it is
**9** — 2 on mobo (1 local, 1 web) and 7 on anvil (4 local, 3 web). Every
percentage in section S6 therefore moves by ~4–11 points per row. The
incident-level table (S7b) is the only unit in which each failure is counted
once; it is hand-assigned and its evidence is printed line-by-line in S7c.

### 5d. Exit codes are missing on half the population

`exit_effective` is `null` on **11/22 rows (50.0 %)** and on **5/9 incidents**
(I1, I3, I4, I7, I9). Missingness is structural, not random:

* **mobo's driver never prints an exit code on a worker failure.** `local-0043`
  is literally `worker failed; see the spawn-worker lines above it`. The `2`
  attributed to mobo incident I1 comes from the *spawn-worker* line one record
  earlier (`setup failed (exit 2)`), not from the driver.
* **anvil's driver did not print one in rounds 3.2 and 3.3 either** — `steward
  worker failed` (I3) and the bare shell `Terminated` (I4). The
  `failed with exit code N` phrasing appears only from round 3.6 on.
* **The two usage-limit failures never surface an exit code in any record.**
  anvil's own finding **F37** states the code they *would* carry
  (`engine exited 1`), but no event row carries the value, so it is not counted.
  mobo's ledger row `web-0163` is the **only** record in the whole corpus that
  states `exit=1` for a worker (`exit=1 commits=0`, cause
  `You've hit your session limit`), and it is hand-typed reconstructed prose.

Because of this, S6 reports both the fraction over all rows and the fraction over
rows with a **known** exit code, for every split.

### 5e. Duplicate observations and the round alias

`round "final"` is `round 3.6` (harness `key_for` canonicalisation, anvil
coverage §1). The anvil local exit-2 and exit-3 lines each appear three times —
once off `origin/chore/test-report-local` (the round-3.6 driver log), once off
`origin/run/local` (the run.md copy), and once as an `evidence_unrecoverable`
pointer to the gitignored `.claude/orchestration-logs/steward-od-1.log`. Counting
rows without the dedup would triple-weight exactly those two failures — the only
two in the corpus with a driver-printed exit code on anvil. Both counts are given.

### 5f. The `exit_code` field's own scope limit

The 19 non-null `exit_code` values are all recorded-tier anvil-local rows; 14 of
them are `0` on successful `WORKER_RESULT` lines and 1 is the run-level `5`
livelock stop. **Only 4 of the 19 are worker failures** (2×`2`, 2×`3`), and those
4 are the 2 physical failures of 5e seen twice each. Any statement about the
`exit_code` *field* rests on 4 rows / 2 incidents.

### 5g. Cause strings contradict the exit codes on the two anvil-local incidents

Recorded verbatim, not interpreted (adjacency in S7c):

* **I5** — `run.md` line 38 `spawn-worker: branch 'worker/steward-od-1' already
  exists`, line 39 `setup failed (exit 2) — cleaning up`, line 41 the driver:
  `failed with exit code 2 — its engine did not finish`. The engine was never
  started.
* **I6** — `run.md` line 46 `WORKER_RESULT … exit=0 commits=0`, line 47
  `spawn-worker[steward-od-1]: the engine exited 0 but committed nothing`,
  line 57 the driver: `failed with exit code 3 — its engine did not finish`. The
  engine finished, at exit 0.

anvil's own finding **F29** records this: *"the driver reports a worker that
correctly found nothing to do as an engine failure, and the landed report asserts
a specific wrong cause."* Both rows `local:0579` and `local:0580` (the exit-0
cause lines of I6) are **outside** the mechanical failure population by
construction and are listed as such in S7b.

### 5h. Boundary cases considered and left out (stated so the rule is complete)

* mobo `local-0257 / 0264 / 0272 / 0279` — four `worker_result` rows, fix-session
  reports whose outcome is `no push happened`. They are operator fix sessions,
  not driver dispatches, and carry no exit code. Not in the population.
* mobo `local-0230 / 0251 / 0258 / 0265 / 0273 / 0280` — `fast-forward pull
  failed`; a git operation, not a worker.
* anvil `web:0637` — platform `Setup script failed with exit code 8`; a session
  setup script, not a worker dispatch.
* All `check_failed` rows — see 1b, Rule C.

### 5i. Preflight limits that do NOT bite this query

Id coverage (33.9 % of rows carry any id) is irrelevant: Q23 reads no
`ids_referenced`. Ledger-vs-machine tier drift (+194 s / +228 s / +5841 s) is
irrelevant: Q23 uses no wall-clock arithmetic — timestamps appear only as
adjacency evidence in S7c. The 493 anvil rows with `timestamp_utc == null` do not
reduce the population; 10 of the 22 population rows have a null timestamp and are
kept, since grouping is by `source_path`/`source_line`, not by time.
