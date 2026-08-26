# Resume audit — fable_5_high

MODEL: Claude Fable 5 · EFFORT: high · SLUG: fable_5_high
(matches state.json: "model": "Claude Fable 5", "effort": "high", "slug": "fable_5_high")

Audited 2026-08-26 after the first session was killed by a session quota limit
while the four web-lane readers (S4-A, S4-B, S5-A, S5-B) were running.

## What is on disk

| item | state.json said | on disk | verdict |
|---|---|---|---|
| grounding.md | done | 215 lines, complete (header states model/effort) | REUSED EXACTLY, not rebuilt |
| inventory.md | done | 148 lines, complete | REUSED |
| readers/S1__reader-a.md / -b.md (mobo OD-1..11) | done/done | 11 blocks each, 7 fields per block | complete, reused |
| readers/S2__reader-a.md / -b.md (mobo OD-12..22) | done/done | 11 blocks each | complete, reused |
| readers/S3__reader-a.md / -b.md (anvil local OD-1..5) | done/done | 5 blocks each | complete, reused |
| readers/S4__reader-a.md (anvil web OD-1..5) | running | 1 block (OD-1), block complete | TRUNCATED after OD-1 |
| readers/S4__reader-b.md | running | 2 blocks (OD-1, OD-2), both complete | TRUNCATED after OD-2 |
| readers/S5__reader-a.md (anvil web OD-6..10) | running | 5 blocks, all 7 fields | COMPLETE (finished, unrecorded) |
| readers/S5__reader-b.md | running | 1 block (OD-6), complete | TRUNCATED after OD-6 |
| assessments.md / disagreements.md / findings.md | pending | absent | to do |

No reader file ends mid-block; every partial file stops cleanly at a ruling boundary.

The session scratchpad (packets and extracted logs) did not survive. Rebuilt
from the retrieval commands recorded in inventory.md (`git show origin/run/web:…`),
so the resumed readers see byte-identical sources.

## Re-dispatch plan (Claude Fable 5, high — same as first session)

- S4-A-cont: anvil:web OD-2..OD-5 → readers/S4__reader-a-cont.md
- S4-B-cont: anvil:web OD-3..OD-5 → readers/S4__reader-b-cont.md
- S5-B-cont: anvil:web OD-7..OD-10 → readers/S5__reader-b-cont.md
- Nothing else is re-run. S5-A is complete and kept as is.

Each cont reader gets the frozen grounding.md and the reader brief verbatim,
writes through after each ruling, and never sees any other reader file.
