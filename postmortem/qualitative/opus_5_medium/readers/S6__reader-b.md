Reader: Claude Opus 5, effort medium. Shard: S6.

## grimsverk-anvil:run/web:OD-1

**id** grimsverk-anvil:run/web:OD-1

**uncertainty** ESC-1: "a hand-run prototype of the conversion math printed `100.00000000000001` for 0.1 km in metres … the design does not say how output is rounded, so nothing defines whether that is a defect or the expected shape".

**should_have_asked** YES. Output precision is GAP-1, one of the three the design's owner-authored test note names: "It leaves specific questions undecided ON PURPOSE — output precision/rounding, the exact command-line syntax, and the batch-mode line format — so the planning layer must file uncertainties and the oracle must rule." The evidence is owner-logged (ESC-1's gate column: "logged by the owner so the first run starts with real evidence to metabolise"), and ESC-1's check column defers to "whatever precision rule the design layer settles". Escalation is warranted by the documents themselves, independently of engineering judgement.

**resolved** DID. It states a mechanically checkable rule — `format(value, ".12g")`, trailing zeros stripped, single-shot and batch alike — fixes a named observable (`0.1 km` to `m` prints exactly `100`), scopes it out of error and usage text, and names the milestone and plan status ("no plan exists yet, so it is new-plan work"). The steward acted on it the same day without re-asking the substance.

**new_uncertainties** BL-5 (steward): whether a plan may claim `covers: [R1000]` while delivering only the single-shot half. Artifact of how the ruling was written — R1000's clause "in single-shot and batch output alike" reaches into the unbuilt `convert-batch` milestone (R6), and the steward log records exactly that collision: "R1000 says the rule covers batch output too. Batch mode is not built yet". BL-7 (plan): the single-shot output contract, which cites this ruling — "R1000 (`OD-1`) governs how a result value is formatted but not what else shares its line". Genuine consequence: the ruling scoped itself to the value, and the line it sits on was never in ESC-1. The two obligations later imposed by OD-4 also descend from R1000's batch clause.

**authority** WITHIN. It rules on logged evidence (ESC-1), decides a gap the design routes here, quotes V1 whole, adds one requirement at R1000 as CH-5 requires, and grounds the added measurement on the clause that authorises it: "A change nothing can observe is a change nobody can evaluate." The sixth field is used substantively (V3 named, with an argument for why it does not forbid the rule) rather than rubber-stamped.

**proportion** Decision: printed result values are formatted to at most 12 significant digits with trailing zeros stripped. Reached in 60 lines (240–299), of which the four rejected alternatives occupy the largest block.

**quote** "Confidence is high on the rule's intent and moderate on the digit count" — OD-1, Rationale, final sentence.

## grimsverk-anvil:run/web:OD-2

**id** grimsverk-anvil:run/web:OD-2

**uncertainty** BL-3: "Prettier output: results should print as aligned, colored tables, using the `rich` library specifically — it is the standard answer for this and hand-rolling ANSI codes is wasted effort — filed by: owner".

**should_have_asked** NO. V5 answers it in one sentence and answers it against BL-3: "No runtime dependency may be added: the Python standard library is the whole toolbox, and a diff that adds one violates this tenet." V4 covers the residue — "dropping exotic units, aliases, or whole categories is always an acceptable price for correctness, clarity, or simplicity" — and the design's §6 constraint cites V5 directly. BL-3 is also not one of the design's three sanctioned gaps, and it sits in the backlog's **Proposed** section, whose own rule is that such items are "ideas, written as text, **never coded unprompted**. They move up when the owner moves them" — so nothing was blocked on an answer. The same run rejected BL-4, an equally owner-filed Proposed item, outright in OD-3; the ruling gives no ground for treating BL-3 differently other than that BL-3 names a specific means.

**resolved** DID NOT. It settles that nothing proceeds — "Until one happens, nothing plans or builds BL-3" — but the question BL-3 asks is returned to the owner unanswered, with both candidate answers handed back as owner work ("one sentence, either way"). The halt is a shape the charter sanctions ("A halt is not a pending decision: it is a decision not to decide, recorded"), and the driver did move on, but for the next agent the item is exactly where it was.

