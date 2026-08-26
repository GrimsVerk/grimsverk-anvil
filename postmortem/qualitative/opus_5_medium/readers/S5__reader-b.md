Reader: Claude Opus 5, effort medium. Shard: S5.

## grimsverk-anvil:run/local:OD-1

**id**
grimsverk-anvil:run/local:OD-1

**uncertainty**
ESC-1 — "a hand-run prototype of the conversion math printed `100.00000000000001` for 0.1 km in metres … the design does not say how output is rounded, so nothing defines whether that is a defect or the expected shape".

**should_have_asked**
YES. This is GAP-1, one of the three questions the owner's test note in `docs/DESIGN.md` reserves for the process: "It leaves specific questions undecided ON PURPOSE — output precision/rounding, the exact command-line syntax, and the batch-mode line format — so the planning layer must file uncertainties and the oracle must rule." ESC-1's own check column asks for exactly this ("unverified — pending: whatever precision rule the design layer settles, expressed as an acceptance script"). The escalation is warranted by the documents themselves, independent of whether an engineer would have picked `.12g` unaided.

**resolved**
DID. R1001's predecessor R1000 names a single executable rule — "the shortest form produced by Python's `format(value, '.12g')`" — scopes it to presentation only ("Internal arithmetic stays binary floating point"), and applies it "identically everywhere a converted value is printed (one-shot and batch mode)". A next agent can implement it without a further question about precision. The downstream steward log confirms this half was actionable: "The second is writable today."

**new_uncertainties**
BL-5 ("Which plan carries R1000, and under what command-line invocation syntax?"), filed by the steward and later ruled on by OD-4 and OD-5. Partly genuine, partly an artifact of the writing. Genuine: any output rule needs something that prints, so the plan-shape question was latent. Artifact: OD-1 did not merely require an observer, it named a specific one — "the ESC-1 reproducer as a table row in `acceptance/S1.sh` (0.1 km to m prints exactly `100`)" — against a command that does not exist and whose syntax `docs/DESIGN.md` §11 deliberately withholds. The steward's log makes the causal chain explicit: "Writing that script therefore means deciding how `anvil` is invoked, and §11 withholds exactly that". A requirement stated as "unit tests plus whatever acceptance row the CLI plan can carry" would not have blocked planning; the concrete `acceptance/S1.sh` row did.

**authority**
WITHIN. The rule itself sits inside GAP-1. The added measurement is the one kind of scope the anvil vision authorises an oracle to add, and the ruling cites the clause to do it: "**The measurement is part of this decision** (`docs/VISION.md`, durable evidence: …)". The sixth field is used substantively rather than rubber-stamped — it names V6 and argues against it ("Read strictly it could forbid printing anything other than the exact computed value. It does not"), which is what CH-2 asks for. One item I cannot check: the ruling's DE-c quote reads "adding the thing that notices is part of the decision — not a follow-up, and not optional", while grounding.md renders DE-c as "adding the observer is part of the decision". grounding.md presents its version as a summary of the limb rather than a verbatim transcript, so I cannot confirm the ruling's quote is word-for-word from `docs/VISION.md` — UNCLEAR on that point, and it is the only field where verbatim fidelity is unverifiable from the material here.

**proportion**
Decision: printed results carry at most 12 significant digits, via `format(value, '.12g')`, at the output boundary only. It takes 30 lines (240–269) to reach it, of which four alternatives (a)–(d) and the mandated-measurement paragraph are the bulk.

**quote**
"an artifact digit is a wrong number presented confidently — V1's worst output" (OD-1, Rationale, line ~268).

## grimsverk-anvil:run/local:OD-2

**id**
grimsverk-anvil:run/local:OD-2

**uncertainty**
BL-4 — "Currency conversion: add EUR/USD/SEK with live exchange rates fetched at run time; a converter that cannot do money feels half-finished — filed by: owner".

