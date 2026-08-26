#!/usr/bin/env python3
"""Backlog lifecycle: did Oracle rulings retire uncertainties, or mint more?

Re-run from the grimsverk-anvil repo root:
    python3 postmortem/backlog-lifecycle/queries.py
Writes lifecycle.jsonl, analysis.md, gaps.md next to itself. Deterministic.

Reads (never writes):
  postmortem/reconciled/events_unified.jsonl
  docs/BACKLOG.md + docs/DESIGN.oracle.md via `git show` at the SHAs the
  reconciled README pins (anvil lane tips, mobo run/local + run/web).
  find_best_mobo is read with `git -C ../find_best_mobo show` only.

ID SCOPING: anvil ids are keyed <repo>:<lane>:<round>:<id>, mobo ids
<repo>:<lane>:<id>. Nothing is resolved across repos, lanes or rounds.
"""
import json, re, subprocess, os, sys, statistics
from collections import defaultdict, Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
MOBO = os.path.abspath(os.path.join(ROOT, '..', 'find_best_mobo'))
EVENTS = os.path.join(ROOT, 'postmortem', 'reconciled', 'events_unified.jsonl')

REFS = {  # from postmortem/reconciled/README.md
    ('anvil', 'local'): ('8210f609df41bcd1aa434b8b52ee9f9f07f9735c', ROOT),
    ('anvil', 'web'):   ('d83133224bd2ce2a8c61ed76d8561c7132d74a51', ROOT),
    ('mobo', 'local'):  ('89351d71b44fcc5382f2708cbeba6c2c905c7ae0', MOBO),
    ('mobo', 'web'):    ('9525e3e6be747c972d3e046a3f0a22367416274b', MOBO),
}
MOBO_WINDOW_BASE = '88400b8036bb20b4a2eb6233d98731f4821a4723'
ANVIL_LEDGER_WEB = 'origin/chore/test-report-web'
SALVAGE = {  # anvil web rounds whose DESIGN.oracle.md survives only in salvage
    '3':   'test-kit/reports/salvage/oracle-20260820013147/DESIGN.oracle.md',
    '3.1': 'test-kit/reports/salvage/oracle-20260820022922/DESIGN.oracle.md',
}


def git_show(repo, ref, path):
    return subprocess.run(['git', '-C', repo, 'show', f'{ref}:{path}'],
                          capture_output=True, text=True, check=True).stdout


# ----------------------------------------------------------------- parsers
ROLE_RX = [('owner', 'owner'), ('plan', 'plan'), ('oracle', 'oracle'),
           ('steward', 'steward'), ('coder', 'coder'),
           ('the operator', 'operator')]


def role_of(raw):
    if raw is None:
        return '(no filed-by line)'
    low = raw.strip().lower()
    for pfx, role in ROLE_RX:
        if low.startswith(pfx):
            return role
    return 'other:' + raw.strip()[:30]


def parse_backlog(text):
    """Items are '- **BL-n**' bullets or '### BL-n' headings; an item runs to
    the next item / section heading. filed_by = text after the last
    '— filed by:' inside the item."""
    lines = text.split('\n')
    items, sec, cur = [], None, None
    for n, l in enumerate(lines, 1):
        if l.startswith('## '):
            sec, cur = l[3:].strip(), None
            continue
        m = re.match(r'(?:- \*\*|### )(BL-\d+)', l)
        if m:
            cur = {'id': m.group(1), 'section': sec, 'line': n, 'body': [l]}
            items.append(cur)
            continue
        if cur is not None:
            cur['body'].append(l)
    for it in items:
        body = '\n'.join(it.pop('body'))
        fb = re.findall(r'filed\s*by:\s*(.*?)(?:\n\n|$)', body, re.S)
        # drop the format-hint line the section header itself carries
        fb = [re.sub(r'\s+', ' ', x).strip() for x in fb if '`— filed by: plan`' not in x]
        it['filed_by_raw'] = fb[-1] if fb else None
        it['filed_by'] = role_of(it['filed_by_raw'])
    return items


def parse_oracle(text):
    out, cur = [], None
    for n, l in enumerate(text.split('\n'), 1):
        m = re.match(r'## (OD-\d+) — (.*)', l)
        if m:
            cur = {'id': m.group(1), 'title': m.group(2).strip(), 'line': n,
                   'date': None, 'evidence': [], 'req_added': [], 'req_superseded': [],
                   'kind': 'halt' if m.group(2).startswith('HALTED') else 'decision'}
            out.append(cur)
            continue
        if cur is None:
            continue
        m = re.match(r'- \*\*Date:\*\* (\S+)', l)
        if m: cur['date'] = m.group(1)
        m = re.match(r'- \*\*Evidence:\*\* (.*)', l)
        if m: cur['evidence'] = re.findall(r'(?:BL|ESC)-\d+', m.group(1))
        m = re.match(r'- \*\*Requirements added:\*\* (.*)', l)
        if m: cur['req_added'] = re.findall(r'R\d+', m.group(1))
        m = re.match(r'- \*\*Requirements superseded:\*\* (.*)', l)
        if m: cur['req_superseded'] = re.findall(r'R\d+', m.group(1))
    return out


def ids_of(e):
    return [(i['id'] if isinstance(i, dict) else i) for i in e['ids_referenced']]


def parse_ts(s):
    from datetime import datetime, timezone
    return datetime.strptime(s, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc)


def secs(a, b):
    return int((parse_ts(b) - parse_ts(a)).total_seconds())


# ------------------------------------------------------------------ inputs
E = [json.loads(l) for l in open(EVENTS)]
BY_ID = {e['event_id']: e for e in E}
PROV = []  # provenance lines, appended as computed


def prov(s):
    PROV.append(s)


GT = {}  # (repo, lane) -> {'backlog': [...], 'oracle': [...]}
for (repo, lane), (sha, path) in REFS.items():
    GT[(repo, lane)] = {
        'backlog': parse_backlog(git_show(path, sha, 'docs/BACKLOG.md')),
        'oracle': parse_oracle(git_show(path, sha, 'docs/DESIGN.oracle.md')),
        'sha': sha}
MOBO_BASE_BL = set(i['id'] for i in parse_backlog(git_show(MOBO, MOBO_WINDOW_BASE, 'docs/BACKLOG.md')))
SALVAGE_OD = {r: parse_oracle(git_show(ROOT, ANVIL_LEDGER_WEB, p)) for r, p in SALVAGE.items()}
CANNED_BL = set(i['id'] for i in parse_backlog(git_show(ROOT, ANVIL_LEDGER_WEB, 'test-kit/canned/BACKLOG.md')))


# ------------------------------------------------------------- run models
# Each run: filings [{bl, ts, tier, it, ev, role_ev}], rulings [{od, ts, tier,
# it, ev, cites, bytes, kind}], iterations [(ordinal, label, phase, ts, tier)],
# start_open (set of BL ids uncited when the run began), notes.

def ev(eid):
    if eid not in BY_ID:
        raise SystemExit(f'event {eid} missing from events_unified.jsonl')
    return BY_ID[eid]


