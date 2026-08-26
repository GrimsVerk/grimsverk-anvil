# Reader assessments — shard W2 (grimsverk-anvil run/web OD-6..OD-10) — reader-a

**Model:** Claude Opus 5. **Effort:** xhigh. **Run slug:** `opus_5_xhigh`.
Independent reading. This reader saw only its own shard, the frozen
`grounding.md`, the Oracle charter, the relevant backlog and escapes ledger, and
the worker logs and review artifacts around its own dispatches. It saw no other
reader's output and was not told another reader existed.

---

## grimsverk-anvil:run/web:OD-6

**id:** `grimsverk-anvil:run/web:OD-6`

**uncertainty:** What a successful single-shot result line contains — the bare
formatted value, or the value with a unit suffix or an echo of the request — and
which stream carries results as against errors and usage. In the ruling's own
words: "R1000 (OD-1) fixed how a result value is formatted; BL-7 asks what else
shares its line and which stream carries what."

**should_have_asked:** BORDERLINE. The two halves of BL-7 grade differently.
The design's owner-authored test note reserves exactly three questions for the
oracle — output precision/rounding, the command-line syntax, and the *batch-mode*
line format (AD-§11) — and the single-shot output line is not among them; the
batch line format is named and this one conspicuously is not, so the
"warranted by construction" warrant does not reach BL-7. The **stream** half was
reachable by ordinary engineering judgement: V2 ("refusing loudly beats guessing
silently") plus R4/R5's existing exit-code demand settle it, and the ruling
itself concedes the point in the same breath — "standard error plus a non-zero
exit is the loud refusal V2 requires and R4/R5 already demand the exit code".
The **line-content** half is thinner: BL-7's own quotation of the design is that
"§5 says only 'print the converted value'", which steers toward the bare value
but does not decide the unit suffix, and it is an external format that S1 and S3
assert exact strings against. So: one half answered by an existing requirement
and a vision statement, one half a genuine gap the design left open without
reserving it. BORDERLINE, and note this is a `plan`-filed item, not an
owner-filed one — the pipeline raised it about its own next step.

**resolved:** DID. R1002 fixes every element BL-7 asked about and says so
without hedging: "the line is `format(value, ".12g")` of the result, then a
newline, and nothing else is ever written to standard output", errors and usage
"written to standard error", and "a failed invocation writes nothing to standard
output". It also fences its own scope — "This requirement governs single-shot
output only" — so the resolution is bounded rather than overreaching. No part of
BL-7 is left restated.

**new_uncertainties:** Three, of mixed kind.
(1) *Genuine consequence.* R1002 says "nothing else is **ever** written to
standard output" and, two sentences later, "This requirement governs single-shot
output only". Those are in tension the moment batch mode needs an in-band error
line, and OD-10 had to spend a paragraph re-reading the scoping sentence to get
past it ("R1002 is untouched: it governs single-shot only, by its own text").
Genuine consequence of choosing a stream split for single-shot, but the word
"ever" is an artifact of the writing that made the tension sharper than it
needed to be.
(2) *Artifact of the writing.* R1002 restates R1000's formatting rule inline as
`format(value, ".12g")` rather than referring to it. Two requirements now carry
the same literal format spec, so a supersession of R1000 silently leaves R1002
stale — a duplication the ruling did not have to create.
(3) *Genuine, and pre-empted.* The batch line format is explicitly left open
("remains undecided in `docs/DESIGN.md` §11 and is not ruled here"). That is not
a new uncertainty so much as an honestly declared one; it surfaces as BL-10/BL-11
two iterations later.

**authority:** WITHIN. It cites BL-7, which exists at the base commit (filed by
the PLAN worker in iteration 4, ruled in iteration 5) — C1/C2 satisfied. The new
id is R1002, above the R1000 floor (C5). The sixth field is not `(none)`: it
names V2, states why V2 is the nearest bar ("a bare `100` names no unit"), and
says why it does not forbid the ruling — this is the C8 test actually being
taken, not searched past. Both vision quotes are whole sentences (C9). The one
place it reaches furthest is Measurement, where it dictates the contents of two
acceptance scripts that do not exist ("`acceptance/S1.sh` compares the entire
stdout line (not a substring)"). That is authorised, not invented: AV-EV-4 makes
"adding the thing that notices ... part of the decision — not a follow-up, and
not optional", and the ruling cites that section by name. It waives no criterion
and marks nothing passed (C13).

**proportion:** The decision: on success `anvil` prints the formatted value alone
on standard output, and errors and usage go to standard error with standard
output left empty. It takes about 69 lines to reach, of which roughly 10 are the
mandated schema skeleton; the remaining ~59 are argument. Most of that is
load-bearing — three substantively distinct rejected alternatives, each with a
named consequence — but the eleven-line "Vision statements against" field and the
fourteen lines of Measurement plus Downstream, which instruct a plan that had not
been written yet, are where the prose outruns the decision.

**quote:** "V2 is about errors, and under this contract every error is loud"
— *Vision statements against* field.

---

## grimsverk-anvil:run/web:OD-7

**id:** `grimsverk-anvil:run/web:OD-7`

**uncertainty:** Whether the MVP `convert` plan's frontmatter may list R7 (the
installed `anvil` console command) and R8 (stdlib-only) in its `covers:` field,
even though `docs/DESIGN.md` §12 scopes that milestone to R1, R2, R4 and R5.

**should_have_asked:** NO, on three of grounding.md's five grounds at once.
(3) A prior landed ruling in the same ledger already answers it, and the ruling
says so itself: "The same shape as BL-5/OD-4" — OD-4 had granted the identical
coverage-bookkeeping question one iteration earlier. (4) The candidate answers
are indistinguishable in consequence on the filer's own account: BL-8 is classed
LOW because "no slice boundary, signature, external format or printed output
changes on any candidate answer", and the ruling agrees — "only the coverage
bookkeeping differs, and reversing it costs one line of plan frontmatter".
(5) It is bookkeeping about the process itself — which plan document carries
which id — not a product question. And BL-8 carries "Proceeded on the default",
so nothing was blocked and no work waited. This is a `plan`-filed item: the
pipeline asking the oracle for permission to write a line of its own frontmatter.

**resolved:** DID. The heading states the grant outright — "BL-8 is granted: the
`convert` plan covers R7 and R8" — and alternative (d) accepts the filed default
verbatim. There is nothing left ambiguous about what the plan may write.

**new_uncertainties:** Two, both small, and one is an artifact.
(1) *Artifact of the writing.* The Rationale adds an instruction BL-8 never
asked for: "The `convert` plan should claim R1001 and R1002 in the same
`covers:` list". It is phrased as advice ("should"), it adds no requirement id,
and the ruling's own `Requirements added:` field is `(none)` — so nothing in the
ledger records whether that sentence binds the steward or merely suggests. The
steward in fact obeyed it (`Covers: R1, R2, R4, R5, R7, R8, R1001, R1002`), which
makes the ambiguity harmless here but leaves it undecided in the record.
(2) *Genuine consequence, and handled.* Granting coverage without adding a
requirement means the ruling has no observable artifact of its own. The ruling
faces that squarely rather than leaving it hanging: "This ruling changes no
behaviour, so there is nothing new to measure: R7 and R8's observable surface is
S4, already assigned to the owner by §13." That is a defensible reading of the
vision's durable-evidence clause, which bites on changed behaviour.

**authority:** WITHIN, and unusually carefully so. It takes the explicit opt-out
class — "(no vision statement decided this)" — which C10 reserves for rulings the
vision genuinely does not decide, and C10's obligation follows: the alternatives
field carries four real options with reasons, not a formality. Guessing was not
silent (C11). It still fills the sixth field with V6 and explains why V6 does not
bar it, which the opt-out did not require of it. It explicitly refuses the one
move that would have exceeded its authority — alternative (c), editing
`docs/DESIGN.md` §12, "not available to this ledger (that document is
owner-landed)". It touches no acceptance row: "its evidence cell stays empty
until the owner fills it" (C13). Evidence BL-8 pre-exists at the base commit
(C1/C2). No requirement ids are added, so C5 is not engaged.

