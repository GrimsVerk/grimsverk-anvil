# Resume audit — opus_5_medium

MODEL: Claude Opus 5 (`claude-opus-5`)
EFFORT: medium
SLUG: `opus_5_medium`

These match `state.json` exactly (`model`, `effort`, `slug`). No setting changed across
the restart.

Audited: filesystem first, `state.json` second. Where they disagreed, the filesystem won.

## Complete — reused as-is, not rebuilt

| File | Size | Verdict |
|---|---|---|
| `grounding.md` | 25862 b, 349 lines | Complete. **Reused verbatim.** Not rebuilt, not extended. All four parts present (anvil yardstick, mobo yardstick, oracle charter CH-1..CH-6, "what this does not contain"). Every reader in this arm — before and after the restart — measures against this same frozen file. |
| `inventory.md` | 14952 b, 204 lines | Complete. Totals table, per-ruling table for all 37 rulings, worker-log tables, review-artifact table, known-holes section. Reused. |
| `spawn-interface.md` | 5827 b | Complete. Reports the spawn script pins both model and effort, and records why this arm calls the engine directly instead (the script creates a git worktree and branch, which this brief forbids). Reused. |
| `corpus/` | 596 K | Complete. 3 ruling ledgers, 3 backlogs, 3 escape ledgers, 36 worker logs, 42 review artifact sets. Reused. |
| `prompts/S1.txt … S7.txt` | 1.35 M total | Complete, all 7 present. Reused. |

## Truncated

`readers/S5__reader-a.md` — 14932 bytes. Header line correct. Contains four of five
rulings: `OD-1`, `OD-2`, `OD-3`, `OD-4`. The last entry (`OD-4`) is itself complete —
it ends on a well-formed `**quote**` field — so the file was cut cleanly between
rulings, not mid-sentence. **`OD-5` is missing.**

The previous session's runner reported `rc=1` for this reader. Its working directory
under the session scratchpad no longer exists, so `stderr.txt` cannot be read and the
exit code cannot be explained from evidence. The file content is consistent with the
reader being killed after its fourth append — which is exactly the failure mode RULE 4
was written to survive: four assessments were kept, not zero.

**Action:** keep the file. Do not re-run `OD-1..OD-4`. Dispatch one reader for `OD-5`
only, writing to `readers/S5__reader-a-cont.md`.

## Missing entirely

Thirteen readers have no output at all:

| Shard | Corpus | Rulings | reader-a | reader-b |
|---|---|---|---|---|
| S1 | mobo | OD-1 … OD-6 | missing | missing |
| S2 | mobo | OD-7 … OD-12 | missing | missing |
| S3 | mobo | OD-13 … OD-17 | missing | missing |
| S4 | mobo | OD-18 … OD-22 | missing | missing |
| S5 | anvil-local | OD-1 … OD-5 | **truncated** (OD-5 outstanding) | missing |
| S6 | anvil-web | OD-1 … OD-5 | missing | missing |
| S7 | anvil-web | OD-6 … OD-10 | missing | missing |

Phase C is untouched: `assessments.md`, `disagreements.md`, `findings.md` do not exist.

## What will be re-dispatched

Fourteen dispatches, six concurrent:

- 13 full readers — S1 a/b, S2 a/b, S3 a/b, S4 a/b, S5 b, S6 a/b, S7 a/b
- 1 continuation reader — S5 reader-a, `OD-5` only, into `S5__reader-a-cont.md`

Nothing already complete is re-run. Every dispatch is `claude-opus-5` at effort
`medium`, the same setting the killed session used. Each reader runs in an isolated
empty working directory with only `Write`, `Edit` and `Read`, so no reader can reach
another reader's output or any other shard.

## Yardstick continuity

`grounding.md` was **reused, not rebuilt**. Readers before and after the restart
measured against the identical yardstick. There is no continuity break to declare.

---

## Outcome of the resume (appended after the run)

**First re-dispatch attempt failed for 12 of 14 readers.** Every one exited `126`.
Cause, confirmed by inspection: the runner passed the prompt as a single command-line
argument, and Linux caps one argument at `MAX_ARG_STRLEN` = 128 KB. Ten of the twelve
prompt files exceed that (S1 229 KB … S7 148 KB); only `S5.txt` (125 KB) and
`S5-cont.txt` (126 KB) fit, and those two are exactly the two that ran. This is very
likely the same cause as the killed session's unexplained `rc=1` on `S5__reader-a` —
though that session's working directory no longer exists, so it cannot be confirmed.

**Fix:** the prompt is now piped to `claude -p` on stdin. Verified live with a probe
before re-dispatch. Model and effort unchanged: `claude-opus-5`, effort `medium`.

**Second dispatch: all 12 returned `rc=0` with a real `assessments.md` file** (not a
stdout fallback). Combined with the two that already succeeded, the arm holds
**74 assessments over 37 rulings — every shard read twice, no gaps.**

| shard | reader-a | reader-b |
|---|---|---|
| S1 | done (19858 b) | done (21556 b) |
| S2 | done (17137 b) | done (16838 b) |
| S3 | done (19607 b) | done (17851 b) |
| S4 | done (18326 b) | done (17961 b) |
| S5 | done, split: `S5__reader-a.md` (OD-1..OD-4) + `S5__reader-a-cont.md` (OD-5) | done (18455 b) |
| S6 | done (14170 b) | done (14781 b) |
| S7 | done (15414 b) | done (19957 b) |

`grounding.md` was **reused, never rebuilt**. Readers before and after the restart
measured against the identical yardstick. No continuity break.

Phase C complete: `assessments.md`, `disagreements.md`, `findings.md`. No shard is
incomplete.
