Reader: Claude Opus 5, effort medium. Shard: S4.

## find_best_mobo:(single lane):OD-18

**uncertainty**
BL-19 — "When `--help` follows a subcommand — `find-best-mobo aliases --help` — whose help prints, the subcommand's or the dispatcher's?" (BL-5 cited as the underlying rework item.)

**should_have_asked**
NO. The answer was already inside the design layer the ruling itself cites: R1006 (added by OD-10) requires that "every flag a subcommand *documents* is reachable from the CLI", and BL-19's own text states the consequence — "`--check` is documented nowhere else". The mobo `docs/DESIGN.md` contains no owner instruction to route CLI-syntax questions through the process (unlike anvil's test note, which is not this repo's), and none of the design's own open questions MGAP-1..MGAP-5 covers console output. The steward had already built the forwarding behaviour on its filed LOW default before the ruling existed (`steward-od-10` log: "The default taken is to forward it"), so the ruling ratified shipped work rather than unblocking it. BL-19's stated reason for filing — "the owner may prefer the top-level help to stay reachable after a command name" — is a preference claim the vision does not speak to, and the ruling's own vision field concedes that by taking the opt-out.

**resolved**
DID. It fixes one behaviour and pins the untouched cases with their exit codes: "`find-best-mobo --help` and a bare `find-best-mobo` keep today's output and exit codes (0 and 2), as the merged plan pins." It also names the tests that already observe both sides, so a builder needs nothing further.

**new_uncertainties**
None. The ruling generates no `BL-` or `OD-` id and invites none. The one forward-looking constraint it carries — that `subcommand-flag-forwarding` and `refuse-on-missing-artifact` "share every command module … and the two are never built in parallel" — is a restatement of a sequencing fact already in both plans, not a new uncertainty.

**authority**
WITHIN. It uses the charter's explicit opt-out, `(no vision statement decided this)`, which the charter provides for "the ruling class the vision genuinely does not decide — an uncertainty a plan filed, most often", and it discharges that class's obligation with four weighed alternatives rather than one. It adds no requirement and supersedes none. It does not reach for a vision sentence that does not bear on the question, which is the failure CH-2 names.

**proportion**
Decision: `find-best-mobo aliases --help` prints the `aliases` subcommand's help, while the bare and top-level forms keep today's output and exit codes. It takes 20 lines (633–652) to reach it, of which the single **Alternatives considered** field is roughly half.

**quote**
"a question asked about `aliases` is answered with a screen that never mentions `aliases`" — OD-18, **Alternatives considered**, alternative (1).

## find_best_mobo:(single lane):OD-19