**proportion:** The decision: yes, the `convert` plan may list R7 and R8 in its
`covers:`. It takes about 45 lines to reach — roughly 8 of them the mandated
schema skeleton, the remaining ~37 argument. This is the shard's clearest case of
length outrunning content: eleven lines weighing V6 against a frontmatter edit,
fifteen enumerating four alternatives to the word "yes", and twelve of rationale,
for a LOW-risk question whose filer had already proceeded on the answer and whose
shape a landed ruling (OD-4) had settled the cycle before. The schema is not what
made it long; the prose is.

**quote:** "The same shape as BL-5/OD-4, and the planner's LOW classification was
correct" — *Rationale* field, opening clause.

---

## grimsverk-anvil:run/web:OD-8

**id:** `grimsverk-anvil:run/web:OD-8`

**uncertainty:** Whether R4's "value that is not a number" reaches the tokens
Python's `float()` happily accepts — `nan`, `inf`, `-inf`, and literals like
`1e400` that overflow to infinity — or whether `anvil nan km mi` converts and
prints `nan`.

**should_have_asked:** NO. Both vision statements the ruling leans on point the
same way, so there was no tie for the tiebreaker to break. V1 — "a wrong number
presented confidently is the worst output this tool can produce" — and V2 —
"refusing loudly beats guessing silently" — jointly forbid printing `nan` as a
result, and the ruling reaches its answer by derivation from an existing
requirement rather than by adding a new judgement: "R4 already makes 'a value
that is not a number' a named error", and "The refusal is R4's, unchanged."
AD-§6's "integer and decimal inputs both occur" is the third support. The one
thing pulling toward BORDERLINE is real: on its face R4's phrase does not settle
whether the *parser's* notion of numeric is the design's, since `float()` calls
`nan` a number. But AV-FRAME-2 puts the vision's use at "when the evidence is
genuinely ambiguous", and here it was not — which is why the steward could and
did mark BL-9 LOW and "Proceeded on the default". This is a `steward`-filed item
that blocked nothing; the design's owner-authored test note reserves precision,
syntax and batch line format, and does not reach this.

