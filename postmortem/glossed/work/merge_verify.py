#!/usr/bin/env python3
"""merge_verify.py — pass-two step 3: sequential merge and verification.

Merges the glossed shards into postmortem/glossed/events_glossed.jsonl in the
original events_unified.jsonl order and verifies:
  - output count == 1650, every source_event_id exactly once
  - every original field unchanged on every record
  - empty / "insufficient fields" gloss counts
  - union of all gaps arrays
  - bare ids in gloss text with no parenthetical at first mention (per shard)
  - ids glossed from the wrong repo's key (must be zero)
Also checks evidence-tier suffixes and gloss length, and writes the numbers
for gloss-report.md to work/verify-results.json.

The merged file takes each record's ORIGINAL fields from events_unified.jsonl
verbatim and appends the worker's three added fields — no record is rebuilt.
A mismatch between a shard's copy of an original field and the input is a
failure, reported, never repaired.
"""
import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path("/home/loke/code/GrimsVerk/grimsverk-anvil")
GLOSSED = ROOT / "postmortem/glossed"
ADDED = ("gloss", "ids_glossed", "gaps")

ID_RE = re.compile(
    r"\b(ledger-(?:local|web)/F\d+|(?:BL|OD|ESC|RN)-\d+|[RVSF]\d{1,4}|C\d{1,2})\b")


