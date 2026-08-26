# disagreements.md — every field where the paired readers differ

Produced by: Claude Fable 5, effort medium (arm `fable_5_medium`).
Reader A / Reader B as attributed in `assessments.md`. Quotes are verbatim from each reader's assessment. Disagreements are listed, not resolved. Fields where both readers reached the same label with only phrasing differences are not listed; fields where the same label carries a materially different characterization are listed under "characterization" at the end.

Count: **12 label disagreements** and **6 characterization disagreements** — **18 disagreement fields** across 37 rulings (74 paired assessments, 7 fields each).

## Label disagreements

### 1. find_best_mobo:main:OD-2 — should_have_asked
- A: "UNCLEAR — the escape texts are not in the supplied material, so whether they posed a live question or were already closed cannot be independently checked"
- B: "NO — each escape's fix either already existed on the tree (`escapes-append-only.sh`, the one-PR-in-flight rule, `pr-queue.sh`) or sits in owner-owned gate paths; verifying that is ordinary engineering"

### 2. find_best_mobo:main:OD-4 — should_have_asked
- A: "YES — BL-10 closes with 'a signature change, so it is a plan question', and no design text decides how merging must count characters"
- B: "BORDERLINE — re-cutting from cues instead of concatenating is reachable by ordinary engineering judgement once the 4.8x measurement exists"

### 3. find_best_mobo:main:OD-5 — resolved
- A: "DID — at the time: R1001 gives a crisp routing rule, declares 'it is answered' … The settlement did not survive the owner"
- B: "PARTIALLY — at the time it settled the blocker cleanly … but the cap it added was reversed: grounding R28 reads 'NOT capped (supersedes R1001 / OD-5 …)', so the question was re-decided by the owner almost immediately"
- (Both readers see the same fact — the owner reversed the cap — and file it under different verdicts.)

### 4. find_best_mobo:main:OD-5 — authority
- A: "BORDERLINE — procedurally clean … But judged against the frozen yardstick, the cap it added is the one piece the owner's design does not support"
- B: "WITHIN — it explicitly refused the part that was not its to take … the cap was the one piece of invented shape, and it did not survive"
- (Same observation, opposite label.)

### 5. find_best_mobo:main:OD-12 — should_have_asked
- A (M2a): "YES — a plan-rework item under the 2026-08-14 rule … the plan is CODEOWNERS-owned, so no agent could correct it"
- B (M2b): "BORDERLINE — the correct placement was already reached by ordinary engineering judgement … What made a ruling necessary is process, not substance"

### 6. find_best_mobo:main:OD-16 — should_have_asked
- A (M2a): "BORDERLINE — filed LOW, and the steward correctly proceeded on the default, so this is the next-cycle ratification the process promises rather than a blocking escalation"
- B (M2b): "YES — narrowly. The fixture content is LOW … but R1002's landed sentence … demands something that no longer exists, and only the oracle can restate what discharges a landed requirement"

### 7. find_best_mobo:main:OD-18 — should_have_asked
- A (M2a): "BORDERLINE, leaning NO — R1006's own first sentence … plus the convention of every multi-command CLI the owner uses already reach the answer"
- B (M2b): "NO — the answer was reachable by ordinary engineering judgement: R1006's own rule … already implies it"

### 8. find_best_mobo:main:OD-20 — resolved
- A (M2a): "PARTIALLY — it fully settles the semantics … but the reading 'by anything that branches on it' is a rule scripts cannot read: `deliver-phase.sh` kept branching on the raw gap list, and the same hole resurfaced within hours as the measured BL-22 livelock"
- B (M2b): "DID — three binding consequences … and the script fix specified for the owner. The check itself stays red — but that residue is owner-only and the ruling says so"

### 9. find_best_mobo:main:OD-21 — resolved
- A (M2a): "DID — for every agent that can act … The driver itself stays stuck, and the ruling says so plainly rather than restating the problem"
- B (M2b): "PARTIALLY — the steward's conduct is fully settled … but the question BL-22 actually poses — the driver can never advance — is admitted unresolvable here"
- (Mirror image of disagreement 8: on OD-20 and OD-21 the two readers each split DID/PARTIALLY, in opposite directions, over the same underlying residue.)

