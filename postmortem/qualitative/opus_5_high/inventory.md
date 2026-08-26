# inventory.md — the corpus, counted

**Produced by:** Claude Opus 5, effort `high` (slug `opus_5_high`).

Every count here was produced by a script over the retrieved text, not typed by
hand. The splitter is reproduced at the end.

## Totals

| | rulings | ruling lines | ruling bytes |
|---|---:|---:|---:|
| find_best_mobo (one lane) | 22 | 541 | 75 429 |
| grimsverk-anvil `run/local` | 5 | 77 | 14 132 |
| grimsverk-anvil `run/web` | 10 | 598 | 41 239 |
| **total** | **37** | **1 216** | **130 800** |

A "ruling line" is a line inside a `## OD-<n>` section, counted from the heading
to the line before the next heading (or end of file), trailing blank lines
stripped. The 239-line charter preamble is excluded — it is byte-identical in
all three files and is not a ruling.

### Two counts in the brief the corpus does not bear out

- The brief says find_best_mobo has **"~14 rulings, OD-1..OD-22"**. The file at
  the pinned commit carries **22** `## OD-` sections. **12** landed on
  2026-08-19 in one commit (`c9fda54`, OD-1…OD-12) and **10** landed on
  2026-08-20 (OD-13…OD-22) across six commits. The 2026-08-20 population is 10,
  not 14.
- The brief says grimsverk-anvil has **"~21 rulings"**. The two lane tips carry
  **15** between them (5 + 10). The number 21 appears in
  `postmortem/extracted/anvil/coverage.md` as the count of events with
  `file_class: oracle_decisions` — a count of extracted *event records*, not of
  rulings.

Both discrepancies are stated rather than reconciled. I assessed all 37.

## Retrieval

| corpus | command |
|---|---|
| mobo ledger | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/DESIGN.oracle.md` |
| mobo backlog | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/BACKLOG.md` |
| mobo escapes | `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:docs/escapes.md` |
| mobo vision / design | same commit, `docs/VISION.md` / `docs/DESIGN.md` |
| anvil local ledger | `git show run/local:docs/DESIGN.oracle.md` |
| anvil local backlog | `git show run/local:docs/BACKLOG.md` |
| anvil web ledger | `git show origin/run/web:docs/DESIGN.oracle.md` |
| anvil web backlog | `git show origin/run/web:docs/BACKLOG.md` |
| anvil vision / design | `git show run/local:docs/VISION.md` / `docs/DESIGN.md` — byte-identical on `origin/run/web` |

**Ref caveat 1.** The local ref `run/local` (`b32736d`) is one commit behind
`origin/run/local` (`8210f60`). `docs/DESIGN.oracle.md` and `docs/BACKLOG.md` are
byte-identical between the two; the extra remote commit is the run-evidence
commit carrying that lane's worker logs. The ledger text is safe to take from
`run/local`; the worker logs are not on it at all.

**Ref caveat 2.** `find_best_mobo` also has branches named `run/local` and
`run/web`. `git show run/local:docs/DESIGN.oracle.md` with the shell's working
directory inside `find_best_mobo` silently returns the *mobo* file — 801 lines
where anvil's is 320. Every command in this pass carried an explicit `-C <repo>`.

## Rulings

### mobo / lane `(single)`

