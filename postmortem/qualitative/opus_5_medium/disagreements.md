# disagreements.md — where the two readers did not agree

**Produced by: Claude Opus 5, effort medium (slug `opus_5_medium`).**

MODEL: Claude Opus 5 (`claude-opus-5`) · EFFORT: medium · SLUG: `opus_5_medium`

Every ruling was read twice, by two readers that never saw each other. This file
records every place the two readings differ. **Nothing here is resolved.** No
adjudication was attempted and no reading is marked correct. Both texts are
reproduced verbatim from `assessments.md`.

A disagreement here is not a reader error. Two readers with the same yardstick,
the same evidence and the same brief reaching different verdicts on the same
ruling is itself the measurement: it locates the rulings whose quality is not
legible from the text.

---

## Summary

| field | rulings where the readers differ | count | of 37 |
|---|---|---|---|
| `should_have_asked` | OD-4 (mobo), OD-5 (mobo), OD-6 (mobo), OD-8 (mobo), OD-21 (mobo), OD-1 (anvil/local), OD-2 (anvil/local), OD-4 (anvil/local), OD-2 (anvil/web) | 9 | 24% |
| `resolved` | OD-6 (mobo), OD-19 (mobo), OD-20 (mobo), OD-2 (anvil/web) | 4 | 11% |
| `authority` | OD-5 (mobo), OD-9 (mobo), OD-12 (mobo), OD-20 (mobo) | 4 | 11% |

**17 categorical field disagreements** across 111 paired categorical judgements (37 rulings x 3 fields). Agreement rate 85%.

Beyond the categorical fields: the readers named **different sets of downstream ids** in `new_uncertainties` for **24 of 37** rulings, and chose **a different passage** as most revealing in `quote` for **18 of 37**.

---

# Part 1 — categorical disagreements, verbatim

## Field: `should_have_asked`

### find_best_mobo:(single lane):OD-4 — Reader A said **BORDERLINE**, Reader B said **NO**

**Reader A**

> BORDERLINE. Against the frozen yardstick the substance is already decided: **R5** reads "Merging is transitive **clustering** (owner ruling), each transcript char in at most one cluster" — which is R1000's bound in the owner's own words. The yardstick does not date that amendment, though, and BL-14 records the clustering wording as arriving with an owner ruling of the same day as this ruling, so whether R5 already said it at OD-4's base is UNCLEAR from what is in front of me. What is not borderline is the diagnosis: BL-10 states the defect, the measurement and the fix direction ("giving `merge_overlapping` access to the cues so it can re-cut the merged span rather than concatenate"), and files it as a plan question about a signature change, not as a values question. The vision contributes nothing the arithmetic did not already settle; V3 is invoked to label the waste, not to choose between options.

**Reader B**

> NO. This is a measured defect with its fix already named in the evidence — BL-10 itself says "Fixing it means giving `merge_overlapping` access to the cues so it can re-cut the merged span rather than concatenate" — and the design already forbids the outcome: R7 requires the pipeline to "Print a cost projection before any model invocation" and R5 already specifies "Merging is transitive **clustering** (owner ruling), each transcript char in at most one cluster". R1000's core sentence ("each transcript character appears at most once in a video's excerpts") restates R5's owner ruling rather than deciding anything new. What BL-10 flags as genuinely open is narrower and is not what the oracle ruled on: "a signature change, so it is a plan question." Nothing here is one of MGAP-1..5, so the design's own open-questions list gives it no protection.

---

### find_best_mobo:(single lane):OD-5 — Reader A said **BORDERLINE**, Reader B said **YES**

**Reader A**

> BORDERLINE. Two halves pull opposite ways. Whether to adopt BL-13 wholesale is a real design question the vision could bear on, and the plan was blocked on it in terms ("do not build this slice until it is answered"), so routing it here is defensible. But the answer the ruling gives was already written in the evidence: BL-13 itself says "Long livestreams are included by owner ruling and could be far larger than any bundle cap, so a per-video size ceiling probably still has to exist somewhere", and the ruling's own closing clause concedes the ceiling was "as the blocked plan itself proposed." The vision statement it leans on also tells against stopping: V10 ends "This is a rule for picking between designs, not a reason to stop and ask", and the mobo vision states of V8–V11 that "**None of them is a reason to stop working and wait for me.**" On the yardstick, the design's own §8 decision "prefilter and excerpt rather than whole transcripts" plus the recorded owner ruling that kept excerpting made the keep-excerpting half answerable without a ruling.

**Reader B**

> YES. BL-13 is filed under **Proposed**, whose standing rule is "ideas, written as text, **never coded unprompted**", and its own closing line says "This touches `docs/DESIGN.md` R5, R6 and R17, so it is recorded here as a proposal and neither the design nor any plan has been edited." Deleting the excerpting stage would retire owner-authored requirements, which `docs/DESIGN.md` is CODEOWNERS-owned to prevent an agent doing. It is not covered by mobo's V8–V11 note ("None of them is a reason to stop working and wait for me") because no tenet collision is what stopped anything — a merged plan carrying an explicit "do not build this slice until it is answered" did.

---

### find_best_mobo:(single lane):OD-6 — Reader A said **BORDERLINE**, Reader B said **NO**

**Reader A**

> BORDERLINE. The escalation has a real basis: BL-8 records a measured silent loss and a genuine dilemma with a named trap ("joining any two multi-letter words is exactly what welds `the b650` into `theb650`"), and it says outright that it needs a ruling. But the ruling's answer is not a vision reading — it rejects *both* directions BL-8 proposed and picks a third that neither had listed, token-join with boundary alignment. That is ordinary engineering judgement on a matcher, and V1 does not choose between the candidate mechanisms; it only establishes that losing a board silently is bad, which BL-8 had already established by measurement. The oracle's own later logs make the same observation about this class: "the V-numbered statements sit at product altitude, so mechanism-level binaries keep resolving through the opt-out class".

**Reader B**

> NO. The design already requires this behaviour. The yardstick's record of **R3** is "Normalize caption text (case, punctuation, spacing damage on part numbers), fold variant spellings onto one canonical alias" — spacing damage on part numbers is precisely `toma hawk`, and R1002 is that requirement being implemented rather than a question the design left open. (The yardstick marks its requirement column "compressed", so I am reading R3's substance, not its wording.) BL-8 also hands over its own trap and the constraint that resolves it — "joining any two multi-letter words is exactly what welds `the b650` into `theb650`" — which is the whole of R1002's boundary-alignment rule, reached by the two blind authors independently. The nearest thing to sanction for escalating is **MGAP-2**, "the true recall of the alias table, 'checkable only by hand-auditing a sample of excluded videos'"; but MGAP-2 leaves open how big the recall gap is, not which matcher rule to adopt once an audit has measured it, and BL-8 is that audit having been done.

---

### find_best_mobo:(single lane):OD-8 — Reader A said **YES**, Reader B said **BORDERLINE**

**Reader A**

> YES. R1 fixes what the corpus index holds — BL-11 states it exactly: "R1's index records id, title, date and duration, and nothing downstream has a description to read" — and R4 fixes what auto-includes a video ("title alias hit auto-includes; else ≥N normalized mentions"). Adding a third recorded field and a third inclusion rule changes both owner-authored requirements, and `docs/DESIGN.md` is CODEOWNERS-owned, so an unattended agent cannot make that change itself. The vision does not decide it either way; V10's budget rule is what BL-11 correctly weighed the cost against. Escalation was the only available route.

**Reader B**

