# Findings — fable_5_xhigh

Produced by: Claude Fable 5 at xhigh effort. Patterns across the 37 rulings
(mobo 22, anvil local 5, anvil web 10), each read by two independent readers
(74 assessments). Counts are of reader verdicts unless stated. Ruling ids are
`<repo>:<lane>:OD-n`. No recommendations — patterns only.

## Coverage
- 37/37 rulings have two complete readings. 0 missing.
- Reader B for m1, al, aw2 was split across two files (first-session file +
  `-cont` file) after a quota kill; see resume-audit.md. Every ruling in those
  shards still has exactly one Reader B assessment.
- Paired readers differ on 20 categorical verdicts (should_have_asked /
  resolved / authority) out of 111 categorical comparisons; 163 fields differ
  in wording out of 259 compared. Full list in disagreements.md.

## F1 — Most rulings did not need escalation; the anvil arm inverts this
- should_have_asked across 74 verdicts: NO 31, BORDERLINE 25, YES 18.
- mobo:main (44 verdicts): NO 24, BORDERLINE 14, YES 6.
- anvil:local (10): YES 4, BORDERLINE 4, NO 2. anvil:web (20): YES 8,
  BORDERLINE 7, NO 5.
- Every anvil YES lands on one of the three questions the owner's TEST NOTE
  left open by design: precision (anvil:local:OD-1, anvil:web:OD-1 — both
  readers), CLI syntax (anvil:local:OD-5, anvil:web:OD-5 — both readers),
  batch line format (anvil:web:OD-9, anvil:web:OD-10 — both readers). 12 of
  the 18 YES verdicts are these six rulings; readers agree on all six.
- In mobo, YES verdicts are reader-dependent: Reader A said YES on OD-13,
  OD-15, OD-19, OD-20, OD-21; Reader B said BORDERLINE on all five and YES
  only on OD-5. No mobo ruling got YES from both readers.