def main():
    orig = [json.loads(l) for l in
            open(ROOT / "postmortem/reconciled/events_unified.jsonl")]
    manifest = json.loads(
        (GLOSSED / "work/shard-manifest.json").read_text())
    table = json.loads((GLOSSED / "id-glosses.json").read_text())

    failures = []
    glossed_by_id = {}
    shard_of = {}
    shard_order = collections.defaultdict(list)
    for name in manifest:
        path = GLOSSED / f"shards/{name}.jsonl"
        if not path.exists():
            failures.append(f"missing shard output: {path}")
            continue
        for line in open(path):
            r = json.loads(line)
            eid = r["event_id"]
            if eid in glossed_by_id:
                failures.append(f"{eid} appears in two shard outputs "
                                f"({shard_of[eid]} and {name})")
            glossed_by_id[eid] = r
            shard_of[eid] = name
            shard_order[name].append(r)

    # --- counts and field integrity ---------------------------------------
    n_out = len(glossed_by_id)
    missing = [r["event_id"] for r in orig if r["event_id"] not in glossed_by_id]
    extra = set(glossed_by_id) - {r["event_id"] for r in orig}
    changed = []
    for r in orig:
        g = glossed_by_id.get(r["event_id"])
        if g is None:
            continue
        stripped = {k: v for k, v in g.items() if k not in ADDED}
        if stripped != r:
            changed.append(r["event_id"])
        for k in ADDED:
            if k not in g:
                failures.append(f"{r['event_id']}: added field '{k}' missing")

    # --- gloss quality counts ---------------------------------------------
    empty_gloss = [e for e, g in glossed_by_id.items()
                   if not (g.get("gloss") or "").strip()]
    insufficient = [e for e, g in glossed_by_id.items()
                    if (g.get("gloss") or "").startswith("insufficient fields")]
    over_25w = [e for e, g in glossed_by_id.items()
                if len(re.sub(r"\s*\[(ledger|derived)\]$", "",
                              g.get("gloss") or "").split()) > 25]
    tier_bad = []
    for e, g in glossed_by_id.items():
        tier = g["evidence_tier"]
        gl = g.get("gloss") or ""
        want = {"reconstructed": " [ledger]", "derived": " [derived]"}.get(tier)
        if want and not gl.endswith(want.strip()) and not gl.endswith(want):
            tier_bad.append(e)
        if tier == "recorded" and (gl.endswith("[ledger]")
                                   or gl.endswith("[derived]")):
            tier_bad.append(e)

    gaps_union = sorted({x for g in glossed_by_id.values()
                         for x in (g.get("gaps") or [])})

    # --- key derivation (same rules the workers were given) ---------------
    def keys_for(rec):
        out = []
        if rec["repo"] == "mobo":
            seen = set()
            for i in rec["ids_referenced"] or []:
                ident = i["id"]
                if ident in seen:
                    continue
                seen.add(ident)
                if "/" in ident:
                    out.append((ident, f"mobo:{ident}"))
                else:
                    home = ("local" if rec["lane"] in
                            ("local", "ledger-local", "runner") else "web")
                    out.append((ident, f"mobo:{home}:{ident}"))
        else:
            for ident, sk in zip(rec["ids_referenced"] or [],
                                 rec["id_key_scoped"] or []):
                out.append((ident, f"anvil:{sk}"))
        return out

    # wrong-repo / mismatched glosses in ids_glossed
    wrong_repo = []
    mismatched = []
    for r in orig:
        g = glossed_by_id.get(r["event_id"])
        if g is None:
            continue
        listed = {}
        for item in g.get("ids_glossed") or []:
            m = re.match(r"^(\S+) \((.*)\)$", item)
            if m:
                listed[m.group(1)] = m.group(2)
        for ident, key in keys_for(r):
            got = listed.get(ident)
            if got is None:
                continue
            entry = table.get(key)
            expected = entry["gloss"] if entry else "no entry"
            if got == expected:
                continue
            other_repo = "anvil" if r["repo"] == "mobo" else "mobo"
            other_glosses = {e["gloss"] for k, e in table.items()
                            if k.startswith(other_repo + ":")
                            and (k.endswith(":" + ident) or k == f"{other_repo}:{ident}")}
            if got in other_glosses:
                wrong_repo.append((r["event_id"], ident))
            else:
                mismatched.append((r["event_id"], ident, got, expected))

    # bare ids at first mention, per shard
    bare = []
    for name, rows in shard_order.items():
        mentioned = set()
        for g in rows:
            gl = g.get("gloss") or ""
            for m in ID_RE.finditer(gl):
                ident = m.group(1)
                rest = gl[m.end():]
                has_paren = rest.startswith(" (")
                if ident not in mentioned:
                    if not has_paren:
                        bare.append((g["event_id"], ident))
                    mentioned.add(ident)
        # ids_glossed also introduce ids — but the rule is about gloss text;
        # tracked per gloss text only.

    # --- write merged file (only if structure is sound) --------------------
    hard_fail = bool(missing or extra or changed or failures)
    if not hard_fail:
        with open(GLOSSED / "events_glossed.jsonl", "w",
                  encoding="utf-8") as f:
            for r in orig:
                g = glossed_by_id[r["event_id"]]
                out = dict(r)
                for k in ADDED:
                    out[k] = g[k]
                f.write(json.dumps(out, ensure_ascii=False) + "\n")

    results = {
        "output_count": n_out,
        "expected_count": 1650,
        "missing_event_ids": missing,
        "unexpected_event_ids": sorted(extra),
        "records_with_changed_original_fields": changed,
        "other_failures": failures,
        "empty_glosses": len(empty_gloss),
        "empty_gloss_ids": empty_gloss,
        "insufficient_fields_glosses": len(insufficient),
        "insufficient_ids": insufficient,
        "glosses_over_25_words": len(over_25w),
        "over_25_ids": over_25w[:50],
        "tier_suffix_violations": len(tier_bad),
        "tier_suffix_ids": tier_bad[:50],
        "gaps_union": gaps_union,
        "bare_first_mention_count": len(bare),
        "bare_first_mention": bare[:80],
        "wrong_repo_gloss_count": len(wrong_repo),
        "wrong_repo": wrong_repo,
        "mismatched_gloss_count": len(mismatched),
        "mismatched_sample": mismatched[:40],
        "merged_written": not hard_fail,
    }
    (GLOSSED / "work/verify-results.json").write_text(
        json.dumps(results, indent=1, ensure_ascii=False) + "\n",
        encoding="utf-8")
    print(json.dumps({k: (v if isinstance(v, int) or k == "gaps_union"
                          else (len(v) if isinstance(v, list) else v))
                      for k, v in results.items()}, indent=1))
    if hard_fail:
        print("HARD FAIL — merged file NOT written", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
