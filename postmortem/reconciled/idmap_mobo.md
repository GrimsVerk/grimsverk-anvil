# idmap_mobo.md — id lookup table (find_best_mobo)

**This file is a lookup table for the glossing pass. It is not a finding.** Companion to the anvil `id-map.md`, same shape. Nothing here is resolved, ranked or reconciled.

## 0. What counts as a definition, and what counts as a headline

- **An `OD-<n>` definition** is a `## OD-<n> — …` heading in `docs/DESIGN.oracle.md`. Its headline is that heading line, verbatim.
- **A `BL-<n>` definition** is a `#… BL-<n> — …` heading or a `- **BL-<n>** — …` item in `docs/BACKLOG.md` (the file uses both forms). The cell shows **the item's first physical line, verbatim** — for list-form items that is a fragment, not the whole item, exactly as the anvil id-map handles them.
- Headline only, per the reconciliation brief: bodies are not reproduced here.

## 1. Documents read

find_best_mobo has no rounds; each lane defines an id at most once, so there is no cross-round section in this file. Read at the pinned commits (not branch tips):

| lane | branch | commit | path | ids defined |
| --- | --- | --- | --- | --- |
| local | `run/local` | `89351d71` | `docs/DESIGN.oracle.md` | OD-1…OD-22 (22) |
| web | `run/web` | `9525e3e6` | `docs/DESIGN.oracle.md` | OD-1…OD-18 (18) |
| local | `run/local` | `89351d71` | `docs/BACKLOG.md` | BL-1…BL-23 (23) |
| web | `run/web` | `9525e3e6` | `docs/BACKLOG.md` | BL-1…BL-22 (22) |

Key scheme, preserved as the mobo pass defined it: ids are unique per lane (`<lane>:<family>-<n>`); only the `F` family is namespaced `ledger-local/` and `ledger-web/`. `F` ids live in the operator ledgers, not in these two documents, and are not part of this table.

## 2. `OD-<n>` — every id defined on each lane

Cells are the definition's first line, verbatim (`line <n>` = line number in the file). Rows marked **differs** are the known text differences; both texts side by side, and the section bodies, are in `collision-check.md` on the postmortem_mobo branch — **not resolved here**.