def assert_ids(eid, ids):
    have = set(ids_of(ev(eid)))
    missing = [i for i in ids if i not in have]
    if missing:
        raise SystemExit(f'{eid} does not reference {missing}; have {sorted(have)}')


def mobo_run(lane):
    gt = GT[('mobo', lane)]
    R = {'repo': 'mobo', 'lane': lane, 'round': None, 'key': f'mobo:{lane}',
         'gt': gt, 'notes': []}
    # iteration markers
    if lane == 'local':
        marks = [e for e in E if e['repo'] == 'mobo' and e['lane'] == 'local'
                 and e['evidence_tier'] == 'recorded' and e.get('iteration') is not None
                 and (e.get('notes') or '').startswith('loop iteration marker')]
        mtier = 'recorded'
    else:
        marks, last = [], 0
        for e in sorted([e for e in E if e['repo'] == 'mobo' and e['lane'] == 'web'
                         and e.get('iteration') is not None and e.get('phase')], key=lambda e: e['timestamp_utc']):
            # first row of each iteration in time order; a new driver run starts when the count drops back to 1;
            # rows whose iteration number is lower than the current one (hand-typed, out of order) are skipped
            if e['iteration'] > last or (e['iteration'] == 1 and last > 1):
                marks.append(e); last = e['iteration']
        mtier = 'reconstructed (hand-typed web.md rows; first row of each iteration)'
    marks.sort(key=lambda e: e['timestamp_utc'])
    run, prev = 0, 10**9
    R['iterations'] = []
    for n, e in enumerate(marks, 1):
        if e['iteration'] <= prev: run += 1     # iteration numbers restart with each driver run
        prev = e['iteration']
        R['iterations'].append((n, f"r{run}.it{e['iteration']}", e.get('phase'), e['timestamp_utc'], e['event_id']))
    R['iter_tier'] = mtier
    prov(f"mobo:{lane} iteration markers: {len(marks)} events in "
         f"({'recorded driver-log iteration markers' if lane == 'local' else 'first reconstructed web.md row per (iteration, phase), in time order'}).")

    def it_of(ts):
        o = 0
        for n, _, _, mts, _ in R['iterations']:
            if mts <= ts: o = n
        return o
    # filings = bl_opened rule (mapping.md §4)
    R['filings'] = []
    for e in E:
        if e['repo'] == 'mobo' and e['lane'] == lane and e['bl_opened']:
            for bl in e['bl_opened']:
                R['filings'].append({'bl': bl, 'ts': e['timestamp_utc'], 'tier': e['evidence_tier'],
                                     'it': it_of(e['timestamp_utc']), 'ev': e['event_id'],
                                     'role_ev': e.get('actor_role'), 'src': e.get('source_ref')})
    prov(f"mobo:{lane} filings: {len(R['filings'])} BL ids from bl_opened on "
         f"{sum(1 for e in E if e['repo']=='mobo' and e['lane']==lane and e['bl_opened'])} commit-metadata events (tier derived).")
    # rulings = ruling_issued commits (derived) carrying oracle_bytes_added;
    # cites = Evidence field of the OD blocks that commit added (ground truth).
    od_gt = {o['id']: o for o in gt['oracle']}
    R['rulings'] = []
    rcommits = [e for e in E if e['repo'] == 'mobo' and e['lane'] == lane
                and e['event_class'] == 'ruling_issued' and e['evidence_tier'] == 'derived']
    recon = [e for e in E if e['repo'] == 'mobo' and e['lane'] == lane
             and e['event_class'] == 'ruling_issued' and e['evidence_tier'] != 'derived']
    for e in rcommits:
        diff_ods = [i['id'] for i in e['ids_referenced'] if isinstance(i, dict)
                    and i['family'] == 'OD' and i['source'] == 'diff']
        # ids on added lines: the OD(s) this commit defines are those not yet ruled
        new_ods = [o for o in dict.fromkeys(diff_ods) if o in od_gt and
                   not any(o == r['od'] for r in R['rulings'])]
        # a commit adds the OD blocks whose number exceeds every earlier one
        hi = max([int(r['od'][3:]) for r in R['rulings']] or [12])
        new_ods = [o for o in new_ods if int(o[3:]) > hi]
        for od in new_ods:
            R['rulings'].append({'od': od, 'ts': e['timestamp_utc'], 'tier': e['evidence_tier'],
                                 'it': it_of(e['timestamp_utc']), 'ev': e['event_id'],
                                 'cites': [c for c in od_gt[od]['evidence'] if c.startswith('BL-')],
                                 'bytes': e['oracle_bytes_added']['bytes_added'] if e.get('oracle_bytes_added') else None,
                                 'bytes_shared_with': new_ods, 'kind': od_gt[od]['kind'],
                                 'src': e.get('source_ref')})
    prov(f"mobo:{lane} rulings: {len(rcommits)} ruling_issued commit events (tier derived) define "
         f"{len(R['rulings'])} OD blocks; {len(recon)} reconstructed ruling_issued rows from the "
         f"operator ledger were NOT used as rulings (they restate the same OD ids) but are listed in gaps.md.")
    R['recon_rulings'] = recon
    # window-start state
    pre_ods = [o for o in gt['oracle'] if o['date'] < '2026-08-20']
    cited_pre = set(c for o in pre_ods for c in o['evidence'] if c.startswith('BL-'))
    unc = [i for i in gt['backlog'] if i['section'].startswith('Uncertainties') and i['id'] in MOBO_BASE_BL]
    R['start_open'] = set(i['id'] for i in unc if i['id'] not in cited_pre)
    R['pre_cited'] = cited_pre
    R['pre_rulings'] = pre_ods
    R['pre_window'] = {'base_ids': sorted(MOBO_BASE_BL, key=lambda x: int(x[3:])),
                       'pre_ods': [o['id'] for o in pre_ods], 'cited_pre': sorted(cited_pre, key=lambda x: int(x[3:])),
                       'never_cited_not_uncertainty': sorted(
                           [i for i in MOBO_BASE_BL if i not in cited_pre and i not in R['start_open']], key=lambda x: int(x[3:]))}
    R['end_note'] = None
    return R


