# Resume audit — opus_5_high

**MODEL:** Claude Opus 5 (`claude-opus-5`)
**EFFORT:** high
**SLUG:** `opus_5_high`

Confirmed against `state.json` on disk: `"model": "Claude Opus 5 (claude-opus-5)"`, `"effort": "high"`, `"slug": "opus_5_high"`. The resumed session runs at the same setting. No mixing.

Written before any dispatch.

## What is on disk

| Path | Status | Evidence |
|---|---|---|
| `grounding.md` | COMPLETE — 21708 bytes, 270 lines, ends with Part 4 (the deliberate gaps) | present, well-formed |
| `inventory.md` | COMPLETE — 20161 bytes, 317 lines, all tables populated | present, well-formed |
| `spawn-interface.md` | COMPLETE — 6309 bytes | present |
| `state.json` | PRESENT — Phase A all `done`; all 14 readers `pending`; Phase C all `pending` | present |
| `readers/` | EMPTY — zero files | directory exists, `ls` returns nothing |
| `assessments.md` | MISSING | — |
| `disagreements.md` | MISSING | — |
| `findings.md` | MISSING | — |

## What the previous session lost

The previous session was killed **after** Phase A was written and committed to disk, and **before** any reader was dispatched. `state.json` and the filesystem agree exactly: no step is marked `running`, no reader file exists, nothing is truncated. There is no partial reader work to preserve and no `-cont.md` split is needed.

Separately, the session's scratchpad (`/tmp/claude-1000/.../scratchpad/`) was wiped. It held the extracted corpus, the 37 per-ruling files, the seven prompt packs, and the reader-brief text — all *derived* artifacts, all rebuildable verbatim from git. No arm output was in it. It is being rebuilt with the same `git -C <repo> show` commands recorded in `inventory.md`.

## What is reused, unchanged

- **`grounding.md` — REUSED EXACTLY.** Not rebuilt, not extended, not edited. Every reader in this arm — there are none before the restart — measures against this one file. Because zero readers ran before the kill, there is no yardstick split: all 14 readers in this arm use the identical frozen `grounding.md`.
- **`inventory.md` — REUSED.** Present and complete.
- **`spawn-interface.md` — REUSED.** Its A3 conclusion stands: `spawn-worker.sh` can pin both model and effort (verified with `--print-command`), so no STOP condition applies; but it creates branches and worktrees that the hard boundary forbids, so readers are dispatched with the identical engine command directly (`claude -p --model claude-opus-5 --effort high`).
- **The 7-shard split in `state.json` — REUSED.** 4–6 rulings each, within the 6–8 rule.

## What is re-dispatched

**All 14 readers** — two per shard, none has run:

| Shard | Rulings | Readers to dispatch |
|---|---|---|
| `SH1-mobo-OD1-6` | 6 | a, b |
| `SH2-mobo-OD7-12` | 6 | a, b |
| `SH3-mobo-OD13-18` | 6 | a, b |
| `SH4-mobo-OD19-22` | 4 | a, b |
| `SH5-anvil-local-OD1-5` | 5 | a, b |
| `SH6-anvil-web-OD1-5` | 5 | a, b |
| `SH7-anvil-web-OD6-10` | 5 | a, b |
| **Total** | **37** | **14** |

Each as Claude Opus 5 at effort high, up to 6 concurrent, stdout captured straight to `readers/<shard-id>__reader-<a|b>.md` as it returns. Readers are instructed to emit each ruling's assessment as they finish it. `state.json` is rewritten after every reader completes.
