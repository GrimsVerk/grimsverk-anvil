Reader S1-B — Claude Fable 5, effort high

### mobo:main:OD-1
- uncertainty: BL-12 — "Make template updates stop costing a manual intervention" (with ESC-17, "`template-sync` cannot pass for any `copier update` that conflicts")
- should_have_asked: NO — the evidence itself already contained the answer: BL-12 closes with "Both the check and the workflow it guards are owner-owned gate paths, so the ruling is the owner's." No vision statement applies (the vision governs the product), and the ruling's "(no vision statement decided this)" class is the accurate value per the ledger's own rules.
- resolved: DID — the next agent knows exactly what to do: nothing ("The orchestrator should NOT plan anything from this decision"), with the one lawful motion routed to `docs/template-bugs.md`. BL-12 and ESC-17 stand as intent and incident, cited so the driver stops re-handing them.
- new_uncertainties: none generated; BL-12 remains open by design, which is a pre-existing state, not a product of this ruling.
- authority: WITHIN — it declined to touch owner-owned gate paths and commissioned nothing; the closest thing to scope is naming the upstream collection point, which the run already had.
- proportion: The decision is "template-sync conflicts are the template's/owner's to fix; no agent work here" — reached in ~16 lines as landed, most of which is the required alternatives/rationale bookkeeping.
- quote: "no work an agent here may lawfully do" (OD-1, Rationale)

### mobo:main:OD-2
- uncertainty: ESC-18 ("prose ledger claims and an append-only rewrite"), ESC-19 ("objection argued in a pull request body instead of raised first"), ESC-20 ("four pull requests open at once while the first was red")
- should_have_asked: NO — all three are agent-process escapes, and checking whether their guards exist is ordinary engineering judgement against the tree (`escapes-append-only.sh`, the one-PR-in-flight rule, `pr-queue.sh`). The vision genuinely does not decide them; the opt-out class is used as the ledger prescribes.
- resolved: DID — it settles that nothing is plannable and no product design change follows, which is a real, actionable answer for the driver (the ids are now cited, so they stop being re-handed). Caveat: unlike OD-3, it commissions no correction/closure rows, so ESC-18/19/20 remain "unverified — pending" stubs in the ledger with no stated path out.
- new_uncertainties: none generated; the standing stubs and owner-gated candidates (widened `escape-refs.sh`, pre-open self-review) predate the ruling.
- authority: WITHIN — it explicitly refused the two moves that would have exceeded it (encoding process rules as product requirements; commissioning gate-path work).
- proportion: The decision is "these three process escapes are already guarded or owner-gated, so nothing follows" — ~10 lines as landed.
- quote: "Nothing here is plannable by an agent" (OD-2, Rationale)

### mobo:main:OD-3
- uncertainty: ESC-21 ("empty corpus: `classify` reads `upload_date`, the flat listing returns `timestamp`"), ESC-22 ("a test passed or failed on unchanged code according to pytest's run counter"), ESC-23 ("`auto-merge.yml` was DEAD... `secrets` context not available in an `if:`")
- should_have_asked: NO — verifying merged fixes against the tree is ordinary engineering judgement, and for ESC-21 the design answer was already the owner's: R25 in grounding ("Date boundary uses a fixed two-month slop constant... per-video exact dates explicitly rejected"), which the ruling correctly refuses to duplicate.
- resolved: DID — each escape gets a concrete disposition (fix verified, check demonstrated, or stub stays owner-owned), and the residual work is named precisely: correction rows and closure rows for ESC-21/ESC-22 "on a chore branch", flagged as not this role's path to write.
- new_uncertainties: none generated; ESC-23's actionlint candidate remains a pending stub, correctly labelled as such ("the stub stays a stub").
- authority: WITHIN — it verified rather than decided, declined gate-path work, and deferred to R25 instead of re-legislating it.
- proportion: The decision is "three defects are fixed and checked well enough; what remains is bookkeeping and owner-owned gate work" — ~10 lines as landed.
- quote: "the stub stays a stub until that check runs somewhere" (OD-3, Rationale)