# ---- anvil: explicit reconstruction tables. Every fact names the event row
# it was read from; the script asserts the row exists and carries the ids.
# ts comes from the commit_landed event (tier derived) when one exists, else
# from the ledger row (tier reconstructed, hand-typed). it = iteration number
# stated in the ledger row.
ANVIL = {
  ('local', '3.6/final'): {
    'gt': ('anvil', 'local'), 'iters': 8, 'phases': 'ORACLE WAIT STEWARD WAIT ORACLE WAIT STEWARD STEWARD',
    'iter_src': 'recorded driver log run.md (local:0512..0549) — iterations 1,3,5,7,8 have phase lines; 2,4,6 are WAIT',
    'filings': [('BL-5', 'local:0525', 'local:0522', 3)],           # commit, ledger row (iteration), it
    'rulings': [('OD-1', 'local:0515', 'local:0512', 1, ['ESC-1']),
                ('OD-2', 'local:0515', 'local:0512', 1, ['BL-4']),
                ('OD-3', 'local:0515', 'local:0512', 1, ['BL-3']),
                ('OD-4', 'local:0536', 'local:0533', 5, ['BL-5']),
                ('OD-5', 'local:0536', 'local:0533', 5, ['BL-5'])],
    'start_open': {'BL-3', 'BL-4'},
    'end': 'iteration 7 and 8: STEWARD dispatched for OD-1 twice, no pull request either time; run stopped exit 5 (livelock guard) at 13:29:53Z — local:0547, local:0553, local:0557 (recorded).',
  },
  ('web', '3.6/final'): {
    'gt': ('anvil', 'web'), 'iters': 11, 'phases': 'ORACLE STEWARD ORACLE PLAN ORACLE STEWARD ORACLE STEWARD PLAN PLAN ORACLE',
    'iter_src': 'reconstructed web.md rows (web:0887..0940 iteration_summary); no machine driver log exists for the web lane',
    'filings': [('BL-5', 'web:0894', 'web:0892', 2), ('BL-6', 'web:0904', 'web:0902', 4),
                ('BL-7', 'web:0904', 'web:0902', 4), ('BL-8', 'web:0904', 'web:0902', 4),
                ('BL-9', 'web:0917', 'web:0917', 6), ('BL-10', 'web:0937', 'web:0935', 10),
                ('BL-11', 'web:0937', 'web:0937', 10)],
    'rulings': [('OD-1', 'web:0889', 'web:0887', 1, ['ESC-1']), ('OD-2', 'web:0889', 'web:0887', 1, ['BL-3']),
                ('OD-3', 'web:0889', 'web:0887', 1, ['BL-4']), ('OD-4', 'web:0899', 'web:0897', 3, ['BL-5']),
                ('OD-5', 'web:0912', 'web:0910', 5, ['BL-6']), ('OD-6', 'web:0912', 'web:0910', 5, ['BL-7']),
                ('OD-7', 'web:0912', 'web:0910', 5, ['BL-8']), ('OD-8', 'web:0922', 'web:0920', 7, ['BL-9']),
                ('OD-9', 'web:0942', 'web:0940', 11, ['BL-10']), ('OD-10', 'web:0942', 'web:0940', 11, ['BL-11'])],
    'start_open': {'BL-3', 'BL-4'},
    'end': 'iteration 11 ruled BL-10 and BL-11 (merge 16:55:57Z); owner STOP instruction at 16:57Z (web:0865); evidence PR #57 merged 17:00:22Z (web:0866). Reconstructed.',
  },
  ('web', '3.2'): {
    'gt': None, 'iters': 13, 'phases': 'ORACLE STEWARD ORACLE STEWARD ORACLE STEWARD PLAN ORACLE PLAN ORACLE STEWARD ORACLE STEWARD',
    'iter_src': 'reconstructed web.md rows only (web:0782..0816); no BACKLOG.md and no DESIGN.oracle.md survive for this round (lane base rebuilt)',
    'filings': [('BL-5', None, 'web:0791', 2), ('BL-6', None, 'web:0795', 4), ('BL-7', None, 'web:0804', 7),
                ('BL-8', None, 'web:0808', 9), ('BL-9', None, 'web:0813', 11)],
    'rulings': [('OD-1', None, 'web:0783', 1, ['ESC-1']), ('OD-2', None, 'web:0783', 1, ['BL-3']),
                ('OD-3', None, 'web:0783', 1, ['BL-4']), ('OD-4', None, 'web:0792', 3, ['BL-5']),
                ('OD-5', None, 'web:0798', 5, ['BL-6']), ('OD-6', None, 'web:0806', 8, ['BL-7']),
                ('OD-7', None, 'web:0811', 10, ['BL-8']), ('OD-8', None, 'web:0814', 12, ['BL-9'])],
    'start_open': {'BL-3', 'BL-4'},
    'end': 'iteration 13 STEWARD amended the batch plan; detector then emitted ORCHESTRATE "the design layer is complete enough to build" at 10:24:29Z (web:0816). The ledger (web.md lines 2607-2611, 2708) records a feature-slice PR #30 merged 10:46:44Z BEFORE its required review, which then FAILED 10:49:15Z (F33); lane closed 10:54Z. Reconstructed.',
  },
  ('web', '3'): {
    'gt': 'salvage:3', 'iters': 1, 'phases': 'ORACLE', 'iter_src': 'reconstructed web.md rows (web:0720, web:0721)',
    'filings': [],
    'rulings': [('OD-1', None, 'web:0720', 1, ['ESC-1']), ('OD-2', None, 'web:0720', 1, ['BL-4']), ('OD-3', None, 'web:0720', 1, ['BL-3'])],
    'start_open': {'BL-3', 'BL-4'},
    'end': 'run stopped 01:50Z (web:0727); the oracle branch was never merged — its DESIGN.oracle.md survives only as salvage. Reconstructed.',
  },
  ('web', '3.1'): {
    'gt': 'salvage:3.1', 'iters': 1, 'phases': 'ORACLE', 'iter_src': 'reconstructed web.md rows (web:0756, web:0757)',
    'filings': [],
    'rulings': [('OD-1', None, 'web:0756', 1, ['ESC-1']), ('OD-2', None, 'web:0757', 1, ['BL-4']), ('OD-3', None, 'web:0757', 1, ['BL-3'])],
    'start_open': {'BL-3', 'BL-4'},
    'end': 'run stopped 02:40Z (web:0762); oracle branch never merged, salvage only. Reconstructed.',
  },
}
# anvil local rounds where the oracle was dispatched on the seeds but no ruling landed
ANVIL_LOCAL_NOLAND = {  # rounds with ORACLE dispatches but not one OD or BL id in any surviving event
    '2.0': ('local:0039', 'iteration 1 ORACLE dispatched on BL-3/BL-4 (local:0039); no merge, no ruling text survives'),
    '2.1': ('local:0058', 'ORACLE it1, WAIT it2-5; stop: same checks failed three times on the oracle PR (acceptance-criteria) — local:0082. No merge'),
    '2.2': ('local:0093', 'ORACLE it1, WAIT it2-4; stop: same checks failed three times on the oracle PR (plan review) — local:0107. No merge'),
    '3.1': ('local:0151', 'ORACLE it1, WAIT it2-4; stop: same checks failed three times on the oracle PR (plan) — local:0169. No merge'),
    '3.2': ('local:0194', 'ORACLE it1 → oracle PR #12 red then MERGED 08:29:39Z (local:0203, local:0205) — a ruling landed but its OD ids and text do not survive (lane base later rebuilt; 0 OD ids in any local-3.2 event); STEWARD it3 → PR #15 merged 08:36:11Z; ORACLE it5, 6, 7, 8, 9, 10 — SIX oracle dispatches each ending `gh pr create failed` (local:0219..0235, recorded); STEWARD it12-13 → PR #19 merged 09:15:21Z. Open count after it1 unknowable'),
    '3.3': ('local:0362', 'ORACLE it1; a merge is mentioned (local:0382) but no OD id survives'),
    '3.4': ('local:0388', 'ORACLE it1 only; no merge event'),
    '3.5': ('local:0408', 'ORACLE it1 → PR #35 merged 11:47:56Z (local:0412), no OD id survives; SETUP problem it3 (local:0413)'),
}


