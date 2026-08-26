# postmortem/ — the 2026-08-20 delivery-experiment post-mortem, one place

Every folder below is the output of one session. The labels are named after
what the session did, not numbered, because "pass 1" has meant two different
things in earlier documents.

| folder | session | what it holds |
| --- | --- | --- |
| `scout/` | reconnaissance scouts (one web session per repo, read-only) | `RECON_anvil.md` (from branch `postmortem_scout_anvil` @ 7d528b5c) and `SCOUTREPORT_find_best_mobo.md` (from find_best_mobo branch `postmortem_scout_mobo` @ 3dd1bba9): what evidence exists in each repo and how to reach it. |
| `extracted/` | per-repo extraction sessions | The two event extractions, copied verbatim from their branches. `extracted/anvil/`: `events.jsonl` (1034), `coverage.md`, `id-map.md` from `postmortem_anvil` @ 76ea1a8f. `extracted/mobo/`: `events.jsonl` (616), `coverage.md`, `collision-check.md`, `README.md` from find_best_mobo `postmortem_mobo` @ 422fb3d5, path `docs/postmortem/2026-08-20-window/`. |
| `reconciled/` | reconciliation session (2026-08-26) | The two extractions merged into one comparable dataset: `events_unified.jsonl` (1650), `mapping.md`, `conflicts.md`, `idmap_mobo.md`, `unmapped.jsonl` (empty), `reconcile.py`. See `reconciled/README.md` for the SHAs read. |
| `glossed/` | glossing session (2026-08-26, orchestrated workers) | The human-legible layer over the skeleton: `events_glossed.jsonl` (1650, three added fields per record), the frozen `id-glosses.json` (567 ids), `gloss-report.md`, shards and orchestration scripts. |
| `api/` | GitHub API session (2026-08-26, ran alongside the reconcile session) | PR merge times joined against GitHub check-run times: `gate-report.md`, `pr_checks.jsonl`, inputs and `fetch.py`. See `api/README.md`. |
| `imported/` | this tidying session (2026-08-26) | find_best_mobo's run evidence (`docs/runs/` at pinned commit 89351d71, via `git archive`): 17 worker logs and 16 review directories for the window runs, plus the earlier runs the same tree carries. Read at a commit BEFORE mobo's path-redaction commit, so these files contain the original unredacted `/home/...` paths — deliberately. |
| `SYNTHESIS.md` | synthesis (2026-08-27) | Cross-run comparison of the six `qualitative/` arms plus the `analysis/` hypothesis results, and the ranked recommendations for the template. The one file here that makes recommendations. |

Ground rules that held throughout: find_best_mobo was never written to;
everything here was read via `git show` / `git archive` at pinned SHAs; the
event skeleton is immutable — later passes only add fields.
