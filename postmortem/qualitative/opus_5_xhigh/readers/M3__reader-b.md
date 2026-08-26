# Reader assessments — shard M3 (find_best_mobo OD-13..OD-17) — reader-b

**Model:** Claude Opus 5. **Effort:** xhigh. **Run slug:** `opus_5_xhigh`.
Independent reading. This reader saw only its own shard, the frozen
`grounding.md`, the Oracle charter, the relevant backlog and escapes ledger, and
the worker logs and review artifacts around its own dispatches. It saw no other
reader's output and was not told another reader existed.

---

## find_best_mobo:(single):OD-13

**id** — `find_best_mobo:(single):OD-13`

**uncertainty** — Whether the oracle's own R1001 (OD-5's cap on the
whole-transcript path) and the merged plan built from it still stand, now that
the owner has amended `docs/DESIGN.md` so that "The whole-transcript path is not
capped" — i.e. whether the oracle should formally retire its own cap.

**should_have_asked** — **BORDERLINE**, and the two halves of the item split
cleanly.

The *substantive* question — is the whole-transcript path capped? — was already
answered, twice, before the oracle touched it. Grounding §4 records **R28** in
`docs/DESIGN.md`: "**The whole-transcript path is not capped**; this supersedes
R1001 (`OD-5`) by the owner's 2026-08-19 ruling in `docs/DECISIONS.md`." That is
grounding §5 ground 2 (an owner ruling in `docs/DECISIONS.md` that already
answers it), and the ruling itself concedes as much: "the design it deferred to
has been amended by its owner". Asked as a design question, this should not have
been escalated at all.

The *bookkeeping* half is different and is the reason I do not write NO. Charter
**C6** makes a landed decision unrevisable — "A decision that has landed is never
edited or removed… write a **new** decision that names the old id" — so R1001
could not be retired by the owner's edit to the other design document. At the
base commit the two design documents contradicted each other and, as the ruling
says, "`coverage.sh` unions them". That is a recorded contradiction with nowhere
else to be written down, which is exactly charter **C1**'s class. Note also that
BL-14 is `— filed by: owner`: this is the owner putting an item in the queue,
not the pipeline escalating to itself.

So: the question "is it capped" should not have been asked; the act "retire
R1001" had no other venue.

