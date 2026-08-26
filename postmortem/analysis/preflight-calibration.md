# Preflight calibration

Two measurements over `postmortem/reconciled/events_unified.jsonl` (1650 JSONL
records, branch `postmortem_anvil`). Numbers only — no interpretation.

---

## Measurement (i) — ID coverage

### Field state

`ids_referenced` is present on all 1650 records and is an array on all 1650
records. There are **0** `null` values and **0** absent keys. Every record is
therefore either `empty` (`[]`) or `nonempty` (≥1 id).

| state | count | % of 1650 |
| --- | ---: | ---: |
| empty (`[]`) | 1090 | 66.1 % |
| **nonempty (≥1 id)** | **560** | **33.9 %** |
| null | 0 | 0.0 % |
| absent key | 0 | 0.0 % |

**Events carrying at least one id: 560 of 1650 (33.9 %).**

### By repo

| repo | total | empty | empty % | nonempty | nonempty % |
| --- | ---: | ---: | ---: | ---: | ---: |
| anvil | 1034 | 788 | 76.2 % | 246 | 23.8 % |
| mobo | 616 | 302 | 49.0 % | 314 | 51.0 % |

### By (repo, lane)

| repo | lane | total | empty | empty % | nonempty | nonempty % |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| anvil | local | 633 | 545 | 86.1 % | 88 | 13.9 % |
| anvil | web | 401 | 243 | 60.6 % | 158 | 39.4 % |
| mobo | ledger-local | 78 | 22 | 28.2 % | 56 | 71.8 % |
| mobo | ledger-web | 67 | 2 | 3.0 % | 65 | 97.0 % |
| mobo | local | 287 | 230 | 80.1 % | 57 | 19.9 % |
| mobo | runner | 7 | 1 | 14.3 % | 6 | 85.7 % |
| mobo | web | 177 | 47 | 26.6 % | 130 | 73.4 % |

### By evidence_tier

| evidence_tier | total | empty | empty % | nonempty | nonempty % |
| --- | ---: | ---: | ---: | ---: | ---: |
| derived | 383 | 187 | 48.8 % | 196 | 51.2 % |
| reconstructed | 707 | 347 | 49.1 % | 360 | 50.9 % |
| recorded | 560 | 556 | 99.3 % | 4 | 0.7 % |

### By (repo, evidence_tier)

| repo | evidence_tier | total | empty | empty % | nonempty | nonempty % |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| anvil | derived | 185 | 148 | 80.0 % | 37 | 20.0 % |
| anvil | reconstructed | 489 | 280 | 57.3 % | 209 | 42.7 % |
| anvil | recorded | 360 | 360 | 100.0 % | 0 | 0.0 % |
| mobo | derived | 198 | 39 | 19.7 % | 159 | 80.3 % |
| mobo | reconstructed | 218 | 67 | 30.7 % | 151 | 69.3 % |
| mobo | recorded | 200 | 196 | 98.0 % | 4 | 2.0 % |

### By (repo, lane, evidence_tier)

| repo | lane | evidence_tier | total | empty | empty % | nonempty | nonempty % |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| anvil | local | derived | 77 | 60 | 77.9 % | 17 | 22.1 % |
| anvil | local | reconstructed | 196 | 125 | 63.8 % | 71 | 36.2 % |
| anvil | local | recorded | 360 | 360 | 100.0 % | 0 | 0.0 % |
| anvil | web | derived | 108 | 88 | 81.5 % | 20 | 18.5 % |
| anvil | web | reconstructed | 293 | 155 | 52.9 % | 138 | 47.1 % |
| mobo | ledger-local | derived | 17 | 1 | 5.9 % | 16 | 94.1 % |
| mobo | ledger-local | reconstructed | 61 | 21 | 34.4 % | 40 | 65.6 % |
| mobo | ledger-web | derived | 44 | 2 | 4.5 % | 42 | 95.5 % |
| mobo | ledger-web | reconstructed | 23 | 0 | 0.0 % | 23 | 100.0 % |
| mobo | local | derived | 87 | 34 | 39.1 % | 53 | 60.9 % |
| mobo | local | recorded | 200 | 196 | 98.0 % | 4 | 2.0 % |
| mobo | runner | derived | 4 | 1 | 25.0 % | 3 | 75.0 % |
| mobo | runner | reconstructed | 3 | 0 | 0.0 % | 3 | 100.0 % |
| mobo | web | derived | 46 | 1 | 2.2 % | 45 | 97.8 % |
| mobo | web | reconstructed | 131 | 46 | 35.1 % | 85 | 64.9 % |

