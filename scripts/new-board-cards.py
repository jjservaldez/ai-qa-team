#!/usr/bin/env python3
"""One-off: create the first cards of tasks/board (2026-12-17). Kept for the record; new cards are written by hand."""
import os

B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tasks', 'board')


def card(lane, num, title, prio, desc, ac, deps='None', parent='None', children='None', owner='to assign', sources=''):
    acl = '\n'.join(f'- [{"x" if a.startswith("x:") else " "}] {a[2:] if a.startswith("x:") else a}' for a in ac)
    body = f"""# Task {num}: {title}

**Priority:** {prio}

**Owner:** {owner}

**Description:** {desc}

**Acceptance criteria:**
{acl}

**Dependencies:** {deps}

**Parent:** {parent}

**Children:** {children}

**Sources:** {sources or 'none'}
"""
    name = f'{num} {title}'.replace('/', '-')
    with open(os.path.join(B, lane, name + '.md'), 'w', encoding='utf-8') as f:
        f.write(body)


card('TODO', '01 PARENT', 'API design aligned with the collection', 'HIGH',
     'Make the API design (api/test-cases.md) and the generated collection agree, check by check, and confirm it in a '
     'run. Started as "add AC8 markers" on 2026-12-02 and grew over five design versions (v3.6 to v3.9.1) as each '
     'review found more mismatches. The parent closes only when every child is Done and a reviewer confirms this goal.',
     ['Every check in the collection carries the marker of its design row, and `api/scripts/check-markers.py` exits 0.',
      'The date checks (AC8) catch a generic message and pass a correct fix (`api/scripts/selftest-dates.js` exits 0).',
      'A Regression confirmation run on the local copy gives the verdicts the design predicts, reviewed and triaged.',
      'The traceability matrix and the docs site reflect the new design.',
      'Aggregate review: APPROVED.'],
     children='02, 03, 04, 05, 06', owner='QA lead (aggregate review: Peer Reviewer)',
     sources='`runs/api/2026-12-02-design-v3.6-triage.md`, `runs/api/2026-12-07-design-v3.7-triage.md`')
card('Done', '02', 'Design v3.6 to v3.9 - markers, date checks and check-markers.py', 'HIGH',
     'Five rounds of design change, review and triage: AC8 markers and tickets (v3.6); a whole-term date regex and '
     'API-019 split (v3.7); `{"error"}` counted as one message, Check In only for 019a/b, API-044 (v3.8, v3.8.1); the '
     'marker inside every check name, `check-markers.py` with mutation tests, API-044b (v3.9). Recorded after the '
     'fact, when the board was created (2026-12-17).',
     ['x:Designs v3.6, v3.7, v3.8, v3.8.1 and v3.9 written by the API Tester (notes in `runs/api/2026-12-0*-design-v3.*-notes.md`).',
      'x:Each version reviewed by the Peer Reviewer (`reviewer/results/api-design-v3.6-review-a.md` to `api-design-v3.9-review.md`).',
      'x:Each review triaged by the QA lead (`runs/api/2026-12-02-design-v3.6-triage.md`, `runs/api/2026-12-07-design-v3.7-triage.md`).',
      'x:`check-markers.py` limits accepted by the QA lead (2026-12-17) and listed in its docstring; mutation tests: 11 caught, 3 known misses.'],
     parent='01', owner="API Tester (design); QA lead's assistant (scripts)",
     sources='branch `api-design-markers` (not merged yet)')
card('In Progress', '03', 'Design v3.9.1 - API-017 both dates, API-044b in Layer isolation', 'HIGH',
     'Decisions 2-4 of the v3.9 triage: API-017 needs both date fields named (or bookingdates); API-044b moves into '
     '30 Layer isolation; two more "How to read it" readings for API-044/044b.',
     ['Design v3.9.1 and the regenerated collection; Smoke, Setup and Cleanup unchanged.',
      '`check-markers.py`, `test-check-markers.py` and `selftest-dates.js` exit 0.',
      'Short review by the Peer Reviewer, then the QA lead triage.'],
     deps='02', parent='01', owner='API Tester',
     sources='`runs/api/2026-12-07-design-v3.7-triage.md`, section "After the v3.9 review"')
