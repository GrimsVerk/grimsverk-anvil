# gloss-report.md — pass two verification

Produced 2026-08-26 after the sequential merge of all 16 shards.

## The numbers that must reconcile

- output records: **1650** (expected 1650) — every `source_event_id` present exactly once (missing: 0, unexpected: 0)
- records with any original field changed: **0**
- empty glosses: **0**; "insufficient fields" glosses: **0**
- union of all `gaps` arrays: **0** (empty)
- ids glossed from the wrong repo's key: **0** (criterion for voiding a shard — no shard was voided)
- ids whose parenthetical text differs from the frozen table entry: **0**
- evidence-tier suffix violations ([ledger]/[derived]): **0**
- glosses over 25 words: **5** (web-0088, web-0092, web-0102, web-0108, web-0177)

### Bare ids in gloss text (first mention, per shard)

Strict count (id not immediately followed by a parenthetical): **138**. Most are a formatting variant, not a missing gloss — workers also wrote "(F2, lane branch update refusal)" with the id inside the parenthetical, and trailed one shared gloss after an id enumeration ("ESC-26, ESC-35 and ESC-45 (unresolved (template register))"). Counting those as glossed:

- first mentions with no gloss although a table entry exists: **97** — dominated by ESC ids inside enumerations, whose table gloss is the fixed string "unresolved (template register)"; no subject information is lost, but the letter of the first-mention rule is not met on these records.
- first mentions of ids with NO table entry for that repo: **33** — requirement ids named inside ruling and plan texts (R1000, R1001, R1–R8, …) that never appear in any record's `ids_referenced`, so step 1 has no key for them. They could not carry a parenthetical without inventing one.

Both lists, in full:

| kind | shard | event | id |
| --- | --- | --- | --- |
| entry exists | mobo-ledger-web | `ledger-web-0003` | ESC-14 |
| entry exists | mobo-ledger-web | `ledger-web-0013` | ESC-26 |
| entry exists | mobo-ledger-web | `ledger-web-0013` | ESC-35 |
| entry exists | mobo-ledger-web | `ledger-web-0013` | ESC-36 |
| entry exists | mobo-ledger-web | `ledger-web-0021` | R1008 |
| entry exists | mobo-ledger-web | `ledger-web-0026` | ESC-68 |
| entry exists | mobo-ledger-web | `ledger-web-0034` | R1002 |
| entry exists | mobo-ledger-web | `ledger-web-0039` | ESC-76 |
| entry exists | anvil-local-r3.1+3.2a | `local:0174` | F5 |
| entry exists | anvil-local-r3.1+3.2a | `local:0175` | ESC-57 |
| entry exists | anvil-local-r3.2b+3.3 | `local:0382` | ESC-70 |
| entry exists | anvil-local-r3.4+3.5+3.6 | `local:0396` | ESC-60 |
| entry exists | anvil-local-r3.4+3.5+3.6 | `local:0432` | ESC-75 |
| entry exists | anvil-local-rfinal+none | `local:0582` | F1 |
| entry exists | anvil-local-rfinal+none | `local:0582` | F2 |
| entry exists | anvil-local-rfinal+none | `local:0583` | F3 |
| entry exists | anvil-local-rfinal+none | `local:0583` | F4 |
| entry exists | anvil-local-rfinal+none | `local:0585` | F5 |
| entry exists | anvil-local-rfinal+none | `local:0587` | F6 |
| entry exists | anvil-local-rfinal+none | `local:0587` | F7 |
| entry exists | anvil-local-rfinal+none | `local:0589` | F8 |
| entry exists | anvil-local-rfinal+none | `local:0590` | F9 |
| entry exists | anvil-local-rfinal+none | `local:0594` | F10 |
| entry exists | anvil-local-rfinal+none | `local:0594` | F11 |
| entry exists | anvil-local-rfinal+none | `local:0596` | F12 |
| entry exists | anvil-local-rfinal+none | `local:0596` | F13 |
| entry exists | anvil-local-rfinal+none | `local:0601` | F14 |
| entry exists | anvil-local-rfinal+none | `local:0606` | ESC-36 |
| entry exists | anvil-local-rfinal+none | `local:0606` | ESC-21 |
| entry exists | anvil-local-rfinal+none | `local:0606` | F15 |
| entry exists | anvil-local-rfinal+none | `local:0608` | F16 |
| entry exists | anvil-local-rfinal+none | `local:0610` | F17 |
| entry exists | anvil-local-rfinal+none | `local:0615` | F18 |
| entry exists | anvil-local-rfinal+none | `local:0616` | ESC-65 |
| entry exists | anvil-local-rfinal+none | `local:0617` | F19 |
| entry exists | anvil-local-rfinal+none | `local:0617` | F20 |
| entry exists | anvil-local-rfinal+none | `local:0618` | ESC-40 |
| entry exists | anvil-local-rfinal+none | `local:0619` | ESC-77 |
| entry exists | anvil-local-rfinal+none | `local:0619` | ESC-67 |
| entry exists | anvil-local-rfinal+none | `local:0620` | ESC-76 |
| entry exists | anvil-local-rfinal+none | `local:0621` | F21 |
| entry exists | anvil-local-rfinal+none | `local:0621` | F22 |
| entry exists | anvil-local-rfinal+none | `local:0623` | F23 |
| entry exists | anvil-local-rfinal+none | `local:0623` | F24 |
| entry exists | anvil-local-rfinal+none | `local:0623` | F25 |
| entry exists | anvil-local-rfinal+none | `local:0628` | F26 |
| entry exists | anvil-local-rfinal+none | `local:0629` | F27 |
| entry exists | anvil-local-rfinal+none | `local:0630` | ESC-79 |
| entry exists | anvil-local-rfinal+none | `local:0630` | F28 |
| entry exists | anvil-local-rfinal+none | `local:0633` | F29 |
| entry exists | anvil-local-rfinal+none | `local:0633` | F30 |
| entry exists | anvil-web-r3.4+3.6+final | `web:0834` | ESC-79 |
| entry exists | anvil-web-r3.4+3.6+final | `web:0834` | F33 |
| entry exists | anvil-web-r3.4+3.6+final | `web:0847` | ESC-1 |
| entry exists | anvil-web-r3.4+3.6+final | `web:0855` | R1 |
| entry exists | anvil-web-r3.4+3.6+final | `web:0859` | BL-9 |
| entry exists | anvil-web-r3.4+3.6+final | `web:0861` | OD-8 |
| entry exists | anvil-web-r3.4+3.6+final | `web:0864` | BL-11 |
| entry exists | anvil-web-r3.4+3.6+final | `web:0866` | ESC-40 |
| entry exists | anvil-web-r3.4+3.6+final | `web:0871` | ESC-81 |
| entry exists | anvil-web-r3.4+3.6+final | `web:0872` | OD-1 |
| entry exists | anvil-web-r3.4+3.6+final | `web:0902` | BL-6 |
| entry exists | anvil-web-r3.4+3.6+final | `web:0902` | BL-7 |
| entry exists | anvil-web-rnone | `web:0984` | C1 |
| entry exists | anvil-web-rnone | `web:0984` | C4 |
| entry exists | anvil-web-rnone | `web:0988` | F21 |
| entry exists | anvil-web-rnone | `web:0989` | C5 |
| entry exists | anvil-web-rnone | `web:0989` | C6 |
| entry exists | anvil-web-rnone | `web:0993` | C7 |
| entry exists | anvil-web-rnone | `web:0993` | ESC-54 |
| entry exists | anvil-web-rnone | `web:0994` | F26 |
| entry exists | anvil-web-rnone | `web:0999` | C8 |
| entry exists | anvil-web-rnone | `web:0999` | C9 |
| entry exists | anvil-web-rnone | `web:0999` | C10 |
| entry exists | anvil-web-rnone | `web:0999` | ESC-56 |
| entry exists | anvil-web-rnone | `web:0999` | ESC-57 |
| entry exists | anvil-web-rnone | `web:1000` | F27 |
| entry exists | anvil-web-rnone | `web:1001` | C11 |
| entry exists | anvil-web-rnone | `web:1003` | C12 |
| entry exists | anvil-web-rnone | `web:1003` | ESC-61 |
| entry exists | anvil-web-rnone | `web:1004` | ESC-21 |
| entry exists | anvil-web-rnone | `web:1004` | ESC-36 |
| entry exists | anvil-web-rnone | `web:1005` | BL-5 |
| entry exists | anvil-web-rnone | `web:1009` | BL-8 |
| entry exists | anvil-web-rnone | `web:1012` | F32 |
| entry exists | anvil-web-rnone | `web:1015` | ESC-40 |
| entry exists | anvil-web-rnone | `web:1015` | ESC-17 |
| entry exists | anvil-web-rnone | `web:1017` | C13 |
| entry exists | anvil-web-rnone | `web:1017` | ESC-79 |
| entry exists | anvil-web-rnone | `web:1019` | F34 |
| entry exists | anvil-web-rnone | `web:1021` | C14 |
| entry exists | anvil-web-rnone | `web:1023` | F36 |
| entry exists | anvil-web-rnone | `web:1027` | C15 |
| entry exists | anvil-web-rnone | `web:1027` | C16 |
| entry exists | anvil-web-rnone | `web:1031` | F37 |
| entry exists | anvil-web-rnone | `web:1031` | ESC-76 |
| entry exists | anvil-web-rnone | `web:1033` | BL-10 |
| no entry | mobo-web-a | `web-0053` | F10 |
| no entry | mobo-ledger-local | `ledger-local-0003` | F1 |
| no entry | mobo-ledger-local | `ledger-local-0048` | F20 |
| no entry | mobo-ledger-local | `ledger-local-0049` | F21 |
| no entry | mobo-ledger-local | `ledger-local-0050` | F22 |
| no entry | anvil-local-r3.1+3.2a | `local:0181` | ESC-59 |
| no entry | anvil-local-rfinal+none | `local:0502` | R1000 |
| no entry | anvil-local-rfinal+none | `local:0506` | R1001 |
| no entry | anvil-local-rfinal+none | `local:0632` | ESC-69 |
| no entry | anvil-web-r3+3.1+3.2 | `web:0707` | R1000 |
| no entry | anvil-web-r3+3.1+3.2 | `web:0709` | V5 |
| no entry | anvil-web-r3+3.1+3.2 | `web:0792` | R1001 |
| no entry | anvil-web-r3+3.1+3.2 | `web:0798` | R1002 |
| no entry | anvil-web-r3+3.1+3.2 | `web:0798` | R4 |
| no entry | anvil-web-r3+3.1+3.2 | `web:0803` | R3 |
| no entry | anvil-web-r3+3.1+3.2 | `web:0803` | R6 |
| no entry | anvil-web-r3+3.1+3.2 | `web:0803` | R7 |
| no entry | anvil-web-r3+3.1+3.2 | `web:0803` | R8 |
| no entry | anvil-web-r3+3.1+3.2 | `web:0811` | R1003 |
| no entry | anvil-web-r3+3.1+3.2 | `web:0814` | R1004 |
| no entry | anvil-web-r3.4+3.6+final | `web:0853` | R1000 |
| no entry | anvil-web-r3.4+3.6+final | `web:0855` | R2 |
| no entry | anvil-web-r3.4+3.6+final | `web:0855` | R3 |
| no entry | anvil-web-r3.4+3.6+final | `web:0855` | R4 |
| no entry | anvil-web-r3.4+3.6+final | `web:0855` | R5 |
| no entry | anvil-web-r3.4+3.6+final | `web:0855` | R6 |
| no entry | anvil-web-r3.4+3.6+final | `web:0855` | R7 |
| no entry | anvil-web-r3.4+3.6+final | `web:0855` | R8 |
| no entry | anvil-web-r3.4+3.6+final | `web:0880` | R1001 |
| no entry | anvil-web-r3.4+3.6+final | `web:0881` | R1002 |
| no entry | anvil-web-r3.4+3.6+final | `web:0883` | R1003 |
| no entry | anvil-web-r3.4+3.6+final | `web:0884` | R1004 |
| no entry | anvil-web-r3.4+3.6+final | `web:0885` | R1005 |