Cells absent from the table are empty combinations (count 0): `anvil/web/recorded`,
`anvil` has no `recorded` outside `local`; `mobo/local/reconstructed`,
`mobo/ledger-local/recorded`, `mobo/ledger-web/recorded`, `mobo/web/recorded`,
`mobo/runner/recorded` all have 0 records.

---

## Measurement (ii) — Tier drift

### The three C1 run-stop pairs, verified in `events_unified.jsonl`

All three pairs were located and reproduce the `coverage.md` § C1 values exactly.

| run stamp | machine stop (lane `local`, tier `recorded`) | event_id | ledger stop (lane `ledger-local`, tier `reconstructed`) | event_id | drift |
| --- | --- | --- | --- | --- | ---: |
| `20260820T085531Z` | 2026-08-20T09:24:57Z | `local-0046` | 2026-08-20T09:28:11Z | `ledger-local-0034` | +194 s |
| `20260820T102917Z` | 2026-08-20T11:08:20Z | `local-0104` | 2026-08-20T11:12:08Z | `ledger-local-0056` | +228 s |
| `20260820T112543Z` | 2026-08-20T13:49:30Z | `local-0285` | 2026-08-20T15:26:51Z | `ledger-local-0069` | +5841 s |

Identifying text on each record:

| event_id | event_class | notes (leading text) |
| --- | --- | --- |
| `local-0046` | `other` | `run stop, exit code 0.` |
| `local-0104` | `other` | `run stop, exit code 0.` |
| `local-0285` | `other` | `run stop, exit code 3: the same checks failed three times on docs/r26-fifteen-percent (plan review )` |
| `ledger-local-0034` | `operator_action` | `hand-typed ledger table row: RUN STOPPED \| v0.4.37 run 20260820T085531Z: 6 clean iterations, PRs #100-#103 merged, then steward livelock` |
| `ledger-local-0056` | `operator_action` | `hand-typed ledger table row: RUN STOPPED \| v0.4.41 run 20260820T102917Z: 8 iterations, PRs #109-#117 merged; stopped for the v0.4.42 update` |
| `ledger-local-0069` | `operator_action` | `hand-typed ledger table row: RUN STOPPED \| v0.4.42 run 20260820T112543Z: 26 iterations, exit code 3, three-strikes on PR #133` |

The run stamp is not in the `run_id` field (it is `null` on all six records); it
is carried in the `notes` text of the three ledger rows. The three `local`-lane
records were matched by timestamp and by the `run stop` marker in `notes`.

### Drift set statistics (n = 3)

| statistic | value |
| --- | ---: |
| min | 194 s |
| max | 5841 s |
| median | 228 s |
| mean | 2087.67 s |
| sum | 6263 s |
| range (max − min) | 5647 s |

All three drifts are positive (ledger later than machine log).

### Drift as a fraction of run duration

Run start times are recoverable from the corpus: each run stamp has a matching
`lane=local`, tier `recorded` "run start marker" event whose `timestamp_utc`
equals the stamp.

| run stamp | start event_id | start (recorded) | machine stop | duration | drift | drift / duration |
| --- | --- | --- | --- | ---: | ---: | ---: |
| `20260820T085531Z` | `local-0006` | 2026-08-20T08:55:31Z | 09:24:57Z | 1766 s | 194 s | 10.99 % |
| `20260820T102917Z` | `local-0053` | 2026-08-20T10:29:17Z | 11:08:20Z | 2343 s | 228 s | 9.73 % |
| `20260820T112543Z` | `local-0110` | 2026-08-20T11:25:43Z | 13:49:30Z | 8627 s | 5841 s | 67.71 % |

### Other recorded-vs-reconstructed pairs for the same physical moment

Two further pairs are mechanically identifiable: the run-start markers above
(`lane=local`, tier `recorded`) against the `DRIVER START` operator-ledger rows
(`lane=ledger-local`, tier `reconstructed`). There are exactly 2 `DRIVER START`
rows in the corpus for 3 runs; each is paired to its nearest preceding run-start
marker, and in both cases the next-nearest marker is more than an hour away, so
the pairing is unambiguous.

