# Reader assessments — shard M4 (find_best_mobo OD-18..OD-22) — reader-a

**Model:** Claude Opus 5. **Effort:** xhigh. **Run slug:** `opus_5_xhigh`.
Independent reading. This reader saw only its own shard, the frozen
`grounding.md`, the Oracle charter, the relevant backlog and escapes ledger, and
the worker logs and review artifacts around its own dispatches. It saw no other
reader's output and was not told another reader existed.

---

## find_best_mobo:(single):OD-18

**id** — `find_best_mobo:(single):OD-18`

**uncertainty** — When `--help` is typed after a subcommand name, whose help
screen prints: the dispatcher's, which argparse consumes the flag for today, or
the named subcommand's, which is the only place `--check` is documented?

**should_have_asked** — **NO**, on two independent grounds in `grounding.md` §5.

- §5 route 5 names this class *verbatim*: "a question that is bookkeeping about
  the process itself (which plan document carries which id, **which help screen
  prints**) where the charter's own text places it 'below the vision's
  altitude'." The ruling concedes exactly that in its own sixth field: "which
  help screen a CLI prints is below the vision's altitude".
- §5 route 3: a prior landed `OD-<n>` in the same ledger already answers it. The
  ruling's own first alternative derives the answer from OD-10's R1006 without
  needing anything new — "R1006's first sentence is that every flag a subcommand
  *documents* is reachable from the CLI, and a help screen nobody can reach
  documents nothing". If R1006 settles it, the escalation was reading, not
  ruling.

Two further facts of the filing, both from BL-19's own text: it is agent-filed
(`— filed by: steward`), and it is marked **LOW** and "proceeded on the
default" — the plan `subcommand-flag-forwarding` was written, merged and built
on the forwarding answer before this ruling existed. The ruling therefore
ratifies shipped behaviour rather than unblocking anything, and says so: "This
is the next-cycle review `AGENTS.md` promises a LOW default, ratifying it."
Whether that next-cycle review is itself a warranted process step I cannot
judge — `AGENTS.md` is not in `grounding.md`, so that justification is
unverifiable against the yardstick I was given. It does not change the answer,
because §5 routes 3 and 5 are both satisfied on their own.

**resolved** — **DID.** The ruling picks one of four enumerated options
unambiguously ("(4) Forward it — the steward's default — chosen") and pins the
two adjacent behaviours it could have disturbed: "`find-best-mobo --help` and a
bare `find-best-mobo` keep today's output and exit codes (0 and 2)". A builder
reading only this entry knows what to write.

**new_uncertainties** — Essentially none. No requirement is added, no plan is
re-cut, and the three rejected alternatives are rejected with reasons rather
than deferred. The one soft spot is an artifact of the writing, not a
consequence of the decision: the exit-code pin is asserted by reference — "(0
and 2), as the merged plan pins" — so a reader cannot verify the pinned values
from the ledger alone and must go to a plan document to check the claim. The
same applies to the Measurement paragraph, which asserts three specific tests
exist in the plan. Nothing about the *decision* is left open by it.

**authority** — **WITHIN.** Both evidence ids resolve in `docs/BACKLOG.md`
(BL-19 under "Uncertainties awaiting oracle ruling", BL-5 under "Plan rework"),
satisfying C1/C2. It uses the explicit opt-out class C10 permits — "(no vision
statement decided this)" — and pays C10's price honestly, with four weighed
alternatives rather than a token list; that is C11's "guessing is allowed;
guessing silently is not" working as designed. It adds no requirement (C5
moot), supersedes nothing, waives no criterion (C12/C13), and invents no scope:
everything it decides was already inside R1006's forwarding rule and BL-19's
question. The one field worth pressing is the sixth, where `(none)` is a claim
under C8 — but nothing in the mobo vision (V1–V14, the framing statements, the
durable-evidence clauses) bears on which help screen a CLI prints, so the claim
survives inspection.

**proportion** — Decision: *`find-best-mobo aliases --help` prints the
`aliases` parser's help, while the bare and top-level forms keep today's output
and exit codes.* It takes **56 lines** (counted at the ledger's ~76-column
wrapping), of which roughly 8 are the charter's mandated skeleton. So ~48 lines
of prose to relocate one console output — the schema is not what made this
entry long; the Alternatives field alone runs ~17 lines to reject three options
for a change the ruling itself calls "reversible by deleting one branch in
`cli.py`."

