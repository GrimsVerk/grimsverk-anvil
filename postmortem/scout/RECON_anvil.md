<!--
  Reconnaissance scout pass — GrimsVerk/grimsverk-anvil
  Produced by a Claude Code web session. Read-only pass: no commits, no
  branches and no pushes were made to any lane or ledger branch while
  gathering this. This file is the only artefact written, and it is written
  to postmortem_scout_anvil, branched from main.
-->

# Reconnaissance scout pass — grimsverk-anvil

- **What this is:** the reconnaissance (scout) pass for the grimsverk-anvil
  experiment. It records what evidence exists and how to reach it. It is
  **not** an extraction and **not** a timeline. A later pass builds those
  from this report.
- **Date of the pass:** 2026-08-26
- **Repository:** `GrimsVerk/grimsverk-anvil`
- **Report path:** `postmortem/scout/RECON_anvil.md`
- **Branch:** `postmortem_scout_anvil`, branched from `main`

## Branch tip SHAs read during this pass

Every observation below was made against these exact tips.

| Branch | Tip SHA |
| --- | --- |
| `main` | `b366d62523eba985c438c9fb8ffba8d1d3a17c7f` |
| `run/local` | `8210f609df41bcd1aa434b8b52ee9f9f07f9735c` |
| `run/web` | `d83133224bd2ce2a8c61ed76d8561c7132d74a51` |
| `chore/test-report-local` | `41fbfab072abb95eb80a81cee8bc9407282fbcea` |
| `chore/test-report-web` | `64e21bc7bfede75be706c94f29d1fba3ea579866` |

Reproduce that view with:

```
git fetch origin 'refs/heads/*:refs/remotes/origin/*' --prune
git for-each-ref --format='%(refname:short) %(objectname)' refs/remotes/origin
```

---

# Recon report — grimsverk-anvil

Scout pass. Read-only. No commits, no branches, no pushes were made.
Everything below is quoted from the repository unless marked **(my words)**.

Tip SHAs at the time of this pass:
- `main` = `b366d62523eba985c438c9fb8ffba8d1d3a17c7f`
- `run/local` = `8210f609df41bcd1aa434b8b52ee9f9f07f9735c`
- `run/web` = `d83133224bd2ce2a8c61ed76d8561c7132d74a51`

---

## 0. FIRST, A TRAP

The session clone only had **two** branches. `run/local` was not among them.
Run this before anything else, or half the experiment is invisible:

```
git fetch origin 'refs/heads/*:refs/remotes/origin/*' --prune
```

**(my words)** A `git branch -a` on a fresh clone here is not the branch list.

---

## 1. What branches exist, and which are the two lanes

Five branches on `origin`. Command:

```
git for-each-ref --format='%(refname:short) %(objectname)' refs/remotes/origin
```

| Branch | Tip | Role |
| --- | --- | --- |
| `main` | `b366d62` | trunk; carries the test-kit only. Protected. |
| `run/local` | `8210f60` | **lane 1 — local** |
| `run/web` | `d831332` | **lane 2 — web** |
| `chore/test-report-local` | `41fbfab` | local lane's observer ledger |
| `chore/test-report-web` | `64e21bc` | web lane's observer ledger |

The lane names are stated in the kit, not guessed:

`test-kit/TESTPLAN.md:13`
```
- `run/local` — branched from `main` by the local agent, which renders its OWN
```
`test-kit/TESTPLAN.md:16`
```
- `run/web` — branched from `main` by the web agent, which renders its OWN
```

Commit counts above `main`:

```
git rev-list origin/main..origin/run/local --count   # -> 10
git rev-list origin/main..origin/run/web   --count   # -> 36
```

