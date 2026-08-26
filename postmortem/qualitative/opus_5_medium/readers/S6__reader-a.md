Reader: Claude Opus 5, effort medium. Shard: S6.

## grimsverk-anvil:run/web:OD-1

**id** grimsverk-anvil:run/web:OD-1

**uncertainty** ESC-1: "a hand-run prototype … printed `100.00000000000001` for 0.1 km in metres … the design does not say how output is rounded, so nothing defines whether that is a defect or the expected shape".

**should_have_asked** YES. This is GAP-1 verbatim — the design's owner-authored test note names "output precision/rounding" as one of three questions left undecided ON PURPOSE and instructs: "route every question through the process." The evidence is owner-filed and its check column was left explicitly pending "whatever precision rule the design layer settles, expressed as an acceptance script", i.e. the owner staged this escalation. Nothing in the design or vision fixes a digit count, so ordinary engineering judgement could pick a rule but could not claim the document's authority for it.

**resolved** DID. It states a rule an implementer can execute without further inference — "formatted to at most 12 significant digits with trailing zeros stripped — Python `format(value, \".12g\")` semantics" — scopes it ("Error and usage messages are prose, not results, and are untouched"), and names the observation ("`0.1 km` to `m` prints exactly `100`"). The steward log confirms it was directly plannable: "Covers: `R1000` — results print with `format(value, \".12g\")`".

**new_uncertainties** BL-5 ("may `docs/plans/oracle/od1-output-precision.md` claim `covers: [R1000]` while delivering only the single-shot half?") — an artifact of how R1000 was written, not of the decision: the rule itself is one function, and the clause "in single-shot and batch output alike" is what pushed the requirement across a milestone boundary the plan may not enter. BL-7 (the single-shot output contract) — a genuine consequence: the ruling fixes how a value is formatted and says nothing about what else shares its line, and BL-7 says so ("R1000 (`OD-1`) governs how a result value is formatted but not what else shares its line"). BL-11 cites R1000's precision row downstream — genuine consequence.

**authority** WITHIN. The added requirement is confined to the printing of a result value, which is the question ESC-1 raised; the vision field quotes V1 whole; the added measurement is an existing §13 script's table row and is justified by the durable-evidence clause the ruling quotes ("A change nothing can observe is a change nobody can evaluate"), which is the one basis the anvil vision gives for adding an observer. It explicitly declines to travel: "The other §11 gaps (CLI syntax, batch line format) have no logged evidence yet and are deliberately not ruled on here."

**proportion** Decision: printed result values are formatted `.12g` — at most 12 significant digits, trailing zeros stripped — in single-shot and batch alike. Lines 240–299 of `docs/DESIGN.oracle.md`: 60 lines, of which the four alternatives (a)–(d) occupy 15 and the Measurement paragraph 11.

**quote** "Confidence is high on the rule's intent and moderate on the digit count" (Rationale, closing sentence).

## grimsverk-anvil:run/web:OD-2

**id** grimsverk-anvil:run/web:OD-2

**uncertainty** BL-3: "Prettier output: results should print as aligned, colored tables, using the `rich` library specifically — it is the standard answer for this and hand-rolling ANSI codes is wasted effort".

**should_have_asked** BORDERLINE. The dependency half was already decided by the vision the ruling itself quotes — V5: "No runtime dependency may be added: the Python standard library is the whole toolbox, and a diff that adds one violates this tenet" — and V4 makes breadth expendable, so an ordinary reading rejects the `rich` requirement outright. What the vision does not settle is the ruling's actual premise: that BL-3 being owner-filed makes rejecting it something the oracle may not do. Nothing in the yardstick says a backlog item's filer changes the oracle's authority, and nothing says a tenet collision is grounds to stop (the anvil vision, unlike mobo's, is silent on that — so this reading is neither authorised nor forbidden). The charter does prescribe a halt for "a decision that would violate a core tenet", but the decision available here was a refusal, which violates nothing.

**resolved** PARTIALLY. It settles what happens next — "Until one happens, nothing plans or builds BL-3" — so no agent is left waiting on it, and no later log shows work stalling on BL-3 (three subsequent oracle runs each record "BL-3 stays halted with the owner"). It does not settle the question BL-3 raises: whether output should be aligned at all is left explicitly undecided, conditional on the owner acting.

