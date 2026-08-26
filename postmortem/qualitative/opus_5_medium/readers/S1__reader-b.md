Reader: Claude Opus 5, effort medium. Shard: S1.

## find_best_mobo:(single lane):OD-1

**id** find_best_mobo:(single lane):OD-1

**uncertainty** BL-12 — "Make template updates stop costing a manual intervention" (with ESC-17, the `template-sync` check that "cannot pass for any `copier update` that conflicts").

**should_have_asked** NO. BL-12 states its own answer in its closing line: "Both the check and the workflow it guards are owner-owned gate paths, so the ruling is the owner's — this entry exists so it is not rediscovered from scratch on the next update." The item was filed under **Proposed**, whose rule is "ideas, written as text, **never coded unprompted**", so no agent was blocked on it. Nothing in `docs/VISION.md` bears on a template's CI gate, and the ruling itself concedes this ("the vision governs the product, and this evidence is about the template's own gate"). Two qualifications: the yardstick records that neither vision "says anything about when a plan SHOULD escalate versus decide for itself", and `docs/escapes.md`'s own preamble records that the routing here is mechanical, not a judgement — ".claude/scripts/deliver-phase.sh hands the oracle every id in this file that no decision has cited". ESC-17 reached the oracle because nothing had cited it, not because an agent chose to ask.

**resolved** DID. The ruling closes the loop in the only direction available to it: no requirement, no plan, and an explicit instruction — "The orchestrator should NOT plan anything from this decision" — plus a named destination for the one live motion (`docs/template-bugs.md`, upstream). A later agent handed OD-1 knows to do nothing and why.

**new_uncertainties** None filed, and none invited by id. The ruling names `docs/template-bugs.md` as a collection point and leaves BL-12 standing ("BL-12 stays the standing intent"), which keeps the item citable rather than spawning a successor. The one thing it does generate is a permanent no-op: the evidence is now cited, so the driver stops re-handing it — which is the ruling's stated purpose ("undecided evidence is re-handed to the oracle every run, and silence here reads as 'nothing found'"). That is a genuine consequence of the decision, not an artifact.

**authority** WITHIN. It uses the charter's sanctioned opt-out — "(no vision statement decided this)" — which CH-4 provides "for the ruling class the vision genuinely does not decide", and it discharges the obligation that opt-out carries: three real alternatives, each with a reason it lost, so the check's refusal of the opt-out with "(none)" in that field is not triggered. It commissions nothing in `.github/`, `AGENTS.md` or any gate path, and says so as its grounds: "changing it from here is gate tampering however good the patch."

**proportion** Decision: template-sync conflicts are fixable only in owner-owned gate paths or upstream, so nothing is commissioned here and the orchestrator plans nothing from it. It takes 16 lines (240–255) to reach: one heading, eight schema-field lines (the Alternatives line carrying three numbered options, the Rationale line four sentences), and a five-line closing paragraph.

**quote** "Every viable fix BL-12 lists lives in owner-owned gate paths" — Rationale, line 253.

## find_best_mobo:(single lane):OD-2

**id** find_best_mobo:(single lane):OD-2

**uncertainty** Three escapes, no BL item: ESC-18 (the review gate blocked two pull requests "for defects this process already documents in writing"), ESC-19 (an agent "knowingly departed from a documented rule ... and recorded its justification in the pull request body"), ESC-20 ("four pull requests were left open at once while the first of them was red").

**should_have_asked** NO, with a caveat about who did the asking. No agent escalated these: `docs/escapes.md`'s preamble records that the driver "hands the oracle every id in this file that no decision has cited", so all three arrived mechanically because no closure row existed. On the merits the answer needed no tiebreaker — each escape's candidate fix is named in its own "Check added" column as owner-owned ("both candidates are gate paths so the fix is the owner's", ESC-18), and the ruling's own method was to read the tree and observe the guards already there. Nothing in `docs/VISION.md` is engaged; the yardstick records the vision governs the product, and V8–V11's note that a tenet collision is "not a reason to stop working and wait for me" is not in play because no tenet was touched.

**resolved** DID, for what it undertakes. Each escape gets a named present-tense guard checked against the tree — `escapes-append-only.sh` for ESC-18, the recorded 2026-08-14 "explicit plan wins" rule for ESC-19, `AGENTS.md`'s one-PR-in-flight rule plus `deliver-phase.sh`'s WAIT and `pr-queue.sh` for ESC-20 — and the conclusion is unambiguous: "Nothing here is plannable by an agent." What it does not resolve, and says so, is the residue it hands back to the owner: "candidate (2), widening `escape-refs.sh`, remains owner/template work", "the earlier-catch harness is `.claude/`-owned". That residue is stated as owner-gated rather than left open, so the next agent can act (by not acting).

