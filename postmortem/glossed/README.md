# postmortem/glossed/ — pass two: glossing

**This directory is pass-two output only.** Pass one (reconciliation) lives in
`postmortem/` root files (`events_unified.jsonl`, `mapping.md`, `conflicts.md`,
`idmap_mobo.md`, `README.md`, `reconcile.py`, `unmapped.jsonl`). Nothing in
this directory modifies pass-one output; the event skeleton is immutable and
pass two only adds fields.

- **Pass:** two — human-legible gloss over the reconciled event skeleton.
- **Date:** 2026-08-26.
- **Input consumed:** `postmortem/events_unified.jsonl` (1650 records; at
  gloss time the reconcile pass had written to the `postmortem/` root).
  *(Location note, 2026-08-26: that file has since moved to
  `postmortem/reconciled/events_unified.jsonl`, and the scripts under
  `glossed/work/` were updated to the new path.)*
- **Repos read:**
  - `grimsverk-anvil` (working repo, also data source):
    branch `postmortem_anvil` @ `76ea1a8f765146ed3213fa1e28f8f59e78ace0ab`
    (events + anvil id-map), lane tips `origin/run/local` @
    `8210f609df41bcd1aa434b8b52ee9f9f07f9735c` and `origin/run/web` @
    `d83133224bd2ce2a8c61ed76d8561c7132d74a51` (docs/BACKLOG.md, docs/DESIGN.md,
    docs/DESIGN.oracle.md, docs/VISION.md).
  - `find_best_mobo` (READ-ONLY data source): `run/local` @
    `89351d71b44fcc5382f2708cbeba6c2c905c7ae0`, `run/web` @
    `9525e3e6be747c972d3e046a3f0a22367416274b` (same four docs), plus
    `postmortem_mobo` @ `422fb3d5045df7b246d59ac80839f33a33dc8d8e` where the
    reconcile inputs came from. No writes, no commits, no pushes to it.
- **Planned outputs here:** `id-glosses.json` (frozen id gloss table),
  `shards/` (glossed shards), `events_glossed.jsonl` (merged),
  `gloss-report.md`, `work/` (orchestration intermediates: shard inputs,
  worker prompts, id universe).

## Final counts

- `events_glossed.jsonl`: **1650** records (616 mobo + 1034 anvil), original
  order, every `source_event_id` exactly once, **0** original fields changed.
  Each record gained exactly three fields: `gloss`, `ids_glossed`, `gaps`.
- `id-glosses.json`: **567** identifier keys — mobo 245 resolved / 77
  unresolved, anvil 156 resolved / 89 unresolved (reasons in
  `gloss-report.md`). Frozen before any shard worker started.
- Shards: **16** (7 mobo, 9 anvil; largest 150 records), all single-repo,
  splits at iteration boundaries. **0** failed, **0** retried, **0** voided.
- Quality: **0** empty glosses, **0** "insufficient fields", **0** gaps,
  **0** wrong-repo lookups, **0** tier-suffix violations, **5** glosses over
  25 words; bare-first-mention details in `gloss-report.md`.
- Workers: 1 id-gloss worker + 16 shard workers, all `claude-opus-5` at
  medium effort via `.claude/scripts/spawn-worker.sh` (read from
  `origin/run/local`), plus 2 haiku filesystem probes. Worker branches and
  worktrees were removed after collection; logs remain under
  `.claude/orchestration-logs/gloss-*.log`.
