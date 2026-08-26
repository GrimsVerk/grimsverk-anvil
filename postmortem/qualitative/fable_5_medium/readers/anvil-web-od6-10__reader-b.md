id                 grimsverk-anvil:run/web:OD-6
uncertainty        "BL-7 — The single-shot output contract: what a successful result line contains, and which stream carries results as against errors and usage"
should_have_asked  YES — this is not answered by the design (§5 says only "print the converted value") and it is not one of the three owner-authored deliberate gaps either, but it is a HIGH-risk external format "expensive to reverse once scripts parse it", and the vision genuinely does not decide it: the oracle's own log records "the vision never says who the output is *for*", so it had to reach into design §4's script-author. No vision statement made it answerable; filing was correct.
resolved           DID — R1002 fixes the exact line (`format(value, ".12g")`, newline, nothing else), the stream split, and that failure writes nothing to stdout; the next agent (steward-od-5) built the plan directly from it.
new_uncertainties  None with ids. It explicitly re-fences BL-10/BL-11 ("the batch line format (R6) remains undecided") — pre-existing §11 gaps, not generated. It does invite one genuine consequence the ruling does not see: R1002 promises stdout carries only "the result value", which OD-8's log later flags as printing `inf` for a finite input that overflows during conversion — a real consequence of the contract, not an artifact of wording, and left unfiled.
authority          WITHIN — cited BL-7, granted the filed default, added R1002 above R1000, named V3 verbatim and weighed V2 against; leaning on design §4's named user is reading the design, not inventing scope.
proportion         Success prints the bare formatted value alone on stdout; errors and usage go to stderr — reached in 70 lines.
quote              "echoing their own question back at them is output breadth, not error clarity" — Vision statements against, OD-6.

id                 grimsverk-anvil:run/web:OD-7
uncertainty        "BL-8 — ... may the `convert` plan claim `covers: [R1, R2, R4, R5, R7, R8]`? Proposed default: yes ... Risk: LOW — the same shape as `BL-5` ... Proceeded on the default"
should_have_asked  NO — the ruling itself concedes this: "The same shape as BL-5/OD-4, and the planner's LOW classification was correct". OD-4 had already ruled the identical coverage-bookkeeping question, no external surface changes on any answer, and reversal "costs one line of plan frontmatter"; ordinary engineering judgement (or citing OD-4) sufficed. The plan proceeded on the default anyway, so the filing cost nothing but the ruling was a formality.
resolved           DID — a clean grant, plus the concrete instruction that the same plan claim R1001 and R1002; steward-od-5 executed exactly that (`covers: [R1, R2, R4, R5, R7, R8, R1001, R1002]`).
new_uncertainties  None. The added instruction about R1001/R1002 goes slightly beyond BL-8's question but resolves ambiguity rather than creating it — a consequence of the milestone shape, not an artifact.
authority          WITHIN — used the `(no vision statement decided this)` opt-out the preamble provides for exactly this class, with real alternatives carrying the weight as the preamble demands, and named V6 as the nearest statement against.
proportion         Yes, the `convert` plan may claim R7 and R8 — reached in 46 lines for a one-line frontmatter change.
quote              "The same shape as BL-5/OD-4, and the planner's LOW classification was correct" — Rationale, OD-7.

id                 grimsverk-anvil:run/web:OD-8
uncertainty        "BL-9 — ... does R4 cover those spellings, or does `anvil nan km mi` convert and print `nan`? Proposed default: they are errors ... Proceeded on the default — filed by: steward"
should_have_asked  BORDERLINE — not one of the three deliberate gaps, and the vision nearly decides it unaided: V2 ("refusing loudly beats guessing silently") and V1 ("a wrong number presented confidently is the worst output") point one way, R4 already names "a value that is not a number" an error. The steward correctly classed it LOW and proceeded, so nothing was blocked; but the behaviour is external (refuse vs print `nan`), which is a defensible reason to want it on the record.
resolved           DID — R1003 is stated as a finiteness condition on the parsed value, deliberately robust to the still-open §6 scientific-notation question, with two named S3 rows as the observer.
new_uncertainties  The ruling's framing (finite *parse*) leaves the adjacent gap its own author's log names — a finite input overflowing *during* conversion, printed as a result under R1002 — a genuine consequence, flagged to the owner in the handoff but given no BL id. Scientific notation stays open by design ("R1003 holds on either answer"), correctly not generated.
authority          WITHIN — cited BL-9, granted the filed default, quoted V2 and V1 verbatim, weighed V3 against; nothing invented.
proportion         `nan`, `inf`, and overflowing literals are R4 not-a-number errors — reached in 78 lines for what the ruling itself calls "one guard inside `parse_value`".
quote              "a number-shaped answer that means nothing, presented confidently on standard output" — Alternatives considered (a), OD-8.

id                 grimsverk-anvil:run/web:OD-9
uncertainty        "BL-10 — The batch **request** line format, the first half of the format `docs/DESIGN.md` §11 records as deliberately not decided there"
should_have_asked  YES — by construction. The grounding's owner-authored TEST NOTE says the design "leaves specific questions undecided ON PURPOSE — ... the batch-mode line format — so the planning layer must file uncertainties and the oracle must rule." This is one of the three legitimate escalations; the plan worker correctly refused to answer it itself.
resolved           DID — R1004 defines tokens, order, whitespace handling, blank-line skip, failed-line rule, and the absence of comments/headers/other separators; the convert-batch planner is explicitly unblocked.
new_uncertainties  One, honestly invited rather than generated: confidence is only "moderate on skipping blank lines silently; if the owner would rather see blank lines refused, a superseding decision costs one entry" — a genuine open judgement flagged for the owner (repeated in the oracle log), not an artifact. The BL-1 alias carry-over clause is a pre-existing dependency, correctly propagated, not new.
authority          WITHIN — cited BL-10, granted the filed default, V3 quoted verbatim, V2 weighed against; the format reuses R1001's already-landed grammar rather than inventing one.
proportion         A batch request line is three whitespace-separated tokens in R1001's order, blank lines skipped — reached in 75 lines.
quote              "A user who knows the tool already knows the file format" — Rationale, OD-9.

id                 grimsverk-anvil:run/web:OD-10
uncertainty        "BL-11 — The batch **output** contract, the second half of that §11 gap: what a result line and an error line contain, and which stream carries each"
should_have_asked  YES — by construction, the other half of the same deliberate gap: the design "leaves specific questions undecided ON PURPOSE — ... the batch-mode line format (request and error line)". The two candidates also "genuinely pull against each other", as the backlog item shows, so this is exactly the tiebreaker case the vision file exists for.
resolved           DID — R1005 fixes stream, order, success line, `error: ` prefix, message content, empty-input exit code, and even the boundary case (a defective invocation is R5/R1002 territory, not batch output); nothing is left for the planner to guess.
new_uncertainties  One trivial, self-declared: "the exact prefix spelling is cosmetic and a superseding decision costs one entry" — an artifact of thoroughness, not a live question. The tension with OD-6 is resolved in the text ("R1002 is untouched: it governs single-shot only, by its own text"), so no supersession question is generated.
authority          WITHIN — cited BL-11, granted the filed default, quoted V2 and V1 verbatim, and did the hard version of the sixth field: naming V1 against itself and re-weighing OD-6's own ground without editing the landed decision, which is exactly the append-only lifecycle the preamble prescribes.
proportion         Batch output is one stdout line per request in input order, failures in-band as `error: <message>`, stderr empty — reached in 88 lines, the shard's longest.
quote              "wrong numbers presented confidently, at scale, with no in-band marker to catch them" — Vision statements against, OD-10.
