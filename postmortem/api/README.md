# Post-mortem pass three: GitHub API join

This is the **GitHub API pass (check-run timing)**. It was produced on
**2026-08-26** in `~/postmortem-api/` and copied here on the same day so
the post-mortem lives in one place. The original stays at
`~/postmortem-api/` as a backup.

**`raw/` was left behind on purpose.** It held the 186 unmodified API
responses — a regenerable cache. It still exists at
`~/postmortem-api/raw/`, and running `fetch.py` from a directory
containing the `*_prs.json` / `*_lanes.json` input files rebuilds it
from the API.

- **Date:** 2026-08-26
- **What this is:** Pass three of the post-mortem. It joins pull-request
  merge times against GitHub check-run times, to answer one question:
  did PRs merge before their review checks completed?
- **Produced by:** a Claude Code session running alongside a concurrent
  reconcile session. That other session was writing in
  `grimsverk-anvil` (postmortem/reconciled/) and checking out pinned
  commits in `find_best_mobo`. For that reason, this pass read both
  repos strictly via `git show <ref>:<path>` and wrote nothing inside
  either clone.
- **Repos and refs read:**
  - `~/code/GrimsVerk/find_best_mobo` — branch `origin/postmortem_mobo` (events file, via git show)
  - `~/code/GrimsVerk/grimsverk-anvil` — branch `origin/postmortem_anvil` (events file, via git show)
- **GitHub repos queried:** `GrimsVerk/find_best_mobo`, `GrimsVerk/grimsverk-anvil`
- **Probe:** check runs for find_best_mobo PR #101 and grimsverk-anvil
  PR #42 (both 2026-08-20) were fetched first to confirm check-run data
  had not aged out of retention.

## Final counts

- PRs requested: **91** (find_best_mobo 48, from `docs/postmortem/2026-08-20-window/events.jsonl`; grimsverk-anvil 43, from `events.jsonl`)
- PRs returned: **91**
- PRs 404'd: **0**
- `review_incomplete_at_merge` true: **5** — anvil #23, #24, #25 (web lane, in-window); mobo #142, #144 (runner lane, merged 2026-08-24, post-window)

See `gate-report.md` for the claim comparisons, including one
disagreement with anvil's F33 and one tasked claim whose source text
could not be located in either repository.

## Files

- `fetch.py` — sequential, cached fetcher (re-run refetches nothing)
- `pr_checks.jsonl` — one record per PR with the three computed deltas
- `raw/` — **not copied here**; the cache lives at `~/postmortem-api/raw/` and `fetch.py` can rebuild it
- `not-found.jsonl` — empty; every number resolved
- `mobo_prs.json`, `anvil_prs.json`, `mobo_lanes.json`, `anvil_lanes.json` — inputs extracted from the pass-one events files via `git show`