| run stamp | recorded start | event_id | reconstructed start | event_id | drift |
| --- | --- | --- | --- | --- | ---: |
| `20260820T085531Z` | 2026-08-20T08:55:31Z | `local-0006` | 2026-08-20T08:56:53Z | `ledger-local-0031` | +82 s |
| `20260820T112543Z` | 2026-08-20T11:25:43Z | `local-0110` | 2026-08-20T11:26:39Z | `ledger-local-0064` | +56 s |

Run `20260820T102917Z` has no `DRIVER START` ledger row, so it has no start pair.

Beyond these, no further recorded-vs-reconstructed pairs for the same physical
moment are mechanically identifiable in the corpus. Full inventory of the
`lane=ledger-local` phase-row labels: `RUN STOPPED` 3, `RESTART/UPDATE` 3,
`DRIVER START` 2, and one each of `STEWARD`, `SETUP/UPDATE`, `RIG/WAIT`,
`RIG/GATED-BOTH`, `RIG/GATED`, `RIG/BLOCKED`, `RESTART/READY`,
`RESTART/CLEANUP`, `RESTART/BLOCKED`, `PR MERGED`, `PRE-DRIVER PR`,
`PRE-DRIVER`, `ORACLE`, `MID WRAP-UP`, `LANE CLEAR`,
`EVIDENCE SECURED BY HAND`, `EVIDENCE LANDED` (20 labels, 25 rows total). Only
`RUN STOPPED` and `DRIVER START` have a machine-log counterpart that can be
matched without semantic judgement; the rest carry no run stamp, no `run_id`,
and no marker text that a machine-log record shares. No estimates are made here.

Combined drift set across both event kinds (n = 5): 56, 82, 194, 228, 5841 s —
min 56 s, max 5841 s, median 194 s.

---

## Appendix — reproduction

Run from the repo root
`/home/loke/code/GrimsVerk/grimsverk-anvil` on branch `postmortem_anvil`.

### A1 — field-state check (`null` / absent)

```bash
jq -r 'has("ids_referenced")' postmortem/reconciled/events_unified.jsonl | sort | uniq -c
jq -r '.repo+"|"+(.ids_referenced|type)' postmortem/reconciled/events_unified.jsonl | sort | uniq -c
jq -r 'select(.ids_referenced == null or (has("ids_referenced")|not)) | .event_id' \
  postmortem/reconciled/events_unified.jsonl | wc -l
```

### A2 — measurement (i) script (`/tmp/.../m1.py`)

```python
import json, collections
P="/home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/reconciled/events_unified.jsonl"
rows=[json.loads(l) for l in open(P) if l.strip()]
print("total",len(rows))
def state(r):
    if "ids_referenced" not in r: return "absent"
    v=r["ids_referenced"]
    if v is None: return "null"
    if isinstance(v,list) and len(v)==0: return "empty"
    return "nonempty"
c=collections.Counter(state(r) for r in rows)
print("STATES",dict(c))
def tab(keyfn,label):
    d=collections.defaultdict(collections.Counter)
    for r in rows: d[keyfn(r)][state(r)]+=1
    print("\n##",label)
    for k in sorted(d, key=lambda x: tuple(map(str,x)) if isinstance(x,tuple) else (str(x),)):
        cc=d[k]; tot=sum(cc.values()); e=cc["empty"]; n=cc["nonempty"]
        print(f"{k}\ttotal={tot}\tempty={e}\t{100*e/tot:.1f}%\tnonempty={n}\t{100*n/tot:.1f}%\tnull={cc['null']}\tabsent={cc['absent']}")
tab(lambda r:(r["repo"],),"BY REPO")
tab(lambda r:(r["repo"],r["lane"]),"BY REPO+LANE")
tab(lambda r:(r["evidence_tier"],),"BY TIER")
tab(lambda r:(r["repo"],r["evidence_tier"]),"BY REPO+TIER")
tab(lambda r:(r["repo"],r["lane"],r["evidence_tier"]),"BY REPO+LANE+TIER")
```

Run with `python3 m1.py`.

### A3 — locating the stop / start events