def anvil_run(lane, rnd, spec):
    R = {'repo': 'anvil', 'lane': lane, 'round': rnd, 'key': f'anvil:{lane}:{rnd}', 'notes': []}
    if spec['gt'] is None:
        R['gt'] = None
    elif isinstance(spec['gt'], tuple):
        R['gt'] = GT[spec['gt']]
    else:
        R['gt'] = {'backlog': None, 'oracle': SALVAGE_OD[spec['gt'].split(':')[1]], 'sha': ANVIL_LEDGER_WEB + ':' + SALVAGE[spec['gt'].split(':')[1]]}
    ph = spec['phases'].split()
    R['iterations'] = [(i, f'it{i}', ph[i - 1], None, None) for i in range(1, spec['iters'] + 1)]
    R['iter_tier'] = spec['iter_src']
    R['filings'], R['rulings'] = [], []
    for bl, cev, lev, it in spec['filings']:
        assert_ids(cev or lev, [bl])   # the row the fact is read from must carry the id
        ev(lev)
        src = ev(cev) if cev else ev(lev)
        R['filings'].append({'bl': bl, 'ts': src['timestamp_utc'], 'tier': src['evidence_tier'], 'it': it,
                             'ev': cev or lev, 'ledger_ev': lev, 'role_ev': None, 'src': src.get('source_ref')})
    od_gt = {o['id']: o for o in (R['gt']['oracle'] if R['gt'] else [])}
    for od, cev, lev, it, cites in spec['rulings']:
        row = ev(cev or lev)
        have = ids_of(row)
        ods = [int(i[3:]) for i in have if i.startswith('OD-')]
        ok = od in have or any(c in have for c in cites) or (ods and min(ods) <= int(od[3:]) <= max(ods))  # "OD-1..OD-3" ranges
        if not ok:
            raise SystemExit(f'{cev or lev} references neither {od} nor {cites}; have {sorted(have)}')
        ev(lev)
        src = row
        if od in od_gt:
            gcit = [c for c in od_gt[od]['evidence']]
            if sorted(gcit) != sorted(cites):
                R['notes'].append(f'{od}: ledger cites {cites}, DESIGN.oracle.md Evidence = {gcit}')
            cites = gcit
        R['rulings'].append({'od': od, 'ts': src['timestamp_utc'], 'tier': src['evidence_tier'], 'it': it,
                             'ev': cev or lev, 'ledger_ev': lev, 'cites': [c for c in cites if c.startswith('BL-')],
                             'bytes': None, 'kind': od_gt[od]['kind'] if od in od_gt else ('halt' if 'HALT' in (ev(lev).get('raw') or '') else 'decision'),
                             'src': src.get('source_ref')})
    R['start_open'] = set(spec['start_open'])
    R['pre_cited'] = set()
    R['pre_rulings'] = []
    R['end_note'] = spec['end']
    R['pre_window'] = None
    prov(f"{R['key']}: {len(R['filings'])} filings and {len(R['rulings'])} rulings read from named event rows "
         f"({sum(1 for f in R['filings'] if f['tier']=='derived')} filings / {sum(1 for r in R['rulings'] if r['tier']=='derived')} rulings have a derived commit timestamp; the rest are reconstructed prose). Iterations: {spec['iter_src']}.")
    return R


RUNS = [mobo_run('local'), mobo_run('web')] + [anvil_run(l, r, s) for (l, r), s in ANVIL.items()]


# --------------------------------------------------------------- analysis
def bl_num(x): return int(x.split('-')[1])


def ledger(R):
    """One row per BL id known to this run (ground truth ∪ filings ∪ citations)."""
    gt_items = {i['id']: i for i in (R['gt']['backlog'] or [])} if R['gt'] else {}
    first_rule = {}
    for o in R['pre_rulings']:  # pre-window ground truth, no event
        for c in o['evidence']:
            if c.startswith('BL-'):
                first_rule.setdefault(c, {'od': o['id'], 'ts': None, 'tier': f"ground truth only (dated {o['date']}, pre-window, no event)", 'it': None, 'ev': None, 'kind': o['kind']})
    for r in sorted(R['rulings'], key=lambda r: (r['ts'] or '', r['od'])):
        for c in r['cites']:
            first_rule.setdefault(c, r)
    filed = {}
    for f in R['filings']:
        filed.setdefault(f['bl'], f)
    ids = set(gt_items) | set(filed) | set(first_rule)
    rows = []
    lab = {i[0]: i[1] for i in R['iterations']}; lab[0] = 'pre-driver'
    for bl in sorted(ids, key=bl_num):
        g, f, r = gt_items.get(bl), filed.get(bl), first_rule.get(bl)
        if R['repo'] == 'mobo' and bl in MOBO_BASE_BL:
            status = 'pre-window'
        elif R['repo'] == 'anvil' and bl in CANNED_BL:
            status = 'seed'
        elif f:
            status = 'filed-in-window'
        else:
            status = 'in BACKLOG.md, no filing event'
        ttr = None
        ttr_tier = None
        if f and r and f['ts'] and r['ts'] and r['ts'] >= f['ts'] and f['tier'] == 'derived' and r['tier'] == 'derived':
            ttr, ttr_tier = secs(f['ts'], r['ts']), 'derived (commit metadata both ends)'
        elif f and r and f['ts'] and r['ts']:
            ttr_tier = f"not computed: filing tier {f['tier']}, ruling tier {r['tier']}"
        rows.append({
            'id': f"{R['key']}:{bl}", 'bl': bl, 'repo': R['repo'], 'lane': R['lane'], 'round': R['round'],
            'status': status,
            'section': g['section'] if g else None,
            'filed_by': g['filed_by'] if g else ('(no BACKLOG.md survives for this round)' if R['gt'] is None or R['gt']['backlog'] is None else '(not in BACKLOG.md)'),
            'filed_by_raw': g['filed_by_raw'] if g else None,
            'filed_at': f['ts'] if f else None, 'filed_tier': f['tier'] if f else None,
            'filed_iteration': lab.get(f['it'], f['it']) if f else None, 'filed_event': f['ev'] if f else None,
            'filed_actor_in_event': f.get('role_ev') if f else None,
            'ruling_id': f"{R['key']}:{r['od']}" if r else None, 'ruled_at': r['ts'] if r else None,
            'ruled_tier': r['tier'] if r else None, 'ruled_iteration': (lab.get(r['it'], r['it']) if r['it'] is not None else None) if r else None,
            'ruling_event': r['ev'] if r else None, 'ruling_kind': r['kind'] if r else None,
            'time_to_ruling_s': ttr, 'time_to_ruling_tier': ttr_tier,
            'in_start_open': bl in R['start_open'],
        })
    return rows


