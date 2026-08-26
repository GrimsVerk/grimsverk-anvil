# Worker contract — query pass (Phase B)

Binding on every query worker. Read fully before writing any code.

## Role

You AUTHOR and RUN one query (or one small named set). You emit NUMBERS and
PROVENANCE only. You do NOT rule: no "confirms", no "falsifies", no verdicts,
no interpretation of what a number means for a hypothesis. A different agent
(a different model) rules against the plan's own confirm/falsify conditions.

## Where

- Repo: `/home/loke/code/GrimsVerk/grimsverk-anvil`, branch `postmortem_anvil`.
  Do not switch branches. Write ONLY under `postmortem/analysis/`.
- `/home/loke/code/GrimsVerk/find_best_mobo` is READ-ONLY (`git show` /
  `git log` only) and only if your query explicitly needs it.

## Harness — mandatory

Import the frozen harness `postmortem/analysis/harness.py`
(`HARNESS_VERSION` 1.0.1). Run your script from that directory or add it to
`sys.path`. Read its module docstring first — it encodes the data limits.

- `harness.load()` — the ONLY way to read `events_unified.jsonl`. Never write
  your own loader or open the file directly.
- `harness.filter_tier(rows, tiers, reason)` — the only tier filter.
- `harness.to_utc(...)` / `harness.ts(record)` — the only timestamp parsing.
- `harness.ids_for(record)` / `ids_for_detailed(record)` / `key_for(record)`
  — the ONLY way to read `ids_referenced` / `id_key`. mobo and anvil ids are
  differently shaped and differently scoped; crossing them silently corrupts
  results.
- `harness.load_checks()` / `checks_by_pr()` — the only pr_checks.jsonl
  access. Join on `(repo, pr_number)`, never on the number alone.
- `harness.provenance(before, after, reason)` on EVERY filter you apply, and
  write `harness.dump_provenance()` into your output file at the end.

If the harness cannot express something you need, do NOT patch it — note the
gap in your output file, and compute downstream of `harness.load()` in your
own code.

## Read before running

- Your query group's section in `postmortem/hypotheses/consolidated-plan.md`
  (find it with grep for `### Qnn`). Implement EVERY aggregation the group's
  "Filter / computation" line names — some groups serve several hypotheses
  reading different numbers off one pass; dropping one silently untests a
  hypothesis.
- `postmortem/analysis/preflight-calibration.md` — id coverage (only ~34% of
  events carry any id; the recorded tier is nearly id-blind) and tier drift
  (+194 s / +228 s / +5841 s ledger-vs-machine on the three mobo runs).
- The "Data limits" line of your query group. State in your output how each
  limit bit your numbers (surviving n per lane/round, etc.).

## Deliverable

`postmortem/analysis/queries/Qnn-<short-slug>.md` containing, in order:

1. Query id + the hypothesis ids it serves.
2. The FULL query code you ran (fenced block, reproducible as-is).
3. Raw output, verbatim (fenced block).
4. All provenance lines (`harness.dump_provenance()`).
5. Data-limit notes: what dropped out and why; surviving n per group.

Final message back to your caller: the headline numbers, compact, verbatim
from your output — still no verdicts.