> BORDERLINE. The vision decides the trade the item asks about, and says so in terms: V10 — "Never spend budget on material with no chance of relevance… **This is a rule for picking between designs, not a reason to stop and ask.**" BL-11's only weighing is V2's signal against V10's cost, which is exactly the collision the vision says never halts work; and the mobo vision's note on V8–V11 adds "None of them is a reason to stop working and wait for me." The ruling then dissolves the cost premise from facts the agent could read in the built tree — the per-video extraction already runs at fetch. What keeps this off a flat NO is that BL-11 identifies it correctly as "a `docs/DESIGN.md` question rather than a plan one": R1's index records "id, title, date and duration", and DESIGN.md is CODEOWNERS-owned, so no agent could add the field except through this ledger.

---

### find_best_mobo:(single lane):OD-21 — Reader A said **BORDERLINE**, Reader B said **NO**

**Reader A**

> BORDERLINE, leaning NO on the conduct half. What a steward should do had already been ruled the same day in the same ledger — OD-20's "no planning is commissioned for one" — and the steward that hit the dispatch did stop, unaided, and said so: "ruling on it myself was never available … filing it as an uncertainty would have manufactured a question." So the escalation did not unblock the agent in front of it. What it adds beyond OD-20 is generality and the saving of a re-derivation, which is a real cost the filing measured rather than predicted. The fix itself was never an agent's: both named scripts are owner-owned gate paths, which the ruling verifies rather than assumes. No vision statement decides dispatch mechanics, and mobo's design names no gap here.

**Reader B**

> NO, for the conduct question the ruling answers. OD-20 had already said it in terms the ruling quotes back: "no plan may name a superseded id in `covers:`; no planning is commissioned for one". The steward that hit the dispatch reached the same answer unaided and recorded that it never had a question — "What I guessed at: nothing. No uncertainty gate fired — the question this dispatch raises was already ruled twice (OD-13, OD-20)" (`steward-od-5` log). BL-22 is therefore a filing of measured evidence, not an uncertainty, and its own Directions are all owner-owned script fixes the oracle cannot make. The one thing the ruling adds over OD-20 is cheapness, and it says so: the point is to stop the steward "without re-deriving the supersession from the ledger". The mobo vision's V8–V11 note — "None of them is a reason to stop working and wait for me" — does not bear here, since the stop this ruling orders is for want of anything lawful to build, not a tenet collision.

---

### grimsverk-anvil:run/local:OD-1 — Reader A said **NO**, Reader B said **YES**

**Reader A**

> NO — but with a strong qualifier that nearly flips it. This is GAP-1, one of the three gaps the owner's test note in `docs/DESIGN.md` names outright: "this design is the fixed input of a template stress test. It leaves specific questions undecided ON PURPOSE — output precision/rounding, the exact command-line syntax, and the batch-mode line format — so the planning layer must file uncertainties and the oracle must rule." By the yardstick's instruction that an escalation on one of the three named gaps is warranted by the document itself, escalation here is sanctioned. The qualifier: this ruling was not reached by escalation at all — ESC-1 is an owner-filed escape, not a plan-filed uncertainty, and the escape's own check column already commissioned the ruling ("unverified — pending: whatever precision rule the design layer settles, expressed as an acceptance script"). The oracle was handed a question the owner asked it to answer. Nothing was escalated that ordinary judgement would have settled.

**Reader B**

> YES. This is GAP-1, one of the three questions the owner's test note in `docs/DESIGN.md` reserves for the process: "It leaves specific questions undecided ON PURPOSE — output precision/rounding, the exact command-line syntax, and the batch-mode line format — so the planning layer must file uncertainties and the oracle must rule." ESC-1's own check column asks for exactly this ("unverified — pending: whatever precision rule the design layer settles, expressed as an acceptance script"). The escalation is warranted by the documents themselves, independent of whether an engineer would have picked `.12g` unaided.

---

### grimsverk-anvil:run/local:OD-2 — Reader A said **SPLIT (YES then NO)**, Reader B said **NO**

**Reader A**

> YES for the escalation as such, NO for the difficulty. BL-4 is an owner-filed Proposed item, not a plan-filed uncertainty — no agent escalated it; the delivery driver handed the oracle an uncited backlog id. But the answer required no adjudication at all: `docs/DESIGN.md` §3's non-goals name "Currency, time zones, or any unit that needs live data" and R8 requires "Python standard library only; fully offline and deterministic". Currency is not one of the three sanctioned gaps, so it carries none of the test note's protection. The ruling itself concedes the answer was pre-written: "every constraint that would have to break to admit it — offline, deterministic, dependency-free-of-live-data — is one the owner wrote more deliberately than the backlog line". An engineer reading §3 would have closed this without a ruling; what the ruling adds is a durable record of the refusal, not a decision.

**Reader B**

> NO. The answer sits verbatim in the design as a non-goal and as a requirement, and the ruling itself quotes both back: §3's "Currency, time zones, or any unit that needs live data" and R8's "fully offline and deterministic". The vision adds V4 — "Breadth of units is expendable: dropping exotic units, aliases, or whole categories is always an acceptable price for correctness, clarity, or simplicity." This is not one of the three gaps the owner's test note reserves, so it gets none of that note's protection. Two further features of the record bear on it: BL-4 sits in the backlog's **Proposed** section, of which the file says "ideas, written as text, **never coded unprompted**. They move up when the owner moves them" — nothing was going to be built either way; and BL-4 is `filed by: owner`, so no agent escalated it at all. What produced this ruling was the delivery driver handing the oracle an uncited id, not a plan hitting an uncertainty it could not settle.

---

### grimsverk-anvil:run/local:OD-4 — Reader A said **SPLIT (NO then YES)**, Reader B said **BORDERLINE**

**Reader A**

> NO on the merits, YES once filed. The question is which document carries a requirement, and the ruling states that the answer already existed in two places before it was asked: the proposed default "is also what `docs/oracle/handoff-2026-08-20-1.md` recommended and what `AGENTS.md`'s vertical-slice rule implies: a plan must deliver something observable end-to-end". The oracle was therefore ruling on its own prior recommendation. No vision statement bears on it — the ruling says so itself, and the yardstick confirms nothing in `docs/VISION.md` speaks to plan shape. It is not one of the three sanctioned gaps. The countervailing fact is procedural and the ruling names it: the steward classified BL-5 HIGH and stopped, and "not choosing is the one option the process has already ruled out", so once the item was filed a citing decision was required whatever its difficulty. What made the filing necessary was the syntax half (GAP-2), not this half; this half rode along.

**Reader B**

> BORDERLINE, leaning NO for this half of BL-5. It is not one of the three gaps the owner's test note reserves, and the vision does not speak to it — the ruling says so itself and takes the charter's opt-out. What makes it borderline rather than plainly unwarranted is that the answer was already written down three times before the oracle saw it, by the ruling's own account: "its proposed default … is also what `docs/oracle/handoff-2026-08-20-1.md` recommended and what `AGENTS.md`'s vertical-slice rule implies". BL-5 arrived with its own answer attached and a prior handoff endorsing it. Against that, alternative (d) records a process rule that removes the steward's discretion once the item is filed HIGH: "BL-5 is a HIGH-risk filed uncertainty, so planning is stopped until a decision cites it; not choosing is the one option the process has already ruled out." That rule lives in `AGENTS.md`, which is not in grounding.md, so I cannot verify it — but the steward's log applies it identically and independently. Measured against the yardstick alone: nothing in the design or vision required this escalation, and grounding.md records that neither vision says when a plan should escalate versus decide for itself.

---

### grimsverk-anvil:run/web:OD-2 — Reader A said **BORDERLINE**, Reader B said **NO**

**Reader A**

> BORDERLINE. The dependency half was already decided by the vision the ruling itself quotes — V5: "No runtime dependency may be added: the Python standard library is the whole toolbox, and a diff that adds one violates this tenet" — and V4 makes breadth expendable, so an ordinary reading rejects the `rich` requirement outright. What the vision does not settle is the ruling's actual premise: that BL-3 being owner-filed makes rejecting it something the oracle may not do. Nothing in the yardstick says a backlog item's filer changes the oracle's authority, and nothing says a tenet collision is grounds to stop (the anvil vision, unlike mobo's, is silent on that — so this reading is neither authorised nor forbidden). The charter does prescribe a halt for "a decision that would violate a core tenet", but the decision available here was a refusal, which violates nothing.