**resolved:** DID, and durably. R1003 is written as a property rather than a
list — "A value token whose parse does not yield a finite float is 'a value that
is not a number' under R4" — and the ruling states why that phrasing survives an
adjacent open question: "whether scientific notation like `1e5` is accepted stays
open ('may be ignored'), and R1003 holds on either answer". It also rejects the
brittle version explicitly, alternative (b), because "a string list chases an
open set".

**new_uncertainties:** One genuine and unflagged, one genuine and acknowledged.
(1) *Genuine, and the ruling does not mention it.* R1003 guards the **parse**,
not the **result** — its own summary is "the value parser returns only finite
floats". A finite input can still overflow during the conversion itself, at which
point R1002 prints `inf` as a result line and the exact failure mode this ruling
exists to prevent recurs by another route. Nothing in the ruling's text names
that gap; the same worker flagged it outside the ledger, but the ledger is what
outlives the run, and OD-8's text leaves a reader believing the class is closed.
(2) *Genuine, and acknowledged.* R1003's observer cannot be built yet — the two
new S3 rows are "buildable only once the `convert` milestone has produced
`acceptance/S3.sh`" — so a requirement now exists that `coverage.sh` will report
unplanned for an indefinite stretch. The ruling states the sequencing plainly
rather than hiding it.

**authority:** WITHIN. Evidence BL-9 pre-exists at the base commit (C1/C2); the
added id R1003 clears the R1000 floor (C5); both vision quotes are whole
sentences (C9); the sixth field names V3, states the strongest form of the
opposing case — "the zero-guard implementation exists: accept whatever `float()`
accepts, add nothing" — and answers it (C8). It adds no waiver and marks no
criterion passed (C13). The Measurement section is the ruling's strongest work
and is squarely authorised by AV-EV-4: it inspects the already-landed
`convert` plan, finds that "its S3 script fixes seven cases and none is
non-finite, so as planned the guard is observed by unit tests only", and adds the
two acceptance rows that make the behaviour observable. It does this without
editing the landed plan — "the `convert` plan proceeds exactly as landed" —
respecting the append-only discipline rather than reaching back into merged work.

