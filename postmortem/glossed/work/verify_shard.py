#!/usr/bin/env python3
"""verify_shard.py <shard-name> — quick per-shard check after collection.

Compares the glossed shard in postmortem/glossed/shards/ against its input in
work/shards-in/: same count, same order, original fields untouched, the three
added fields present. Prints gaps and two sample glosses. Exit 1 on any
problem.
"""
import json
import sys

N = sys.argv[1]
inp = [json.loads(l) for l in
       open(f'postmortem/glossed/work/shards-in/{N}.jsonl')]
out = [json.loads(l) for l in open(f'postmortem/glossed/shards/{N}.jsonl')]
probs = []
if len(inp) != len(out):
    probs.append(('count', len(inp), len(out)))
for a, b in zip(inp, out):
    if a['event_id'] != b['event_id']:
        probs.append(('order', a['event_id'], b['event_id']))
        break
    stripped = {k: v for k, v in b.items()
                if k not in ('gloss', 'ids_glossed', 'gaps')}
    if stripped != a:
        probs.append(('changed', a['event_id']))
    for k in ('gloss', 'ids_glossed', 'gaps'):
        if k not in b:
            probs.append(('missing ' + k, a['event_id']))
gaps = sorted({g for r in out for g in r.get('gaps', [])})
print(f"{N}: in={len(inp)} out={len(out)} problems={len(probs)} gaps={gaps}")
for p in probs[:5]:
    print("  ", p)
if out:
    mid = len(out) // 2
    print("  sample:", out[0]['event_id'], '->', out[0]['gloss'][:120])
    print("  sample:", out[mid]['event_id'], '->', out[mid]['gloss'][:120])
sys.exit(1 if probs else 0)