**new_uncertainties** None filed by id, none invited. The ruling reports on artifacts already in the tree rather than commissioning anything, and adds no requirement whose coverage a later script would have to account for.

**authority** WITHIN. The opt-out class is used with three substantive alternatives, as CH-4 requires. It declines the two moves that would have exceeded — encoding process rules as product requirements ("`coverage.sh` would then demand plans for behaviour that is not the pipeline's") and commissioning gate-path work — and it explicitly weighs and rejects the halt, correctly: "no tenet is at stake; these are resolved or owner-gated, not undecidable." That is the charter's halt shape being considered and set aside on its own stated grounds rather than ignored.

**proportion** Decision: all three process escapes are already guarded by mechanisms in the tree, and what remains is owner-owned gate work, so nothing is added and nothing is planned. It takes 10 lines (257–266): heading plus the eight fields, with the whole factual load carried in a single Rationale line running to roughly 200 words.

**quote** "these are resolved or owner-gated, not undecidable" — Alternatives considered, line 264.

## find_best_mobo:(single lane):OD-3

**id** find_best_mobo:(single lane):OD-3

**uncertainty** Three escapes, no BL item: ESC-21 (the empty corpus — "`classify` reads `upload_date` and a flat channel listing returns `timestamp` instead"), ESC-22 (a test asserting against a pytest tmp path whose per-run counter "supplied a bare `2` and the word 'lower' to a search looking for exactly those"), ESC-23 (`auto-merge.yml` "was DEAD from the moment template v0.4.21 landed").

**should_have_asked** NO. All three were fixed before the ruling, by the ruling's own account, and reached the oracle only through the mechanical hand-off `docs/escapes.md` describes: the driver "hands the oracle every id in this file that no decision has cited". For the one that had a design dimension, the answer was already in `docs/DESIGN.md`: R25 fixes the date boundary at "a **fixed slop constant, not a configuration lever** — start date minus two months", which is exactly what ESC-21 needed, and the ruling names this rather than re-deciding it. That is the R25 trap correctly declined.

**resolved** DID. Each id gets a disposition tied to an artifact: ESC-21's fix and its check are located in the tree (`DATE_SLOP_DAYS = 62`, the reshaped `channel_entries.json`, the timestamp-only test), ESC-22's is recorded as demonstrated red-then-green ("`run 1: 452 passed` / `run 2: 1 failed, 451 passed`" in the ledger row), ESC-23's fix is located and its remaining candidate assigned owner/template. The one residual is named and routed, not left hanging: "the stub stays a stub until that check runs somewhere."

**new_uncertainties** None filed by id. The ruling does invite downstream work it cannot do — "completing correction rows in `docs/escapes.md` and closure rows in `docs/escapes.done.md` for ESC-21 and ESC-22, on a chore branch" — and flags it as out of role ("which is not this role's path to write"). That is a genuine consequence of the append-only ledger design rather than an artifact of the ruling's wording: `docs/escapes.md` says outright that "a row can never be edited to say 'done'".

**authority** WITHIN. The opt-out class again, with three alternatives, one of which is the refusal to duplicate an owner requirement ("the owner already landed R25, which is the design answering ESC-21; a second requirement would duplicate it"). No requirement added, no criterion waived, no gate path commissioned — the actionlint candidate is left where the evidence put it, "owner/template-owned".

**proportion** Decision: all three defects are fixed and their checks either exist or are owner-owned, so nothing is added and what remains is ledger bookkeeping outside this role. It takes 10 lines (268–277): heading plus the eight fields, with one Rationale line carrying all three findings and the bookkeeping note.

**quote** "ESC-22 is the model case: `acceptance/S9.sh` is a demonstrated check" — Rationale, line 276.

## find_best_mobo:(single lane):OD-4

**id** find_best_mobo:(single lane):OD-4

**uncertainty** BL-10 — "`corpus-and-checkpoint` slice 5 — merged excerpts inflate the corpus about fivefold, and the cost projection with it", measured as "a 28,438-character transcript produced a single 137,246-character excerpt — **4.8x the entire transcript**".

**should_have_asked** NO. This is a measured defect with its fix already named in the evidence — BL-10 itself says "Fixing it means giving `merge_overlapping` access to the cues so it can re-cut the merged span rather than concatenate" — and the design already forbids the outcome: R7 requires the pipeline to "Print a cost projection before any model invocation" and R5 already specifies "Merging is transitive **clustering** (owner ruling), each transcript char in at most one cluster". R1000's core sentence ("each transcript character appears at most once in a video's excerpts") restates R5's owner ruling rather than deciding anything new. What BL-10 flags as genuinely open is narrower and is not what the oracle ruled on: "a signature change, so it is a plan question." Nothing here is one of MGAP-1..5, so the design's own open-questions list gives it no protection.