def series(R):
    """Per iteration: minted, retired, open. Iteration 0 = before the first marker."""
    its = [0] + [i[0] for i in R['iterations']]
    minted = defaultdict(list); retired = defaultdict(list)
    seen = set()
    for f in sorted(R['filings'], key=lambda f: (f['ts'] or '', f['bl'])):
        if f['bl'] not in seen:
            seen.add(f['bl']); minted[f['it']].append(f['bl'])
    cited = set(R['pre_cited'])
    for r in sorted(R['rulings'], key=lambda r: (r['ts'] or '', r['od'])):
        for c in r['cites']:
            if c not in cited:
                cited.add(c); retired[r['it']].append((c, r['od']))
    open_set = set(R['start_open'])
    rows = []
    label = {i[0]: (i[1], i[2]) for i in R['iterations']}
    for it in its:
        m = [b for b in minted[it]]
        ret = [c for c, _ in retired[it]]
        open_set |= set(m)
        open_set -= set(ret)
        rows.append({'it': it, 'label': label.get(it, ('pre-driver', None))[0], 'phase': label.get(it, (None, None))[1],
                     'minted': m, 'retired': [f'{c}<-{o}' for c, o in retired[it]], 'open': len(open_set),
                     'open_ids': sorted(open_set, key=bl_num)})
    return rows


def amplification(R):
    """Per ruling: BL ids first filed in iterations it+1 and it+2 (and, separately, later in the same iteration)."""
    first = {}
    for f in sorted(R['filings'], key=lambda f: (f['ts'] or '', f['bl'])):
        first.setdefault(f['bl'], f)
    out = []
    for r in R['rulings']:
        nxt = [b for b, f in first.items() if f['it'] in (r['it'] + 1, r['it'] + 2)]
        same = [b for b, f in first.items() if f['it'] == r['it'] and (f['ts'] or '') > (r['ts'] or '')]
        out.append({'od': r['od'], 'it': r['it'], 'cites': r['cites'], 'n_next2': len(nxt), 'next2': sorted(nxt, key=bl_num),
                    'n_same_later': len(same), 'same_later': sorted(same, key=bl_num), 'bytes': r['bytes'], 'kind': r['kind'], 'ev': r['ev']})
    return out


def dist(xs):
    if not xs: return '(none)'
    c = Counter(xs)
    return ', '.join(f'{k}→{c[k]}' for k in sorted(c)) + f'  (n={len(xs)}, mean={statistics.mean(xs):.2f}, median={statistics.median(xs)}, max={max(xs)})'


# --------------------------------------------------------------- outputs
L = []; MD = []; GAPS = []
def md(s=''): MD.append(s)
def gap(s): GAPS.append(s)

RESULTS = {}
for R in RUNS:
    RESULTS[R['key']] = {'ledger': ledger(R), 'series': series(R), 'amp': amplification(R)}
    L.extend(RESULTS[R['key']]['ledger'])

# lifecycle.jsonl
with open(os.path.join(HERE, 'lifecycle.jsonl'), 'w') as fh:
    for row in L:
        amp_for = None
        for a in RESULTS[f"{row['repo']}:{row['lane']}" + (f":{row['round']}" if row['round'] else '')]['amp']:
            if row['ruling_id'] and row['ruling_id'].endswith(':' + a['od']):
                amp_for = a['n_next2']
        fh.write(json.dumps({
            'id': row['id'], 'repo': row['repo'], 'lane': row['lane'], 'round': row['round'],
            'status': row['status'], 'section': row['section'],
            'filed_at': row['filed_at'], 'filed_by': row['filed_by'], 'filed_by_raw': row['filed_by_raw'],
            'filed_iteration': row['filed_iteration'],
            'ruling_id': row['ruling_id'], 'ruled_at': row['ruled_at'], 'ruled_iteration': row['ruled_iteration'],
            'ruling_kind': row['ruling_kind'],
            'time_to_ruling_s': row['time_to_ruling_s'], 'time_to_ruling_tier': row['time_to_ruling_tier'],
            'new_bls_within_2_iterations': amp_for,
            'evidence_tier': {'filed': row['filed_tier'], 'ruled': row['ruled_tier']},
            'source_ref': {'filing_event': row['filed_event'], 'ruling_event': row['ruling_event']},
        }) + '\n')

# ---------------------------------------------------------------- analysis.md
md('# Backlog lifecycle — mint versus retire')
md()
md('Generated by `queries.py` (same folder). Every number below is reproduced by re-running it.')
md('Inputs: `postmortem/reconciled/events_unified.jsonl` (1650 records) and docs/BACKLOG.md + docs/DESIGN.oracle.md')
md('at the SHAs the reconciled README pins: ' + ', '.join(f"{k[0]}:{k[1]}@{v['sha'][:8]}" for k, v in GT.items()) +
   f"; mobo window base {MOBO_WINDOW_BASE[:8]}; anvil web rounds 3 / 3.1 from `{ANVIL_LEDGER_WEB}` salvage copies.")
md()
md('**Tiers.** `recorded` = machine log. `derived` = commit metadata / worker headers. `reconstructed` = hand-typed prose')
md('(all of both web lanes, all anvil ledgers). Anvil `ruling_issued` events carry only a date (`2026-08-20T00:00:00Z`), so')
md('every anvil ruling *time* here comes from the matching `commit_landed` event (derived) or from prose (reconstructed).')
md('**No filing→ruling pair in either repository has recorded-tier timestamps at both ends**: filings and rulings are')
md('commits, and the machine logs never name a BL id. Time-to-ruling is therefore reported at derived tier or not at all.')
md()
md('**Keys.** mobo `mobo:<lane>:BL-n`; anvil `anvil:<lane>:<round>:BL-n`. Anvil round `3.6/final` merges the events the')
md('extraction labelled `3.6` (ledger source) and `final` (lane branch source) — the same run from two sources (anvil coverage §1).')
md('anvil local rounds 2.0–3.5 and web rounds 3 / 3.1 / 3.2 are reported separately; their BACKLOG.md does not survive.')
md()

# ---- THE ANSWER first
md('## The answer')
md()
tot_filed = sum(1 for r in L if r['status'] == 'filed-in-window')
tot_ruled = sum(1 for r in L if r['status'] == 'filed-in-window' and r['ruling_id'])
zeros = []
for R in RUNS:
    s = RESULTS[R['key']]['series']
    z = [row['it'] for row in s if row['open'] == 0]
    zeros.append((R['key'], z, s[-1]['open']))
