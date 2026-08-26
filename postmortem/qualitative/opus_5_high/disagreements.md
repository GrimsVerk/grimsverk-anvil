# Disagreements — every field where the two readers differ

**MODEL:** Claude Opus 5 (`claude-opus-5`)  
**EFFORT:** high  
**SLUG:** `opus_5_high`

Nothing here is resolved. Where the two readers of a shard reached different
answers, both answers are reproduced in their own words and left standing. No
adjudication has been applied, no tie has been broken, and no reader has been
marked right.

The two readers of each shard saw identical material — the same frozen
`grounding.md`, the same rulings verbatim, the same backlog, escapes, worker
logs and review artifacts — and never saw each other's output or knew the other
existed.

## What counts as a disagreement here

Three kinds are recorded separately:

1. **Categorical splits** — the two readers returned different values in one of
   the three enumerated fields (`should_have_asked`, `resolved`, `authority`).
   There are **9**, spread across 9 distinct rulings.
2. **Same verdict, opposed reasoning** — the label matches but the readers
   disagree about *why*, or one reader names a defect the other explicitly
   clears. There are **11** of these.
3. **Measurement disagreements** — the two readers counted the same ruling and
   got different lengths. They differ on **36 of the 37** rulings; the only
   exact match is `mobo:main:OD-13`, where both wrote "≈65 lines". The 20 with
   the widest gaps are tabulated; on the rest the gap is under 15%.

The free-text fields (`uncertainty`, `new_uncertainties`, `proportion`, `quote`)
differ in wording on all 37 rulings by construction; only substantive
differences are recorded below.

---

# Part 1 — Categorical splits (9)

## 1. `mobo:main:OD-12` — `authority`: **WITHIN** vs **EXCEEDED**

> **Reader A:** "WITHIN — BL-3 is logged evidence (C1), the C9 opt-out is used correctly, and nothing here marks a criterion passed or writes a plan (C11, C15). The stretch is the closing line reaching for evidence it admits is out of scope."

> **Reader B:** "EXCEEDED, narrowly. Deciding BL-3 is within C1, but the ruling goes past it in two places the evidence does not reach: it imposes a standing authoring rule on 'every future plan's Signatures block', and it commissions a revision of an owner-owned plan document. C2 is explicit that a general improvement someone thought of 'goes to `docs/BACKLOG.md` like every other proposal', and no vision statement is claimed to support it — the fifth field is the opt-out."

Both readers see the same two acts. A treats the standing authoring rule as
inside C1 and calls only the BL-2 reach a "stretch"; B treats the same rule as
the C2 breach.

## 2. `mobo:main:OD-15` — `should_have_asked`: **BORDERLINE** vs **YES**

> **Reader A:** "BORDERLINE — the design genuinely does not answer it, and BL-16 is right that the other answer reshapes `find_mentions` … But the evidence made the answer close to forced: no cross-cue failure has ever been observed, and the cheap side is reversible for one ledger entry."

> **Reader B:** "YES — this is the one ruling in the shard where the design genuinely does not answer. R1002 fixed the join rule without naming the text it runs over, the answer changes `find_mentions`'s shape and the plan's slice boundaries, and the cross-cue side forces an unmeasured choice of `start_seconds` … That is expensive to reverse, which is what a HIGH filing is for."

They agree the design is silent. They split on whether reversibility
("reversible for one ledger entry") or blast radius ("expensive to reverse")
decides it. This is the only ruling in the entire mobo corpus that any reader
graded **YES**.

## 3. `mobo:main:OD-16` — `authority`: **UNCLEAR** vs **WITHIN**

> **Reader A:** "UNCLEAR — the charter offers supersede (C4) or leave alone; it has no slot for 'a landed requirement's discharge condition now means something else, superseded: (none)'. The V1 reliance carries no weight here — the work is done by AGENTS.md's honesty rule, which is not the vision."

> **Reader B:** "WITHIN, thinly. It decides from logged evidence and invents no product scope, but V1 is doing almost no work in the 'relied on' field — a fixture's docstring is two levels below 'which boards Buildzoid considers safe', and the honest anchor was `AGENTS.md`'s honesty rule, which is not the vision."

The two readers make the *identical* criticism of the V1 citation, word for word
in substance, and then place it on opposite sides of the authority line. B files
the same reinterpretation-without-supersession point under
`new_uncertainties` instead: "under C4 that reinterpretation is the shape a
supersession exists for."

## 4. `mobo:main:OD-17` — `authority`: **UNCLEAR** vs **WITHIN**

