# PRE-FLIGHT Q19 — raw facts on grimsverk-anvil PR #30

**NOTE FOR ORCHESTRATOR: PR #30 diff contains product source files: `src/grimsverk_anvil/cli.py` (+97, added), `src/grimsverk_anvil/convert.py` (+29, added), `src/grimsverk_anvil/units.py` (+35, added).**

Data-extraction only. No verdict on H024 is offered here.

---

## 1. events_unified.jsonl — records with `pr_number == 30`

| repo | records with `pr_number == 30` |
| --- | --- |
| anvil | **0** |
| mobo | **0** |
| **total** | **0** |

Total records in file: 1650 (anvil 1034, mobo 616).

Distinct `pr_number` values present, by repo:

- anvil: 1–25, 35, 37, 42–57. **There is a gap: no anvil record carries pr_number 26 through 34.**
- mobo: 67, 85, 98–142, 144.

Field-nullity check (`files_touched`, `file_class`, `gap_seconds`), by repo:

| repo | files_touched | file_class | gap_seconds |
| --- | --- | --- | --- |
| anvil (1034 recs) | **null on all 1034** | present on all 1034 | null on all 1034 |
| mobo (616 recs) | present on all 616 | present 416 / null 200 | present 163 / null 453 |

**Stated explicitly:** `files_touched` is null on **every one of the 1034 anvil records**, and `gap_seconds` likewise. Correction to the brief's warning: `file_class` is **not** null on anvil records — it is populated on all 1034 (values on the round-3.2 web records seen here are `"ledger"`, and `"commit_metadata"` on git-derived records). It is a provenance class of the *evidence record*, not a classification of PR file paths, so it does not answer Q19.

## 2. api/pr_checks.jsonl — grimsverk-anvil #30

**No such record exists.** `pr_checks.jsonl` has 91 lines: 48 `find_best_mobo` records and 43 `grimsverk-anvil` records. The grimsverk-anvil numbers present are 1–25, 35, 37, 42–57 — the same 26–34 gap as the events file. There is no `number == 30` object, so `merged_at`, `head_sha`, and `merge_commit_sha` **could not be read from the API data**.

Review-check timing for PR #30 was therefore taken from the round-3.2 ledger prose (§4 below), not from `pr_checks.jsonl`:

| Time (UTC) | Event (per ledger F33 table, sourced "all from the API" at capture time) |
| --- | --- |
| 10:46:34 | `Review` workflow run created |
| 10:46:37 | `review` check-run starts |
| **10:46:44** | **PR #30 MERGED** by `autogrims[bot]`, merge commit `9ae8471bf3af` |
| 10:46:47 | `arm-auto-merge` completes (`success`) — after the merge |
| **10:49:15** | **`review` completes: `failure`** |

Ledger-reported required checks on `run/web`: `checks, secrets, plan, template-sync, test-the-tests, acceptance-criteria, review`.

SHAs, recovered from the git object store instead (§3):

- `merge_commit_sha` = `9ae8471bf3af687e78058d01d8f51dacb8937e13`
- `head_sha` (second parent of the merge) = `7cfc10e5cc8b0f507eb14051e39520f25b7b39a1`
- base at merge (first parent) = `dafd72ca314db39e82e0a1f6069e8050d38e93fd`
- merge author/committer date = **2026-08-20T10:46:44Z**, author `autogrims[bot] <318245778+autogrims[bot]@users.noreply.github.com>`
- subject: `Merge pull request #30 from GrimsVerk/feat/anvil-convert-batch--run-web`

## 3. Git object store — existence, reachability, and the full file list

**Both objects exist.** `git cat-file -t` returns `commit` for `9ae8471bf3af687e78058d01d8f51dacb8937e13` and for `7cfc10e5cc8b0f507eb14051e39520f25b7b39a1`.

**No ref reaches either.** `git branch -a --contains <sha>` returns empty output for both the merge commit and the head commit — no local branch, no remote-tracking branch (including `origin/run/web`, `origin/main`, `origin/chore/test-report-web`, `origin/postmortem_anvil`) contains them. They are loose/packed but unreachable from any ref in this clone.

### Full file list of the PR #30 diff — RECOVERED

`git diff-tree -r --name-status dafd72c 9ae8471` (base → merge, i.e. what the merge added to `run/web`):