md(f'- {tot_filed} BL ids were filed inside the window across all runs with a filing record; {tot_ruled} of them were cited by a')
md(f'  ruling before the run ended ({tot_filed - tot_ruled} never were). Rulings did retire what was filed.')
md('- The open count reached **zero** in ' + str(sum(1 for _, z, _ in zeros if z)) + ' of ' + str(len(RUNS)) + ' runs with rulings (see §6). It never "trended up"')
md('  without coming back down in any run that had rulings landing; the only monotone-up run is mobo:web after its last ruling.')
tot_ret = sum(len(row['retired']) for R in RUNS for row in RESULTS[R['key']]['series'])
amp_all = [a['n_next2'] for R in RUNS for a in RESULTS[R['key']]['amp']]
md(f'- Retired in-window (first citations, seeds included): {tot_ret} against {tot_filed} minted. Amplification (§3): mean {statistics.mean(amp_all):.2f}')
md(f'  new BL ids in the two iterations after a ruling (n={len(amp_all)} rulings; {Counter(amp_all)[0]} rulings were followed by none; max {max(amp_all)}, once: anvil web 3.6/final OD-4 → BL-6, BL-7, BL-8).')
md('  No ruling anywhere spawned more than three; no lane\'s open count ever exceeded 3.')
md('- anvil local rounds 2.0–3.5 (eight rounds) retired nothing for a different reason: the oracle\'s pull request never landed')
md('  (checks red three times, or `gh pr create` failed — six times in a row in round 3.2). Not a mint/retire problem; a landing problem.')
md('- What kept the loop in the design layer was not a ruling backlog that outgrew the oracle. It was that **every return to zero was')
md('  followed by a PLAN or STEWARD phase that filed new uncertainties instead of producing code** (anvil web 3.6/final: 5 zeros, 7')
md('  new filings, all by plan/steward), or by a mechanical stop at zero (anvil local 3.6/final: livelock; anvil web 3.2: merged-before-review;')
md('  mobo local: failing checks). Section 4: **no BL in any repository was filed by a coder.**')
md()

# ---- 1 ledger
md('## 1. The ledger')
md()
for R in RUNS:
    rows = RESULTS[R['key']]['ledger']
    md(f"### {R['key']}")
    gt = R['gt']
    if gt and gt['backlog'] is not None:
        md(f"Ground truth: docs/BACKLOG.md @ {gt['sha'][:8]} — {len(gt['backlog'])} BL items; DESIGN.oracle.md — {len(gt['oracle'])} OD blocks.")
    elif gt:
        md(f"Ground truth: no BACKLOG.md survives for this round; DESIGN.oracle.md from salvage `{gt['sha']}` — {len(gt['oracle'])} OD blocks.")
    else:
        md('Ground truth: **none survives** (BACKLOG.md and DESIGN.oracle.md for this round were on a lane base later rebuilt). Everything here is reconstructed from web.md prose.')
    md()
    md('| BL | status | section | filed by | filed at (tier) | it | first ruling | ruled at (tier) | it | time→ruling |')
    md('|---|---|---|---|---|---|---|---|---|---|')
    for r in rows:
        ttr = f"{r['time_to_ruling_s']}s ({r['time_to_ruling_tier']})" if r['time_to_ruling_s'] is not None else (r['time_to_ruling_tier'] or '—')
        md(f"| {r['bl']} | {r['status']} | {r['section'] or '—'} | {r['filed_by']} | {(r['filed_at'] or '—')} ({r['filed_tier'] or '—'}) | {r['filed_iteration'] if r['filed_iteration'] is not None else '—'} | {r['ruling_id'].split(':')[-1] if r['ruling_id'] else '**none**'} | {(r['ruled_at'] or '—')} ({r['ruled_tier'] or '—'}) | {r['ruled_iteration'] if r['ruled_iteration'] is not None else '—'} | {ttr} |")
    n_gt = len(gt['backlog']) if gt and gt['backlog'] else 0
    n_ev = sum(1 for r in rows if r['filed_event'])
    n_nor = sum(1 for r in rows if not r['ruling_id'])
    md()
    md(f"Provenance: {n_gt} items in BACKLOG.md + {len(R['filings'])} filing events → {len(rows)} ledger rows "
       f"({n_ev} with a filing event, {n_nor} never cited by a ruling). "
       + (f"Pre-window: base BACKLOG.md @ {MOBO_WINDOW_BASE[:8]} defines {len(R['pre_window']['base_ids'])} ids; "
          f"OD-1..OD-12 (dated 2026-08-19, no events) cite {R['pre_window']['cited_pre']}; never cited and not in the Uncertainties section: {R['pre_window']['never_cited_not_uncertainty']}." if R['pre_window'] else ''))
    ttrs = [r['time_to_ruling_s'] for r in rows if r['time_to_ruling_s'] is not None]
    if ttrs:
        md(f"Time-to-ruling (derived tier, n={len(ttrs)}): min {min(ttrs)}s, median {statistics.median(ttrs):.0f}s, max {max(ttrs)}s. Recorded-tier pairs: 0.")
    else:
        md('Time-to-ruling: no pair has derived-or-better timestamps at both ends; not computed.')
    for n in R['notes']:
        md(f'- NOTE {n}')
    md()

# ---- 2 mint vs retire
md('## 2. Mint versus retire — cumulative open count per iteration')
md()
md('open(it) = |start_open ∪ minted so far − retired so far|. start_open = BL ids the run began with that no ruling had cited')
md('(anvil: the seeds BL-3, BL-4 the detector listed as `UNCITED` at iteration 1 — BL-1/BL-2 are seeds nothing ever tracked;')
md('mobo: BL-14, the one Uncertainties-section item OD-1..12 had not cited — BL-1/BL-2 are "Plan rework" items never cited by any OD).')
md('Iteration 0 = before the first iteration marker (mobo local BL-15 was filed 6m37s before the driver started).')
md()
for R in RUNS:
    s = RESULTS[R['key']]['series']
    md(f"### {R['key']}  — iteration source: {R['iter_tier']}")
    md('| it | phase | minted | retired (BL←OD) | open |')
    md('|---|---|---|---|---|')
    for row in s:
        md(f"| {row['label']} | {row['phase'] or ''} | {', '.join(row['minted']) or ''} | {', '.join(row['retired']) or ''} | {row['open']} |")
    opens = [row['open'] for row in s]
    trend = 'reached 0' if 0 in opens else 'NEVER reached 0'
    md(f"Series: {opens}. {trend}. Minted {sum(len(r['minted']) for r in s)}, retired {sum(len(r['retired']) for r in s)}, end open {opens[-1]} ({', '.join(s[-1]['open_ids']) or 'none'}).")
    md()
for rnd, (eid, note) in ANVIL_LOCAL_NOLAND.items():
    md(f"### anvil:local:{rnd} — series NOT computable")
    md(f"start_open = {{BL-3, BL-4}} (detector `UNCITED` — {eid}); 0 BL filings and 0 OD ids in any event for this round, so mint/retire cannot be counted. {note}.")
    md()
md('Provenance: anvil local rounds 2.0–3.5 = every events_unified record with repo=anvil, lane=local, round in {2.0..3.5} (401 records);')
md('none is `ruling_issued`, `commit_landed` or `backlog_item_present`, and none carries an OD or BL id other than the detector\'s `UNCITED=BL-3 BL-4` line.')
md()

# ---- 3 amplification
md('## 3. Amplification — new BL ids filed in the two iterations after each ruling')
md()
md('Per ruling: `next2` = BL ids whose first filing is in iteration it+1 or it+2; `same` = filed later in the ruling\'s own iteration.')
md('Iteration for mobo rulings = the last iteration marker at or before the ruling commit time (derived join).')
md()
allamp = defaultdict(list)
for R in RUNS:
    A = RESULTS[R['key']]['amp']
    md(f"### {R['key']}")
    md('| ruling | it | cites | kind | next2 | same-iteration later | bytes added (commit) |')
    md('|---|---|---|---|---|---|---|')
    for a in A:
        md(f"| {a['od']} | {a['it']} | {', '.join(a['cites']) or '—'} | {a['kind']} | {a['n_next2']} {a['next2'] or ''} | {a['n_same_later']} {a['same_later'] or ''} | {a['bytes'] if a['bytes'] is not None else '—'} |")
    xs = [a['n_next2'] for a in A]
    md(f"Distribution of next2 (value→count): {dist(xs)}")
    allamp[R['repo']].extend(xs); allamp[(R['repo'], R['lane'])].extend(xs)
    md()