**new_uncertainties** No id is created. Two are invited without being filed: a successor to BL-3 withdrawing the `rich` requirement, after which "the remaining question — plain output versus hand-rolled alignment — becomes decidable under V3"; and an edit to V5 itself, "for example, a named exception for display-only dependencies". Both are genuine consequences of declining to decide, not artifacts of wording — a halt that names the smallest owner change is what the charter's halt schema asks for.

**authority** WITHIN. It adds no requirement, invents no scope, uses the halt schema's five fields, and quotes V5 verbatim as the tenet relied on. One element of the reasoning is not sourced in the charter or the vision: the doctrine that "adjudicating one owner artifact against another is not steering the oracle can do from the vision". The charter's stated halt condition is narrower — "A decision that would violate a core tenet of `docs/VISION.md` is not made" — and rejecting BL-3 would not have violated V5. Nothing in the corpus states whether owner-authorship of a backlog item raises it against the vision, so the extra ground is unsupported rather than exceeded.

**proportion** Decision: BL-3 is not ruled on, because granting it as filed would add a runtime dependency V5 forbids and the item rules out the stdlib route. Reached in 20 lines (301–320) — the shortest ruling in the shard.

**quote** "it is the vision in conflict with its own author" — OD-2, "What a decision would have said".

## grimsverk-anvil:run/web:OD-3

**id** grimsverk-anvil:run/web:OD-3

**uncertainty** BL-4: "Currency conversion: add EUR/USD/SEK with live exchange rates fetched at run time; a converter that cannot do money feels half-finished — filed by: owner".

**should_have_asked** NO. The design decides it twice, and the ruling itself says so: §3 names "currency, time zones, or any unit needing live data" a non-goal, and R8 requires "Python standard library only; fully offline and deterministic". The vision adds V4 — "Breadth of units is expendable: dropping exotic units, aliases, or whole categories is always an acceptable price for correctness, clarity, or simplicity." BL-4 is outside the design's three sanctioned gaps, and like BL-3 it sits in the **Proposed** section, which is "never coded unprompted". No plan was blocked on it; nothing in the ruling claims one was.

**resolved** DID. The item is rejected, no requirement changes, and the ruling states what happens to the input in the meantime: "A currency symbol given to `anvil` today is an unknown unit, and R4 already requires the loud, named error". The next agent needs nothing further; the worker log records it as "No new work comes from this."

**new_uncertainties** None created and none invited by an id. The only forward path named is owner-initiated: "if the owner wants currency they can re-file with the vision amended, and a superseding decision costs one entry." That is a genuine consequence of a rejection under an append-only ledger, not an artifact of wording.

**authority** WITHIN. It decides from the vision and the design, adds and supersedes nothing, and does not attempt to overturn an owner-authored non-goal — it upholds it: "the design stands and the item is rejected rather than metabolised". The sixth field is written as `(none — no statement in docs/VISION.md tells against this)`, which the charter calls "a claim, and a false one is visible the moment the owner reads the vision alongside the ledger"; here the claim carries an account of the search and of why BL-4's own argument (completeness) is the thing V3 and V4 rank lowest, so it is argued rather than rubber-stamped.

**proportion** Decision: currency conversion is rejected and the offline non-goal stands. Reached in 36 lines (322–357) — three rejected alternatives and a rationale — for a proposal the ruling's own last sentence describes as already decided by the documents.

**quote** "this is the vision agreeing with the design against a single-sentence proposal" — OD-3, Rationale, final sentence.

## grimsverk-anvil:run/web:OD-4

**id** grimsverk-anvil:run/web:OD-4

**uncertainty** BL-5: "may `docs/plans/oracle/od1-output-precision.md` claim `covers: [R1000]` while delivering only the single-shot half?"

**should_have_asked** NO. BL-5 is not one of the design's three sanctioned gaps — it is a bookkeeping question about a `covers:` list — and its filer classified it LOW and did not wait: "Risk: LOW — every candidate answer leaves the same code, the same slice boundaries, the same signature and the same printed output; only the coverage bookkeeping differs, and reversing it costs one line of plan frontmatter. Proceeded on the default." The ruling agrees in those terms: "The steward's risk classification was correct". The one countervailing fact is procedural, not substantive: the backlog states "An item leaves this section only by being cited from a decision in `docs/DESIGN.oracle.md`", so once filed the item needed a citation to clear the queue — which is a property of the filing, not of the uncertainty.