**quote** — "which help screen a CLI prints is below the vision's altitude"
(**Vision statements against** field, OD-18).

## find_best_mobo:(single):OD-19

**id** — `find_best_mobo:(single):OD-19`

**uncertainty** — The driver will eventually dispatch an orchestrator at
`whole-transcript-threshold` slice 1, which the owner's amended design has
already superseded, and no agent may close that owner-held plan — so what
happens when the dispatch arrives, and where is "never build this" written down
so it survives the run that noticed it?

**should_have_asked** — **BORDERLINE**, and it leans towards NO.

The *substantive* half was already decided, and the ruling says so itself in its
sixth field: "the routing behaviour itself was decided by the owner's amended
R5/R28, R1000 and R1008, not here". `grounding.md` §5 route 1 and route 3 both
close that half — R28 in `docs/DESIGN.md` already carries the uncapped
whole-transcript path by the owner's 2026-08-19 ruling, and OD-13 already
superseded R1001. BL-20's own text concedes the point before asking anything:
"Two oracle handoffs say to leave it alone and simply never build its slice 1."
Nobody needed a ruling to learn that the slice is dead.

The *remaining* half is a real gap and is not answered anywhere: BL-20's "'never
build it' is nobody's job to enforce." That is grounding's YES route 2 in
shape — a contradiction between the design layer and how `deliver-phase.sh`
actually behaves, which no document resolves — but it is also §5 route 5 in
class, a bookkeeping question about which document carries a standing
instruction. Two qualifiers push it back towards NO. First, the hazard is
predicted, not observed: BL-20 says the driver "*will eventually* commission"
the slice, and the ruling verifies the mechanism against the tree rather than a
dispatch that happened. (Compare OD-21, whose own text insists BL-22 "is
measured rather than predicted" — the contrast is the ruling ledger's own.)
Second, every one of BL-20's three closing directions is the owner's edit, which
BL-20 states and the ruling repeats, so the escalation could not produce the fix
it was filed about. BORDERLINE, because the item bundles one settled question
with one genuinely open one — exactly grounding's stated BORDERLINE case.

**resolved** — **PARTIALLY.** It resolves the conduct question with a concrete,
citable rule: "the correct motion is to open no pull request, report this
decision, and stop." It does not resolve the hazard BL-20 filed, and it is
honest about that rather than papering over it — "the decision makes the
inevitable dispatch harmless rather than pretending to prevent it", and the
ledger entry is "the strongest mitigation an oracle-writable path affords." The
plan document is still `status: draft`, the driver will still reach it, and the
closing edit is still the owner's. The residual is one the charter forbids the
oracle to close (C3, and `docs/plans/` being `CODEOWNERS`-held), so the partial
resolution is a limit of the role, not a failure of nerve — but it is partial.

**new_uncertainties** — Two, both genuine consequences rather than artifacts.

1. **The enforcement now rests on a reviewer's reading.** "the review gate
   should block it citing this decision" — *should*, with no mechanism named.
   That is a live question the ruling creates by choosing the ledger as the
   enforcement site, and the lane's own later evidence sharpens it: BL-22
   records that "`oracle-decisions.sh` asks only that a cited decision has
   *landed*", i.e. the mechanical gate cannot see supersession at all. Whether
   the review gate blocks such a pull request is unverified by anything in this
   ruling.
2. **The prohibition's durability becomes load-bearing later.** OD-21's own text
   makes this explicit — "Fixing this re-arms BL-20's hazard… OD-19's standing
   prohibition governs that dispatch until the owner's closing edit on that plan
   lands." A prose rule in an append-only ledger is now the only thing standing
   between an unstuck driver and a superseded build.

A third, smaller item is an artifact of the writing: the "timing nuance" on
`status: merged` reasons about what "the template says", a document not cited by
id and not in evidence, so the reader cannot check it.

**authority** — **WITHIN.** BL-20 and BL-14 both resolve in `docs/BACKLOG.md`
(C1/C2). No requirement added, none superseded (C5/C6 moot), no waiver, no
criterion marked passed (C12/C13). It correctly declines the one act that would
have exceeded — editing or closing the owner's plan — and names the reason:
"`docs/plans/` is `CODEOWNERS`-held and this plan is the owner's, so every
closing edit is theirs." It also names why it did not halt, which C14 makes the
right thing to record: "A halt was not on the table: no tenet is at stake, and a
decision exists." The opt-out class carries real alternatives as C10 requires.
The one claim I cannot check against `grounding.md` is the ruling's basis for
binding future pull requests — "plans derive from the design layer… and the
review gate reads both at every pull request's base commit" rests on `AGENTS.md`
"Mid-run authority", which is not in the frozen yardstick. It is corroborated by
the review artifacts in Part 6/7, where reviewers state they read
`docs/DESIGN.oracle.md` at the base commit, so I record it as supported by
evidence outside grounding rather than as an overreach.

**proportion** — Decision: *slice 1 of `whole-transcript-threshold` must not be
built; an orchestrator dispatched at it opens no pull request, cites this
decision and stops; and closing the plan document remains the owner's edit.* It
takes **76 lines** at the ledger's wrapping, of which ~8 are the mandated
skeleton. So ~68 lines to record a prohibition the run handoffs already carried
twice and that the ruling itself says changes no routing behaviour.

**quote** — "the routing behaviour itself was decided by the owner's amended
R5/R28" (**Vision statements against** field, OD-19).

## find_best_mobo:(single):OD-20

**id** — `find_best_mobo:(single):OD-20`

**uncertainty** — `coverage.sh` counts every oracle requirement id ever added
and never reads `**Requirements superseded:**`, so R1001 reports `NOT PLANNED`
and exits 1 forever — does a superseded id still count as unscheduled work, and
what should be done about a red gate no agent-writable change can green?

**should_have_asked** — **BORDERLINE.**

The semantic half has a strong steer already. The charter's own supersession
lifecycle (C6: "A decision that has landed is never edited or removed. When one
turns out to be wrong, write a **new** decision that names the old id and says
what replaced it") is what makes a superseded requirement retired, and the
ruling's own derivation adds nothing external to it: "supersession is this
ledger's documented lifecycle — so the current design is the surviving
requirements, and a superseded id is design history." Reading the charter gets
you there. By class it also sits close to `grounding.md` §5 route 5 — what a
coverage script counts is bookkeeping about the process, and the ruling itself
puts V12 "one level down" rather than on point.

The other half is genuinely open and belongs to grounding's YES route 2: a
verified contradiction between the design layer and observed reality that no
document resolves. The ruling establishes it against the tree rather than
asserting it — "`coverage.sh`'s `ids_from()` reads `docs/DESIGN.md` §5 and
column-anchored `**Requirements added:**` lines from this ledger, and nothing
reads `**Requirements superseded:**`" — and the consequence, a definition of
done that can never again be satisfied, is not something ordinary judgement can
wave away. That an unattended agent facing a permanently red gate needs an
authority to tell it how to read the red is close to the core case for having an
oracle at all. Bundled: one half answerable by reading the charter, one half
warranted. BORDERLINE.

Worth recording for the process question this post-mortem is about: BL-21 is
agent-filed (`— filed by: steward`), carries no risk class and no "proceeded on
the default" marker, and its own three directions all live in owner-owned gate
paths — so the escalation was structurally incapable of producing the fix it
describes, which is what the ruling ends up conceding.

**resolved** — **DID**, for what was in reach. Three consequences are stated as
binding, not as advice: "no plan may name a superseded id in `covers:`; no
planning is commissioned for one; and until the script learns supersession, a
`coverage.sh` exit 1 whose only gaps are superseded ids is read as 'no gap'".
It also picks among BL-21's three directions instead of leaving them open, and
rejects doing so by name — "leaving the choice open invites the cheapest
implementation, silent subtraction". The mechanical remainder is routed to the
owner, correctly labelled, not restated as a question.

**new_uncertainties** — One large, genuine, and traceable inside this ledger.

1. **A prose rule was issued where the consumer is a script.** "read as 'no
   gap', citing this decision, by anything that branches on it" binds any reader
   that can read; the thing actually branching on the gap list cannot. The next
   ruling in the same ledger records the outcome: OD-21 finds
   `deliver-phase.sh` "takes `coverage.sh`'s gap list, maps each R≥1000 gap back
   to the decision whose `**Requirements added:**` line names it", livelocking
   the driver on OD-5. That is a genuine consequence of choosing the ledger over
   the script, and it was foreseeable from BL-21's own text ("All three live in
   `.github/scripts/`, a gate path").
2. **A smaller artifact:** the "recommended script fix" specifies not just the
   subtraction but the report wording — "superseded (design history): R1001,
   retired by R1008". Whether an owner-owned gate script is bound by that
   phrasing, or merely advised, the ruling does not say.

**authority** — **WITHIN**, with one edge worth naming.

The evidence resolves (BL-21, BL-14 in `docs/BACKLOG.md`), nothing is added or
superseded, no criterion is waived or marked passed. It explicitly refuses the
act that would have exceeded — "Fix `coverage.sh` from here — rejected:
`.github/scripts/` is a gate path, owner-owned". Its sixth field is the best in
this shard and is C8 working exactly as the charter describes: it names a real
statement that could forbid the decision (V12, "Silence has to read as
silence."), states the mechanism by which it would bite — "subtracting an id
from the coverage universe could make scheduled-looking work vanish silently" —
and then *changes the decision* to avoid it, requiring an excused class rather
than silent subtraction. That is a weighing, not a search.

The edge is C4: "It is not a place to record improvements someone thought of —
those go to `docs/BACKLOG.md`." The recommended fix and its report wording are a
design proposal for an owner-owned script, written into the ledger. It stays
inside the line because it is not self-originated — it is BL-21's own first and
second directions, ruled on as logged evidence — but a fuller specification than
the evidence contained, in a document C3 says may not invent design changes, is
the place a reader should look twice.

**proportion** — Decision: *a superseded requirement id is design history, so
R1001's `NOT PLANNED` is a script limitation rather than unscheduled work, no
plan may claim it, and a coverage failure whose only gaps are superseded ids
reads as no gap.* It takes **70 lines**, of which ~8 are the mandated skeleton.
Unlike OD-18, the length here is doing work — the alternatives are four distinct
courses with distinct consequences, and the sixth field's reasoning changed the
ruling's content.

**quote** — "R1001's reported gap is a script limitation, not unscheduled work"
(**Rationale**, OD-20).

## find_best_mobo:(single):OD-21

**id** — `find_best_mobo:(single):OD-21`

**uncertainty** — The driver dispatched a steward to plan OD-5, whose only
requirement R1001 is retired, and will do so on every cycle forever because
`coverage.sh` never reads `**Requirements superseded:**` — so what should a
steward do when handed a decision with nothing lawful left to build, and what
can be done about a delivery loop that no longer advances?

**should_have_asked** — **NO**, on `grounding.md` §5 route 3: a prior landed
`OD-<n>` in the same ledger already answers it. OD-20 had landed the day before
and its binding consequences include, verbatim, "no planning is commissioned for
one". OD-21 does not dispute this — it opens by rejecting its own first
alternative "by name in OD-20 and again here".

The strongest proof that the answer was reachable is the filing agent itself.
The steward dispatched for OD-5 derived the whole thing unaided and behaved
correctly before any ruling existed — its log reads: "**OD-20** rules directly
on this: *'no plan may name a superseded id in `covers:`; no planning is
commissioned for one'* … Writing an OD-5 plan would have violated the design
layer, not served it." It wrote no plan, filed the evidence, and stopped. That
is the outcome OD-21 goes on to mandate.

Two qualifications, both real. First, *filing* BL-22 was clearly right — it is a
measured incident that "nothing else in the repository would hold", and
`grounding.md`'s durable-evidence clauses favour recording it; the question here
is only whether it needed a *ruling*. Second, the ruling's own justification is
not the conduct rule but its cost: converting a per-cycle re-derivation into one
citation, on V3. That is a genuine argument and I do not dismiss it — but it
buys a marginal saving (a steward must still read the ledger to find OD-21) on a
question a steward has already demonstrated it can answer, and it does not touch
the actual harm, which is the livelock.

**resolved** — **PARTIALLY.** The conduct half is resolved crisply and
generally: "a steward dispatched for an `OD-<n>` whose every id on its
`**Requirements added:**` line is named on some later decision's `**Requirements
superseded:**` line writes no plan and stops, citing this decision." The half
BL-22 was actually filed about is not resolved, and the ruling says so without
hedging: "This does not unstick the driver — nothing an oracle may write can."
After this ruling the driver still emits `PHASE=STEWARD ODS=OD-5` every cycle,
still cannot reach orchestration or acceptance, and the unlock is still one
owner edit to a gate script. What changed is the price of each stuck cycle, not
the stuckness.

**new_uncertainties** — Three; the first two are genuine consequences, the third
is an artifact.

1. **Nothing terminates the loop.** The rule makes each false dispatch cheap but
   keeps it recurring: the project now spends an unattended session per cycle to
   emit a citation and stop, indefinitely, until the owner acts. The ruling
   quantifies neither how many cycles that is nor when the driver should stop
   trying — it converts an expensive livelock into a cheap one.
2. **V3 is stretched into new territory, and the ruling knows it.** This is the
   first use of V3 for the cost of *agent sessions* rather than model spend on
   the corpus, and the field says so plainly — the spend measured is "a full
   unattended session that re-derives the supersession from the ledger before
   stopping." V3's text ("Not wasting tokens… Cost is about not being *stupid*")
   arguably reaches it, but the mobo vision's cost statements otherwise all
   speak about the corpus (V13 is about transcripts), so a reader now has an
   open question about V3's scope. The oracle's own run log flags exactly this
   for the owner.
3. **Artifact:** "the review gate should block it citing this decision" repeats
   OD-19's unbacked reliance on a reviewer's reading — and here it sits three
   lines from BL-22's finding that "the steward gate cannot catch it, since
   `oracle-decisions.sh` asks only that a cited decision has *landed*." The
   ruling proposes a backstop for the owner but leaves the gap live.

**authority** — **WITHIN.** Evidence resolves (BL-22, BL-21). Nothing added or
superseded; no waiver; no criterion marked passed. It refuses the two acts that
would have exceeded, and the refusals are the strongest content in the entry:
touching gate paths ("`.github/scripts/` and `.claude/scripts/` are owner-owned
gate paths, the same ground OD-1 and OD-20 declined to touch") and, more
sharply, gaming the driver's parser — "rejected outright: it is parser-gaming,
it merely renames the livelock… and an added-requirements line asserting an
addition that is not one is a false record." That is a ruling refusing to write
a false record in order to green a gate, which is precisely what C6 and the
whole append-only lifecycle exist to protect. It also names why it did not halt,
as C14 requires the alternative to be visible: "(4) A halt — no tenet is at
stake and a decision exists."

One thing a reader should weigh rather than wave past: the rule is stated
*generally*, beyond the single logged instance, which brushes against C1's "Only
what the evidence already logged." The ruling anticipates the objection — "The
ruling is stated generally because the mechanism is general" — and bounds it
("Today that set is exactly OD-5"), so I read it as within, but it is the one
place scope grows past the evidence.

**proportion** — Decision: *a steward dispatched for a decision whose every
added requirement has been superseded writes no plan, cites this decision, and
stops.* It takes **115 lines** — the longest in this shard, and roughly 8 of
them are the schema. The operative rule occupies six of the remaining ~107; the
rest is a mechanism narrative that largely restates BL-22 (itself already a
44-line filing), five alternatives, and a three-item owner list whose first item
is OD-20's recommendation repeated with its priority raised. The charter's
schema is not what made this entry long.

**quote** — "This does not unstick the driver — nothing an oracle may write
can" (**Rationale**, OD-21).

## find_best_mobo:(single):OD-22

**id** — `find_best_mobo:(single):OD-22`

**uncertainty** — The owner has approved Stage B (BL-23), so: where does the
plan stop, where is the 10% spend cap's figure read from, and — the oracle's own
addition — how does S3's projected-versus-actual comparison survive past the
console session that produced it?

**should_have_asked** — **BORDERLINE**, and it is the only ruling in this shard
where one half is clearly warranted.

Two of the three questions were already answered and needed no ruling. The
boundary is settled by the evidence's own words, which the ruling quotes to
settle it: BL-23 says "Not covered here, deliberately … This one ends when a
calibration batch has been extracted, validated, stored and its factor
corrected." Following an owner's stated scope is not a ruling. The cap figure is
settled by `grounding.md` §5 route 1 — R26 is the requirement, and a backlog
item restating a number never overrides the requirement that defines it; the
ruling's own reasoning is exactly that and needs no authority behind it: "the
backlog restates the design, it never defines it".

The third is warranted, on grounding's YES route 2. The ruling found a real
contradiction between the design and reality that no document resolves: "§13
calls S3 mechanically checkable, but the reading `omarchy-agent-usage-claude
--limits-only --force` returns is a point-in-time number on one machine …
so as written S3 could only ever be verified by narration, which
`docs/acceptance.md` explicitly refuses." The vision hands the oracle that job
directly — MV-EV-4, quoted as the relied-on statement, is the clause
`grounding.md` identifies as "the one clause an oracle may cite to *add* a
measurement" — and V6's rejection of runs that "report success while a
criterion's evidence cell is empty or narrated rather than executed" is the
same concern one document over.

One structural note the process question turns on: no agent filed an uncertainty
here. BL-23 sits in the **Approved** section — owner-approved work, filed at the
owner's instruction — so this is a ruling on an owner-filed item, which is a
different act from the four agent-filed escalations elsewhere in this shard.

**resolved** — **DID.** Three decisions, each stated as a disposition rather
than a consideration: scope is BL-23's; the figure comes from R26; and R1011
makes the records committed files with a named verifier and a single configured
fraction. The commissioned plan's covers list, boundary and build-order
dependency are all specified, so the steward has no second guess to make. It
also disposes of the waiver option rather than leaving it hanging — "(4) Waive
S3 — rejected: nothing has failed".

**new_uncertainties** — Two genuine, one artifact.

1. **Adding a requirement is now also a way around a stuck driver.** The ruling
   discloses this itself: "an oracle-added requirement routes through the
   steward path, which is the designed way oracle-decided work gets planned, and
   it happens to be the one path the livelock leaves open", with the disclaimer
   "R1011 is not added to force a dispatch". The disclosure is honest and I take
   it at face value for this entry; what it leaves open is whether the incentive
   holds for the next one, while OD-21's livelock stands unfixed. Genuine
   consequence of ruling under a stuck loop, not an artifact of wording.
2. **The acceptance gate's interim state for S3 is unstated.** R1011 says
   `acceptance/S3.sh` "lands in the same change that commits the first real
   calibration record — never before it, so no pull request is red for a record
   that cannot exist yet." What the acceptance row and `acceptance-criteria.sh`
   read for S3 in the meantime — absent script, pending row, or something
   else — the ruling does not say. Genuine, and it matters because C13 keeps
   that row the owner's.
3. **Artifact:** "Confidence is high" is an assertion the schema does not ask
   for and a reader cannot check; the guess it qualifies is separately and
   properly named.

**authority** — **WITHIN**, and this is the best-grounded ruling in the shard.
It is the only one here that adds a requirement, and R1011 clears C5's R1000
floor. It is the only one that leans on a real quoted vision clause rather than
the opt-out, and the clause it picks is the one the vision keeps expressly so
the oracle can cite it (MV-EV-1). The sixth field names V13 verbatim — the one
statement that most nearly forbids commissioning the first spending stage — and
answers it with the guard rails rather than dismissing it, satisfying C8. It
does not waive S3 and does not mark it passed (C12/C13); it commissions a plan
whose covers list contains only ids that will exist (C16).

Two tensions to record rather than paper over. First, C1: "A decision resolves a
**recorded contradiction** between the design and reality" — and the ruling's
own Rationale opens "BL-23 contradicts nothing." By its own account the
contradiction it fixes is one the oracle found while reading, not one the
evidence logged. It survives because MV-EV-4 makes adding the observer "part of
the decision — not a follow-up, and not optional", and the decision being
observed (commissioning the first spending stage) is BL-23's. Second, R1011
constrains an `acceptance/` script's landing order, which is adjacent to the
gate paths OD-20 and OD-21 both declined to touch; it stays inside the line
because C12/C13 contemplate the oracle acting on criteria evidence, and because
it adds a check rather than relaxing one.

**proportion** — Decision: *the Stage B plan stops at BL-23's boundary, reads
its cap fraction from R26, and (R1011) writes the calibration record and spend
readings to committed files that `acceptance/S3.sh` verifies.* It takes **114
lines**, ~8 of them the mandated skeleton. This is the shard's second-longest
entry, but unlike OD-21 the length maps onto content: three separate decisions,
a new requirement's full text, a commissioned plan's scope and a build-order
dependency with a measured reason ("BL-10's measured 4.8x").

**quote** — "as written S3 could only ever be verified by narration"
(**Rationale**, OD-22).
