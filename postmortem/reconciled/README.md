# postmortem/reconciled/ — reconciliation of the two event extractions

*(Location note, 2026-08-26: these files originally lived at the postmortem/
root and were moved into postmortem/reconciled/ when the folder-per-session
layout was adopted. Path references below that say `postmortem/<file>` now
mean `postmortem/reconciled/<file>`.)*

Produced by `reconcile.py` on 2026-08-26.

**Separation:** everything in this `postmortem/` directory is reconciliation output. The anvil extraction itself — `events.jsonl`, `coverage.md`, `id-map.md`, `extract/` at the repository root of the `postmortem_anvil` branch — is an *input* and was not touched. `postmortem/` is git-ignored so the two sets cannot mix in a commit.

## What was read, and at which SHAs

| repo | ref | SHA | what |
| --- | --- | --- | --- |
| find_best_mobo | `postmortem_mobo` | `422fb3d5045df7b246d59ac80839f33a33dc8d8e` | events.jsonl (616), coverage.md, collision-check.md under `docs/postmortem/2026-08-20-window/` |
| find_best_mobo | `run/local` (pinned) | `89351d71b44fcc5382f2708cbeba6c2c905c7ae0` | docs/BACKLOG.md, docs/DESIGN.oracle.md |
| find_best_mobo | `run/web` (pinned) | `9525e3e6be747c972d3e046a3f0a22367416274b` | docs/BACKLOG.md, docs/DESIGN.oracle.md |
| find_best_mobo | window base | `88400b8036bb20b4a2eb6233d98731f4821a4723` | docs/BACKLOG.md (pre-window BL ids) |
| grimsverk-anvil | `postmortem_anvil` | `76ea1a8f765146ed3213fa1e28f8f59e78ace0ab` | events.jsonl (1034), coverage.md, id-map.md |
| grimsverk-anvil | `origin/run/local` (lane tip) | `8210f609df41bcd1aa434b8b52ee9f9f07f9735c` | docs/BACKLOG.md |
| grimsverk-anvil | `origin/run/web` (lane tip) | `d83133224bd2ce2a8c61ed76d8561c7132d74a51` | docs/BACKLOG.md |

Both repos were fetched with `git fetch origin 'refs/heads/*:refs/remotes/origin/*' --prune` first — the postmortem branches do not exist in a fresh clone without it. find_best_mobo was read via `git show` only: no writes, no commits, no branches, no pushes. Nothing was pushed anywhere.

## Files

- `reconcile.py` — the script; rerun with `python3 postmortem/reconcile.py` from the repo root (paths overridable via `--mobo-repo`/`--anvil-repo`). Deterministic: same inputs, same bytes.
- `events_unified.jsonl` — 1650 records (616 mobo + 1034 anvil, input order, never renumbered).
- `mapping.md` — every rename, tier collapse, class mapping and BL rule, with counts.
- `conflicts.md` — every unresolved pair, both values, both refs (mobo C1-C5, anvil's 26 cross-round id collisions, backlog checks).
- `idmap_mobo.md` — the missing mobo id lookup table, same shape as the anvil id-map.
- `unmapped.jsonl` — 0 records a stated rule could not map (empty is the good result).