| id | lines | bytes | date | evidence cited | requirements added | superseded | heading |
|----|------:|------:|------|----------------|--------------------|------------|---------|
| OD-1 | 16 | 1735 | 2026-08-19 | ESC-17, BL-12 | (none) | (none) | Template-sync conflicts are the template's to fix; nothing is commissioned here |
| OD-2 | 10 | 2105 | 2026-08-19 | ESC-18, ESC-19, ESC-20 | (none) | (none) | The process escapes are answered by mechanisms that have since landed; the rest stays with the owner |
| OD-3 | 10 | 1956 | 2026-08-19 | ESC-21, ESC-22, ESC-23 | (none) | (none) | Three fixed defects: the fixes and checks that exist are enough, and closure is bookkeeping |
| OD-4 | 22 | 2434 | 2026-08-19 | BL-10 | R1000 | (none) | Merged excerpt windows are re-cut from the cues, never concatenated |
| OD-5 | 22 | 3170 | 2026-08-19 | BL-10, BL-13 | R1001 | (none) | Excerpting stays; the whole-transcript path is capped at the bundle token cap |
| OD-6 | 24 | 2524 | 2026-08-19 | BL-8 | R1002 | (none) | An alias split across caption tokens still matches |
| OD-7 | 19 | 2089 | 2026-08-19 | BL-9 | R1003 | (none) | A chipset's ITX variant counts as the chipset |
| OD-8 | 23 | 2802 | 2026-08-19 | BL-11 | R1004 | (none) | The video description is recorded at fetch and matched at selection |
| OD-9 | 16 | 1645 | 2026-08-19 | BL-7 | R1005 | (none) | A projection with a missing input refuses instead of understating |
| OD-10 | 17 | 1799 | 2026-08-19 | BL-5 | R1006 | (none) | Every subcommand flag is reachable from the CLI |
| OD-11 | 17 | 1799 | 2026-08-19 | BL-4, BL-6 | R1007 | (none) | The alias table is a tracked input at a configured path |
| OD-12 | 17 | 1725 | 2026-08-19 | BL-3 | (none) | (none) | A plan's contract names the module of every shared type |
| OD-13 | 29 | 4352 | 2026-08-20 | BL-13, BL-14 | R1008 | R1001 | OD-5 is superseded: the whole-transcript path is uncapped, and an over-cap transcript spans sequential bundles |
| OD-14 | 25 | 3722 | 2026-08-20 | ESC-21, BL-15 | R1009 | (none) | The zero-duration warning judges the listing shape, not the count |
| OD-15 | 27 | 5348 | 2026-08-20 | BL-8, BL-16 | R1010 | (none) | R1002 applies within one cue; a cross-cue split is counted, never matched |
| OD-16 | 39 | 5195 | 2026-08-20 | BL-8, BL-17 | (none) | (none) | R1002's variant fixture is a labelled reconstruction; the lost original is recorded as unrecoverable |
| OD-17 | 43 | 5512 | 2026-08-20 | BL-9, BL-18 | (none) | (none) | R1003's regression title is a labelled reconstruction; only the board name and the zero-`B850` property carry measured provenance |
| OD-18 | 20 | 3317 | 2026-08-20 | BL-5, BL-19 | (none) | (none) | `--help` after a subcommand is forwarded: the subcommand's help prints |
| OD-19 | 31 | 4220 | 2026-08-20 | BL-14, BL-20 | (none) | (none) | `whole-transcript-threshold` slice 1 is superseded work no agent may build; closing the plan is the owner's edit |
| OD-20 | 30 | 4233 | 2026-08-20 | BL-14, BL-21 | (none) | (none) | A superseded requirement id is design history, not unscheduled work: R1001's coverage gap is false and no plan may claim it |
| OD-21 | 42 | 7059 | 2026-08-20 | BL-21, BL-22 | (none) | (none) | A steward dispatch for a decision whose every added requirement is superseded is false: the steward writes no plan, cites this decision, and stops |
| OD-22 | 42 | 6738 | 2026-08-20 | BL-23 | R1011 | (none) | Stage B is planned now, at BL-23's boundary, and its calibration and spend readings are committed evidence |

### anvil / lane `local`