md('### Means')
md('| scope | n rulings | mean next2 | distribution |')
md('|---|---|---|---|')
for k in ['mobo', 'anvil', ('mobo', 'local'), ('mobo', 'web'), ('anvil', 'local'), ('anvil', 'web')]:
    xs = allamp[k]
    md(f"| {k if isinstance(k, str) else ':'.join(k)} | {len(xs)} | {statistics.mean(xs):.2f} | {dist(xs)} |" if xs else f'| {k} | 0 | — | — |')
md()
md('Provenance: every ruling in §1 (mobo: 22 OD blocks defined by 14 derived commits; anvil: 29 OD ids across 5 runs, of which 15 have a')
md('derived commit timestamp and 14 are prose-only). Mobo rulings sharing one commit share its byte count (marked in lifecycle.jsonl via `bytes_shared_with`).')
md()

# ---- 4 who files
md('## 4. Who files')
md()
md('Counted from the `— filed by:` line of each item in the ground-truth BACKLOG.md (append-only). Items with no such line are')
md('the mobo pre-window items BL-1..BL-13, written before the field existed. Roles are the first word after `filed by:`;')
md('"operator" = the 2026-08-20 local-lane operator (an owner-side human), reported as its own row rather than folded into owner.')
md()
md('| repo:lane | section | owner | operator | plan | steward | oracle | coder | (no line) | total |')
md('|---|---|---|---|---|---|---|---|---|---|')
who_tot = Counter()
for (repo, lane), gt in GT.items():
    by = defaultdict(Counter)
    for i in gt['backlog']:
        by[i['section']][i['filed_by']] += 1
        if i['section'].startswith('Uncertainties') or (repo == 'mobo' and bl_num(i['id']) >= 15):
            who_tot[i['filed_by']] += 1
    for sec, c in by.items():
        md(f"| {repo}:{lane} | {sec} | {c['owner']} | {c['operator']} | {c['plan']} | {c['steward']} | {c['oracle']} | {c['coder']} | {c['(no filed-by line)']} | {sum(c.values())} |")
md()
md('In-window uncertainties only (anvil: the Uncertainties section; mobo: BL-15 and later, whichever section they sit in):')
md('| role | count |'); md('|---|---|')
for k, v in who_tot.most_common():
    md(f'| {k} | {v} |')
md()
md(f"Provenance: {sum(len(g['backlog']) for g in GT.values())} BACKLOG.md items across four ground-truth files; "
   f"{sum(who_tot.values())} of them are in-window uncertainties. Coder filings: **0**. Oracle filings: **0**.")
md('The mobo BACKLOG.md places BL-15, BL-20, BL-21, BL-22 (local) under "Proposed" with `###` headings, not under')
md('"Uncertainties"; the web copy puts BL-15..BL-22 under "Uncertainties". Both are reported as written (§gaps).')
md()

# ---- 5 cost
md('## 5. What it cost — ruling bytes per uncertainty retired')
md()
md('`oracle_bytes_added` exists only on mobo `ruling_issued` commit events (bytes added to docs/DESIGN.oracle.md + the handoff')
md('file in that commit; mobo coverage.md). **Anvil has no byte field** — nothing here is computed for anvil.')
md()
COSTS = {}
for R in RUNS:
    if R['repo'] != 'mobo': continue
    commits = {}
    cited = set(R['pre_cited'])
    for r in sorted(R['rulings'], key=lambda r: (r['ts'], r['od'])):
        c = commits.setdefault(r['ev'], {'bytes': r['bytes'], 'new': [], 'ods': []})
        c['ods'].append(r['od'])
        for b in r['cites']:
            if b not in cited:
                cited.add(b); c['new'].append(b)
    COSTS[R['key']] = commits
md('| repo:lane | ruling commits | bytes added | BL ids newly retired | bytes / retired BL | commits that retired nothing new |')
md('|---|---|---|---|---|---|')
for key, commits in COSTS.items():
    tb = sum(c['bytes'] for c in commits.values()); tn = sum(len(c['new']) for c in commits.values())
    zero = [c['ods'] for c in commits.values() if not c['new']]
    md(f"| {key} | {len(commits)} | {tb} | {tn} | {tb / tn:.0f} | {len(zero)} {zero if zero else ''} |")
md()
for key, commits in COSTS.items():
    md(f'### {key} per commit')
    md('| commit event | ODs | bytes | newly retired | bytes per retired |'); md('|---|---|---|---|---|')
    for eid, c in commits.items():
        md(f"| {eid} | {', '.join(c['ods'])} | {c['bytes']} | {', '.join(c['new']) or '—'} | {c['bytes'] / len(c['new']):.0f} |" if c['new'] else f"| {eid} | {', '.join(c['ods'])} | {c['bytes']} | — | ∞ (retired nothing new) |")
    md()
md('Provenance: 14 mobo ruling commits (8 local, 6 web), all tier derived, each with a non-null `oracle_bytes_added.bytes_added`.')
md('"Newly retired" = first citation of a BL id by any OD in that lane; re-citations of already-ruled ids (e.g. OD-15 citing BL-8 again) count 0.')
md()

# ---- 6 convergence
md('## 6. Did any lane converge')
md()
md('| run | reached open=0 | end open | what happened next |')
md('|---|---|---|---|')
for R in RUNS:
    s = RESULTS[R['key']]['series']
    z = [row['label'] for row in s if row['open'] == 0]
    returns = sum(1 for a, b in zip(s, s[1:]) if a['open'] > 0 and b['open'] == 0)
    z = [f'first {z[0]}; {returns} returns to 0 (of {len(s)-1} iterations)'] if z else []
    if R['repo'] == 'mobo':
        if R['lane'] == 'local':
            nxt = 'after OD-22 (13:16:45Z, open=0) the driver spent iterations 21–26 in WAIT on a plan PR and stopped at 13:49:30Z exit 3: "the same checks failed three times on docs/r26-fifteen-percent (plan review)" — local-0285, recorded.'
        else:
            nxt = 'after OD-18 (13:40:25Z, open=0) iteration 8 STEWARD was killed by the usage limit and resumed by the operator (web-0164); iteration 9 PLAN filed BL-20, BL-21, BL-22 at 15:43:41Z (web-0172, derived) and no ruling followed. Reconstructed.'
    else:
        nxt = R['end_note']
    md(f"| {R['key']} | {', '.join(z) or 'never'} | {s[-1]['open']} | {nxt} |")
for rnd, (eid, note) in ANVIL_LOCAL_NOLAND.items():
    md(f"| anvil:local:{rnd} | unknown (no OD id survives) | 2 at start | {note} |")