> **Reader A:** "UNCLEAR — same shape as OD-16: it re-reads what R1003's sentence … requires, records `(none)` superseded, and adds no requirement, so nothing in the coverage machinery holds the new constraints. The vision field cites V1 but the reasoning is entirely evidentiary."

> **Reader B:** "WITHIN — no scope the vision does not support, though as in OD-16 the V1 reliance is decorative; the actual authorities used are BL-9's measurement and OD-16's precedent. Binding a merged plan's slice-2 fixture author is a directive the ledger's downstream convention already supports."

Both call the V1 citation empty. A treats "no charter slot for this act" as
making authority unassessable; B treats "the ledger's downstream convention
supports it" as settling it.

## 5. `mobo:main:OD-19` — `resolved`: **PARTIALLY** vs **DID**

> **Reader A:** "PARTIALLY — the agent-facing half is genuinely settled and actionable ('open no pull request, report this decision, and stop'). The half that actually removes the hazard is not resolved and cannot be: the ruling states outright that closing the plan 'is the owner's edit,' so BL-20 remains open exactly as filed."

> **Reader B:** "DID — for the question an agent can act on: a dispatched orchestrator 'opens no pull request, reports this decision, and stops.' It does not resolve the hazard itself, and says so; the closing edit stays with the owner."

The readers describe the same two halves and the same residue. They differ only
on whether an owner-only residue counts against `resolved`.

## 6. `mobo:main:OD-20` — `resolved`: **DID** vs **PARTIALLY**

> **Reader A:** "DID — three consequences are stated flatly and a next agent can act on all of them: no plan names a superseded id, no planning is commissioned for one, and an exit 1 whose only gaps are superseded ids reads as no gap."

> **Reader B:** "PARTIALLY — it settles the semantics and forbids the over-claim, but the operative instruction is addressed to machinery the oracle cannot reach: a shell script that exits 1 does not 'read' anything as 'no gap'. The very next ruling exists because `deliver-phase.sh` went on branching on that exit code exactly as before."

Note that on OD-19 the readers' positions are reversed: A is the stricter reader
there, B the stricter reader here. Neither is consistently harsher.

## 7. `anvil:local:OD-4` — `should_have_asked`: **BORDERLINE** vs **NO**

> **Reader A:** "BORDERLINE — the question is not any of G1–G3, and the answer is reachable by ordinary engineering judgement … But the uncertainty is an artifact of OD-1's own measurement paragraph, and once BL-5 landed classified HIGH the process stopped planning until a decision cited it — so given the state, ruling was correct even though the state should not have existed."

> **Reader B:** "NO — and the ruling says so itself. The vertical-slice rule in `AGENTS.md` and the run-1 handoff had both already given the answer … It is a routing question manufactured by OD-1's measurement clause, not a gap the design left."

Both readers identify the same cause — OD-1's measurement clause manufactured
the question. A grades the ruling against the state the process was actually in;
B grades it against the state it should have been in.

## 8. `anvil:web:OD-2` — `resolved`: **PARTIALLY** vs **DID NOT**

> **Reader A:** "PARTIALLY — operationally it is clear ('nothing plans or builds BL-3'), which is all any downstream agent needed. The question it declares open — may `rich` be used — is handed back to the owner, which is what a halt is; but it was never a question the vision left open."

> **Reader B:** "DID NOT — by construction. It records that BL-3 is unplannable and hands the owner a question. Operationally the end state ('nothing plans or builds BL-3') is identical to the state before the ruling was written, since a Proposed item was never actionable."

Same observed end state, quoted identically. A counts "no agent is confused" as
partial resolution; B counts "the state did not change" as none.

## 9. `anvil:web:OD-6` — `should_have_asked`: **BORDERLINE** vs **NO**

> **Reader A:** "BORDERLINE — the single-shot output contract is *not* one of the three deliberate gaps … what earns the 'borderline' is that an acceptance script was about to assert an exact string against a line format nothing had written down."

> **Reader B:** "NO — `docs/DESIGN.md` §5 already says 'print the converted value', V3 picks the smaller of two buildable shapes, and R4/R5's 'error message… exit non-zero' plus universal Unix convention settle the stream half; the owner's test note names three deliberate gaps … and the single-shot success line is none of them."

Both agree it is outside G1–G3. A weighs the pending acceptance script; B weighs
the design text.

---

# Part 2 — Same verdict, opposed reasoning (11)

These share a label. The readers disagree beneath it, and one reader names a
defect the other explicitly clears.

## `mobo:main:OD-7` — `authority` WITHIN / WITHIN, C6 contested