| id | `run/local` | `run/web` | text |
| --- | --- | --- | --- |
| `OD-1` | line 240: ## OD-1 — Template-sync conflicts are the template's to fix; nothing is commissioned here | line 240: ## OD-1 — Template-sync conflicts are the template's to fix; nothing is commissioned here | headline identical |
| `OD-2` | line 257: ## OD-2 — The process escapes are answered by mechanisms that have since landed; the rest stays with the owner | line 257: ## OD-2 — The process escapes are answered by mechanisms that have since landed; the rest stays with the owner | headline identical |
| `OD-3` | line 268: ## OD-3 — Three fixed defects: the fixes and checks that exist are enough, and closure is bookkeeping | line 268: ## OD-3 — Three fixed defects: the fixes and checks that exist are enough, and closure is bookkeeping | headline identical |
| `OD-4` | line 279: ## OD-4 — Merged excerpt windows are re-cut from the cues, never concatenated | line 279: ## OD-4 — Merged excerpt windows are re-cut from the cues, never concatenated | headline identical |
| `OD-5` | line 302: ## OD-5 — Excerpting stays; the whole-transcript path is capped at the bundle token cap | line 302: ## OD-5 — Excerpting stays; the whole-transcript path is capped at the bundle token cap | headline identical |
| `OD-6` | line 325: ## OD-6 — An alias split across caption tokens still matches | line 325: ## OD-6 — An alias split across caption tokens still matches | headline identical |
| `OD-7` | line 350: ## OD-7 — A chipset's ITX variant counts as the chipset | line 350: ## OD-7 — A chipset's ITX variant counts as the chipset | headline identical |
| `OD-8` | line 370: ## OD-8 — The video description is recorded at fetch and matched at selection | line 370: ## OD-8 — The video description is recorded at fetch and matched at selection | headline identical |
| `OD-9` | line 394: ## OD-9 — A projection with a missing input refuses instead of understating | line 394: ## OD-9 — A projection with a missing input refuses instead of understating | headline identical |
| `OD-10` | line 411: ## OD-10 — Every subcommand flag is reachable from the CLI | line 411: ## OD-10 — Every subcommand flag is reachable from the CLI | headline identical |
| `OD-11` | line 429: ## OD-11 — The alias table is a tracked input at a configured path | line 429: ## OD-11 — The alias table is a tracked input at a configured path | headline identical |
| `OD-12` | line 447: ## OD-12 — A plan's contract names the module of every shared type | line 447: ## OD-12 — A plan's contract names the module of every shared type | headline identical |
| `OD-13` | line 465: ## OD-13 — OD-5 is superseded: the whole-transcript path is uncapped, and an over-cap transcript spans sequential bundles | line 465: ## OD-13 — OD-5/R1001 is superseded by the owner's ruling; the capped plan is re-cut to the clustering design before anything builds it | **differs** — see collision-check.md |
| `OD-14` | line 495: ## OD-14 — The zero-duration warning judges the listing shape, not the count | line 501: ## OD-14 — R1002's caption-split matching is per-cue; a split straddling two cues stays out of scope | **differs** — see collision-check.md |
| `OD-15` | line 521: ## OD-15 — R1002 applies within one cue; a cross-cue split is counted, never matched | line 525: ## OD-15 — R1002's variant fixture is the declared reconstruction, and the reconstruction is the reference set | **differs** — see collision-check.md |
| `OD-16` | line 549: ## OD-16 — R1002's variant fixture is a labelled reconstruction; the lost original is recorded as unrecoverable | line 553: ## OD-16 — R1003's regression title is the declared reconstruction, asserted by canonical and never by string | **differs** — see collision-check.md |
| `OD-17` | line 589: ## OD-17 — R1003's regression title is a labelled reconstruction; only the board name and the zero-`B850` property carry measured provenance | line 581: ## OD-17 — R1005 binds `aliases --check`: an absent cache refuses, an empty cache is reported as an empty corpus | **differs** — see collision-check.md |
| `OD-18` | line 633: ## OD-18 — `--help` after a subcommand is forwarded: the subcommand's help prints | line 610: ## OD-18 — After a subcommand name, `-h/--help` stays the dispatcher's; a subcommand parser never advertises it | **differs** — see collision-check.md |
| `OD-19` | line 654: ## OD-19 — `whole-transcript-threshold` slice 1 is superseded work no agent may build; closing the plan is the owner's edit | — not defined — | one lane only |
| `OD-20` | line 686: ## OD-20 — A superseded requirement id is design history, not unscheduled work: R1001's coverage gap is false and no plan may claim it | — not defined — | one lane only |
| `OD-21` | line 717: ## OD-21 — A steward dispatch for a decision whose every added requirement is superseded is false: the steward writes no plan, cites this decision, and stops | — not defined — | one lane only |
| `OD-22` | line 760: ## OD-22 — Stage B is planned now, at BL-23's boundary, and its calibration and spend readings are committed evidence | — not defined — | one lane only |

Defined on both lanes: **18** (OD-1, OD-2, OD-3, OD-4, OD-5, OD-6, OD-7, OD-8, OD-9, OD-10, OD-11, OD-12, OD-13, OD-14, OD-15, OD-16, OD-17, OD-18) · local only: OD-19, OD-20, OD-21, OD-22 · web only: none.

## 3. `BL-<n>` — every id defined on each lane

Cells are the definition's first line, verbatim (`line <n>` = line number in the file). Rows marked **differs** are the known text differences; both texts side by side, and the section bodies, are in `collision-check.md` on the postmortem_mobo branch — **not resolved here**.