card('TODO', '04', 'Regression confirmation run of design v3.9.1', 'HIGH',
     'Run Setup, Regression, Layer isolation and Cleanup, plus the race, on the local copy at app commit efe2deb. The '
     'QA lead runs Newman (the command carries the password); the API Tester writes the verdicts and notes; the Peer '
     'Reviewer reviews them with `api-execution`.',
     ['The CLI log header shows the expected collection sha256 and app commit.',
      'Verdicts and notes saved (`runs/api/<prefix>-*`); JSON reports kept out of git.',
      'API-044 and API-044b observed (hypotheses H-8 and H-9).',
      'Review and QA lead triage recorded.'],
     deps='03', parent='01', owner='QA lead (Newman); API Tester (report)', sources='`api/README.md`, steps 2-6')
card('TODO', '05', 'Confirm or correct the SM-8 comment and BUG-05 from API-044/044b', 'MEDIUM',
     'The comment posted on SM-8 on 2026-12-07 and `bugs/BUG-05.md` say the booking service answers date errors with '
     '409 and an empty body. That came from reading the code. API-044 (reversed dates) and API-044b (0 nights) '
     'observe it; correct both if the run shows otherwise.',
     ['The run result for API-044/044b is quoted in `bugs/BUG-05.md`.',
      "The SM-8 comment is edited if needed, with the QA lead's OK.",
      '`api/endpoint-map.md` gets H-8 and H-9 with their result.'],
     deps='04', parent='01', owner="QA lead's assistant", sources='`bugs/jira/TRIAGE.md` (2026-12-07)')
card('TODO', '06', 'Merge the API design work and refresh the docs site', 'MEDIUM',
     'Commit and open the pull request for branch `api-design-markers`; regenerate the traceability matrix and update '
     'its fixed "Known differences" notes (v3.6-v3.9 made them stale); the Documenter updates the pages; update '
     '`api/README.md` (it still says v2 and H-1 to H-6).',
     ['PR merged by the QA lead.', '`docs/traceability.md` regenerated with correct notes.',
      'Documenter hand-off reviewed with `docs-page`.'],
     deps='04, 05', parent='01', owner="QA lead's assistant; Documenter")

