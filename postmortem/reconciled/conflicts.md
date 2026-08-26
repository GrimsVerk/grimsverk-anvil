# conflicts.md — every unresolved pair, both values, both refs

Produced by `reconcile.py` on 2026-08-26. Nothing here is resolved: no side is picked, no values averaged, nothing dropped.

## A. Carried from the mobo coverage report (C1-C5)
Source: find_best_mobo postmortem_mobo@422fb3d5 docs/postmortem/2026-08-20-window/coverage.md, section 'Conflicts between sources'. Values transcribed verbatim.

### C1 — run stop times: machine log vs operator ledger

| run | `run.md` `Stopped` (lane `local`, tier `recorded`) | `local.md` `RUN STOPPED` row (lane `ledger-local`, tier `reconstructed`) | difference |
| --- | --- | --- | ---: |
| `20260820T085531Z` | `2026-08-20T09:24:57Z` | `2026-08-20T09:28:11Z` | +194 s |
| `20260820T102917Z` | `2026-08-20T11:08:20Z` | `2026-08-20T11:12:08Z` | +228 s |
| `20260820T112543Z` | `2026-08-20T13:49:30Z` | `2026-08-20T15:26:51Z` | **+5841 s (97 min)** |

Refs: `docs/runs/<run>/run.md` on `run/local@89351d71` vs `docs/runs/operator/local.md` on `chore/test-report-local@2f779a82`. Both values are present as events in `events_unified.jsonl` (repo `mobo`, lanes `local` and `ledger-local`).

### C2 — which pull requests run `20260820T085531Z` merged

| source | claim |
| --- | --- |
| `local.md` (`chore/test-report-local@2f779a82`) | "6 clean iterations, PRs #100-#103 merged" |
| `run.md` (`run/local@89351d71`) | eight iterations, three merges: #101, #102, #103 |
| `web.md` (`chore/test-report-web@bfc25c1a`) | PR #100 is the web lane's, base `run/web`, merged `08:59:00Z` |

Stated three ways; carried, not reconciled.

### C3 — `web.md` numbers two different findings `F21`

| ref | text |
| --- | --- |
| `web.md` line 723 | "the run hit the engine's usage allowance…" |
| `web.md` line 767 | "the detector's HIGH-uncertainty branch has never fired…" |

Both events are in `events_unified.jsonl` and both reference `ledger-web/F21`: `ledger-web-0062`, `ledger-web-0063`. One discrepancy carried as found: coverage.md says both notes say DUPLICATE; in events.jsonl only `ledger-web-0063` carries the DUPLICATE marker. Both statements stand.

### C4 — the runner file's date

The brief for the mobo pass says `runner-2026-08-20.md` was written during the window; its only commit `316ff10f` has committer date `2026-08-20T16:47:02Z` — after the window's last lane event (`15:46:33Z`, PR #141 merged) — and merged to `main` on 2026-08-24. Both facts stand; carried in the notes of the RN-1..RN-3 events.

### C5 — the two lanes' design and backlog layers