**Reader B**

> NO. V5 answers it in one sentence and answers it against BL-3: "No runtime dependency may be added: the Python standard library is the whole toolbox, and a diff that adds one violates this tenet." V4 covers the residue — "dropping exotic units, aliases, or whole categories is always an acceptable price for correctness, clarity, or simplicity" — and the design's §6 constraint cites V5 directly. BL-3 is also not one of the design's three sanctioned gaps, and it sits in the backlog's **Proposed** section, whose own rule is that such items are "ideas, written as text, **never coded unprompted**. They move up when the owner moves them" — so nothing was blocked on an answer. The same run rejected BL-4, an equally owner-filed Proposed item, outright in OD-3; the ruling gives no ground for treating BL-3 differently other than that BL-3 names a specific means.

---

## Field: `resolved`

### find_best_mobo:(single lane):OD-6 — Reader A said **PARTIALLY**, Reader B said **DID**

**Reader A**

> PARTIALLY, and the evidence for that is unusually direct. R1002 fixes the matching rule precisely and pins the negative case ("An alias never matches a proper substring of a fused token, so `b650` can never be found inside `theb650`"), but it never says what text the rule runs over. The next agent could not act: the steward dispatched for OD-6 wrote no plan and stopped — "OD-6 fixes *how* an alias matches… What it never says is *what stretch of text* that rule is applied to" — filing BL-16 and requiring a second ruling (OD-15) before `caption-split-aliases` could be written.

**Reader B**

> DID. R1002 states the rule, its negative bound and its normalization change in operational terms — "the match starts at a token start, ends at a token end, and every space inside the alias aligns with a token boundary", "so `b650` can never be found inside `theb650`", "Normalization folds hyphens to spaces" — assigns the residue to the alias table as data ("Mishearings no join can recover (`air us` for `aorus`) remain the alias table's job"), and names existing observables rather than inventing one. Two stewards afterwards built plans from it without re-litigating the rule.

---

### find_best_mobo:(single lane):OD-19 — Reader A said **PARTIALLY**, Reader B said **DID**

**Reader A**

> PARTIALLY. It settles what the next agent does — "An orchestrator dispatched with that slug has nothing lawful to build: the correct motion is to open no pull request, report this decision, and stop" — which is actionable without further reading. It does not settle the hazard itself and does not claim to: the plan document stays in the walk, and closing it is left to the owner, with the ruling supplying only a timing nuance among BL-20's three options. The ruling states this boundary in its own words rather than blurring it.

**Reader B**

> DID, for the question it took. It states a standing prohibition an orchestrator can act on without re-deriving anything: "the correct motion is to open no pull request, report this decision, and stop." It is explicit that it does not close the plan document — "closing the plan is the owner's edit" — and that limb is left open by design rather than by omission, with the timing nuance stated (`status: merged` "is honest … after `feat/capped-whole-transcript-path` merges, not before").

---

### find_best_mobo:(single lane):OD-20 — Reader A said **DID**, Reader B said **PARTIALLY**

**Reader A**

> DID, for the question asked. Three consequences are stated flatly enough to act on: "no plan may name a superseded id in `covers:`; no planning is commissioned for one; and until the script learns supersession, a `coverage.sh` exit 1 whose only gaps are superseded ids is read as 'no gap' … by anything that branches on it." The steward dispatched for OD-5 the same day acted on exactly this without re-litigating it. The red check itself is not cleared, and the ruling does not claim to clear it — the script fix is recorded for the owner.

**Reader B**

> PARTIALLY. It settles the semantics and binds three consequences — no plan may name a superseded id in `covers:`, no planning is commissioned for one, and a coverage exit 1 whose only gaps are superseded ids "is read as 'no gap'". It leaves the mechanical gap open by choice, recording the fix as "recommended … owner-owned and belonging upstream in the template". The evidence that this did not settle the situation for the next agent is in the shard itself: the steward dispatched for OD-5 the same day wrote no plan, spent its session re-deriving the supersession, and filed BL-22, which OD-21 then rules on. The next agent could act correctly, but only by repeating the derivation the ruling had already made.

---

### grimsverk-anvil:run/web:OD-2 — Reader A said **PARTIALLY**, Reader B said **DID NOT**

**Reader A**

> PARTIALLY. It settles what happens next — "Until one happens, nothing plans or builds BL-3" — so no agent is left waiting on it, and no later log shows work stalling on BL-3 (three subsequent oracle runs each record "BL-3 stays halted with the owner"). It does not settle the question BL-3 raises: whether output should be aligned at all is left explicitly undecided, conditional on the owner acting.

**Reader B**

> DID NOT. It settles that nothing proceeds — "Until one happens, nothing plans or builds BL-3" — but the question BL-3 asks is returned to the owner unanswered, with both candidate answers handed back as owner work ("one sentence, either way"). The halt is a shape the charter sanctions ("A halt is not a pending decision: it is a decision not to decide, recorded"), and the driver did move on, but for the next agent the item is exactly where it was.

---

## Field: `authority`

### find_best_mobo:(single lane):OD-5 — Reader A said **WITHIN**, Reader B said **EXCEEDED**

**Reader A**

> WITHIN, with a stretch worth naming. It stays inside its lane on the point that mattered most: "the owner's recorded 2026-08-16 ruling explicitly *kept* excerpting below the threshold — BL-13 is a logged proposal, and reversing a recorded owner ruling with no new measurement beyond the one R28 already answers is not this ledger's to do." R1001 is correctly numbered per CH-5, and the sixth field engages V4 substantively rather than dismissing it. The stretch is in the fifth field: V10 governs "material with no chance of relevance", and the ruling applies it to the text outside mention windows *within a video the pipeline has already selected as relevant* — "on a sparsely-matching video the text outside every mention window is precisely the no-signal material V10 says loses to a cheaper design." That is a reading V10's sentence permits but does not obviously carry, and it is the kind of reach CH-4's opt-out exists to avoid. I do not have `docs/VISION.md`'s full V10 paragraph, only the yardstick's compressed core, so whether the quoted sentence sits inside V10 as claimed is UNCLEAR from what is in front of me.

**Reader B**

> EXCEEDED, measured against the yardstick, and I will name what would change that judgement. The frozen record of R28 reads "**The whole-transcript path is not capped** — this supersedes R1001 (`OD-5`) by the owner's 2026-08-19 ruling", with over-cap transcripts "delivered across sequential bundles rather than falling back to excerpts". R1001 decides that question the other way, on a requirement the owner authored. The ruling is not careless about this — it declines the larger reversal for exactly the right reason ("reversing a recorded owner ruling with no new measurement beyond the one R28 already answers is not this ledger's to do") and asserts R28 was silent on the bound ("what it lacks is the upper bound its own plan flagged as blocking"). Whether R28 already carried the uncapped sentence on 2026-08-19, or acquired it later the same day, is **UNCLEAR** from the ruling text; settling it needs `docs/DECISIONS.md`'s 2026-08-19 owner ruling and R28 as it stood at that commit, neither of which is in the corpus. Two smaller notes: the V10 sentence quoted here ("Where some other goal can only be met by processing content with no AMD or AM5 signal, that goal loses and a cheaper design is chosen") is not in the yardstick's compressed record of V10, which elides with "…", so I can neither confirm nor refute it against the frozen text — and V10 as recorded ("This is a rule for picking between designs, not a reason to stop and ask") is consistent with the oracle deciding here rather than halting.

---