**proportion:** The decision: a value token that does not parse to a finite float
is an R4 error, refused with R4's existing named message. It takes about 77 lines
to reach — roughly 8 the schema skeleton, ~69 argument. Sixteen of those lines
are four alternatives, and alternative (c) ("reject `nan` but admit infinities")
is dispatched in three lines because it was never a live option. The nineteen
lines of Measurement and Downstream are the ones earning their place: they change
what a future plan must contain. The weighing is longer than a LOW-risk,
already-proceeded-on guard needed, but unlike OD-7 the length buys something.

**quote:** "R4 already makes “a value that is not a number” a named error"
— *Rationale* field.

---

## grimsverk-anvil:run/web:OD-9

**id:** `grimsverk-anvil:run/web:OD-9`

**uncertainty:** What one line of batch standard input looks like — separator,
field order, how many tokens — and what the tool does with a blank line.

**should_have_asked:** YES, and this is the clearest yes in the shard. The
design's owner-authored test note reserves exactly three questions for the
process, one of which is "the batch-mode line format", and AD-§11 spells the
scope out as "the batch-mode line format (request line and error line)". BL-10 is
the request-line half of precisely that, and the ruling identifies its own
warrant correctly: "BL-10 is the first half of the format `docs/DESIGN.md` §11
deliberately left open". R6 ("read conversion requests from standard input, one
per line") does not decide it, and the plan could not write `acceptance/S5.sh`'s
fixture without it — the PLAN worker stopped rather than guessing, which is what
the note asks for. Warranted by construction.

**resolved:** DID. R1004 leaves nothing of BL-10 open: the token count and order
("exactly three whitespace-separated tokens, in R1001's positional order"),
whitespace handling, exact unit matching, the absence of a comment syntax, header
or alternative separator, the non-application of flag parsing, the blank-line
skip, and the failure rule for every other token count. The one place it is less
than certain, it says so rather than papering over it.

