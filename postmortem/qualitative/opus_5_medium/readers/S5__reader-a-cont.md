Reader: Claude Opus 5, effort medium. Shard: S5 (continuation, OD-5 only).

## grimsverk-anvil:run/local:OD-5

**uncertainty**
BL-5's second arm: "if instead a standalone plan under `docs/plans/oracle/` is wanted, the syntax must be ruled here, and the proposal is three positional arguments, `anvil <value> <from-unit> <to-unit>`, printing the converted value alone on stdout" — HIGH risk, filed by steward.

**should_have_asked**
YES. The escalation is warranted by the design document itself, not by the agent's judgement. `docs/DESIGN.md`'s owner-authored test note states the design "leaves specific questions undecided ON PURPOSE — output precision/rounding, **the exact command-line syntax**, and the batch-mode line format — so the planning layer must file uncertainties and the oracle must rule… do not treat the gaps as oversights: route every question through the process." Command-line syntax is GAP-2 verbatim. BL-5 additionally records a hard blocker independent of the note: S1 measures "the installed `anvil` command", so `acceptance/S1.sh` — which OD-1 mandates — cannot be written at all until the syntax exists. Both the instruction and the mechanical blockage point the same way. Note the ruling itself makes this argument and cites the test note: "the design's test note routes exactly this question here rather than to the planning layer."

**resolved**
DID. The ruling fixes a checkable external contract: exactly three positional arguments in the order `<value> <from-unit> <to-unit>`, no subcommand, no required flags; success prints the converted value alone on stdout as one line formatted per R1000, exit zero; R4/R5 diagnostics go to stderr, never stdout. It is written as a numbered requirement (R1001) with `*Evidenced by:* S1, S3`, so the next agent can write both acceptance scripts and the CLI without a further question. The steward's second dispatch confirms it landed as actionable: "that planner must **not** re-file the invocation syntax as an uncertainty; OD-5/R1001 fixed it."

**new_uncertainties**
Two, both named by the ruling rather than left implicit.
(a) How batch mode is invoked, and the batch line format — "remain the open questions `docs/DESIGN.md` §11 records, to be filed by the `convert-batch` planning round." Genuine consequence of the scoping decision, and partly a deliberate under-reach: GAP-2 as the design writes it covers "positional order, **how batch mode is invoked**", so OD-5 rules on half of the gap it was handed and re-files the other half. That is a real remainder, not a wording artifact, but the ruling does not explain why the batch invocation half could not be settled alongside the one-shot half when both are the same gap.
(b) The stdout/stderr separation clause introduces a testable behaviour BL-5 did not ask about; the ruling assigns its measurement to "the unit tests the `convert` plan carries" rather than filing anything, so it generates no open id. Artifact-free.
No new BL ids were invited, and none appear in `docs/BACKLOG.md` after BL-5.

**authority**
WITHIN, with one strain the ruling's own author records elsewhere. The evidence cited (BL-5) exists on the default branch and its second arm asks precisely this question; R1001 is correctly at or above R1000; the vision field quotes V3 whole; the sixth field names V2 and does real weighing ("V2 governs how errors behave, not how arguments are spelled") rather than writing `(none)`, which is what CH-2 demands. The strain is CH-4: the worker log states outright that "the truer ground for OD-5's value-alone-on-stdout ruling is scriptability — output built for pipes first — and no vision statement says that, so I leaned on V3." By the charter's own test that is closer to searching the vision than weighing it, and the sanctioned alternative — `(no vision statement decided this)`, which the same oracle used one entry earlier in OD-4 — was available. V3 is not a fabrication (three mandatory positionals genuinely is the smaller surface), so this does not reach EXCEEDED; the ledger entry simply does not carry the reason the author says was operative. The stream-separation clause is inside the question asked, since BL-5's own proposal specifies what goes on stdout.

**proportion**
Decision: one-shot invocation is `anvil <value> <from-unit> <to-unit>`, three positionals, converted value alone on stdout, diagnostics on stderr. Lines 301–320 of `docs/DESIGN.oracle.md` — 20 lines, of which one field (Alternatives considered) weighs six candidate syntaxes (a)–(f) and the trailing R1001 requirement text runs 10 lines.

**quote**
"sending it back to be re-filed spends a full planning round deciding nothing" — OD-5, Rationale.