| Status | Path (exact) | +/− | Classification |
| --- | --- | --- | --- |
| `A` | `src/grimsverk_anvil/cli.py` | +97 / −0 | **product / source code** — application module, non-test Python |
| `A` | `src/grimsverk_anvil/convert.py` | +29 / −0 | **product / source code** — application module, non-test Python |
| `A` | `src/grimsverk_anvil/units.py` | +35 / −0 | **product / source code** — application module, non-test Python |
| `A` | `tests/test_batch_stream.py` | +319 / −0 | **tests** |
| `M` | `docs/architecture.md` | +60 / −4 | **docs** |
| `M` | `.pr-request.json` | +1 / −1 | **scaffolding / config** — pipeline PR-request handshake file |

Totals: **6 files changed, 541 insertions(+), 5 deletions(−)** (3 product source files, 1 test file, 1 doc, 1 scaffolding file).

Content confirmation of the three `src/` files (first lines, verbatim from the merge tree):

- `src/grimsverk_anvil/cli.py` — `"""The \`anvil\` command line tool.` … "Single-shot conversion (`anvil <value> <from-unit> <to-unit>`) and batch mode (`anvil --batch`), which reads one request per line from standard input."
- `src/grimsverk_anvil/convert.py` — `"""Conversion through the category's base unit, and the R1000 result format."""`, defines `class ConversionError(Exception)` and `def convert(value: float, from_unit: str, to_unit: str) -> float`
- `src/grimsverk_anvil/units.py` — `"""The unit table: every known symbol, its category, and its factor to base."""`, defines `@dataclass(frozen=True) class Unit` with fields `symbol`, `category`, `to_base`

They are implementation modules with real bodies, not stubs.

### Head-branch commit chain (`feat/anvil-convert-batch--run-web`)

`git log 7cfc10e5cc8b0f507eb14051e39520f25b7b39a1`:

```
7cfc10e 2026-08-20T10:46:19Z Claude          Request the pull request
8ab7679 2026-08-20T10:41:34Z Claude          Split the unit table and the converter out of cli.py
91992f4 2026-08-20T10:39:39Z Claude          Merge branch 'worker/tw-acb-1' into feat/anvil-convert-batch--run-web
5efae21 2026-08-20T10:36:32Z Claude          Test the anvil batch stream blind for slice 1
5931982 2026-08-20T10:33:03Z Claude          Add anvil batch mode over a shared request path
dafd72c 2026-08-20T10:24:53Z autogrims[bot]  Merge pull request #28 from GrimsVerk/docs/oracle-plan-od-8--run-web
```

### Current contents of `origin/run/web` (for reference, no inference drawn)

`git ls-tree -r origin/run/web --name-only | grep -E '^(src|tests)/'` returns exactly three paths:

```
src/grimsverk_anvil/__init__.py
tests/conftest.py
tests/test_placeholder.py
```

None of the six PR #30 paths appear on `origin/run/web` today.

## 4. Prose evidence from the ledger / evidence copies

Source: branch `origin/chore/test-report-web`, file `test-kit/reports/web.md` (the round-3.2 evidence copy named by `source_ref` on the anvil events).

**Worker/file table (ledger §"★ ORCHESTRATE — the blind code/test split, observed live"), verbatim:**

| Worker | Role | Files | Result |
| --- | --- | --- | --- |
| `coder-acb-1` | coder | `src/grimsverk_anvil/cli.py`, `docs/architecture.md` | exit 0, +206 lines |
| `tw-acb-1` | test-writer | `tests/test_batch_stream.py` | exit 0, +319 lines |

The ledger records that assembly then failed on `ModuleNotFoundError: No module named 'grimsverk_anvil.convert'`, and that a fix was dispatched to the same branch "instructing the coder to create `units.py` and `convert.py` as the plans declare … and forbidding any edit under `tests/`". That fix corresponds to commit `8ab7679` "Split the unit table and the converter out of cli.py". This accounts for the two extra `src/` files present in the merged diff but absent from the ledger's worker table.

**F33 heading, verbatim** (also present as an events_unified record, `event_id` `web:0830`, `source_line` 2599):

> `F33 — TOP SEVERITY: PR #30 merged into `run/web` while the required `review` check was still running, and that check then FAILED`

**Round 3.4 correction C13, verbatim excerpt:**

> **What `run/web` now carries.** Merge commit **`9ae8471bf3af687e78058d01d8f51dacb8937e13`** — "Merge pull request #30 from GrimsVerk/feat/anvil-convert-batch--run-web" — is on the lane's base branch, and the required `review` check for that pull request completed at 10:49:15 with conclusion **`failure`**.

