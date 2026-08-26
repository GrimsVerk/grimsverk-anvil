# Run report — hypotheses_tester

Repo `/home/loke/code/GrimsVerk/grimsverk-anvil`, branch `postmortem_anvil`. Writes confined to `postmortem/analysis/`. `find_best_mobo` touched only via `git show`/`git log` (Q19 preflight). No commits, no pushes.

## Spawn script
`.claude/scripts/` does not exist in the main tree. The only `spawn-worker.sh` is in the leftover worktree `.worktrees/oracle-20260820130342/.claude/scripts/`. Its actual interface: `--id --prompt|--prompt-file --role --engine codex|claude --model --effort --base --bypass-sandbox --skip-preflight --print-command`; roles oracle=claude-fable-5/high, steward/test-writer/reviewer=claude-opus-5/high, coder=opus-5/medium, explore=opus-5/low; runs `claude -p … --model --effort -- PROMPT` inside a new git worktree under `.worktrees/`, logs to `.claude/orchestration-logs/<id>.log`, prints `WORKER_RESULT id= branch= worktree= engine= exit= commits=` (exit 0 ok, 2 setup fault, 3 engine exit 0 with no commits). It requires commits to report success, which conflicts with the no-commit rule, so it was not used. Workers ran through the Agent tool instead: `fork` = Fable sub-orchestrators, `general-purpose` with model `opus` = workers. The Agent tool has no effort parameter; effort could not be set per worker.

## Phase A
A1 preflight Q19 → `preflight-q19.md`. A2 calibration → `preflight-calibration.md` (id coverage 560/1650 any id; tier drift +194 s / +228 s / +5841 s on the three mobo runs). A3 triage → `triage.md` (H005, H018 RUNNABLE; H023, H031, H039 PARTIAL; H011, H030 STILL BLOCKED). A4 harness → `harness.py`, frozen at 1.0.1-frozen-20260826 after one smoke-test fix (anvil id_key is a list) and one docstring correction. `worker-contract.md` bound every worker.

## Phase B — clusters and dispatch
| cluster | queries | ruler | workers | outcome |
|---|---|---|---|---|
| QUEUE | Q08 Q12 Q18 Q21 Q22 | Fable fork | 5 Opus | all first-try; verdicts/cluster-queue.md |
| FIRSTSEEN | Q09 Q13 Q25 Q29 | Fable fork | 4 Opus | all first-try; verdicts/cluster-firstseen.md |
| STEWARD | Q02 Q05 Q20 Q26 Q27 | Fable fork | 5 Opus | all first-try; verdicts/cluster-steward.md |
| PROSE | Q03 Q10 Q24 | Fable fork | 3 Opus | all first-try; verdicts/cluster-prose.md |
| LATENCY | Q15 Q17 Q04 | Fable fork → **failed** | 3 Opus | fork died: "API error: You've hit your session limit · resets 11:30pm (Europe/Amsterdam)". All three query files were already complete on disk; top orchestrator ruled from them; verdicts/cluster-latency.md |
| direct | Q01, Q06→Q32 (chained), Q07, Q11, Q14, Q16, Q23, Q28, Q30, Q34, Q35 | top orchestrator | 11 Opus | verdicts/direct-rulings.md |
| preflight | Q19 | top orchestrator | A1 worker | queries/Q19-pr30.md → preflight-q19.md |

Max concurrency: 5 forks + direct workers; the 20-subagent cap was hit once.

## Retries and incidents
- Q30 and Q35 workers: first launch refused — "Concurrent subagent limit reached (20)". Relaunched after Q16 finished; both succeeded.
- Q11 prompt error (mine): stated mobo ground truth as OD-1..5; the worker caught it and used the actual data (local OD-1..22 vs web OD-1..18). Result unaffected.
- LATENCY fork: terminated by session limit before reporting. No worker re-run; rulings made by the top orchestrator from the complete files (Q15 900 lines, Q17 1776, Q04 715, each ending with provenance and data-limit sections).
- `sleep` blocked by tool policy; waited on task notifications instead.
- Context compaction between sessions: verdicts had been held in context; all were written to `verdicts/` and `state.json` was added before continuing (checkpoint directive).

## Queries that could not run, and why
- **Q31 (H011):** needs worker prompts/responses joined to worker_id and round-scoped DESIGN.oracle.md. `postmortem/imported/` is entirely find_best_mobo material; its 34 worker logs contain responses only; no DESIGN.oracle.md exists. NOT RUN.
- **Q33 (H030):** needs the external 19-row release-timestamp fixture (v0.4.31–v0.4.49). Not present anywhere in the repo; 4 of 19 version strings appear nowhere. NOT RUN.
- Partial: Q04 covers #23–#25 only (anvil #26–#34 never fetched); Q34 re-times only 53/275 timestamped anvil-web events; Q35 resolves 29/37 OD keys.

## Deliverables
- `postmortem/analysis/results.md` — all 40 verdicts, numbers, query, provenance, 5 contested disputes, verification.
- `postmortem/analysis/queries/` — 33 query files (Q01–Q30, Q32, Q34, Q35; Q19 is a pointer) plus scripts and intermediates.
- `postmortem/analysis/verdicts/` — cluster-queue, cluster-firstseen, cluster-steward, cluster-prose, cluster-latency, direct-rulings.
- `postmortem/analysis/state.json` — resumable state.
- `postmortem/analysis/harness.py`, `worker-contract.md`, `preflight-q19.md`, `preflight-calibration.md`, `triage.md`.