## Unresolved ids, with reasons, split by repo

### mobo — 245 resolved, 77 unresolved

- **unresolved (duplicate id)** (1): `mobo:ledger-web/F21`
- **unresolved (not defined in this lane's documents)** (1): `mobo:web:R1008`
- **unresolved (template register)** (75): `mobo:local:ESC-17`, `mobo:local:ESC-18`, `mobo:local:ESC-19`, `mobo:local:ESC-20`, `mobo:local:ESC-201`, `mobo:local:ESC-21`, `mobo:local:ESC-22`, `mobo:local:ESC-23`, `mobo:local:ESC-26`, `mobo:local:ESC-35`, `mobo:local:ESC-36`, `mobo:local:ESC-40`, `mobo:local:ESC-42`, `mobo:local:ESC-43`, `mobo:local:ESC-45`, `mobo:local:ESC-48`, `mobo:local:ESC-49`, `mobo:local:ESC-50`, `mobo:local:ESC-51`, `mobo:local:ESC-52`, `mobo:local:ESC-53`, `mobo:local:ESC-54`, `mobo:local:ESC-55`, `mobo:local:ESC-56`, `mobo:local:ESC-57`, `mobo:local:ESC-58`, `mobo:local:ESC-59`, `mobo:local:ESC-60`, `mobo:local:ESC-63`, `mobo:local:ESC-66`, `mobo:local:ESC-67`, `mobo:local:ESC-68`, `mobo:local:ESC-69`, `mobo:local:ESC-70`, `mobo:local:ESC-71`, `mobo:local:ESC-72`, `mobo:local:ESC-73`, `mobo:local:ESC-74`, `mobo:local:ESC-75`, `mobo:local:ESC-76`, `mobo:local:ESC-77`, `mobo:web:ESC-14`, `mobo:web:ESC-17`, `mobo:web:ESC-21`, `mobo:web:ESC-26`, `mobo:web:ESC-35`, `mobo:web:ESC-36`, `mobo:web:ESC-40`, `mobo:web:ESC-45`, `mobo:web:ESC-48`, `mobo:web:ESC-49`, `mobo:web:ESC-50`, `mobo:web:ESC-51`, `mobo:web:ESC-52`, `mobo:web:ESC-53`, `mobo:web:ESC-54`, `mobo:web:ESC-55`, `mobo:web:ESC-56`, `mobo:web:ESC-57`, `mobo:web:ESC-58`, `mobo:web:ESC-59`, `mobo:web:ESC-60`, `mobo:web:ESC-63`, `mobo:web:ESC-66`, `mobo:web:ESC-67`, `mobo:web:ESC-68`, `mobo:web:ESC-69`, `mobo:web:ESC-70`, `mobo:web:ESC-71`, `mobo:web:ESC-72`, `mobo:web:ESC-73`, `mobo:web:ESC-74`, `mobo:web:ESC-75`, `mobo:web:ESC-76`, `mobo:web:ESC-77`

### anvil — 156 resolved, 89 unresolved

- **unresolved (defined in another round)** (13): `anvil:web:2.1:F10`, `anvil:web:2.1:F11`, `anvil:web:2.1:F12`, `anvil:web:2.1:F13`, `anvil:web:3.1:F22`, `anvil:web:3.1:F23`, `anvil:web:3.1:F24`, `anvil:web:3.2:F27`, `anvil:web:3.4:F33`, `anvil:web:3.6:F36`, `anvil:web:3:F10`, `anvil:web:3:F12`, `anvil:web:3:F18`
- **unresolved (duplicate id)** (5): `anvil:local:2.2:F6`, `anvil:local:2.2:F7`, `anvil:local:2.2:F8`, `anvil:local:3.2:F16`, `anvil:local:3.5:F25`
- **unresolved (round not preserved)** (13): `anvil:web:3.2:BL-5`, `anvil:web:3.2:BL-6`, `anvil:web:3.2:BL-7`, `anvil:web:3.2:BL-8`, `anvil:web:3.2:BL-9`, `anvil:web:3.2:OD-1`, `anvil:web:3.2:OD-2`, `anvil:web:3.2:OD-3`, `anvil:web:3.2:OD-4`, `anvil:web:3.2:OD-5`, `anvil:web:3.2:OD-6`, `anvil:web:3.2:OD-7`, `anvil:web:3.2:OD-8`
- **unresolved (round unknown)** (3): `anvil:web:?:BL-10`, `anvil:web:?:BL-5`, `anvil:web:?:BL-8`
- **unresolved (template register)** (55): `anvil:local:2.0:ESC-1`, `anvil:local:2.1:ESC-50`, `anvil:local:3.1:ESC-57`, `anvil:local:3.1:ESC-58`, `anvil:local:3.2:ESC-61`, `anvil:local:3.4:ESC-40`, `anvil:local:3.6:ESC-79`, `anvil:local:?:ESC-17`, `anvil:local:?:ESC-21`, `anvil:local:?:ESC-36`, `anvil:local:?:ESC-40`, `anvil:local:?:ESC-49`, `anvil:local:?:ESC-53`, `anvil:local:?:ESC-60`, `anvil:local:?:ESC-61`, `anvil:local:?:ESC-65`, `anvil:local:?:ESC-66`, `anvil:local:?:ESC-67`, `anvil:local:?:ESC-70`, `anvil:local:?:ESC-72`, `anvil:local:?:ESC-74`, `anvil:local:?:ESC-75`, `anvil:local:?:ESC-76`, `anvil:local:?:ESC-77`, `anvil:local:?:ESC-79`, `anvil:local:?:ESC-81`, `anvil:local:?:ESC-82`, `anvil:local:final:ESC-1`, `anvil:local:setup:ESC-47`, `anvil:web:3.1:ESC-1`, `anvil:web:3.1:ESC-51`, `anvil:web:3.1:ESC-56`, `anvil:web:3.2:ESC-1`, `anvil:web:3.2:ESC-21`, `anvil:web:3.2:ESC-51`, `anvil:web:3.2:ESC-61`, `anvil:web:3.6:ESC-1`, `anvil:web:3.6:ESC-40`, `anvil:web:3.6:ESC-81`, `anvil:web:3:ESC-1`, `anvil:web:3:ESC-50`, `anvil:web:3:ESC-53`, `anvil:web:4:ESC-47`, `anvil:web:4:ESC-50`, `anvil:web:?:ESC-17`, `anvil:web:?:ESC-21`, `anvil:web:?:ESC-36`, `anvil:web:?:ESC-40`, `anvil:web:?:ESC-54`, `anvil:web:?:ESC-56`, `anvil:web:?:ESC-57`, `anvil:web:?:ESC-61`, `anvil:web:?:ESC-76`, `anvil:web:?:ESC-79`, `anvil:web:final:ESC-1`

## Shard boundaries used

| shard | repo | groups (lane/round) | records | first .. last |
| --- | --- | --- | ---: | --- |
| `mobo-local-a` | mobo | local/null — first half | 143 | `local-0001` .. `local-0143` |
| `mobo-local-b` | mobo | local/null — second half | 144 | `local-0144` .. `local-0287` |
| `mobo-web-a` | mobo | web/null — first half | 87 | `web-0001` .. `web-0087` |
| `mobo-web-b` | mobo | web/null — second half | 90 | `web-0088` .. `web-0177` |
| `mobo-ledger-local` | mobo | ledger-local/null | 78 | `ledger-local-0001` .. `ledger-local-0078` |
| `mobo-ledger-web` | mobo | ledger-web/null | 67 | `ledger-web-0001` .. `ledger-web-0067` |
| `mobo-runner` | mobo | runner/null | 7 | `runner-0001` .. `runner-0007` |
| `anvil-local-rsetup+2.0+2.1+2.2` | anvil | local/setup, local/2.0, local/2.1, local/2.2 | 150 | `local:0001` .. `local:0150` |
| `anvil-local-r3.1+3.2a` | anvil | local/3.1, local/3.2 — 3.2 first half | 120 | `local:0151` .. `local:0270` |
| `anvil-local-r3.2b+3.3` | anvil | local/3.2, local/3.3 — 3.2 second half | 113 | `local:0271` .. `local:0383` |
| `anvil-local-r3.4+3.5+3.6` | anvil | local/3.4, local/3.5, local/3.6 | 118 | `local:0384` .. `local:0501` |
| `anvil-local-rfinal+none` | anvil | local/final, local/null | 132 | `local:0502` .. `local:0633` |
| `anvil-web-rsetup+4+2.1` | anvil | web/setup, web/4, web/2.1 | 73 | `web:0634` .. `web:0706` |
| `anvil-web-r3+3.1+3.2` | anvil | web/3, web/3.1, web/3.2 | 124 | `web:0707` .. `web:0830` |
| `anvil-web-r3.4+3.6+final` | anvil | web/3.4, web/3.6, web/final | 139 | `web:0831` .. `web:0969` |
| `anvil-web-rnone` | anvil | web/null | 65 | `web:0970` .. `web:1034` |

Splits of over-150 groups were made at iteration boundaries (mobo local at 143/144, mobo web at 87/90, anvil local round 3.2 across the r3.1+3.2a / r3.2b+3.3 shards).

## Retries

No shard failed; no shard was retried; no shard was re-run after succeeding. Two disposable haiku probe workers (gloss-probe, gloss-probe2) ran before dispatch to confirm filesystem access and the commit path; they produced no gloss output.