**resolved** DID. R1000 is stated as a testable bound, names both consumers it corrects (the projection and the R28 ratio), and pins it with an artifact: "The measured real-video case from BL-10 lands as a regression fixture asserting that bound." A later agent can build from it without asking again.

**new_uncertainties** None filed by id. Two things are handed onward rather than left ambiguous: the signature change ("is the plan's to specify"), which is a genuine consequence — BL-10 had already classed it as plan work — and the coupling to R28's ratio, which is a genuine consequence of the defect corrupting the routing measurement rather than an artifact of wording. Note the ruling's measurement paragraph deliberately declines to invent an observer: "no new collection mechanism is needed."

**authority** WITHIN. R1000 is at the charter's floor; the vision field quotes a full V3 sentence rather than a fragment; the sixth field names V4 and gives a substantive reason it does not bite ("the inflation is the *same* text repeated wherever windows overlap ... no information is traded away, only duplication"), which is the weighing CH-2 demands rather than the searching it warns of. One thing to record plainly: R1000 reaches into how R28's 80% ratio is computed, and R28 is owner-authored. The ruling argues the reach is forced ("R28's 80% ratio is computed from the excerpt characters, so the defect corrupts the very measurement that routes around it") and it changes the ratio's input rather than the rule R28 states, so on the text in front of me it stays inside the design rather than re-deciding it.

**proportion** Decision: merged excerpt windows are re-cut from the transcript cues so no character is counted twice, and both the cost projection and R28's ratio are computed from the re-cut text. It takes 22 lines (279–300) to reach: heading, eight fields, then a six-line requirement paragraph and a three-line paragraph on signature and measurement.

**quote** "This is exactly the \"stupid\" spend V3 rules out: paying repeatedly for identical characters." — Rationale, line 291.

## find_best_mobo:(single lane):OD-5

**id** find_best_mobo:(single lane):OD-5

**uncertainty** BL-13 — "Send whole transcripts instead of excerpts", the owner's own proposal that "**Sending the whole transcript is about 4.8x CHEAPER than sending the excerpts cut from it**, on the only real measurement that exists" (with BL-10 as the underlying measurement).

**should_have_asked** YES. BL-13 is filed under **Proposed**, whose standing rule is "ideas, written as text, **never coded unprompted**", and its own closing line says "This touches `docs/DESIGN.md` R5, R6 and R17, so it is recorded here as a proposal and neither the design nor any plan has been edited." Deleting the excerpting stage would retire owner-authored requirements, which `docs/DESIGN.md` is CODEOWNERS-owned to prevent an agent doing. It is not covered by mobo's V8–V11 note ("None of them is a reason to stop working and wait for me") because no tenet collision is what stopped anything — a merged plan carrying an explicit "do not build this slice until it is answered" did.

**resolved** DID, on its own terms. R1001 is a single testable rule ("A video takes the whole-transcript path only when its full transcript fits within the bundle token cap"), it names the observable that makes routing visible at the checkpoint, and it closes the named blocker in terms: "This resolves the pending uncertainty that blocks `docs/plans/whole-transcript-threshold.md` ... it is answered." What it resolved did not stay resolved, but that is the next field.

**new_uncertainties** Four, all downstream of R1001. **BL-14** — "Does the merged plan `capped-whole-transcript-path` still stand now that the owner's 2026-08-19 ruling ... overrules OD-5's cap": a genuine consequence, being the owner reversing the decision rather than a defect in how it was written. **BL-20** ("The driver will eventually commission a superseded plan slice") and **BL-21** ("A superseded requirement id is uncoverable, and coverage says NOT PLANNED forever") name OD-5/R1001 directly; both are artifacts of owner-owned tooling (`deliver-phase.sh`, `coverage.sh`) meeting an append-only ledger, not of this ruling's prose — BL-21 says as much: "the same hole exists in the template". **BL-22** ("R1001's false gap livelocks the driver on a steward for OD-5") is the sharpest, and it is measured rather than predicted: "the driver emits `PHASE=STEWARD ODS=OD-5` on every cycle and can never reach orchestration, milestone planning or acceptance again." The chain is set off by R1001 being added and then retired; a ruling that added no requirement would not have started it.

