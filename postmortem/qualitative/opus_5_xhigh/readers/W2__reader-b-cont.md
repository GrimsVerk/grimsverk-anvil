# Reader assessments — shard W2 (grimsverk-anvil run/web OD-7..OD-10) — CONTINUATION — reader-b (continued after restart; OD-6 is in W2__reader-b.md)

**Model:** Claude Opus 5. **Effort:** xhigh. **Run slug:** `opus_5_xhigh`.
Independent reading. This reader saw only its own shard, the frozen
`grounding.md`, the Oracle charter, the relevant backlog and escapes ledger, and
the worker logs and review artifacts around its own dispatches. It saw no other
reader's output and was not told another reader existed.

---

## grimsverk-anvil:run/web:OD-7

**id** — `grimsverk-anvil:run/web:OD-7`

**uncertainty** — Whether the MVP `convert` plan's `covers:` frontmatter may list
R7 (the installed `anvil` console command) and R8 (stdlib-only runtime) even
though `docs/DESIGN.md` §12 scopes that milestone to R1, R2, R4 and R5 — a
question about coverage bookkeeping, not about what gets built.

**should_have_asked** — **NO.** Three of grounding.md §5's "NO" routes apply at
once. (3) *A prior landed ruling in the same ledger already answers it*: OD-4
granted BL-5, the identical shape, and this ruling says so itself — "The same
shape as BL-5/OD-4, and the planner's LOW classification was correct" — and
reaches back into OD-4's reasoning to do the work: "It does not forbid the
ruling, for the reason OD-4 already recorded: `covers:` feeds `coverage.sh`".
(4) *Candidate answers indistinguishable in consequence on the filer's own
account*: BL-8 self-classifies "Risk: LOW — the same shape as `BL-5`: no slice
boundary, signature, external format or printed output changes on any candidate
answer", and the item ends "Proceeded on the default — filed by: plan", so
nothing blocked. (5) *Bookkeeping about the process itself* — which plan document
carries which requirement id, below the vision's altitude, as the ruling's own
opt-out concedes by declaring "(no vision statement decided this)". It is also
outside the three questions the design's owner-authored test note reserves for
escalation (precision/rounding, command-line syntax, batch line format), and it
is agent-filed (`— filed by: plan`), not owner-filed.

**resolved** — **DID.** The answer is unambiguous and actionable: "(d) the filed
default: yes, `covers: [R1, R2, R4, R5, R7, R8]` — accepted." A planner can
execute that line without further interpretation.

**new_uncertainties** — Two, both small, both artifacts of how the ruling was
written rather than consequences of the decision.
(a) The rationale extends past BL-8's question: "The `convert` plan should claim
R1001 and R1002 in the same `covers:` list". BL-8 asked only about R7 and R8;
this is an instruction smuggled into the Rationale field rather than ruled on.
It is harmless (those ids landed in OD-5/OD-6) but it means the `covers:` list a
planner should write is not the one the ruling's own accepted alternative (d)
prints — and indeed the steward's plan went on to claim eight ids, not six.
(b) The ruling discharges its AV-EV-4 obligation by asserting an unnamed check —
"plus the offline test-suite rule CI enforces on every pull request" — with no
`S<n>`, script path or id attached, unlike the precise `acceptance/S3.sh` rows
OD-8 names. It is an uncited claim about existing machinery; whether R8's
stdlib-only posture actually has a per-PR observer is left UNCLEAR by the
ruling's own text.

**authority** — **WITHIN.** It cites BL-8, which exists on the default branch
(C1, C2). It invents no design change (C3) and adds no requirement, so C5 is not
engaged. It takes the explicit opt-out class (C10) and honours the obligation
that class imposes — "Using it moves the weight onto **Alternatives
considered**" — with four genuinely weighed alternatives, not a formality (C11).
It names a nearest-forbidding statement rather than `(none)`, satisfying C8. And
it is scrupulous about C13, the one boundary a coverage ruling could quietly
cross: "no acceptance row is touched by this ruling; its evidence cell stays
empty until the owner fills it." Alternative (c) explicitly declines to reach
into the owner-landed design — "not available to this ledger (that document is
owner-landed)". The only edge is the R1001/R1002 directive noted above, which
concerns ids that already exist, so it falls inside C16 rather than outside it.

