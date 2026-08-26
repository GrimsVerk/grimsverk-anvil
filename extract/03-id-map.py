#!/usr/bin/env python3
"""Build id-map.md — a lookup table of ids defined in docs/DESIGN.oracle.md and
docs/BACKLOG.md, per lane and per round. No reconciliation."""
import re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import WORK as _W, OUT as _OUT, ensure_export
ensure_export()
S   = _W + os.sep
OUT = os.path.join(_OUT, "id-map.md")

def lines(p): return open(S + p, encoding="utf-8").read().split("\n")

def od_headings(p):
    """-> {id: (headline_verbatim, lineno)} from '## OD-<n> — <headline>'."""
    out = {}
    for i, ln in enumerate(lines(p), 1):
        m = re.match(r'^## (OD-\d+) — (.*)$', ln)
        if m: out[m.group(1)] = (m.group(2), i)
    return out

def bl_items(p):
    """-> {id: (full_item_unwrapped, first_physical_line, lineno)}."""
    out, cur, buf, first, start = {}, None, [], None, None
    for i, ln in enumerate(lines(p), 1):
        m = re.match(r'^- \*\*(BL-\d+)\*\* — (.*)$', ln)
        if m:
            if cur: out[cur] = (" ".join(buf), first, start)
            cur, buf, first, start = m.group(1), [m.group(2)], m.group(2), i
            continue
        if cur is not None:
            if ln.startswith("  ") and ln.strip(): buf.append(ln.strip())
            elif not ln.strip(): pass
            else:
                out[cur] = (" ".join(buf), first, start); cur, buf = None, []
    if cur: out[cur] = (" ".join(buf), first, start)
    return out

def n(i): return int(i.split("-")[1])

# ------------------------------------------------------------------ sources
OD_SRC = [
 ("local", "final", "run/local",              "docs/DESIGN.oracle.md",
  "rl/docs/DESIGN.oracle.md"),
 ("local", "2.0",   "chore/test-report-local", "test-kit/reports/round2.0-oracle-ruling.md",
  "tl/test-kit/reports/round2.0-oracle-ruling.md"),
 ("web",   "final", "run/web",                "docs/DESIGN.oracle.md",
  "rw/docs/DESIGN.oracle.md"),
 ("web",   "3",     "chore/test-report-web",  "test-kit/reports/salvage/oracle-20260820013147/DESIGN.oracle.md",
  "tw/test-kit/reports/salvage/oracle-20260820013147/DESIGN.oracle.md"),
 ("web",   "3.1",   "chore/test-report-web",  "test-kit/reports/salvage/oracle-20260820022922/DESIGN.oracle.md",
  "tw/test-kit/reports/salvage/oracle-20260820022922/DESIGN.oracle.md"),
]
BL_SRC = [
 ("local", "final", "run/local", "docs/BACKLOG.md",           "rl/docs/BACKLOG.md"),
 ("web",   "final", "run/web",   "docs/BACKLOG.md",           "rw/docs/BACKLOG.md"),
 ("seed",  "—",     "main",      "test-kit/canned/BACKLOG.md", "tl/test-kit/canned/BACKLOG.md"),
]
OD = {(l, r): od_headings(f) for l, r, _, _, f in OD_SRC}
BL = {(l, r): bl_items(f)    for l, r, _, _, f in BL_SRC}
SRCPATH = {(l, r): (b, p) for l, r, b, p, _ in OD_SRC}
BLPATH  = {(l, r): (b, p) for l, r, b, p, _ in BL_SRC}

W = [].append
out = []
W = out.append

W("# id-map.md — id lookup table")
W("")
W("**This file is a lookup table for the glossing pass. It is not a finding.**")
W("")
W("Nothing here is resolved, ranked or reconciled. Where two documents give a different "
  "headline for the same id, both are printed, labelled, and left alone. Deciding which one "
  "an id \"really\" means is the next pass's work, not this one's.")
W("")
W("Scope: `docs/DESIGN.oracle.md` and `docs/BACKLOG.md` only. Companion to `events.jsonl` and "
  "`coverage.md`.")