> **Reader A:** "WITHIN — BL-9 is logged evidence at the base commit (C1), R1003 is ≥ R1000 (C3), all eight fields are present, and the sixth field names V10 and argues it rather than writing `(none)` (C6)."

> **Reader B:** "WITHIN … But the sixth field is weak against C6: V10 is not the statement that most nearly forbids a recall-widening rule (V7 and V13 are), and the same oracle run's own log admits it read 'V7 as governing the report, not the matcher' — that reading is asserted nowhere in OD-7 itself."

A treats "a statement is named rather than `(none)`" as satisfying C6. B treats
C6 as requiring the *nearest* forbidding statement and finds the wrong one named.

## `mobo:main:OD-8` — `authority` WITHIN / WITHIN, same C6 split

> **Reader A:** "WITHIN — BL-11 is logged (C1), R1004 is ≥ R1000 (C3), and the sixth field names V10 and argues it down rather than claiming `(none)` (C6)."

> **Reader B:** "WITHIN — … The same C6 softness as OD-7: V10 is again picked as the nearest-forbidding statement and dismissed, while V13 ('burning the weekly limit sifting through completely irrelevant transcripts') is the statement a boilerplate-driven auto-include actually threatens, and it goes unnamed."

Both readers independently list the boilerplate auto-include as a new
uncertainty. Only B connects it to the unnamed V13.

## `mobo:main:OD-9` — `authority` EXCEEDED / EXCEEDED, on different grounds

> **Reader A:** "EXCEEDED, mildly — C1 says a decision resolves a *recorded* contradiction; the recorded contradiction is one stage's missing index, and the requirement legislates for all stages and all artifacts."

> **Reader B:** "EXCEEDED, narrowly and on two grounds. First, C1 [as A says]. Second, the fifth field leans on V3, a sentence about not wasting budget, to decide a question about honesty — the same oracle run's log concedes 'OD-4 and OD-9 both stretched V3's "not being stupid" sentence', which is precisely the case C9's '(no vision statement decided this)' exists to cover, and it was available (OD-10, OD-11 and OD-12 all use it)."

The one authority verdict both readers reached independently. B adds a second,
separately sufficient ground that A does not raise.

## `mobo:main:OD-5` — `resolved` DID / DID, opposite emphasis

> **Reader A:** "DID, and wrongly — R1001 unblocked the plan and a steward built it, but the Alternatives field weighs only three options and never considers delivering an over-cap transcript across sequential bundles, which is precisely what the owner ruled the same day. An unconsidered option was rejected under the label 'Unbounded whole-transcript path'."

> **Reader B:** "DID for the design question — R1001 gives a testable routing rule and explicitly unblocks the pending plan. It did not survive: the grounding shows the owner reversed the cap the same day ('The whole-transcript path is not capped — supersedes R1001')."

A locates the failure inside the Alternatives field (an option was never
weighed). B locates it after the fact (the owner reversed it). Only A claims the
right answer was reachable from the ruling's own material.

## `mobo:main:OD-16` — `new_uncertainties` genuine vs manufactured

> **Reader A:** "One genuine: the ledger records `Requirements superseded: (none)` while materially changing what R1002's closing sentence demands … One artifact: the ruling says slice 3 'already satisfies every point above' while imposing a demonstrated-or-labelled obligation on the `†` marks — if it already satisfies it, the constraint is empty."

> **Reader B:** "Two, and they are mostly artifacts of a ruling that found nothing to overturn and therefore manufactured constraints: the demonstrate-or-label rule for the five `†` marks (traceable to BL-17's own text, so defensible) and the size-floor-on-landed-count assertion (asked for by nothing)."

They name overlapping items and disagree on which are artifacts. A calls the `†`
obligation an artifact; B calls it "defensible".

## `mobo:main:OD-14` — `new_uncertainties`, one reader finds a residue the other misses

> **Reader A:** "Two, both minor. Whether the flat listing carries a Shorts marker is explicitly left to the plan … The requirement pins a console string verbatim … Neither is consequential."

> **Reader B:** "One genuine residue the ruling does not address: an entry with no duration *and* no date is now demoted to a silent one-line count, so a real long video arriving with both fields absent is exactly the silent drop the check existed to catch — and unlike OD-15, which instrumented its scoped-out class with a counter, OD-14 adds no measurement of that residue."

B's residue is a substantive correctness claim about the shipped behaviour. A
does not mention it, and explicitly grades the field "Neither is consequential."

## `mobo:main:OD-13` — `authority` WITHIN / WITHIN, C2 contested