| id | `run/local` | `run/web` | text |
| --- | --- | --- | --- |
| `BL-1` | line 80: - **BL-1** — **`corpus-and-checkpoint` slice 2 — a clean rerun leaves a stale failure | line 33: - **BL-1** — **`corpus-and-checkpoint` slice 2 — a clean rerun leaves a stale failure | headline identical |
| `BL-2` | line 86: - **BL-2** — **`corpus-and-checkpoint` slice 2 — the plan cannot express "no captions".** | line 39: - **BL-2** — **`corpus-and-checkpoint` slice 2 — the plan cannot express "no captions".** | headline identical |
| `BL-3` | line 91: - **BL-3** — **`corpus-and-checkpoint` slice 2 — the plan does not say which module a type | line 44: - **BL-3** — **`corpus-and-checkpoint` slice 2 — the plan does not say which module a type | headline identical |
| `BL-4` | line 95: - **BL-4** — **`corpus-and-checkpoint` slice 3 — the alias table is filed under a | line 48: - **BL-4** — **`corpus-and-checkpoint` slice 3 — the alias table is filed under a | headline identical |
| `BL-5` | line 100: - **BL-5** — **`corpus-and-checkpoint` slice 3 — the slice's stated deliverable cannot be | line 53: - **BL-5** — **`corpus-and-checkpoint` slice 3 — the slice's stated deliverable cannot be | headline identical |
| `BL-6` | line 113: - **BL-6** — **`corpus-and-checkpoint` slice 3 — the plan does not say where the alias | line 66: - **BL-6** — **`corpus-and-checkpoint` slice 3 — the plan does not say where the alias | headline identical |
| `BL-7` | line 117: - **BL-7** — **`corpus-and-checkpoint` slice 5 — a missing index makes the projection | line 70: - **BL-7** — **`corpus-and-checkpoint` slice 5 — a missing index makes the projection | headline identical |
| `BL-8` | line 123: - **BL-8** — **`corpus-and-checkpoint` slice 3 — a split compound word is invisible to the | line 76: - **BL-8** — **`corpus-and-checkpoint` slice 3 — a split compound word is invisible to the | headline identical |
| `BL-9` | line 139: - **BL-9** — **`corpus-and-checkpoint` slice 3 — an ITX board's own chipset is invisible.** | line 92: - **BL-9** — **`corpus-and-checkpoint` slice 3 — an ITX board's own chipset is invisible.** | headline identical |
| `BL-10` | line 149: - **BL-10** — **`corpus-and-checkpoint` slice 5 — merged excerpts inflate the corpus about | line 102: - **BL-10** — **`corpus-and-checkpoint` slice 5 — merged excerpts inflate the corpus about | headline identical |
| `BL-11` | line 162: - **BL-11** — **`corpus-and-checkpoint` — the video description is never read, and it is | line 115: - **BL-11** — **`corpus-and-checkpoint` — the video description is never read, and it is | headline identical |
| `BL-12` | line 177: ### BL-12 — Make template updates stop costing a manual intervention | line 130: ### BL-12 — Make template updates stop costing a manual intervention | headline identical |
| `BL-13` | line 207: ### BL-13 — Send whole transcripts instead of excerpts | line 160: ### BL-13 — Send whole transcripts instead of excerpts | **differs** — see collision-check.md |
| `BL-14` | line 421: - **BL-14** — Does the merged plan `capped-whole-transcript-path` still stand | line 202: - **BL-14** — Does the merged plan `capped-whole-transcript-path` still stand | headline identical |
| `BL-15` | line 243: ### BL-15 — The zero-duration warning cries wolf on every real run | line 211: - **BL-15** — Must OD-6/R1002's caption-split matching also recover a split that | **differs** — see collision-check.md |
| `BL-16` | line 430: - **BL-16** — Does R1002 (OD-6) have to recover an alias split across a **cue | line 227: - **BL-16** — What is BL-8's measured 52-variant set? R1002 says "BL-8's | **differs** — see collision-check.md |
| `BL-17` | line 454: - **BL-17** — What are BL-8's 52 measured caption variants? R1002 (OD-6) says | line 242: - **BL-17** — What title does OD-7/R1003's regression case use? R1003 says "the | **differs** — see collision-check.md |
| `BL-18` | line 472: - **BL-18** — What is the real B850I review's title? R1003 (OD-7) names the | line 256: - **BL-18** — Does OD-9/R1005 bind `aliases --check`? R1005 states its rule over | **differs** — see collision-check.md |
| `BL-19` | line 489: - **BL-19** — When `--help` follows a subcommand — `find-best-mobo aliases | line 271: - **BL-19** — After a subcommand name, does `-h/--help` belong to the | **differs** — see collision-check.md |
| `BL-20` | line 324: ### BL-20 — The driver will eventually commission a superseded plan slice | line 289: - **BL-20** — May the pipeline take a subscription-usage reading itself, or must | **differs** — see collision-check.md |
| `BL-21` | line 347: ### BL-21 — A superseded requirement id is uncoverable, and coverage says NOT PLANNED forever | line 307: - **BL-21** — What is "actual usage" in R8 and S3, and what does the reported | **differs** — see collision-check.md |
| `BL-22` | line 371: ### BL-22 — R1001's false gap livelocks the driver on a steward for OD-5 | line 325: - **BL-22** — Where does the corrected chars-per-token factor land, so that | **differs** — see collision-check.md |
| `BL-23` | line 15: - **BL-23** — **Build Stage B: extraction.** Stage A is complete and usable — | — not defined — | one lane only |

Defined on both lanes: **22** (BL-1, BL-2, BL-3, BL-4, BL-5, BL-6, BL-7, BL-8, BL-9, BL-10, BL-11, BL-12, BL-13, BL-14, BL-15, BL-16, BL-17, BL-18, BL-19, BL-20, BL-21, BL-22) · local only: BL-23 · web only: none.

## 4. What the collision-check report covers, and what this file adds

`collision-check.md` covers only the 6 OD ids and the BL ids whose text differs between lanes. This file adds the ids it says nothing about: the 12 identical ODs (OD-1…OD-12), the local-only OD-19…OD-22, and every BL id — so a later glossing pass has one lookup row for every OD/BL id on either lane.