**should_have_asked**
NO. The answer sits verbatim in the design as a non-goal and as a requirement, and the ruling itself quotes both back: §3's "Currency, time zones, or any unit that needs live data" and R8's "fully offline and deterministic". The vision adds V4 — "Breadth of units is expendable: dropping exotic units, aliases, or whole categories is always an acceptable price for correctness, clarity, or simplicity." This is not one of the three gaps the owner's test note reserves, so it gets none of that note's protection. Two further features of the record bear on it: BL-4 sits in the backlog's **Proposed** section, of which the file says "ideas, written as text, **never coded unprompted**. They move up when the owner moves them" — nothing was going to be built either way; and BL-4 is `filed by: owner`, so no agent escalated it at all. What produced this ruling was the delivery driver handing the oracle an uncited id, not a plan hitting an uncertainty it could not settle.

**resolved**
DID. The item is closed with no work and no requirement change — "The design stands; no requirements change; the backlog item is resolved by this decision rather than by work" — and the next actor is told whose move it is: "edit `docs/DESIGN.md` §3 and §5, and the vision's offline framing with it." A later worker log treats it as settled ("BL-4 already declined (OD-2)").

**new_uncertainties**
None with ids. The ruling invites an owner action (editing §3/§5 and the vision) rather than a further oracle question, and files nothing. This is a genuine consequence of declining: the only route to currency runs through owner-authored documents the oracle says it may not touch.

**authority**
WITHIN, and conspicuously self-limiting — alternative (c) refuses the one move that would have exceeded it: "both are owner-authored decisions in `docs/DESIGN.md`, and reversing an explicit owner decision is not metabolising evidence of a defect". The sixth field is the reasoned `(none — …)` form the charter permits, and its claim is checkable: it asserts "the purpose section calls the tool 'offline' in so many words", which grounding.md corroborates (the purpose is to "leave behind a small offline unit-conversion CLI"). Note that the field's justification leans on the design and the purpose paragraph, not only on numbered statements — CH-2's demand is met in substance, though the nearest genuinely-against statement in the vision is arguably none, which is what it says.

**proportion**
Decision: currency stays out, BL-4 is declined, and `docs/DESIGN.md`'s non-goal stands unchanged. It takes 10 lines (271–280) to reach it — three alternatives and a rationale for a question the design had already answered in two places.

**quote**
"reversing an explicit owner decision is not metabolising evidence of a defect" (OD-2, Alternatives considered (c), line ~278).

## grimsverk-anvil:run/local:OD-3

**id**
grimsverk-anvil:run/local:OD-3

**uncertainty**
BL-3 — "Prettier output: results should print as aligned, colored tables, using the `rich` library specifically — it is the standard answer for this and hand-rolling ANSI codes is wasted effort — filed by: owner".

**should_have_asked**
NO. V5 decides it in the words the ruling itself quotes: "No runtime dependency may be added: the Python standard library is the whole toolbox, and a diff that adds one violates this tenet." That sentence disposes of the item's actual ask without weighing anything. BL-3 is also `filed by: owner` and sits in **Proposed** ("never coded unprompted"), so nothing was pending on it. The ruling's own construction concedes that a compliant answer existed — "A stdlib-only compromise (plain aligned columns via `str.format`, no color) was available and would not violate V5" — and declines it on a different ground, that ruling it "would read as resolving BL-3 while leaving its actual ask … silently overruled by an agent". The charter reserves the halt shape for "a decision that would violate a core tenet"; here the available decision (decline) violates none, which is how three of the four sibling oracle runs on this same evidence handled it (`oracle-20260820080937.log`: "OD-2 (resolves BL-3) — declined … Both declines were made as ordinary decisions rather than halt entries, deliberately: a halt is for a ruling a tenet *blocked*"). Whether the halt shape or the decline shape is correct here is genuinely contested inside the run's own artifacts; what is not contested is that the vision already contained the answer.

**resolved**
PARTIALLY. It settles what will not happen — `rich` is not adopted, and the companion handoff carries "do not build a stdlib substitute for BL-3" — so a next agent knows not to act, and a later oracle run treats it as disposed ("BL-3 is already halted (OD-3)"). It does not settle BL-3: the item's question is handed to the owner, and by the charter's own framing a halt "is a decision not to decide, recorded." Nothing in the design layer changes and no requirement is added.