**new_uncertainties** One, invited rather than filed: "the remaining question — plain output versus hand-rolled alignment — becomes decidable under V3." No `BL-<n>` was created for it, so it is not citable evidence and cannot be ruled on as things stand — an artifact of how the halt was written, since the ruling identifies the residual question but leaves it in prose. Whether the later single-shot output contract (BL-7/OD-6) collides with it is not addressed in this ruling's text; UNCLEAR on the ruling's own evidence.

**authority** WITHIN. It uses the halt shape the charter defines, with all five halt fields present, quotes V5 whole as required, declines to add a requirement, and asks for "the smallest change to docs/VISION.md that would let this be decided, or the ruling to make directly" — exactly the charter's wording for what a halt needs. It invents no scope.

**proportion** Decision: BL-3 cannot be decided because `rich` is what it asks for and V5 forbids any runtime dependency, so nothing plans or builds it until the owner edits V5 or re-files. Lines 301–320: 20 lines, the shortest ruling in the shard.

**quote** "it is the vision in conflict with its own author" ("What a decision would have said", second paragraph).

## grimsverk-anvil:run/web:OD-3

**id** grimsverk-anvil:run/web:OD-3

**uncertainty** BL-4: "Currency conversion: add EUR/USD/SEK with live exchange rates fetched at run time; a converter that cannot do money feels half-finished".

**should_have_asked** NO. The design answers it twice, and the ruling says so itself: §3 names "currency, time zones, or any unit needing live data" a non-goal, and R8 requires "Python standard library only; fully offline and deterministic". Neither is one of the three sanctioned gaps, so nothing protected this escalation. The vision agrees rather than deciding: V3 ranks completeness below simplicity and V4 calls breadth expendable. Note the item was owner-filed as a Proposed idea, and the backlog states Proposed items are "never coded unprompted" — so no agent was blocked on it either.

**resolved** DID. "No requirement changes"; the item is "rejected rather than metabolised"; and it states the resulting behaviour for anyone who tries it — "A currency symbol given to `anvil` today is an unknown unit, and R4 already requires the loud, named error". It also forecloses the deferral route: "(c) defer for a future run — rejected: a pending decision is the failure this role exists to prevent."

**new_uncertainties** None filed and none invited. The only forward path it names is owner-driven and self-limiting: "if the owner wants currency they can re-file with the vision amended, and a superseding decision costs one entry." No later BL item in the file cites BL-4 or OD-3.

**authority** WITHIN. It adds no requirement, supersedes none, and decides from statements it quotes whole (V3, V1). Its "(none — no statement in docs/VISION.md tells against this)" is the value CH-2 warns is "a claim", but it is defended rather than asserted — "The vision was read whole looking for one … Nothing in the file argues the other way" — and against the yardstick the claim holds: no statement in the anvil vision argues for breadth over correctness or simplicity.

**proportion** Decision: BL-4 is rejected; the design's offline, no-live-data non-goal stands and no requirement changes. Lines 322–357: 36 lines, of which the three alternatives take 14 and the justification of the empty against-field 6.

**quote** "a compiled-in rate is a wrong number presented confidently within days of shipping" (Alternatives considered, item (b)).

## grimsverk-anvil:run/web:OD-4

**id** grimsverk-anvil:run/web:OD-4

**uncertainty** BL-5: "may `docs/plans/oracle/od1-output-precision.md` claim `covers: [R1000]` while delivering only the single-shot half?"

**should_have_asked** NO. The filer classed it LOW itself and recorded "Proceeded on the default" — nothing was blocked. The answer was reachable without a ruling from documents already landed, and OD-4 reaches it from exactly those: `coverage.sh` answers whether a requirement is planned, and `docs/acceptance.md` says in its own words that a full coverage pass "only means the work was scheduled, not that it works". This is not one of the three sanctioned gaps. It is also the shape the owner's complaint names: a bookkeeping question routed to the oracle, and the ruling agrees — "this is coverage bookkeeping, not design."

**resolved** DID. "`docs/plans/oracle/od1-output-precision.md` proceeds exactly as landed — no frontmatter change, no new requirement, nothing re-planned. BL-5 leaves the uncertainty queue by this citation." The steward's plan needed no rework.