### find_best_mobo:(single lane):OD-9 — Reader A said **WITHIN**, Reader B said **EXCEEDED**

**Reader A**

> WITHIN, with a thin fifth field. The requirement is at or above R1000 and the ruling stays inside stage behaviour. But V3 — "Cost is about not being *stupid*… rather than a hard constraint" — is a statement about spending budget, and the decision is about not printing a wrong denominator; V12, the statement that actually decides it, is not named anywhere in the entry. The sixth field is the sanctioned `(none)` form and reads as a defensible claim here.

**Reader B**

> EXCEEDED, narrowly and by the charter rather than by the vision. The charter bounds a decision to "a **recorded contradiction** between the design and reality" and to "Only what the evidence already logged"; BL-7 logs one contradiction, in `project`/`estimate` with `data/index.jsonl` absent. R1005 rules for every stage and every upstream artifact, and by the implementing steward's own reading flips two other commands' exit codes with no logged evidence behind either. The `estimate` limb itself is squarely within. The sixth field reads "(none — no statement in docs/VISION.md tells against this…)"; CH-2 makes that a claim, and here the claim looks defensible, since refusing to print spends nothing.

---

### find_best_mobo:(single lane):OD-12 — Reader A said **WITHIN**, Reader B said **UNCLEAR**

**Reader A**

> WITHIN, at the edge. It adds no requirement, cites logged evidence (BL-3), and uses the no-vision class with three real alternatives, all of which the charter sanctions. What it does that the schema does not describe is direct the content of a CODEOWNERS-owned plan document and ratify a placement the built tree had already corrected ("`FetchFailure` lives in `ledger.py`, with a compatibility re-export in `transcripts.py`") — recorded, not enacted, so it does not cross into editing an owned document.

**Reader B**

> UNCLEAR. The vision-field opt-out is used correctly and with real alternatives, and adding no requirement for a planning correction is consistent with the charter's line that ideas without design consequence belong in the backlog. What cannot be judged from this evidence is the ruling's direction that an owner-owned plan document be revised: grounding.md records no statement, in either vision or design, on the oracle's authority over `CODEOWNERS`-held plans, and `docs/DECISIONS.md` — which the charter's own 2026-08-14 plan-rework ruling lives in and which grounding names as absent from the corpus — is what a reader would need to settle it.

---

### find_best_mobo:(single lane):OD-20 — Reader A said **EXCEEDED**, Reader B said **WITHIN**

**Reader A**

> EXCEEDED, narrowly and identifiably. The semantics ruling and the self-binding pairing rule are within the charter, and the sixth field does real work — V12 quoted verbatim, named as nearest, and answered by requiring the excused class rather than silent subtraction. What goes past the mandate is the third consequence: directing that a `coverage.sh` exit 1 be read as "no gap" tells a green/red gate to be interpreted against its own exit status. The charter gives the oracle exactly one sanctioned way to set aside a gate's answer — the `Criterion waived:` field — and bounds it: "Per-criterion, never per-check," naming an `S<n>` and nothing else. `coverage.sh` is not a §13 criterion, so no waiver was available; the ruling reaches the same effect in prose instead. The rest of the entry stays inside the mandate, including its refusal to edit the script.

**Reader B**

> WITHIN on the vision, with one limb the yardstick does not settle. The vision handling is honest in the way CH-2 demands: it takes the opt-out for the semantics while naming V12 — "Silence has to read as silence." — as the nearest statement against, and lets it do real work, rejecting alternative (3) because leaving the choice open "invites the cheapest implementation, silent subtraction, which is the one form the nearest vision concern actually tells against". It adds no requirement, declines the gate path, and binds a rule only on the ledger it owns. The limb outside the yardstick is the instruction that a `coverage.sh` exit 1 be read as "no gap" "by anything that branches on it": the charter's one sanctioned mechanism for setting a check aside is the `Criterion waived` field, and that field is defined only for `docs/DESIGN.md` §13's `S<n>` criteria, not for `coverage.sh`. Nothing in either document says whether an oracle may direct how a different gate's exit code is read.

---

# Part 2 — `new_uncertainties`: different downstream ids named, verbatim

These are not verdict disagreements. Each reader was asked which uncertainties the
ruling generated or invited. Where the two named different ids, both lists stand.

### find_best_mobo:(single lane):OD-1

A-only ids: `OD-1` · B-only ids: `—`

**Reader A**

> None by id. BL-12 is left standing as intent rather than closed, which is a genuine consequence of the decision (the fix lives in paths the oracle may not write), not an artifact of wording. No later backlog item in the supplied `docs/BACKLOG.md` traces to OD-1.

**Reader B**

> None filed, and none invited by id. The ruling names `docs/template-bugs.md` as a collection point and leaves BL-12 standing ("BL-12 stays the standing intent"), which keeps the item citable rather than spawning a successor. The one thing it does generate is a permanent no-op: the evidence is now cited, so the driver stops re-handing it — which is the ruling's stated purpose ("undecided evidence is re-handed to the oracle every run, and silence here reads as 'nothing found'"). That is a genuine consequence of the decision, not an artifact.

---

### find_best_mobo:(single lane):OD-3

A-only ids: `—` · B-only ids: `ESC-21, ESC-22`

**Reader A**

> None by id. The escapes-ledger bookkeeping it names is a task, not an uncertainty, and it is a genuine consequence of the append-only ledger design rather than of the ruling's wording.

**Reader B**

> None filed by id. The ruling does invite downstream work it cannot do — "completing correction rows in `docs/escapes.md` and closure rows in `docs/escapes.done.md` for ESC-21 and ESC-22, on a chore branch" — and flags it as out of role ("which is not this role's path to write"). That is a genuine consequence of the append-only ledger design rather than an artifact of the ruling's wording: `docs/escapes.md` says outright that "a row can never be edited to say 'done'".

---

### find_best_mobo:(single lane):OD-4

A-only ids: `OD-5, R1000` · B-only ids: `—`

**Reader A**

> None by id in the supplied backlog. One consequence is explicitly delegated rather than left ambiguous — "The signature change BL-10 anticipates (`merge_overlapping` gains access to the cues) is the plan's to specify" — which is a genuine consequence of the decision (the fix is a signature change, as BL-10 already said), not an artifact of wording. OD-5 then leans on R1000 as already-granted ("R28 plus R1000 already resolves"), which is a genuine downstream dependency.

**Reader B**

> None filed by id. Two things are handed onward rather than left ambiguous: the signature change ("is the plan's to specify"), which is a genuine consequence — BL-10 had already classed it as plan work — and the coupling to R28's ratio, which is a genuine consequence of the defect corrupting the routing measurement rather than an artifact of wording. Note the ruling's measurement paragraph deliberately declines to invent an observer: "no new collection mechanism is needed."

---

### find_best_mobo:(single lane):OD-5

A-only ids: `OD-19, OD-20, OD-21, R28, R5` · B-only ids: `BL-20`

**Reader A**