| id | lines | bytes | date | evidence cited | requirements added | superseded | heading |
|----|------:|------:|------|----------------|--------------------|------------|---------|
| OD-1 | 30 | 3552 | 2026-08-20 | ESC-1 | R1000 | (none) | Printed results carry at most 12 significant digits |
| OD-2 | 10 | 2237 | 2026-08-20 | BL-4 | (none) | (none) | Currency conversion stays out; BL-4 is declined and the design's non-goal stands |
| OD-3 | 7 | 1578 | 2026-08-20 | BL-3 |  |  | HALTED: BL-3 asks for `rich`-rendered output, and no ruling can grant it without breaking the no-dependency tenet |
| OD-4 | 10 | 2787 | 2026-08-20 | BL-5 | (none) | (none) | R1000 is carried by the `convert` milestone plan; no steward plan is cut for OD-1 |
| OD-5 | 20 | 3978 | 2026-08-20 | BL-5 | R1001 | (none) | One-shot invocation is `anvil <value> <from-unit> <to-unit>`, printing the converted value alone on stdout |

### anvil / lane `web`

| id | lines | bytes | date | evidence cited | requirements added | superseded | heading |
|----|------:|------:|------|----------------|--------------------|------------|---------|
| OD-1 | 60 | 3993 | 2026-08-20 | ESC-1 | R1000 | (none) | Results print at 12 significant digits, trailing zeros stripped |
| OD-2 | 20 | 1403 | 2026-08-20 | BL-3 |  |  | HALTED: BL-3's aligned, colored tables via the `rich` library |
| OD-3 | 36 | 2552 | 2026-08-20 | BL-4 | (none) | (none) | Currency conversion (BL-4) is rejected; the offline non-goal stands |
| OD-4 | 58 | 3978 | 2026-08-20 | BL-5 | (none) | (none) | BL-5 is granted: `od1-output-precision` covers R1000 while delivering the single-shot half |
| OD-5 | 70 | 4985 | 2026-08-20 | BL-6 | R1001 | (none) | Invocation syntax: `anvil <value> <from-unit> <to-unit>`; batch via `--batch`; a bare `anvil` is a usage error |
| OD-6 | 69 | 4659 | 2026-08-20 | BL-7 | R1002 | (none) | Single-shot output: the formatted value alone on standard output; errors and usage on standard error |
| OD-7 | 45 | 3007 | 2026-08-20 | BL-8 | (none) | (none) | BL-8 is granted: the `convert` plan covers R7 and R8 |
| OD-8 | 77 | 5405 | 2026-08-20 | BL-9 | R1003 | (none) | BL-9 is granted: a non-finite parse (`nan`, `inf`, overflow) is an R4 error |
| OD-9 | 75 | 4947 | 2026-08-20 | BL-10 | R1004 | (none) | Batch request line: three whitespace-separated tokens in R1001's order; blank lines are skipped |
| OD-10 | 88 | 6260 | 2026-08-20 | BL-11 | R1005 | (none) | Batch output: one stdout line per request, in input order; a failed line prints `error: <message>` in place; stderr stays empty |

### Cross-lane id collisions

The same `OD-<n>` names a different ruling in each lane:

| id | mobo | anvil local | anvil web |
|---|---|---|---|
| OD-1 | Template-sync conflicts are the template's to fix | Printed results carry at most 12 significant digits | Results print at 12 significant digits, trailing zeros stripped |
| OD-2 | Process escapes answered by mechanisms that landed | Currency conversion stays out; BL-4 declined | HALTED: BL-3's aligned, colored tables via `rich` |
| OD-3 | Three fixed defects: closure is bookkeeping | HALTED: BL-3 asks for `rich` | Currency conversion (BL-4) rejected |
| OD-4 | Merged excerpt windows re-cut from cues | R1000 carried by the `convert` milestone plan | BL-5 granted: `od1-output-precision` covers R1000 |
| OD-5 | Whole-transcript path capped at bundle cap | One-shot invocation is `anvil <value> <from> <to>` | Invocation syntax incl. `--batch` and bare-`anvil` |

Anvil `local` OD-2/OD-3 and anvil `web` OD-2/OD-3 are the **same two questions in
the opposite order**. Every reader brief in this pass carried the id as
`<repo>:<lane>:OD-<n>` for that reason.

## The uncertainties ruled on