TODO = [
    ('07', 'Run check-markers and the date self-test in CI', 'MEDIUM',
     'Add `check-markers.py`, `test-check-markers.py` and `selftest-dates.js` to the API CI workflow, so a mismatch '
     'fails before any run (L-39).',
     ['The workflow runs the three scripts and fails on a non-zero exit.',
      'A deliberate mismatch on a test branch turns the job red.'], '06'),
    ('08', 'Allure report for the API runs', 'MEDIUM',
     'Add `newman-reporter-allure` to the CI Smoke (later Regression), generate the Allure report and publish it to '
     'GitHub Pages even when the run fails (`if: always()`), linked from the docs site. Idea from a LinkedIn post on '
     'Playwright reports (2026-12-11).',
     ['Allure results produced in CI without exposing the login body.',
      'Report published and linked; the JSON reports are still never committed.'], '07'),
    ('09', 'Classify every failure', 'MEDIUM',
     'Add a failure category to Fail and Blocked verdicts: product bug, test or script issue, environment, flaky. '
     'Applies to the Executor and API Tester notes and to the dashboard.',
     ['Category column in the run notes of both agents.',
      "Definitions written into both agents' definitions and reviewed.", 'Dashboard shows the split.'], 'None'),
    ('10', 'Run history and trends', 'LOW',
     'Keep the CI Smoke results per run and show pass rate, flaky checks and slowest cases over the last runs in the '
     'Quality Center dashboard.',
     ['History stored without secrets.', 'Trend chart in the dashboard, with its source.'], '08'),
    ('11', 'Pilot on Gjokaj Test Lab - measure agent recall', 'HIGH',
     'Run the team on a lab with planted defects (API client: 4 bugs, or Bug hunt: 8) to measure, for the first time, '
     'how many known defects each agent finds. Cite and link the site; never publish its solutions.',
     ['The QA lead picks the lab.', 'Recall per agent recorded with evidence.',
      'Write-up for the docs site, reviewed.'], 'None'),
    ('12', 'Evidence index', 'MEDIUM',
     'An index of evidence IDs (EV-xxx: case, bug, file path, what it shows), from the idea in '
     'yuva-1237/E-commerce_manual_QA_suite.',
     ['The index covers the existing UI and API evidence.', 'Bug files and Jira drafts link EV IDs.'], 'None'),
    ('13', 'Executed vs designed in the matrix and dashboard', 'MEDIUM',
     'Show per AC how many cases were designed and how many were executed, so "designed" is never read as "tested".',
     ['The traceability matrix and the dashboard show both counts, with sources.'], '06'),
    ('14', 'Jira state in the dashboard', 'LOW',
     'Bring the status of SM-4 to SM-10 (and later tickets) into the Quality Center, read-only.',
     ['Status per bug shown with its Jira link; nothing written to Jira.'], 'None'),
    ('15', 'Decision tables in the test plan', 'LOW',
     'Decision tables for the booking validation rules (AC4-AC8 and the dates) in the test plan.',
     ['Tables reviewed against the ACs and the API design.'], 'None'),
    ('16', 'Exit criteria and sign-off in the closing report', 'LOW',
     "Add explicit exit criteria and the QA lead's sign-off to the cycle closing report.",
     ['Documenter definition and docs-page checklist updated and reviewed.'], 'None'),
    ('17', 'Decide CAND-22 - Jira or BUG', 'MEDIUM',
     "CAND-22 (admin inbox readable without login, High) has the QA lead's severity; the Reporter's scope says "
     'candidates wait until promoted to a BUG file. Decide: promote it to BUG-08 and draft the ticket, or keep it as a '
     'candidate.',
     ["The QA lead's decision recorded in `bugs/jira/TRIAGE.md`."], 'None'),
    ('18', 'Corrections waiting in source files', 'LOW',
     '`api/README.md` says H-1 to H-6 (H-7 exists); L-25 says TC-055 was added (the suite ends at TC-053); '
     '`test-suite/README.md` lists TC-035 under BUG-01 (the CSV says BUG-02).',
     ['Each correction made by its owner and reviewed.'], 'None'),
    ('19', 'Regression and race in CI', 'LOW',
     'Run the API Regression and the race in CI, each with its own baseline.',
     ['Baselines reviewed by the QA lead.',
      'The workflow fails only on a verdict change or a setup or cleanup problem.'], '07'),
    ('20', 'Reporter v4', 'LOW',
     'Notes from the BUG-02 to BUG-07 drafts: complementary statements are not "superseded"; quote each test case\'s '
     "expected result next to the bug's; Glob couldn't list `bugs/jira/`.",
     ['Definition updated and reviewed with `agent-definition`.'], 'None'),
    ('21', 'Designer v6 with relative dates', 'LOW',
     'The fixed 2027 dates in the UI suite will expire; v6 writes dates relative to the run date.',
     ['Prompt v6 run twice and compared with `run-prompt-version`.'], 'None'),
    ('22', 'Agents follow the board', 'HIGH',
     'Write the board rules (lanes, nobody approves their own work, hand-off and review sections on the card, the '
     'board beats any summary) into each agent definition and the Peer Reviewer checklists.',
     ['Every agent definition names its lane moves.', 'Reviewed with `agent-definition`.'], 'None'),
]
for n, t, p, d, ac, dep in TODO:
    card('TODO', n, t, p, d, ac, deps=dep)