### 10. find_best_mobo:main:OD-22 — authority
- A (M2a): "WITHIN, but the closest call in the shard — … yet the ruling openly adds the requirement 'knowing the consequence' that the steward path is the one route the livelock leaves open … The candour … is what keeps it within rather than exceeded."
- B (M2b): "UNCLEAR — the preamble scopes decisions to 'a recorded contradiction between the design and reality', and the ruling concedes in its first rationale line that 'BL-23 contradicts nothing' … commissioning a stage's planning through the ledger … is work-scheduling the preamble does not clearly grant"

### 11. grimsverk-anvil:run/web:OD-2 — resolved
- A (W1a): "PARTIALLY — operationally it settled the status … the design question itself is handed to the owner with two concrete one-sentence exits, which is a deferral by construction"
- B (W1b): "DID — within halt semantics: 'Until one happens, nothing plans or builds BL-3' is actionable, and later agents obeyed it … The underlying design question is unresolved by construction of a halt."
- (Both readers apply the same halt semantics and land on different labels.)

### 12. grimsverk-anvil:run/web:OD-7 — should_have_asked
- A (W2a): "BORDERLINE — the answer was reachable by ordinary engineering judgement plus the ruling's own precedent … but the queue's mechanics … mean a citation was procedurally required to retire the item"
- B (W2b): "NO — the ruling itself concedes this: 'The same shape as BL-5/OD-4, and the planner's LOW classification was correct' … ordinary engineering judgement (or citing OD-4) sufficed"

## Characterization disagreements (same or adjacent label, different substance)

### 13. find_best_mobo:main:OD-6 — new_uncertainties (is BL-16 the ruling's fault?)
- A: "BL-16 — genuine consequence: the ruling fixes the join rule but is silent on cue boundaries"
- B: "BL-16 (cross-cue splits) — genuine underspecification, an artifact of how the ruling was written: it fixed the rule and was silent on its domain," adding the cost: "that gap stopped the very next steward cold … costing a full dispatch cycle and a second oracle run (OD-15)."
- (Both agree BL-17 is an artifact; they differ on whether BL-16 is a consequence of the decision or of the drafting.)

### 14. find_best_mobo:main:OD-9 — new_uncertainties
- A: "none."
- B: "none filed — but R1005's opening generalization … silently widened BL-7's `estimate` case to every stage, which the OD-9 steward later had to flag to the owner as two live behaviour changes … An artifact of broad wording."

### 15. find_best_mobo:main:OD-10 — new_uncertainties (is BL-19 an artifact?)
- A: "BL-19 — genuine consequence with an artifact edge: … the ruling's sweeping 'Every flag a subcommand documents is reachable' made `--help` a case where the rule and the shipped behaviour disagree"
- B: "BL-19 … a genuine consequence of the rule's universal wording … Not an artifact; the rule really is silent on its own hardest case."

### 16. find_best_mobo:main:OD-20 — authority
- A (M2a): "WITHIN — rules semantics and its own ledger's practice, routes the script fix to the owner"
- B (M2b): "WITHIN, at the edge — instructing 'anything that branches on it' to read an owner-owned check's exit 1 as 'no gap' reinterprets a gate's output outside the waiver mechanism … it is the shard's closest approach to overriding owner machinery."

### 17. grimsverk-anvil:run/web:OD-6 — new_uncertainties
- A (W2a): "None generated. … The oracle's log flags a vision gap ('the vision never says who the output is for')"
- B (W2b): "None with ids. … It does invite one genuine consequence the ruling does not see: R1002 promises stdout carries only 'the result value', which OD-8's log later flags as printing `inf` for a finite input that overflows during conversion — a real consequence of the contract … left unfiled."

### 18. grimsverk-anvil:run/local:OD-2 — authority
- A (La): "WITHIN — it decides nothing the design does not already say; declining an improvement proposal by pointing at owner-authored R8/§3 is the opposite of inventing scope"
- B (Lb): "WITHIN — … One caveat: BL-4 is a Proposed idea, not strictly the 'recorded contradiction between the design and reality' the preamble defines as rulable, so the oracle is adjudicating a proposal"

## Where the pairs did NOT disagree (for calibration)

On 25 of 37 rulings the two readers matched on every field label. In particular both readers of every shard independently agreed that: no ruling anywhere is EXCEEDED by consensus; no ruling anywhere is judged "DID NOT" resolve; the three owner-reserved anvil gaps (precision, syntax, batch format) were YES-escalations; mobo OD-1/OD-3, anvil web OD-3/OD-4, and anvil local OD-2 were escalations whose answers already existed; and mobo OD-16/OD-17 and anvil web OD-8 are the corpus's clearest length-versus-content mismatches.