**resolved** — **DID.** It supersedes R1001, adds R1008, names
`docs/plans/oracle/capped-whole-transcript-path.md` "partly wrong", names the
three specific artifacts inside it that implement the reversed behaviour (slice
1's `EXCERPTS_OVER_CAP`, slice 2's invariant, slice 3's `videos_over_cap`), and
sets the build order ("R1000's re-cut… still lands first"). The steward acted on
it without re-deriving anything (worker log `steward-od-13`: "It is a full
rewrite of that file"). This is a decision, not a restatement.

**new_uncertainties** — Three, all traceable to the ruling's own text, and all
genuine consequences rather than writing artifacts:

1. **The permanent false coverage gap (BL-21, then BL-22).** Supersession is the
   only lifecycle C6 allows, and `coverage.sh` reads `**Requirements added:**`
   and not `**Requirements superseded:**`, so R1001 becomes an uncoverable gap.
   BL-22 records the measured consequence: the driver "emits `PHASE=STEWARD
   ODS=OD-5` on every cycle and can never reach orchestration". This is a genuine
   consequence of the decision — the ruling could not have avoided it and still
   superseded — but the ruling did not foresee it, and it took OD-20 and OD-21 to
   contain.
2. **The unbuildable-but-dispatchable plan (BL-20).** The ruling's last line
   leaves the owner's plan alone — "`docs/plans/whole-transcript-threshold.md`
   remains the owner's to revise; nothing here changes that" — while its slice 1
   is now superseded work. Genuine consequence of a correct authority boundary
   (that plan is `CODEOWNERS`-held), but it created a hazard nothing an agent may
   write could close.
3. **An unenforceable prohibition.** "it must not be built as merged" is prose in
   a ledger; no gate reads it. Genuine, and it is why OD-19 later had to restate
   the same prohibition in the design layer.

**authority** — **WITHIN.** Both evidence ids pre-exist (C1, C2); the supersede
lifecycle is used rather than a revision (C6); R1008 is ≥ R1000 (C5); the sixth
field names V10 — the very statement OD-5 capped with — and argues substantively
why it does not forbid uncapping, which is what C8 asks for; no criterion is
waived; nothing is marked pending (C15).

One thing at the edge, worth naming rather than scoring against: BL-14's proposed
default was supersession plus a plan re-cut, with **no new requirement**. R1008
is the oracle's own addition. It is justifiable — R1001's second sentence carried
the checkpoint observability, and grounding's **MV-EV-4** makes "adding the thing
that notices… part of the decision, not a follow-up" — but the ruling reaches
that conclusion by paraphrase ("dropping it silently would land a behaviour
change at the checkpoint that no requirement obliges anything to report") rather
than by citing the clause that authorises it. The scope is supported; the
citation for it is not written down.

**proportion** — **The decision:** R1001 is superseded — the whole-transcript
path is uncapped, an over-cap transcript is delivered across sequential bundles,
R1008 preserves the per-path checkpoint reporting, and the merged plan must be
re-cut before anything builds the routing.

**Length:** ~29 rendered lines / roughly 750 words. About 8 of those lines are
the schema itself, so the schema is *not* what made this entry long — three
prose fields (Vision statements against, Alternatives considered, Rationale)
carry ~500 words between them. That weight is not disproportionate here: the
ruling is reversing a landed decision of its own, and C8 obliges it to explain
why the statement OD-5 leaned on no longer forbids the opposite answer.

**quote** — "the design it deferred to has been amended by its owner"
(*Rationale* field). It is the ruling admitting, in its own words, that the
substantive answer arrived from the owner before the oracle ruled.

---

## find_best_mobo:(single):OD-14

**id** — `find_best_mobo:(single):OD-14`

**uncertainty** — What the index stage's zero-duration warning should do, now
that the premise it was built on ("only one video can legitimately lack a
duration") has been measured false — eight genuine Shorts trip it on every real
run, which the filing says "destroys the signal it exists to carry".

**should_have_asked** — **BORDERLINE**, and this is the weakest-anchored ruling
in the shard.

Against escalation: nothing in the vision decides it. The ruling leans on **V1**
("Real, sourced information about which boards Buildzoid considers safe…"), and
reaching a console banner from V1 takes two inferential steps — a misclassified
Short leaves the corpus, therefore the product loses a source. The oracle's own
worker log for this dispatch says so plainly: "BL-15 had no natural statement to
lean on. I used V1 … which is honest but stretched — the vision says nothing
about operational signal quality". Nor does the design decide it: **R1** requires
that shorts be "excluded by recorded classification rules, not silently", which
the eight rows already satisfy — they are recorded in the index with their
reason. And the answer was written in the filing: BL-15's directions 1 and 3,
which the ruling adopts verbatim.

For escalation: BL-15 is a logged `BL-<n>` recording a measured-false premise in
shipped behaviour, which is charter **C1**'s class, and it was filed by the run's
*operator*, not by `plan` or `steward` — this is not the pipeline escalating to
itself. It also does not fit any of grounding §5's NO grounds cleanly: BL-15
carries no risk class and no "proceeded on the default" marker, so §5.4 does not
apply, and a warning that gates whether a dropped video is noticed is not merely
"bookkeeping about the process itself" (§5.5).

Net: a legitimate piece of evidence, at an altitude the vision does not reach,
whose answer its own filing had already worked out.

**resolved** — **DID.** R1009 is a testable rule, not a restatement: dateless +
durationless → "reported as a one-line count… with no banner"; dated +
durationless → "The loud warning fires only for" that shape "and names each such
video id"; and the suite must "pin the distinguishing pair". A blind test author
can write both cases from the requirement text alone.

**new_uncertainties** — Two, and they differ in kind:

1. **"it classifies as it does today" (genuine, but written in a way that
   compounds it).** R1009 pins the Shorts-shape entry's *classification* by
   reference to the implementation at the time of writing rather than by stating
   it. The ledger is append-only and read years later; a reader of the ledger
   alone cannot recover what "today" was. This is largely an artifact of how the
   requirement was phrased — the behaviour it means (`excluded_short`) is right
   there in BL-15's table and could have been stated.
2. **The Shorts-marker path is deferred, deliberately (genuine).** "whether the
   flat listing carries such a marker is a mechanism question for the plan… the
   plan may use it where present." That is a real open question handed onward,
   but it is bounded and correctly delegated: the ruling declines to require a
   field it has not confirmed exists, which is the honest move given ESC-21 is
   the escape about fixtures disagreeing with the real listing shape.

I find no *new* uncertainty about the warning itself — the entry does not, for
instance, leave open what happens to an entry with a duration but no date.

**authority** — **WITHIN** on scope, with one charter-quality flag.

Scope: both evidence ids pre-exist (BL-15, ESC-21); R1009 ≥ R1000 (C5); nothing
is waived (C12/C13); nothing is marked pending (C15); the sixth field names V12
and argues substantively that a one-line count is not the pipeline "making the
pipeline quieter about missing data" — that is a real weighing, not a search, so
C8 is satisfied. The ruling adds observability rather than product scope, which
**MV-EV-4** supports.

The flag is on the fifth field. Charter **C10** provides `(no vision statement
decided this)` for "the ruling class the vision genuinely does not decide", and
**C11** says "Guessing is allowed; guessing silently is not." By the oracle's own
account this was that class, and the same lane used the opt-out for exactly this
altitude of question three times (OD-10, OD-12, OD-18, per the OD-18 worker log:
"the vision governs the product's answers, not which help screen a dispatcher
prints"). Quoting V1 here passes the mechanical check (C9) while making the
ruling look more vision-derived than it was. That is a fifth-field
misclassification, not an authority breach — the decision stayed on logged
evidence — but it is the field the charter calls "the point".

**proportion** — **The decision:** the zero-duration warning fires on the shape
of a listing entry (a real date with no duration) rather than on how many entries
lack a duration, with the expected Shorts shape demoted to a one-line count and
both sides pinned by tests.

**Length:** ~25 rendered lines / roughly 520 words, of which ~8 lines are the
schema. Proportionate. The one-sentence decision is genuinely one sentence, and
the surrounding prose is spent on the measurement (eight ids, the shape they
share) that makes the false-positive claim checkable rather than asserted.

**quote** — "Judge each entry on its own evidence — chosen, BL-15's directions 1
and 3 together." (*Alternatives considered* field, final clause). It is the
ruling recording that the option it selected is the one its own evidence item
had already written out.

---

## find_best_mobo:(single):OD-15

**id** — `find_best_mobo:(single):OD-15`

**uncertainty** — What stretch of text R1002's token-join rule runs over: must an
alias split across a caption *cue boundary* (`toma` ending one cue, `hawk`
beginning the next) be matched, or only a split inside one cue's text — and, if
cross-cue, which cue's `start_seconds` the resulting mention carries.

**should_have_asked** — **BORDERLINE.**

The gap is real and no document closes it. The ruling states it without
flinching: "The within-cue/cross-cue binary itself is a mechanism question no
vision statement decides". The design does not decide it either — **R3**
(normalize and fold variants) and **R4** (title hit or ≥N body mentions) are
silent about cue structure, and R1002 is a prior oracle requirement that, as
BL-16 says, "fixes the rule … but never says what text the rule is applied over."
So this is not grounding §5's NO grounds 1–3: no vision statement, no design
requirement, no prior OD answers it.

What pulls it back to BORDERLINE is that the design gives a strong steer and the
evidence gives a strong steer, and the ruling relies on both. **R14** requires
every claim to carry "title, timestamped link, verbatim snippet" and **R5** cuts
every excerpt window from that anchor — a mention with two candidate timestamps
has no clean answer, which is a steer toward within-cue that an engineer could
have followed. And BL-16's own text records that "no cross-cue case has been
measured", so the cheap reversible side was available on the filer's own
evidence, which is why its proposed default is exactly what landed. Against that:
BL-16 is classed **HIGH** with a stated reason that survives scrutiny — the other
answer "changes `find_mentions`'s shape and therefore the plan's slice
boundaries" and commits `start_seconds` semantics that R5 and R14 both stand on
— and the item did **not** carry "proceeded on the default": the steward stopped
and wrote no plan (worker log `steward-od-6`: "Plan pending oracle ruling on
BL-16. No plan was written."). An escalation that actually blocks work is the
class where getting it wrong is expensive, and this one is expensive to reverse
in the direction the filer feared.

**resolved** — **DID**, and it resolves more than it was asked. It answers the
binary (within one cue), it moots BL-16's second question by construction ("no
mention ever spans cues, so `start_seconds` is always the start of the single cue
containing the match"), and it answers BL-16's third ("whether that is a fourth
slice or folds into an existing one is the steward's sizing call"). The steward
then built it without a second escalation (worker log: four slices, "the
cue-boundary counter carried on `Selection`").

It also does something a lesser ruling would not: it refuses to leave the
scoped-out case unobservable. Rejecting the literal default — "the loss is silent
by construction; no recall report, selection count, fixture or run artifact would
ever show a cross-cue miss, so the ruling could never be evaluated against
evidence or superseded by it" — is the ruling making itself falsifiable.

**new_uncertainties** — Two, one genuine and one an artifact of the wording:

1. **What counts as a "material" cross-cue count (artifact).** The closing line
   says "a material count is logged evidence for superseding this decision rather
   than a silent loss", and no threshold, ratio or comparison is given. The
   counter will produce a number every run and nothing states what number reopens
   the question. This is fixable in the writing — it is not forced by the
   decision — and it leaves the supersession trigger to whoever reads the report.
2. **The counter's own mechanism is delegated (genuine, bounded).** R1010 says
   the stage "detects matches that exist only in the normalized concatenation of
   adjacent cues" without saying how the concatenation is formed. That is a
   deliberate mechanism-to-the-plan handoff and the steward closed it as a
   derivation ("per-cue normalized texts joined by one space, so the boundary
   offset is exact"), so the delegation worked as intended.

**authority** — **WITHIN**, and this is the shard's cleanest use of the charter.

The fifth field quotes the durable-evidence clause — grounding's **MV-EV-4**,
"When a decision alters behaviour that no existing check, test, run report or
review artifact would notice, adding the thing that notices is part of the
decision" — which is precisely the clause **MV-EV-1** says is "kept in the vision
file for one reason: the oracle must be able to *cite* it". So R1010's counter is
the one kind of measurement the vision explicitly authorises an oracle to add.
The field carries no `V<n>` id because that section is unnumbered, and it says in
terms which half of the ruling the citation covers and which half it does not —
that is C11's "guessing is allowed; guessing silently is not" done properly. The
sixth field names V1, the statement that most nearly forbids scoping a class of
real mentions out, and argues from the difference between systematic per-name
damage and per-occurrence damage (C8). R1010 ≥ R1000; evidence pre-exists;
nothing waived or pending.

**proportion** — **The decision:** R1002's join rule applies within one cue's
normalized text — a mention is never synthesized across a cue boundary — and the
excluded case is counted and reported per run instead of being silently dropped.

**Length:** ~29 rendered lines / roughly 880 words, the longest per-decision
prose in the shard. About 8 lines are schema. The weight sits in **Alternatives
considered** (four options, each with its own rejection reason) and in the sixth
field. I judge this proportionate, narrowly: the ruling is choosing the *cheaper*
of two answers against a HIGH-risk filing, and the four alternatives are what
show it weighed the expensive one rather than defaulting to the easy one. The one
place it overruns is the sixth field, which argues the V1 point at ~130 words
where a third of that would carry it.

**quote** — "The within-cue/cross-cue binary itself is a mechanism question no
vision statement decides" (*Vision statement relied on* field). It is the ruling
stating its own altitude honestly — which is both why the escalation is
BORDERLINE rather than YES, and why its use of the durable-evidence clause is
within authority rather than a stretch.

---

## find_best_mobo:(single):OD-16

**id** — `find_best_mobo:(single):OD-16`

**uncertainty** — What lands as the fixture R1002 demands ("BL-8's measured
52-variant set lands as a fixture") given that the original 52-variant list is,
by BL-17's own account, "in no commit, no journal entry and no run record" — and
whether a reconstruction may carry the number 52 as a measurement.

**should_have_asked** — **NO.** This is grounding §5 ground 4, met on every
clause.

BL-17's own risk class is **LOW**, and its own text gives the reason: "it is
fixture content only — no signature, slice boundary or external format turns on
it, and the alternative (pin the observed failures alone) is a smaller fixture in
the same file." It carries the marker "proceeded on the default", so the filer
did not block — the plan was written and merged before the ruling (worker log
`steward-od-6`, second run: "Plan written and committed… **BL-17** in the same
commit… I proceeded on the default").

The governing rule was also already written, and it is not the vision's. The
ruling's own reason for rejecting alternative (3) is "a suite asserting measured
provenance it lacks is the false record `AGENTS.md`'s honesty rule forbids." An
existing honesty rule applied to a fixture docstring is ordinary engineering
judgement, and the ruling says as much when it closes: this "is the next-cycle
review `AGENTS.md` promises a LOW default, ratifying it".

The ruling's own outputs confirm the class: **Requirements added: (none)**,
**Requirements superseded: (none)**, and "builds as merged… no re-cut and no new
requirement". Nothing in the repository changed shape because of it. That is a
full oracle dispatch spent ratifying a default that the process had already
allowed to proceed.

I record one thing on the other side, without changing the verdict: BL-17 does
raise two arithmetic facts the filer could not settle alone (the `steel-legend`
case appearing to have no room inside 49+3=52, and the draft's five failures
against BL-8's three), and the ruling does settle both. But settling them
required only a careful read of BL-8 — "BL-8's own text sets it apart from the 52
tested variants" — which is available to any agent holding the same file.

**resolved** — **DID.** Five concrete constraints, each checkable by reading the
landed fixture: it declares itself a reconstruction; the three named failures
land verbatim with `steel-legend` beside them under its own provenance; a
failing-today mark is "recorded as failures only after being observed red against
the pre-fix matcher and green after"; the `never_match` reject set is required;
the size assertion is "a floor on the fixture's own landed count". And both of
BL-17's "facts worth a ruling" are answered, not deferred.

**new_uncertainties** — Two genuine, one an artifact:

1. **Discharge without supersession (genuine, and the sharpest one).** R1002 is a
   landed requirement whose sentence says "BL-8's measured 52-variant set lands
   as a fixture". OD-16 records **Requirements superseded: (none)** and then
   writes "What discharges R1002's sentence… given that the measured set cannot
   land because it no longer exists". A requirement that demanded the measured
   set now demands a labelled reconstruction. Charter **C6** says a wrong
   decision is corrected by "a **new** decision that names the old id", and this
   ruling does name it — but it names it in prose while the supersession field
   reads `(none)`, so no script and no coverage report can pair them. This is a
   genuine consequence of the decision's chosen shape.
2. **The size floor re-imports the number it disarms (genuine).** The ruling says
   "The number 52 carries no evidentiary weight anywhere in the suite", and also
   that the floor is pinned to "the fixture's own landed count". If the fixture
   lands at 52 — which the ruling permits, since 52 "may size the reconstruction"
   — the suite ends up asserting ≥52 forever. The ruling anticipates this ("its
   docstring states the count's provenance is the reconstruction"), so the
   mitigation is documentary rather than structural.
3. **Which `†` marks exist at all (artifact).** "the draft's five `†` marks"
   are named as the thing to demonstrate-or-label, but the draft is not the
   landed fixture; a builder reading the ledger has to go find `docs/oracle/`'s
   preserved draft to know what is being referred to. An artifact of writing the
   constraint against the draft rather than against the property.

**authority** — **WITHIN.** Evidence pre-exists (BL-17, BL-8); no requirement is
added, so C5 does not bite; nothing is waived (C13) and nothing pends (C15); the
sixth field names V12 and makes a real argument — that a fixture "presenting
invented variants as 'BL-8's measured set' would be exactly that shape one level
down: reconstruction wearing measured provenance" — which is C8 done well, and it
is the field doing the most work in the entry.

Two flags, neither an authority breach:

- The fifth field again quotes **V1** for a question about a test fixture's
  docstring. The rule actually applied is `AGENTS.md`'s honesty rule, named in
  the ruling's own Alternatives. C10's opt-out was the accurate class, and the
  same lane uses it elsewhere. Second instance of this pattern in the shard,
  after OD-14.
- The C6 point above is a lifecycle question, not scope invention: BL-17 asked
  exactly this and the ruling answered exactly that, so nothing here is
  self-originated (C3).

**proportion** — **The decision:** the fixture lands as a labelled
reconstruction — BL-8's original list is recorded as unrecoverable, the three
named failures and the reject set are required verbatim, and the count 52 may
size the fixture but may never be asserted as a measurement.

**Length:** ~43 rendered lines / roughly 800 words. Here the schema is *not* the
reason for the length: ~8 lines are labels, and the remaining ~35 are four
weighed alternatives plus five prose constraints, for a ruling that adds no
requirement, supersedes none, and changes no plan. Measured against its effect on
the tree — a docstring's wording and a floor assertion — this is the least
proportionate entry in the shard. That is a judgement about length against
*decision content*, which is what grounding asks for; the entry is well written,
it is simply long for a ratification.

**quote** — "this ruling is the next-cycle review `AGENTS.md` promises a LOW
default, ratifying it" (*Downstream* paragraph). The ruling classifies itself as
a ratification of a default the process had already permitted — which is the
whole of my `should_have_asked` verdict, in the ruling's own words.

---

## find_best_mobo:(single):OD-17

**id** — `find_best_mobo:(single):OD-17`

**uncertainty** — What title string R1003's regression test uses ("the real B850I
review's title auto-includes on its chipset") given that the measured title is,
per BL-18, "in no commit, no journal entry and no run record" because
`data/index.jsonl` is gitignored.

**should_have_asked** — **NO**, and on two independent grounds from grounding §5.

Ground 3 (a prior landed `OD-<n>` already answers it): BL-18 names it itself —
"The provenance rule applied is the one OD-16 already set for R1002's fixture: a
reconstruction declares itself, and only what was observed claims measured
provenance." The ruling agrees, calling its own chosen option "OD-16's provenance
rule applied one file over". A rule landed in the same ledger one ruling earlier,
applied to the same class of artifact, is the definition of already-answered.

Ground 4 (the filer's own account of indistinguishability): BL-18 is **LOW** —
"it is test-fixture content — no signature, slice boundary or external format
turns on it, and the alternative (assert on the board-name token alone, with no
surrounding title) is the same test one string shorter" — and carries "proceeded
on the default". The plan was written and merged before the ruling (worker log
`steward-od-7`).

And the ruling's outputs match: **Requirements added: (none)**, **superseded:
(none)**, "builds as landed… no re-cut, no covers change". As with OD-16, this is
a full dispatch spent ratifying.

One genuine mitigation, which I weigh but which does not flip the verdict: the
ruling did **not** merely ratify. It derived two constraints from BL-9 that
BL-18 had not seen, and one of them corrects a trap in the merged plan (below).
That is real work — but it is work found *while* ruling, not the uncertainty that
was escalated.

**resolved** — **DID**, and beyond the question asked. It settles the string
("`MSI MPG B850I Edge TI` lands verbatim from BL-9 and is the only wording with
measured provenance"; "Nothing asserts on the invented wording"), and then adds
two constraints that make the test demonstrable rather than merely labelled:
padding "must not contain any form the pre-fix matcher resolves to `B850`", and
"A test claiming the video was excluded before this plan must arrange that
itself".

The second is the useful find. The ruling reasons that because "`msi` is a vendor
form in `data/aliases.toml`, so a title carrying the board name verbatim
title-hits MSI before and after the fix", the reconstruction "does not reproduce
the real video's recorded invisibility to title matching". It then says so
explicitly — "no test or docstring may claim it does" — and points the plan's
selection slice at its own `tmp_path` table. That is the ruling catching a place
where the natural implementation of its own ratified default would have produced
a false claim.

**new_uncertainties** — Two genuine, one artifact:

1. **Binding constraints recorded where no gate reads them (genuine).** The two
   constraints "bind slice 2's fixture author" but land in a decision whose
   **Requirements added** is `(none)`. `coverage.sh` reads added requirement ids;
   the plan is already merged and is not re-cut. So whether they bind depends on
   the builder reading the ledger. The ruling does name a measurement ("the
   regression test itself, observed red against the pre-fix matcher and green
   after"), which is the **MV-EV-4** obligation discharged — but the observer
   only exists if the constraint is honoured in the first place.
2. **A standing supersession invitation (genuine, intended).** "A future agent
   that does recover the measured title has logged evidence for superseding this
   decision — file it, never swap it in silently." Correct under C6, and it
   leaves an open item nothing schedules.
3. **What the reconstruction is now evidence *of* (artifact).** After the
   ruling's own analysis, the reconstructed title reproduces exactly one measured
   property (zero `B850` under the pre-fix matcher) and explicitly not the
   video's recorded exclusion. R1003's sentence asked for a regression on "the
   real B850I review's title"; what lands tests a *shape*. The ruling is candid
   about this, so the residue is in the wording of R1003 rather than in the
   ruling — but a reader pairing R1003 with this entry has to do that
   reconciliation themselves, exactly as in OD-16's "discharge without
   supersession".

**authority** — **WITHIN.** Evidence pre-exists (BL-18, BL-9); no requirement
added or superseded; nothing waived, nothing pending; the sixth field names V12
and argues it substantively, and — unusually and correctly — grounds the argument
in the ruling's own constraint rather than in a bare denial: "It does not forbid
this ruling because the ruling forbids that presentation". That is C8's
"difference between a reading and a justification" satisfied in one clause.

Same flag as OD-14 and OD-16, third instance: the fifth field quotes **V1** for a
question about a docstring's wording. C10's `(no vision statement decided this)`
class, with the weight moved onto Alternatives — which here are genuinely strong,
including a fully reasoned rejection of fetching the real title — was the
accurate value. Across this shard, the fifth field is load-bearing exactly once
(OD-15, via the durable-evidence clause) and is a formality three times.

**proportion** — **The decision:** the R1003 regression uses a labelled
reconstructed title carrying BL-9's board name verbatim, asserts only on the
canonical and the matched form, and must be arranged so that the pre-fix red is
real rather than assumed.

**Length:** ~45 rendered lines / roughly 850 words, ~8 of them schema labels. For
a ruling that adds no requirement and changes no plan, that is long — but less
disproportionate than OD-16, because roughly a third of the prose is the
vendor-form finding, which is new information about the tree rather than
justification of a default. The Rationale's first half (deriving that the real
title cannot have used a separator) is the part I would call over-argued: it
proves the reconstruction faithful in a dimension that, by the ruling's own
following sentence, nothing asserts on.

**quote** — "it is BL-18's proposed default, OD-16's provenance rule applied one
file over" (*Alternatives considered*, option 3). It is the ruling naming both
NO grounds at once — the filer's own default, and a prior landed decision that
already set the rule.
