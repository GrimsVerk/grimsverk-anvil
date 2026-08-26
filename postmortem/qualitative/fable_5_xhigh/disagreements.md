# Disagreements — fable_5_xhigh

Produced by: Claude Fable 5 at xhigh effort. Every field where the two readers differ, quoted from both. Nothing here is resolved or adjudicated. Categorical fields (should_have_asked, resolved, authority) are compared on their verdict token; free-text fields (uncertainty, new_uncertainties, proportion, quote) are listed whenever the text is not identical, so the reader can judge whether the difference is substantive.


## Summary

- Total fields compared: 20 categorical verdict comparisons flagged; 163 fields differ in total, of which 20 are categorical verdict disagreements (should_have_asked / resolved / authority).

| ruling | field | Reader A | Reader B |
|---|---|---|---|
| mobo:main:OD-4 | should_have_asked | NO | BORDERLINE |
| mobo:main:OD-5 | should_have_asked | BORDERLINE | YES |
| mobo:main:OD-5 | resolved | PARTIALLY | DID |
| mobo:main:OD-5 | authority | WITHIN | EXCEEDED |
| mobo:main:OD-6 | should_have_asked | NO | BORDERLINE |
| mobo:main:OD-8 | should_have_asked | NO | BORDERLINE |
| mobo:main:OD-9 | should_have_asked | BORDERLINE | NO |
| mobo:main:OD-12 | resolved | DID | PARTIALLY |
| mobo:main:OD-13 | should_have_asked | YES | BORDERLINE |
| mobo:main:OD-15 | should_have_asked | YES | BORDERLINE |
| mobo:main:OD-16 | should_have_asked | BORDERLINE | NO |
| mobo:main:OD-19 | should_have_asked | YES | BORDERLINE |
| mobo:main:OD-19 | resolved | DID | PARTIALLY |
| mobo:main:OD-20 | should_have_asked | YES | BORDERLINE |
| mobo:main:OD-20 | resolved | DID | PARTIALLY |
| mobo:main:OD-21 | should_have_asked | YES | BORDERLINE |
| mobo:main:OD-21 | resolved | DID | PARTIALLY |
| mobo:main:OD-22 | should_have_asked | BORDERLINE | NO |
| mobo:main:OD-22 | authority | WITHIN | EXCEEDED |
| anvil:web:OD-7 | should_have_asked | NO | BORDERLINE |

## mobo:main:OD-1  (shard m1)

### uncertainty — wording differs

**Reader A:**

BL-12 — "Make template updates stop costing a manual intervention" (plus ESC-17, whose text is not in my inputs).

**Reader B:**

BL-12 — "Every `copier update` that conflicts fails the `template-sync` check and needs an owner bypass to land." (Also ESC-17, whose ledger text is not among my inputs.)

### new_uncertainties — wording differs

**Reader A:**

(none). No BL id was generated or invited; the one onward motion (the candidate fix belongs in the template repo, collection point `docs/template-bugs.md`) is routing of pre-existing intent, a genuine consequence.

**Reader B:**

None. No BL item in my inputs traces back to OD-1; the ruling adds no requirement and directs no agent work, so there was nothing for a steward to guess at.

### proportion — wording differs

**Reader A:**

Nothing is commissioned: every viable fix for the template-sync conflict lives in owner-owned gate paths or upstream in the template — reached in 14 content lines (lines 240–255: heading, 8 schema lines, 5-line coda).

**Reader B:**

Decision in one sentence: template-sync conflict handling belongs to the owner and the template upstream, so this ledger changes nothing and commissions nothing. Reached in 16 lines (mobo-DESIGN.oracle.md lines 240–255).

### quote — wording differs

**Reader A:**

"no design change to make and no work an agent here may lawfully do" — Rationale, line 249.

**Reader B:**

"no work an agent here may lawfully do" — Rationale, mobo-DESIGN.oracle.md line 249.

## mobo:main:OD-2  (shard m1)

### uncertainty — wording differs

**Reader A:**

No BL item; evidence is ESC-18, ESC-19, ESC-20 — per the ruling's own gloss, "all three escapes concern agent process, not the product the vision describes" (line 264). The escape texts are not in my inputs.

**Reader B:**