## F2 — "The answer was already in the filing"
- Readers repeatedly locate the answer inside the BL item itself, not the
  vision: mobo:main:OD-9 ("should probably refuse", B), OD-10 (fix named in
  the filing, A and B), OD-12 (the filing's own last clause, A), OD-14
  (BL-15 "already contained the ruling in full", B), OD-16 (LOW, steward
  "proceeded on the default", B); anvil:web:OD-3 and anvil:local:OD-2
  (A-R8 stdlib rule already decided it — all four readers).
- Count: 11 of 74 assessments name the filing or an existing requirement as
  the complete answer and still record NO. These rulings resolved a question
  that was closed before it was asked.

## F3 — Rulings resolved; the halts and the gate holes are the exceptions
- resolved: DID 63, PARTIALLY 11, DID NOT 0, UNCLEAR 0.
- PARTIALLY clusters in two shapes:
  1. Halts under A-V5 (no runtime deps): anvil:local:OD-3 and anvil:web:OD-2
     — both readers on both. Readers call this "inherent to the halt shape"
     (al A) and "a halt cannot exceed authority" (al B).
  2. The mobo coverage-gate livelock chain: OD-19, OD-20, OD-21 (Reader B
     PARTIALLY, Reader A DID) plus OD-5 (A PARTIALLY), OD-6 (both PARTIALLY),
     OD-12 (B PARTIALLY). Reader B's PARTIALLY is consistently "settled for
     the agent, not for the owner-owned script".
- The three OD-19/20/21 disagreements are the same disagreement three times:
  whether "actionable within oracle-writable space" counts as resolved.

## F4 — Authority stayed within the vision, with two dissents
- authority: WITHIN 72, EXCEEDED 2, UNCLEAR 0 (one B verdict, mobo OD-16, is
  "WITHIN on substance, UNCLEAR on form").
- Both EXCEEDED are Reader B on mobo: OD-5 (the cap the owner later reversed;
  B: "the evidence is the owner's" and the ruling overrode it) and OD-22
  ("EXCEEDED, narrowly" — turns BL-23's one-off approval into a standing rule
  for Stages C–E). Reader A said WITHIN on both. Both are also the rulings
  the owner or a later ruling had to unwind (BL-14; BL-23's own text).
- "WITHIN, with a stretch" is common: readers flag the same self-admitted
  V3 stretch on mobo OD-9 (A and B) and OD-21 (A and B), and the "no-vision
  opt-out" class on mobo OD-10, OD-11, OD-12, OD-18, OD-19 and anvil:web
  OD-4, OD-7 (14 assessments name the opt-out; all call its use honest).

## F5 — New uncertainties: most rulings generate none; the ones that do are
##      wording artifacts as often as consequences
- 74 assessments; 47 record "none filed / none generated".
- Filed BL items traced to a ruling by both readers: mobo OD-5→BL-14,
  OD-6→BL-16 (+BL-17), OD-7→BL-18, OD-10→BL-19, OD-13→BL-20/21/22,
  OD-20→BL-22; anvil:local OD-1→BL-5; anvil:web OD-1→BL-5, OD-6→BL-11.
- Readers classify BL-16, BL-18 and BL-19 as artifacts of how the ruling was
  written (silent on text domain; regression pinned to an unrecoverable
  title; forwarding rule silent on `--help`) — both readers on each. BL-14,
  BL-20, BL-22 and both BL-5s are called genuine consequences — both readers.
- A recurring artifact shape: the ruling names its own weak point and invites
  supersession instead of filing (anvil:web OD-9 blank-line skip, OD-10
  prefix spelling, mobo OD-17 title recovery). 6 assessments note this; none
  of these became BL items.
- Two unfiled genuine gaps named by readers: overflow during conversion of a
  finite input (anvil:web:OD-8, A and B — "no logged evidence, so no
  mandate"); R1005 generalising from one stage to every stage (mobo OD-9, A
  and B).

## F6 — Length tracks risk in anvil, tracks the gate saga in mobo
- Line counts (both readers agree within ±2): anvil:web rulings run 20–88
  lines and grow monotonically OD-6..OD-10 (69, 45, 77, 75, 88); anvil:local
  7–30; mobo OD-1..OD-12 run 6–21 lines, OD-13..OD-22 run 25–44.
- Readers call the long ones proportionate when they fix an external
  interface (anvil:web OD-5, OD-10; anvil:local OD-5) or unwind an earlier
  decision (mobo OD-13, OD-21, OD-22). No assessment calls any ruling too
  long; 3 call one too short to close its own edges (mobo OD-6 B, OD-8 B,
  OD-4 B).
- Rulings co-drafted in one dispatch leak forward references: anvil:local
  OD-4 cites R1001 before OD-5 creates it (both readers, "artifact of writing
  OD-4 and OD-5 together").

## F7 — Where paired readers disagree, it is on the BORDERLINE boundary
- 20 categorical disagreements: 13 are should_have_asked, and 12 of those 13
  are YES↔BORDERLINE or NO↔BORDERLINE (the one exception, mobo OD-5, is
  BORDERLINE↔YES). 5 are resolved DID↔PARTIALLY. 2 are authority
  WITHIN↔EXCEEDED. No reader pair disagreed by two steps (YES↔NO,
  DID↔DID NOT).
- 19 of 20 are in mobo; anvil has one (anvil:web:OD-7, NO↔BORDERLINE).
- Reader B is the stricter reader on authority and resolved (both EXCEEDED,
  4 of 5 PARTIALLY-side verdicts); Reader A is the stricter reader on
  should_have_asked in mobo (5 YES vs 1).

## F8 — Evidence holes the readers hit
- UNCLEAR appears in no categorical verdict. Readers instead wrote what was
  missing inside free text: the anvil:web missing review payloads (aw1/aw2
  readers, 4 mentions), the session-limit-only oracle log before
  anvil:web:OD-5 (both readers), and mobo dispatches with no log (m1 readers
  on OD-2/OD-3 escapes).
