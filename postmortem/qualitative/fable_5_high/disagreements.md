MODEL: Claude Fable 5 · EFFORT: high · SLUG: fable_5_high

# disagreements.md — every field where the paired readers differ

Differences are quoted from both readers and NOT resolved. A field counts as differing when: the verdict label differs (should_have_asked / resolved / authority); the cited ids differ (uncertainty / new_uncertainties); the line count differs (proportion); the chosen passage differs (quote).


Total differing fields: 53 across 37 rulings × 7 fields = 259 paired fields.
- S1: 12 differing fields over 11 rulings
- S2: 19 differing fields over 11 rulings
- S3: 8 differing fields over 5 rulings
- S4: 7 differing fields over 5 rulings
- S5: 7 differing fields over 5 rulings


## Shard S1


### mobo:main:OD-1 — new_uncertainties
- A: none generated; ESC-17's "unverified — pending" stub remains open, but it predates the ruling and the ruling says so ("the incident record (ESC-17) stands") — not an artifact of this ruling.
- B: none generated; BL-12 remains open by design, which is a pre-existing state, not a product of this ruling.


### mobo:main:OD-1 — quote
- A: "silence here reads as 'nothing found'" (OD-1, Alternatives considered, oracle-mobo.md line 248)
- B: "no work an agent here may lawfully do" (OD-1, Rationale)


### mobo:main:OD-2 — new_uncertainties
- A: none — the residual candidates (widening `escape-refs.sh`, a pre-open self-review harness) pre-exist in the ESC rows and are explicitly left with the owner, not newly created.
- B: none generated; the standing stubs and owner-gated candidates (widened `escape-refs.sh`, pre-open self-review) predate the ruling.


### mobo:main:OD-2 — quote
- A: "each escape's recurrence is already guarded" (OD-2, Rationale, oracle-mobo.md line 266)
- B: "Nothing here is plannable by an agent" (OD-2, Rationale)


### mobo:main:OD-3 — new_uncertainties
- A: the chore-branch bookkeeping itself — a genuine consequence of the closure lifecycle, but it is directed at nobody and carries no BL id, so whether anything picks it up is left to chance; that gap is an artifact of how the ruling was written (it names the work but cannot commission it).
- B: none generated; ESC-23's actionlint candidate remains a pending stub, correctly labelled as such ("the stub stays a stub").


### mobo:main:OD-4 — new_uncertainties
- A: none — the ruling's downstream effects (an honest R28 ratio) are exactly what it intends, and later rulings (OD-13) build on R1000 rather than repair it.
- B: none generated; the fixture it demands is recoverable from BL-10's own recorded figures, unlike OD-6's later fixture problem. R1000 is later load-bearing for OD-5/OD-13, but those are separate evidence chains, not artifacts of this ruling.


### mobo:main:OD-5 — quote
- A: "reversing a recorded owner ruling … is not this ledger's to do" (OD-5, Alternatives considered, oracle-mobo.md line 310)
- B: "this decision is superseded at the cost of one entry" (OD-5, Vision statements against — and it was, by OD-13)