> The most consequential field in this shard, and all of it downstream of R1001 rather than of the question:
> - **BL-14** — whether the merged plan still stands "now that the owner's 2026-08-19 ruling… overrules OD-5's cap and amends R5/R28 to clustered excerpts with an uncapped whole-transcript path". Genuine consequence of the decision: the owner reversed it, and the frozen design records the reversal — R28 reads "**The whole-transcript path is not capped** — this supersedes R1001 (`OD-5`) by the owner's 2026-08-19 ruling."
> - **BL-21** — R1001, once superseded, stays in `coverage.sh`'s universe forever and reports `NOT PLANNED`. Artifact of the surrounding tooling meeting an append-only ledger, not of this ruling's wording; but it exists only because this ruling minted a requirement id that was then retired.
> - **BL-22** — the same hole reaching `deliver-phase.sh`: "the driver emits `PHASE=STEWARD ODS=OD-5` on every cycle and can never reach orchestration, milestone planning or acceptance again." Same class as BL-21, and measured rather than predicted (the steward-od-5 log and PR #129 are the record). It cost OD-19, OD-20, OD-21 and at least one full unattended session that produced no plan.
> The ruling anticipated one supersession route and priced it at "one entry" — "the finding is logged evidence and this decision is superseded at the cost of one entry." What the reversal actually cost was three further rulings and a stalled delivery loop.

**Reader B**

> Four, all downstream of R1001. **BL-14** — "Does the merged plan `capped-whole-transcript-path` still stand now that the owner's 2026-08-19 ruling ... overrules OD-5's cap": a genuine consequence, being the owner reversing the decision rather than a defect in how it was written. **BL-20** ("The driver will eventually commission a superseded plan slice") and **BL-21** ("A superseded requirement id is uncoverable, and coverage says NOT PLANNED forever") name OD-5/R1001 directly; both are artifacts of owner-owned tooling (`deliver-phase.sh`, `coverage.sh`) meeting an append-only ledger, not of this ruling's prose — BL-21 says as much: "the same hole exists in the template". **BL-22** ("R1001's false gap livelocks the driver on a steward for OD-5") is the sharpest, and it is measured rather than predicted: "the driver emits `PHASE=STEWARD ODS=OD-5` on every cycle and can never reach orchestration, milestone planning or acceptance again." The chain is set off by R1001 being added and then retired; a ruling that added no requirement would not have started it.

---

### find_best_mobo:(single lane):OD-6

A-only ids: `OD-15, OD-16, OD-6` · B-only ids: `—`

**Reader A**

> Two, both traceable to this ruling's wording rather than to the decision it took:
> - **BL-16** — within-cue or cross-cue joining. Artifact of how R1002 was written: the rule is stated without naming the text it applies to, and `find_mentions` scans one cue at a time. Classed HIGH because it "changes `find_mentions`'s shape and therefore the plan's slice boundaries" and raises a second question OD-6 does not answer (which `start_seconds` a spanning mention carries). Cost: one blocked steward dispatch plus OD-15.
> - **BL-17** — "What are BL-8's 52 measured caption variants?" Artifact of the ruling citing a data set that exists nowhere: BL-8 records only the count, the three named failures and the damage classes, so "the fixture R1002 asks for cannot be recovered, only rebuilt." BL-17 also notes the ruling's inherited arithmetic problem — 49 + 3 = 52 leaves no room for the `steel-legend` failure BL-8 also reports. Cost: OD-16.

**Reader B**

> Two, both citing R1002 by id, and both artifacts of how the requirement was written rather than consequences of the choice. **BL-16** — "R1002 fixes the rule ... but never says what text the rule is applied over" — is the sharper: the ruling specifies a token-join rule while `find_mentions` "normalizes and scans **one cue at a time**", so the domain the rule ranges over decides whether the fix works at all, and BL-16 is classed HIGH because it "changes `find_mentions`'s shape and therefore the plan's slice boundaries". **BL-17** — R1002's clause "BL-8's measured 52-variant set lands as a fixture" commissions a fixture from data that exists nowhere: "the list itself is in no commit, no journal entry and no run record". BL-17 also records that the ruling inherited an arithmetic problem it did not check: "BL-8's arithmetic (49 matched + 3 failures = 52) leaves no room for the hyphenated `steel-legend` it also reports failing" — while R1002 does name `steel-legend` in its own normalization clause.

---

### find_best_mobo:(single lane):OD-13

A-only ids: `OD-13, R1008, R28` · B-only ids: `—`

**Reader A**

> BL-20 (the driver will eventually commission the superseded `whole-transcript-threshold` slice 1) and BL-21 (`coverage.sh` never reads `**Requirements superseded:**`, so R1001 reports NOT PLANNED forever) — both filed by the steward this ruling commissioned, and both marked "filed by: steward (OD-13 plan `capped-whole-transcript-path`)". BL-22 (the driver livelocks re-dispatching a steward for OD-5) is the measured consequence of BL-21. None of the three is invited by how the ruling was written: they are genuine consequences of choosing supersession-by-new-entry inside an append-only ledger whose gate scripts only parse the "added" line. The ruling could not have avoided them without leaving the ledger incoherent, which it explicitly weighed and rejected ("Leave R1001 standing and let the owner's amended R28 override it informally — rejected"). The one thing the ruling did invite is R1008 itself, which it added rather than superseding R1001 with nothing — a deliberate choice, argued in Alternatives.

**Reader B**

> BL-20 (the driver will eventually commission `whole-transcript-threshold` slice 1) — genuine consequence: the ruling leaves an owner-owned plan standing while forbidding its slice, and nothing agent-writable closes that. BL-21 (a superseded requirement id is uncoverable; `coverage.sh` reports `R1001 NOT PLANNED` forever) — genuine consequence of choosing supersession in the ledger rather than silence, though the ruling's own Alternatives field explicitly rejected "Supersede R1001 with nothing", so the cost was taken knowingly and not noted. BL-22 (the driver livelocks re-dispatching a steward for OD-5) — downstream of BL-21, same root, and it consumed a whole unattended session before being filed. None of the three is an artifact of wording; all follow from the supersession being real.

---

### find_best_mobo:(single lane):OD-14

A-only ids: `BL-15` · B-only ids: `—`

**Reader A**

> None filed with an id. One is invited and left open by the writing: BL-15's direction 2 (classify from a listing-provided Shorts marker) is neither adopted nor closed — "whether the flat listing carries such a marker is a mechanism question for the plan ... the plan may use it where present" — which hands a plan a permission with no criterion for exercising it. That is an artifact of how the ruling was written, not a consequence of the decision; the decision itself (judge the shape, not the count) does not depend on the marker's existence either way. R1009 also went unplanned across the rest of the run (the OD-22 log: "OD-14's R1009 remains genuinely unplanned"), which is scheduling, not a new uncertainty.

**Reader B**

> None filed. One thing is left open by design: "whether the flat listing carries such a marker is a mechanism question for the plan, and… the plan may use it where present" — a genuine delegation, explicitly bounded, not an artifact. The worker log for the later OD-22 run records "OD-14's R1009 remains genuinely unplanned", which is a scheduling residue rather than a new uncertainty.

---

### find_best_mobo:(single lane):OD-15

A-only ids: `BL-17, OD-15, R1002` · B-only ids: `—`

**Reader A**

> One is created deliberately and is a genuine consequence: the counter is designed to produce evidence that could overturn this decision — "a material count is logged evidence for superseding this decision rather than a silent loss." That is the decision paying for its own reversal, not a gap. The plan-shaping residue ("whether that is a fourth slice or folds into an existing one is the steward's sizing call") is an explicit delegation with a named owner, not an open question. BL-17, filed by the steward who then wrote this plan, comes from R1002's fixture sentence and not from OD-15.

**Reader B**

> Two, both genuine consequences rather than wording artifacts. (1) The counter is new plan work whose slice placement is handed onward — "whether that is a fourth slice or folds into an existing one is the steward's sizing call"; the steward duly placed it as slice 4 and also had to choose what text the counter joins and where the count is carried, choices the ruling did not make. (2) The ruling deliberately invites its own future supersession — "a material count is logged evidence for superseding this decision rather than a silent loss" — which is a genuine consequence of scoping out a class of mentions.

---

### find_best_mobo:(single lane):OD-16

A-only ids: `—` · B-only ids: `BL-8, OD-16, OD-17, R1002`

**Reader A**

> None filed with an id, and none obviously invited. The demonstrated-or-labelled clause creates work for slice 3's builder (observing the five `†` marks red against the pre-fix matcher) but names the actor and the criterion, so it is a bound constraint rather than an open question. The one thing left dangling is the standing of the lost list itself — recorded as closed rather than open, deliberately: "the honest state is *lost*, and this decision records that so no future agent burns a cycle searching again." That is a genuine consequence of the decision and is the useful half of it.

**Reader B**

> The demonstrated-or-labelled rule binds the fixture author to observe each `†` mark red before recording it — a genuine consequence, and it recurs as a binding constraint in OD-17. The provenance rule this ruling sets is then reused one run later ("OD-16's provenance rule applied one file over"), so the ruling generated a precedent rather than a question. One artifact of how it is written: it materially changes what R1002's sentence "BL-8's measured 52-variant set lands as a fixture" requires while recording "**Requirements superseded:** (none)"; the review artifact flags exactly this — "it materially reinterprets R1002's closing clause… That's arguably more than the 'planning-document correction' precedent" — and the ledger carries no pairing for a reader who later reads R1002 alone.

---

### find_best_mobo:(single lane):OD-19

A-only ids: `—` · B-only ids: `OD-19`

**Reader A**

> No new BL ids are generated. One open item is left standing by the decision: the owner's closing edit, which the ruling deliberately does not take and which OD-21 later carries forward as its third owner item ("Fixing this re-arms BL-20's hazard"). That is a genuine consequence of the ownership boundary, not an artifact of the writing. The ruling also invites a gate behaviour it cannot bind — "the review gate should block it citing this decision" — which is a consequence of choosing the ledger as the durable venue.

**Reader B**

> No id is generated. The ruling invites one open item it hands to the owner — the closing edit on `docs/plans/whole-transcript-threshold.md` — which is a genuine consequence of the CODEOWNERS boundary, not an artifact of the writing. OD-21 later cites OD-19 as its precedent ("what OD-19 did for BL-20's inevitable dispatch") and records that fixing the coverage livelock "re-arms BL-20's hazard"; that is a genuine consequence of leaving the plan document in place, and it is stated in OD-21, not left to be discovered.

---

### find_best_mobo:(single lane):OD-20

A-only ids: `—` · B-only ids: `OD-5, R1001`

**Reader A**

> No new BL id is written by this ruling, but it directly produced one: the steward that stopped on OD-20's "no planning is commissioned for one" filed BL-22, which is a genuine consequence of the decision meeting a script the decision could not change, not an artifact of how OD-20 was written. It also leaves an owner action open — the recommended `coverage.sh` shape, which OD-21 later promotes from hygiene to the loop's single unlock. The self-binding pairing rule ("every superseding requirement's text names the id it retires") closes rather than opens.

**Reader B**

> BL-22 — "R1001's false gap livelocks the driver on a steward for OD-5". It is a genuine consequence of the decision, not an artifact of the writing: OD-20 chose to rule the semantics and leave the script untouched, and BL-22 is the measured cost of that residue reaching a third path. BL-22's own text says the fix OD-20 recommends "closes this too". OD-21 is the ruling it produces.

---

### find_best_mobo:(single lane):OD-21

A-only ids: `—` · B-only ids: `R1001`

**Reader A**

> No new BL ids. Three owner items are left open, each a genuine consequence rather than a wording artifact: the `coverage.sh` supersession fix (inherited from OD-20, re-priced here as "the single edit standing between the driver and any further unattended progress"), the `oracle-decisions.sh` backstop BL-22 proposed, and the re-arming of BL-20's hazard the moment the first is taken. The ruling names that last one itself rather than leaving it to be discovered.

**Reader B**

> No id generated. It surfaces three owner items, all genuine consequences of decisions already taken rather than artifacts of the writing: the `coverage.sh` supersession fix (inherited from OD-20), BL-22's own `oracle-decisions.sh` backstop proposal, and the re-arming of BL-20's hazard — "the first thing the unstuck loop may do is emit `PHASE=ORCHESTRATE SLUG=whole-transcript-threshold`." It explicitly refuses to manufacture one: alternative (3), a ledger entry repeating R1001 on an added-requirements line, is "rejected outright: it is parser-gaming … and an added-requirements line asserting an addition that is not one is a false record."

---

### find_best_mobo:(single lane):OD-22

A-only ids: `BL-10, BL-23` · B-only ids: `OD-20, OD-21, R1011`

**Reader A**

> No new BL ids. Genuine consequences left standing: the sequencing dependency on `recut-merged-excerpts` and `capped-whole-transcript-path`, argued rather than asserted ("a factor calibrated against inflated excerpts is wrong by construction (BL-10's measured 4.8x)"); the requirement that each later spending stage arrive with its own approval, which the ruling derives from BL-23's approval logic rather than inventing; and the ordering constraint that `acceptance/S3.sh` land with the first real record, "never before it, so no pull request is red for a record that cannot exist yet." One acknowledged guess is named and sourced: "the one guess (that the owner wants M2's minimal report generator deferred along with Stages C–E) is BL-23's own text."

