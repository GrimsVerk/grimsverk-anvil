# Resume audit — opus_5_xhigh

Written at the start of the resumed session, before anything was dispatched.

## Run configuration confirmed

`state.json` records `model: claude-opus-5`, `effort: xhigh`, `slug: opus_5_xhigh`.
The resumed session runs as Claude Opus 5 at effort xhigh. The values match; the
arm continues at the same setting. Repo `/home/loke/code/GrimsVerk/grimsverk-anvil`,
branch `postmortem_anvil`, HEAD `32b9709` at audit time.

## What is complete on disk

| file | bytes | verdict |
| --- | --- | --- |
| `grounding.md` | 26192 | present, complete (ends with §6 standing facts). REUSED EXACTLY — not rebuilt, not extended. |
| `inventory.md` | 24316 | present, complete (37 rulings tabulated, §5 shard plan present). REUSED. |
| `spawn-interface.md` | 6091 | present, complete. REUSED. |
| `state.json` | 2176 | present but STALE — records all 14 readers as `pending`, which the filesystem contradicts. |

grounding.md was reused exactly as the killed session froze it. Every reader in
this arm, before and after the restart, measures against the same yardstick.

## What the readers actually produced

The killed session dispatched all 14 readers at 2026-08-26T20:39. Eight died
instantly with `rc=126` — `/usr/bin/timeout: Argument list too long`, because the
M-shard prompts (152–163 KB) exceed the Linux `MAX_ARG_STRLEN` cap of ~128 KB on a
single argv element. The remaining six launched and were then killed by the
session quota limit partway through their first ruling.

| reader | bytes | rulings assessed | verdict |
| --- | --- | --- | --- |
| M1 reader-a | 442 | 0 | header only — dispatch failed (rc=126) |
| M1 reader-b | 442 | 0 | header only — dispatch failed (rc=126) |
| M2 reader-a | 443 | 0 | header only — dispatch failed (rc=126) |
| M2 reader-b | 443 | 0 | header only — dispatch failed (rc=126) |
| M3 reader-a | 444 | 0 | header only — dispatch failed (rc=126) |
| M3 reader-b | 444 | 0 | header only — dispatch failed (rc=126) |
| M4 reader-a | 444 | 0 | header only — dispatch failed (rc=126) |
| M4 reader-b | 444 | 0 | header only — dispatch failed (rc=126) |
| L1 reader-a | 453 | 0 | header only — launched, killed before writing |
| L1 reader-b | 5065 | 1 (OD-1) | TRUNCATED — OD-1 complete through all eight fields; OD-2..OD-5 missing |
| W1 reader-a | 451 | 0 | header only — launched, killed before writing |
| W1 reader-b | 451 | 0 | header only — launched, killed before writing |
| W2 reader-a | 452 | 0 | header only — launched, killed before writing |
| W2 reader-b | 4789 | 1 (OD-6) | TRUNCATED — OD-6 complete through all eight fields; OD-7..OD-10 missing |

Phase C outputs `assessments.md`, `disagreements.md`, `findings.md`: all absent.

## What was lost and must be rebuilt

The session scratchpad
(`/tmp/claude-1000/.../97dfdc63-1239-445e-b463-b083c0a0daec/scratchpad/`) is empty.
The extracted corpus, the seven shard packets, the reader-brief copy, the runner
scripts and the dispatch logs are all gone. These are derived artifacts only —
every one of them is regenerated mechanically from the git ledgers and from
`grounding.md`, so nothing that a reader measures against is affected.

## What I intend to re-dispatch

Twelve full readers and two continuation readers, all Claude Opus 5 at xhigh:

- **Full (12):** M1 a+b, M2 a+b, M3 a+b, M4 a+b, L1 a, W1 a+b, W2 a.
  These files contain nothing but their header; the header is overwritten.
- **Continuation (2):**
  - `L1__reader-b-cont.md` — OD-2, OD-3, OD-4, OD-5 only. `L1__reader-b.md` is kept
    intact; its OD-1 assessment is not re-run.
  - `W2__reader-b-cont.md` — OD-7, OD-8, OD-9, OD-10 only. `W2__reader-b.md` is kept
    intact; its OD-6 assessment is not re-run.

No reader whose output is complete is re-run. No shard is re-sharded; the seven
shards of the frozen plan in `inventory.md` §5 stand unchanged.

## Fix applied to the dispatch mechanism

The prompt is delivered to `claude -p` on **standard input** rather than as an argv
element. That removes the 128 KB per-argument cap that killed the eight M-shard
readers. Concurrency stays at six.
