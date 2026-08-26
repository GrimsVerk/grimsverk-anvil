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