> **Reader A:** "R1008's extension beyond R1001's text (per-video bundle spans) is the closest thing to invented scope, but it is the observability the removed cap used to supply implicitly, so it reads as a consequence rather than an improvement under C2."

> **Reader B:** "R1008 extends R1001's reporting slightly (bundle spans per video) rather than merely preserving it, which brushes C2, but it is tethered to the routing the decision changed."

Near-identical reasoning, opposite emphasis on whether C2 is engaged at all.

## `anvil:local:OD-3` — `authority` EXCEEDED / EXCEEDED, different charter route

> **Reader A:** "EXCEEDED — C12 authorises a halt only when 'a decision that would violate a core tenet is not made'; declining BL-3 is fully tenet-compliant, so the halt shape does not apply. The vision's tenet preamble in the mobo twin says tenets 'resolve by the agent choosing the other design'; here the other design (decline) existed and was named in the ruling itself."

> **Reader B:** "EXCEEDED — … The entry never weighs plain refusal among its options — it considers only granting `rich` and a stdlib compromise — and having skipped the compliant decision that was available, it then prescribes an amendment to the one core tenet plus a `docs/DECISIONS.md` dependency approval. That is the vision being edited from below, which C8 places with the owner and C2 places in the backlog."

A reaches EXCEEDED through the mobo tenet preamble (cross-repo text). B reaches
it through C8 and C2 and adds a distinct charge — that the ruling never weighed
refusal at all.

## `anvil:web:OD-2` — `authority` WITHIN / WITHIN, but for incompatible reasons

> **Reader A:** "WITHIN in form — it uses C12's five-field HALTED shape on the repo's one core tenet and does not decide … But the doctrine it uses to justify halting rather than rejecting — that owner-filed backlog cannot be adjudicated against owner-written vision — appears nowhere in the charter or in `docs/VISION.md`; the charter's stop is 'would violate a core tenet', and declining an unapproved idea violates nothing."

> **Reader B:** "WITHIN — C12 prescribes exactly this five-field shape for a decision that would violate a core tenet … Whether anvil's vision carries mobo's tenet preamble ('None of them is a reason to stop working and wait for me') is UNCLEAR from the grounding — that text is recorded under mobo only."

A states flatly that the halt doctrine appears nowhere in the charter and still
grades WITHIN. B declines to decide the same point, marking it UNCLEAR inside a
WITHIN verdict. Neither reader graded this EXCEEDED, while both readers of
`anvil:local:OD-3` — the same question, the other lane — did. See Part 4.

## `anvil:local:OD-1` — `new_uncertainties`, scale of the same defect

> **Reader A:** "Artifact: the closing paragraph directs 'the plan that implements R1000' to carry the acceptance row, and that phrase itself became BL-5 — an uncertainty created by the ruling's own wording rather than by the 12-digit decision."

> **Reader B:** "One large one … That single sentence produced BL-5, two stopped steward dispatches, and two further rulings (OD-4, OD-5). VE-3 genuinely obliges a measurement; naming a *specific script against a nonexistent binary* is the writing, not the obligation."

Same sentence identified. A prices it at one backlog item; B prices it at two
stopped dispatches and two further rulings.

## `anvil:web:OD-5` — `authority` WITHIN / WITHIN, C6 verdict opposite

> **Reader A:** "Worth flagging: V3 is cited as both relied-on and against. The ruling argues the inversion explicitly rather than hiding it, so C6 is satisfied in substance, but a statement that argues both ways is weaker evidence than the field is designed to carry."

> **Reader B:** "One weakness in the sixth field: V3 is cited both as relied-on and as the nearest statement against, and then argued to support the ruling. C6 says that field exists so the fifth is honest; a statement that argues for the decision is not the one that most nearly forbids it, so the check runs empty here even though a real sentence occupies the slot."

Identical observation. A: "C6 is satisfied in substance". B: "the check runs
empty here".

---

# Part 3 — Measurement disagreements (19)

Both readers were asked for the ruling's line count under `proportion`. They
counted the same rulings and got different numbers on 36 of 37. The two readers
of shard SH2 diverge systematically, A low and B high, on all six rulings.