Six `OD` ids (OD-13..OD-18) and the backlog ids BL-13, BL-15..BL-22 carry different text on `run/local` vs `run/web`. Full side-by-side in the mobo `collision-check.md` (same branch/SHA as the coverage report); `idmap_mobo.md` here points at it and does not resolve it. One internal discrepancy carried as found: coverage.md C5 says "eight BL ids", collision-check.md lists **nine** (BL-13's difference is a sectioning artifact — its headline is identical and the diff under it is a following section heading). Both statements stand.

## B. Anvil cross-round finding-id collisions — 26 records
Source: grimsverk-anvil postmortem_anvil@76ea1a8f coverage.md §3c: finding headings whose id also heads a section in another round of the same lane. Whether each is the same finding restated or a reused number is a glossing decision, not made here. Grouped by id; every line is one record in `events_unified.jsonl`.

| lane | id_key | event_id (scoped id) | round | ts_utc | source | heading (raw) |
| --- | --- | --- | --- | --- | --- | --- |
| local | local:F10 | `local:0179` (local:3.1:F10) | 3.1 | — | `test-kit/reports/local.md:1329` | F10 — FIXED in v0.4.36 (ESC-57), confirmed live |
| local | local:F11 | `local:0178` (local:3.1:F11) | 3.1 | — | `test-kit/reports/local.md:1317` | F11 — FIXED in v0.4.36 (ESC-58), confirmed live |
| local | local:F12 | `local:0181` (local:3.1:F12) | 3.1 | — | `test-kit/reports/local.md:1423` | F12 — FIXED in v0.4.36 (ESC-59), confirmed live |
| local | local:F13 | `local:0182` (local:3.1:F13) | 3.1 | — | `test-kit/reports/local.md:1438` | F13 — NOT exercised this round; fix remains unconfirmed |
| local | local:F13 | `local:0396` (local:3.4:F13) | 3.4 | — | `test-kit/reports/local.md:2444` | F13 — FIXED in v0.4.41/42 (ESC-60), confirmed against exactly the scenario it was built for |
| local | local:F17 | `local:0382` (local:3.3:F17) | 3.3 | — | `test-kit/reports/local.md:2270` | F17 — FIXED in v0.4.41 (ESC-70), confirmed by this merge |
| local | local:F20 | `local:0432` (local:3.5:F20) | 3.5 | — | `test-kit/reports/local.md:2653` | F20 — FIXED in v0.4.42 (ESC-75), confirmed live |
| local | local:F5 | `local:0136` (local:2.2:F5) | 2.2 | — | `test-kit/reports/local.md:765` | F5 — FIXED in v0.4.35, confirmed live |
| local | local:F6 | `local:0138` (local:2.2:F6) | 2.2 | — | `test-kit/reports/local.md:787` | F6 — watch item for round 2.2 |
| local | local:F7 | `local:0137` (local:2.2:F7) | 2.2 | — | `test-kit/reports/local.md:779` | F7 — partly answered by round 2.1 |
| local | local:F7 | `local:0381` (local:3.3:F7) | 3.3 | — | `test-kit/reports/local.md:2225` | F7 — still present at v0.4.41 |
| local | local:F8 | `local:0135` (local:2.2:F8) | 2.2 | — | `test-kit/reports/local.md:748` | F8 — CLEARED at 01:2xZ |
| local | local:F9 | `local:0141` (local:2.2:F9) | 2.2 | — | `test-kit/reports/local.md:839` | F9 — CLOSED by owner ruling, 2026-08-20 |
| web | web:C1, web:F10 | `web:0698` (web:2.1:C1, web:2.1:F10) | 2.1 | — | `test-kit/reports/web.md:1122` | C1 — F10 stands: `pre-commit` is still not a scaffold dependency |
| web | web:C10, web:F22 | `web:0772` (web:3.1:C10, web:3.1:F22) | 3.1 | — | `test-kit/reports/web.md:1985` | C10 — F22 / licensing wording FIXED |
| web | web:C12, web:F27 | `web:0817` (web:3.2:C12, web:3.2:F27) | 3.2 | — | `test-kit/reports/web.md:2156` | C12 — F27 / ESC-61 FIXED: the escape-id namespace leak is gone |
| web | web:C13, web:F33 | `web:0834` (web:3.4:C13, web:3.4:F33) | 3.4 | — | `test-kit/reports/web.md:2715` | C13 — F33's cause: ESC-79, a shared ruleset that `--gate-branch` rebuilt |
| web | web:C2, web:F11, web:F12 | `web:0699` (web:2.1:C2, web:2.1:F11, web:2.1:F12) | 2.1 | — | `test-kit/reports/web.md:1139` | C2 — F11 and F12(a) CONFIRMED and FIXED in v0.4.34 |
| web | web:C4, web:F13 | `web:0701` (web:2.1:C4, web:2.1:F13) | 2.1 | — | `test-kit/reports/web.md:1190` | C4 — F13 is NOT fixed; both causes verified again at v0.4.34 |
| web | web:C5, web:F10 | `web:0737` (web:3:C5, web:3:F10) | 3 | — | `test-kit/reports/web.md:1567` | C5 — F10 / ESC-55 FIXED: `pre-commit` is now a scaffold dependency |
| web | web:C6, web:F12 | `web:0738` (web:3:C6, web:3:F12) | 3 | — | `test-kit/reports/web.md:1576` | C6 — F12(b) / ESC-52 FIXED: the credential probe now reads this platform correctly |
| web | web:C7, web:F18 | `web:0745` (web:3:C7, web:3:F18) | 3 | — | `test-kit/reports/web.md:1835` | C7 — F18 / ESC-54 FIXED: evidence collection is lane-scoped now |
| web | web:C8, web:F23 | `web:0770` (web:3.1:C8, web:3.1:F23) | 3.1 | — | `test-kit/reports/web.md:1952` | C8 — F23 / ESC-56 FIXED: `.pr-request.json` is now the plan carve-out's eighth member |
| web | web:C9, web:F24 | `web:0771` (web:3.1:C9, web:3.1:F24) | 3.1 | — | `test-kit/reports/web.md:1966` | C9 — F24 / ESC-57 FIXED: the CI CODEOWNERS step queries a ref and guards the count |
| web | web:F9 | `web:0678` (web:4:F9) | 4 | — | `test-kit/reports/web.md:578` | F9 — `gh auth status` reports the injected credential as invalid, while every real API call succeeds |
| web | web:R1, web:F36 | `web:0869` (web:3.6:R1, web:3.6:F36) | 3.6 | — | `test-kit/reports/web.md:3030` | R1 — 2026-08-20T13:00Z — an absolute home directory quoted inside F36 |

## C. Backlog reconciliation (TASK 4 checks)

### C.1 Unexplained filings / openings without a filing

The check ran against docs/BACKLOG.md at all four ground-truth commits and found **none**: every defined BL id is pre-window/seeded or opened by the stated rule, and every opening matches a defined id.

### C.2 BL ids cited by a ruling but never filed

The check ran over every `ruling_issued` event in both repos and found **none**: every BL id a ruling cites is pre-window/seeded or was opened by the stated rule. (Anvil rulings from rounds whose BACKLOG.md copy does not survive cite only seed-set ids, which exist in every round by construction — id-map.md §6.3.)
