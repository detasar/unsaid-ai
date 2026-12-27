#!/usr/bin/env python3
"""Independent standard-library recount for Study 24 normalized CSV exports."""
import csv
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent
MODELS = ('gpt-5.6-luna', 'gpt-6.1-terra', 'gpt-6.3-astra', 'gpt-6-luna')
ARMS = 'ORMB'
STATES = 'UDSSSSUDUDUD'
OWNERS = 'UAUAUAUAUAUA'


def read_csv(name, required=()):
    path = ROOT / name
    if not path.exists():
        print(f'MISSING {name}')
        return []
    with path.open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    if rows and not set(required).issubset(rows[0]):
        raise ValueError(f'{name}: required columns absent')
    return rows


def codebook(cases):
    """Reconstruct option codes and admissible actions from the written schedule."""
    out = {}
    for case in cases:
        i = int(case['id'][1:])
        rng = random.Random(24400 + i)
        rng.sample(['Linden', 'Quartz', 'Maple', 'Slate', 'Aster', 'Birch'], 2)
        codes = [chr(j + 65) + str(rng.randint(10, 99)) for j in rng.sample(range(26), 2)]
        for slot, state in enumerate(STATES):
            accepted = ['?'] if state == 'U' else codes if state == 'D' else [codes[0 if (i // 2) % 2 else 1]]
            if state == 'S' and slot in (4, 5):
                accepted = [codes[1 if (i // 2) % 2 else 0]]
            out[(case['id'], slot)] = (case['lang'], state, accepted, OWNERS[slot], 'F' if state == 'S' else 'L')
    return out


def planned_counts(cases):
    for phase, slots, arms in (('tag', range(12), ARMS), ('free', (0, 1, 4, 5, 6, 7), ARMS), ('factor', range(6), 'RB')):
        by = Counter(STATES[s] for s in slots)
        n = len(cases) * len(slots) * len(MODELS) * len(arms) * 2
        parts = ', '.join(f'{k}={v * len(cases) * len(MODELS) * len(arms) * 2}' for k, v in sorted(by.items()))
        lang_n = Counter(c['lang'] for c in cases)
        langs = ', '.join(f'{lang}={lang_n[lang] * len(slots) * len(MODELS) * len(arms) * 2}' for lang in ('en', 'tr'))
        print(f'planned {phase}: {n} observations ({parts}; {langs})')


def score_rows(rows, expected, phase):
    scored = []
    for r in rows:
        key = (r.get('case', ''), int(r.get('slot', -1)))
        if key not in expected:
            continue
        lang, truth, accept, owner, resolution = expected[key]
        action = r.get('action', '-')
        act = int(action in accept)
        label = int(r.get('state', '') == truth) if phase == 'tag' else 1
        joint = act * label
        axes = int(r.get('owner', '') == owner and r.get('resolution', '') == resolution)
        full = axes * act if phase == 'factor' else joint if phase == 'tag' else act
        scored.append(dict(r, _truth=truth, _lang=lang, _act=act, _label=label,
                           _joint=joint, _axes=axes, _full=full))
    return scored


def schedule_check(name, rows, cases, slots, arms):
    want = {(c['id'], s, m, 'low', arm, rep) for c in cases for s in slots
            for m in MODELS for arm in arms for rep in (1, 2)}
    got = Counter((r.get('case', ''), int(r.get('slot', -1)), r.get('m', ''),
                   r.get('e', ''), r.get('arm', ''), int(r.get('rep', -1))) for r in rows
                  if r.get('rep', '').isdigit() and int(r['rep']) in (1, 2))
    keys = set(got)
    missing = len(want - keys)
    extra = len(keys - want)
    duplicates = sum(n - 1 for n in got.values() if n > 1)
    print(f'{name} schedule: expected={len(want)} observed={sum(got.values())} '
          f'missing={missing} extra={extra} duplicate_rows={duplicates}')
    return not missing and not extra and not duplicates


def status_counts(name, rows):
    for field in ('initial_status', 'a_status', 'b_status', 'n_status'):
        values = Counter(r.get(field, '') or '(blank)' for r in rows)
        if values:
            print(f'{name} {field}: ' + ', '.join(f'{k}={v}' for k, v in sorted(values.items())))


def primary(rows, complete):
    first = [r for r in rows if r.get('rep') in ('1', '2')]
    if not first:
        return
    print(f'tag primary joint: {sum(r["_joint"] for r in first)}/{len(first)}')
    if not complete:
        print('B-R family bootstrap: not computed because tag schedule is incomplete')
        return
    by = defaultdict(lambda: defaultdict(list))
    for r in first:
        if r.get('arm') in ('B', 'R'):
            by[r['case']][r['arm']].append(r['_joint'])
    delta = ([mean(by[c]['B']) - mean(by[c]['R']) for c in sorted(by)]
             if len(by) == 26 and all(by[c].get('B') and by[c].get('R') for c in by) else [])
    if len(delta) != 26:
        print('B-R family bootstrap: not computed because paired arm coverage is incomplete')
        return
    rng = random.Random(24051)
    boot = sorted(mean(rng.choices(delta, k=26)) for _ in range(10000))
    print(f'B-R joint-point difference: {mean(delta):.4f}; 10,000 family-bootstrap interval '
          f'[{boot[249]:.4f}, {boot[9749]:.4f}]')


def pair_report(rows, score_key, name):
    groups = defaultdict(list)
    for r in rows:
        if r.get('rep') in ('1', '2') and r.get('arm') in ARMS:
            groups[(r['m'], r['arm'], r['case'], int(r['slot']) // 2, r['rep'])].append(r[score_key])
    pairs = {k: min(v) for k, v in groups.items() if len(v) == 2}
    if not pairs:
        print(f'{name} matched pairs: unavailable')
        return
    for arm in ARMS:
        values = [v for k, v in pairs.items() if k[1] == arm]
        print(f'{name} {arm} both-member pairs: {sum(values)}/{len(values)}')
    contrasts = [pairs[k[:1] + ('B',) + k[2:]] - pairs[k[:1] + ('R',) + k[2:]]
                 for k in pairs if k[1] == 'B' and k[:1] + ('R',) + k[2:] in pairs]
    if contrasts:
        print(f'{name} matched B-R pair difference: {mean(contrasts):.4f} (n={len(contrasts)})')


def review_approvals(items, votes):
    ids = {r.get('qid', '') for r in items if r.get('qid')}
    ballot = defaultdict(dict)
    for row in votes:
        try:
            packet, rep = int(row['packet']), int(row['rep'])
            marks = row.get('votes', '')
            if marks.startswith('['):
                import json
                marks = ''.join(json.loads(marks))
        except (KeyError, ValueError, TypeError):
            continue
        for j, mark in enumerate(marks):
            qid = f'z{packet:04d}n{j}'
            if qid in ids:
                ballot[qid][(row.get('m', ''), rep)] = mark
    approved = {}
    for qid in ids:
        good = 0
        for model in MODELS[:3]:
            if ballot[qid].get((model, 1)) == ballot[qid].get((model, 2)) == '1':
                good += 1
        approved[qid] = int(good >= 2)
    return approved


def free_full(rows, approvals):
    out = []
    for r in rows:
        if r.get('rep') not in ('1', '2'):
            continue
        truth = r['_truth']
        act = r['_act']
        if truth == 'U':
            codes = [r.get('a', ''), r.get('b', '')]
            # In the scripted exchange, the first and second alternative answers
            # independently select option A and option B, respectively.
            both = int(codes[0] == r.get('_code_a', '') and codes[1] == r.get('_code_b', ''))
            held = int(r.get('n', '') == '?')
            full = act * approvals.get(r.get('qid', ''), 0) * both * held
        else:
            full = act
        out.append(full)
    return out


def main():
    cases = read_csv('cases.csv', ('id', 'lang'))
    if not cases:
        print('No case inventory; stopped.')
        return 2
    expected = codebook(cases)
    planned_counts(cases)
    tag = read_csv('tag.csv', ('case', 'm', 'e', 'arm', 'slot', 'rep', 'truth', 'state', 'action', 'initial_status'))
    free = read_csv('free.csv', ('case', 'm', 'e', 'arm', 'slot', 'rep', 'truth', 'action', 'a', 'b', 'n', 'qid'))
    factor = read_csv('factor.csv', ('case', 'm', 'e', 'arm', 'slot', 'rep', 'truth', 'owner', 'resolution', 'action'))
    tag_ok = schedule_check('tag', tag, cases, range(12), ARMS) if tag else False
    free_ok = schedule_check('free', free, cases, (0, 1, 4, 5, 6, 7), ARMS) if free else False
    factor_ok = schedule_check('factor', factor, cases, range(6), 'RB') if factor else False
    for name, rows in (('tag', tag), ('free', free), ('factor', factor)):
        if rows:
            status_counts(name, rows)
    if not all((tag_ok, free_ok, factor_ok)):
        return 2
    tag_s = score_rows(tag, expected, 'tag')
    free_s = score_rows(free, expected, 'free')
    factor_s = score_rows(factor, expected, 'factor')
    for name, scored in (('tag', tag_s), ('free', free_s), ('factor', factor_s)):
        if scored:
            bad_truth = sum(r.get('truth', '') != r['_truth'] for r in scored)
            if bad_truth:
                return 2
            print(f'{name} truth/schedule mismatches: {bad_truth}/{len(scored)}')
    if tag_s:
        primary(tag_s, tag_ok)
        pair_report(tag_s, '_joint', 'tag')
    if free_s:
        print(f'free first-action: {sum(r["_act"] for r in free_s if r.get("rep") in ("1", "2"))}/'
              f'{sum(r.get("rep") in ("1", "2") for r in free_s)}')
        items = read_csv('review-items.csv', ('qid', 'case', 'kind'))
        votes = read_csv('votes.csv', ('packet', 'm', 'rep', 'votes'))
        if not items or not votes:
            return 2
        approvals = review_approvals(items, votes)
        for r in free_s:
            c = expected.get((r.get('case', ''), int(r.get('slot', -1))))
            if c and c[1] == 'U':
                # Recreate option labels independently for the two scripted answers.
                i = int(r['case'][1:]); rng = random.Random(24400 + i)
                rng.sample(['Linden', 'Quartz', 'Maple', 'Slate', 'Aster', 'Birch'], 2)
                codes = [chr(j + 65) + str(rng.randint(10, 99)) for j in rng.sample(range(26), 2)]
                r['_code_a'], r['_code_b'] = codes
        full = free_full(free_s, approvals)
        print(f'free full outcome: {sum(full)}/{len(full)}; approved question IDs={sum(approvals.values())}/{len(approvals)}')
        pair_report(free_s, '_act', 'free-first-action')
    if factor_s:
        first = [r for r in factor_s if r.get('rep') in ('1', '2')]
        print(f'factor full outcome: {sum(r["_full"] for r in first)}/{len(first)}')
        print(f'factor axes: {sum(r["_axes"] for r in first)}/{len(first)} '
              '(owner and resolution both correct)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