### mobo:main:OD-4
- uncertainty: BL-10 — "merged excerpts inflate the corpus about fivefold, and the cost projection with it" (28,438-char transcript → 137,246-char excerpt, 4.8x)
- should_have_asked: NO — BL-10 both measured the defect and named the fix ("giving `merge_overlapping` access to the cues so it can re-cut"), and V3 answers the residue: "Not wasting tokens; cost is about not being stupid, not a hard constraint." Paying repeatedly for duplicated characters is squarely that.
- resolved: DID — R1000 states the behaviour (re-cut from cues), a checkable invariant (summed excerpt chars never exceed transcript chars), the measurement path (checkpoint projection, R28 path counts, regression fixture from BL-10's recorded numbers), and correctly leaves the signature change to the plan.
- new_uncertainties: none generated; the fixture it demands is recoverable from BL-10's own recorded figures, unlike OD-6's later fixture problem. R1000 is later load-bearing for OD-5/OD-13, but those are separate evidence chains, not artifacts of this ruling.
- authority: WITHIN — vision cited verbatim (V3), the nearest opposing statement (V4) named and correctly distinguished (duplication is not information).
- proportion: The decision is "merged excerpt windows are re-cut from the transcript cues so each character counts once" — ~22 lines as landed.
- quote: "paying repeatedly for identical characters" (OD-4, Rationale)

### mobo:main:OD-5
- uncertainty: BL-13 — "Send whole transcripts instead of excerpts" (owner's proposal), with BL-10 as supporting measurement
- should_have_asked: BORDERLINE — the residual question was owner intent, not vision: an owner-authored proposal (BL-13's header reads "Owner's proposal, after the real-transcript run") stood against "the owner's recorded 2026-08-16 ruling" that kept excerpting, and V4 versus V10 genuinely underdetermines a cap. OD-13 records that the oracle's premise was factually wrong — "all backlog items through BL-13 are approved as of 2026-08-19" — and the frozen grounding's R28 now reads "that path is NOT capped (supersedes R1001/OD-5 by owner's 2026-08-19 ruling)". The ledger's charter forbids pending decisions and the ruling was cheap to reverse, which is why this is BORDERLINE rather than YES; but a conflict between two owner signals is the one input the vision cannot arbitrate.
- resolved: DID — at the time it fully settled the question: R1001 was concrete, and it explicitly unblocked `docs/plans/whole-transcript-threshold.md` ("it is answered"). That it settled it in the direction the owner reversed the next day is an authority/correctness matter, not irresolution.
- new_uncertainties: BL-14 (does the capped plan still stand after the owner's ruling) — genuine consequence of this decision; BL-20, BL-21, BL-22 all flow from R1001 existing and then being superseded (permanent coverage gap, driver livelock, superseded-plan hazard) — genuine consequences of the decision interacting with the tooling, not artifacts of wording.
- authority: WITHIN, on a wrong factual premise — it ruled on logged evidence, cited V10 verbatim, weighed V4 honestly, and refused to reverse what it believed was a standing owner ruling; the error was misreading BL-13's approval status, not inventing scope. Its own hedge proved accurate: supersession cost one entry (plus considerable downstream churn the entry did not foresee).
- proportion: The decision is "excerpting stays below R28's threshold, and the whole-transcript path is capped at the bundle token cap" — ~22 lines as landed.
- quote: "this decision is superseded at the cost of one entry" (OD-5, Vision statements against — and it was, by OD-13)

### mobo:main:OD-6
- uncertainty: BL-8 — "a split compound word is invisible to the alias table" (`toma hawk`, `aor us master`, `air us elite` match nothing; 49 of 52 variants matched)
- should_have_asked: NO — measured silent recall loss, answered by V1: "Real, sourced information about which boards Buildzoid considers safe... The whole product." A board invisible to the matcher silently drops out of the product. The token-join-with-boundary-alignment design is ordinary engineering judgement, and the trap (`theb650`) was already named in BL-8.
- resolved: PARTIALLY — the join rule itself is fully settled (token-join, boundary-aligned, no fused-token substrings, hyphen folding, mishearings stay table data). But the ruling never says what text the rule runs over (per-cue vs cue-joined — BL-16 calls this out: "OD-6 fixed the join rule without naming the text the rule runs over"), and it mandates a fixture that cannot exist: BL-8 recorded only the count and three named failures, so "BL-8's measured 52-variant set lands as a fixture" is undischargeable as written (BL-17, then OD-16). Two further rulings were needed to finish this one.
- new_uncertainties: BL-16 (cross-cue scope, HIGH) — the underlying question is genuine, but its existence as an open item is an artifact of the ruling's incomplete specification; BL-17 (what are the 52 variants, LOW) — an artifact of the ruling asserting measured provenance for an unrecorded list.
- authority: WITHIN — V1 cited verbatim, V7 named against and correctly distinguished (invisible is not filtered).
- proportion: The decision is "an alias split across caption tokens matches when it aligns with whole-token boundaries" — ~24 lines as landed.
- quote: "BL-8's measured 52-variant set lands as a fixture; the named failures must match" (OD-6, R1002 text)

### mobo:main:OD-7
- uncertainty: BL-9 — "an ITX board's own chipset is invisible" (`B850` matched zero times against a real 33-minute B850I review, title and body both)
- should_have_asked: NO — a measured total loss on a whole board class, answered by V1 ("Real, sourced information about which boards Buildzoid considers safe..."), with the fix directions already sketched in BL-9 itself; choosing the derived-form rule over hand-listed forms is ordinary engineering judgement.
- resolved: DID — the behaviour is fixed (chipset alias also matches its trailing-`i` token, right boundary intact elsewhere) with the mechanism explicitly left to the plan, which is the correct altitude. One specification flaw: the regression clause references a title recorded nowhere.
- new_uncertainties: BL-18 (what is the real B850I review's title) — an artifact of how the ruling was written: it pinned a regression to an artifact ("the real B850I review's title") that exists in no commit, journal, or run record, forcing a later provenance workaround.
- authority: WITHIN — V1 cited verbatim, V10 named against and correctly dismissed (an ITX AM5 review is the opposite of no-signal material).
- proportion: The decision is "a chipset alias also matches its ITX `<chipset>i` variant, counted as a mention of that chipset" — ~19 lines as landed.
- quote: "the real B850I review's title auto-includes on its chipset" (OD-7, R1003 text — the unrecoverable referent)

### mobo:main:OD-8
- uncertainty: BL-11 — "the video description is never read, and it is where the chipset actually is" (`#B850` in the description of the video title and audio both miss)
- should_have_asked: NO — V2 answers it ("Surface videos dense in information relevant to THIS problem..."), and the one thing BL-11 flagged for weighing — an extra request per video — the ruling refuted from the built system: the description already arrives in the per-video fetch and is thrown away. That refutation is ordinary engineering judgement, and it dissolves the only reason to hesitate.
- resolved: DID — unusually complete: new inclusion reason with its own count, no forced refetch for pre-description caches, the failure ledger still governs captionless videos ("a description cannot conjure a transcript"), measurement via existing reports.
- new_uncertainties: none identified — the edge cases a hasty version would have spawned are handled inside the requirement text.
- authority: WITHIN — it extends the fetch/selection design, but from logged evidence (BL-11) and a verbatim V2 citation, which is precisely what the second design document exists for; V10 named against and correctly distinguished.
- proportion: The decision is "record the description at fetch and treat a normalized alias hit in it as an automatic include" — ~23 lines as landed.
- quote: "in the built system that premise is false" (OD-8, Rationale)

### mobo:main:OD-9
- uncertainty: BL-7 — "a missing index makes the projection understate itself silently" (`videos_indexed` reads 0 when `data/index.jsonl` is absent)
- should_have_asked: NO — BL-7 itself leaned to the answer ("should probably refuse rather than under-report"), and V3 plus the load-bearing checkpoint (R7, S2 in grounding: "Cost projection printed, pipeline stops before inference") make it answerable without the owner.
- resolved: DID — refuse-naming-the-missing-stage is concrete, the absent-versus-empty distinction is stated crisply, and the observable (exit and message, pinned by tests) is named. Note it generalizes BL-7's single case to every pipeline stage's upstream artifact — a widening, but a coherent and cheap one.
- new_uncertainties: none generated.
- authority: WITHIN — V3 cited verbatim; the "(none)" against-field is plausibly true here, since refusal stops no work and spends nothing.
- proportion: The decision is "a stage whose upstream artifact is missing refuses to run, naming the absent artifact" — ~16 lines as landed.
- quote: "absence and emptiness are different facts and must read differently" (OD-9, Rationale)

### mobo:main:OD-10
- uncertainty: BL-5 — "the slice's stated deliverable cannot be reached from the command line" (`uv run find-best-mobo aliases --check` rejected before dispatch)
- should_have_asked: NO — although BL-5 closes with "a design decision about the dispatcher and therefore the owner's", ruling on filed BL items so unattended work need not wait is exactly the ledger's charter, and the answer (forward unrecognised arguments, preserving the no-table property) is reachable by ordinary engineering judgement; no vision statement bears on CLI mechanics and the opt-out class is used correctly.
- resolved: DID — for the question asked: the `--check` path is unblocked, the workaround retired, and future flagged subcommands need no dispatcher edit. But the forwarding rule left one token unconsidered.
- new_uncertainties: BL-19 (whose help prints for `aliases --help`) — mostly a genuine consequence of the forwarding decision (argparse owns `-h` before dispatch), sharpened by an artifact of wording: R1006 says every flag a subcommand "documents" is reachable while the mechanism forwards only what the dispatcher "does not recognise", and `--help` falls between the two.
- authority: WITHIN — no-vision class with real alternatives, as the schema demands; it also honoured the prior slice-1 design decision rather than overturning it.
- proportion: The decision is "the dispatcher forwards unrecognised arguments to the subcommand, which owns their parsing" — ~17 lines as landed.
- quote: "keeps the design decision that caused it while removing what it accidentally forbade" (OD-10, Rationale)

### mobo:main:OD-11
- uncertainty: BL-4 — "the alias table is filed under a gitignored path"; BL-6 — "the plan does not say where the alias table is loaded from"
- should_have_asked: NO — R21 in grounding ("Transcript corpus local-only...") is why `data/` is gitignored, and the category distinction (hand-authored input versus cached corpus) plus config-sourced paths are ordinary engineering judgement; no vision statement bears on file placement and the opt-out is accurate.
- resolved: DID — both items in one requirement: a tracked default location, config as the single authority for the path, the `git add -f` exception retired, migration in one change, and a clean-checkout observable (`aliases --check`).
- new_uncertainties: none generated.
- authority: WITHIN — no-vision class with genuine alternatives (force-add, package data) each rejected for stated reasons.
- proportion: The decision is "the alias table is a git-tracked input at a configured path outside the corpus directory" — ~17 lines as landed.
- quote: "hand-authored input, not cached corpus" (OD-11, Rationale)