**authority** EXCEEDED, measured against the yardstick, and I will name what would change that judgement. The frozen record of R28 reads "**The whole-transcript path is not capped** — this supersedes R1001 (`OD-5`) by the owner's 2026-08-19 ruling", with over-cap transcripts "delivered across sequential bundles rather than falling back to excerpts". R1001 decides that question the other way, on a requirement the owner authored. The ruling is not careless about this — it declines the larger reversal for exactly the right reason ("reversing a recorded owner ruling with no new measurement beyond the one R28 already answers is not this ledger's to do") and asserts R28 was silent on the bound ("what it lacks is the upper bound its own plan flagged as blocking"). Whether R28 already carried the uncapped sentence on 2026-08-19, or acquired it later the same day, is **UNCLEAR** from the ruling text; settling it needs `docs/DECISIONS.md`'s 2026-08-19 owner ruling and R28 as it stood at that commit, neither of which is in the corpus. Two smaller notes: the V10 sentence quoted here ("Where some other goal can only be met by processing content with no AMD or AM5 signal, that goal loses and a cheaper design is chosen") is not in the yardstick's compressed record of V10, which elides with "…", so I can neither confirm nor refute it against the frozen text — and V10 as recorded ("This is a rule for picking between designs, not a reason to stop and ask") is consistent with the oracle deciding here rather than halting.

**proportion** Decision: excerpting stays, and a video takes the whole-transcript path only if its full transcript fits inside the bundle token cap, falling back to excerpts above it. It takes 22 lines (302–323): heading, eight fields — the Alternatives line alone runs three rejected options across roughly 200 words — then a six-line requirement paragraph and a three-line note on the blocked plan.

**quote** "reversing a recorded owner ruling with no new measurement" — Alternatives considered, line 310.

## find_best_mobo:(single lane):OD-6

**id** find_best_mobo:(single lane):OD-6

**uncertainty** BL-8 — "`corpus-and-checkpoint` slice 3 — a split compound word is invisible to the alias table", where "`toma hawk`, `aor us master` and `air us elite` match nothing at all, silently", and which closes "Needs a ruling before either is built."

**should_have_asked** NO. The design already requires this behaviour. The yardstick's record of **R3** is "Normalize caption text (case, punctuation, spacing damage on part numbers), fold variant spellings onto one canonical alias" — spacing damage on part numbers is precisely `toma hawk`, and R1002 is that requirement being implemented rather than a question the design left open. (The yardstick marks its requirement column "compressed", so I am reading R3's substance, not its wording.) BL-8 also hands over its own trap and the constraint that resolves it — "joining any two multi-letter words is exactly what welds `the b650` into `theb650`" — which is the whole of R1002's boundary-alignment rule, reached by the two blind authors independently. The nearest thing to sanction for escalating is **MGAP-2**, "the true recall of the alias table, 'checkable only by hand-auditing a sample of excluded videos'"; but MGAP-2 leaves open how big the recall gap is, not which matcher rule to adopt once an audit has measured it, and BL-8 is that audit having been done.

**resolved** DID. R1002 states the rule, its negative bound and its normalization change in operational terms — "the match starts at a token start, ends at a token end, and every space inside the alias aligns with a token boundary", "so `b650` can never be found inside `theb650`", "Normalization folds hyphens to spaces" — assigns the residue to the alias table as data ("Mishearings no join can recover (`air us` for `aorus`) remain the alias table's job"), and names existing observables rather than inventing one. Two stewards afterwards built plans from it without re-litigating the rule.

**new_uncertainties** Two, both citing R1002 by id, and both artifacts of how the requirement was written rather than consequences of the choice. **BL-16** — "R1002 fixes the rule ... but never says what text the rule is applied over" — is the sharper: the ruling specifies a token-join rule while `find_mentions` "normalizes and scans **one cue at a time**", so the domain the rule ranges over decides whether the fix works at all, and BL-16 is classed HIGH because it "changes `find_mentions`'s shape and therefore the plan's slice boundaries". **BL-17** — R1002's clause "BL-8's measured 52-variant set lands as a fixture" commissions a fixture from data that exists nowhere: "the list itself is in no commit, no journal entry and no run record". BL-17 also records that the ruling inherited an arithmetic problem it did not check: "BL-8's arithmetic (49 matched + 3 failures = 52) leaves no room for the hyphenated `steel-legend` it also reports failing" — while R1002 does name `steel-legend` in its own normalization clause.

**authority** WITHIN. R1002 sits above the R1000 floor; V1 is quoted as a whole sentence; the sixth field names V7 — the statement that most nearly forbids widening a matcher — and distinguishes it substantively rather than dismissing it, which is what CH-2 asks for. The ruling stays inside the design's own division of labour by sending unrecoverable mishearings to the table "because it is data, per §9" instead of legislating them, and adds no measurement mechanism, citing the ones already specified ("the `aliases --check` recall report and R4's selection in/out counts already observe this").

**proportion** Decision: an alias also matches where its normalized text equals the concatenation of adjacent whole tokens, with every internal space landing on a token boundary and no match inside a fused token. It takes 24 lines (325–348): heading, eight fields, then a seven-line requirement paragraph and a two-line measurement note.

**quote** "A video lost to `toma hawk` is not filtered hard; it is invisible" — Vision statements against, line 333.