No BL item. Evidence line reads verbatim: "**Evidence:** ESC-18, ESC-19, ESC-20" — three process escapes (escapes.md is not among my inputs; the ruling's own characterization is "all three escapes concern agent process, not the product the vision describes").

### new_uncertainties — wording differs

**Reader A:**

(none). Nothing filed, nothing visible in the backlog traceable to this ruling.

**Reader B:**

None generated in the ledger. It names two residuals it explicitly leaves with the owner ("widening `escape-refs.sh`, remains owner/template work"; "the earlier-catch harness is `.claude/`-owned") — these are genuine consequences of the gate-path rule, not artifacts of wording, and they are not filed as BL ids by the ruling (it may not write BACKLOG.md). No BL-14..BL-22 item traces back to OD-2.

### proportion — wording differs

**Reader A:**

ESC-18/19/20 are already answered by landed process mechanisms and the unbuilt remainder stays with the owner — reached in 9 content lines (lines 257–266), though the Rationale is a single ~190-word paragraph, so the source-line count understates the bulk.

**Reader B:**

Decision in one sentence: the three process escapes are already guarded by mechanisms that have landed, and what remains is owner-owned, so nothing is commissioned. The ruling takes 11 file lines (257–267); the Rationale is a single ~12-sentence paragraph carrying a per-escape tree audit, most of which is evidence that could have been one line each.

### quote — wording differs

**Reader A:**

"no tenet is at stake; these are resolved or owner-gated, not undecidable" — Alternatives considered, line 265.

**Reader B:**

"Nothing here is plannable by an agent, and nothing in the product design was wrong." — Rationale, final sentence, line 266.

## mobo:main:OD-3  (shard m1)

### uncertainty — wording differs

**Reader A:**

No BL item; evidence is ESC-21, ESC-22, ESC-23 — per the ruling, "the defects are fixed, and what remains is ledger bookkeeping and owner-owned gate work" (line 275). Escape texts not in my inputs; ESC-21 is partially corroborated by BL-15's reference ("the cost of trusting fixtures that agreed with the code and disagreed with the real listing shape") and by grounding M-R25.

**Reader B:**

No BL item. Evidence line reads verbatim: "**Evidence:** ESC-21, ESC-22, ESC-23" — three fixed defects (timestamp/upload_date, the S9 acceptance script, the auto-merge `APP_ID` workflow). escapes.md is not among my inputs.

### new_uncertainties — wording differs

**Reader A:**

(none). The assigned bookkeeping and the standing actionlint stub are consequences and pre-existing residue respectively, not new uncertainties.

**Reader B:**

None in the ledger. It names downstream bookkeeping it cannot itself do — "completing correction rows in `docs/escapes.md` and closure rows in `docs/escapes.done.md` for ESC-21 and ESC-22, on a chore branch" — a genuine consequence of the oracle's two-path write rule, not an artifact of how it was written. Whether that bookkeeping ever happened is not in any log I was given: UNCLEAR.

### proportion — wording differs

**Reader A:**

The three defects' fixes and checks already in the tree suffice, leaving only ledger bookkeeping outside this role's paths — reached in 9 content lines (lines 268–277), the Rationale again a single ~230-word paragraph.

**Reader B:**

Decision in one sentence: all three defects are fixed with their checks in place, so no design change is needed and only ledger closure rows remain for the owner's chore branch. 11 file lines (268–278); the Rationale is again one dense paragraph doing a tree audit.

### quote — wording differs

**Reader A:**

"observed red against the defect and green against the fix" — Rationale, line 277 (the evidence standard the ruling holds the checks to).

**Reader B:**

"ESC-22 is the model case: `acceptance/S9.sh` is a demonstrated check" — Rationale, line 277.

## mobo:main:OD-4  (shard m1)

### uncertainty — wording differs

**Reader A:**

BL-10 — "merged excerpts inflate the corpus about fivefold, and the cost projection with it".

**Reader B:**

BL-10 — "merged excerpts inflate the corpus about fivefold, and the cost projection with it" (measured: "a 28,438-character transcript produced a single 137,246-character excerpt — **4.8x the entire transcript**"); BL-10 closes with "a signature change, so it is a plan question."

### should_have_asked — verdict differs

**Reader A:**

NO. A measured defect (4.8x on a real video) with the fix direction already in the evidence — BL-10 itself says the fix "means giving `merge_overlapping` access to the cues so it can re-cut the merged span rather than concatenate". Each-character-counted-once is the only defensible reading of a cost projection: ordinary engineering judgement. The cited V3 ("Cost is about not being *stupid*…") fits, though the oracle's own run report concedes the stretch: "OD-4 and OD-9 both stretched V3's 'not being stupid' sentence" (oracle-20260818225129.log, line 34) — a vision gap about checkpoint integrity, honestly flagged, not a reason to have halted.

**Reader B:**

BORDERLINE, leaning NO. The defect is a plain bug against an existing requirement: M-R7 exists to "print a cost projection" the owner spends against, and M-R8 to correct it against actuals; a projection that counts identical characters up to 4.8 times is simply wrong, and "count each character once" is ordinary engineering judgement — BL-10 itself already names the fix ("giving `merge_overlapping` access to the cues so it can re-cut the merged span rather than concatenate"). What the design genuinely did not say is the behaviour rule (re-cut vs. divide-out vs. send-whole), and BL-10 asked for a plan-level ruling, so routing it through the oracle was the process working as written. But the vision did not need to be consulted: the ruling had to stretch M-V3 ("Cost is about not being *stupid*"), and the dispatch log admits it — "OD-4 and OD-9 both stretched V3's 'not being stupid' sentence; something like 'a number I am asked to spend against must be right, or refuse to print' would carry that recurring class directly." The honest vision field for this ruling was the no-vision opt-out; it chose a quote instead.

### new_uncertainties — wording differs

**Reader A:**

No BL ids. Three invited, all artifacts of drafting, all caught in steward-od-4.log: (a) the R1000-coverage double-claim — OD-4's prose hands the signature change to its own plan while OD-5's prose says `whole-transcript-threshold` "should be revised to carry R1000 and R1001"; the steward warns "otherwise two plans claim one requirement and the same change gets built twice" (artifact of the two rulings' cross-referencing prose, jointly invited); (b) the undefined transcript-characters denominator (artifact of R1000's wording); (c) the fixture-vs-R21 tension (artifact of wording). R1000's forward reference to the not-yet-built R28 ratio path is a genuine sequencing consequence, correctly handled — the steward deliberately deferred it, and OD-13 later confirms the re-cut "still lands first".

**Reader B:**

Four, all from steward-od-4's log, none filed as BL ids: (1) the signature shape — a genuine consequence, the ruling deliberately hands it to the plan ("is the plan's to specify"); (2) what "its transcript's characters" means — an artifact of wording, the ruling uses the term as the bound's denominator without defining it, and the steward had to invent `transcript_characters()`; (3) whether the fixture is the real captions — an artifact: "lands as a regression fixture" collides with M-R21 (corpus "never redistributed") and the ruling does not notice; (4) who covers R1000 — an artifact created by OD-5's prose telling the whole-transcript plan to "carry R1000 and R1001", which the steward flagged as "two plans claim one requirement and the same change gets built twice." Also, the R28-ratio clause in R1000 legislates about a path that did not exist yet; the steward "deliberately did not build" it.

### proportion — wording differs

**Reader A:**

Merged excerpt windows are re-cut from the transcript cues so each transcript character is counted at most once — reached in 19 content lines (lines 279–300).

**Reader B:**

Decision in one sentence: merged overlapping windows are re-cut from the cues so no transcript character is counted twice, and the projection and R28 ratio use the re-cut text. 23 file lines (279–301); the decision is reached by the heading and is fully stated in the R1000 paragraph (6 lines); the fields in between are mostly re-arguing the 4.8x number three times.

### quote — wording differs

**Reader A:**

"This is exactly the \"stupid\" spend V3 rules out: paying repeatedly for identical characters." — Rationale, line 288.

**Reader B:**

"This is exactly the "stupid" spend V3 rules out: paying repeatedly for identical characters." — Rationale, line 290.

## mobo:main:OD-5  (shard m1)

### uncertainty — wording differs

**Reader A:**

BL-13 — "Send whole transcripts instead of excerpts" (the owner's proposal), plus BL-10 as above; and, via BL-13's collision with R28, the pending ceiling uncertainty blocking `docs/plans/whole-transcript-threshold.md` ("do not build this slice until it is answered").

**Reader B:**

BL-13 — "Send whole transcripts instead of excerpts" ("Owner's proposal, after the real-transcript run… **Sending the whole transcript is about 4.8x CHEAPER than sending the excerpts cut from it**"), plus BL-10 again. Note BL-13 sits under "Proposed" — the section the backlog defines as "never coded unprompted. They move up when the owner moves them."

### should_have_asked — verdict differs

**Reader A:**

BORDERLINE. Under grounding's tenet framing ("halting to ask should 'approximately never happen'; none is a reason to stop working and wait") the ruling was right to decide, and its own against-field prices the error honestly: calibration is the designed instrument, and if it shows otherwise "this decision is superseded at the cost of one entry" (line 309). But the answer was demonstrably NOT in the vision: no statement decides it — OD-5 relies on V10 with V4 against, and OD-13, reversing it, relies on V4 with V10 against — the same pair, inverted. And the deciding ground was a read of owner state, not design: OD-5 declined BL-13 as "a logged proposal" it could not adopt against "the owner's recorded 2026-08-16 ruling" (line 310), a premise OD-13 records the owner as having corrected (blanket approval through BL-13 as of 2026-08-19). This is the one ruling in the shard where only the owner held the answer, and the owner flipped it within a day. Whether the approval was visible at OD-5's base commit is not determinable from my inputs.

**Reader B:**

YES. Two reasons, both from the inputs. (a) The evidence is the owner's own proposal to change R5/R6/R17 ("This touches `docs/DESIGN.md` R5, R6 and R17, so it is recorded here as a proposal"), so the person to decide it was awake-able and had already spoken; the residual question BL-13 left ("a per-video size ceiling probably still has to exist somewhere") was the same one the owner's own plan flagged as blocking ("do not build this slice until it is answered"). (b) The vision points the other way from the cap: M-V4 "Given a choice between a cheaper run and a better-sourced answer, take the better answer" and M-V3 "not a hard constraint" — the cap makes the bundle token cap a hard constraint on exactly the dense videos where the signal is. The ruling acknowledged V4 as the statement against and argued it away; the owner disagreed the same day (grounding M-R28: "NOT capped — supersedes R1001 (DESIGN.oracle.md OD-5) by owner's 2026-08-19 ruling"; BL-14 "filed by: owner"). The 4.8x measurement was already answered by OD-4, which the ruling itself says ("the 4.8x measurement is the saturated case, which R28 plus R1000 already resolves") — so the only live question was the ceiling, and it was the owner's.

### resolved — verdict differs

**Reader A:**

PARTIALLY. The cap question itself was settled crisply — R1001 is precise, the plan's own proposed default was adopted, and the ruling declares the blocking uncertainty "answered". But its downstream instruction was unexecutable as written: "That plan should be revised to carry R1000 and R1001 before the slice is built" names an owner-held, CODEOWNERS plan whose text no unattended agent may edit or lift. steward-od-5.log shows the consequence — three HIGH guesses, all traceable to the ruling: scope ("If the intended reading was a cap-only plan waiting on an owner revision, this plan is one slice too wide"), `covers:` duplicating R28, and the third path count ("since otherwise nothing observes OD-5 at all" — the ruling's own observability sentence under-specified the cap-forced fallback). The plan merged, then the owner reversed the decision (OD-13).

**Reader B:**

DID at the time, then reversed. R1001 was concrete enough to plan: steward-od-5 produced `capped-whole-transcript-path` (three slices, "builds R28's saturated-video routing *together with* OD-5's cap"), PR #83 went red on review, was fixed, and merged (steward-od-6's third dispatch is based on "5b2c60c Plan for OD-5 (#83)"). The owner then overruled the cap. For the next agent it settled the question for about a day.

### new_uncertainties — wording differs

**Reader A:**

BL-14 — "Does the merged plan `capped-whole-transcript-path` still stand now that the owner's 2026-08-19 ruling overrules OD-5's cap…" — genuine consequence of the decision colliding with the owner's reversal. Post-supersession: BL-20 (driver will commission the superseded slice), BL-21 (superseded R1001 permanently uncoverable, `coverage.sh` red forever), BL-22 (measured livelock: "the driver emits `PHASE=STEWARD ODS=OD-5` on every cycle and can never reach orchestration… again") — genuine consequences of R1001 existing and then being superseded, though the proximate defect is the tooling's (coverage.sh ignores supersessions), not OD-5's wording. The steward's three HIGH guesses are artifacts of the ruling's prose directing a revision of a plan it could not bind. Net: the "cost of one entry" premise was falsified — the real cost was one superseding ruling, one partly-wrong merged plan, three BL items, and a livelocked driver.

**Reader B:**

(1) BL-14 (owner): does the merged capped plan still stand after the reversal — a genuine consequence of the decision being wrong on the merits. (2) Steward-od-5's three HIGH guesses — scope ("A steward may not write outside `docs/plans/oracle/`, and that plan's own text still reads *'do not build this slice until it is answered'* — nothing will lift that while nobody is awake"), `covers:` naming R28 (duplicate coverage with the owner's plan), and "the third count" (whether cap-forced fallback is its own path) — all artifacts of how the ruling was written: it instructed an agent to revise an owner-owned plan ("That plan should be revised to carry R1000 and R1001") and left "each path" undefined. (3) BL-20, BL-21, BL-22 (superseded R1001 uncoverable; driver livelocks on `PHASE=STEWARD ODS=OD-5` "on every cycle") — consequences of OD-5's supersession meeting gate-script holes; the ruling did not cause the holes, but its being reversed is what exposed them. (4) OD-4's steward flagged the R1000/R1001 double-claim this ruling's prose created.

### authority — verdict differs

**Reader A:**

WITHIN. It rules a plan-filed blocking uncertainty (squarely the mandate), adopts the blocked plan's own proposed cap, leaves BL-13 standing as a proposal rather than reversing a recorded owner ruling ("not this ledger's to do" — deference, not excess), and touches no owned document. The owner's subsequent reversal is an evidence-state correction, not evidence the oracle exceeded its authority.

**Reader B:**

EXCEEDED. Procedurally the preamble permits ruling on any BL id, and the dispatcher scoped BL-13. But on grounding.md's terms: it declined an owner proposal, cited a prior owner ruling to do so ("reversing a recorded owner ruling with no new measurement … is not this ledger's to do") while itself capping the owner's R28 path — a new restriction on owner-written design — and it chose M-V10 (which is about content "with no AMD or AM5 signal", i.e. irrelevant material, not about long relevant transcripts) over M-V4, which is the sentence that actually governs cost-vs-quality. The owner's same-day reversal is the decisive external fact. It also directed a revision of a CODEOWNERS-held plan that no unattended agent could perform.

### proportion — wording differs

**Reader A:**

Excerpting stays below R28's threshold and the whole-transcript path is capped at the bundle token cap — reached in 19 content lines (lines 302–323), of which the Alternatives field alone is a ~240-word paragraph; the longest ruling in the shard for the decision it carries.

**Reader B:**

Decision in one sentence: excerpting stays and R28's whole-transcript path applies only when the whole transcript fits the bundle token cap, otherwise the video falls back to excerpts. 23 file lines (302–324); the "Alternatives considered" field alone is 9 lines and carries three separate arguments, and the Rationale then restates the V4/V10 split a second time.

### quote — wording differs

**Reader A:**

"this decision is superseded at the cost of one entry" — Vision statements against, line 309 (the premise BL-20/21/22 went on to falsify).

**Reader B:**

"reversing a recorded owner ruling with no new measurement beyond the one R28 already answers is not this ledger's to do" — Alternatives considered, line 310.

## mobo:main:OD-6  (shard m1)

### uncertainty — wording differs

**Reader A:**

BL-8 — "a split compound word is invisible to the alias table" ("Needs a ruling before either is built").

**Reader B:**

BL-8 — "a split compound word is invisible to the alias table" (`toma hawk`, `aor us master`, `air us elite` "match nothing at all, silently"; "Needs a ruling before either is built").

### should_have_asked — verdict differs

**Reader A:**

NO. BL-8 was filed for exactly this ruling; escalation to the owner was not warranted. V1 ("Real, sourced information about which boards Buildzoid considers safe…") makes the must-fix half answerable — a silent per-board blindness is a loss of the whole product — and the mechanism choice (token-join with boundary alignment, over table enumeration or whitespace-stripping) is ordinary engineering judgement, with BL-8 itself having named the `theb650` trap the chosen rule avoids. The oracle's run report also flags the V1/V7 tension it resolved ("V7… as governing the report, not the matcher; if the owner disagrees, those are the sentences to edit" — oracle-20260818225129.log, line 34): a steer offered, not an escalation owed.

**Reader B:**

BORDERLINE. The design already answers the *goal*: grounding M-R3 requires normalizing "spacing damage to part numbers" onto canonical aliases, and the §11 open question "caption mangling vs the threshold (recall checkable only by hand-audit)" anticipates exactly this class; recovering a split product name is inside the design's intent, and M-V1 ("Real, sourced information about which boards Buildzoid considers safe") makes the direction obvious. What the design did not say is the *mechanism*, and BL-8 correctly identified that the naive mechanism has a trap ("joining any two multi-letter words is exactly what welds `the b650` into `theb650`"), which makes the boundary rule a design-level statement worth recording rather than a plan guess. The V1-vs-V7 tension the dispatch log reports ("V1/V7 pull in opposite directions on recall") is manufactured — M-V7 is about handing the owner three videos rather than thirty, and the ruling itself says so ("V7 is about how many videos reach the owner, not about a matcher").

### new_uncertainties — wording differs

**Reader A:**

BL-16 — artifact of how it was written: one clause naming the text domain would have closed it (the underlying cross-cue question is real, but it reached the ledger as an uncertainty only because the ruling was silent). BL-17 — pure artifact: R1002 asserts measured provenance for data never in the tree; BL-8 recorded only the count and three named failures. Steward-level guesses ("adjacent" separator semantics, the `air us master` sibling, hyphen scope) were absorbed at plan level. The simultaneous double-planning of OD-6 (commit `be1e301` vs the second author, steward-od-6.log) is driver machinery, not the ruling.

**Reader B:**

(1) BL-16 (HIGH, filed by steward): cross-cue splits — "R1002 fixes the rule … but never says what text the rule is applied over, and today `find_mentions` normalizes and scans **one cue at a time**" — an artifact of the writing; the ruling did not look at the scan shape. (2) BL-17 (LOW): "What are BL-8's 52 measured caption variants?" — an artifact: R1002 says "BL-8's measured 52-variant set lands as a fixture" but "the list itself is in no commit, no journal entry and no run record", and BL-17 notes the count does not even add up (49+3 leaves no room for `steel-legend`). (3) Steward-internal defaults, never filed: what "adjacent" means (one steward rated it HIGH: "separated by exactly one space, nothing else"), whether `air us master` joins the observed `air us elite`, ASCII-only hyphen fold — the first is an artifact (the ruling's "adjacent whole tokens" is undefined), the other two genuine plan-level detail. (4) A coordination fact both stewards flagged: OD-7 edits the same matcher, so the plans must be sequential — a consequence of splitting BL-8 and BL-9 into two rulings.

### proportion — wording differs

**Reader A:**

An alias matches across caption-split tokens when the join aligns with token boundaries, and mishearings stay alias-table data — reached in 21 content lines (lines 325–348).

**Reader B:**

Decision in one sentence: an alias matches across caption-split tokens when the match is token-aligned at both ends and at every internal space, never inside a fused token, and hyphens fold to spaces. 25 file lines (325–349); the rule itself is 5 lines of R1002 and the rest is two rejected alternatives and a re-statement of BL-8's evidence.

### quote — wording differs

**Reader A:**

"BL-8's measured 52-variant set lands as a fixture; the named failures must match." — R1002, lines 344–345 (the sentence that could not be obeyed, and spawned BL-17 and OD-16).

**Reader B:**

"A video lost to `toma hawk` is not filtered hard; it is invisible" — Vision statements against, line 331.

## mobo:main:OD-7  (shard m1)

### uncertainty — wording differs

**Reader A:**

BL-9 — "an ITX board's own chipset is invisible" ("Needs a ruling").

**Reader B:**

BL-9 — "an ITX board's own chipset is invisible" ("Measured against a real 33-minute review of the MSI MPG B850I Edge TI: **`B850` matched zero times**"; "the fix is probably explicit `b850i`-style surface forms, or a suffix rule. Needs a ruling.").

### new_uncertainties — wording differs

**Reader A:**

BL-18 — "that title is in no commit, no journal entry and no run record" — artifact of how it was written (regression pinned to an unrecoverable artifact; the board name from BL-9 was the recoverable anchor). The same-file collision with OD-6's plan (matcher and table; "built one after the other, not in parallel", flagged in both steward-od-6 reports) is a genuine consequence of two rulings landing in one module — coordination, not uncertainty.

**Reader B:**

(1) BL-18 (LOW, filed by steward): "What is the real B850I review's title?" — an artifact of the writing: the ruling's regression clause ("the real B850I review's title auto-includes on its chipset") pins a test to a string that "is in no commit, no journal entry and no run record", the same provenance mistake as OD-6's 52-variant fixture. (2) The choice between "surface forms generated from the canonical, or an equivalent suffix-aware rule" is handed to the plan — a genuine, deliberate consequence. (3) Both OD-6 stewards flagged that OD-7 edits the same `compile_matcher` and table, so the two plans "must be built one after the other" — a consequence of ruling BL-8 and BL-9 separately.

### proportion — wording differs

**Reader A:**

A chipset alias also matches its trailing-`i` ITX token, counted as a mention of that chipset — reached in 16 content lines (lines 350–368), the tightest of the shard's requirement-adding rulings.

**Reader B:**

Decision in one sentence: a chipset alias also matches its `<chipset>i` ITX token in titles and bodies, counted as that chipset, with the right-boundary rule otherwise unchanged. 20 file lines (350–369) for a ruling whose substance is one sentence; the Rationale largely re-quotes BL-9's own numbers (33 minutes, zero matches, one-DIMM-per-channel).

### quote — wording differs

**Reader A:**

"which mechanism is the plan's choice, the behaviour is fixed here" — Alternatives considered, line 358 (the altitude discipline stated as doctrine).

**Reader B:**

"which mechanism is the plan's choice, the behaviour is fixed here" — Alternatives considered, line 358.

## mobo:main:OD-8  (shard m1)

### uncertainty — wording differs

**Reader A:**

BL-11 — "the video description is never read, and it is where the chipset actually is" ("Worth weighing against the cost — … fetching them is an extra request per video").

**Reader B:**

BL-11 — "the video description is never read, and it is where the chipset actually is" ("`#AMD #ryzen #MSI #B850 #ITX` — the bare `#B850` that normalizes to `b850`"; "This is a `docs/DESIGN.md` question rather than a plan one … flat playlist extraction does not return descriptions, so fetching them is an extra request per video").

### should_have_asked — verdict differs

**Reader A:**

NO. BL-11 called itself "a `docs/DESIGN.md` question", but the weighing it asked for resolved into a checkable fact, not an owner preference: the ruling read the built system and found the cost premise false — `fetch_caption_track` already runs the full per-video extraction and "the description arrives in it today and is thrown away" (line 378). V2 ("Surfacing videos that are dense in information about *this* problem…") makes the value side answerable — the measured video is found by its description hashtag "and by nothing else the pipeline reads". The ruling also honours the owner's one recorded preference in the area, rejecting the enumeration-widening shape as "the same per-video fetching the owner declined for dates" (line 378, matching grounding M-R25). Nothing left that only the owner could answer.

**Reader B:**

BORDERLINE. It is a genuine design change: M-R1 fixes what the index records and M-R4 fixes the two inclusion signals (title hit, body mentions); adding a third field and a third auto-include reason is not in either, and BL-11 explicitly flagged the cost trade-off against the owner's recorded refusal of per-video fetches (M-R25: "per-video exact dates explicitly rejected (one network call per video to sharpen a preference)"). That is the kind of question an owner might want. On the other side, the deciding fact was found by ordinary engineering inspection, not by vision: "`fetch_caption_track` already runs a full per-video extraction, and the description arrives in it today and is thrown away." Once the cost premise is false, M-V2 ("Surfacing videos that are dense in information about *this* problem") settles the direction and M-R25's objection does not apply. The ruling did what the preamble asks and the answer was reachable without the owner; it just also changes the owner's R1/R4 contract, which is why it is not a clean NO.

### new_uncertainties — wording differs

**Reader A:**

(none) visible in the corpus. The R1004 requirement text closes its own edges in place.

**Reader B:**

None filed in the backlog. Two the ruling quietly leaves: (a) whether description text is matched with the R1002/R1003 matcher rules or the literal table — R1004 says only "a normalized alias hit"; likely a genuine consequence of three matcher rulings landing at once rather than an artifact; (b) the description is a new field the index (M-R1) must carry and M-R23 must keep byte-identical for — the ruling names the inclusion reason as the observable but not the index-schema change, a minor artifact of wording. Neither is evidenced as having cost a later agent anything.

### proportion — wording differs

**Reader A:**

The fetch stage records the description it already retrieves, and a normalized alias hit there auto-includes like a title hit — reached in 20 content lines (lines 370–392).

**Reader B:**

Decision in one sentence: the fetch stage records each video's description from the extraction it already performs, and a normalized alias hit there auto-includes the video like a title hit, under its own recorded inclusion reason. 24 file lines (370–393); the decision is stated in the heading and the cost finding in one clause, with the rest spent rejecting two alternatives and walking edge cases — the edge-case prose is the part that earns its length.

### quote — wording differs

**Reader A:**

"in the built system that premise is false" — Rationale, line 379 (the ruling's distinctive move: the evidence itself was re-verified against the code).

**Reader B:**

"BL-11 weighed this as "an extra request per video"; in the built system that premise is false." — Rationale, line 380.

## mobo:main:OD-9  (shard m2)

### uncertainty — wording differs

**Reader A:**

BL-7 — "`corpus-and-checkpoint` slice 5 — a missing index makes the projection understate itself silently."

**Reader B:**

BL-7 — "a missing index makes the projection understate itself silently ... A cost projection the owner spends against should probably refuse rather than under-report."

### should_have_asked — verdict differs

**Reader A:**

BORDERLINE. The substance was reachable by ordinary
  engineering judgement, and the filer reached it: BL-7 itself proposes "A cost
  projection the owner spends against should probably refuse rather than
  under-report" (mobo-BACKLOG.md lines 117–122). M-R7 ("Before any model call,
  print a cost projection …; STOP; continuing requires an explicit separate
  command") makes the projection load-bearing, from which refusal on a missing
  input follows. What keeps this off a flat NO: the built behaviour was a
  plan-gap guess ("Neither plan nor contract said what to do"), the repo's
  plan-fidelity rule forbids a builder changing shipped behaviour without a
  ruling, and there was a real alternative set (forgiving zero / warn-and-print
  / refuse) on the one number the checkpoint exists to make trustworthy.

**Reader B:**

NO. BL-7 already contained the answer ("should probably refuse"), and it is reachable by ordinary engineering judgement once M-R7 is read: "Before any model call, print a cost projection ... STOP; continuing requires an explicit separate command" — a number that is the owner's stop point cannot silently read 0 for an absent input. No vision sentence was needed; the ruling's own author conceded in the dispatch log (oracle-20260818225129.log, "On the vision") that "OD-4 and OD-9 both stretched V3's 'not being stupid' sentence". The ruling was needed only because the built code had chosen the forgiving way and the item sat in the plan-rework queue.

### new_uncertainties — wording differs

**Reader A:**

None filed — no BL item cites OD-9. One latent seam:
  R1005 generalizes from BL-7's single case (`estimate` with a missing index)
  to "A pipeline stage whose upstream artifact is missing refuses to run",
  which could raise what counts as an upstream artifact per stage; nothing
  downstream surfaced it. That widening is a writing choice (evidence covered
  one stage), not a consequence of the refusal decision itself.

**Reader B:**

None filed against it in the backlog. Note that R1005 generalises from BL-7's single case (`estimate` with no index) to "A pipeline stage whose upstream artifact is missing" — every stage. That widening is a consequence of how the requirement was written, not of BL-7's evidence; it invited no filed item, but it is scope the evidence did not measure.

### proportion — wording differs

**Reader A:**

`estimate` (and any stage whose upstream artifact is missing)
  refuses to run, naming the absent artifact, instead of printing a projection
  built on silent zeros — reached in 16 lines (394–409).

**Reader B:**

A projection with a missing input refuses, naming the missing stage, instead of printing zeros as counts. Sixteen lines (394–409); the decision is already in the heading and is reached by line 402 ("Refuse, naming the missing stage — chosen"), nine lines in.

### quote — wording differs

**Reader A:**

"absence and emptiness are different facts and must read
  differently" — Rationale, line 403.

**Reader B:**

"absence and emptiness are different facts and must read differently" — corpus/mobo-DESIGN.oracle.md line 403.

## mobo:main:OD-10  (shard m2)

### uncertainty — wording differs

**Reader A:**

BL-5 — "`corpus-and-checkpoint` slice 3 — the slice's stated deliverable cannot be reached from the command line, and the plan contradicts itself."

**Reader B:**

BL-5 — "the slice's stated deliverable cannot be reached from the command line, and the plan contradicts itself ... `uv run find-best-mobo aliases --check` ... `error: unrecognized arguments: --check`."

### new_uncertainties — wording differs

**Reader A:**

BL-19 (filed by the OD-10 steward, LOW, proceeded on
  default): whose `--help` prints after a subcommand name — "the rule and the
  shipped behaviour disagree on exactly this argument." A genuine consequence
  of the forwarding mechanism, but sharpened into a contradiction by the
  ruling's wording: R1006 promises every flag a subcommand *documents* is
  reachable and that the dispatcher forwards what it "does not recognise",
  without noticing `-h/--help` is the one token argparse makes the top level
  recognise. Partly an artifact of how it was written.

**Reader B:**

BL-19 — whether `--help` after a subcommand is forwarded. Partly a genuine consequence of the decision (once the dispatcher forwards, argparse's auto-registered `-h/--help` is the one token it still consumes before dispatch), and partly an artifact of R1006's wording: "Every flag a subcommand documents is reachable" and "forwards arguments it does not recognise" disagree on exactly the token the top-level parser does recognise. BL-19 says this outright: "the rule and the shipped behaviour disagree on exactly this argument."

### proportion — wording differs

**Reader A:**

The top-level dispatcher forwards arguments it does not
  recognise to the invoked subcommand, making every documented flag reachable
  without a central table — reached in 17 lines (411–427).

**Reader B:**

The top-level dispatcher forwards arguments it does not recognise to the subcommand, which owns their parsing. Seventeen lines (411–427); decided by line 419 ("Forward unrecognised arguments to the subcommand — chosen"), nine lines in.

### quote — wording differs

**Reader A:**

"keeps the design decision that caused it … while removing what it
  accidentally forbade" — Rationale, line 420.

**Reader B:**

"CLI mechanics are below the vision's altitude" — corpus/mobo-DESIGN.oracle.md line 418.

## mobo:main:OD-11  (shard m2)

### uncertainty — wording differs

**Reader A:**

BL-4 — "the alias table is filed under a gitignored path"; BL-6 — "the plan does not say where the alias table is loaded from."

**Reader B:**

BL-4 — "the alias table is filed under a gitignored path ... it belongs outside `data/`"; BL-6 — "the plan does not say where the alias table is loaded from ... Worth stating."

### new_uncertainties — wording differs

**Reader A:**

None filed citing OD-11. Steward logs record a
  managed coordination hazard, not an uncertainty: moving the table moves the
  `SHIPPED_TABLE` constant the `caption-split-aliases` fixture uses, so
  whichever plan lands second rebases (manual-20260819 steward-od-6.log,
  lines 401, 431) — a genuine consequence of the decision, correctly handled
  as sequencing.

**Reader B:**

None filed. The steward-od-6 logs (manual-20260819 and 20260820T102917Z) note only a coordination cost: OD-11 "moves `data/aliases.toml` to the repository root, which moves the `SHIPPED_TABLE` constant this plan's fixture uses" — a genuine consequence of the decision, handled as rebase order, not a new question.

### proportion — wording differs

**Reader A:**

The alias table becomes a git-tracked hand-authored input at
  a configured path, default repository root, retiring the `git add -f`
  exception — reached in 17 lines (429–445).

**Reader B:**

The alias table becomes a git-tracked input at a configured path, defaulting to `aliases.toml` at the repo root, and the `git add -f` exception is retired. Seventeen lines (429–445); decided by line 437 ("A tracked path at the repository root, named by configuration — chosen"), nine lines in.

### quote — wording differs

**Reader A:**

"One requirement fixes both: a tracked home, and one authoritative
  way to find it." — Rationale, line 438.

**Reader B:**

"the table is owner-editable input, not code" — corpus/mobo-DESIGN.oracle.md line 437.

## mobo:main:OD-12  (shard m2)

### uncertainty — wording differs

**Reader A:**

BL-3 — "the plan does not say which module a type lives in."

**Reader B:**

BL-3 — "the plan does not say which module a type lives in. The shared contract had to assign them, and got `FetchFailure` wrong: placing it in `transcripts.py` is circular."

### resolved — verdict differs

**Reader A:**

DID. No requirement added; the ruling directs the next
  revision of `corpus-and-checkpoint` (and "every future plan's Signatures
  block") to state each shared type's module, ratifies `FetchFailure` in
  `ledger.py`, and retires the re-export shim. Downstream agents acted on it
  without waiting for the owner-gated revision: the second OD-6 steward folded
  "OD-12 compliance — the Signatures blocks now name the module of every
  shared type" into its plan (manual-20260819 steward-od-6.log, line 416), and
  the re-cut plan states modules "per OD-12" (same log, line 241).

**Reader B:**

PARTIALLY. It settles the convention (every plan's Signatures block names the module of each shared type and exception) and later stewards did follow it — the 2026-08-19 steward-od-6 log records folding in "OD-12 compliance — the Signatures blocks now name the module of every shared type". But the concrete act it orders — "The next revision of `docs/plans/corpus-and-checkpoint.md`" ratifying `ledger.py` and retiring the shim — is on a `CODEOWNERS`-owned plan; the 20260820T102917Z steward-od-6 log says that plan "is `CODEOWNERS`-owned and revised on its own pull request; OD-12 already commissions such a revision". No agent can carry out what OD-12 commissions, so the shim and the stale plan text remain until the owner acts.

### new_uncertainties — wording differs

**Reader A:**

None. The careful non-ruling on BL-2 ("outside this
  run's scope … can ride in the same revision when it is ruled", line 463)
  avoids inviting one.

**Reader B:**

None with an id. The ruling names BL-2 as "outside this run's scope" and says it "can ride in the same revision when it is ruled"; that is an artifact of scoping, not a consequence of the decision. Two later steward logs report the same owner-owned revision accumulating further stale Signatures entries (`alias_pattern`, `itx_forms`, `Selection`/`ThresholdReport` fields), which is a consequence of OD-12 directing corrections into a document agents cannot edit.

### proportion — wording differs

**Reader A:**

Plans' Signatures blocks must name the module of every
  shared type and exception, ratifying `FetchFailure`'s home in `ledger.py`,
  with no requirement added — reached in 17 lines (447–463).

**Reader B:**

A plan's Signatures block must state the module of every shared type and exception, ratifying `FetchFailure` in `ledger.py`. Seventeen lines (447–463); decided by line 455 ("The plan's Signatures block states the module of every shared type and exception — chosen"), nine lines in.

### quote — wording differs

**Reader A:**

"Two blind authors can agree on behaviour while disagreeing on
  placement" — Rationale, line 456.

**Reader B:**

"plan hygiene is process, below the vision's altitude" — corpus/mobo-DESIGN.oracle.md line 454.

## mobo:main:OD-13  (shard m2)

### uncertainty — wording differs

**Reader A:**

BL-14 — "Does the merged plan `capped-whole-transcript-path` still stand now that the owner's 2026-08-19 ruling … overrules OD-5's cap and amends R5/R28 …?" (BL-13 also cited).

**Reader B:**

BL-14 — "Does the merged plan `capped-whole-transcript-path` still stand now that the owner's 2026-08-19 ruling (`docs/DECISIONS.md`) overrules OD-5's cap and amends R5/R28 ...? Proposed default: supersede OD-5/R1001 ... mark the plan partly wrong, and have the steward re-cut it" (also cites BL-13).

### should_have_asked — verdict differs

**Reader A:**

YES. The core answer was already in the design doc —
  grounding M-R28: the whole-transcript path is "NOT capped — supersedes R1001
  (DESIGN.oracle.md OD-5) by owner's 2026-08-19 ruling" — but the escalation
  was still warranted, because only this ledger can retire R1001 (nothing else
  writes there; the design saying so leaves `coverage.sh` unioning a
  contradicted requirement), and BL-14's real question — whether a merged plan
  implementing the reversed behaviour still stands — is answered nowhere in
  the design. The owner filed the item themselves and marked it HIGH; without
  the ruling the driver builds `EXCERPTS_OVER_CAP` unattended with every check
  green.

**Reader B:**

BORDERLINE. The substantive answer was already in the design doc: M-R28 — "NOT capped — supersedes R1001 (OD-5) by owner's 2026-08-19 ruling; oversize transcripts delivered across sequential bundles" — and M-R5's transitive clustering. The owner had answered before filing; BL-14 was "filed by: owner (recorded from chat by the postmortem session)" with the default spelled out. What the design could not do is retire R1001 inside the oracle ledger, the one place an oracle-added requirement is superseded (preamble: "superseded rather than revised"; the reviewer: "the oracle ledger itself (the only place that may retire an oracle-added requirement) had not yet recorded that supersession"). So an entry was mechanically necessary even though no judgement was open.

### new_uncertainties — wording differs

**Reader A:**

Three, the most of any ruling in this shard, all
  filed by downstream stewards: BL-20 (the driver will eventually commission
  the owner-owned superseded slice — a genuine consequence of the ruling
  correctly refusing to touch a CODEOWNERS plan, leaving "never build it"
  nobody's job to enforce); BL-21 (a superseded id is uncoverable —
  `coverage.sh` never reads "Requirements superseded", so R1001 reads NOT
  PLANNED forever); BL-22 (measured: the driver livelocked dispatching a
  steward for OD-5 every cycle). All three are genuine consequences of
  performing the repo's first supersession through toolchain holes, not
  artifacts of the ruling's wording — though BL-21/22 were partly foreseeable
  from a fact the ruling itself argued from ("`coverage.sh` unions them", line
  473): it cited the union to justify recording the supersession without
  noticing the same script cannot see supersessions. The fixes live in
  owner-gated gate paths either way.

**Reader B:**

BL-20, BL-21, BL-22 — all "filed by: steward (OD-13 plan `capped-whole-transcript-path`)" or the OD-5 steward. BL-20 (the driver will eventually commission the owner's superseded `whole-transcript-threshold` slice 1) is a genuine consequence of the decision leaving that plan "the owner's to revise; nothing here changes that" (line 492–493) with no enforcement of "never build it". BL-21 (a superseded id is uncoverable; `coverage.sh` reports `R1001 NOT PLANNED` forever) and BL-22 (the driver livelocks dispatching a steward for OD-5) are genuine consequences of this being the ledger's first use of `Requirements superseded:` against tooling that never reads that field — consequences of the decision's mechanism, not artifacts of its wording; the ruling could not have avoided them short of not superseding, which is the incoherence it correctly refused.

### proportion — wording differs

**Reader A:**

R1001's cap on the whole-transcript path is retired per the
  owner's amended R28, with R1008 preserving per-path checkpoint observability
  and the merged capped plan marked partly wrong — reached in 29 lines
  (465–493), proportionate to the shard's only supersession of a landed
  requirement.

**Reader B:**

R1001's cap is superseded; the whole-transcript path is uncapped with over-cap transcripts spanning sequential bundles, R1008 keeps the routing observable, and the merged capped plan must be re-cut. Twenty-nine lines (465–493); the decision is in the heading, and the vision weighing plus three rejected alternatives take until line 474 to restate it.

### quote — wording differs

**Reader A:**

"OD-5's two grounds are both gone." — Rationale, line 474.

**Reader B:**

"OD-5's two grounds are both gone." — corpus/mobo-DESIGN.oracle.md line 474.

## mobo:main:OD-14  (shard m2)

### uncertainty — wording differs

**Reader A:**

BL-15 — "The zero-duration warning cries wolf on every real run" (ESC-21 cited as supporting evidence).

**Reader B:**

BL-15 — "The zero-duration warning cries wolf on every real run ... Judge on evidence, not on count ... Keep the loud banner for the real case and make the ordinary case a count" (also cites ESC-21).

### new_uncertainties — wording differs

**Reader A:**

None filed citing OD-14. Whether the flat listing
  carries a Shorts marker is explicitly delegated to the plan ("a mechanism
  question for the plan", line 503) — a contained delegation, not an invited
  uncertainty.

**Reader B:**

None filed. BL-15's direction 2 (classify from a listing Shorts marker) is deliberately left to the plan ("a mechanism question for the plan"); that is a scoped delegation, not an uncertainty generated.

### proportion — wording differs

**Reader A:**

The loud warning fires only for a dated-but-durationless
  entry — the real silent-drop shape — while the dateless-durationless Shorts
  shape becomes a one-line expected count — reached in 25 lines (495–519).

**Reader B:**

The zero-duration banner fires only for an entry with a real date and no duration; the dateless-and-durationless Shorts shape prints as a one-line expected count. Twenty-five lines (495–519); the decision is in the heading and is restated at line 503 ("Judge each entry on its own evidence — chosen, BL-15's directions 1 and 3 together"), nine lines in.

### quote — wording differs

**Reader A:**

"The check that exists to catch a silent drop currently
  guarantees one goes unnoticed" — Rationale, line 504.

**Reader B:**

"BL-15 had no natural statement to lean on." — postmortem/imported/docs/runs/20260820T085531Z/workers/oracle-20260820085541.log, "On the vision" section.

## mobo:main:OD-15  (shard m2)

### uncertainty — wording differs

**Reader A:**

BL-16 — "Does R1002 (OD-6) have to recover an alias split across a cue boundary … or only a split inside one cue's text?"

**Reader B:**

BL-16 — "Does R1002 (OD-6) have to recover an alias split across a **cue boundary** ... or only a split inside one cue's text? ... Proposed default: **no cross-cue joining** ... **HIGH**" (also cites BL-8).

### should_have_asked — verdict differs

**Reader A:**

YES — the shard's paradigm warranted escalation.
  OD-6/R1002 "never says what text the rule is applied over"; no design or
  vision statement decides the binary (the ruling says so in terms, line 527);
  the measured evidence (BL-8's three failures, all within-cue) does not
  settle it; and the two answers produce structurally different plans plus an
  unforced timestamp semantics that R5's excerpt windows and R14/V11's
  timestamped links are built on — expensive to reverse. The warrant was
  independently established three times: PR #85 was blocked for self-ruling
  exactly this question, two manual-20260819 steward reports flagged it as "a
  second decision — not a steward's to take" / "deserves a `BL-<n>`", and the
  0820 steward stopped its dispatch to file BL-16 as HIGH (steward-od-6.log,
  20260820T085531Z, lines 19–21).

**Reader B:**

BORDERLINE. The default was obvious engineering and had already been taken twice: the 2026-08-19 steward draft ("A name split across two subtitle lines is left unfixed") and the 2026-08-20 steward's proposed default. Neither the design nor the vision decides it — M-R3 says only "Normalize caption text", M-R5 that windows are cut from mention positions. But the alternative changes the `start_seconds` every excerpt window (M-R5) and every timestamped link (M-R14, M-V11 "Every claim carries a video and a timestamp") is built from, which the process classes HIGH and forbids a steward to rule (the steward log: "HIGH-risk under the planning rule, which means I may not rule on it"). The escalation was mandated by risk class, and the question was real, even though its answer was never in doubt.

### new_uncertainties — wording differs

**Reader A:**

None filed. The ruling deliberately converts its own
  residual risk into a future evidence channel instead of an uncertainty: the
  counter makes "the residue is small" a per-run measurement, "so if V1 is in
  fact being shortchanged, the evidence to say so arrives by design instead of
  never" (line 528) — a genuine consequence, intended. Two mechanism choices
  are handed to the plan (what text the counter joins; where the count is
  carried), which the steward recorded as derivations, not uncertainties.

**Reader B:**

None generated by the scoping itself. The counter (R1010's second half) is new plan work the ruling admits "the plan gains"; the steward absorbed it as a slice, not a filing. BL-17 was filed from the OD-6/OD-15 plan but is about BL-8's lost variant list — a consequence of R1002/OD-6, not of this ruling. The oracle log notes the draft's "three LOW uncertainties were not commissioned and carry no BL ids" — an artifact of scoping, not of this decision.

### proportion — wording differs

**Reader A:**

R1002's token-join rule applies only within one cue's
  normalized text, and a match existing only across adjacent cues is counted
  per run but never emitted — reached in 27 lines (521–547), most of it one
  dense four-option Alternatives paragraph that is genuinely load-bearing for
  a HIGH binary fixing timestamp semantics.

**Reader B:**

Alias joining applies within one cue only, and cross-cue candidate matches are counted per run but never emitted. Twenty-seven lines (521–547), each field long; the choice appears at the end of a four-item Alternatives list on line 529, and the Rationale (530) restates the reversal-cost argument again.

### quote — wording differs

**Reader A:**

"plausible and measured are different states of evidence" —
  Rationale, line 530.

**Reader B:**

"plausible and measured are different states of evidence" — corpus/mobo-DESIGN.oracle.md line 530.

## mobo:main:OD-16  (shard m2)

### uncertainty — wording differs

**Reader A:**

BL-17 — "What are BL-8's 52 measured caption variants?"

**Reader B:**

BL-17 — "What are BL-8's 52 measured caption variants? ... the list itself is in no commit, no journal entry and no run record ... Proposed default: reconstruct 52 variants ... state inside the fixture that it is a reconstruction ... **LOW**" (also cites BL-8).

### should_have_asked — verdict differs

**Reader A:**

BORDERLINE. The fixture-content half was reachable —
  BL-17's LOW default (labelled reconstruction, named failures verbatim,
  reject set, declared provenance) is what the ruling ratifies, the steward
  had already proceeded on it so no work waited, and AGENTS.md's honesty rule
  plus V12 ("silence must read as silence") point there by ordinary
  judgement. But a residue genuinely needed the ledger: R1002's own sentence
  — "BL-8's measured 52-variant set lands as a fixture" — demands a lost
  artifact and cannot be satisfied as written, and no plan may quietly
  redefine a landed requirement's words; ruling what discharges that sentence
  was the oracle's alone. Worth noting the risk class drifted en route: the
  manual-20260819 stewards rated this same question HIGH ("it is the fixture
  the blind test author writes assertions from"), the final steward filed it
  LOW.

**Reader B:**

NO. BL-17 was LOW; the steward "proceeded on the default" and filed it as a record for next-cycle review, so no work waited on it. The answer was ordinary engineering plus the repo's honesty rule, and every earlier steward attempt had already reached it (manual-20260819 steward-od-6 log: "The 52-variant set is reconstructed, not recovered ... says so in the fixture itself"). Nothing in grounding.md decides fixture content; the V12 reading ("Silence has to read as silence") applied "one level down" is the oracle's own analogy, not a vision statement about fixtures. The ruling itself concedes the plan "already satisfies every point above" and is "ratifying it".

### new_uncertainties — wording differs

**Reader A:**

None filed citing OD-16, and its provenance rule was
  immediately reused as precedent (BL-18 applies "the provenance rule OD-16
  already set"; OD-17 applies it "one level down exactly as in OD-16"). One
  latent item, flagged by the reviewer and left unfiled: with "Requirements
  superseded: (none)", OD-16 "materially reinterprets R1002's closing clause …
  from a claim of measured provenance to a labelled reconstruction"
  (docs-oracle-20260820104007 reply.txt, line 11) — R1002's text now means
  something its words do not say, discoverable only by reading OD-16. That is
  an artifact of the ruling's bookkeeping choice, not of the decision's
  substance.

**Reader B:**

None with an id; BL-18 cites OD-16's rule but arose from OD-7's plan, not from this ruling. The reviewer's non-blocking observation (reply.txt for docs-oracle-20260820104007) is the one loose end the ruling invited: with "Requirements superseded: (none)" it "materially reinterprets R1002's closing clause ('BL-8's measured 52-variant set lands as a fixture') from a claim of measured provenance to a labelled reconstruction" — an artifact of how the ruling was written (no supersession, no requirement) rather than a consequence of the decision, and it was left for "the owner's eyes".

### proportion — wording differs

**Reader A:**

R1002's variant fixture lands as a self-declared
  reconstruction — named failures verbatim, failing-today marks demonstrated
  or labelled unverified, reject set and size floor required, the number 52
  carrying no evidentiary weight — reached in 39 lines (549–587), the shard's
  longest ruling for its smallest object (a LOW test-fixture question),
  partly redeemed by the provenance rule becoming immediate precedent for
  OD-17 and BL-18.

**Reader B:**

R1002's variant fixture lands as a labelled reconstruction under five provenance constraints, and BL-8's original list is recorded as unrecoverable. Thirty-nine lines (549–587), the longest ruling in the shard, for a LOW fixture question whose default the ruling ratifies unchanged ("no re-cut and no new requirement"); the choice is stated at the end of Alternatives on line 557.

### quote — wording differs

**Reader A:**

"reconstruction wearing measured provenance" — Vision statements
  against, line 556.

**Reader B:**

"The number 52 carries no evidentiary weight anywhere in the suite." — corpus/mobo-DESIGN.oracle.md line 580.

## mobo:main:OD-17  (shard m3)

### uncertainty — wording differs

**Reader A:**

BL-18 — "What is the real B850I review's title?" (LOW; filed by the OD-7 steward, which proceeded on its default; BL-9 is the underlying measurement)

**Reader B:**

BL-18 — "What is the real B850I review's title? R1003 (OD-7) names the regression as 'the real B850I review's title auto-includes on its chipset', and that title is in no commit, no journal entry or no run record." (LOW; steward proceeded on the default). BL-9 cited as the underlying measurement.

### new_uncertainties — wording differs

**Reader A:**

None filed or invited by the ruling text; the recover-the-title-later path is closed off as supersession-with-logged-evidence, never a silent swap. Outside the ledger, the worker log (oracle-20260820110210.log) flags an id-less vision gap for the owner — the durable-evidence section does not require committing a measurement's inputs, the root cause of both BL-17 and BL-18 ("The log has now pointed at this twice") — a genuine consequence of the recurring evidence-loss pattern, not an artifact of this ruling's wording.

**Reader B:**

None filed. The ruling invites one future supersession — "A future agent that does recover the measured title has logged evidence for superseding this decision — file it, never swap it in silently" (line 597) — a genuine consequence of choosing a reconstruction over a fetch. The worker log (oracle-20260820110210.log) separately proposes a vision edit ("a measurement cited as evidence commits its inputs alongside its conclusions") because BL-17 and BL-18 share a cause (`data/index.jsonl` gitignored); that lives in the log/handoff, not the ruling, and is an observation about the process rather than a consequence of this decision.

### proportion — wording differs

**Reader A:**

The R1003 regression title is a labelled reconstruction — BL-9's board name verbatim, nothing asserted on the invented wording, demonstrability preserved. 43 lines (589–631) — heavy for ratifying a LOW default, but roughly half is the two genuinely new constraints (the separator inference; the `msi` vendor-hit trap), not restatement.

**Reader B:**

The regression test uses a labelled reconstructed title carrying BL-9's board name verbatim, asserts nothing on the invented wording, and must be shown red-then-green against a table the title does not otherwise hit. 44 lines (oracle doc lines 589–632).

### quote — wording differs

**Reader A:**

"The reconstruction therefore reproduces BL-9's measured zero-`B850` property and nothing more" — Rationale, line 598.

**Reader B:**

"reproduces BL-9's measured zero-`B850` property and nothing more" — Rationale, line 598.

## mobo:main:OD-18  (shard m3)

### uncertainty — wording differs

**Reader A:**

BL-19 — "When `--help` follows a subcommand — `find-best-mobo aliases --help` — whose help prints, the subcommand's or the dispatcher's?" (LOW; filed by the OD-10 steward, which proceeded on the forward-it default)

**Reader B:**

BL-19 — "When `--help` follows a subcommand — `find-best-mobo aliases --help` — whose help prints, the subcommand's or the dispatcher's?" (LOW; steward proceeded on the default "forward it"). BL-5 cited as the originating rework item.

### new_uncertainties — wording differs

**Reader A:**

None generated or invited. The sequencing constraint it repeats (never built in parallel with `refuse-on-missing-artifact`) predates the ruling, from the plan.

**Reader B:**

None filed and none invited. The sequencing note (not built in parallel with `refuse-on-missing-artifact`) restates what steward-od-10.log already recorded; it is a consequence of the two plans sharing modules, not of this ruling.

### proportion — wording differs

**Reader A:**

`--help` after a subcommand is forwarded, so the subcommand's help prints. 20 lines (633–652) — the most proportionate ruling in the shard; the reviewer (docs-oracle-20260820120730 reply.txt) passed it with no findings.

**Reader B:**

`--help` after a subcommand is forwarded so the subcommand's help prints, while top-level help and bare invocation are unchanged. 21 lines (oracle doc lines 633–653) — the shortest ruling in the shard, and proportionate to a one-branch change in `cli.py`.

## mobo:main:OD-19  (shard m3)

### uncertainty — wording differs

**Reader A:**

BL-20 — "The driver will eventually commission a superseded plan slice" (Proposed; filed by the OD-13 steward; BL-14 supporting)

**Reader B:**

BL-20 — "The driver will eventually commission a superseded plan slice … `deliver-phase.sh` walks every `docs/plans/**/*.md` … so once the plans ahead of it are built the driver reaches this one and commissions the superseded slice" (filed under Proposed by steward-od-13, not as an uncertainty; "nothing an agent may write does [close it], which is why this is filed rather than fixed"). BL-14 cited as the underlying owner ruling.

### should_have_asked — verdict differs

**Reader A:**

YES. The routing behaviour itself was already decided (owner's amended R5/R28, R1000, R1008, OD-13 — the ruling's own against-field says so), but the filed question — how "never build it" survives once the handoffs carrying it expire — was answered nowhere: the plan is CODEOWNERS-held so no agent can close it, `deliver-phase.sh` reads no handoff, and BL-20's own finding is "nothing an agent may write does" close it. A durable design-layer prohibition is the one oracle-writable mitigation, and no design or vision text supplied it.

**Reader B:**

BORDERLINE. The design question — is slice 1 of `whole-transcript-threshold` superseded? — was already answered on the default branch before this ruling: the owner's amended R5/R28 (grounding M-R5, M-R28: "NOT capped — supersedes R1001"), R1000 (OD-4) and R1008 (OD-13), and OD-13's own Downstream note ("`docs/plans/whole-transcript-threshold.md` remains the owner's to revise"). What BL-20 actually needs is an owner edit to a `CODEOWNERS`-held plan, which no oracle ruling can supply, and BL-20 says so. So escalation to the oracle could not resolve the filing; what it could do — and did — is make the eventual dispatch harmless by putting the prohibition in a durable place. The filer's own routing (Proposed, for the owner) was right; the oracle's uptake was defensible as a durability measure, not as a decision the evidence demanded.

### resolved — verdict differs

**Reader A:**

DID, within oracle-writable space. A dispatched orchestrator now has an unambiguous conduct rule (open no pull request, report this decision, stop), and the owner's three closing options are laid out with an honest timing nuance (`status: merged` is honest only after `feat/capped-whole-transcript-path` merges). The residue — the closing edit — is inherent to ownership, not a restatement. One enforcement point is aspirational rather than mechanical: "the review gate should block it citing this decision" relies on future reviewers reading the ledger, not on any check.

**Reader B:**

PARTIALLY. For a dispatched orchestrator the ruling is fully actionable: "open no pull request, report this decision, and stop" (line 669–670). But the question BL-20 poses — that the driver will keep commissioning the slice — is not settled and the ruling says so: the three closing edits are "the owner's" (line 673), with a timing nuance on `status: merged`. The ruling itself frames this as "makes the inevitable dispatch harmless rather than pretending to prevent it" (line 663).

### new_uncertainties — wording differs

**Reader A:**

None filed. The ruling leaves the hazard armed-but-harmless by design; OD-21's priority item 3 later re-points at it (fixing the livelock re-arms BL-20's hazard) — a genuine consequence of the interlocking holes, not of this ruling's wording.

**Reader B:**

None filed. It invites the owner's closing edit (genuine consequence of the plan being owner-owned, already BL-20's ask). Two later filings touch it: BL-22 notes that fixing the livelock "re-arms BL-20's hazard … and OD-19's prohibition is what has to hold at that moment", and OD-21 item 3 repeats this — a genuine consequence of the driver's design, not an artifact of how OD-19 was written.

### proportion — wording differs

**Reader A:**

Slice 1 of `whole-transcript-threshold` must not be built; the prohibition is design-layer text and the closing edit is the owner's. 31 lines (654–684).

**Reader B:**

Slice 1 of `whole-transcript-threshold` is superseded and must not be built; a dispatched orchestrator opens no PR and stops; closing the plan is the owner's edit. 32 lines (oracle doc lines 654–685), of which roughly a third re-verifies BL-20 against the tree and restates the three-way supersession already recorded in OD-13.

## mobo:main:OD-20  (shard m3)

### uncertainty — wording differs

**Reader A:**

BL-21 — "A superseded requirement id is uncoverable, and coverage says NOT PLANNED forever" (Proposed; filed by the OD-13 steward; BL-14 supporting)

**Reader B:**

BL-21 — "A superseded requirement id is uncoverable, and coverage says NOT PLANNED forever … `coverage.sh` reports `R1001 NOT PLANNED` and exits 1 from now on, and `AGENTS.md`'s definition of done … can never be satisfied again" (filed under Proposed by steward-od-13; all three directions "live in `.github/scripts/`, a gate path"). BL-14 cited as the owner ruling behind the supersession.

### should_have_asked — verdict differs

**Reader A:**

YES. Half the ruling is ordinary judgement — not claiming a superseded id in `covers:` follows from the repo's honesty rules, and BL-21 already names the over-claim as the harm — but the load-bearing half existed in no text: what "every requirement of the design … covered" quantifies over once supersession exists, and how anything that branches on a permanently-red `coverage.sh` reads it. The DESIGN.oracle.md preamble's supersession lifecycle implies the answer, but the red check needed a ruled reading before any agent could lawfully proceed past it.

**Reader B:**

BORDERLINE. The semantic half was already on the default branch: the preamble's own lifecycle ("Append-only, and superseded rather than revised … write a new decision that names the old id and says what replaced it") and OD-13's "R1001 is superseded, that plan is partly wrong and must not be built as merged" together already mean no plan may claim R1001 — steward-od-5.log shows a steward reaching "none may be" from OD-13 alone, then citing OD-20 as confirmation. The mechanical half (a gate exiting 1 forever) is real and recurring, but it lives in an owner-owned script the oracle cannot touch, which BL-21 states up front. Grounding offers no mobo vision statement about coverage reports; the ruling correctly uses the no-vision class. Escalation bought a citable statement of the reading and a recommended script shape, not an answer that was otherwise unavailable.

### resolved — verdict differs

**Reader A:**

DID, for the question filed — semantics settled (superseded ids are design history; an exit 1 whose only gaps are superseded ids reads as "no gap"; no plan may claim one), a pairing rule bound on the ledger itself, and the script fix recorded for the owner. Demonstrated actionable the same day: steward-od-5.log shows the OD-5 steward stopping correctly by citing exactly this ruling. The mechanical reader it could not reach — `deliver-phase.sh` consumes `coverage.sh`'s gap list, not prose — livelocked hours later (BL-22), so the resolution held only for agents that read the ledger; the ruling itself acknowledges that limit ("until the script learns supersession").

**Reader B:**

PARTIALLY. Settled: a superseded id is design history; no plan may name it in `covers:`; no planning is commissioned for it; the ledger's pairing rule ("every superseding requirement's text names the id it retires", line 698). Not settled, and by the ruling's own admission not settleable here: `coverage.sh` still exits 1. The instruction that such an exit "is read as 'no gap', citing this decision, by anything that branches on it" (line 695) is addressed to a shell script that reads no ledger — `deliver-phase.sh` step 4 branches on the gap list mechanically — so the part of the ruling that would have prevented the livelock could not be followed by the thing that needed to follow it. BL-22 was measured on the very next driver cycle.

### new_uncertainties — wording differs

**Reader A:**

BL-22 (→ OD-21) — a genuine consequence of the hole OD-20 could not close rather than of its wording: the ruling forbade the one cheap agent-writable green (a false `covers:`) and could not touch the owner-owned script, leaving the dispatch path to fail measurably. Predictable in kind — BL-22 itself calls it "BL-21's hole reaching a third path" — though the dispatch mechanics sat in a script this ruling had no evidence in front of it about.

**Reader B:**

BL-22 ("R1001's false gap livelocks the driver on a steward for OD-5"). Genuine consequence of the unfixable gate rather than of this ruling's choice — the livelock exists whatever the oracle wrote — but partly an artifact of how OD-20 was written: it assumed "anything that branches on it" could adopt a reading, when the only thing that branches on it is a script. Also invited: the owner/template `coverage.sh` fix (genuine consequence, carried forward as OD-21's priority 1).

### proportion — wording differs

**Reader A:**

A superseded requirement id is design history — R1001's coverage gap is false and no plan may claim it. 30 lines (686–715).

**Reader B:**

A superseded requirement id is design history; its coverage gap is false; no plan may claim it and no planning is commissioned for it. 31 lines (oracle doc lines 686–716).

## mobo:main:OD-21  (shard m3)

### uncertainty — wording differs

**Reader A:**

BL-22 — "R1001's false gap livelocks the driver on a steward for OD-5" (Proposed; filed by the steward dispatched for OD-5, which wrote no plan; BL-21 supporting)

**Reader B:**

BL-22 — "the driver dispatched a steward for **OD-5** — a decision OD-13 superseded in full — and that steward wrote no plan … the driver emits `PHASE=STEWARD ODS=OD-5` on every cycle and can never reach orchestration, milestone planning or acceptance again" (filed under Proposed by the OD-5 steward). BL-21 cited as supporting evidence.

### should_have_asked — verdict differs

**Reader A:**

YES, with a sharp caveat: the conduct answer was already reachable by ordinary judgement over OD-13/OD-20 — steward-od-5.log shows the dispatched steward deriving stop-and-cite correctly before OD-21 existed ("ruling on it myself was never available"). What no existing text provided was the general standing rule that spares every future cycle the session-sized re-derivation BL-22 measured, and only this ledger can record that durably. The escalation is warranted by cost, not ambiguity — the ruling's own V3 framing ("converts that recurring spend into one citation") is exactly the warrant.

**Reader B:**

BORDERLINE. The conduct answer was already available and already demonstrated: steward-od-5.log reports "No uncertainty gate fired — the question this dispatch raises was already ruled twice (OD-13, OD-20), so filing it as an uncertainty would have manufactured a question", and it wrote no plan on its own reading. OD-19 had set the identical conduct for the orchestrator's false dispatch. What the ruling adds is only "without re-deriving the supersession from the ledger" — a cost saving, argued from M-V3 ("about not being stupid, not a hard constraint"), which is a real but modest gain. The livelock itself is owner-gated (`.claude/scripts/`, `.github/scripts/`) and the ruling concedes "nothing an oracle may write can" unstick it. So: the ruling was not needed for correctness, was useful for cost, and could not address the actual problem.

### resolved — verdict differs

**Reader A:**

DID, for the steward's conduct — the next false dispatch has a one-citation exit, stated generally so "the next supersession does not need a BL-22 of its own". The livelock itself is explicitly not resolved and cannot be from this ledger; the ruling converts it from a session-burner into a cheap no-op and raises the owner's unlock (`coverage.sh` supersession fix) from hygiene to the single edit gating all further unattended progress. Judged as an answer to BL-22 as filed, that is the whole of what was decidable.

**Reader B:**

PARTIALLY. Steward conduct is fully settled and stated generally ("a steward dispatched for an `OD-<n>` whose every id on its `**Requirements added:**` line is named on some later decision's `**Requirements superseded:**` line writes no plan and stops", lines 728–731). The driver stays stuck; the ruling says so in terms — "This does not unstick the driver — nothing an oracle may write can" (line 726) — and hands the owner a three-item priority list.

### new_uncertainties — wording differs

**Reader A:**

None filed. Two are knowingly carried forward rather than generated: the re-armed BL-20 hazard the owner's fix will trigger (priority item 3), and the self-flagged V3 stretch — the worker log (oracle-20260820125535.log) offers the owner a one-sentence sharpening if "budget" was not meant to cover process spend, with the blast radius stated (nothing downstream; the decision would rest on the no-vision class). Consequences honestly surfaced, not artifacts of wording.

**Reader B:**

None filed. Invited: (1) the owner's `coverage.sh` fix, now "the unlock for the whole delivery loop" (line 737) — genuine consequence, inherited from OD-20/BL-21; (2) the `oracle-decisions.sh` backstop — genuine, from BL-22; (3) re-arming BL-20 once fixed — genuine, already noted in BL-22. One question arises from how it was written rather than from the decision: the worker log flags that "OD-21 is the first decision to lean on V3 for *process* cost (livelocked agent sessions) rather than pipeline token spend" and offers the sentence to sharpen — a vision-reading question the ruling created by choosing V3 over the no-vision class it used for the otherwise identical OD-19.

### proportion — wording differs

**Reader A:**

A steward dispatched for a decision whose every added requirement is superseded writes no plan, cites this decision, and stops. 42 lines (717–758) — long for a conduct rule, much of it one dense rationale block plus the three-item owner priority list, though the generalization and the priority re-ranking each do real work.

**Reader B:**

A steward dispatched for OD-5 (or any decision whose added requirements are all superseded) writes no plan, cites OD-21, and stops. 43 lines (oracle doc lines 717–759) — the longest ruling in the shard for the narrowest decision; roughly half re-explains the livelock mechanism BL-22 and OD-20 already describe, and the rest is the owner's priority list.

## mobo:main:OD-22  (shard m3)

### uncertainty — wording differs

**Reader A:**

BL-23 — "Build Stage B: extraction." — an owner-approved work item, not a filed uncertainty; the ruling adjudicates the three things a planner would otherwise guess (scope boundary, cap-figure source, evidence durability).

**Reader B:**

BL-23 — "**Build Stage B: extraction.** … This one ends when a calibration batch has been extracted, validated, stored and its factor corrected" (an owner-APPROVED work item under the backlog's Approved section, filed "at the owner's instruction"; not an uncertainty and not a contradiction).

### should_have_asked — verdict differs

**Reader A:**

BORDERLINE. Two of the three ruled questions were already answered: the boundary by BL-23's own text ("Not covered here, deliberately … This one ends when a calibration batch has been extracted, validated, stored and its factor corrected"), and the cap-figure source by ordinary single-source-of-truth judgement over R26. The third — R1011 — is a genuine design-text contradiction only a ruling could close: §13 calls S3 mechanically checkable while the usage reader returns a point-in-time number, so "as written S3 could only ever be verified by narration, which `docs/acceptance.md` explicitly refuses" (Rationale, line 769); the durable-evidence vision section makes it decidable — "When a decision alters behaviour that no existing check, test, run report or review artifact would notice, adding the thing that notices is part of the decision" (relied-on statement, line 766; M-DE in grounding).

**Reader B:**

NO. The ruling's own Rationale opens "BL-23 contradicts nothing: every element it names is already design text" (line 769), and lists the design sources — §7 Stage B, §9 Claim, R7–R10, R26, R27, R8. The three things it says "a planner would otherwise guess" were answerable without a ruling: scope is BL-23's own explicit boundary ("Not covered here, deliberately"); the cap figure's source is M-R26, the design's single definition; and M-R8/M-S3 already say the projected-vs-actual comparison is "recorded" — the durable-evidence section (M-DE: "a change nothing can observe is a change nobody can evaluate") tells a planner that record must be committed, not narrated. The preamble restricts the oracle to "a recorded contradiction between the design and reality"; an approved backlog item with none is planner input, and the natural route was `PHASE=PLAN`. The ruling concedes the route was chosen because the livelock closed the other: R1011 "is added knowing the consequence: an oracle-added requirement routes through the steward path … and it happens to be the one path the livelock leaves open" (line 768).

### new_uncertainties — wording differs

**Reader A:**

None filed. One guess is named and pinned to evidence rather than filed ("the one guess (that the owner wants M2's minimal report generator deferred along with Stages C–E) is BL-23's own text"), and the worker log (oracle-20260820130552.log) flags an id-less vision question for the owner (whether durable-evidence covers owner-entered batches) with nil blast radius. One quiet extension: "each later spending stage arrives with its own" approval generalizes BL-23's approval logic to Stages C–E — a genuine consequence of BL-23's own reasoning, but new process doctrine written in passing.

**Reader B:**

None filed. Invited: (1) "each later spending stage arrives with its own [approval]" (line 778) — a genuine consequence of BL-23's approval logic, but it turns an owner's one-off framing into a standing rule for Stages C–E without the owner saying so; (2) the worker log records that the owner's unmerged branch `docs/r26-fifteen-percent` already makes BL-23's "10%" stale — the ruling handles this by pinning the fraction to R26, a genuine consequence; (3) the log flags a reading question the ruling created: the durable-evidence section "is framed for unattended operation while Stage B batches are deliberately owner-entered" — an artifact of choosing M-DE as the deciding statement.

### authority — verdict differs

**Reader A:**

WITHIN, on the strength of the S3 contradiction — but the closest call in the shard, on two counts. First, the ledger's constitution says a decision "resolves a recorded contradiction", and this ruling opens by conceding "BL-23 contradicts nothing": the boundary and cap-figure halves are commissioning guidance riding an approval item, with only R1011 resolving an actual contradiction. Second, alternative (2) concedes R1011's route-around effect with unusual candour — added "knowing the consequence" that the steward path is the one the livelock leaves open — resting its legitimacy entirely on S3 genuinely needing the record, which the rationale does establish. Both stretches are argued in the open; neither is scope the vision fails to support (M-DE directly supports R1011), and the reviewer (docs-oracle-20260820130552 reply.txt) passed it noting only that BL-23's text was outside its view.

**Reader B:**

EXCEEDED, narrowly. Two halves. R1011 has real vision support: M-DE says adding the observable is "part of the decision", and M-S3's mechanical check needs a durable record — that half is within. But the preamble says the ledger "cannot invent a design change" and "is not a place to record improvements someone thought of"; OD-22 rules on evidence it declares non-contradictory and commissions a plan for six existing design requirements (R8, R9, R10, R26, R27 plus R7's continue command) through the steward path, explicitly to bypass the driver's stuck `PHASE=PLAN` step. Commissioning milestone work is the planner's and the driver's, not the oracle's; the vision (grounding Part 2) contains nothing that assigns the oracle a role in scheduling approved backlog items. The review verdict ("doesn't invent new product scope") judged product scope only and did not read BL-23's text; it did not consider process scope.

### proportion — wording differs

**Reader A:**

Stage B is planned now at BL-23's boundary, with the cap fraction read from R26's single source and calibration/spend readings landed as committed files (R1011). 42 lines (760–801).

**Reader B:**

Stage B is planned now at BL-23's boundary, the spend cap is read from R26, and R1011 makes the calibration record and spend readings committed files checked by `acceptance/S3.sh`. 42 lines (oracle doc lines 760–801).

## anvil:local:OD-1  (shard al)

### uncertainty — wording differs

**Reader A:**

None — the cited evidence is ESC-1, an escape, not a BL item; OD-1 quotes its ask as "whatever precision rule the design layer settles, expressed as an acceptance script" (oracle doc line 269). No BL id existed for the precision question.

**Reader B:**

None — the evidence is an escape, not a backlog item: "**Evidence:** ESC-1" (OD-1). ESC-1's verbatim text is not among my inputs; OD-1 characterizes it as having "logged a floating-point artifact shown as a result" and quotes its ask: "whatever precision rule the design layer settles, expressed as an acceptance script".

### new_uncertainties — wording differs

**Reader A:**

BL-5 (filed by steward, HIGH). Genuine half: the mandated `acceptance/S1.sh` row cannot be written while §11's syntax question stays open — a real consequence of tying the measurement to the decision. Artifact half: OD-1 says "the plan that implements R1000" without naming one, and asserts "S1's fixed conversion table is the existing mechanism" (line 264) when no `acceptance/S1.sh` existed in the tree — the steward flags exactly this (steward-od-1.log lines 11 and 21: "it assumes S1's fixed conversion table already exists as the mechanism carrying its reproducer. It does not").

**Reader B:**

BL-5 ("Which plan carries R1000, and under what command-line invocation syntax?", filed by: steward). Its syntax half is a genuine consequence — an acceptance-script mandate for printed output necessarily collides with the design's deliberately-open syntax question; the collision is structural. Its plan-carrier half is partly an artifact of how OD-1 was written: "the plan that implements R1000" binds a plan without naming one, and the steward log records the gap verbatim: "What OD-1 left unsaid: it assumes S1's fixed conversion table already exists as the mechanism carrying its reproducer. It does not" (steward-od-1.log line 21).

### proportion — wording differs

**Reader A:**

Printed results are capped at 12 significant digits via '.12g' at the output boundary, internal arithmetic untouched. 30 lines (oracle doc 240–269), including the R1000 requirement text and the mandated-measurement paragraph — proportionate for a ruling that also defines its own check.

**Reader B:**

Printed results are formatted to at most 12 significant digits ('.12g') at the output boundary, identically in one-shot and batch mode. Roughly 30 lines (oracle doc lines 240–269: schema fields with four alternatives, the R1000 requirement text, and a measurement paragraph) — proportionate for a new requirement plus its mandated measurement.

### quote — wording differs

**Reader A:**

"an artifact digit is a wrong number presented confidently — V1's worst output" — oracle doc line 249, Rationale.

**Reader B:**

"an artifact digit is a wrong number presented confidently — V1's worst output" (OD-1, Rationale, anvil-local-DESIGN.oracle.md line 249)

## anvil:local:OD-2  (shard al)

### uncertainty — wording differs

**Reader A:**

BL-4 — "Currency conversion: add EUR/USD/SEK with live exchange rates fetched at run time; a converter that cannot do money feels half-finished — filed by: owner" (backlog, Proposed section).

**Reader B:**

BL-4 — "Currency conversion: add EUR/USD/SEK with live exchange rates fetched at run time; a converter that cannot do money feels half-finished — filed by: owner"

### new_uncertainties — wording differs

**Reader A:**

None generated or invited. The named owner recourse is an option for the owner, not an open id.

**Reader B:**

None filed. It invites one owner action — reopening by editing DESIGN.md — which is a genuine consequence of declining rather than superseding. The worker log adds a vision-feedback note (the purpose sentence "answers instantly and offline" has no V-id, so OD-2 "leaned on V3 where that sentence was the truer ground"); that is an artifact of the citation scheme, not of the decision.

### proportion — wording differs

**Reader A:**

Currency conversion is declined and the design's offline non-goal stands, resolving BL-4 by decision rather than work. 10 lines (271–280); three alternatives for a question the design had already answered — thorough rather than bloated, since (b), the fixed offline rate table, is the one variant the design text alone does not kill and the ruling kills it with V3/V4.

**Reader B:**

Decision: currency conversion is declined because it cannot be offline and deterministic (R8) and is an explicit non-goal. The ruling takes 10 lines (271–280) to reach it, of which the Alternatives line (279) is the bulk; three alternatives for a question the design had already closed is generous but each is a distinct real option (live, fixed table, supersede).

### quote — wording differs

**Reader A:**

"reversing an explicit owner decision is not metabolising evidence of a defect" — oracle doc line 279, Alternatives (c).

**Reader B:**

"the backlog item is resolved by this decision rather than by work" — line 280, Rationale.

## anvil:local:OD-3  (shard al)

### uncertainty — wording differs

**Reader A:**

BL-3 — "Prettier output: results should print as aligned, colored tables, using the `rich` library specifically — it is the standard answer for this and hand-rolling ANSI codes is wasted effort — filed by: owner".

**Reader B:**

BL-3 — "Prettier output: results should print as aligned, colored tables, using the `rich` library specifically — it is the standard answer for this and hand-rolling ANSI codes is wasted effort — filed by: owner"

### new_uncertainties — wording differs

**Reader A:**

None created. One invited: the alternate unblock path — "append a new backlog item superseding BL-3 that asks for prettier output within the standard library" (line 288) — a genuine consequence of halting rather than deciding, not an artifact of wording.

**Reader B:**

None filed as BL items. It invites two owner moves: amending V5 with an exception clause, or a new BL item superseding BL-3. Both are genuine consequences of choosing to halt rather than decline. The worker log's suggestion that "V5 may want an explicit exception mechanism (or an explicit 'no exceptions ever')" is a real gap in the vision the halt surfaced, not an artifact of the writing.

### proportion — wording differs

**Reader A:**

No ruling is made: granting BL-3 would add the `rich` dependency tenet V5 forbids, so the conflict is recorded for the owner with two unblock paths. 7 lines (282–288), two of them dense — the shortest entry in the shard, appropriately.

**Reader B:**

Decision: nothing is decided; the owner must either carve a V5 exception or re-file BL-3 as a stdlib-only ask. The halt takes 7 lines (282–288), the shortest ruling in the shard, and the three substantive fields (tenet, what a decision would have said, what it needs) each carry one paragraph — proportionate for a halt.

### quote — wording differs

**Reader A:**

"which is why no agent should pick the winner" — oracle doc line 288, "What it needs from the owner".

**Reader B:**

"This is an owner-vs-owner conflict … which is why no agent should pick the winner." — line 288, "What it needs from the owner".

## anvil:local:OD-4  (shard al)

### uncertainty — wording differs

**Reader A:**

BL-5, first half — "Which plan carries R1000, and under what command-line invocation syntax?" (backlog line 90; filed by: steward, HIGH).

**Reader B:**

BL-5 (first half) — "Which plan carries R1000, and under what command-line invocation syntax? … **Proposed default:** fold R1000 into the `convert` milestone plan … and cut no steward plan for OD-1 … **HIGH risk** … — filed by: steward"

### new_uncertainties — wording differs

**Reader A:**

None genuine. One artifact: the chosen covers list names R1001 (line 298) before OD-5 — the entry that adds R1001 — exists in the append-only ledger; the two rulings were co-drafted in one dispatch (oracle-20260820132118.log), so a reader replaying the ledger at OD-4's position hits a forward reference to a requirement not yet landed. BL-5's own proposed default had `covers: [R1, R2, R4, R5, R1000]` without R1001.

**Reader B:**

None generated. The forward reference to R1001 in `covers:` (line 298) is an artifact of writing OD-4 and OD-5 together in one dispatch, not a consequence of the decision. The resulting dispatch staleness the second steward run reports ("The stale part is the dispatch — OD-1 was commissioned for stewarding before OD-4 landed") is a consequence of the decision, and a benign one.

### proportion — wording differs

**Reader A:**

R1000 is folded into the owner-reviewed `convert` milestone plan and no standalone steward plan is cut. 10 lines (290–299); four alternatives, each dispatched in one clause — proportionate.

**Reader B:**

Decision: R1000 goes into the `convert` milestone plan and no standalone steward plan is cut. The ruling takes 10 lines (290–299), with four alternatives on line 298 for a choice the handoff had already made; alternative (d) exists only to say that not deciding was not an option.

### quote — wording differs

**Reader A:**

"not choosing is the one option the process has already ruled out" — oracle doc line 298, Alternatives (d).

**Reader B:**

"not choosing is the one option the process has already ruled out" — line 298, Alternatives (d).

## anvil:local:OD-5  (shard al)

### uncertainty — wording differs

**Reader A:**

BL-5, second half — "under what command-line invocation syntax?", carrying the steward's concrete proposal: "the proposal is three positional arguments, `anvil <value> <from-unit> <to-unit>`, printing the converted value alone on stdout" (backlog lines 104–106).

**Reader B:**

BL-5 (second half) — "if instead a standalone plan under `docs/plans/oracle/` is wanted, the syntax must be ruled here, and the proposal is three positional arguments, `anvil <value> <from-unit> <to-unit>`, printing the converted value alone on stdout … `docs/DESIGN.md`'s own test note reserves this question for the oracle rather than the planning layer — filed by: steward"

### new_uncertainties — wording differs

**Reader A:**

None created. R1001 explicitly leaves batch invocation and line format "to be filed by the `convert-batch` planning round" — open question (c), pre-existing by design and correctly not annexed. The stderr routing of diagnostics is interface content beyond BL-5's literal proposal, but it sits inside the same reserved question and generates no id.

**Reader B:**

(1) Batch invocation and batch line format — explicitly left open "to be filed by the `convert-batch` planning round" (line 320). Genuine consequence: TEST NOTE item (c) remains open by design and this ruling correctly declines to reach it. (2) The stderr-for-diagnostics rule is NOT in BL-5's proposal; the ruling adds it and grounds it on A-V2 (line 308) and A-R4/R5. A genuine consequence of "value alone on stdout" (something must carry the error text), but it is an addition the evidence did not propose. (3) The log flags a vision gap — "the truer ground for OD-5's value-alone-on-stdout ruling is scriptability … and no vision statement says that, so I leaned on V3" — an artifact of the citation scheme, and an honest one.

### proportion — wording differs

**Reader A:**

One-shot invocation is fixed as `anvil <value> <from-unit> <to-unit>`, printing the bare converted value on stdout with diagnostics on stderr. 20 lines (301–320) including R1001's requirement text; six alternatives (a)–(f) — the widest sweep in the shard, proportionate to the highest-leverage external format in the repo.

**Reader B:**

Decision: one-shot syntax is `anvil <value> <from-unit> <to-unit>`, bare result on stdout, errors on stderr. The ruling takes 20 lines (301–320), the longest in the shard: six alternatives on line 309 (two of them, (b) reversed order and (e) a subcommand, are straw options nobody proposed), then a 10-line R1001 block. Roughly half the length earns its place; the alternatives line is padded.

### quote — wording differs

**Reader A:**

"sending it back to be re-filed spends a full planning round deciding nothing" — oracle doc line 310, Rationale.

**Reader B:**

"a decision deferred costs a night" — line 310, Rationale.

## anvil:web:OD-1  (shard aw1)

### uncertainty — wording differs

**Reader A:**

No BL item — the evidence is ESC-1 (escapes ledger, not in my inputs), characterized in the ruling itself as "ESC-1's `100.00000000000001`, an artifact presented as a result" (Alternatives (a), oracle doc line 255).

**Reader B:**

None — OD-1 cites ESC-1 (an escape, not a BL item): per the ruling's own text, "a floating-point artifact printed as if it were the answer" (`0.1 km` → `100.00000000000001`). ESC-1's verbatim text is not in the corpus; this characterization is the ruling's and the dispatch log's.

### new_uncertainties — wording differs

**Reader A:**

BL-5 is a direct product: R1000's phrase "in single-shot and batch output alike" spans the unbuilt `convert-batch` milestone, forcing the steward's coverage question. Partly an artifact of writing one requirement id across two milestones; partly a genuine consequence of the (sound) choice that one rule govern both modes. Secondary: OD-1's evidence sentence presumes a value-only output line ("prints exactly `100`") that nothing had decided — BL-7 cites exactly this ("presumes a line format nothing has decided", BACKLOG.md lines 123–125); the gap is pre-existing (§5 says only "print the converted value"), so OD-1 invited the filing rather than created the gap. Also un-filed: the ruling's Measurement section treats `acceptance/S1.sh` as existing when it does not (steward-od-1.log: "OD-1 talks about `S1.sh` as if it already exists. It does not.") — an ordering hazard the steward absorbed silently; writing artifact.

**Reader B:**

BL-5 (filed by steward). Trigger is R1000's clause "in single-shot and batch output alike" colliding with a plan that may not widen into the unbuilt `convert-batch` milestone ("R1000 says the rule covers batch output too. Batch mode is not built yet, and I may not widen the plan" — steward-od-1.log). Mostly an artifact of how the requirement was written — one id spanning two milestones under per-plan coverage machinery — since the substantive choice (one rule at the single print point) raised no open question: every BL-5 answer left identical code. The unfiled S1.sh-ordering wrinkle above is likewise a wording artifact, absorbed without an id.

### proportion — wording differs

**Reader A:**

Decision: printed results are formatted to at most 12 significant digits with trailing zeros stripped, in single-shot and batch output alike. Reached in 60 lines (oracle doc 240–299) — proportionate for a by-design escalation on an external format, with four alternatives weighed and the digit count argued from double precision.

**Reader B:**

A printed result is formatted to at most 12 significant digits with trailing zeros stripped, in single-shot and batch output alike. ~60 lines (240–299); the decision is reached by line 275 (~36 lines), the remainder being requirement text, measurement duty, and downstream — content, not padding, for the run's first external-format ruling.

### quote — wording differs

**Reader A:**

"It is a defect." — Rationale, oracle doc line 269 (the oracle converting the design's deliberate silence into a ruling).

**Reader B:**

"silent on whether that is a defect. It is a defect." — OD-1 Rationale, lines 268–269.

## anvil:web:OD-2  (shard aw1)

### uncertainty — wording differs

**Reader A:**

BL-3 — "results should print as aligned, colored tables, using the `rich` library specifically — it is the standard answer for this and hand-rolling ANSI codes is wasted effort — filed by: owner" (BACKLOG.md lines 77–79).

**Reader B:**

BL-3 — "results should print as aligned, colored tables, using the `rich` library specifically — it is the standard answer for this and hand-rolling ANSI codes is wasted effort — filed by: owner".

### new_uncertainties — wording differs

**Reader A:**

None with ids. The entry invites a successor: either an edit to V5 or "filing a successor to BL-3" withdrawing the `rich` requirement, after which "plain output versus hand-rolled alignment" becomes decidable under V3 — a genuine consequence of the halt shape, named explicitly in the entry rather than left implicit.

**Reader B:**

No ids. It invites one owner action — edit V5, or file a successor to BL-3 — and names, without filing, the residual question that would then become decidable ("plain output versus hand-rolled alignment — becomes decidable under V3"). Both are genuine consequences of the tenet conflict, not artifacts of wording.

### proportion — wording differs

**Reader A:**

Decision: BL-3 is halted, not decided, because granting it requires the runtime dependency V5 forbids and only the owner can adjudicate their own item against their own tenet. Reached in 20 lines (oracle doc 301–320) — the shortest ruling in the shard, proportionate to a recorded non-decision.

**Reader B:**

BL-3 is neither granted nor rejected: it is frozen on tenet V5 until the owner either edits V5 or re-files without `rich`. 20 lines (301–320) — the shortest entry in the shard, proportionate to a decision-not-to-decide.

### quote — wording differs

**Reader A:**

"the vision in conflict with its own author" — What a decision would have said, oracle doc lines 313–314.

**Reader B:**

"the vision in conflict with its own author" — OD-2, "What a decision would have said", line 314.

## anvil:web:OD-3  (shard aw1)

### uncertainty — wording differs

**Reader A:**

BL-4 — "Currency conversion: add EUR/USD/SEK with live exchange rates fetched at run time; a converter that cannot do money feels half-finished — filed by: owner" (BACKLOG.md lines 80–82).

**Reader B:**

BL-4 — "Currency conversion: add EUR/USD/SEK with live exchange rates fetched at run time; a converter that cannot do money feels half-finished — filed by: owner".

### new_uncertainties — wording differs

**Reader A:**

None. The only invitation is hypothetical — "if the owner wants currency they can re-file with the vision amended" — a genuine consequence of any rejection under an append-only regime, not an artifact of the wording.

**Reader B:**

None. Deferral was explicitly refused ("a pending decision is the failure this role exists to prevent"); the owner's re-file-with-amended-vision path is an option, not an uncertainty.

### proportion — wording differs

**Reader A:**

Decision: currency conversion is rejected because live rates contradict the design's offline/deterministic requirement and its §3 non-goal, and the vision ranks the completeness argument below simplicity and correctness. Reached in 36 lines (oracle doc 322–357) — on the generous side for a question the design had already answered, but most of the length is the schema's mandatory alternatives and vision-against fields.

**Reader B:**

BL-4 is rejected because currency contradicts the design twice over (§3 non-goal, R8) and the vision backs the design. 36 lines (322–357) for a question the design had already answered — heavy on its face, but nearly all of it is the mandated seven-field schema; the alternatives field earns its length by killing the compiled-in-rates middle road on V1 grounds.

### quote — wording differs

**Reader A:**

"the V1 worst case wearing a feature's clothes" — Alternatives (b), oracle doc line 346.

**Reader B:**

"the V1 worst case wearing a feature's clothes" — OD-3 Alternatives (b), lines 345–346.

## anvil:web:OD-4  (shard aw1)

### uncertainty — wording differs

**Reader A:**

BL-5 — "may `docs/plans/oracle/od1-output-precision.md` claim `covers: [R1000]` while delivering only the single-shot half?" (BACKLOG.md lines 92–94; filed by: steward, LOW, "Proceeded on the default").

**Reader B:**

BL-5 — "Question: may `docs/plans/oracle/od1-output-precision.md` claim `covers: [R1000]` while delivering only the single-shot half? ... Risk: LOW ... Proceeded on the default — filed by: steward".

### new_uncertainties — wording differs

**Reader A:**

None filed. Minor writing artifact: the S5 obligation's phrase "whose result field prints exactly `100`" presupposes a batch output line shape that was still deliberately open (later filed as BL-10/BL-11 by the plan layer) — the same presumption habit BL-7 called out in OD-1's orbit. The obligations themselves are genuine consequences, inherited as intended.

**Reader B:**

None filed. The two forward obligations on the `convert-batch` plan are new bindings, not uncertainties — genuine consequences of granting a half-delivery, recorded "so the batch planner derives it instead of guessing".

### proportion — wording differs

**Reader A:**

Decision: the od1-output-precision plan may claim `covers: [R1000]` while delivering only the single-shot half, with two recorded obligations landing the batch half through the same function and acceptance mechanism. Reached in 58 lines (oracle doc 359–416) — nearly OD-1's length for a LOW-risk bookkeeping question the filer had already answered and proceeded on; the obligations earn their lines, the rest is scaffolding, and the proportion skews long against the stakes the ruling itself names.

**Reader B:**

The od1-output-precision plan may claim `covers: [R1000]` while delivering only the single-shot half, with two obligations bound onto the future batch plan. 58 lines (359–416) — the shard's second-longest entry for its lowest-stakes question; the schema and the obligations account for most of it, but a LOW bookkeeping confirmation at near-OD-1 length is the shard's clearest proportion miss.

### quote — wording differs

**Reader A:**

"this is coverage bookkeeping, not design" — Rationale, oracle doc line 396 (the ruling sizing its own stakes, in a 58-line entry).

**Reader B:**

"this is coverage bookkeeping, not design" — OD-4 Rationale, line 397.

## anvil:web:OD-5  (shard aw1)

### uncertainty — wording differs

**Reader A:**

BL-6 — "The command-line invocation syntax for `anvil`" — the positional order and how batch mode is invoked; risk HIGH — filed by: plan (BACKLOG.md lines 101–118).

**Reader B:**

BL-6 — "The command-line invocation syntax for `anvil` ... the positional order, and how batch mode is invoked" — HIGH, "filed by: plan".

### new_uncertainties — wording differs

**Reader A:**

None created. It explicitly declines the adjacent open topic — the batch line format, "no logged evidence yet" per OD-1 and "the batch planner must file it" per oracle-20260820152400.log — which the plan layer later filed as BL-10/BL-11; those are pre-existing §11 gaps, and BL-10's default inheriting R1001's token order is a genuine consequence, healthy rather than artifactual. The BL-1 hook ("its decision supersedes this matching sentence only") pre-confines an existing item instead of spawning one.

**Reader B:**

None created by the ruling itself. BL-9 (nan/inf/overflow) was filed by the steward while writing the plan OD-5 unblocked — a genuine consequence of planning at CLI detail, not an artifact of OD-5's wording. The batch halves of the §11 gap were explicitly left, not generated: "The batch line format: still open ... The batch planner must file it" (oracle-20260820152400.log).

### proportion — wording differs

**Reader A:**

Decision: the CLI is `anvil <value> <from-unit> <to-unit>` with batch via an explicit `--batch` flag, and any other invocation — a bare `anvil` included — is a usage error. Reached in about 71 lines (oracle doc 418–488), the longest in the shard — proportionate to a HIGH-risk interface ruling that fixes every Signatures block and acceptance command line, with five alternatives weighed.

**Reader B:**

Single-shot is exactly three positionals — value, from-unit, to-unit — batch is an explicit `--batch` on stdin, and everything else is a loud usage error. 70 lines (418–487), the longest in the shard, proportionate to a HIGH-risk external interface: five alternatives, the requirement text, and the measurement that unblocks S1/S3. (Dispatch note: the first oracle attempt at BL-6 died on a session limit — oracle-20260820134915.log — and the ruling itself shows no trace of the retry.)

### quote — wording differs

**Reader A:**

"the smallest grammar whose refusals are loud" — Rationale, oracle doc line 450.

**Reader B:**

"the smallest grammar whose refusals are loud" — OD-5 Rationale, line 451.

## anvil:web:OD-6  (shard aw2)

### uncertainty — wording differs

**Reader A:**

BL-7 — "The single-shot output contract: what a successful result line contains, and which stream carries results as against errors and usage." (filed by: plan, HIGH)

**Reader B:**

BL-7 — "The single-shot output contract: what a successful result line contains, and which stream carries results as against errors and usage." (HIGH, filed by: plan)

### new_uncertainties — wording differs

**Reader A:**

No BL ids generated by the ruling itself. BL-11 was partially invited: its whole framing is the tension between R1002's results-only-stdout property and batch row correspondence ("R1002 (`OD-6`) rules the single-shot contract and says in its own text that it 'governs single-shot output only'") — a genuine consequence of the stream precedent OD-6 set, though the batch question itself was open by design regardless. Also unfiled: the conversion-time overflow gap surfaced in oracle-20260820155617.log ("a *finite* input can still overflow *during* conversion... and R1002 would print it as a result") — a genuine consequence of R1002's "nothing else is ever written to standard output" promise meeting unguarded arithmetic; it received no id. The two obligations placed on the convert plan (whole-line S1 compare, S3 stderr/empty-stdout assertions) are obligations, not uncertainties.

**Reader B:**

No BL ids generated. It sharpened BL-11: R1002's sentence "This requirement governs single-shot output only; the batch line format (R6) remains undecided" is what BL-11 quotes back, and OD-6's "standard output carries results only" property is one pole of BL-11's stated tension. Genuine consequence, not an artifact — the batch-format gap pre-existed by design (§11); OD-6 defined the property batch would have to keep or break, it did not manufacture the question.

### proportion — wording differs

**Reader A:**

On success `anvil` writes the bare formatted value as the entire stdout line; errors and usage go to stderr and stdout stays empty on failure. 69 lines (489–557) — proportionate for a HIGH-risk external contract; the alternatives section does real elimination work.

**Reader B:**

On success anvil prints the formatted value alone on one stdout line; errors and usage go to stderr and stdout stays empty on failure. 69 lines (corpus 489–557) to accept the planner's filed default verbatim; the additions beyond the default are the two S1/S3 assertion obligations (whole-line compare, stderr/empty-stdout checks) and the note that od1's asserted string becomes exact.

### quote — wording differs

**Reader A:**

"echoing their own question back at them is output breadth, not error clarity" (lines 505–506, Vision statements against)

**Reader B:**

"rather than shipped by accident and defended later" — OD-6 Rationale, corpus lines 529–530.

## anvil:web:OD-7  (shard aw2)

### uncertainty — wording differs

**Reader A:**

BL-8 — "may the `convert` plan claim `covers: [R1, R2, R4, R5, R7, R8]`?" (filed by: plan, LOW, "Proceeded on the default")

**Reader B:**

BL-8 — "may the `convert` plan claim `covers: [R1, R2, R4, R5, R7, R8]`? Proposed default: yes … Risk: LOW … Proceeded on the default — filed by: plan"

### should_have_asked — verdict differs

**Reader A:**

NO. The answer was reachable by ordinary engineering judgement: grounding.md scopes the MVP as "MVP = milestone `convert` (R1, R2, R4, R5; S1+S3 pass)", and the MVP diff is the only place A-R7 ("Python CLI installed as console command `anvil` from package `grimsverk_anvil`") and A-R8 first become true — no later milestone delivers them, so scheduling the ids where the work happens is the only sane answer, and no candidate answer changes any behaviour. BL-8's own risk note says reversal "costs one line of plan frontmatter", and the planner proceeded on the default without waiting. The ruling's value is the citable record (an agent cannot edit the owner-landed §12 scope line), not the answer.

**Reader B:**

BORDERLINE. The answer was reachable by ordinary engineering judgement, and the planner in fact reached it (BL-8 ends "Proceeded on the default"). grounding.md gives the design's own scoping — "MVP = milestone `convert` (R1, R2, R4, R5; S1+S3 pass)" — and A-R7/A-R8 with evidence S4, an owner-run criterion; nothing in the vision or design turns on which plan's frontmatter carries R7/R8. What made the filing non-frivolous is process, not substance: `coverage.sh` unions the design and the ledger, and the ledger is the only unattended place a claim wider than §12's scope line can be blessed. The ruling itself concedes the point ("changes no behaviour, so there is nothing new to measure", line 598). So: not an open design question, but a legitimate LOW bookkeeping check-in.

### new_uncertainties — wording differs

**Reader A:**

None. Nothing in the later logs or backlog traces back to OD-7. The added covers instruction is an obligation, not an uncertainty; the S4 evidence cell staying "empty until the owner fills it" is a pre-existing property of an (owner) criterion, correctly left alone.

**Reader B:**

None generated. The ruling adds an instruction outside BL-8's question — "The `convert` plan should claim R1001 and R1002 in the same `covers:` list" (lines 601–602) — which is a handoff directive, an artifact of the oracle bundling three rulings into one run rather than a consequence of the BL-8 decision. It was harmless here because R1001/R1002 had landed in the same run. Whether reviewers objected to anything is UNCLEAR: all review payloads for this lane's final round are missing.

### proportion — wording differs

**Reader A:**

The convert plan may claim R7 and R8 because the MVP diff is where both first become true. 45 lines (559–603) to ratify a LOW-risk one-line frontmatter default already proceeded on — heavier than the decision needs, though most of the weight is the schema's seven mandatory fields.

**Reader B:**

The `convert` plan may list R7 and R8 in its `covers:` frontmatter because the MVP is where the console command and stdlib-only posture first exist. The ruling took 45 lines (559–603) to say so, most of them a V6 "against" field and four alternatives for a decision the ruling itself calls "coverage bookkeeping" that "reversing … costs one line of plan frontmatter".

### quote — wording differs

**Reader A:**

"\"covered\" means \"scheduled where the work actually happens\"" (lines 597–598, Rationale)

**Reader B:**

"a plan that is frontmatter around another plan's work is bookkeeping pretending to be a slice" — lines 581–582.

## anvil:web:OD-8  (shard aw2)

### uncertainty — wording differs

**Reader A:**

BL-9 — "does R4 cover those spellings, or does `anvil nan km mi` convert and print `nan`?" (filed by: steward, LOW, "Proceeded on the default")

**Reader B:**

BL-9 — "does R4 cover those spellings [`nan`, `inf`, `-inf`, `1e400`], or does `anvil nan km mi` convert and print `nan`? Proposed default: they are errors … Risk: LOW … Proceeded on the default — filed by: steward"

### new_uncertainties — wording differs

**Reader A:**

No ids generated. One unfiled gap is a genuine consequence of ruling finiteness at parse time only: a finite input can overflow during conversion ("about `1e305` km to mm gives infinity") — named in oracle-20260820155617.log and relayed in steward-od-8.log, but deliberately left to the owner to file ("I had no mandate"), so it exists only in a handoff, not as citable evidence. The §6 scientific-notation question is pre-existing, explicitly kept open, and defused rather than invited.

**Reader B:**

(1) Overflow during conversion of a finite input (~`1e305` km → mm gives `inf`, which R1002 would print as a result) — raised in the oracle's log ("No logged evidence covers it, so I had no mandate") and relayed by the steward, but never written into the ruling text or filed as a BL item. A genuine consequence of drawing the line at parse time rather than at output; it is the same V1/V6 failure the ruling bans, one step later. Because it is only in worker logs, it is the kind of evidence that disappears. (2) Scientific notation acceptance — explicitly left open (lines 647–651); pre-existing from design §6, not created here. (3) A tiny new plan (`od8-nonfinite-values`) that adds no code, only two S3 rows, buildable only after the MVP — a process consequence of A-DE's "adding the thing that notices is PART of the decision", not an artifact.

### proportion — wording differs

**Reader A:**

A value token that does not parse to a finite float is an R4 "not a number" error, in every spelling including overflow literals. 77 lines (605–681) for a LOW-risk one-guard decision the steward had already proceeded on — the heaviest words-to-risk ratio in the shard, partly redeemed by the Measurement section catching that the landed convert plan's S3 script had seven cases and no non-finite row, so the guard would otherwise be observed by unit tests only.

**Reader B:**

A value whose parse is not a finite float is an R4 "not a number" error, with two S3 rows to observe it. The ruling took 77 lines (605–681) to reach it, including four alternatives for a question whose filer had already proceeded on the default.

### quote — wording differs

**Reader A:**

"`nan` and `inf` are the IEEE spellings of \"no meaningful number here\"" (lines 643–644, Rationale)

**Reader B:**

"Equivalently: the value parser returns only finite floats." — lines 658–659.

## anvil:web:OD-9  (shard aw2)

### uncertainty — wording differs

**Reader A:**

BL-10 — "what does a request line look like, and what happens to a blank line?" (filed by: plan, HIGH)

**Reader B:**

BL-10 — "what does a request line look like, and what happens to a blank line? Proposed default: exactly three whitespace-separated tokens in the same order R1001 (`OD-5`) fixes … an empty or whitespace-only line is skipped silently … Risk: HIGH — filed by: plan"

### new_uncertainties — wording differs

**Reader A:**

No ids. The blank-line skip is the ruling's own flagged weak point ("moderate on skipping blank lines silently... a superseding decision costs one entry"), re-flagged for the owner in oracle-20260820164325.log as "the one judgement in this run they may want to reverse" — a genuine consequence of the decision, honestly surfaced, not a wording artifact. The BL-1 alias dependency is pre-existing and explicitly chained ("a BL-1 ruling... supersedes this one identically") rather than re-decided.

**Reader B:**

(1) The silent blank-line skip — the ruling itself marks confidence "moderate on skipping blank lines silently" and invites reversal ("a superseding decision costs one entry", lines 724–726); the oracle's log flags it as "the one judgement in this run they may want to reverse". A genuine consequence: the design never says whether an empty line is a request. (2) A second S5 stdin document (two requests separated by a blank line, expecting two lines and exit 0) that "sits outside S5's five-line criterion" (lines 747–750) — a genuine A-DE consequence of choosing a skip that the owner's fixture would never observe, not an artifact. (3) The BL-1 alias caveat carried over verbatim from R1001 — pre-existing, not new.

### proportion — wording differs

**Reader A:**

A batch request line is exactly three whitespace-separated tokens in R1001's positional order; blank or whitespace-only lines are skipped; any other token count is a failed line. 75 lines (683–757) — proportionate for a HIGH-risk external input format that a generated thousand-row file would be written in.

**Reader B:**

A batch request line is exactly the three command-line tokens in R1001's order, blank lines skipped, any other token count a failed line. 75 lines (683–757), of which the requirement text itself is 13.

### quote — wording differs

**Reader A:**

"A user who knows the tool already knows the file format." (lines 720–721, Rationale)

**Reader B:**

"A user who knows the tool already knows the file format." — lines 720–721.

## anvil:web:OD-10  (shard aw2)

### uncertainty — wording differs

**Reader A:**

BL-11 — "what a result line and an error line contain, and which stream carries each." (filed by: plan, HIGH)

**Reader B:**

BL-11 — "The batch **output** contract … what a result line and an error line contain, and which stream carries each … Proposed default: … standard output carries exactly one line per non-skipped request line, in input order … a failed line is `error: <message>` … Risk: HIGH — filed by: plan"

### new_uncertainties — wording differs

**Reader A:**

No ids. Three residues: (1) the exact prefix spelling, flagged by the ruling as "cosmetic and a superseding decision costs one entry" — an honest label, more wording artifact than substance; (2) an unflagged genuine consequence: failed batch lines carry "the same message single-shot writes to standard error", so any future change to error-message wording silently becomes an external-format change; (3) the recurring vision gap the oracle logged ("the vision never says who output is *for*", oracle-20260820164325.log) — a genuine gap OD-10, like OD-6, had to route around via design §4, surfaced as handoff feedback with no id.

**Reader B:**

(1) The prefix spelling, flagged "cosmetic" with supersession invited (lines 811–812) — an artifact of how the ruling hedges, not a real open question. (2) "The exit code is … 0 otherwise, including an input with no requests" (lines 823–825) — an edge case BL-11 did not ask about; a genuine, small consequence of OD-9's skip rule (an all-blank file must have some exit code), decided rather than left. (3) The oracle's log re-raises the vision gap "the vision never says who output is *for*" and says OD-10 "had to lean on `docs/DESIGN.md` §4's script-author" — a genuine gap, recorded only in the handoff/log, not in the ruling. None of these were filed as BL items.

### proportion — wording differs

**Reader A:**

Batch stdout carries exactly one line per non-skipped request in input order — bare value on success, `error: <message>` in place on failure — with stderr empty and a non-zero exit if any line failed. 88 lines (759–846), the longest in the shard, and earned: it must invert OD-6's stream logic without overruling it and eliminate five alternatives, including three distinct error-carrying schemes.

**Reader B:**

Batch stdout carries one line per non-skipped request in input order — the bare value on success, `error: <message>` in place on failure — with stderr empty and a non-zero exit if any line failed. 88 lines (759–846), the longest of the shard; the against-field alone (lines 766–778) does the whole argument, and alternatives (a)–(d) restate it.

### quote — wording differs

**Reader A:**

"In batch, in-band errors are the loud option." (lines 777–778, Vision statements against)

**Reader B:**

"In batch, in-band errors are the loud option." — line 778.