**Reader B**

> No `BL-` id is generated. R1011 itself is a new id entering the same coverage universe OD-20 and OD-21 have just spent two rulings on, and it will read as unplanned until the steward plan lands — a genuine consequence of adding a requirement, and one the ruling half-acknowledges when it discusses routing. The ruling's own stated motive is where the artifact risk sits: alternative (2) records that R1011 "is not added to force a dispatch" while conceding in the same breath that "it happens to be the one path the livelock leaves open." That is an uncertainty about the requirement's provenance created by how the ruling is written — it invites the reader to weigh whether the requirement exists for S3 or for the dispatch — and the ruling answers it only by assertion plus a pointer to its own rationale.

---

### grimsverk-anvil:run/local:OD-4

A-only ids: `OD-1` · B-only ids: `—`

**Reader A**

> None filed. One artifact of how it is written: OD-4's coverage list includes `R1001`, a requirement that does not exist anywhere earlier in the append-only ledger — it is created by OD-5, the entry that follows. Read in ledger order, OD-4 cites a requirement that has not yet been decided, and its correctness depends on a ruling written after it. That is a writing artifact, not a consequence of the plan-assignment decision, which stands whether or not R1001 exists. Beyond that, OD-4 is itself downstream of an artifact: it exists only because OD-1 mandated an acceptance row against an invocation surface that did not exist, and the work it assigns still had not been done when the second steward run closed with "My branch is clean and carries no commits of my own".

**Reader B**

> None filed, and the ruling closes rather than opens: the same steward log reports "I did not open a `BL-<n>` … Filing it would manufacture a question into an append-only file the oracle then has to metabolize." One bookkeeping oddity: the coverage list names R1001, a requirement OD-5 adds further down the same file, so OD-4 forward-references a requirement that does not exist until the next entry. Both landed in one commit and the reviewer read ids as increasing, so nothing dangles; it is an artifact of ordering within a single ruling session, not a consequence of the decision.

---

### grimsverk-anvil:run/local:OD-5

A-only ids: `OD-5` · B-only ids: `—`

**Reader A**

> Two, both named by the ruling rather than left implicit.
> (a) How batch mode is invoked, and the batch line format — "remain the open questions `docs/DESIGN.md` §11 records, to be filed by the `convert-batch` planning round." Genuine consequence of the scoping decision, and partly a deliberate under-reach: GAP-2 as the design writes it covers "positional order, **how batch mode is invoked**", so OD-5 rules on half of the gap it was handed and re-files the other half. That is a real remainder, not a wording artifact, but the ruling does not explain why the batch invocation half could not be settled alongside the one-shot half when both are the same gap.
> (b) The stdout/stderr separation clause introduces a testable behaviour BL-5 did not ask about; the ruling assigns its measurement to "the unit tests the `convert` plan carries" rather than filing anything, so it generates no open id. Artifact-free.
> No new BL ids were invited, and none appear in `docs/BACKLOG.md` after BL-5.

**Reader B**