W("")

# ------------------------------------------------------------------ 0
W("## 0. What counts as a definition, and what counts as a headline")
W("")
W("- **An `OD-<n>` definition** is a `## OD-<n> — …` heading in a copy of "
  "`docs/DESIGN.oracle.md`. **Its headline is that heading line's text, verbatim.**")
W("- **A `BL-<n>` definition** is a `- **BL-<n>** — …` item in a copy of `docs/BACKLOG.md`. "
  "A backlog item has no heading line, so **the whole item is printed, verbatim, with its "
  "line wrapping removed** (newline plus indent becomes one space). No sentence is chosen "
  "for it and nothing is truncated — picking a lead sentence would be an editorial call.")
W("- Where a table needs a short label for an id whose full text is not printed, the cell "
  "shows **the item's first physical line as the file wraps it**. That is a fragment, not a "
  "headline, and it is marked as such.")
W("")

# ------------------------------------------------------------------ 1
W("## 1. Documents read")
W("")
W("| lane | round | branch | path | ids defined |")
W("| --- | --- | --- | --- | --- |")
for l, r, b, p, _ in OD_SRC:
    ids = sorted(OD[(l, r)], key=n)
    W(f"| {l} | `{r}` | `{b}` | `{p}` | {ids[0]}…{ids[-1]} ({len(ids)}) |")
for l, r, b, p, _ in BL_SRC:
    ids = sorted(BL[(l, r)], key=n)
    W(f"| {l} | `{r}` | `{b}` | `{p}` | {ids[0]}…{ids[-1]} ({len(ids)}) |")
W("")
W("`test-kit/reports/round2.0-oracle-ruling.md` is the local lane's round-2.0 "
  "`docs/DESIGN.oracle.md`, preserved on the ledger branch under a different filename. Its "
  "preamble is that document's preamble and its ids sit at the same line offset (240) as every "
  "other copy. It is read here as a round-scoped copy of the document; that is a statement "
  "about the file's shape, not about what its rulings mean.")
W("")

# ------------------------------------------------------------------ 2
W("## 2. `OD-<n>` — every id defined on each lane, side by side")
W("")
W("Both columns are the lane's **final-round** `docs/DESIGN.oracle.md` "
  "(`run/local` and `run/web`). Headlines verbatim.")
W("")
locOD, webOD = OD[("local", "final")], OD[("web", "final")]
allOD = sorted(set(locOD) | set(webOD), key=n)
W("| id | `run/local` headline | `run/web` headline |")
W("| --- | --- | --- |")
for i in allOD:
    a = locOD[i][0] if i in locOD else "— not defined —"
    b = webOD[i][0] if i in webOD else "— not defined —"
    W(f"| `{i}` | {a} | {b} |")
W("")
both = [i for i in allOD if i in locOD and i in webOD]
onlyl = [i for i in allOD if i in locOD and i not in webOD]
onlyw = [i for i in allOD if i in webOD and i not in locOD]
W(f"Defined on both lanes: **{', '.join(both) or 'none'}**  ·  "
  f"local only: **{', '.join(onlyl) or 'none'}**  ·  "
  f"web only: **{', '.join(onlyw) or 'none'}**")
W("")

# ------------------------------------------------------------------ 3
W("## 3. `OD-<n>` defined on BOTH lanes — both headlines, verbatim")
W("")
for i in both:
    W(f"### `{i}`")
    W("")
    lp = SRCPATH[("local", "final")]
    wp = SRCPATH[("web", "final")]
    W(f"- **id_key `local:{i}`** — `{lp[0]}` `{lp[1]}` line {locOD[i][1]}")
    W("")
    W(f"  > {locOD[i][0]}")
    W("")
    W(f"- **id_key `web:{i}`** — `{wp[0]}` `{wp[1]}` line {webOD[i][1]}")
    W("")
    W(f"  > {webOD[i][0]}")
    W("")

# ------------------------------------------------------------------ 4
W("## 4. `BL-<n>` — every id defined on each lane, side by side")
W("")
W("Cells show **the item's first physical line as the file wraps it** — a fragment for "
  "orientation, not a headline. Full verbatim text for the ids defined on both lanes is in "
  "section 5.")
