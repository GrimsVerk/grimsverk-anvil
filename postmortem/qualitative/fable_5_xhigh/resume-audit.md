# Resume audit — fable_5_xhigh

Produced by: Claude Fable 5 at xhigh effort (resumed session, 2026-08-26).

Setting check: this session runs Claude Fable 5 at xhigh effort; state.json
records model "Claude Fable 5", effort "xhigh", slug "fable_5_xhigh". Match.

state.json was present. It said every reader_b was "running". The previous
session was killed by a session-quota limit while all six reader-B workers
were in flight. Verified against disk:

## Complete — reused as-is
- grounding.md (305 lines, ends on the id-collision usage note) — REUSED EXACTLY, not rebuilt.
- inventory.md (193 lines, ends with the Phase A3 spawn-script report) — reused.
- corpus/ — reused.
- readers/m1__reader-a.md — 8/8 assessments
- readers/m2__reader-a.md — 8/8
- readers/m3__reader-a.md — 6/6
- readers/al__reader-a.md — 5/5
- readers/aw1__reader-a.md — 5/5
- readers/aw2__reader-a.md — 5/5
- readers/aw1__reader-b.md — 5/5 (finished before the kill; was on disk under the
  pre-checkpoint name shard-aw1-reader-B.md, renamed; state.json had it as "running")

## Truncated — kept; remainder re-dispatched into a -cont file
- readers/m1__reader-b.md — 1/8 (OD-1 complete, all 8 fields) → OD-2..OD-8 to m1__reader-b-cont.md
- readers/al__reader-b.md — 1/5 (OD-1 complete) → OD-2..OD-5 to al__reader-b-cont.md
- readers/aw2__reader-b.md — 1/5 (OD-6 complete) → OD-7..OD-10 to aw2__reader-b-cont.md

## Missing — re-dispatched in full
- readers/m2__reader-b.md — header lines only, 0 assessments. Reader re-dispatched
  for OD-9..OD-16, writing into the same file (nothing assessed is discarded).
- readers/m3__reader-b.md — absent. Reader dispatched for OD-17..OD-22.

## Phase C — not started
assessments.md, disagreements.md, findings.md absent.

## Dispatch plan
Five readers, all Claude Fable 5 at xhigh (harness Agent tool, inherited, no
override), concurrently: m1-B-cont, m2-B, m3-B, al-B-cont, aw2-B-cont. Each
gets the frozen grounding.md and the reader brief verbatim, the same INPUTS
list its shard's first-session reader got, and the append-per-ruling rule.
No reader-A file and no complete reader-B file is re-run.