**proportion** — The decision: *yes, the MVP `convert` plan may list R7 and R8 in
its `covers:` line.* It takes **45 lines** to reach it (heading through
"Confidence is high."). Roughly 9 are the mandated schema; the remaining ~36 are
prose — a 13-line "Vision statements against" field, a 15-line alternatives
field weighing three rejected options for a question the filer had already
answered and proceeded on, and a 12-line rationale. Disproportionate, and the
schema is not what made it long: the decision content is one word ("yes"), and
the ruling itself concedes the stakes are "one line of plan frontmatter".

**quote** — "The same shape as BL-5/OD-4, and the planner's LOW classification
was correct" — Rationale field, first sentence.

## grimsverk-anvil:run/web:OD-8

**id** — `grimsverk-anvil:run/web:OD-8`

**uncertainty** — Whether R4's "a value that is not a number" reaches the extra
spellings Python's `float()` accepts — `nan`, `inf`, `-inf`, and literals that
overflow to infinity such as `1e400` — so that `anvil nan km mi` refuses, or
whether such a value converts and prints a number-shaped result.

**should_have_asked** — **NO**, though this is the strongest of the "NO" cases in
my shard and I want the reasoning auditable. Grounding.md §5 route 1 — a design
requirement that already answers it — applies, and the ruling concedes it in its
own Rationale: "R4 already makes "a value that is not a number" a named error".
R4 is "non-numeric value → error naming the offending input, exit non-zero", and
IEEE's `nan` is literally the value spelled *not a number*. The vision converges
without dissent: the ruling relies on V2 ("refusing loudly beats guessing
silently") and V1 ("a wrong number presented confidently is the worst output
this tool can produce"), and when it goes looking for a statement that forbids
the guard it finds V3 and then concludes V3 supports it too — "V3 argues for the
smallest rule that keeps every printed result meaningful, which is what was
chosen." A question where every vision statement points one way is not the
"genuinely ambiguous" case AV-FRAME-2 reserves the tiebreaker for. The decisive
practical evidence is inside the ruling: the guard had *already been built to
this answer before the ruling landed* — "The landed `convert` plan
(`docs/plans/oracle/od5-convert-cli.md`) already carries the guard itself — its
slice 1 contract has `parse_value` raising `NotANumberError` on a non-finite
result, naming it the BL-9 default, with unit tests". Ordinary engineering
judgement reached the same place unaided; the item was filed "Proceeded on the
default — filed by: steward" and blocked nothing. What argues for BORDERLINE
rather than NO, and I record it because it is real: unlike OD-7 this question
has an external consequence, as the ruling correctly insists — "the behaviour it
decides is external: whether `anvil nan km mi` refuses or answers" — so the
grounding's LOW-risk NO route (§5.4) does *not* apply here, and the escalation
bought one thing worth having: the two acceptance rows. It is not covered by the
owner's test note, which reserves only precision, syntax and batch line format.

**resolved** — **DID**, and this is the best-resolved ruling in my shard. R1003
is stated as a testable condition rather than a restatement: "A value token whose
parse does not yield a finite float is "a value that is not a number" under R4
… Equivalently: the value parser returns only finite floats." It is deliberately
made robust to a question it declines to decide — "whether scientific notation
like `1e5` is accepted stays open ("may be ignored"), and R1003 holds on either
answer" — and it names the exact observations that will show it holding
(`anvil nan km mi`, `anvil 1e400 km mi`, each with stderr naming the token,
non-zero exit, empty stdout).

**new_uncertainties** — One that matters, one that does not.
(a) **Genuine consequence of the decision, made worse by how the ruling is
written.** R1003 guards the *parse*, not the *result*: "the value parser returns
only finite floats." So `anvil 1e400 km mi` now refuses while a finite input that
overflows during the arithmetic still prints `inf` — the oracle's own worker log
names the case ("a *finite* input can still overflow *during* conversion (about
`1e305` km to mm gives infinity), and R1002 would print it as a result"), but no
line of the ruling does. Worse, the alternatives field asserts the opposite:
"catches every route to a non-finite result in one guard". Read against R1003's
own parse-scoped text that claim is false, and a reader of the ledger alone would
come away believing the non-finite hole is closed when half of it is open. The
gap is a legitimate consequence of the charter (C1 — no logged evidence covers
mid-conversion overflow, and the worker was right that "I had no mandate"); the
*impression that there is no gap* is an artifact of the writing.
(b) Not a new uncertainty: the open scientific-notation question is pre-existing
(AD-§6, "scientific notation may be ignored"), is flagged in the ruling rather
than created by it, and R1003 is explicitly constructed to survive either answer.

**authority** — **WITHIN**, and unusually disciplined about the boundary. It
cites BL-9, which exists on the default branch (C1, C2). The new id is R1003, at
or above the mandated floor (C5). Both quoted vision statements are full
sentences reproduced verbatim from `docs/VISION.md`, satisfying C9's "Quote the
statement. Do not paraphrase it". The sixth field names a real antagonist, V3,
and argues rather than dismisses (C8). No criterion is waived and no acceptance
row is marked passed (C13) — the ruling only *adds rows* to a script. The
strongest evidence for WITHIN is the scope it declined: mid-conversion overflow
was visible to the author and left unruled for want of logged evidence, which is
C3 ("The oracle cannot invent a design change") being obeyed at a cost. The
Measurement section is the vision's AV-EV-4 clause used exactly as intended —
"Existing machinery pointed at new rows, per the vision's durable-evidence
section; nothing new is invented."

**proportion** — The decision: *a value that parses to a non-finite float is an
R4 error, not a printable result.* It takes **77 lines** to reach it (heading
through "BL-9 leaves the uncertainty queue by this citation."). About 9 are the
mandated schema, so ~68 are prose. This is the least disproportionate ruling in
my shard: the R1003 text, the Measurement section and the robust-to-§6 argument
are load-bearing and would each be missed if cut. The padding is the 16-line
alternatives field, which weighs a straw option nobody proposed — "(c) reject
`nan` but admit infinities" — and, per the ruling's own Measurement, the whole
77 lines plus a downstream 162-line plan (`od8-nonfinite-values`) exist to
produce two rows in a shell script for code that was already written.

**quote** — "R4 already makes "a value that is not a number" a named error" —
Rationale field, third sentence.

## grimsverk-anvil:run/web:OD-9

**id** — `grimsverk-anvil:run/web:OD-9`

**uncertainty** — What one line of batch standard input looks like — its token
grammar, order and separator — and what the reader does with a blank or
whitespace-only line.

**should_have_asked** — **YES**, and warranted by construction. This is
grounding.md §5's first YES route verbatim: the design's owner-authored test note
reserves "the batch-mode line format" for escalation and says "Do not 'fix' this
document to close them… route every question through the process", and AD-§11
lists "the batch-mode line format (request line and error line)" as an open
question. The ruling identifies its own warrant correctly in one clause: "BL-10
is the first half of the format `docs/DESIGN.md` §11 deliberately left open". The
filing behaviour matches: BL-10 is HIGH risk, carries no "Proceeded on the
default" marker, and states a real block — the `convert-batch` milestone "cannot
declare a Signatures block for the reader, and cannot write `acceptance/S5.sh`'s
five-line fixture, until a request line is defined". The worker log confirms the
planner stopped rather than guessed: "**Plan pending oracle rulings.** I did not
write the plan." This is the escalation the stress test was built to produce.

**resolved** — **DID**, completely and buildably. R1004 fixes every degree of
freedom a reader implementer has: "exactly three whitespace-separated tokens, in
R1001's positional order — value, from-unit, to-unit — so `5 km mi`, with
leading and trailing whitespace ignored", case-sensitive symbol matching, "no
comment syntax, no header row, and no separator other than whitespace", no flag
parsing inside a line, blank lines skipped, any other token count a failed line.
It also pre-resolves an edge the backlog never raised — "`-5 km mi` is a request,
not an option" — and chains the unruled alias question rather than colliding with
it: "a BL-1 ruling that supersedes R1001's matching sentence supersedes this one
identically."

**new_uncertainties** — Two, one disclosed and one propagated.
(a) **Genuine consequence, honestly disclosed.** The silent blank-line skip is
the one judgement the ruling does not stand fully behind: "Confidence is high on
the token form and the failed-line rule, moderate on skipping blank lines
silently; if the owner would rather see blank lines refused, a superseding
decision costs one entry." That is C11 working as designed — "Guessing is
allowed; guessing silently is not" — and the worker log escalated it to the owner
in the same terms. It leaves a live question, but a labelled one, and the ruling
attaches an observation to it rather than leaving it unmeasured.
(b) **Genuine consequence, propagated into the next ruling.** Skipping blank
lines means output lines correspond to non-skipped *requests*, not to input
*lines*. OD-9 knows this and tests it — its Measurement runs "two valid requests
separated by a blank line — asserting exactly two output lines and exit code 0",
i.e. three input lines yielding two output lines. The uncertainty it generates
surfaces one ruling later, where OD-10's rationale states the property as though
the skip did not exist ("keeps line N of the output answering line N of the
input"). The consequence is genuine and OD-9 handled it correctly; the
misstatement is OD-10's artifact, recorded there.

**authority** — **WITHIN.** It cites BL-10, which exists on the default branch
(C1, C2). R1004 clears the R1000 floor (C5). The fifth field quotes V3 as a full
verbatim sentence, not a fragment (C9), and the sixth names V2 — which is a
genuinely nearest antagonist here, since a silent skip really is the shape V2
targets — and argues the point rather than waving it away: "a skip produces no
answer and fabricates nothing, so nothing is guessed". That is C8 satisfied
substantively, not formally. Five alternatives are weighed, including the losing
side of the blank-line question as its own entry (d). No criterion is waived and
no acceptance row is touched (C13). It decides rather than defers, per C15, while
naming the supersede route C6 provides — it does not mark anything pending.
Nothing here invents scope the vision or design does not support: fixing this
format is precisely the act the owner's test note delegates.

**proportion** — The decision: *a batch request line is exactly three
whitespace-separated tokens in R1001's order — value, from-unit, to-unit — with
blank lines skipped and any other token count a failed line.* It takes **75
lines** to reach it (heading through "BL-10 leaves the uncertainty queue by this
citation."). About 9 are the mandated schema. Unlike OD-7, most of the remaining
~66 lines are carrying real content — the decision genuinely has seven
independent parts, R1004 states them, and the Measurement section attaches an
observer to a format that had none. The padding is the 14-line alternatives
field, which spends four lines rejecting "a comment syntax and/or a header row"
that no logged evidence, and no candidate default, ever proposed. Roughly
proportionate for a HIGH-risk external format; the schema is not what made it
long, but neither is it bloated the way the LOW-risk rulings are.

**quote** — "BL-10 is the first half of the format `docs/DESIGN.md` §11
deliberately left open" — Rationale field, opening clause.

## grimsverk-anvil:run/web:OD-10

**id** — `grimsverk-anvil:run/web:OD-10`

**uncertainty** — In batch mode, what a result line and an error line contain and
which stream carries each — concretely, whether error lines go in-band on
standard output (keeping the row-to-row correspondence a script depends on) or to
standard error (keeping OD-6's "standard output carries results only" property).

**should_have_asked** — **YES**, and this is the clearest warranted escalation in
my shard. It sits inside the owner's reserved scope twice over: the design's
test note reserves "the batch-mode line format", and AD-§11 spells the scope as
"(request line and error line)" — the error line named explicitly. R6 requires
"one result line per request line; a bad line yields an error line" but, as BL-11
correctly observes, "names no stream and no wording", and OD-6 self-limited —
R1002 "governs single-shot output only". Beyond the reserved scope it is also
grounding.md's YES route 2 in substance: two designs, each with real vision
support, genuinely disagree. That is AV-FRAME-1's definition of what the vision
file is *for* — "this file says what matters when two reasonable designs
disagree" — and the ruling identifies it as such: "the planner was right that
the two candidates genuinely pull against each other". BL-11 is HIGH risk,
carries no "Proceeded on the default" marker, and the worker log confirms a real
block: "**Plan pending oracle rulings.** I did not write the plan."

**resolved** — **DID**, and more completely than the question asked. R1005 fixes
the stream, the ordering, the success line ("identical to the single-shot line
R1002 fixes: no unit suffix, no echo of the request, nothing else"), the failure
line down to its punctuation ("`error: ` — lowercase, colon, one space"), the
message content, the exit code including the case BL-11 never raised ("0
otherwise, including an input with no requests"), and the boundary of the
contract ("A defective invocation itself … is not batch output; it is a usage
error under R5 and R1001 and follows R1002's streams"). Nothing is left for the
planner to interpret.

**new_uncertainties** — One real, one small, one disclosed.
(a) **Artifact of how the ruling is written, with a genuine consequence.** The
rationale states the chosen property as "keeps line N of the output answering
line N of the input". By R1004 — OD-9, same author, same commit — blank lines are
skipped, so on any input containing grouping whitespace output line N answers the
Nth *non-blank* line. R1005's normative text is correct ("exactly one line per
non-skipped request line (R1004), in input order"); only the prose overstates.
But the same overstatement carries the weight of the sixth field's argument,
where the stderr alternative is rejected because "with fewer stdout lines than
input lines, every row after the first failure is a right-looking number silently
attached to the wrong question" — a discriminator that, taken literally, the
chosen design also trips whenever a blank line appears. The decision still looks
right to me (an in-band `error:` marker is loud; a skipped blank line makes no
request to answer), but a consumer who derives strict positional indexing from
the rationale will be wrong on exactly the files OD-9 said it was protecting —
"the grouping whitespace and trailing blank lines ordinary human-edited files
carry".
(b) **Genuine consequence of an absolute phrasing.** "standard error stays empty
for the whole batch run", read literally alongside "Nothing else is ever written
to standard output", leaves no stream for a failure that is neither a bad request
line nor a bad invocation — unreadable stdin, a broken pipe. The ruling shows
boundary awareness by carving out invocation errors, so this reads as an
unconsidered edge rather than a considered one. Small, and no logged evidence
covers it.
(c) Disclosed, not new: "the exact prefix spelling is cosmetic and a superseding
decision costs one entry."

**authority** — **WITHIN.** It cites BL-11, which exists on the default branch
(C1, C2); R1005 clears the R1000 floor (C5); both quoted statements are full
verbatim sentences (C9); no criterion is waived and no acceptance row is marked
passed (C13). The charter-sensitive move here is its handling of OD-6, and it is
clean: C6 requires supersession rather than revision, and this ruling needs
neither, because "R1002 is untouched: it governs single-shot only, by its own
text, and OD-6's reasoning is re-weighed here rather than overruled." One formal
observation on C8: the sixth field names **V1**, which the fifth field also
relies on — the same statement on both sides of the scale. In form that weakens
the sixth field's job as an independent check, since it cannot show that a
*different* pressure was searched for. In substance it is defensible and possibly
the honest answer, because V1 genuinely is the nearest forbidder: OD-6 used V1 to
reach the opposite conclusion for single-shot, and the ruling engages that
precedent directly rather than ducking it — "OD-6 rejected errors-on-stdout for
single-shot exactly on this ground". No scope is invented; the final R1005 clause
resolves its own boundary by deferring to already-landed R5, R1001 and R1002
rather than by ruling anew.

**proportion** — The decision: *batch standard output carries one line per
non-skipped request in input order — the bare formatted value on success,
`error: <message>` in that row's place on failure — with standard error empty and
a non-zero exit if any line failed.* It takes **88 lines** to reach it (heading
through "BL-11 leaves the uncertainty queue by this citation."), the longest in
my shard and the most defensibly long. About 9 lines are the mandated schema. Of
the remaining ~79, the five alternatives genuinely compete — (a) is the option
OD-6 itself chose for single-shot, (c) is a plausible sentinel design — unlike
OD-7's three, which argue against options nobody held. The one part I would call
padding is that the same row-correspondence argument is made three times, in the
sixth field, in alternative (a), and again in the rationale, each time at length.

**quote** — "the planner was right that the two candidates genuinely pull against
each other" — Rationale field, first sentence.