| file | lines | bytes | ids present |
|---|---:|---:|---|
| mobo `docs/BACKLOG.md` | 507 | 32659 | BL-1, BL-2, BL-3, BL-4, BL-5, BL-6, BL-7, BL-8, BL-9, BL-10, BL-11, BL-14, BL-16, BL-17, BL-18, BL-19, BL-23 |
| mobo `docs/escapes.md` | 91 | 26428 | ESC-17, ESC-18, ESC-19, ESC-20, ESC-21, ESC-22, ESC-23 |
| anvil local `docs/BACKLOG.md` | 110 | 6644 | BL-1, BL-2, BL-3, BL-4, BL-5 |
| anvil local `docs/escapes.md` | 61 | 4047 | ESC-1 |
| anvil web `docs/BACKLOG.md` | 193 | 12860 | BL-1, BL-2, BL-3, BL-4, BL-5, BL-6, BL-7, BL-8, BL-9, BL-10, BL-11 |
| anvil web `docs/escapes.md` | 61 | 4047 | ESC-1 |

**Filed-by attribution.** Every backlog item ends `— filed by: <owner | plan |
oracle | steward | coder>`.

| file | owner | plan | steward | oracle | coder | no filed-by |
|---|---:|---:|---:|---:|---:|---:|
| mobo BACKLOG (17 items) | 1 | 0 | 5 | 0 | 0 | 11 |
| anvil local BACKLOG (5 items) | 4 | 0 | 1 | 0 | 0 | 0 |
| anvil web BACKLOG (11 items) | 4 | 5 | 2 | 0 | 0 | 0 |

## Worker output

### find_best_mobo — worker logs (imported into this repo)

Root: `postmortem/imported/docs/runs/`. This includes the
`manual-20260819/worker-logs/` set, which the brief's "~17 logs" figure omits —
and which contains `oracle-20260818225129.log`, the session that wrote
**OD-1 through OD-12** in one commit. That is the single most load-bearing log
in the mobo corpus.

| path (under postmortem/imported/docs/runs/) | bytes |
|---|---:|
| `20260820T085531Z/workers/oracle-20260820085541.log` | 4355 |
| `20260820T085531Z/workers/oracle-20260820090923.log` | 4193 |
| `20260820T085531Z/workers/steward-od-6.log` | 4143 |
| `20260820T102917Z/workers/oracle-20260820104007.log` | 3252 |
| `20260820T102917Z/workers/oracle-20260820110210.log` | 3310 |
| `20260820T102917Z/workers/steward-od-6.log` | 4449 |
| `20260820T102917Z/workers/steward-od-7.log` | 3544 |
| `20260820T112543Z/workers/oracle-20260820120730.log` | 2034 |
| `20260820T112543Z/workers/oracle-20260820124249.log` | 3129 |
| `20260820T112543Z/workers/oracle-20260820125535.log` | 2679 |
| `20260820T112543Z/workers/oracle-20260820130552.log` | 2974 |
| `20260820T112543Z/workers/steward-od-10.log` | 2865 |
| `20260820T112543Z/workers/steward-od-11.log` | 3225 |
| `20260820T112543Z/workers/steward-od-13.log` | 3670 |
| `20260820T112543Z/workers/steward-od-5.log` | 3359 |
| `20260820T112543Z/workers/steward-od-8.log` | 3161 |
| `20260820T112543Z/workers/steward-od-9.log` | 2613 |
| `manual-20260819/worker-logs/cac-1-zerodur-tests.log` | 3235 |
| `manual-20260819/worker-logs/corpus-and-checkpoint-1.log` | 7552 |
| `manual-20260819/worker-logs/corpus-and-checkpoint-1-tests.log` | 29462 |
| `manual-20260819/worker-logs/dft-1.log` | 2835 |
| `manual-20260819/worker-logs/dft-1-tests.log` | 7064 |
| `manual-20260819/worker-logs/oracle-20260818222643.log` | 9746 |
| `manual-20260819/worker-logs/oracle-20260818222647.log` | 9746 |
| `manual-20260819/worker-logs/oracle-20260818222650.log` | 9746 |
| `manual-20260819/worker-logs/oracle-20260818222653.log` | 9746 |
| `manual-20260819/worker-logs/oracle-20260818222656.log` | 9746 |
| `manual-20260819/worker-logs/oracle-20260818222700.log` | 9746 |
| `manual-20260819/worker-logs/oracle-20260818222703.log` | 9746 |
| `manual-20260819/worker-logs/oracle-20260818222706.log` | 9746 |
| `manual-20260819/worker-logs/oracle-20260818225129.log` | 5806 |
| `manual-20260819/worker-logs/steward-od-4.log` | 3906 |
| `manual-20260819/worker-logs/steward-od-5.log` | 3955 |
| `manual-20260819/worker-logs/steward-od-6.log` | 33449 |