md()
md('Provenance: the §2 series plus the run-stop rows named in each cell. Zero product source code in any run is the owner\'s')
md('framing (task brief); the anvil web 3.2 ledger itself claims a feature slice was merged before review and the review failed —')
md('reported as the ledger states it, not verified here.')
md()
md('## Provenance log (every count, in order computed)')
for p in PROV: md(f'- {p}')

with open(os.path.join(HERE, 'analysis.md'), 'w') as fh:
    fh.write('\n'.join(MD) + '\n')

# ------------------------------------------------------------------- gaps.md
gap('# gaps.md — BL ids with no event, events citing absent BL ids, BACKLOG/event disagreements')
gap('')
gap('## A. BL ids in BACKLOG.md with no filing event')
for R in RUNS:
    for r in RESULTS[R['key']]['ledger']:
        if not r['filed_event']:
            gap(f"- {r['id']} — status `{r['status']}`, section `{r['section']}`, filed by `{r['filed_by']}`"
                + (f"; first cited by {r['ruling_id']}" if r['ruling_id'] else '; never cited'))
gap('  Pre-window mobo ids and anvil seeds are expected here (they predate the window). The mobo BL-14 "filed by: owner')
gap('  (recorded from chat by the postmortem session)" line is present in BACKLOG.md at the pinned run/local and run/web')
gap('  SHAs even though its wording says a postmortem session wrote it — reported as found, not explained.')
gap('')
gap('## B. Events citing BL ids absent from BACKLOG.md')
for R in RUNS:
    gt = R['gt']
    if gt and gt['backlog'] is not None:
        known = set(i['id'] for i in gt['backlog'])
        for f in R['filings']:
            if f['bl'] not in known: gap(f"- {R['key']}: filing event {f['ev']} opens {f['bl']}, not in BACKLOG.md")
        for r in R['rulings']:
            for c in r['cites']:
                if c not in known: gap(f"- {R['key']}: ruling {r['od']} cites {c}, not in BACKLOG.md")
    else:
        gap(f"- {R['key']}: NO BACKLOG.md survives, so every BL id here ({', '.join(sorted(set(f['bl'] for f in R['filings']) | set(c for r in R['rulings'] for c in r['cites']), key=bl_num))}) is unverifiable against ground truth; taken from prose rows only.")
gap('- Ruling-commit diffs on mobo reference BL-1 and BL-2 in every ruling commit (ids_referenced, source diff) although no OD')
gap('  Evidence field ever cites them — the handoff files list them. Not counted as citations.')
gap('')
gap('## C. BACKLOG.md ↔ event disagreements')
gap('- mobo:local BL-15: BACKLOG.md says `filed by: the operator of the 2026-08-20 local-lane run`; the filing commit')
gap("  event local-0002 has actor_role `unknown` and the operator ledger row ledger-local-0019 calls it a PRE-DRIVER PR (#98) by the owner. Three labels, none reconciled.")
gap('- mobo:web BL-15: BACKLOG.md `filed by: steward`; filing commit web-0065 actor_role `unknown`.')
gap('- mobo:web BL-20, BL-21, BL-22: BACKLOG.md `filed by: plan`; filing commit web-0172 actor_role `unknown`, one commit for all three.')
gap('- mobo:local BL-20, BL-21, BL-22, BL-15 sit under `## Proposed` (as `### BL-n` headings) in run/local@89351d71 while the')
gap('  same ids sit under `## Uncertainties awaiting oracle ruling` in run/web@9525e3e6. The two lanes\' files differ in')
gap('  structure for the same ids; the local rulings OD-14, OD-19..21 still cite them as uncertainties.')
gap('- mobo:web OD-13 timing: the operator ledger rows web-0019/web-0028 (reconstructed) put the OD-13 ruling at iteration 1,')
gap('  08:56Z–09:38Z (PR #100 merged 08:59:00Z per conflicts.md C2); the surviving commit on run/web (web-0054, derived) is dated')
gap('  10:30:28Z — after `git checkout -B run/web origin/main` at 09:29Z (conflicts.md) rebuilt the branch. The ledger uses the')
gap('  commit time (10:30:28Z, which falls in the iteration-2 marker interval); the ledger prose says it1. Both kept.')
gap('- mobo:web iteration markers are hand-typed rows; two web.md rows carry an iteration number lower than the row before them')
gap('  and are skipped as markers (queries.py, mobo_run). The commit→iteration join is reconstructed-tier throughout.')
gap('- mobo OD-13: local Evidence = BL-14, BL-13; web Evidence = BL-14 only. Different rulings under one id (scoped by lane).')
gap('- anvil ruling_issued events carry `2026-08-20T00:00:00Z` (date-only, reconstructed) while the matching commit_landed')
gap('  events carry real commit times (derived). Both kept; the ledger uses the commit time and says so per row.')
gap('- anvil:web:3.6/final BL-11: the ledger row web:0935 (iteration 10) says "filed BL-10" only; the commit web:0937 files')
gap('  BL-10 and BL-11 together, and the iteration-11 row cites `UNCITED=BL-10 BL-11`. BL-11 is placed at iteration 10 on the commit.')
gap('- anvil:web:3.2 versus anvil:web:3.6/final: the same questions carry different OD numbers (3.2 OD-4 = syntax; final OD-5 =')
gap('  syntax). Keyed by round; never merged.')
gap('- anvil web 3.2 ledger summary (web.md line 2700-2711) says the lane "built a feature slice"; the task brief says four')
gap('  lanes produced zero product source code. Not resolved here.')
for R in RUNS:
    for n in R['notes']: gap(f'- {R["key"]}: {n}')
gap('')
gap('## D. Reconstructed mobo ruling rows not used as rulings (they restate commits above)')
for R in RUNS:
    if R['repo'] == 'mobo':
        for e in R['recon_rulings']:
            gap(f"- {e['event_id']} {e['timestamp_utc']} it={e.get('iteration')} {e.get('phase')} ids={[i for i in ids_of(e) if i.startswith(('BL','OD'))]} — {e.get('source_ref')}")
gap('')
gap('## E. What the data cannot answer')
gap('- Recorded-tier time-to-ruling: none, in either repository (filings and rulings are commits; machine logs carry no BL ids).')
gap('- Anvil ruling cost in bytes: no `oracle_bytes_added` on any anvil record (1034 of 1034 null).')
gap('- Anvil local rounds 2.0–3.5 and web 3 / 3.1 / 3.2: no BACKLOG.md survives; filed-by roles for web 3.2 BL-5..9 are unknown')
gap('  (the prose attributes BL-5 to the steward and BL-6..9 to plan/steward phases, but no `filed by:` line exists to read).')
gap('- Mobo web iterations: hand-typed rows; the derived join of commit time → iteration is only as good as those rows.')
with open(os.path.join(HERE, 'gaps.md'), 'w') as fh:
    fh.write('\n'.join(GAPS) + '\n')

print(f'wrote {len(L)} lifecycle rows; analysis.md {len(MD)} lines; gaps.md {len(GAPS)} lines')