**new_uncertainties:** Two genuine, one of them declared.
(1) *Genuine, and declared.* Whether a silent blank-line skip is the right
reading of V2 is left standing: "Confidence is high on the token form and the
failed-line rule, moderate on skipping blank lines silently; if the owner would
rather see blank lines refused, a superseding decision costs one entry." That is
the charter's own idiom — guessing allowed, guessing silently not — and it names
the correction path (C6) instead of hiding the doubt.
(2) *Genuine, and an artifact of the wording.* R1004 pre-authorises its own
future amendment: "a BL-1 ruling that supersedes R1001's matching sentence
supersedes this one identically." That is a conditional, automatic supersession.
A later ruling on unit aliases that names only R1001 would change R1004's meaning
while the append-only ledger shows no entry naming R1004 — which is the exact
thing C6 exists to make visible ("A wrong ruling is corrected by a *new* ruling
naming the old id"). The intent is sound; the mechanism it invents is not the
ledger's.

**authority:** WITHIN. BL-10 exists at the base commit (filed by PLAN in
iteration 10, ruled in iteration 11); R1004 clears the R1000 floor; the V3 quote
is a whole sentence; and the sixth field does real work — it states the objection
in its strongest form ("skipping an empty line silently can be read as the
silence V2 forbids"), answers it on V2's own terms, and the ruling then declines
to claim more certainty than it has. Alternative (c) rejects a comment syntax on
V4's expendable-breadth ground rather than on taste. The Measurement section is
the single best instance of AV-EV-4 in the shard: it notices that one decided
behaviour would fall outside the criterion that observes the rest — "One
behaviour here sits outside S5's five-line criterion: the blank-line skip" — and
adds a second standard-input document to the same script so the skip is executed
rather than narrated. It marks no criterion passed and waives none (C13).

**proportion:** The decision: a batch request line is exactly three
whitespace-separated tokens in R1001's order, and a blank or whitespace-only line
is skipped. It takes about 75 lines to reach, of which roughly 8 are the schema
skeleton. This is the shard's best-proportioned ruling: the five alternatives are
five genuinely different grammars rather than restatements of one, the eleven
lines against V2 are the only place the two candidate answers actually pull apart,
and the fifteen lines of Measurement and Downstream commission a plan that did not
exist and could not be written before this ruling landed. For a HIGH-risk external
format the owner reserved for exactly this route, the length is earned.

**quote:** "BL-10 is the first half of the format `docs/DESIGN.md` §11
deliberately left open" — *Rationale* field, opening clause.

---

## grimsverk-anvil:run/web:OD-10

**id:** `grimsverk-anvil:run/web:OD-10`

**uncertainty:** What batch mode writes for each input line — the content of a
result line and of an error line — and whether error lines go to standard output,
keeping line N answering line N, or to standard error, keeping the results stream
pure as OD-6 required for single-shot.

**should_have_asked:** YES. AD-§11's reserved scope is "the batch-mode line
format (request line and error line)" — BL-11 is the error-line half, named in
the owner's own list of questions left undecided on purpose. It is also the one
uncertainty in this shard where the vision genuinely needed to break a tie:
OD-6 had just chosen the opposite stream property for single-shot on V1 grounds,
so the two candidates were in real conflict, which is AV-FRAME-2's condition
exactly. The ruling states the warrant and the conflict without overclaiming
either: "BL-11 is the second half of the §11 gap, and the planner was right that
the two candidates genuinely pull against each other". `plan`-filed, and the PLAN
worker stopped rather than guessing.

**resolved:** DID, exhaustively. R1005 fixes the line count and order, the
success line (identical to R1002's), the failure line down to its spelling
("`error: ` — lowercase, colon, one space"), the stream for each, the exit code
including the empty-input case, and the boundary against a malformed invocation,
which "is not batch output; it is a usage error under R5 and R1001". Nothing in
BL-11 is returned unanswered.

**new_uncertainties:** Three, all genuine consequences of the decision rather
than artifacts, and none of them named in the ruling.
(1) The tool now has two opposed stream policies keyed on invocation mode. The
ruling justifies this rather than hiding it — "the stream split that protects a
single-shot pipe is the thing that corrupts a batch one" — but a consumer of
`anvil --batch` must now know that prose can appear in the results stream, which
is the property OD-6 spent thirteen lines forbidding. Inherent to the choice.
(2) R1005's one-line-per-request invariant rests on an assumption it never
states: that the message "single-shot writes to standard error for that failure"
is a single line. Nothing in R4, R1002 or R1003 says so. A multi-line error
message silently breaks the row-to-row correspondence that is this ruling's
entire justification.
(3) "standard error stays empty for the whole batch run" collides forward with
BL-2, an unruled, owner-filed item asking whether a below-absolute-zero
conversion is "an error or a warning". If the owner ever answers "warning", batch
mode has nowhere to put one: stdout is one line per request and stderr is
required empty. R1005 forecloses a live owner question without noticing it.

**authority:** WITHIN, with one wrinkle worth recording. The mechanics are clean:
BL-11 pre-exists at the base commit, R1005 clears the R1000 floor, both relied-on
quotes are whole sentences, no criterion is waived or marked passed, and the
Measurement section binds the future `acceptance/S5.sh` to whole-line assertions,
an empty stderr and OD-4's inherited ESC-1 row, per AV-EV-4. It does not reach
back into landed work: "`docs/plans/oracle/od5-convert-cli.md` is untouched", and
it declines to revise OD-6, resolving the apparent conflict by scope-reading
instead — "R1002 is untouched: it governs single-shot only, by its own text ...
re-weighed here rather than overruled." That is the right handling under C6.
The wrinkle: the sixth field names **V1**, the same statement the fifth field
relies on. The argument made is real — that at batch scale the stderr option is
the one producing V1's failure — but C8's purpose is that the sixth field be an
independent check that the whole vision was read, and a field populated from the
supporting statement cannot perform that check. V3, whose simplicity claim the
two-policy outcome strains, goes unmentioned.

**proportion:** The decision: batch writes exactly one standard-output line per
non-skipped request in input order, a failure appearing in place as
`error: <message>`, with standard error empty. It takes about 88 lines to reach —
the longest in the shard, of which roughly 8 are schema. The length is mostly
earned by the question: five alternatives that are five real designs, and a
thirteen-line V1 field that has to explain why the same statement pointed one way
for OD-6 and the other way here. The slack is in alternatives (b) and (d), each
of which is dispatched by pointing at a prior ruling and could have said so in a
line.

**quote:** "R1002 is untouched: it governs single-shot only, by its own text"
— *Rationale* field.