C13 also states the mechanism was ESC-79 (a shared ruleset whose target list `setup-github.sh --gate-branch run/local` replaced at 10:22:55, dropping `refs/heads/run/web`), overturning F33's own two candidate mechanisms.

**Round-3.2 summary block, verbatim excerpts:**

> **Plans landed: 3** — `anvil-convert-mvp`, `anvil-temperature`, `anvil-convert-batch`. **Code built: 1 slice** (batch slice 1), 43 tests passing, ruff and mypy clean.

> **Pull requests opened: 12. Merged: 12.** All authored by `autogrims[bot]`.

> Iteration 14 built Slice 1 of `anvil-convert-batch` on branch `feat/anvil-convert-batch--run-web`, with two workers spawned in parallel off the same commit …

**PR body, verbatim from `.pr-request.json` at the merge commit:**

> title: `Build the anvil convert-batch milestone, slice 1`
> body: "Slice 1 of docs/plans/oracle/anvil-convert-batch.md: anvil --batch converts a stream, sharing one request path with single-shot, and decodes standard input with errors=replace so an undecodable byte refuses one line instead of ending the batch (R1004). … 43 tests pass; ruff and mypy clean. Opened by the delivery driver on base run/web."

**Related events records** (all `repo: anvil`, `source_ref: origin/chore/test-report-web`, `source_path: test-kit/reports/web.md`):

- `web:0813` @ 2026-08-20T10:06:39Z — the `convert-batch` milestone plan, `slug: anvil-convert-batch`, `covers: [R6, R1003]`, BL-9 opened (line 2438)
- `web:0815` @ 2026-08-20T10:19Z — STEWARD, amended the `anvil-convert-batch` plan (line 2475)
- `web:0816` @ 2026-08-20T10:24:29Z — **ORCHESTRATE**, `SLUG=anvil-convert-batch` — "the design layer is complete enough to build" (line 2476)
- `web:0830` — F33 finding heading (line 2599)
- `web:0937` @ 2026-08-20T16:36:18Z (round `final`, `origin/run/web`) — commit `59788d2` "File BL-10 and BL-11: the batch line format the convert-batch plan needs ruled"

`postmortem/glossed/events_glossed.jsonl` contains **0** occurrences of `#30`; it added nothing beyond the reconciled file.

## 5. Source that answered it

**The git object store answered it.** The complete, exact file list came from `git diff-tree -r` / `git show --stat` on the unreachable merge commit `9ae8471bf3af687e78058d01d8f51dacb8937e13`, whose SHA was obtained from the round-3.2 ledger prose (`test-kit/reports/web.md` on `origin/chore/test-report-web`, §C13). Ranked:

1. **Primary — git object store** (`git diff-tree -r dafd72c 9ae8471`): the full 6-path diff with add/modify status and line counts. Authoritative, byte-level.
2. **Secondary — ledger prose** on `origin/chore/test-report-web` (the stated fallback): supplied the merge SHA that made (1) reachable, plus a partial worker→file mapping covering 3 of the 6 paths (`src/grimsverk_anvil/cli.py`, `docs/architecture.md`, `tests/test_batch_stream.py`).
3. **Did not answer — `postmortem/reconciled/events_unified.jsonl`**: 0 records with `pr_number == 30`; `files_touched` null on all 1034 anvil records.
4. **Did not answer — `postmortem/api/pr_checks.jsonl`**: no `grimsverk-anvil` `number == 30` record exists.

---

## Appendix — exact reproduction commands

All commands run from `/home/loke/code/GrimsVerk/grimsverk-anvil/postmortem` unless a `cd` is shown. All git commands are read-only; no branch was checked out and nothing outside `postmortem/analysis/` was modified.

### A1 — PR #30 count and field nullity in events_unified.jsonl