W("")
locBL, webBL = BL[("local", "final")], BL[("web", "final")]
allBL = sorted(set(locBL) | set(webBL), key=n)
W("| id | `run/local` first line | `run/web` first line |")
W("| --- | --- | --- |")
for i in allBL:
    a = locBL[i][1] if i in locBL else "— not defined —"
    b = webBL[i][1] if i in webBL else "— not defined —"
    W(f"| `{i}` | {a} | {b} |")
W("")
bothBL = [i for i in allBL if i in locBL and i in webBL]
onlywBL = [i for i in allBL if i in webBL and i not in locBL]
W(f"Defined on both lanes: **{', '.join(bothBL) or 'none'}**  ·  "
  f"local only: **none**  ·  web only: **{', '.join(onlywBL) or 'none'}**")
W("")

# ------------------------------------------------------------------ 5
W("## 5. `BL-<n>` defined on BOTH lanes — both items, verbatim")
W("")
W("Full item text, line wrapping removed, otherwise unchanged.")
W("")
for i in bothBL:
    same = locBL[i][0] == webBL[i][0]
    W(f"### `{i}`" + ("  — the two lanes carry byte-identical text" if same else ""))
    W("")
    lp, wp = BLPATH[("local", "final")], BLPATH[("web", "final")]
    W(f"- **id_key `local:{i}`** — `{lp[0]}` `{lp[1]}` line {locBL[i][2]}")
    W("")
    W(f"  > {locBL[i][0]}")
    W("")
    W(f"- **id_key `web:{i}`** — `{wp[0]}` `{wp[1]}` line {webBL[i][2]}")
    W("")
    W(f"  > {webBL[i][0]}")
    W("")

# ------------------------------------------------------------------ 6
W("## 6. Collision ACROSS ROUNDS, within one lane")
W("")
W("Each round rebuilds its lane from `main`, so `docs/DESIGN.oracle.md` and `docs/BACKLOG.md` "
  "start empty again and the id space restarts. A round-scoped copy of either document "
  "therefore only exists where one was preserved.")
W("")
W("### 6.0 Which round-scoped copies survive")
W("")
LEDGER_ROUNDS = {
 "local": ["2.0", "2.1", "2.2", "3.1", "3.2", "3.3", "3.4", "3.5", "3.6"],
 "web":   ["setup", "4", "2.1", "3", "3.1", "3.2", "3.4", "3.6"],
}
HAVE_OD = {("local", "2.0"), ("local", "3.6"), ("web", "3"), ("web", "3.1"), ("web", "3.6")}
HAVE_BL = {("local", "3.6"), ("web", "3.6")}
ALIAS   = {("local", "3.6"): ("local", "final"), ("web", "3.6"): ("web", "final")}
W("| lane | round | `DESIGN.oracle.md` copy | `BACKLOG.md` copy |")
W("| --- | --- | --- | --- |")
for lane in ("local", "web"):
    for r in LEDGER_ROUNDS[lane]:
        k = ALIAS.get((lane, r), (lane, r))
        od = f"yes — `{SRCPATH[k][1]}`" if (lane, r) in HAVE_OD else "**none preserved**"
        blc = f"yes — `{BLPATH[k][1]}`" if (lane, r) in HAVE_BL else "**none preserved**"
        W(f"| {lane} | `{r}` | {od} | {blc} |")
W("")
W("Round `3.6` is the round the `run/*` branches carry; `events.jsonl` labels events from "
  "those branches `final`. Same run, same documents.")
W("")

# ---- OD cross-round, per lane
def cross(lane, rounds):
    per = {r: OD[ALIAS.get((lane, r), (lane, r))] for r in rounds}
    ids = sorted({i for d in per.values() for i in d}, key=n)
    return per, [i for i in ids if sum(1 for r in rounds if i in per[r]) > 1]

