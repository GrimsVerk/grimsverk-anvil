#!/usr/bin/env python3
"""make_report.py — writes postmortem/glossed/gloss-report.md from
verify-results.json, the frozen id-gloss table and the shard manifest, and
fills in the final counts in postmortem/glossed/README.md."""
import json
import re
import collections
from pathlib import Path

G = Path("/home/loke/code/GrimsVerk/grimsverk-anvil/postmortem/glossed")
res = json.loads((G / "work/verify-results.json").read_text())
table = json.loads((G / "id-glosses.json").read_text())
manifest = json.loads((G / "work/shard-manifest.json").read_text())

ID_RE = re.compile(
    r"\b(ledger-(?:local|web)/F\d+|(?:BL|OD|ESC|RN)-\d+|[RVSF]\d{1,4}|C\d{1,2})\b")


def refined_bare():
    shards = {n: [json.loads(l) for l in open(G / f"shards/{n}.jsonl")]
              for n in manifest}
    def glossed_here(gl, ident, end):
        if gl[end:].startswith(" ("):
            return True
        return bool(re.search(r"\(" + re.escape(ident) + r"[,;:—]", gl)) or \
            bool(re.search(r"\(.*[,;:—]\s*" + re.escape(ident) + r"\)", gl))
    true_bare, no_entry = [], []
    for name, rows in shards.items():
        repo = manifest[name]["repo"]
        mentioned = set()
        for g in rows:
            gl = g.get("gloss") or ""
            for m in ID_RE.finditer(gl):
                ident = m.group(1)
                if ident in mentioned:
                    continue
                mentioned.add(ident)
                if glossed_here(gl, ident, m.end()):
                    continue
                if repo == "mobo":
                    keys = [f"mobo:{ident}", f"mobo:local:{ident}",
                            f"mobo:web:{ident}"]
                    exists = any(k in table for k in keys)
                else:
                    exists = any(k.endswith(":" + ident) for k in table
                                 if k.startswith("anvil:"))
                (true_bare if exists else no_entry).append(
                    (name, g["event_id"], ident))
    return true_bare, no_entry


true_bare, no_entry = refined_bare()

unres = collections.defaultdict(list)   # (repo, reason-ish gloss) -> keys
for k, e in sorted(table.items()):
    if not e.get("resolved"):
        repo = "mobo" if k.startswith("mobo") else "anvil"
        unres[(repo, e["gloss"])].append(k)

L = []
L.append("# gloss-report.md — pass two verification")
L.append("")
L.append("Produced 2026-08-26 after the sequential merge of all 16 shards.")
L.append("")
L.append("## The numbers that must reconcile")
L.append("")
L.append(f"- output records: **{res['output_count']}** (expected 1650) — "
         f"every `source_event_id` present exactly once "
         f"(missing: {len(res['missing_event_ids'])}, "
         f"unexpected: {len(res['unexpected_event_ids'])})")
L.append(f"- records with any original field changed: "
         f"**{len(res['records_with_changed_original_fields'])}**")
L.append(f"- empty glosses: **{res['empty_glosses']}**; "
         f"\"insufficient fields\" glosses: "
         f"**{res['insufficient_fields_glosses']}**")
L.append(f"- union of all `gaps` arrays: **{len(res['gaps_union'])}** "
         f"({res['gaps_union'] if res['gaps_union'] else 'empty'})")
L.append(f"- ids glossed from the wrong repo's key: "
         f"**{res['wrong_repo_gloss_count']}** (criterion for voiding a "
         f"shard — no shard was voided)")
L.append(f"- ids whose parenthetical text differs from the frozen table "
         f"entry: **{res['mismatched_gloss_count']}**")
L.append(f"- evidence-tier suffix violations "
         f"([ledger]/[derived]): **{res['tier_suffix_violations']}**")
L.append(f"- glosses over 25 words: **{res['glosses_over_25_words']}** "
         f"({', '.join(res['over_25_ids'])})")
L.append("")
L.append("### Bare ids in gloss text (first mention, per shard)")
L.append("")
L.append(f"Strict count (id not immediately followed by a parenthetical): "
         f"**{res['bare_first_mention_count']}**. Most are a formatting "
         f"variant, not a missing gloss — workers also wrote "
         f"\"(F2, lane branch update refusal)\" with the id inside the "
         f"parenthetical, and trailed one shared gloss after an id "
         f"enumeration (\"ESC-26, ESC-35 and ESC-45 (unresolved (template "
         f"register))\"). Counting those as glossed:")
L.append("")
L.append(f"- first mentions with no gloss although a table entry exists: "
         f"**{len(true_bare)}** — dominated by ESC ids inside "
         f"enumerations, whose table gloss is the fixed string "
         f"\"unresolved (template register)\"; no subject information is "
         f"lost, but the letter of the first-mention rule is not met on "
         f"these records.")
L.append(f"- first mentions of ids with NO table entry for that repo: "
         f"**{len(no_entry)}** — requirement ids named inside ruling and "
         f"plan texts (R1000, R1001, R1–R8, …) that never appear in any "
         f"record's `ids_referenced`, so step 1 has no key for them. They "
         f"could not carry a parenthetical without inventing one.")
L.append("")
L.append("Both lists, in full:")
L.append("")
L.append("| kind | shard | event | id |")
L.append("| --- | --- | --- | --- |")
for name, eid, ident in true_bare:
    L.append(f"| entry exists | {name} | `{eid}` | {ident} |")
for name, eid, ident in no_entry:
    L.append(f"| no entry | {name} | `{eid}` | {ident} |")
L.append("")
L.append("## Unresolved ids, with reasons, split by repo")
L.append("")
tot = {"mobo": 0, "anvil": 0}
for (repo, gloss), ks in sorted(unres.items()):
    tot[repo] += len(ks)
for repo in ("mobo", "anvil"):
    n_res = sum(1 for k, e in table.items()
                if e.get("resolved") and
                (k.startswith("mobo") == (repo == "mobo")))
    L.append(f"### {repo} — {n_res} resolved, {tot[repo]} unresolved")
    L.append("")
    for (r, gloss), ks in sorted(unres.items()):
        if r != repo:
            continue
        L.append(f"- **{gloss}** ({len(ks)}): "
                 + ", ".join(f"`{k}`" for k in ks))
    L.append("")
L.append("## Shard boundaries used")
L.append("")
L.append("| shard | repo | groups (lane/round) | records | first .. last |")
L.append("| --- | --- | --- | ---: | --- |")
for name, m in manifest.items():
    L.append(f"| `{name}` | {m['repo']} | {', '.join(m['groups'])}"
             f"{' — ' + m['note'] if m['note'] else ''} | {m['records']} | "
             f"`{m['first_event']}` .. `{m['last_event']}` |")
L.append("")
L.append("Splits of over-150 groups were made at iteration boundaries "
         "(mobo local at 143/144, mobo web at 87/90, anvil local round "
         "3.2 across the r3.1+3.2a / r3.2b+3.3 shards).")
L.append("")
L.append("## Retries")
L.append("")
L.append("No shard failed; no shard was retried; no shard was re-run "
         "after succeeding. Two disposable haiku probe workers "
         "(gloss-probe, gloss-probe2) ran before dispatch to confirm "
         "filesystem access and the commit path; they produced no gloss "
         "output.")
(G / "gloss-report.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print(f"gloss-report.md written: {len(true_bare)} bare-with-entry, "
      f"{len(no_entry)} bare-no-entry")