```bash
cd /home/loke/code/GrimsVerk/grimsverk-anvil/postmortem
python3 -c "
import json,collections
stats=collections.defaultdict(lambda: collections.Counter())
prs=collections.defaultdict(set); c=collections.Counter(); tot=0
for line in open('reconciled/events_unified.jsonl'):
    line=line.strip()
    if not line: continue
    r=json.loads(line); tot+=1; repo=r.get('repo')
    if r.get('pr_number')==30 or r.get('pr_number')=='30': c[repo]+=1
    for f in ('files_touched','file_class','gap_seconds'):
        if f not in r: stats[repo][f+':ABSENT']+=1
        elif r[f] is None: stats[repo][f+':null']+=1
        else: stats[repo][f+':present']+=1
    if r.get('pr_number') is not None: prs[repo].add(r['pr_number'])
print('total records', tot)
print('pr30 by repo', dict(c))
for k,v in stats.items(): print(k, dict(v))
for k,v in prs.items(): print(k,'pr_numbers:', sorted(v, key=str))
"
```

### A2 — pr_checks.jsonl inventory (shows #30 absent)

```bash
cd /home/loke/code/GrimsVerk/grimsverk-anvil/postmortem
wc -l api/pr_checks.jsonl
python3 -c "
import json,collections
c=collections.defaultdict(list)
for line in open('api/pr_checks.jsonl'):
    line=line.strip()
    if not line: continue
    r=json.loads(line); c[r.get('repo')].append(r.get('number'))
for k,v in c.items(): print(k, len(v), sorted(x for x in v if x is not None))
"
# targeted lookup — produces NO output:
python3 -c "
import json
for line in open('api/pr_checks.jsonl'):
    line=line.strip()
    if not line: continue
    r=json.loads(line)
    if r.get('repo')=='grimsverk-anvil' and r.get('number')==30: print(json.dumps(r,indent=2))
"
```

### A3 — prose grep over events

```bash
cd /home/loke/code/GrimsVerk/grimsverk-anvil/postmortem
grep -ci 'convert-batch' reconciled/events_unified.jsonl     # -> 6
grep -c  'PR #30'        reconciled/events_unified.jsonl     # -> 1
grep -c  '#30'           glossed/events_glossed.jsonl        # -> 0
python3 -c "
import json
for i,line in enumerate(open('reconciled/events_unified.jsonl')):
    line=line.strip()
    if not line: continue
    r=json.loads(line); blob=json.dumps(r)
    if 'convert-batch' in blob or '#30' in blob:
        print('=== line',i+1,'==='); print(json.dumps(r,indent=2))
"
```

### A4 — ledger evidence copy (round 3.2)

```bash
cd /home/loke/code/GrimsVerk/grimsverk-anvil
git ls-tree -r origin/chore/test-report-web --name-only
git show origin/chore/test-report-web:test-kit/reports/web.md | sed -n '2470,2620p'
git show origin/chore/test-report-web:test-kit/reports/web.md | sed -n '2620,2760p'
```

### A5 — git object store: existence, reachability, diff

```bash
cd /home/loke/code/GrimsVerk/grimsverk-anvil
git cat-file -t 9ae8471bf3af687e78058d01d8f51dacb8937e13     # -> commit
git cat-file -t 7cfc10e5cc8b0f507eb14051e39520f25b7b39a1     # -> commit
git log -1 --format='%H%n%P%n%an <%ae>%n%aI%n%cI%n%s' 9ae8471bf3af687e78058d01d8f51dacb8937e13
git branch -a --contains 9ae8471bf3af687e78058d01d8f51dacb8937e13   # -> empty
git branch -a --contains 7cfc10e5cc8b0f507eb14051e39520f25b7b39a1   # -> empty
git show --stat --format='' 9ae8471bf3af687e78058d01d8f51dacb8937e13
git diff-tree -r --no-commit-id --name-status \
  dafd72ca314db39e82e0a1f6069e8050d38e93fd 9ae8471bf3af687e78058d01d8f51dacb8937e13
git diff --numstat \
  dafd72ca314db39e82e0a1f6069e8050d38e93fd 9ae8471bf3af687e78058d01d8f51dacb8937e13
git log --format='%h %aI %an %s' 7cfc10e5cc8b0f507eb14051e39520f25b7b39a1 -6
git show 9ae8471bf3af687e78058d01d8f51dacb8937e13:src/grimsverk_anvil/cli.py     | head -12
git show 9ae8471bf3af687e78058d01d8f51dacb8937e13:src/grimsverk_anvil/convert.py | head -12
git show 9ae8471bf3af687e78058d01d8f51dacb8937e13:src/grimsverk_anvil/units.py   | head -12
git show 9ae8471bf3af687e78058d01d8f51dacb8937e13:.pr-request.json
git ls-tree -r origin/run/web --name-only | grep -E '^(src|tests)/'
```
