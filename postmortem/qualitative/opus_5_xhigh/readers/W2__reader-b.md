# Reader assessments — shard W2 (grimsverk-anvil run/web OD-6..OD-10) — reader-b

**Model:** Claude Opus 5. **Effort:** xhigh. **Run slug:** `opus_5_xhigh`.
Independent reading. This reader saw only its own shard, the frozen
`grounding.md`, the Oracle charter, the relevant backlog and escapes ledger, and
the worker logs and review artifacts around its own dispatches. It saw no other
reader's output and was not told another reader existed.

---

## grimsverk-anvil:run/web:OD-6

**id** grimsverk-anvil:run/web:OD-6

**uncertainty** BL-7 — "The single-shot output contract: what a successful result line contains, and which stream carries results as against errors and usage." (HIGH, filed by: plan)

**should_have_asked** BORDERLINE. The owner's test note reserves exactly three questions for the oracle — "output precision/rounding, the exact command-line syntax, and the batch-mode line format" — and the single-shot *line* contract is not one of them. BL-7 bundles two questions of different classes. The stream half was already answerable: R4 and R5 fix "error naming the offending input, exit non-zero" and "print usage, exit non-zero", and V2 — "Clear, honest errors come before feature breadth: refusing loudly beats guessing silently" — decides the rest; the ruling's own alternative (c) derives errors-to-stderr straight from V1/V6 with no genuine contest, which is what an answerable question looks like. The content half is thinner: §5 says only "print the converted value", which is a strong steer toward the bare value but not an answer about suffixes or echo, and the ruling identifies a real, already-landed contradiction — `od1-output-precision.md` asserted "the printed value field is exactly `100`" against a line format nothing had decided. That contradiction is genuine evidence, so escalating the content half was warranted; escalating the stream half was not.

**resolved** DID. R1002 states the contract in operational terms a next agent can build against — one line, `format(value, ".12g")`, no suffix, no echo, nothing else ever on stdout; errors and usage on stderr; a failed invocation writes nothing to stdout — plus two named assertions for `acceptance/S1.sh` and `acceptance/S3.sh`. The steward's `od5-convert-cli.md` was written directly off it and reported no residual guess on this point.

**new_uncertainties** No new BL ids were generated. The ruling deliberately preserves one — "the batch line format (R6) remains undecided in `docs/DESIGN.md` §11 and is not ruled here" — which is a genuine consequence of scoping the decision to what BL-7 asked, not an artifact; the §11 gap pre-existed the ruling. That self-scoping did shape BL-11, whose own text cites R1002's "governs single-shot output only" and frames the batch question as a tension with OD-6's "standard output carries results only" property. That tension is a real consequence of deciding the two modes separately, and it is the reason OD-10 had to re-weigh V1 rather than inherit OD-6. The obligations placed on `acceptance/S1.sh` and `acceptance/S3.sh` are commitments on unbuilt scripts, not uncertainties.

**authority** WITHIN. BL-7 exists on the default branch; R1002 is at or above R1000; both vision quotes are verbatim full sentences; the sixth field names a real opposing statement (V2) and argues it down rather than writing `(none)`. The Measurement section adds assertions to acceptance scripts rather than inventing a new mechanism, and cites the vision's durable-evidence clause for doing so — the clause that authorises adding the observer. It does not touch `docs/acceptance.md`, does not waive a criterion, and does not mark one passed. Assigning R1002 to the MVP `convert` milestone is requirement-setting on the milestone that actually does the work, not an edit to the owner-landed §12.

**proportion** The decision: on success `anvil` prints the formatted value alone on standard output, and errors and usage go to standard error while standard output stays empty. About 69 lines to reach it, of which roughly six are schema labels — so ~60 lines of decision content for a filed default that was granted verbatim as alternative (d). The length is not the schema's doing. It is defensible for a HIGH-risk external format that also carries a requirement text and a measurement obligation, but the 13-line alternatives block spends most of its length rejecting decorations (unit suffix, echoed request) nobody had proposed.

**quote** "`docs/DESIGN.md` §4 names the script author piping a thousand rows as a core user" — Alternatives considered, alternative (a). The load-bearing authority here is the design's use-case section, not the vision; the oracle's own run log says as much ("the vision never says who the output is *for*").