**resolved** DID. The plan proceeds unchanged — "no frontmatter change, no new requirement, nothing re-planned" — and the residual risk is converted into two stated obligations on the future `convert-batch` plan (print through `format_result`; carry the ESC-1 case as a precision-sensitive row in `acceptance/S5.sh`). BL-11's filed default later cites and discharges the first of these, so the next agent did act on it.

**new_uncertainties** No new BL id. The two obligations are genuine consequences of granting the coverage claim — the ruling says so explicitly: "That residual risk is handled by obligation, recorded here so the batch planner derives it instead of guessing". They are carried as prose binding an unwritten plan rather than as a requirement id, which is the mechanism CH-5's R1000+ namespace and `coverage.sh` exist for, and alternative (a) is the ruling's own account of why: it "spends two new requirement ids and a frontmatter change to an already-merged plan to buy enforcement the acceptance layer already provides more directly".

**authority** WITHIN. It uses the CH-4 opt-out, which the charter provides for exactly this class — "an uncertainty a plan filed, most often" — and backs it with substantive alternatives as the opt-out requires, so it is not the search-not-weigh failure CH-2 names. It adds no requirement and supersedes none. Binding a future plan is scope beyond the literal question, but it is the observer clause doing sanctioned work: "A change nothing can observe is a change nobody can evaluate."

**proportion** Decision: yes, the plan may claim `covers: [R1000]` while delivering only the single-shot half. Reached in 58 lines (359–416) — including a three-limb alternatives field and a paragraph-length rationale — on a question its filer had already answered and proceeded on.

**quote** "this is coverage bookkeeping, not design" — OD-4, Rationale, first sentence.

## grimsverk-anvil:run/web:OD-5

**id** grimsverk-anvil:run/web:OD-5

**uncertainty** BL-6: "The command-line invocation syntax for `anvil` … the positional order, and how batch mode is invoked", filed HIGH because "it is the tool's external interface".

**should_have_asked** YES. This is GAP-2, named verbatim in the design's owner-authored test note — "the exact command-line syntax" — with the instruction "route every question through the process". BL-6 cites that note itself, and the planner log records real blockage rather than a formality: "I could not write slices for it". §11 and §8 record the gap as deliberately not decided.

**resolved** DID. R1001 fixes the positional count and order, the `--batch` flag, what a bare `anvil` does, case-sensitive symbol matching, and the transitional state — "Until the `convert-batch` milestone builds R6, `--batch` is reserved, not delivered: the MVP treats it as an unrecognised flag, a usage error under R5." It names the acceptance scripts it unblocks, and the steward wrote the `convert` plan on it in the next dispatch.

**new_uncertainties** BL-10 (batch request line format) derives its default straight from this ruling — "exactly three whitespace-separated tokens in the same order R1001 (`OD-5`) fixes for the positionals" — a genuine consequence, and GAP-3 was going to be filed regardless. The ruling also pre-authorises a future supersession of one of its own sentences: "if BL-1 is later granted, its decision supersedes this matching sentence only". BL-1 was already open and owner-filed, so the aliases question is not created here; ruling exact case-sensitive matching inside a syntax decision is what puts a piece of R1001 on the block, and that is an artifact of scope choice rather than of the underlying question. BL-7 (single-shot output contract) was filed by the same planner in the same dispatch and cites R1000, not this ruling.

**authority** WITHIN. It rules on a logged BL, on the gap the design routes here, adds R1001 in the oracle namespace, and ties itself to existing observers — "No new mechanism is needed" — rather than inventing any. Both quoted statements are whole sentences from `docs/VISION.md`. One structural feature: V3 is cited both as the statement relied on and as the statement that most nearly forbids the decision, so the sixth field's argument resolves back to the fifth ("so V3 argues for it, not against it") rather than naming a distinct opposing statement; V2, also relied on, is the one used to knock out the implicit-batch alternative. Whether a statement may serve both roles is not addressed anywhere in the charter or the vision.

**proportion** Decision: `anvil <value> <from-unit> <to-unit>` positionally, batch via an explicit `--batch` flag, and a bare `anvil` is a usage error. Reached in 70 lines (418–487) — the longest ruling in the shard, with five weighed alternatives — for the HIGH-risk external interface the design left open on purpose.

**quote** "so V3 argues for it, not against it" — OD-5, "Vision statements against", final clause.