**uncertainty**
BL-20 — "The driver will eventually commission a superseded plan slice"; `deliver-phase.sh` "will eventually commission that superseded slice, and nothing an agent may write closes it" (BL-14 cited as the owner's reversing ruling behind it).

**should_have_asked**
BORDERLINE. The substantive answer — slice 1 must not be built — was already settled twice over and the ruling says so: R28 in `docs/DESIGN.md` already records the owner's 2026-08-19 supersession of OD-5, and OD-13 already "marked the plan partly wrong" (oracle log for run 1). BL-20 also files its own conclusion, that "nothing an agent may write does" close it, so the filing asks for a fix it states no agent can supply. What was genuinely open is only the venue: BL-20's real finding is that the prohibition lived in run handoffs, and "a handoff instructs one run's orchestrator, while `deliver-phase.sh` … reads no handoff". Nothing in the mobo vision or design says where such a prohibition should live, so that limb is not answerable from either document; the vision's nearest relevant statement is the one telling agents that V8–V11 collisions are "not a reason to stop working and wait for me", and no tenet is engaged here at all — as the ruling itself records, "A halt was not on the table".

**resolved**
DID, for the question it took. It states a standing prohibition an orchestrator can act on without re-deriving anything: "the correct motion is to open no pull request, report this decision, and stop." It is explicit that it does not close the plan document — "closing the plan is the owner's edit" — and that limb is left open by design rather than by omission, with the timing nuance stated (`status: merged` "is honest … after `feat/capped-whole-transcript-path` merges, not before").

**new_uncertainties**
No id is generated. The ruling invites one open item it hands to the owner — the closing edit on `docs/plans/whole-transcript-threshold.md` — which is a genuine consequence of the CODEOWNERS boundary, not an artifact of the writing. OD-21 later cites OD-19 as its precedent ("what OD-19 did for BL-20's inevitable dispatch") and records that fixing the coverage livelock "re-arms BL-20's hazard"; that is a genuine consequence of leaving the plan document in place, and it is stated in OD-21, not left to be discovered.

**authority**
WITHIN. It takes the charter's opt-out with substantial alternatives, adds and supersedes no requirement, and declines to touch the CODEOWNERS-held plan on the stated ground that "every closing edit is theirs". Two reaches are worth naming: it binds conduct on a dispatched orchestrator, and it says "the review gate should block it citing this decision" — neither the vision nor the design says whether an oracle decision may direct a gate's reviewer, and the yardstick does not settle it. The charter does permit "any prose the decision needs: … what it changes downstream, which plans it affects", which is the nearest sanction for both.

**proportion**
Decision: slice 1 of `docs/plans/whole-transcript-threshold.md` must never be built, an orchestrator dispatched for it opens no pull request and stops, and closing the plan document remains the owner's edit. It takes 31 lines (654–684).

**quote**
"the decision makes the inevitable dispatch harmless rather than pretending to prevent it" — OD-19, **Rationale**.

## find_best_mobo:(single lane):OD-20

**uncertainty**
BL-21 — "A superseded requirement id is uncoverable, and coverage says NOT PLANNED forever": `coverage.sh` "does not read `**Requirements superseded:**`", so R1001 "stays in that universe permanently while no plan can honestly claim it" (BL-14 cited alongside).

**should_have_asked**
BORDERLINE. The semantic half was already written down in the oracle's own charter, which this repo's ledger carries verbatim: "Append-only, and superseded rather than revised … When one turns out to be wrong, write a **new** decision that names the old id and says what replaced it". Reading a retired id as history rather than as unbuilt work follows from that, and the ruling's own reasoning is that derivation — "supersession is this ledger's documented lifecycle — so the current design is the surviving requirements". What was not answerable by an agent is the fix, and BL-21 says so: all three of its directions "live in `.github/scripts/`, a gate path", which the constraints section of the mobo design puts outside agent reach ("Repository process applies in full … the merge pipeline in AGENTS.md"). So the filing was warranted as evidence the oracle alone could act on, while the answer it received was already derivable from the charter it was filed under.

**resolved**
PARTIALLY. It settles the semantics and binds three consequences — no plan may name a superseded id in `covers:`, no planning is commissioned for one, and a coverage exit 1 whose only gaps are superseded ids "is read as 'no gap'". It leaves the mechanical gap open by choice, recording the fix as "recommended … owner-owned and belonging upstream in the template". The evidence that this did not settle the situation for the next agent is in the shard itself: the steward dispatched for OD-5 the same day wrote no plan, spent its session re-deriving the supersession, and filed BL-22, which OD-21 then rules on. The next agent could act correctly, but only by repeating the derivation the ruling had already made.

**new_uncertainties**
BL-22 — "R1001's false gap livelocks the driver on a steward for OD-5". It is a genuine consequence of the decision, not an artifact of the writing: OD-20 chose to rule the semantics and leave the script untouched, and BL-22 is the measured cost of that residue reaching a third path. BL-22's own text says the fix OD-20 recommends "closes this too". OD-21 is the ruling it produces.

**authority**
WITHIN on the vision, with one limb the yardstick does not settle. The vision handling is honest in the way CH-2 demands: it takes the opt-out for the semantics while naming V12 — "Silence has to read as silence." — as the nearest statement against, and lets it do real work, rejecting alternative (3) because leaving the choice open "invites the cheapest implementation, silent subtraction, which is the one form the nearest vision concern actually tells against". It adds no requirement, declines the gate path, and binds a rule only on the ledger it owns. The limb outside the yardstick is the instruction that a `coverage.sh` exit 1 be read as "no gap" "by anything that branches on it": the charter's one sanctioned mechanism for setting a check aside is the `Criterion waived` field, and that field is defined only for `docs/DESIGN.md` §13's `S<n>` criteria, not for `coverage.sh`. Nothing in either document says whether an oracle may direct how a different gate's exit code is read.

**proportion**
Decision: a superseded requirement id is design history, so R1001's `NOT PLANNED` gap is a script limitation rather than unscheduled work, and no plan may claim it. It takes 30 lines (686–715).

**quote**
"R1001's reported gap is a script limitation, not unscheduled work" — OD-20, **Rationale**.

## find_best_mobo:(single lane):OD-21

**uncertainty**
BL-22 — "R1001's false gap livelocks the driver on a steward for OD-5": the driver "emits `PHASE=STEWARD ODS=OD-5` on every cycle and can never reach orchestration, milestone planning or acceptance again" (BL-21 cited as its parent).

**should_have_asked**
NO, for the conduct question the ruling answers. OD-20 had already said it in terms the ruling quotes back: "no plan may name a superseded id in `covers:`; no planning is commissioned for one". The steward that hit the dispatch reached the same answer unaided and recorded that it never had a question — "What I guessed at: nothing. No uncertainty gate fired — the question this dispatch raises was already ruled twice (OD-13, OD-20)" (`steward-od-5` log). BL-22 is therefore a filing of measured evidence, not an uncertainty, and its own Directions are all owner-owned script fixes the oracle cannot make. The one thing the ruling adds over OD-20 is cheapness, and it says so: the point is to stop the steward "without re-deriving the supersession from the ledger". The mobo vision's V8–V11 note — "None of them is a reason to stop working and wait for me" — does not bear here, since the stop this ruling orders is for want of anything lawful to build, not a tenet collision.

**resolved**
PARTIALLY, by its own statement: "This does not unstick the driver — nothing an oracle may write can". It fully settles what a dispatched steward does — "writes no plan and stops, citing this decision" — and generalises it beyond OD-5 so the next supersession needs no fresh filing. The livelock itself it hands to the owner as a three-item priority list, with the `coverage.sh` fix reclassified from hygiene to "the single edit standing between the driver and any further unattended progress."

**new_uncertainties**
No id generated. It surfaces three owner items, all genuine consequences of decisions already taken rather than artifacts of the writing: the `coverage.sh` supersession fix (inherited from OD-20), BL-22's own `oracle-decisions.sh` backstop proposal, and the re-arming of BL-20's hazard — "the first thing the unstuck loop may do is emit `PHASE=ORCHESTRATE SLUG=whole-transcript-threshold`." It explicitly refuses to manufacture one: alternative (3), a ledger entry repeating R1001 on an added-requirements line, is "rejected outright: it is parser-gaming … and an added-requirements line asserting an addition that is not one is a false record."

**authority**
WITHIN, at the edge of V3's reach. It relies on V3 — "Cost is about not being *stupid* — not spending budget I could have used on other projects — rather than a hard constraint" — for the cost of livelocked agent sessions rather than for pipeline token spend, which is the spend V3 sits among in the vision's list ("Not wasting tokens"). Unattended sessions do consume the owner's subscription, so the sentence carries the reading, and the ruling flags the stretch itself by confining V3 to "the conduct half of the ruling" and pushing "the dispatch mechanics themselves" onto **Alternatives considered**. V12 is named against and answered with a mechanism rather than an assurance — every dispatch is already in the run reports, and the stopping steward must name the decision. No requirement added, no gate path touched, no criterion waived.

**proportion**
Decision: a steward dispatched for a decision whose every added requirement has been superseded writes no plan, cites OD-21, and stops. It takes 42 lines (717–758), the longest in this shard.

**quote**
"This does not unstick the driver — nothing an oracle may write can" — OD-21, **Rationale**.

## find_best_mobo:(single lane):OD-22

**uncertainty**
BL-23 — "**Build Stage B: extraction.**" — an owner-approved work item, not a filed question: "Stage B is the first stage that reads a bundle and produces knowledge … **Why it needs its own approval:** … This is the first item that spends model budget on the real corpus."

**should_have_asked**
BORDERLINE, and the three limbs differ. The scope boundary was answerable from BL-23's own text, which the ruling quotes to answer it — "Not covered here, deliberately … This one ends when a calibration batch has been extracted, validated, stored and its factor corrected." The cap figure was answerable from the design, which fixes it in R26 (spend capped at 10% of weekly limits, enforced against `omarchy-agent-usage-claude --limits-only --force`); the ruling's own ground is that "the backlog restates the design, it never defines it". The third limb is different in kind: making S3's projected-versus-actual comparison durable is exactly what the vision's durable-evidence section authorises an oracle to decide, and the yardstick records that DE-c is the one clause under which "adding the observer is part of the decision — and an oracle decision may cite this statement to justify adding one." So two of the three ruled points were already answered by documents the ruling itself cites, and one was not merely warranted but explicitly provided for.

**resolved**
DID. It commissions "**one steward plan** under `docs/plans/oracle/`", names its `covers:` set (R1011 with R8, R9, R10, R26, R27), states where it ends, states what is excluded (M2's report generator, Stages C–E), and pins a build-order dependency with its reason — "a factor calibrated against inflated excerpts is wrong by construction (BL-10's measured 4.8x)". It also decides the ordering question a builder would otherwise hit, that `acceptance/S3.sh` "lands in the same change that commits the first real calibration record — never before it, so no pull request is red for a record that cannot exist yet."

**new_uncertainties**
No `BL-` id is generated. R1011 itself is a new id entering the same coverage universe OD-20 and OD-21 have just spent two rulings on, and it will read as unplanned until the steward plan lands — a genuine consequence of adding a requirement, and one the ruling half-acknowledges when it discusses routing. The ruling's own stated motive is where the artifact risk sits: alternative (2) records that R1011 "is not added to force a dispatch" while conceding in the same breath that "it happens to be the one path the livelock leaves open." That is an uncertainty about the requirement's provenance created by how the ruling is written — it invites the reader to weigh whether the requirement exists for S3 or for the dispatch — and the ruling answers it only by assertion plus a pointer to its own rationale.

**authority**
WITHIN. The vision field quotes the durable-evidence sentence in full and unnumbered, which is what that section's own text contemplates ("the oracle must be able to *cite* it"), and confines its reach honestly: "The plan's boundary and the cap figure's source are process questions no vision statement decides." The sixth field names V13 — "**Burning the weekly limit sifting through completely irrelevant transcripts.** That would genuinely annoy me, and it is the one failure I can name outright." — the sharpest statement available against commissioning the first spending stage, and answers it with the design's existing guard rails (R4/R1004 selection, R8's calibration batch first, R26's readings, R7's stop) rather than dismissing it. It declines to waive S3 on the ground that "nothing has failed", which respects the charter's rule that the oracle "may not mark a criterion passed."

**proportion**
Decision: Stage B is planned now to BL-23's boundary, its cap fraction is read from R26, and R1011 makes its calibration and spend readings committed files verified by `acceptance/S3.sh`. It takes 42 lines (760–801).

**quote**
"it happens to be the one path the livelock leaves open" — OD-22, **Alternatives considered**, alternative (2).