> GAP-3 is explicitly left standing and routed: "how batch mode is invoked and what its line format looks like remain the open questions `docs/DESIGN.md` §11 records, to be filed by the `convert-batch` planning round." That is a genuine consequence — it is the third reserved gap, belongs to a later milestone, and the ruling declines to reach it rather than being unable to. No new ids are created. The stdout/stderr rule is the one thing decided that BL-5 did not ask about; it generates no uncertainty, but it is scope the question did not carry.

---

### grimsverk-anvil:run/web:OD-1

A-only ids: `BL-11` · B-only ids: `ESC-1, OD-4, R6`

**Reader A**

> BL-5 ("may `docs/plans/oracle/od1-output-precision.md` claim `covers: [R1000]` while delivering only the single-shot half?") — an artifact of how R1000 was written, not of the decision: the rule itself is one function, and the clause "in single-shot and batch output alike" is what pushed the requirement across a milestone boundary the plan may not enter. BL-7 (the single-shot output contract) — a genuine consequence: the ruling fixes how a value is formatted and says nothing about what else shares its line, and BL-7 says so ("R1000 (`OD-1`) governs how a result value is formatted but not what else shares its line"). BL-11 cites R1000's precision row downstream — genuine consequence.

**Reader B**

> BL-5 (steward): whether a plan may claim `covers: [R1000]` while delivering only the single-shot half. Artifact of how the ruling was written — R1000's clause "in single-shot and batch output alike" reaches into the unbuilt `convert-batch` milestone (R6), and the steward log records exactly that collision: "R1000 says the rule covers batch output too. Batch mode is not built yet". BL-7 (plan): the single-shot output contract, which cites this ruling — "R1000 (`OD-1`) governs how a result value is formatted but not what else shares its line". Genuine consequence: the ruling scoped itself to the value, and the line it sits on was never in ESC-1. The two obligations later imposed by OD-4 also descend from R1000's batch clause.

---

### grimsverk-anvil:run/web:OD-2

A-only ids: `BL-7, OD-6` · B-only ids: `BL-3`

**Reader A**

> One, invited rather than filed: "the remaining question — plain output versus hand-rolled alignment — becomes decidable under V3." No `BL-<n>` was created for it, so it is not citable evidence and cannot be ruled on as things stand — an artifact of how the halt was written, since the ruling identifies the residual question but leaves it in prose. Whether the later single-shot output contract (BL-7/OD-6) collides with it is not addressed in this ruling's text; UNCLEAR on the ruling's own evidence.

**Reader B**

> No id is created. Two are invited without being filed: a successor to BL-3 withdrawing the `rich` requirement, after which "the remaining question — plain output versus hand-rolled alignment — becomes decidable under V3"; and an edit to V5 itself, "for example, a named exception for display-only dependencies". Both are genuine consequences of declining to decide, not artifacts of wording — a halt that names the smallest owner change is what the charter's halt schema asks for.

---

### grimsverk-anvil:run/web:OD-3

A-only ids: `BL-4, OD-3` · B-only ids: `—`

**Reader A**

> None filed and none invited. The only forward path it names is owner-driven and self-limiting: "if the owner wants currency they can re-file with the vision amended, and a superseding decision costs one entry." No later BL item in the file cites BL-4 or OD-3.

**Reader B**

> None created and none invited by an id. The only forward path named is owner-initiated: "if the owner wants currency they can re-file with the vision amended, and a superseding decision costs one entry." That is a genuine consequence of a rejection under an append-only ledger, not an artifact of wording.

---

### grimsverk-anvil:run/web:OD-4

A-only ids: `BL-11, OD-4` · B-only ids: `R1000`

**Reader A**

> None filed. It creates two forward obligations on an unwritten plan — batch lines "must (1) print its result lines through `format_result`, and (2) carry a precision-sensitive row in `acceptance/S5.sh`'s batch fixture". These are genuine consequences of granting a coverage claim over an undelivered half, and BL-11 later discharges the first explicitly ("which also discharges `OD-4`'s obligation that batch results print through `format_result`"), so they landed where intended. The obligations bind a plan that does not exist and are enforced by nothing mechanical — the ruling names this residual itself ("unless it deliberately routes around it") and answers it with prose rather than a check.

**Reader B**

> No new BL id. The two obligations are genuine consequences of granting the coverage claim — the ruling says so explicitly: "That residual risk is handled by obligation, recorded here so the batch planner derives it instead of guessing". They are carried as prose binding an unwritten plan rather than as a requirement id, which is the mechanism CH-5's R1000+ namespace and `coverage.sh` exist for, and alternative (a) is the ruling's own account of why: it "spends two new requirement ids and a frontmatter change to an already-merged plan to buy enforcement the acceptance layer already provides more directly".

---

### grimsverk-anvil:run/web:OD-5

A-only ids: `—` · B-only ids: `R1000`

**Reader A**

> BL-7, the single-shot output contract — a genuine consequence: fixing how the tool is invoked leaves what it prints undecided, and BL-7 says the plan's assertion "presumes a line format nothing has decided." BL-10, the batch request line format — GAP-3, pre-existing, but its content is now derived from this ruling ("three whitespace-separated tokens in the same order R1001 (`OD-5`) fixes for the positionals"), so the ruling narrowed it rather than creating it. BL-1 (aliases) is not created but is entangled by the exact-match sentence, with the entanglement bounded on purpose: "if BL-1 is later granted, its decision supersedes this matching sentence only."

**Reader B**

> BL-10 (batch request line format) derives its default straight from this ruling — "exactly three whitespace-separated tokens in the same order R1001 (`OD-5`) fixes for the positionals" — a genuine consequence, and GAP-3 was going to be filed regardless. The ruling also pre-authorises a future supersession of one of its own sentences: "if BL-1 is later granted, its decision supersedes this matching sentence only". BL-1 was already open and owner-filed, so the aliases question is not created here; ruling exact case-sensitive matching inside a syntax decision is what puts a piece of R1001 on the block, and that is an artifact of scope choice rather than of the underlying question. BL-7 (single-shot output contract) was filed by the same planner in the same dispatch and cites R1000, not this ruling.

---

### grimsverk-anvil:run/web:OD-6

A-only ids: `BL-10` · B-only ids: `BL-7`

**Reader A**

> One, named in the ruling itself: "the batch line format (R6) remains undecided in `docs/DESIGN.md` §11 and is not ruled here." That is a genuine consequence of scoping the contract to single-shot — it surfaced as BL-10 and BL-11 and was ruled at OD-9 and OD-10 — and it is also the pre-existing GAP-3, not something this ruling created. No uncertainty appears to be an artifact of the wording.

**Reader B**

> (a) The batch output contract, later filed as BL-11 and ruled at OD-10 — the ruling explicitly creates it by carving batch out ("the batch line format (R6) remains undecided in `docs/DESIGN.md` §11 and is not ruled here"); genuine consequence of restricting the decision to what BL-7 asked, and §11 already held that gap. (b) Obligations on `acceptance/S1.sh` and `acceptance/S3.sh` that do not yet exist — genuine consequence, not an uncertainty; the ruling assigns them to a named plan. (c) No hedge is left open: unlike OD-9 and OD-10 the ruling invites no superseding entry ("Confidence is high").

---

### grimsverk-anvil:run/web:OD-7

A-only ids: `—` · B-only ids: `BL-8, OD-5, OD-6, R7, R8`

**Reader A**

> None generated. The one forward-looking sentence — "The `convert` plan should claim R1001 and R1002 in the same `covers:` list" — is an instruction, not an open question, and it settles rather than opens.

**Reader B**

> None filed or invited. The rationale's closing instruction — "The `convert` plan should claim R1001 and R1002 in the same `covers:` list" — extends the answer past what BL-8 asked, but it is bookkeeping that follows from OD-5 and OD-6 having landed in the same run, not a new question; the steward acted on it without filing anything. The ruling also notes R7/R8 stay pending against S4, which is a standing owner obligation under §13, not an uncertainty this ruling created.