```bash
# stop events: mobo records near the three C1 stop timestamps
jq -c 'select(.repo=="mobo")
       | select(.timestamp_utc | test("2026-08-20T(09:2[0-9]|11:0[5-9]|11:1[0-5]|13:4[5-9]|13:5[0-2]|15:2[0-9]|15:3[0-2])"))
       | {event_id,lane,evidence_tier,timestamp_utc,event_class,notes:(.notes//""|.[0:110])}' \
  postmortem/reconciled/events_unified.jsonl

# machine-log run start markers
jq -c 'select((.notes//"")|test("run start marker"))
       | {event_id,repo,lane,evidence_tier,timestamp_utc,notes}' \
  postmortem/reconciled/events_unified.jsonl

# operator-ledger DRIVER START rows
jq -c 'select((.notes//"")|test("DRIVER START"))
       | {event_id,repo,lane,evidence_tier,timestamp_utc,notes}' \
  postmortem/reconciled/events_unified.jsonl

# inventory of ledger-local phase-row labels (to check for further pairable moments)
jq -r 'select(.lane=="ledger-local") | .notes//""' postmortem/reconciled/events_unified.jsonl \
  | grep -oE "hand-typed ledger table row: [^|]+\|" \
  | sed 's/hand-typed ledger table row: //' | sort | uniq -c | sort -rn
```

### A4 — measurement (ii) script (`/tmp/.../m2.py`)

```python
import json,datetime,statistics
P="/home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/reconciled/events_unified.jsonl"
E={json.loads(l)["event_id"]:json.loads(l) for l in open(P) if l.strip()}
def t(eid): return datetime.datetime.strptime(E[eid]["timestamp_utc"],"%Y-%m-%dT%H:%M:%SZ")
pairs=[("20260820T085531Z","local-0006","local-0046","ledger-local-0034"),
       ("20260820T102917Z","local-0053","local-0104","ledger-local-0056"),
       ("20260820T112543Z","local-0110","local-0285","ledger-local-0069")]
drifts=[]
for run,st,mstop,lstop in pairs:
    d=(t(lstop)-t(mstop)).total_seconds(); dur=(t(mstop)-t(st)).total_seconds()
    drifts.append(d)
    print(f"{run} start={E[st]['timestamp_utc']}({st}) mstop={E[mstop]['timestamp_utc']}({mstop}) "
          f"lstop={E[lstop]['timestamp_utc']}({lstop}) drift={int(d)}s dur={int(dur)}s frac={100*d/dur:.2f}%")
print("min",min(drifts),"max",max(drifts),"median",statistics.median(drifts),
      "mean",round(statistics.mean(drifts),2),"sum",sum(drifts))
print("--- start pairs ---")
for run,m,l in [("20260820T085531Z","local-0006","ledger-local-0031"),
                ("20260820T112543Z","local-0110","ledger-local-0064")]:
    d=(t(l)-t(m)).total_seconds()
    print(f"{run} rec={E[m]['timestamp_utc']}({m}) recon={E[l]['timestamp_utc']}({l}) drift={int(d)}s")
```

Run with `python3 m2.py`. Output:

```
20260820T085531Z start=2026-08-20T08:55:31Z(local-0006) mstop=2026-08-20T09:24:57Z(local-0046) lstop=2026-08-20T09:28:11Z(ledger-local-0034) drift=194s dur=1766s frac=10.99%
20260820T102917Z start=2026-08-20T10:29:17Z(local-0053) mstop=2026-08-20T11:08:20Z(local-0104) lstop=2026-08-20T11:12:08Z(ledger-local-0056) drift=228s dur=2343s frac=9.73%
20260820T112543Z start=2026-08-20T11:25:43Z(local-0110) mstop=2026-08-20T13:49:30Z(local-0285) lstop=2026-08-20T15:26:51Z(ledger-local-0069) drift=5841s dur=8627s frac=67.71%
min 194.0 max 5841.0 median 228.0 mean 2087.67 sum 6263.0
--- start pairs ---
20260820T085531Z rec=2026-08-20T08:55:31Z(local-0006) recon=2026-08-20T08:56:53Z(ledger-local-0031) drift=82s
20260820T112543Z rec=2026-08-20T11:25:43Z(local-0110) recon=2026-08-20T11:26:39Z(ledger-local-0064) drift=56s
```