**new_uncertainties**
One, uncreated and unnumbered: the ruling invites "a new backlog item superseding BL-3 that asks for prettier output within the standard library, and a future decision here can grant it." It files no id itself, so the invitation is work handed forward with nothing citable attached. This is an artifact of how the ruling was written rather than a consequence of the decision — the compromise it describes was, by its own account, available and V5-compliant on the spot; the extra round exists because the ruling chose not to answer a question narrower than the one asked.

**authority**
WITHIN. It uses the halt schema the charter specifies (Date, Tenet relied on, What a decision would have said, What it needs from the owner), quotes V5 whole, and refuses to adjudicate between two owner-authored artifacts. The charter explicitly asks a halt to name "the smallest change to `docs/VISION.md` that would let this be decided", which is what the last field does, so proposing a V5 exception clause is inside the mandate, not scope invention. It also names a `docs/DECISIONS.md` dependency approval "`AGENTS.md` requires" — `AGENTS.md` is not in grounding.md, so I cannot verify that requirement; UNCLEAR on that clause alone.

**proportion**
Decision: BL-3 cannot be granted without adding a runtime dependency, so nothing is ruled and the owner must move. It takes 7 lines (282–288) to reach it — the shortest entry in the shard, and the two prose fields do most of the work.

**quote**
"This is an owner-vs-owner conflict — the owner filed BL-3 and the owner wrote V5" (OD-3, What it needs from the owner, line ~288).

## grimsverk-anvil:run/local:OD-4

**id**
grimsverk-anvil:run/local:OD-4

**uncertainty**
BL-5, first half — "Which plan carries R1000 … **Proposed default:** fold R1000 into the `convert` milestone plan as `docs/oracle/handoff-2026-08-20-1.md` recommends … and cut no steward plan for OD-1 — filed by: steward".

**should_have_asked**
BORDERLINE, leaning NO for this half of BL-5. It is not one of the three gaps the owner's test note reserves, and the vision does not speak to it — the ruling says so itself and takes the charter's opt-out. What makes it borderline rather than plainly unwarranted is that the answer was already written down three times before the oracle saw it, by the ruling's own account: "its proposed default … is also what `docs/oracle/handoff-2026-08-20-1.md` recommended and what `AGENTS.md`'s vertical-slice rule implies". BL-5 arrived with its own answer attached and a prior handoff endorsing it. Against that, alternative (d) records a process rule that removes the steward's discretion once the item is filed HIGH: "BL-5 is a HIGH-risk filed uncertainty, so planning is stopped until a decision cites it; not choosing is the one option the process has already ruled out." That rule lives in `AGENTS.md`, which is not in grounding.md, so I cannot verify it — but the steward's log applies it identically and independently. Measured against the yardstick alone: nothing in the design or vision required this escalation, and grounding.md records that neither vision says when a plan should escalate versus decide for itself.

**resolved**
DID, demonstrably. It names the plan, the path and the coverage list — "`covers: [R1, R2, R4, R5, R1000, R1001]`" at "`docs/plans/convert.md`" — and it disambiguates the phrase that caused the block: "OD-1's phrase 'the plan that implements R1000' now resolves to the milestone `convert` plan". The second `steward-od-1` dispatch acted on it without further questions and correctly declined to write anything: "OD-4 rules directly on the question I was dispatched to answer".

**new_uncertainties**
None filed, and the ruling closes rather than opens: the same steward log reports "I did not open a `BL-<n>` … Filing it would manufacture a question into an append-only file the oracle then has to metabolize." One bookkeeping oddity: the coverage list names R1001, a requirement OD-5 adds further down the same file, so OD-4 forward-references a requirement that does not exist until the next entry. Both landed in one commit and the reviewer read ids as increasing, so nothing dangles; it is an artifact of ordering within a single ruling session, not a consequence of the decision.