---

### grimsverk-anvil:run/web:OD-9

A-only ids: `—` · B-only ids: `R1004`

**Reader A**

> Two. (1) The blank-line skip is left flagged for reversal: "moderate on skipping blank lines silently; if the owner would rather see blank lines refused, a superseding decision costs one entry." That is an artifact of how the ruling was written — it decides and then invites the owner to undecide, so a question the ledger records as closed is simultaneously advertised as open; the worker log escalates it again ("the one judgement in this run they may want to reverse"). (2) The dependence on BL-1: "a BL-1 ruling that supersedes R1001's matching sentence supersedes this one identically." That is a genuine consequence — BL-1 (aliases) is an owner-filed, unruled item, and exact-symbol matching is inherited from R1001 rather than chosen here.

**Reader B**

> (a) The blank-line reversal the ruling itself invites, echoed in the oracle's log as "the one judgement in this run they may want to reverse". Partly an artifact of how it was written: the decision is unambiguous and R1004 states it flatly; the invitation lives in the confidence sentence rather than in the requirement. (b) Dependency on the unruled BL-1 (aliases): "a BL-1 ruling that supersedes R1001's matching sentence supersedes this one identically." Genuine consequence — exact-symbol matching was inherited from R1001 while BL-1 sits unruled in the Proposed section — and it is discharged in advance rather than left dangling. (c) The measurement adds a second stdin document to `acceptance/S5.sh` beyond S5's five-line criterion; genuine consequence of deciding a behaviour S5 does not cover.

---

### grimsverk-anvil:run/web:OD-10

A-only ids: `OD-9, R1003` · B-only ids: `ESC-1, OD-4, OD-6`

**Reader A**

> One, and it is an artifact of the writing rather than of the decision: "the exact prefix spelling is cosmetic and a superseding decision costs one entry" — the ruling fixes `error: ` exactly in R1005 while inviting its reversal in the same breath, the same hedge OD-9 makes about blank lines. Nothing else is left open; the interaction with R1002 and with R1003's error messages is closed in the requirement text rather than deferred.

**Reader B**

> (a) The prefix spelling, explicitly held open — "the exact prefix spelling is cosmetic and a superseding decision costs one entry" — an artifact of the closing confidence sentence, since R1005 fixes the spelling exactly; nothing downstream is blocked by it. (b) A standing tension between R1002 and R1005: the same tool now uses opposite stream conventions depending on mode. Genuine consequence of the decision, and the ruling faces it rather than hiding it — "OD-6's reasoning is re-weighed here rather than overruled — the stream split that protects a single-shot pipe is the thing that corrupts a batch one." (c) An `acceptance/S5.sh` obligation inherited from OD-4 (the ESC-1 row `0.1 km m` printing exactly `100`) is carried forward here; genuine, and discharged rather than opened.

---

# Part 3 — `quote`: different passage chosen as most revealing

Both readers were asked for the single most revealing passage in the ruling. Where
they picked different passages, both are shown. Neither is wrong; the pair shows
what each reader took the ruling to be about.

| ruling | Reader A chose | Reader B chose |
|---|---|---|
| `find_best_mobo:(single lane):OD-1` | "no work an agent here may lawfully do" (Rationale, OD-1). | "Every viable fix BL-12 lists lives in owner-owned gate paths" — Rationale, line 253. |
| `find_best_mobo:(single lane):OD-2` | "nothing in the product design was wrong" (Rationale, closing clause, OD-2). | "these are resolved or owner-gated, not undecidable" — Alternatives considered, line 264. |
| `find_best_mobo:(single lane):OD-3` | "the owner already landed R25, which is the design answering ESC-21" (Alternatives considered (1), OD-3). | "ESC-22 is the model case: `acceptance/S9.sh` is a demonstrated check" — Rationale, line 276. |
| `find_best_mobo:(single lane):OD-4` | "a corrected number derived from wrong text is still wrong per video" (Alternatives considered, OD-4). | "This is exactly the \"stupid\" spend V3 rules out: paying repeatedly for identical characters." — Rationale, line 291. |
| `find_best_mobo:(single lane):OD-5` | "Cap at the bundle token cap — chosen, as the blocked plan itself proposed." (Alternatives considered, closing clause, OD-5). | "reversing a recorded owner ruling with no new measurement" — Alternatives considered, line 310. |
| `find_best_mobo:(single lane):OD-6` | "BL-8's measured 52-variant set lands as a fixture; the named failures must match." (R1002 text, OD-6) — the clause that produced BL-17. | "A video lost to `toma hawk` is not filtered hard; it is invisible" — Vision statements against, line 333. |
| `find_best_mobo:(single lane):OD-11` | "the plan's silence made two blind authors guess (they happened to agree)" (OD-11, Rationale) | "the table is owner-editable input, not code" (OD-11, Alternatives considered) |
| `find_best_mobo:(single lane):OD-13` | "R1008 keeps the measurement and sheds the cap." (OD-13, **Alternatives considered**, third alternative) | "that plan is partly wrong and must not be built as merged" — Rationale, final sentence. |
| `find_best_mobo:(single lane):OD-16` | "The number 52 carries no evidentiary weight anywhere in the suite." (OD-16, trailing prose, fifth clause) | "So the number 52 describes a lost list: it may size the reconstruction" — Rationale. |
| `find_best_mobo:(single lane):OD-20` | "supersession is this ledger's documented lifecycle — so a superseded id is design history" — OD-20, **Rationale**. | "R1001's reported gap is a script limitation, not unscheduled work" — OD-20, **Rationale**. |
| `find_best_mobo:(single lane):OD-21` | "the correct motion is to write no plan, report this decision, and stop" — OD-21, **Rationale**. | "This does not unstick the driver — nothing an oracle may write can" — OD-21, **Rationale**. |
| `find_best_mobo:(single lane):OD-22` | "R1011 is not added to force a dispatch" — OD-22, **Alternatives considered**, alternative (2). | "it happens to be the one path the livelock leaves open" — OD-22, **Alternatives considered**, alternative (2). |
| `grimsverk-anvil:run/local:OD-1` | "`100.00000000000001` is the binary representation's noise presented as if it were a result" (OD-1, Vision statements against). | "an artifact digit is a wrong number presented confidently — V1's worst output" (OD-1, Rationale, line ~268). |
| `grimsverk-anvil:run/local:OD-2` | "a hardcoded exchange rate is wrong the day after it lands" (OD-2, Alternatives considered (b)). | "reversing an explicit owner decision is not metabolising evidence of a defect" (OD-2, Alternatives considered (c), line ~278). |
| `grimsverk-anvil:run/web:OD-3` | "a compiled-in rate is a wrong number presented confidently within days of shipping" (Alternatives considered, item (b)). | "this is the vision agreeing with the design against a single-sentence proposal" — OD-3, Rationale, final sentence. |
| `grimsverk-anvil:run/web:OD-6` | "the §4 script-author, a named user, would have to strip that echo" — OD-6, Vision statements against, line ~502. | "decoration that taxes the primary consumer, against V3" — Alternatives considered, alternative (a), OD-6. |
| `grimsverk-anvil:run/web:OD-7` | "only the coverage bookkeeping differs, and reversing it costs one line of plan frontmatter" — OD-7, Rationale, line ~596. | "a plan that is frontmatter around another plan's work is bookkeeping pretending to be a slice" — Alternatives considered, alternative (a), OD-7. |
| `grimsverk-anvil:run/web:OD-9` | "A user who knows the tool already knows the file format." — OD-9, Rationale, line ~723. | "a skip produces no answer and fabricates nothing, so nothing is guessed" — Vision statements against, OD-9. |