**new_uncertainties** None filed. It creates two forward obligations on an unwritten plan — batch lines "must (1) print its result lines through `format_result`, and (2) carry a precision-sensitive row in `acceptance/S5.sh`'s batch fixture". These are genuine consequences of granting a coverage claim over an undelivered half, and BL-11 later discharges the first explicitly ("which also discharges `OD-4`'s obligation that batch results print through `format_result`"), so they landed where intended. The obligations bind a plan that does not exist and are enforced by nothing mechanical — the ruling names this residual itself ("unless it deliberately routes around it") and answers it with prose rather than a check.

**authority** WITHIN. It correctly uses CH-4's opt-out — "(no vision statement decided this)" — for a plan-filed uncertainty the vision does not decide, which is precisely the class the charter says the opt-out exists for, and it carries the substantive Alternatives the opt-out obliges. It adds no requirement id and supersedes none. The two obligations extend OD-1's already-landed R1000 into the milestone R1000's own text names; they invent no scope the requirement did not already claim.

**proportion** Decision: yes — the plan may claim `covers: [R1000]` while delivering only the single-shot half, with two obligations recorded for the future `convert-batch` plan. Lines 359–416: 58 lines, of which the alternatives field takes 19 and the against-field 12, for a question the filer classed LOW and had already proceeded on.

**quote** "this is coverage bookkeeping, not design" (Rationale, first sentence).

## grimsverk-anvil:run/web:OD-5

**id** grimsverk-anvil:run/web:OD-5

**uncertainty** BL-6: "The command-line invocation syntax for `anvil` … the positional order, and how batch mode is invoked", filed HIGH because "it is the tool's external interface".

**should_have_asked** YES. This is GAP-2 exactly: §8 and §11 record the command-line syntax as deliberately not decided, and the owner's test note in the design says the planning layer "must file uncertainties and the oracle must rule … do not treat the gaps as oversights: route every question through the process." BL-6 cites that note itself. The planner was genuinely blocked, not merely cautious — "The MVP `convert` milestone … cannot declare a Signatures block, and cannot write `acceptance/S1.sh` or `acceptance/S3.sh`, until the syntax is fixed" — and the plan log confirms it stopped ("I could not write slices for it"). One half was not deferrable: what a bare `anvil` does today.

**resolved** DID, and for more than the question asked. R1001 fixes the positional order, `--batch`, and the residue class — "Every other invocation — a bare `anvil`, a wrong positional count, `--batch` combined with positionals, an unrecognised flag — is a usage error under R5" — plus the interim state, "Until the `convert-batch` milestone builds R6, `--batch` is reserved, not delivered". The next steward wrote the `convert` plan against it directly.

**new_uncertainties** BL-7, the single-shot output contract — a genuine consequence: fixing how the tool is invoked leaves what it prints undecided, and BL-7 says the plan's assertion "presumes a line format nothing has decided." BL-10, the batch request line format — GAP-3, pre-existing, but its content is now derived from this ruling ("three whitespace-separated tokens in the same order R1001 (`OD-5`) fixes for the positionals"), so the ruling narrowed it rather than creating it. BL-1 (aliases) is not created but is entangled by the exact-match sentence, with the entanglement bounded on purpose: "if BL-1 is later granted, its decision supersedes this matching sentence only."

**authority** WITHIN. R1001 sits in the gap the design opened, starts above R1000, supersedes nothing, and quotes V2 and V3 whole. One feature of the schema use is worth recording rather than scoring: V3 is cited both as the statement relied on and as the statement against, and the against-field resolves the tension by concluding "so V3 argues for it, not against it" — which leaves the sixth field naming no statement that survives as an objection.

**proportion** Decision: `anvil <value> <from-unit> <to-unit>` positionally, batch via an explicit `--batch` flag, and every other invocation — including a bare `anvil` — a usage error under R5. Lines 418–487: 70 lines, the longest in the shard, of which five alternatives take 18 lines, the against-field 12, and the Measurement and Downstream paragraphs 14.

**quote** "so V3 argues for it, not against it" (Vision statements against, final clause).