### mobo:main:OD-7 — new_uncertainties
- A: BL-18 — artifact of how it was written: the regression cites a title with no recorded provenance, the same drafting flaw as R1002's fixture clause, resolved by applying OD-16's reconstruction rule.
- B: BL-18 (what is the real B850I review's title) — an artifact of how the ruling was written: it pinned a regression to an artifact ("the real B850I review's title") that exists in no commit, journal, or run record, forcing a later provenance workaround.


### mobo:main:OD-7 — quote
- A: "which mechanism is the plan's choice, the behaviour is fixed here" (OD-7, Alternatives considered, oracle-mobo.md line 358)
- B: "the real B850I review's title auto-includes on its chipset" (OD-7, R1003 text — the unrecoverable referent)


### mobo:main:OD-9 — new_uncertainties
- A: none filed or invited; note only that R1005 generalizes from the measured `estimate` case to "a pipeline stage whose upstream artifact is missing" — a widening beyond BL-7's single evidence point, though a natural closure of the defect class rather than new scope.
- B: none generated.


### mobo:main:OD-10 — new_uncertainties
- A: BL-19 — partly a genuine consequence of the forwarding rule colliding with argparse's auto-registered help, partly an artifact of the requirement's wording ("every flag a subcommand documents") not naming the one flag the dispatcher inherently owns.
- B: BL-19 (whose help prints for `aliases --help`) — mostly a genuine consequence of the forwarding decision (argparse owns `-h` before dispatch), sharpened by an artifact of wording: R1006 says every flag a subcommand "documents" is reachable while the mechanism forwards only what the dispatcher "does not recognise", and `--help` falls between the two.


### mobo:main:OD-11 — quote
- A: "a tracked home, and one authoritative way to find it" (OD-11, Rationale, oracle-mobo.md line 438)
- B: "hand-authored input, not cached corpus" (OD-11, Rationale)


## Shard S2


### mobo:main:OD-12 — proportion
- A: Every future plan's Signatures block names the module of every shared type, ratifying `FetchFailure`'s corrected placement — reached in about 17 lines, the shard's shortest and best-proportioned ruling.
- B: The decision — future plans state each shared type's home module, ratifying `FetchFailure`'s move — took ~17 ledger lines, proportionate.


### mobo:main:OD-12 — quote
- A: "anything both blind sides can observe must live in the plan, not in prompts" (OD-12, Alternatives considered)
- B: "anything both blind sides can observe must live in the plan" (OD-12, Alternatives considered)


### mobo:main:OD-13 — new_uncertainties
- A: BL-20, BL-21 and BL-22 all descend from this supersession (all filed by the OD-13 steward or its sequel): a superseded id in an append-only ledger read by supersession-blind scripts. Genuine consequences of the decision meeting the tooling, not artifacts of wording — though the ruling did not anticipate them.
- B: BL-20, BL-21 and BL-22 all descend from this supersession — a driver that can dispatch the dead plan, a coverage script that cannot read `Requirements superseded:`, and the resulting steward livelock. All three are genuine consequences of exercising the supersession mechanism inside tooling that cannot parse it, not artifacts of the ruling's wording; none was foreseeable from BL-14's text alone.


### mobo:main:OD-16 — quote
- A: "The number 52 carries no evidentiary weight anywhere in the suite." (OD-16, discharge list, final bullet)
- B: "a suite asserting measured provenance it lacks is the false record" (OD-16, Alternatives considered)


### mobo:main:OD-17 — uncertainty
- A: BL-18 — "What is the real B850I review's title?" (LOW; the title "is in no commit, no journal entry and no run record")
- B: BL-18 — "What is the real B850I review's title?" (also cites BL-9)


### mobo:main:OD-17 — quote
- A: "The reconstruction is faithful in the one dimension the regression turns on." (OD-17, Rationale)
- B: "a title fetched today is not the title BL-9 measured" (OD-17, Alternatives considered)


### mobo:main:OD-18 — uncertainty
- A: BL-19 — "When `--help` follows a subcommand — `find-best-mobo aliases --help` — whose help prints, the subcommand's or the dispatcher's?" (LOW)
- B: BL-19 — "When `--help` follows a subcommand… whose help prints, the subcommand's or the dispatcher's?" (also cites BL-5)


### mobo:main:OD-19 — uncertainty
- A: BL-20 — "The driver will eventually commission a superseded plan slice … 'never build it' is nobody's job to enforce"
- B: BL-20 — "The driver will eventually commission a superseded plan slice" (also cites BL-14)


### mobo:main:OD-19 — should_have_asked
- A: BORDERLINE — the only real fix is an owner edit to a `CODEOWNERS`-held plan ("nothing an agent may write does"), which is functionally an escalation-needed state; but the system's only escalation form (a halt) requires a tenet at stake and none is, the vision opt-out is accurate, and the ruling does route the ask to the owner in the strongest channel it has.
- B: NO — the substance (the slice contradicts R5, R28 as amended, R1000, R1008) was already decided by the owner and OD-13, and the vision's own framing ("approximately never a reason to halt and ask") fits: no tenet at stake, a decision available. The one thing only the owner can do — the closing edit — is not dodged: the ruling names all three forms and their honest timing, routed through the ledger the owner reads.


### mobo:main:OD-19 — new_uncertainties
- A: none generated; OD-21 later records that fixing the livelock re-arms this hazard, but that chain runs through BL-21/BL-22, not this ruling's wording.
- B: none generated; the ruling's reliance on future agents reading the ledger is a known weakness it addresses by placing the prohibition where the review gate reads at every base commit, and OD-21 later reuses the pattern.


### mobo:main:OD-19 — quote
- A: "makes the inevitable dispatch harmless rather than pretending to prevent it" (OD-19, Rationale)
- B: "the decision makes the inevitable dispatch harmless rather than pretending to prevent it" (OD-19, Rationale)


### mobo:main:OD-20 — uncertainty
- A: BL-21 — "A superseded requirement id is uncoverable, and coverage says NOT PLANNED forever"
- B: BL-21 — "A superseded requirement id is uncoverable, and coverage says NOT PLANNED forever" (also cites BL-14)


### mobo:main:OD-20 — resolved
- A: PARTIALLY — for agents it settles everything (no plan may claim R1001 in `covers:`, no planning commissioned, the pairing rule bound); but its instruction that a superseded-only `coverage.sh` exit 1 "is read as 'no gap' … by anything that branches on it" is addressed to a shell script that cannot read rulings, and BL-22 measured exactly that gap reaching the dispatch path anyway.
- B: DID for its filed question — no plan claims a superseded id, the pairing rule binds ("R1008 already opens its closing sentence 'Supersedes R1001'"), the script shape is specified for the owner. But its operative clause — an exit 1 with only superseded gaps "is read as 'no gap'… by anything that branches on it" — addresses a bash script that cannot read prose, and within hours the driver's step 4 proved it (BL-22). The residue was outside BL-21's text, so DID against its evidence, with that limit visible in its own wording.


### mobo:main:OD-21 — uncertainty
- A: BL-22 — "R1001's false gap livelocks the driver on a steward for OD-5" (measured: the driver "can never reach orchestration, milestone planning or acceptance again")
- B: BL-22 — "R1001's false gap livelocks the driver on a steward for OD-5" (also cites BL-21)


### mobo:main:OD-21 — should_have_asked
- A: BORDERLINE — the delivery loop is provably stuck and only an owner script edit can unstick it, which is the strongest case in the shard for owner attention; no tenet is at stake so a halt was unavailable by the system's own rules (the ruling weighs and rejects it as alternative 4), and it escalates in the only channel it has, raising the fix "in priority order" as "the single edit standing between the driver and any further unattended progress."
- B: NO — the conduct rule (write no plan, cite, stop) was reachable by extending OD-19's own pattern, and V3 ("Cost is about not being *stupid*…") genuinely decides the conduct half: the measured cost is a full unattended session per cycle. The part only the owner can fix is escalated as loudly as this system allows — a prioritized "For the owner" list naming the single unlocking edit — which is the designed channel; a halt was correctly unavailable (no tenet at stake).


### mobo:main:OD-21 — resolved
- A: PARTIALLY — the steward's conduct is fully settled (write no plan, cite, stop, without re-deriving the supersession), converting a session-sized spend per cycle into one citation; the livelock itself stands, and the ruling says so plainly.
- B: DID — the standing rule is stated generally ("so the next supersession does not need a BL-22 of its own"), the next steward can stop for the price of one citation, and the ruling is honest that it does not unstick the driver: "nothing an oracle may write can".


### mobo:main:OD-21 — quote
- A: "This does not unstick the driver — nothing an oracle may write can" (OD-21, Rationale)
- B: "make it harmless, and now also cheap" (OD-21, Rationale)


### mobo:main:OD-22 — new_uncertainties
- A: the one acknowledged guess (that the owner wants M2's minimal report generator deferred — grounded in BL-23's own text); and the disclosed fact that an oracle-added requirement routes through "the one path the livelock leaves open" — whether that dispatch actually reaches OD-22 while OD-5's false gap stands is asserted, not demonstrable from the ruling text.
- B: none filed. Two latent residues, neither logged: `acceptance/S3.sh` must land "in the same change that commits the first real calibration record", a temporal coupling nothing checks; and the ruling candidly notes the steward path "happens to be the one path the livelock leaves open" — R1011's genuine S3 rationale keeps that from being a dodge, but the dual motive is in the text.


### mobo:main:OD-22 — proportion
- A: Stage B is planned now at BL-23's boundary, with R1011 turning the calibration record and spend-guard readings into committed, acceptance-checkable evidence — about 42 lines.
- B: The decision — plan Stage B now, at BL-23's boundary, with calibration and spend readings as committed evidence (R1011) — took ~43 lines for three sub-decisions plus a requirement, proportionate for the first budget-spending commission.


## Shard S3


### anvil:local:OD-1 — resolved
- A: DID — a concrete, deterministic rule (`format(value, '.12g')`, applied everywhere a value prints) plus a named measurement obligation; the steward could and did act on it the same morning.
- B: PARTIALLY — the precision question itself is settled decisively (`.12g` at the output boundary, one-shot and batch, internal arithmetic untouched), but the mandatory measurement rider was not executable as written: it bound "the plan that implements R1000" to carry a row in `acceptance/S1.sh`, a script that cannot exist while §11 still withholds the invocation syntax. The very next dispatched agent stopped on exactly this ("Stopped: plan pending oracle ruling on BL-5. No plan was written." — 080932-steward-od-1.log:7), forcing two further oracle rounds (OD-4, OD-5).


### anvil:local:OD-1 — proportion
- A: Printed results are capped at 12 significant digits via `.12g` at the output boundary only. Reached in the ~10-line eight-field block; ~30 lines total including the R1000 text and the measurement prose (oracle-anvil-local.md lines 240–269).
- B: Printed results are formatted to at most 12 significant digits via `format(value, '.12g')`, applied identically everywhere a value prints. The block runs ~30 lines (oracle-anvil-local.md:240-269), roughly 10 to the ruling and 20 of measurement prose — the 20 being where the BL-5 problem was planted.


### anvil:local:OD-3 — new_uncertainties
- A: it invites an owner action (amend V5, or a superseding BL item asking for stdlib-only prettiness) — a genuine consequence of the halt shape, not a wording artifact; no new BL ids created.
- B: none filed; it invites exactly one thing — an owner edit to V5 or a superseding backlog item — which is a genuine consequence of the halt shape, not an artifact of wording. Its reading that BL-3 "rules out hand-rolled ANSI as wasted effort" (foreclosing the stdlib compromise) is supported by the item's own text.


### anvil:local:OD-3 — proportion
- A: BL-3 is neither granted nor declined; only the owner can resolve `rich` against V5. ~7 lines (282–288), the shortest ruling in the shard.
- B: BL-3 cannot be granted without violating V5, so the oracle halts and names the smallest owner action that would unblock it. Seven lines (oracle-anvil-local.md:282-288) — the shortest ruling in the shard.


### anvil:local:OD-3 — quote
- A: "no agent should pick the winner" (OD-3, "What it needs from the owner", line 288)
- B: "which is why no agent should pick the winner" (oracle-anvil-local.md:288, What it needs from the owner)


### anvil:local:OD-4 — new_uncertainties
- A: none — it consumes BL-5 rather than generating anything. Its rationale's `covers: [… R1000, R1001]` leans on R1001 from OD-5 in the same commit, a forward reference but not an open question.
- B: none genuine. Two artifacts of how it was written: the chosen alternative's `covers: [… R1000, R1001]` cites R1001, which exists only because OD-5 lands in the same run — a same-commit forward dependency; and "OD-1's phrase … now resolves to the milestone `convert` plan" reinterprets a landed decision's prose with "Requirements superseded: (none)", exposing that the ledger's supersession grammar covers requirements but not prose.


### anvil:local:OD-4 — proportion
- A: R1000 is folded into the normal-path `convert` milestone plan and no steward plan is cut. ~10 lines (290–299), with one very long Alternatives field carrying four options for a HIGH-risk item — dense but proportionate.
- B: R1000 is folded into the owner-reviewed `convert` milestone plan and no steward plan is cut. Ten lines (oracle-anvil-local.md:290-299).


### anvil:local:OD-5 — proportion
- A: One-shot invocation is `anvil <value> <from-unit> <to-unit>`, printing the R1000-formatted value alone on stdout. ~20 lines (301–320), six weighed alternatives — the shard's most lavish Alternatives field, though an external format S1/S3/S5 are written against arguably earns it.
- B: One-shot invocation is `anvil <value> <from-unit> <to-unit>`, printing the bare converted value on stdout with diagnostics on stderr (R1001). Twenty lines (oracle-anvil-local.md:301-320), most of it a six-alternative sweep — heavy, but arguably earned for a permanent external format that S1, S3, S5 and every later plan are written against.


## Shard S4


### anvil:web:OD-1 — quote
- A: "It is a defect." (OD-1 Rationale — the oracle closing the question §11 deliberately left open)
- B: "It is a defect. 0.1 km is exactly 100 m" (OD-1 Rationale, oracle-anvil-web.md line ~271)


### anvil:web:OD-2 — new_uncertainties
- A: none filed. It invites one owner action (edit V5 or re-file BL-3 without `rich`) — a genuine consequence of choosing the halt shape rather than an artifact of wording. The oracle log's note that a wrapped vision quote escapes the check (oracle-20260820130522.log, final paragraph) is a separate observation, not generated by this ruling.
- B: no BL ids generated. It invites one owner action (edit V5, or file a successor to BL-3) and pre-frames the follow-on question that would then exist ("plain output versus hand-rolled alignment — becomes decidable under V3") — both genuine consequences of a halt, not artifacts of wording. Minor schema wrinkle: the halt template's Evidence line reads `ESC-<n>` and OD-2 cites a BL id; no confusion resulted.


### anvil:web:OD-3 — quote
- A: "the V1 worst case wearing a feature's clothes" (OD-3, line 343)
- B: "this is the vision agreeing with the design against a single-sentence proposal" (Rationale, lines 356–357)


### anvil:web:OD-4 — new_uncertainties
- A: none filed as BL items, but the ruling manufactures two obligations on a plan that does not exist: the `convert-batch` plan "must (1) print its result lines through `format_result`, and (2) carry a precision-sensitive row in `acceptance/S5.sh`" (lines 403-406). These are a genuine consequence of accepting the half-coverage (they close the gap the alternatives field (a) would have closed mechanically), and later rulings did inherit them (OD-10 line 836-837 "Its fixture carries OD-4's obligation"). Not an artifact — but note they live only in ledger prose and a handoff, with no requirement id, so `coverage.sh` cannot see them; the ruling admits it chose obligation over enforcement (line 380-383).
- B: none filed, but the ruling manufactures two **obligations** on a plan that does not exist yet: the `convert-batch` plan "must (1) print its result lines through `format_result`, and (2) carry a precision-sensitive row in `acceptance/S5.sh`". These are a genuine consequence of accepting half-delivery (the batch half of R1000 has to be observed somewhere) — but they live only in Rationale prose and a handoff, with no requirement id, so nothing mechanical enforces them; they propagated only because OD-10 (line 837) chose to restate them. That fragility is an artifact of how the ruling was written: the rejected alternative (a) — split R1000 into two ids — was the mechanically enforced version, rejected as "spends two new requirement ids".


### anvil:web:OD-5 — should_have_asked
- A: YES — This is one of the three questions the design's owner-authored TEST NOTE deliberately leaves undecided ("exact CLI syntax") "so planning must file uncertainties and the oracle must rule", and DESIGN "Decisions deliberately NOT taken (see §11)" lists "exact argument syntax and how batch mode is invoked". The planner was right to stop (plan-20260820134009.log: "I could not write slices for it, because the design leaves two things open on purpose"). The vision does not fix a syntax; V2 and V3 only constrain it (loud usage error, small grammar). Escalation to the oracle was the designed path, and this is the shard's one item where filing was unambiguously warranted.
- B: NO — not because the answer was obvious, but because the design document assigns this exact question to the oracle. grounding.md, DESIGN.md test note: "the design DELIBERATELY leaves three questions undecided — output precision/rounding, exact CLI syntax, and the batch-mode line format — so planning must file uncertainties and the oracle must rule." Escalating to the owner would have defeated the test. The bare-`anvil` half was additionally answerable from R5 ("Missing or surplus arguments: print usage, exit non-zero") plus V2 ("refuse loudly rather than guess silently"), and the positional order from the design summary's own phrasing, which the ruling cites.


### anvil:web:OD-5 — new_uncertainties
- A: (1) BL-7 was filed alongside BL-6 by the same planner and ruled next as OD-6 — a sibling, not generated by OD-5. (2) The ruling explicitly carves out BL-1: "if BL-1 is later granted, its decision supersedes this matching sentence only" (line 468-469) — a genuine consequence of fixing exact-symbol matching while aliases are unruled, handled cleanly. (3) It hardens "an unrecognised flag" and "`--batch` combined with positionals" into R5 usage errors (lines 465-468); BL-6 asked only about positional order and how batch is invoked. This is scope the ruling added by writing, not by evidence — small, defensible under R5, but not asked. (4) BL-9 (non-finite parse) arose from the steward implementing R1001's grammar; a downstream consequence of having a concrete parser to write, not of this ruling's wording.
- B: (1) BL-1 aliases — pre-existing and correctly quarantined: "if BL-1 is later granted, its decision supersedes this matching sentence only"; genuine consequence of choosing exact matching now. (2) Batch line format — explicitly left for the `convert-batch` planner, who filed BL-10/BL-11; genuine, and the design's §11 already reserved it. (3) BL-9 (non-finite parse) surfaced from the plan this ruling unblocked, not from anything the ruling said; a consequence of building, not of the decision. (4) An artifact: V3 appears as both the second "Vision statement relied on" and the sole "Vision statements against", with the against-paragraph concluding "V3 argues for it, not against it" — the sixth field is meant to name the statement that most nearly forbids the decision, and the ruling instead argues the same statement on both sides. No uncertainty follows, but the field does not do the work the ledger preamble says it exists for (lines 80–90).


### anvil:web:OD-5 — quote
- A: "reserving `--batch` decides today's behaviour without building R6" (OD-5, line 457)
- B: "the smallest grammar whose refusals are loud" (Rationale, line 451)


## Shard S5


### anvil:web:OD-6 — new_uncertainties
- A: none filed. The ruling deliberately does NOT decide the batch line format ("governs single-shot output only") — that is the pre-existing §11 gap, later filed as BL-10/BL-11, and OD-6's explicit self-scoping is what made BL-11 well-formed rather than an artifact. The vision gap ("who output is for") noted in oracle-20260820152400.log is an invited owner edit, an artifact of how thin V1–V6 are on audience, not a consequence of the decision itself.
- B: no new ids at ruling time. Two genuine neighbours: (1) BL-11 was later filed against R1002's own self-limiting sentence — a genuine, deliberate hand-off of the pre-existing §11 batch gap, not an artifact; (2) a finite input that overflows *during* conversion would be printed as a "result" under R1002 — surfaced later by the oracle itself (oracle-20260820155617.log) as a gap with no id; a genuine consequence of guaranteeing stdout carries whatever the math produced, unaddressed here.


### anvil:web:OD-7 — quote
- A: "'covered' means 'scheduled where the work actually happens'" (OD-7, Rationale)
- B: "bookkeeping pretending to be a slice" (line 588, Alternatives considered (a))


### anvil:web:OD-8 — new_uncertainties
- A: one, unfiled: a finite input can still overflow during conversion (~`1e305` km to mm gives `inf`, which R1002 would then print as a result). This is a genuine consequence of drawing the finiteness line at parse time only; it appears in oracle-20260820155617.log and the handoff as a flagged owner decision ("no logged evidence covers it, so I had no mandate"), not in the ruling text, and carries no BL id — surfaced honestly but left citable by nobody until the owner files it.
- B: (1) Scientific-notation acceptance (`1e5`) — explicitly left open at line 647-648 ("stays open ('may be ignored')"); pre-existing DESIGN §6 gap, not created by the ruling, and the ruling is written to hold on either answer. (2) Overflow during conversion, not at parse — the ruling's own guard claim is parse-only ("the value parser returns only finite floats", line 659), and the oracle's log admits the gap the same run: "a *finite* input can still overflow *during* conversion (about `1e305` km to mm gives infinity), and R1002 would print it" (oracle-20260820155617.log). Genuine consequence of choosing a parse-time guard; it is in the log and handoff, not the ruling, and no BL was filed, so it is invisible to the ledger. (3) A new plan (`od8-nonfinite-values`) consisting of two acceptance rows, "buildable only once the `convert` milestone has produced `acceptance/S3.sh`" (line 678-679) — an artifact of the append-only process (the landed plan cannot be amended), not of the decision; it also makes `coverage.sh` report R1003 unplanned until then, which the oracle log calls "correct".


### anvil:web:OD-8 — quote
- A: "a number-shaped answer that means nothing, presented confidently on standard output" (OD-8, Alternatives considered (a))
- B: "catches every route to a non-finite result in one guard" (line 631-632, Alternatives considered (b)) — revealing because the oracle's own log concedes the same run that conversion-time overflow is a route it does not catch.


### anvil:web:OD-9 — new_uncertainties
- A: none filed. Two carried forward by design rather than generated: the BL-1 alias caveat is inherited verbatim from R1001 ("supersedes this one identically"), and the blank-line skip is flagged in the run report as "the one judgement in this run they may want to reverse" — a genuine consequence of choosing skip over refuse, honestly labelled, reversible by one entry.
- B: (1) The blank-line skip is explicitly handed to the owner for possible reversal ("if the owner would rather see blank lines refused, a superseding decision costs one entry", line 725-726; oracle log: "the one judgement in this run they may want to reverse"). Genuine consequence of the decision, and correctly flagged rather than hidden. (2) A second stdin document in `acceptance/S5.sh` asserting the blank-line skip (line 749-751) — S5 in §13 is a five-line criterion; adding a case outside it is a genuine consequence of the durable-evidence rule, but it widens what an S5 script asserts beyond what S5 states, without a waiver or a new criterion. (3) The message text for a wrong-token-count failed line is left to OD-10, which in turn says only "a message naming that line's defect" (line 821-822) — the wording remains unspecified; artifact of splitting one format across two rulings. (4) The BL-1 alias caveat is carried forward verbatim (line 732-734) — pre-existing, not new.


### anvil:web:OD-9 — quote
- A: "a blank line makes no request to refuse" (OD-9, Vision statements against field)
- B: "A user who knows the tool already knows the file format." (line 721, Rationale)


### anvil:web:OD-10 — new_uncertainties
- A: none filed. The exact `error:` prefix spelling is self-declared cosmetic with a cheap supersede path — an artifact of the schema's confidence discipline, not an open question. The recurring vision gap ("the vision never says who output is *for*", oracle-20260820164325.log) is again flagged for one owner sentence; it is a gap in the yardstick, not something this decision created.
- B: (1) The exact wording of the failed-line message for a token-count defect ("a message naming that line's defect", line 821-822) — unspecified; artifact of writing R1005 in terms of "the same message single-shot writes" when single-shot has no such case. (2) Exit code for an empty input: R1005 rules "0 otherwise, including an input with no requests" (line 824-825) — BL-11 did not ask; genuine consequence of the blank-line skip in OD-9 (a file of only blank lines now has a defined result), decided in passing without an alternative weighed. (3) BL-11's default said "exit code is 1"; R1005 says "non-zero" — a silent loosening, minor, artifact. (4) A consumer must now check the `error:` prefix on every row; the ruling calls the prefix spelling "cosmetic" (line 811-812) while also making it the only in-band marker scripts can rely on — a superseding change to the prefix would not be cosmetic to those scripts. (5) The oracle's log re-flags a vision gap ("the vision never says who output is *for*", oracle-20260820164325.log) that decided both OD-6 and OD-10 via DESIGN §4's script author rather than a vision sentence; genuine, recorded in the handoff, not in the ruling.
