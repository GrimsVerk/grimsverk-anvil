# resume-audit.md — resumed session, 2026-08-26

Arm: `fable_5_medium`. This session runs Claude Fable 5 at effort medium. That matches `state.json` (model "Claude Fable 5", effort "medium", slug "fable_5_medium").

## What is on disk (verified, not trusted from state.json)

| item | status |
|---|---|
| grounding.md | present, 135 lines, complete (Part 1 anvil, Part 2 mobo, oracle authority). REUSED EXACTLY. |
| inventory.md | present, 105 lines, complete (37 rulings, logs, spawn interface). REUSED. |
| readers/mobo-od1-11__reader-a.md | 11/11 ids, ends at OD-11 with `quote` field — complete |
| readers/mobo-od1-11__reader-b.md | 11/11 ids, ends at OD-11 — complete |
| readers/mobo-od12-22__reader-a.md | 11/11 ids, ends at OD-22 — complete |
| readers/mobo-od12-22__reader-b.md | 11/11 ids, ends at OD-22 — complete |
| readers/anvil-web-od1-5__reader-a.md | 5/5 ids, ends at OD-5 — complete |
| readers/anvil-web-od1-5__reader-b.md | 5/5 ids, ends at OD-5 — complete |
| readers/anvil-web-od6-10__reader-a.md | 5/5 ids, ends at OD-10 — complete |
| readers/anvil-web-od6-10__reader-b.md | 5/5 ids, ends at OD-10 — complete |
| readers/anvil-local-od1-5__reader-a.md | 5/5 ids, ends at OD-5 — complete |
| readers/anvil-local-od1-5__reader-b.md | 5/5 ids, ends at OD-5 — complete |
| assessments.md | present, 1062 lines, 37 `## ` ruling sections, both readers per ruling |
| disagreements.md | present, 18 disagreement fields |
| findings.md | present, 6 sections |
| state.json | present; every step "done"; nothing marked "running" |

Every shard has two complete readings. No file is truncated mid-ruling.

## Re-dispatch plan

Nothing. No reader is missing or truncated, so no reader is re-run. grounding.md is reused, not rebuilt; all readers before and after the restart used the same yardstick.

## Notes carried from the first session

- Shards were cut 11/11/5/5/5 (before the 6–8 rule arrived) and are not re-cut, because re-cutting would mean re-running paid-for readers.
- The first session's commit `185f5d4` was already pushed to `postmortem_qual_fable_5_medium`. This resumed session adds only this audit file and a state.json update.