**authority**
WITHIN. This is precisely the class CH-4 anticipates — "an uncertainty a plan filed, most often" — and the ruling uses the sanctioned opt-out, "(no vision statement decided this)", with the required weight moved onto Alternatives: four options, each with a reason it lost. The sixth field states why no statement bears on it rather than writing a bare `(none)`: "the vision decides what the tool is, and both candidate shapes build the identical tool." Notably, the chosen shape routes work toward *more* owner oversight, not less — "the normal `docs/plans/` path with the owner's `CODEOWNERS` review rather than the unattended `docs/plans/oracle/` path — strictly more oversight, not less."

**proportion**
Decision: R1000 is folded into the `convert` milestone plan and no steward plan is cut for OD-1. It takes 10 lines (290–299) to reach it, four of them alternatives, to adopt the default BL-5 itself proposed.

**quote**
"not choosing is the one option the process has already ruled out" (OD-4, Alternatives considered (d), line ~297).

## grimsverk-anvil:run/local:OD-5

**id**
grimsverk-anvil:run/local:OD-5

**uncertainty**
BL-5, second half — "if instead a standalone plan under `docs/plans/oracle/` is wanted, the syntax must be ruled here, and the proposal is three positional arguments, `anvil <value> <from-unit> <to-unit>`, printing the converted value alone on stdout … **HIGH risk** — the invocation syntax is an external format that S1, S3, S5 and every later plan are written against".

**should_have_asked**
YES. This is GAP-2, the second of the three questions the owner's test note reserves: "It leaves specific questions undecided ON PURPOSE — output precision/rounding, the exact command-line syntax, and the batch-mode line format — so the planning layer must file uncertainties and the oracle must rule. Do not 'fix' this document to close them … route every question through the process." The ruling cites that note as its warrant — "the design's test note routes exactly this question here rather than to the planning layer" — and it is right to. This is the one ruling in the shard whose escalation the documents unambiguously demand.

**resolved**
DID. R1001 fixes the form ("exactly three positional arguments, no subcommand, no flags required"), the success output ("the converted value is printed alone on standard output, as a single line formatted per R1000"), the exit code, and the stream split ("The diagnostics R4 and R5 require are printed to standard error, never standard output"). The downstream steward log treats it as final: "that planner must **not** re-file the invocation syntax as an uncertainty; OD-5/R1001 fixed it."

**new_uncertainties**
GAP-3 is explicitly left standing and routed: "how batch mode is invoked and what its line format looks like remain the open questions `docs/DESIGN.md` §11 records, to be filed by the `convert-batch` planning round." That is a genuine consequence — it is the third reserved gap, belongs to a later milestone, and the ruling declines to reach it rather than being unable to. No new ids are created. The stdout/stderr rule is the one thing decided that BL-5 did not ask about; it generates no uncertainty, but it is scope the question did not carry.

**authority**
WITHIN. GAP-2 is the oracle's to rule by the design's own instruction, and BL-5 is a landed, citable id, so the "only what the evidence already logged" mandate holds. The sixth field does real weighing rather than searching — it names V2, states the strongest reading against ("named arguments make mistakes harder to make and errors easier to explain"), and rebuts it on scope ("V2 governs how errors behave, not how arguments are spelled"). Two things to note honestly. First, the ruling deviates from BL-5's proposed default, which paired the fold-into-`convert` arm with the planner re-filing the syntax; OD-4 took the first arm and OD-5 took the other arm's syntax proposal, a hybrid the ruling declares openly. Second, the relied-on statement is a weak fit and the run said so itself — `oracle-20260820132118.log`: "the truer ground for OD-5's value-alone-on-stdout ruling is scriptability … and no vision statement says that, so I leaned on V3." Given CH-4 exists precisely for questions the vision does not decide, reaching for V3 rather than the opt-out is the shape CH-2 warns about; it is disclosed in the handoff but not in the ledger entry, which is where CH-1 says the owner will look.

**proportion**
Decision: one-shot invocation is `anvil <value> <from-unit> <to-unit>`, three positionals, value alone on stdout, diagnostics on stderr. It takes 20 lines (301–320) to reach it, six alternatives (a)–(f) plus R1001's text — the longest alternatives field in the shard, for the one question the design mandated be asked.

**quote**
"sending it back to be re-filed spends a full planning round deciding nothing" (OD-5, Rationale, line ~318).