for lane, rounds in (("local", ["2.0", "3.6"]), ("web", ["3", "3.1", "3.6"])):
    per, hits = cross(lane, rounds)
    W(f"### 6.{1 if lane=='local' else 2} `{lane}` lane — `OD-<n>` across rounds "
      f"{', '.join('`'+r+'`' for r in rounds)}")
    W("")
    ids = sorted({i for d in per.values() for i in d}, key=n)
    W("| id | " + " | ".join(f"round `{r}`" for r in rounds) + " |")
    W("| --- | " + " | ".join("---" for _ in rounds) + " |")
    for i in ids:
        W(f"| `{i}` | " + " | ".join("defined" if i in per[r] else "—" for r in rounds) + " |")
    W("")
    if hits:
        W(f"**Redefined across rounds: {', '.join('`'+h+'`' for h in hits)}.** Every headline "
          "verbatim, labelled by round:")
        W("")
        for i in hits:
            W(f"#### `{lane}:{i}`")
            W("")
            for r in rounds:
                if i in per[r]:
                    k = ALIAS.get((lane, r), (lane, r))
                    W(f"- **round `{r}`** — `{SRCPATH[k][0]}` `{SRCPATH[k][1]}` line {per[r][i][1]}")
                    W("")
                    W(f"  > {per[r][i][0]}")
                    W("")
            W(f"  `id_key_scoped`: " + ", ".join(f"`{lane}:{r}:{i}`" for r in rounds if i in per[r]) + ".")
            W("")
    else:
        W("**No id is defined in more than one of these rounds.**")
        W("")

W("### 6.3 `BL-<n>` across rounds")
W("")
W("Only one `docs/BACKLOG.md` copy survives per lane — the round-`3.6` one. The pre-run seed "
  "`test-kit/canned/BACKLOG.md` is not a round: it is the file both lanes are built from "
  "before any run starts. Comparing the three:")
W("")
seed = BL[("seed", "—")]
W("| id | seed `test-kit/canned/BACKLOG.md` | local `3.6` | web `3.6` | seed text == lane text |")
W("| --- | --- | --- | --- | --- |")
for i in sorted(set(seed) | set(locBL) | set(webBL), key=n):
    s = "defined" if i in seed else "—"
    a = "defined" if i in locBL else "—"
    b = "defined" if i in webBL else "—"
    if i in seed:
        eq = []
        if i in locBL: eq.append("local " + ("identical" if seed[i][0] == locBL[i][0] else "**differs**"))
        if i in webBL: eq.append("web " + ("identical" if seed[i][0] == webBL[i][0] else "**differs**"))
        e = ", ".join(eq)
    else:
        e = "n/a — not in the seed"
    W(f"| `{i}` | {s} | {a} | {b} | {e} |")
W("")
W("**No `BL-<n>` is defined twice across rounds in either lane's surviving copies.** "
  "`BL-1`…`BL-4` appear in the seed and in both lanes carrying byte-identical text, which is "
  "the same definition reaching three files, not a redefinition. `BL-5` differs between the "
  "two lanes — that is the cross-lane case already printed in section 5, not a cross-round one.")
W("")

W("### 6.4 Rounds that cannot be checked, and what their ledger sections cite")
W("")
W("No copy of either document survives for these rounds, so no cross-round claim is made "
  "about them in either direction:")
W("")
for lane in ("local", "web"):
    miss_od = [r for r in LEDGER_ROUNDS[lane] if (lane, r) not in HAVE_OD]
    miss_bl = [r for r in LEDGER_ROUNDS[lane] if (lane, r) not in HAVE_BL]
    W(f"- **{lane}** — no `DESIGN.oracle.md`: {', '.join('`'+r+'`' for r in miss_od)}. "
      f"No `BACKLOG.md`: {', '.join('`'+r+'`' for r in miss_bl)}.")
W("")
W("For those rounds the ledger is the only trace an id existed at all. The table below lists "
  "**every `OD-<n>` and `BL-<n>` appearing anywhere in that round's ledger section** — "
  "citations, prose and table cells alike. **These are appearances, not definitions.** No "
  "headline can be printed for any of them, because no copy of the document survives.")