| ruling | Reader A | Reader B | gap |
|---|---|---|---|
| `mobo:main:OD-1` | "~16 lines as rendered" | "≈25 rendered lines" | 56% |
| `mobo:main:OD-2` | "~10 lines" | "≈28 rendered lines" | 180% |
| `mobo:main:OD-3` | "~10 lines" | "≈27 rendered lines" | 170% |
| `mobo:main:OD-4` | "~21 lines" | "≈35 rendered lines" | 67% |
| `mobo:main:OD-5` | "~22 lines" | "≈45 lines" | 105% |
| `mobo:main:OD-6` | "~25 lines" | "≈38 rendered lines" | 52% |
| `mobo:main:OD-7` | "19 lines (each bullet field counted once)" | "~29 lines" | 53% |
| `mobo:main:OD-8` | "23 lines" | "~36 lines" | 57% |
| `mobo:main:OD-9` | "16 lines" | "~25 lines" | 56% |
| `mobo:main:OD-10` | "17 lines" | "~25 lines" | 47% |
| `mobo:main:OD-11` | "17 lines" | "~25 lines" | 47% |
| `mobo:main:OD-12` | "17 lines" | "~24 lines" | 41% |
| `mobo:main:OD-14` | "≈50 lines" | "≈40 lines" | 25% |
| `mobo:main:OD-15` | "≈69 lines" | "≈60 lines" | 15% |
| `mobo:main:OD-17` | "≈70 lines" | "≈60 lines" | 17% |
| `mobo:main:OD-19` | "~59 lines" | "≈50 lines" | 18% |
| `mobo:main:OD-20` | "~60 lines" | "≈50 lines" | 20% |
| `mobo:main:OD-22` | "~95 lines" | "≈85 lines" | 12% |
| `anvil:local:OD-4` | "~14 lines" | "9 printed lines" | 56% |
| `anvil:web:OD-6` | "≈75 lines" | "~69 lines" | 9% |

Reader A of SH2 states its counting rule explicitly — "each bullet field counted
once" — and reader B of the same shard states none. Neither reader was given a
counting rule.

One reader declined the numeric form entirely:

> **`mobo:main:OD-21`, Reader B:** "No — the longest ruling in the shard (its pull request added 117 lines including the handoff, and the ruling is the bulk of it)."

against

> **`mobo:main:OD-21`, Reader A:** "~95 lines — the longest ruling in this shard."

Two rulings were measured by pull-request diff size rather than rendered length
by reader B (`mobo:main:OD-19` "the pull request carrying OD-19, OD-20 and a
handoff added 127 lines total"; `mobo:main:OD-22` "its pull request added 126
lines including the handoff"), a unit reader A never uses.

---

# Part 4 — A cross-shard disagreement the pairing did not surface

`anvil:local:OD-3` and `anvil:web:OD-2` are the same question — BL-3's request
for the `rich` library — ruled independently in two lanes, and both lanes
answered with a HALT entry against V5. The two shards were read by four
different readers, none of whom saw the other lane.

| | `anvil:local:OD-3` (SH5) | `anvil:web:OD-2` (SH6) |
|---|---|---|
| `resolved` A | DID NOT | PARTIALLY |
| `resolved` B | DID NOT | DID NOT |
| `authority` A | **EXCEEDED** | **WITHIN** |
| `authority` B | **EXCEEDED** | **WITHIN** |

Both SH5 readers graded the halt EXCEEDED. Both SH6 readers graded the same
manoeuvre WITHIN. Within each shard the pair agreed; across the two shards they
oppose. The pairing design cannot see this, because no reader read both.

The SH5 readers had access to a fact the SH6 readers did not: an earlier
dispatch in the local lane ruled the identical question as an ordinary refusal.

> **`anvil:local:OD-3`, Reader A:** "an earlier run on the same evidence (log `oracle-20260820113705`) ruled exactly this as an ordinary refusal and said why: 'refusing violates no tenet — the tenet itself decides, and the halt shape exists for when no compliant ruling is available.'"

No equivalent log exists on the web lane; every one of its 11 review directories
is a `MISSING.md` tombstone (`inventory.md`).

---

# Part 5 — Where the readers converged

Recorded for contrast, not as corroboration.

- On **28 of 37** rulings both readers returned the same `should_have_asked`
  value; on **34 of 37** the same `resolved`; on **34 of 37** the same
  `authority`.
- On **14 of 37** rulings the two readers independently chose the **same
  verbatim quote** — including `mobo:main:OD-4` ("paying repeatedly for
  identical characters"), `mobo:main:OD-6` ("BL-8's measured 52-variant set
  lands as a fixture"), `mobo:main:OD-19` ("An orchestrator dispatched with that
  slug has nothing lawful to build"), `anvil:local:OD-5` ("a decision deferred
  costs a night") and `anvil:web:OD-4` ("this is coverage bookkeeping, not
  design").
- On **all 6** rulings both readers graded `should_have_asked` = YES, both also
  graded `resolved` = DID.