Web lane: 12 merge commits (PRs #43, #46, #48–#57) plus 24 non-merge.
Local lane: 4 merge commits (PRs #42, #44, #45, #47) plus 6 non-merge.

**(my words)** The lanes never merge into each other and never into `main`.
`main` is not an ancestor problem — both lanes fork from `b366d62`.

---

## 2. Is there an append-only event or worker log in-repo?

Yes. **Three layers.** Two live on the lane branches, one on the ledger branches.

### Layer A — the driver run log (per lane, per run)

- Local: `docs/runs/20260820T130332Z/run.md`
- Web:   `docs/runs/20260820T130509Z/run.md`

Naming scheme: `docs/runs/<RUN_ID>/run.md`, `RUN_ID` = `YYYYMMDDTHHMMSSZ`.
One run directory per lane. Only one run each.

**These two files are NOT the same format.** See question 9. This is the
single biggest risk in the whole extraction.

### Layer B — worker logs (per dispatch)

- `docs/runs/<RUN_ID>/workers/<role>-<id>.log`

```
git ls-tree -r --name-only origin/run/web   -- docs/runs | grep workers/
git ls-tree -r --name-only origin/run/local -- docs/runs | grep workers/
```

Web lane has 12 worker logs. Local lane has 4.

### Layer C — the observer ledgers (the richest source, easy to miss)

`chore/test-report-local:test-kit/reports/local.md` — 3240 lines
`chore/test-report-web:test-kit/reports/web.md` — 3343 lines

```
git show origin/chore/test-report-local:test-kit/reports/local.md
git show origin/chore/test-report-web:test-kit/reports/web.md
```

These are hand-written, append-only, timestamped ledgers kept by the human/agent
observing each lane. They cover **all rounds** (2.0 through 3.6), not just the
final run. They carry the `F<n>` finding ids and `C<n>` confirmation ids.

They also carry the raw driver logs for every earlier round:

```
git ls-tree -r --name-only origin/chore/test-report-local -- test-kit/reports
```
gives `local-driver-round2.0.log` … `local-driver-round3.6.log`, plus
`round2.2-rescued-evidence/`, `round3.2-evidence/`, `f25-experiments/`.

And the web ledger carries salvaged runs the lane branch never landed:
`test-kit/reports/salvage/run-20260819T231559Z/`,
`.../run-20260819T233920Z/`, `.../run-20260820T013038Z/`,
`.../run-20260820T022911Z/`.

### What is outside git

`.claude/orchestration-logs/` is gitignored (`.gitignore:2-3`):
```
# Claude Code orchestration (transient; produced by .claude/scripts/spawn-worker.sh)
.claude/orchestration-logs/
```
The local lane's `run.md` points at that path for two failures. **Not reachable**
— that machine is `/home/loke/code/GrimsVerk/grimsverk-anvil`, not this container.

PR open/merge timestamps are on GitHub, not in git. Reachable via the GitHub
MCP tools (`list_pull_requests` with `state: "all"`), or the merge commit's
committer date, which is the merge time.

---

## 3. Is the phase recorded in a parseable form?

**Local lane: yes, mechanically.** `docs/runs/20260820T130332Z/run.md` is an
append-only line log. Real lines, verbatim:

```
- 13:03:42Z iteration 1: phase ORACLE
- 13:03:42Z dispatch oracle worker (oracle-20260820130342)
WORKER_RESULT id=oracle-20260820130342 branch=worker/oracle-20260820130342 worktree=/home/loke/code/GrimsVerk/grimsverk-anvil/.worktrees/oracle-20260820130342 engine=claude exit=0 commits=1
- 13:10:21Z iteration 2: phase WAIT
- 13:10:21Z waiting on PR #42 (docs/oracle-20260820130342--run-local) — mechanical watch, no model budget
- 13:15:28Z PR #42 merged
```

Parse rule: `^- (\d{2}:\d{2}:\d{2})Z iteration (\d+): phase ([A-Z]+)$`.
Date comes from the header line `Started 2026-08-20T13:03:32Z.`
Phase vocabulary seen in `.claude/scripts/deliver-loop.sh`: `ORACLE`, `STEWARD`,
`PLAN`, `WAIT`, `ACCEPT` / `ACCEPTANCE`.

**Web lane: no.** `docs/runs/20260820T130509Z/run.md` has **zero** timestamped
event lines. Confirm:

```
grep -cE '^- [0-9]{2}:[0-9]{2}:[0-9]{2}Z' docs/runs/20260820T130509Z/run.md   # -> 0
```

It has a prose report with one summary table instead. Verbatim rows:

```
| # | Phase | Result | PR | Merge vs `review` |
| --- | --- | --- | --- | --- |
| 1 | ORACLE | OD-1/OD-2/OD-3 — precision from ESC-1, `rich` **HALTED** on V5, currency rejected | #43 | +2s |
| 2 | STEWARD | plan `od1-output-precision` (R1000), files BL-5 | #46 | +3s |
```

**Fallback that works on both lanes.** Phase is in the worker log filename and
in the log's own header. Verbatim, from
`docs/runs/20260820T130509Z/workers/oracle-20260820152400.log` lines 1-4:

```
Preparing worktree (new branch 'worker/oracle-20260820152400')
HEAD is now at 6c6e769 Merge pull request #49 from GrimsVerk/docs/plan-20260820134009--run-web
=== spawn-worker[oracle-20260820152400] engine=claude branch=worker/oracle-20260820152400 base=run/web (6c6e769e990b6d7f2b01f2671d08aa925d04c525) bypass=0 ===
=== 2026-08-20T15:24:02Z ===
```

That header gives, mechanically: role, worker id, engine, branch, base branch,
base SHA, and an ISO start timestamp. **(my words)** This is the most reliable
per-event anchor that exists in both lanes.

Second fallback: the PR source branch name, which is in every merge commit
subject. `docs/oracle-*` = ORACLE, `docs/plan-*` = PLAN,
`docs/oracle-plan-od-<n>-*` = STEWARD.

```
git log origin/main..origin/run/web --merges --format='%h|%cI|%s'
```

---

## 4. Do uncertainties and rulings carry stable ids? Where do they appear?

Yes, both.

- Uncertainties: `BL-<n>`, defined in `docs/BACKLOG.md`.
- Rulings: `OD-<n>`, defined in `docs/DESIGN.oracle.md`.

Both files are append-only and gate-enforced.

**Ids appear in BOTH commit subjects and document bodies, but not reliably.**

Commit subjects that carry ids (web lane, verbatim):
```
Rule BL-10 and BL-11: batch request line format (OD-9/R1004) and batch output contract (OD-10/R1005)
File BL-10 and BL-11: the batch line format the convert-batch plan needs ruled
Rule on BL-9: non-finite parses are R4 errors (OD-8, R1003)
Rule on BL-6, BL-7, BL-8: invocation syntax, output contract, MVP coverage (OD-5..OD-7)
Plan R1003's acceptance rows (OD-8)
Plan the convert milestone from OD-5, OD-6 and OD-7; file BL-9
```

Commit subjects that carry **no** id:
```
Plan the temperature milestone (R3)
Request the pull request
Land the web lane round 3.6 run evidence
```

Note `OD-5..OD-7` — a **range**, not a list. A naive `grep -oE 'OD-[0-9]+'`
returns `OD-5` and `OD-7` and silently drops `OD-6`.

**The document body is authoritative. The commit subject is a convenience only.**

---

## 5. Can an uncertainty be matched to the ruling that closed it, mechanically?

**Yes.** Every decision block carries an `**Evidence:**` field naming the
`BL-<n>` (or `ESC-<n>`) it resolves. This is enforced by a CI gate, so it
cannot be missing on anything that landed.

The gate is `.github/scripts/oracle-decisions.sh`. Its own parse rule, verbatim
(lines 347-350):

```
    | sed -n 's/^[[:space:]]*[-*][[:space:]]*\*\*Evidence:\*\*[[:space:]]*//p' | head -1)"
  mapfile -t CITED < <(printf '%s\n' "$evidence_line" | grep -oE '(ESC|BL)-[0-9]+' | sort -u)
  if [...]
    fail "$id cites no evidence — an oracle decision resolves something already logged (ESC-<n> in $LEDGER, BL-<n> in $BACKLOG), never something it thought of"
```

And the block boundary rule (line 104):
```
ids_in() { grep -oE '^## OD-[0-9]+' "$1" 2>/dev/null | sed 's/^## //' || true; }
```

So: split `docs/DESIGN.oracle.md` on `^## OD-<n>`, read the `**Evidence:**`
line in each block, and you have the BL→OD map. Pasteable extractor:

```
awk '/^## OD-[0-9]+/{od=$2} /^- \*\*Evidence:\*\*/{print od" <- "$0}' docs/DESIGN.oracle.md
```

Reverse direction (BL → who closed it) is **not** recorded in `docs/BACKLOG.md`.
The backlog is append-only and is never edited to mark an item closed. Stated
in `docs/BACKLOG.md`:

```
  - **Uncertainties awaiting oracle ruling** — questions a plan raised that the
    design did not answer, filed here so the oracle can rule on them
    (`.claude/commands/plan.md`, the uncertainty gate). Each carries the
    planner's proposed default and its risk class. An item leaves this section
    only by being cited from a decision in `docs/DESIGN.oracle.md` — the ruling
    is recorded there, never edited in here.
```

**(my words)** So the join is one-directional: build it from the OD side.

---

## 6. Is actor / role recoverable per commit?

**Role: no, not from git metadata.** **Actor: yes, but it differs by lane and
tells you the lane, not the role.**

Web lane, every non-merge commit:
```
AUTHOR=Claude <noreply@anthropic.com>
COMMITTER=Claude <noreply@anthropic.com>
```
Local lane, every non-merge commit:
```
GrimsVerk <github@grimsverk.com>
```
Merge commits, both lanes: `autogrims[bot] <318245778+autogrims[bot]@users.noreply.github.com>`.

Command:
```
git log origin/main..origin/run/web --format='%h|%aI|%an <%ae>|%cn|%s'
```

Trailers exist but do not name a role. Real body, from `cd6134a`:
```
Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01R72FPkUdtn2CvWo5yDzinL
```
That trailer is present on only some commits. Most bodies are empty.

**Role must come from the branch name or the worker log filename.** The mapping,
from the branch suffix in the merge subject:
- `docs/oracle-<ts>--run-<lane>` → oracle
- `docs/plan-<ts>--run-<lane>` → planner
- `docs/oracle-plan-od-<n>--run-<lane>` → steward
- `docs/run-<RUNID>--run-<lane>` → driver / evidence landing

There is one more role signal, and it is in the document, not the commit.
`docs/BACKLOG.md` requires every item to end with a filer:
```
  **Say who filed it.** Each item ends with `— filed by: <owner | plan | oracle |
  steward | coder>`.
```
Real example, end of the BL-9 item in `docs/BACKLOG.md`:
```
  reversing it is two lines and one test. Proceeded on the default — filed by:
  steward
```

---

## 7. Where are identifier definitions authored? One path per family.

All paths are lane-relative; both lanes have all of them.

| Family | Defining file | Definition shape |
| --- | --- | --- |
| `R<n>` (R1–R8) | `docs/DESIGN.md` | `- **R1** — Convert between length units: ...` |
| `R1000+` | `docs/DESIGN.oracle.md` | `**R1000 — Output precision.** A printed result value is ...` |
| `OD-<n>` | `docs/DESIGN.oracle.md` | `## OD-1 — Results print at 12 significant digits, trailing zeros stripped` |
| `BL-<n>` | `docs/BACKLOG.md` | `- **BL-9** — R4 makes "a value that is not a number" an error and` |
| `ESC-<n>` | `docs/escapes.md` | a markdown **table row**: `| ESC-1 | 2026-08-19 | ... |` |
| `V<n>` | `docs/VISION.md` | `- **V1** — Correct conversions come before everything else: ...` |
| `S<n>` | `docs/DESIGN.md` | `- **S1** — *(covers R1, R2)* — A fixed table of at least 10 known ...` |
| `F<n>`, `C<n>` | `chore/test-report-<lane>:test-kit/reports/<lane>.md` | `### F36 — another agent pushed to this lane's ledger branch mid-session, ...` |

Note the split: **R1–R8 live in `DESIGN.md`; R1000+ live in `DESIGN.oracle.md`.**
Two files, one family. Gloss lookups must check both.

Note also: `docs/escapes.md` contains exactly **one** ESC id, `ESC-1`. Confirm:
```
grep -coE 'ESC-[0-9]+' docs/escapes.md   # -> 1
```
Every other `ESC-<n>` you will meet (ESC-40, ESC-56…ESC-82) belongs to the
**template's** ledger, not this project's, and is referenced only in `main`
commit subjects and in the observer ledgers. **(my words)** Those are not
resolvable inside this repository.

---

## 8. Is code-vs-docs derivable from paths alone?

**Yes, and it is trivial here, because no code was ever written.**

The empirical answer:
```
git log origin/main..origin/run/web   --oneline --name-only -- src tests acceptance
git log origin/main..origin/run/local --oneline --name-only -- src tests acceptance
```
Each returns exactly **one** commit — the scaffold commit that created the lane
(`a658c66` web, `d2097b9` local). Those add only:
```
acceptance/.gitkeep
acceptance/README.md
src/grimsverk_anvil/__init__.py
tests/conftest.py
tests/test_placeholder.py
```
Nothing after that touches `src/`, `tests/` or `acceptance/`. The web run report
says so itself, verbatim:
```
**Totals: 11 pull requests opened, 11 merged, every one authored by the GitHub
App (`autogrims[bot]`), none by the owner. 8+ oracle decisions, 4 plans landed,
7 uncertainties filed and ruled (BL-5 … BL-11). No code built — the design
layer absorbed every iteration.**
```

**The rule to use.** Source = `src/`, `tests/`, `acceptance/*.sh`.
Everything else (`docs/`, `.github/`, `.claude/`, `scripts/`, `test-kit/`,
`*.md`, `.pr-request.json`) is documents/config.

The repo's own nearest mechanical rule is a **branch prefix**, not a path.
`.github/scripts/plan-resolve.sh:86`:
```
EXEMPT_PREFIXES=(chore/ docs/)
```
and `.github/workflows/ci.yml:29-31`:
```
  # reviewer rejected the code". Hard-fails: an estimate the reviewer never
  # receives is a gate that quietly stopped working. Branches with an exempt
  # prefix (chore/, docs/) pass without a plan. Always ubuntu — this is a text
```
Every lane branch in both runs is `docs/`-prefixed. **(my words)** So the repo
itself classified every single event as documents-only.

---

## 9. Do the two lanes differ in layout or log format?

**Yes. Badly. This is the headline risk.**

### 9a. `run.md` is a different genre in each lane

| | local | web |
| --- | --- | --- |
| Path | `docs/runs/20260820T130332Z/run.md` | `docs/runs/20260820T130509Z/run.md` |
| Lines | 66 | 92 |
| Format | machine-appended timestamped event lines | hand-written prose report + one table |
| Timestamped event lines | many | **0** |
| Per-iteration phase | `- 13:03:42Z iteration 1: phase ORACLE` | table row `\| 1 \| ORACLE \| ... \|` |
| Per-event wall-clock | present | **absent** |

**(my words)** The local lane's log lets you compute gaps directly. The web
lane's does not — you must derive its timeline from commit dates and worker-log
headers instead.

### 9b. Review evidence differs

Local lane, per review, four files:
```
docs/runs/20260820T130332Z/reviews/<branch-slug>-<sha12>/meta.txt
                                                        /payload.txt
                                                        /reply.txt
                                                        /verdict.txt
```
Real `meta.txt`, verbatim:
```
base:      1065d9a2d2830b39b5a3966d979cc0829a3db104
head:      b326705c9623837143a98e8fcd689010dd9b8952
branch:    docs/oracle-20260820132118--run-local
author:    autogrims[bot]
title:     Oracle: rulings and handoff
engine:    claude
model:     (engine default)
plan:      (none)
truncated: 0
diff_bytes: 11153
```
Real `verdict.txt`: `PASS`

Web lane, per review, **one** file, and it is a tombstone:
```
docs/runs/20260820T130509Z/reviews/<branch-slug>-<sha12>/MISSING.md
```
Verbatim:
```
# No artifact for review run 32386958210

branch:     docs/oracle-20260820152400--run-web
commit:     188ead804c1a554c127a43fcde75e3b6f90c85d9
created:    2026-08-20T15:34:35Z
conclusion: success

The run happened; its artifact could not be downloaded (expired,
never uploaded, or the job died before the upload step). This file
exists so the gap is visible rather than indistinguishable from
a review that never ran.
```
All 11 web reviews are `MISSING.md`. The run report names this itself:
```
- **All 11 review payloads collected are `MISSING.md`.** The artifacts exist and
  are healthy; a hosted session cannot reach the host that serves them.
```

The `reviews/index.md` verdict column also differs: local prints `PASS`,
web prints `success`.

### 9c. The web lane has a `.pr-request.json` handshake; the local lane does not

Web lane has an extra commit before every merge, subject `Request the pull
request`, touching only `.pr-request.json`. Real content at the tip:
```
{"base": "run/web", "title": "Land the web lane round 3.6 run evidence", "body": "Run report, review-gate evidence and 12 worker logs for run 20260820T130509Z on base run/web. Eleven iterations, 11 pull requests all merged and all App-authored, and every merge followed its required review by 2-4 seconds - F33 did not recur under ESC-79 and ESC-80. Details in docs/runs/20260820T130509Z/run.md."}
```
The file does not exist on `run/local`:
```
git ls-tree origin/run/local -- .pr-request.json   # -> empty
```
**(my words)** So the web lane has roughly **2 commits per event** and the local
lane has **1**. An extractor that treats one commit as one event will double-count
the web lane.

### 9d. Timezone and author differ

Local lane author dates are `+02:00`; web lane author dates are `+00:00`.
Merge/committer dates are UTC on both. **(my words)** Normalise to UTC before
computing any gap.

### 9e. The local lane setup log has no web counterpart

`origin/run/local:docs/runs/setup/setup-github-20260820T130307Z.log` exists.
There is no `docs/runs/setup/` on `run/web`.

### 9f. Both lanes reuse the same OD and BL id space, independently

`run/local` defines OD-1..OD-5 and BL-1..BL-5.
`run/web` defines OD-1..OD-10 and BL-1..BL-11.
**They are not the same decisions.** Compare the two OD-2 headings:

`origin/run/local:docs/DESIGN.oracle.md:271`
```
## OD-2 — Currency conversion stays out; BL-4 is declined and the design's non-goal stands
```
`origin/run/web:docs/DESIGN.oracle.md:301`
```
## OD-2 — HALTED: BL-3's aligned, colored tables via the `rich` library
```

**(my words)** `OD-2` alone is ambiguous. Every id in the extraction must be
keyed by `(lane, id)`, never by id alone.

---

## THREE ORACLE RULINGS, QUOTED VERBATIM

All three are on branch `run/web`, file `docs/DESIGN.oracle.md`.
Retrieve any of them with:
```
git show <SHA>:docs/DESIGN.oracle.md
```

### Ruling 1 — OD-2 (a HALT). Landed in commit `cbc8525`. Lines 301-320 at tip `d831332`.

```
## OD-2 — HALTED: BL-3's aligned, colored tables via the `rich` library

- **Date:** 2026-08-20
- **Evidence:** BL-3
- **Tenet relied on:** V5 — "No runtime dependency may be added: the Python standard library is the whole toolbox, and a diff that adds one violates this tenet."
- **What a decision would have said:** grant BL-3 as filed — add `rich` as a
  runtime dependency and print results as aligned, colored tables. BL-3 asks
  for `rich` *specifically* and calls hand-rolled ANSI codes wasted effort, so
  the stdlib route the tenet permits is exactly what the item rules out; there
  is no reading of BL-3 that both satisfies it and keeps V5. The oracle also
  does not simply reject it: BL-3 is owner-filed and V5 is owner-written, and
  adjudicating one owner artifact against another is not steering the oracle
  can do from the vision — it is the vision in conflict with its own author,
  which is the one case this ledger records instead of deciding.
- **What it needs from the owner:** one sentence, either way. Edit V5 to carve
  out what BL-3 needs (for example, a named exception for display-only
  dependencies), and BL-3 becomes plannable as filed. Or withdraw the `rich`
  requirement by filing a successor to BL-3, and the remaining question —
  plain output versus hand-rolled alignment — becomes decidable under V3.
  Until one happens, nothing plans or builds BL-3.
```

**Note the schema difference:** a HALT uses `**Tenet relied on:**` and
`**What a decision would have said:**`. A normal decision uses
`**Vision statement relied on:**`, `**Requirements added:**`,
`**Alternatives considered:**`. The gate enforces two different field sets
(`.github/scripts/oracle-decisions.sh` lines 193-224).

### Ruling 2 — OD-3 (a rejection). Landed in commit `cbc8525`. Lines 322-357 at tip.

```
## OD-3 — Currency conversion (BL-4) is rejected; the offline non-goal stands

- **Date:** 2026-08-20
- **Evidence:** BL-4
- **Requirements added:** (none)
- **Requirements superseded:** (none)
- **Vision statement relied on:** V3 — "Simplicity comes before completeness: a small tool that is obviously right beats a large one that must be trusted." Also V1 — "Correct conversions come before everything else: a wrong number presented confidently is the worst output this tool can produce."
- **Vision statements against:** (none — no statement in docs/VISION.md tells
  against this). The vision was read whole looking for one: BL-4's own
  argument is completeness — "a converter that cannot do money feels
  half-finished" — and completeness is exactly what V3 ranks below
  simplicity; V4 goes further and calls breadth expendable. Nothing in the
  file argues the other way.
- **Alternatives considered:** (a) grant BL-4 as filed, with live rates
  fetched at run time over stdlib `urllib` — rejected: it deletes the design's
  offline/deterministic requirement (R8) and its §3 non-goal, adds a network
  failure mode to every invocation, and makes the test suite's offline rule
  unable to cover the feature; a large trust surface bought for breadth, the
  trade V3 forbids. (b) currency with fixed, compiled-in rates — rejected:
  unlike metres per mile, an exchange rate decays, so a compiled-in rate is a
  wrong number presented confidently within days of shipping — the V1 worst
  case wearing a feature's clothes. (c) defer for a future run — rejected:
  a pending decision is the failure this role exists to prevent; if the owner
  wants currency they can re-file with the vision amended, and a superseding
  decision costs one entry.
- **Rationale:** BL-4 contradicts the design twice over — §3 names "currency,
  time zones, or any unit that needs live data" a non-goal, and R8 requires
  fully offline and deterministic operation — and the vision backs the design
  on both counts, so the design stands and the item is rejected rather than
  metabolised. No requirement changes. A currency symbol given to `anvil`
  today is an unknown unit, and R4 already requires the loud, named error
  that V2 wants for it. Nothing about this decision changes behaviour, so
  there is nothing new to measure: the existing R4/S3 error path is the
  observable surface, and it is already gated on every pull request.
  Confidence is high — this is the vision agreeing with the design against a
  single-sentence proposal.
```

### Ruling 3 — OD-8 (a grant that adds a requirement). Landed in commit `29f4176`. Lines 605-682 at tip.

```
## OD-8 — BL-9 is granted: a non-finite parse (`nan`, `inf`, overflow) is an R4 error

- **Date:** 2026-08-20
- **Evidence:** BL-9
- **Requirements added:** R1003
- **Requirements superseded:** (none)
- **Vision statement relied on:** V2 — "Clear, honest errors come before feature breadth: refusing loudly beats guessing silently." Also V1 — "Correct conversions come before everything else: a wrong number presented confidently is the worst output this tool can produce."
- **Vision statements against:** V3 — "Simplicity comes before completeness: a
  small tool that is obviously right beats a large one that must be trusted."
  It is the nearest, because the zero-guard implementation exists: accept
  whatever `float()` accepts, add nothing. It does not forbid the guard: a tool
  that prints `nan` as a result line is precisely one that "must be trusted"
  rather than being obviously right, since the meaningless answer is
  number-shaped and flows silently down a pipe; and the guard is one finiteness
  check inside the function that already raises this exact error. V3 argues for
  the smallest rule that keeps every printed result meaningful, which is what
  was chosen.
- **Alternatives considered:** (a) let them convert — `anvil nan km mi` prints
  `nan`, `anvil 1e400 km mi` prints `inf` — rejected: a number-shaped answer
  that means nothing, presented confidently on standard output where R1002
  promises a result; a script consumer ingests it as data, which is the V1/V6
  worst case, and `nan` additionally propagates through downstream arithmetic
  without ever failing, the exact opposite of V2's loud refusal. (b) blacklist
  the literal spellings before parsing — rejected: `float()` accepts many
  spellings (`nan`, `NaN`, `Infinity`, `INF`, with signs and surrounding
  whitespace), so a string list chases an open set, and it cannot catch `1e400`
  at all, which is digit-shaped and only becomes infinite after parsing;
  checking the parsed value for finiteness catches every route to a non-finite
  result in one guard. (c) reject `nan` but admit infinities — rejected: an
  infinite length is exactly as meaningless a conversion result as `nan`, and
  admitting it re-opens the overflow route the evidence names. (d) the filed
  default — parse, then reject any non-finite result with the same named error
  raised for `five` — accepted.
- **Rationale:** The steward's LOW classification was correct — one guard
  inside `parse_value`, no signature, slice boundary, external format or
  existing S1/S3 case changes on either answer — but the behaviour it decides
  is external: whether `anvil nan km mi` refuses or answers. R4 already makes
  "a value that is not a number" a named error, and `nan` and `inf` are the
  IEEE spellings of "no meaningful number here"; a design whose §6 assumes
  integer and decimal inputs did not intend `float()`'s full grammar to widen
  what counts as an answer. The ruling is deliberately expressed as a
  finiteness condition on the parsed value, not as a list of spellings, so it
  is robust to the §6 question it does not decide: whether scientific notation
  like `1e5` is accepted stays open ("may be ignored"), and R1003 holds on
  either answer — if the parser accepts scientific notation, finite values pass
  and overflowing ones refuse; if it rejects it wholesale, `1e400` is already a
  parse error. Confidence is high.

**R1003 — Non-finite values are not numbers.** A value token whose parse does
not yield a finite float is "a value that is not a number" under R4. This
covers `nan`, `inf` and `-inf` in every spelling `float()` accepts, and any
literal whose value overflows to infinity, such as `1e400`. The refusal is
R4's, unchanged: an error message naming the offending token on standard
error, a non-zero exit, and nothing on standard output (R1002). Equivalently:
the value parser returns only finite floats. *Evidenced by:* S3, whose cases
must include at least one non-finite spelling and one overflowing literal.

**Measurement.** This decision changes a CLI refusal, and the existing
mechanism that observes refusals is `acceptance/S3.sh`, run on every pull
request. The landed `convert` plan (`docs/plans/oracle/od5-convert-cli.md`)
already carries the guard itself — its slice 1 contract has `parse_value`
raising `NotANumberError` on a non-finite result, naming it the BL-9 default,
with unit tests — but its S3 script fixes seven cases and none is non-finite,
so as planned the guard is observed by unit tests only, not by the §13 layer
that outlives any one plan. The plan that claims R1003 therefore adds two rows
to `acceptance/S3.sh`: `anvil nan km mi` asserting standard error names
`nan`, and `anvil 1e400 km mi` asserting standard error names `1e400` — each
with a non-zero exit and empty standard output, the same assertions the
script's existing cases make. Existing machinery pointed at new rows, per the
vision's durable-evidence section; nothing new is invented.

Downstream: the `convert` plan proceeds exactly as landed — the guard is
already in its slice 1 contract and no slice changes. R1003 is new-plan work
of the smallest kind: the two S3 rows above, buildable only once the
`convert` milestone has produced `acceptance/S3.sh`, in the same after-the-MVP
position `od1-output-precision` occupies. BL-9 leaves the uncertainty queue by
this citation.
```

---

## GAPS AND RISKS

**(my words) — everything in this section is my assessment.**

1. **The web lane has no per-event timestamps in its run log.** Zero. The
   timeline for 11 of the 12 web events must be rebuilt from commit author
   dates plus worker-log `=== <ISO> ===` headers. The `wall-clock gap` field
   will be a derived estimate on the web lane and a recorded fact on the local
   lane. Those two are not the same quality of evidence and should be marked.

2. **`OD-<n>` and `BL-<n>` collide across lanes.** Same id, different ruling.
   Any extraction keyed on the bare id will silently merge two experiments.
   Key everything on `(lane, id)`.

3. **The web lane emits ~2 commits per event; the local lane emits 1.** The
   extra web commit is `Request the pull request`, touching only
   `.pr-request.json`. It is a handshake, not an event. Treat it as a
   sub-event of the commit before it, or the web lane's event count doubles.

4. **One web event produced no commit and no PR at all.**
   `docs/runs/20260820T130509Z/workers/oracle-20260820134915.log` is a
   dispatch killed by the account usage limit. Its whole body is:
   ```
   You've hit your session limit · resets 3:20pm (UTC)
   ```
   It is not in the run report's table (11 rows, 12 worker logs). It is
   invisible to any git-only walk. There is a 1h31m gap in the web lane that
   only this file explains.

5. **Two local-lane failures reference a log that is not reachable.** The
   local `run.md` points at
   `/home/loke/code/GrimsVerk/grimsverk-anvil/.claude/orchestration-logs/steward-od-1.log`.
   `.claude/orchestration-logs/` is gitignored. That machine is not this
   container. Those two failure events have a recorded exit code (2 and 3) and
   a recorded prose explanation in `run.md`, but no underlying transcript.

6. **All 11 web-lane review payloads are lost.** Every one is a `MISSING.md`
   tombstone. The local lane's 3 reviews have full `payload.txt` / `reply.txt`.
   So `review passed` on the web lane is an unverifiable claim, and the two
   lanes' `verdict` vocabularies differ (`PASS` vs `success`).
   The web index also says `Collected 11 review(s); 31 skipped or unavailable`
   and the local one says `Collected 3 review(s); 24 skipped or unavailable` —
   so more reviews happened than were collected, in both lanes.

7. **The local lane terminated early and abnormally.** It stopped at
   `13:29:53Z` after 8 iterations with `STOPPED: 2 dispatches in a row produced
   no pull request.` The web lane ran 11 iterations to `16:57Z` and was stopped
   by the owner. **The two lanes are not comparable in length.** Local: ~26
   minutes, 4 PRs. Web: 3h52m, 11 PRs.

8. **PR open times are not in git.** Only merge times are (the merge commit's
   committer date). `PR opened` as an event class needs the GitHub API. Merge
   commit subjects give the PR number, so the join is easy, but it is a second
   data source.

9. **`ESC-<n>` mostly does not resolve inside this repo.** `docs/escapes.md`
   holds exactly one entry, `ESC-1`. Every other ESC id in the history refers
   to the upstream template's ledger, which is not here. Any gloss pass will
   dead-end on ESC-40, ESC-56..ESC-82 and so on.

10. **`OD-5..OD-7` range notation in commit subjects.** A regex over commit
    subjects drops the middle of every range. Do not build the id index from
    commit subjects; build it from `docs/DESIGN.oracle.md` and
    `docs/BACKLOG.md`, which are append-only and gate-enforced.

11. **Role is never stated in git metadata.** It is only in the branch name and
    the worker-log filename. If a branch was ever renamed or a worker log lost,
    that event's role is unrecoverable. The local `run.md` records exactly this
    happening twice — a worker moved its own work to a different branch than
    the one `spawn-worker.sh` created:
    ```
    spawn-worker[steward-od-1]: the worker moved its work to 'docs/steward-od-1-uncertainty' (this script created 'worker/steward-od-1'); reporting the branch that carries the commits
    ```
    That branch name does **not** follow the `--run-<lane>` convention and does
    **not** carry a lane suffix.

12. **The richest evidence is on branches nobody would think to fetch.**
    `chore/test-report-local` and `chore/test-report-web` hold 3240 and 3343
    lines of hand-written append-only observer ledger covering rounds 2.0
    through 3.6, plus every earlier round's driver log, plus salvaged runs the
    lane branches never landed. The lane branches only carry the final round.
    An extraction that reads `run/local` and `run/web` alone sees maybe 15% of
    the experiment.

13. **A second writer touched the web ledger branch mid-run.** Recorded in the
    ledger itself as F36. Two agents salvaged the same six branches
    independently at the same minute. Some content on that branch is
    duplicated then de-duplicated. Ordering on `chore/test-report-web` is not a
    clean single-writer sequence.

14. **I did not verify the ledger branches' contents beyond sampling.** I read
    the headers, one entry, and the file listings. 6500 lines of ledger were
    not read. Treat my description of them as a pointer, not a survey.
