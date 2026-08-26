# Did the review gate actually gate?

Pass three (GitHub API join), 2026-08-26. Source: GitHub REST API,
check runs on each PR's head SHA, joined against the pass-one events
files. All raw responses in `raw/`, per-PR records in `pr_checks.jsonl`.

**Definitions.** `merge_minus_review_end` = `merged_at` minus the latest
non-skipped `review` check `completed_at`, in signed seconds; negative
means the merge happened before the review finished.
`review_incomplete_at_merge` = a non-skipped `review` check run had no
`completed_at`, or a `completed_at` later than `merged_at`. Skipped
`review` runs are excluded — they never gated anything.

## Headline

**5 of the 78 merged pull requests merged before their review check
completed.** The gate held for the other 73, typically by 2–4 seconds.

| repo | lane | merged | review incomplete at merge |
| --- | --- | ---: | ---: |
| find_best_mobo | runner | 2 | **2** (#142, #144) |
| find_best_mobo | all other lanes | 44 | 0 |
| grimsverk-anvil | web | 22 | **3** (#23, #24, #25) |
| grimsverk-anvil | local | 10 | 0 |

Detail on the five:

| repo | PR | merged_at | merge − review start | merge − review end | review conclusion (after merge) |
| --- | --- | --- | ---: | ---: | --- |
| grimsverk-anvil | #23 | 2026-08-20T09:35:21Z | +9s | −58s | success |
| grimsverk-anvil | #24 | 2026-08-20T09:44:14Z | +5s | −76s | success |
| grimsverk-anvil | #25 | 2026-08-20T09:53:28Z | +3s | −80s | success |
| find_best_mobo | #142 | 2026-08-24T08:51:14Z | +2s | −176s | success |
| find_best_mobo | #144 | 2026-08-24T08:58:42Z | **−2s** | −140s | success |

Notes:
- The two mobo cases are lane `runner` and merged on **2026-08-24**,
  four days after the experiment window. They are real gate failures,
  but not inside the 2026-08-20 window.
- mobo **#144 merged 2 seconds before its review check even started.**
- Inside the 2026-08-20 window itself, every gate failure is on the
  **anvil web lane**: 3 of its 22 merges (#23–#25, 09:35–09:53Z).
- Merges that waited: anvil `merge − review end` was always 2–4s.
  mobo was 2s–42min (three merges over 60s: #105, #118, #119 — slow
  merges, not gate failures).
- 404s: **none**. All 91 requested PRs resolved (`not-found.jsonl` is
  empty).

## Claim comparisons — API vs the repos' own records

Resolved nothing; both values recorded side by side.

### Anvil web run report (`origin/chore/test-report-web:test-kit/reports/web.md`)

The round-4 "+2s / +3s" merge-vs-review claims. **All match the API.**

| PR | Report claims (web.md line) | API says | agree? |
| --- | --- | --- | --- |
| #46 | merge 13:30:34, review done 13:30:31 — 3s after (l.3153) | merged 13:30:34Z, review completed 13:30:31Z, +3s | yes |
| #48 | merge 13:38:48, review done 13:38:46 — 2s after (l.3154) | merged 13:38:48Z, review completed 13:38:46Z, +2s | yes |
| #49 | merge 13:47:00, review done 13:46:57 — 3s after (l.3155) | merged 13:47:00Z, review completed 13:46:57Z, +3s | yes |
| #56 | merge 16:55:57, review 16:55:54 — 3s (l.3263) | merged 16:55:57Z, review completed 16:55:54Z, +3s | yes |
| #11 | review success 08:19:02, merge 08:19:05 (l.2639, inside F33) | merged 08:19:05Z, review completed 08:19:02Z, +3s | yes |

### DISAGREEMENT — F33's "ten merged correctly before this one"

- **web.md, F33 (l.2599–2645):** PR #30 merged 10:46:44 while `review`
  ran; "Ten pull requests merged correctly before this one did not, so
  the defect is intermittent" — i.e. #30 was the first merge-into-the-gap.
- **API:** anvil **#23 (09:35:21Z), #24 (09:44:14Z), #25 (09:53:28Z)**
  — all earlier than #30's 10:46:44Z — each merged 3–9s after its
  review started and 58–80s before it completed. The defect was already
  firing an hour before F33's event, three times, and those three
  reviews later reported `success`, so nothing went red to make it
  visible.
- **Not resolved here.** But note the report's own escape hatch is not
  it: those three PRs are lane `web` in the pass-one events file.

### Untestable parts of F33

- PR **#30 itself is absent from the pass-one events files**, so under
  this pass's scope rule (fetch only numbers appearing in those files)
  it was not fetched. F33's central timeline (10:46:37 review start,
  10:46:44 merge, 10:49:15 failure) is therefore **unverified** by this
  pass. Also absent from the events files: anvil #26–#34, #36, #38–#41.
  That the top-severity finding's own PR is missing from the pass-one
  extraction is itself a coverage gap worth recording.

### Claim I was told to check but could not find

The tasking described "find_best_mobo's post-mortem material" claiming
"PRs #23–#28 merged 3–9 seconds after their review checks started, from
09:35:21Z", plus "a ledger correction blaming a later call was wrong by
about an hour". Searched every remote ref of **both** repos
(`git grep` for `09:35:21`, `#23`, "3–9 seconds", "correction",
"hour"): **that text does not exist in find_best_mobo**, and I did not
find it in grimsverk-anvil either. Two observations, recorded without
resolving:

1. The numbers are real, but they belong to **grimsverk-anvil**, not
   find_best_mobo: anvil #23 merged at exactly 09:35:21Z, +9s after
   review start; #24 +5s; #25 +3s. The API reproduces the claim's shape
   for #23–#25. #26–#28 are not in the events files and were not
   fetched, so the "#23–#28" span is confirmed only for #23–#25.
2. The "ledger correction wrong by about an hour" claim has no located
   source text, so there is nothing to pair the API against. The
   nearest on-record correction (anvil local.md l.1534) is about
   placeholder times `03:0xZ` corrected to 08:05Z — about five hours,
   not one, and about scaffold commits, not a call.

## Not found (404)

None. `not-found.jsonl` is empty. The hand-typed anvil ledger numbers
all resolved.