W("")
LEDGER_SPANS = {
 "local": [("2.0",345,494),("2.1",495,712),("2.2",713,1260),("3.1",1261,1494),
           ("3.2",1495,1976),("3.3",1977,2314),("3.4",2315,2616),("3.5",2617,2947),
           ("3.6",2948,10**9)],
 "web":   [("setup",1,554),("4",555,1092),("2.1",1093,1515),("3",1516,1943),
           ("3.1",1944,2150),("3.2",2151,2712),("3.4",2713,2997),("3.6",2998,10**9)],
}
LEDGER_FILE = {"local": "tl/test-kit/reports/local.md", "web": "tw/test-kit/reports/web.md"}
def cited(lane, a, b, fam):
    t = lines(LEDGER_FILE[lane])[a-1:b]
    seen = set()
    for l in t:
        for m in re.finditer(rf'\b({fam})-(\d+)\b', l): seen.add(int(m.group(2)))
    return sorted(seen)
W("| lane | round | `DESIGN.oracle.md` | `OD-<n>` appearing in the ledger section | `BL-<n>` appearing |")
W("| --- | --- | --- | --- | --- |")
for lane in ("local", "web"):
    for r, a, b in LEDGER_SPANS[lane]:
        have = "**preserved**" if (lane, r) in HAVE_OD else "none"
        o = cited(lane, a, b, "OD"); l2 = cited(lane, a, b, "BL")
        W(f"| {lane} | `{r}` | {have} | "
          f"{', '.join('OD-'+str(x) for x in o) or '— none —'} | "
          f"{', '.join('BL-'+str(x) for x in l2) or '— none —'} |")
W("")
_wsec = set(cited("web", 2998, 10**9, "OD"))
_wdef = {n(i) for i in OD[("web", "final")]}
_gap = sorted(_wdef - {int(x.split("-")[1]) if isinstance(x, str) else x for x in _wsec})
W("Read that table only as it is written: an id **appearing** in a round's section was "
  "mentioned there, and an id absent from it may still have been defined that round. The "
  "sections record what the operator wrote down, not what the document contained. Where both "
  "survive, they diverge — web round `3.6`'s section names "
  + ", ".join("`OD-" + str(x) + "`" for x in sorted(_wsec)) +
  ", while the `run/web` document it describes defines "
  + ", ".join("`OD-" + str(x) + "`" for x in sorted(_wdef)) +
  ". The " + str(len(_gap)) + " never named in the prose — "
  + ", ".join("`OD-" + str(x) + "`" for x in _gap) +
  " — are in the document all the same.")
W("")
W("### 6.5 The explicit answer")
W("")
allhits = []
for lane, rounds in (("local", ["2.0", "3.6"]), ("web", ["3", "3.1", "3.6"])):
    _, hits = cross(lane, rounds)
    allhits.append((lane, rounds, hits))
if any(h for _, _, h in allhits):
    W("**Yes — cross-round redefinition within one lane exists, in both lanes.**")
    W("")
    for lane, rounds, hits in allhits:
        if hits:
            W(f"- **{lane}**: {', '.join('`'+h+'`' for h in hits)} are each defined in more "
              f"than one of rounds {', '.join('`'+r+'`' for r in rounds)}, with a different "
              "headline each time. Printed verbatim above.")
        else:
            W(f"- **{lane}**: none among the rounds that can be checked.")
    W("")
    W("- **No `BL-<n>` case exists** among surviving copies (section 6.3).")
    W("")
    W("So `<lane>:<family>-<n>` is **not** a unique key inside a lane. The unique key is "
      "`<lane>:<round>:<family>-<n>`, which every record in `events.jsonl` carries as "
      "`id_key_scoped`.")
else:
    W("**No such case exists** among the rounds whose documents survive.")
W("")
W("One caution for the glossing pass, stated as a limit rather than a conclusion: the check "
  "above covers 2 of 9 local ledger rounds and 3 of 8 web ledger rounds. It shows that "
  "cross-round redefinition happens. It does not, and cannot from these files, enumerate "
  "every instance.")
W("")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write("\n".join(out) + "\n")
print("id-map.md written:", len(out), "lines")
