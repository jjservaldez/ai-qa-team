#!/usr/bin/env python3
"""Build docs/traceability.md: acceptance criteria -> UI test cases -> API cases -> bugs -> Jira.

Every cell comes from a file in the repo; nothing is typed by hand:
- ACs: reviewer/inputs/story-and-acs.md
- UI test cases: test-suite/execution-copy.csv ("AC ID", "Suite", "Related bug")
- API cases: api/test-cases.md (the [ACn] markers in each case's Expected column, and its Ticket)
- Latest API verdicts: the newest verdict table per case in runs/api/ (see LATEST_API_RUNS)
- Bugs: bugs/BUG-xx.md ("Severity", "Related AC", "Jira" rows and the title)

Run from anywhere:  python3 scripts/traceability.py
"""
import csv
import glob
import os
import re
import datetime
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = 'https://github.com/jjservaldez/ai-qa-team/blob/main/'

# Newest run first; the first table that lists a case gives its latest verdict.
LATEST_API_RUNS = ['runs/api/2026-11-29-2226-smoke.md', 'runs/api/v32-regression.md']
RACE_RUN = 'runs/api/v32-race.md'


def p(*parts):
    return os.path.join(ROOT, *parts)


def ac_list(text):
    """AC ids in a text, with ranges expanded ("AC4–AC7" -> AC4, AC5, AC6, AC7)."""
    found = set(re.findall(r'AC\d+', text))
    for a, b in re.findall(r'AC(\d+)\s*[–-]\s*AC(\d+)', text):
        found.update(f'AC{n}' for n in range(int(a), int(b) + 1))
    return sorted(found, key=lambda a: int(a[2:]))


def read_acs():
    out = {}
    for line in open(p('reviewer/inputs/story-and-acs.md'), encoding='utf-8'):
        m = re.match(r'- (AC\d+): (.*)', line.strip())
        if m:
            out[m.group(1)] = m.group(2)
    return out


def read_ui_cases():
    rows = list(csv.DictReader(open(p('test-suite/execution-copy.csv'), encoding='utf-8')))
    return [{'id': r['TC ID'], 'suite': r['Suite'], 'acs': ac_list(r['AC ID']),
             'bugs': re.findall(r'(?:BUG|CAND)-\d+', r['Related bug'])} for r in rows]


def read_api_cases():
    out = []
    for line in open(p('api/test-cases.md'), encoding='utf-8'):
        m = re.match(r'\| (API-\d+[a-z]?) \| ([^|]+) \| ([^|]+) \| (.*) \| ([^|]*) \|\s*$', line)
        if m:
            out.append({'id': m.group(1), 'suite': m.group(2).strip(), 'acs': ac_list(m.group(4)),
                        'tickets': re.findall(r'(?:BUG|CAND|PO)-\d+', m.group(5))})
    return out


def read_api_verdicts():
    """Latest verdict per case. Sub-cases (API-019a, API-019b, ...) are grouped under their case
    (API-019: "a Pass, b Fail"). The race (API-055) is read from its own file: Pass only if every round passed."""
    found = {}
    for f in LATEST_API_RUNS:
        seen_here = set()
        for line in open(p(f), encoding='utf-8'):
            m = re.match(r'\| (API-\d+)([a-z]?)[^|]*\| (Pass|Fail|Question|Blocked|Info) \|', line)
            if not m:
                continue
            case, sub, verdict = m.groups()
            if case in found and case not in seen_here:
                continue  # an earlier (newer) run already gave this case
            seen_here.add(case)
            found.setdefault(case, {})
            found[case].setdefault(sub, verdict)
    verdicts = {}
    for case, subs in found.items():
        if list(subs) == ['']:
            verdicts[case] = subs['']
        else:
            verdicts[case] = ', '.join(f'{k} {v}' for k, v in sorted(subs.items()))
    rounds = [m.group(1) for m in re.finditer(r'^\| \d+ \|.*\| (Pass|Fail|Question|Blocked) \|\s*$',
                                               open(p(RACE_RUN), encoding='utf-8').read(), re.M)]
    if rounds:
        passed = rounds.count('Pass')
        verdicts['API-055'] = f"{'Pass' if passed == len(rounds) else 'Fail'}, {passed}/{len(rounds)} rounds"
    return verdicts