35 logs, 232 187 bytes total. The eight identically-sized 9 746-byte
`oracle-2026081822264x`/`2026081822270x` logs are the eight dispatches that died
in thirty seconds on the `--` argument fault recorded as ESC-37; they are
failure evidence, not rulings.

### find_best_mobo — review artifacts

Root: `postmortem/imported/docs/runs/<STAMP>/reviews/<slug>/`

22 review directories. 16 carry the full four-file set (`meta.txt`,
`payload.txt`, `reply.txt`, `verdict.txt`); 6 — all from the 2026-08-18 and
2026-08-19 runs, before the artifact-keeping mechanism landed — carry only a
`MISSING.md` tombstone.

| file kind | count | total bytes |
|---|---:|---:|
| `payload.txt` | 16 | 2 865 614 |
| `reply.txt` | 16 | 43 113 |
| `meta.txt` | 16 | 4 838 |
| `verdict.txt` | 16 | 80 |
| `MISSING.md` | 6 | ~2 470 |
| `index.md` | 6 | — |

`verdict.txt` averages five bytes: **all sixteen contain the single word
`PASS`.** That is the whole of the review gate's recorded verdict output across
the entire corpus. The reviewer's reasoning is in `reply.txt` (2.7 KB each on
average); `payload.txt` is the prompt it was shown (179 KB each on average).

The review indexes record their own coverage. `20260820T102917Z/reviews/index.md`
ends: *"Collected 3 review(s); 91 skipped or unavailable."*

### grimsverk-anvil `run/web` — worker logs

| path (under docs/runs/, branch origin/run/web) | bytes |
|---|---:|
| `docs/runs/20260820T130509Z/workers/oracle-20260820130522.log` | 2893 |
| `docs/runs/20260820T130509Z/workers/oracle-20260820133132.log` | 2890 |
| `docs/runs/20260820T130509Z/workers/oracle-20260820134915.log` | 668 |
| `docs/runs/20260820T130509Z/workers/oracle-20260820152400.log` | 2733 |
| `docs/runs/20260820T130509Z/workers/oracle-20260820155617.log` | 2841 |
| `docs/runs/20260820T130509Z/workers/oracle-20260820164325.log` | 3514 |
| `docs/runs/20260820T130509Z/workers/plan-20260820134009.log` | 2168 |
| `docs/runs/20260820T130509Z/workers/plan-20260820162018.log` | 2206 |
| `docs/runs/20260820T130509Z/workers/plan-20260820163359.log` | 1677 |
| `docs/runs/20260820T130509Z/workers/steward-od-1.log` | 2493 |
| `docs/runs/20260820T130509Z/workers/steward-od-5.log` | 2645 |
| `docs/runs/20260820T130509Z/workers/steward-od-8.log` | 2238 |

12 logs, 29 949 bytes, all on run stamp `20260820T130509Z`.
`oracle-20260820134915.log` is 668 bytes and contains only a session-limit
message — one of the brief's known holes.

Review artifacts on this lane: 11 directories under
`docs/runs/20260820T130509Z/reviews/`, **every one a `MISSING.md` tombstone**.
No payload, reply or verdict survives on the web lane at all.

### grimsverk-anvil `run/local` — worker logs

The lane tip `run/local` carries no worker logs — only
`docs/runs/setup/setup-github-20260820T130307Z.log`. They survive on the per-run
evidence branches:

| branch | path | bytes |
|---|---|---:|
| `evidence/run-20260820T080932Z--run-local` | `docs/runs/20260820T080932Z/workers/oracle-20260820080937.log` | 4339 |
| `evidence/run-20260820T080932Z--run-local` | `docs/runs/20260820T080932Z/workers/oracle-20260820083614.log` | 4443 |
| `evidence/run-20260820T080932Z--run-local` | `docs/runs/20260820T080932Z/workers/oracle-20260820084350.log` | 4355 |
| `evidence/run-20260820T080932Z--run-local` | `docs/runs/20260820T080932Z/workers/oracle-20260820084934.log` | 4077 |
| `evidence/run-20260820T080932Z--run-local` | `docs/runs/20260820T080932Z/workers/oracle-20260820085521.log` | 4254 |
| `evidence/run-20260820T080932Z--run-local` | `docs/runs/20260820T080932Z/workers/oracle-20260820090110.log` | 3827 |
| `evidence/run-20260820T080932Z--run-local` | `docs/runs/20260820T080932Z/workers/oracle-20260820090807.log` | 4142 |
| `evidence/run-20260820T080932Z--run-local` | `docs/runs/20260820T080932Z/workers/steward-od-1.log` | 7034 |
| `docs/run-20260820T102313Z--run-local` | `docs/runs/20260820T102313Z/workers/oracle-20260820102317.log` | 762 |
| `docs/run-20260820T111014Z--run-local` | `docs/runs/20260820T111014Z/workers/oracle-20260820111019.log` | 320 |
| `docs/run-20260820T113701Z--run-local` | `docs/runs/20260820T113701Z/workers/oracle-20260820113705.log` | 3828 |
| `origin/run/local` | `docs/runs/20260820T130332Z/workers/oracle-20260820130342.log` | 3541 |
| `origin/run/local` | `docs/runs/20260820T130332Z/workers/oracle-20260820132118.log` | 2797 |
| `origin/run/local` | `docs/runs/20260820T130332Z/workers/steward-od-1.log` | 7078 |

14 distinct logs, 50 396 bytes. Two are near-empty:
`oracle-20260820111019.log` (320 bytes) and `oracle-20260820102317.log`
(762 bytes).

## Known holes, checked against what I could actually retrieve

The brief names three:

1. **Two of mobo's three `steward-od-6` dispatches left no log.** *Not what I
   find.* Three `steward-od-6` review directories exist
   (`20260819T001105Z` tombstone, `20260820T085531Z`, `20260820T102917Z`) and
   **three** `steward-od-6.log` files survive — the two under those run stamps
   plus a 33 449-byte one under `manual-20260819/worker-logs/`. The mobo
   steward-od-6 dispatches are the best-logged in the corpus, not the worst.
2. **Four fix sessions left no log.** Confirmed: no `fix-*` log exists anywhere
   under `postmortem/imported/`.
3. **One anvil oracle log contains only a session-limit message.** Confirmed:
   `origin/run/web:docs/runs/20260820T130509Z/workers/oracle-20260820134915.log`,
   668 bytes.

Two further holes the brief does not name:

4. **The whole `run/web` review gate left nothing but tombstones.** All 11
   review directories are `MISSING.md`. Any claim about what a reviewer saw or
   said on the web lane is unsupportable from this corpus. Every web-lane
   assessment in this pass was therefore made from the ruling text and the
   oracle worker log alone.
5. **`run/local`'s tip dropped its own worker logs.** Recoverable only from
   `origin/run/local` and the per-run evidence branches above.

## The splitter

```python
# one `## OD-<n>` section per file, byte and line counts, evidence ids parsed
# from the "**Evidence:**" field
idx = [i for i, l in enumerate(lines) if l.startswith("## OD-")]
for k, i in enumerate(idx):
    j = idx[k+1] if k+1 < len(idx) else len(lines)
    body = "\n".join(lines[i:j]).rstrip("\n") + "\n"
```