def read_bugs():
    out = []
    for f in sorted(glob.glob(p('bugs/BUG-*.md'))):
        s = open(f, encoding='utf-8').read()

        def row(name):
            m = re.search(r'^\| ' + name + r' \| (.*?) \|$', s, re.M)
            return m.group(1) if m else ''

        jira = re.search(r'\[(SM-\d+)\]\((https://[^)]+)\)', row('Jira'))
        out.append({'id': os.path.basename(f)[:-3],
                    'title': re.search(r'^# BUG-\d+ · (.*)$', s, re.M).group(1),
                    'severity': row('Severity'),
                    'acs': ac_list(row('Related AC')),
                    'jira': jira.group(1) if jira else '',
                    'jira_url': jira.group(2) if jira else ''})
    return out


def commit():
    try:
        return subprocess.run(['git', '-C', ROOT, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True,
                              check=True).stdout.strip()
    except Exception:
        return 'unknown'


def dirty():
    try:
        out = subprocess.run(['git', '-C', ROOT, 'status', '--porcelain'], capture_output=True, text=True,
                             check=True).stdout.strip()
        return ', plus uncommitted changes' if out else ', clean'
    except Exception:
        return ''


def main():
    acs, ui, api, verdicts, bugs = read_acs(), read_ui_cases(), read_api_cases(), read_api_verdicts(), read_bugs()

    def with_verdict(case_id):
        return f'{case_id} ({verdicts[case_id]})' if case_id in verdicts else case_id

    def bug_link(b):
        link = f"[{b['id']}]({REPO}bugs/{b['id']}.md)"
        return link + (f" · [{b['jira']}]({b['jira_url']})" if b['jira'] else '')

    lines = [
        '---',
        'title: Traceability matrix',
        '---',
        '',
        '# Traceability matrix',
        '',
        'Generated by [`scripts/traceability.py`](' + REPO + 'scripts/traceability.py) from the repository files; '
        'nothing in it is typed by hand. Run the script again after any change to the ACs, the test suites, the API '
        'design or the bug files. The API run files it reads are a fixed list in the script (`LATEST_API_RUNS`, '
        '`RACE_RUN`): a newer run is picked up only after that list is updated.',
        '',
        f'Last updated: {datetime.date.today().isoformat()} (built from commit {commit()}{dirty()}).',
        '',
        'Back to [the team](index.md) · Terms: [glossary](index.md#terms-used-on-this-site)',
        '',
        '**How to read it.** Links come from the markers in the sources, not from the triage:',
        '- UI cases: the CSV columns "AC ID" and "Related bug". A UI case linked to a bug is related to it; it does not '
        'mean the case reproduced it (BUG-03, for example, was not reproduced on the local copy).',
        '- API cases: the `[ACn]` markers (ranges such as `AC4–AC7` included) in the Expected column and the Ticket '
        f'column of [`api/test-cases.md`]({REPO}api/test-cases.md). A case marked `[ACn, assumption]` is listed under '
        'ACn too, but when its check doesn\'t hold its verdict is Question, not Fail.',
        '- Bug titles are the headings of the bug files; the Jira summaries use the shorter titles in '
        f'[`bugs/README.md`]({REPO}bugs/README.md).',
        '',
        'Known differences between the design markers and the triage or the run tables, as of 2026-12-02 (a fixed '
        'note in the script: check it again after the API design changes; the open item is the API Tester\'s):',
        f'- [Triage decision B]({REPO}runs/api/2026-11-29-triage.md) makes API-015, 016, 017, 019a and 019b AC8 Fails; '
        'API-019c is a Question (CAND-08).',
        f'- The [regression run]({REPO}runs/api/v32-regression.md) also checks AC8 in API-025 and API-051, tags BUG-05 '
        'on more cases than the design does, and tags API-008 with BUG-02 (the design gives only BACKLOG #2).',
        '- API-016\'s row says "Same as API-015", so it shares API-015\'s [AC11] by reference; the script reads no marker.',
        '- AC9 (an accepted booking) is checked by a general rule in the design ("any 2xx is [AC9]"), not by a marker '
        'on each case, so the matrix shows no API case for it.',
        '',
        f'**Sources:** the user story ({len(acs)} ACs) · the UI execution suite ({len(ui)} cases) · the API test design '
        f'({len(api)} design rows, plus the diagnostic cases listed under Gaps) · the latest API verdicts ({len(verdicts)} cases, from '
        + ', '.join(f'[`{os.path.basename(f)}`]({REPO}{f})' for f in LATEST_API_RUNS + [RACE_RUN])
        + f') · the bug reports ({len(bugs)} bugs, with their Jira keys).',
        '',
        '## By acceptance criterion',
        '',
        '| AC | Criterion | UI cases | API cases (latest verdict) | Bugs · Jira |',
        '|---|---|---|---|---|',
    ]
    for ac, text in acs.items():
        u = [c['id'] for c in ui if ac in c['acs']]
        a = [with_verdict(c['id']) for c in api if ac in c['acs']]
        b = [bug_link(x) for x in bugs if ac in x['acs']]
        lines.append(f"| {ac} | {text} | {len(u)}: {', '.join(u) or '—'} | {len(a)}: {', '.join(a) or '—'} | "
                     f"{'<br>'.join(b) or '—'} |")
    lines += [
        '',
        '## By bug',
        '',
        '| Bug | Jira | Severity | Title | ACs | UI cases linked to it (CSV "Related bug"; not a result) | API cases with it as Ticket in the design (latest verdict) |',
        '|---|---|---|---|---|---|---|',
    ]
    for b in bugs:
        u = [c['id'] for c in ui if b['id'] in c['bugs']]
        a = [with_verdict(c['id']) for c in api if b['id'] in c['tickets']]
        jira = f"[{b['jira']}]({b['jira_url']})" if b['jira'] else '—'
        lines.append(f"| [{b['id']}]({REPO}bugs/{b['id']}.md) | {jira} | {b['severity']} | {b['title']} | "
                     f"{', '.join(b['acs']) or 'none'} | {', '.join(u) or '—'} | {', '.join(a) or '—'} |")
    no_ui = [ac for ac in acs if not any(ac in c['acs'] for c in ui)]
    no_api = [ac for ac in acs if not any(ac in c['acs'] for c in api)]
    no_jira = [b['id'] for b in bugs if not b['jira']]
    no_ac = [c['id'] for c in api if not c['acs']]
    diag = sorted(set(re.findall(r'^\| (API-\d+[a-z]?) \| API-', open(p('api/test-cases.md'), encoding='utf-8').read(), re.M)))
    lines += [
        '',
        '## Gaps',
        '',
        f"- ACs with no UI case: {', '.join(no_ui) or 'none'}.",
        f"- ACs with no API case marker: {', '.join(no_api) or 'none'}" + (" (AC9 is covered by the general rule; see How to read it)." if 'AC9' in no_api else "."),
        f"- Bugs with no Jira ticket: {', '.join(no_jira) or 'none'}.",
        f"- API cases with no AC marker in the design ({len(no_ac)}). Most check an HTTP convention or a stated "
        f"assumption; API-016, 019a and 019b are AC8 Fails by triage decision B (see Known differences): "
        f"{', '.join(no_ac) or 'none'}.",
        f"- API cases with a verdict but no row in a design table (described in a paragraph instead): "
        f"{', '.join(sorted(set(verdicts) - {c['id'] for c in api} - set(diag))) or 'none'}.",
        f"- Diagnostic API cases (verdict Info, not counted above): {', '.join(diag) or 'none'}.",
        '',
    ]
    open(p('docs/traceability.md'), 'w', encoding='utf-8').write('\n'.join(lines))
    print(f'docs/traceability.md: {len(acs)} ACs, {len(ui)} UI cases, {len(api)} API cases, '
          f'{len(verdicts)} API verdicts, {len(bugs)} bugs')


if __name__ == '__main__':
    main()
