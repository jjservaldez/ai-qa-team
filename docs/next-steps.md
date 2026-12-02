---
title: Next steps
---

# Next steps: open work after cycle 1

Last updated: 2026-12-02 (commit 0eaecd6 plus the changes in this pull request) · Back to [the team](index.md) · Terms: [glossary](index.md#terms-used-on-this-site) · See also the [cycle 1 closing report](reports/2026-12-02-cycle-1-closing.md)

Each item names its source. "Owner" is who the source says decides or does the work; where the source names nobody, the table says "not named in source".

## Waiting for the PO

All nine PO questions are *pending* ([PO decision log](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/PO-DECISIONS.md)). Each answer changes test verdicts or oracles; the last column is copied from the log's "Effect on tests" column.

| # | Linked to | What it decides | Owner | Effect on tests (from the log) |
|---|---|---|---|---|
| PO-1 | BUG-04 (SM-7) | Can names contain only digits? | PO | If not allowed: add to AC4/AC5 → TC-017 becomes Fail |
| PO-2 | CAND-08 | Can a booking be made for past dates? | PO | If not: new AC → TC-037 becomes Fail |
| PO-3 | CAND-11 | Are spaces trimmed before the name length check? | PO | If trimmed: TC-018 becomes Fail |
| PO-4 | CAND-10 | Calendar shades only the nights, or also check-out? | PO | Nights only: TC-001, 002, 011, 013, 038 become Fail. Otherwise: update their oracles |
| PO-5 | BUG-07 (SM-10) | Is the top navigation in scope for this story? | PO | Track under a separate story |
| PO-6 | BUG-05 (SM-8) | Confirm AC8 as clarified by QA | PO | If confirmed: update the TC-021 and TC-030 oracles in the next suite version |
| PO-7 | BUG-01 (SM-4) | 409 for invalid date ranges: intended, or 400? | PO and developers ("For developers and the PO") | API contract; affects the frontend fix for BUG-01 |
| PO-8 | API-014 | Back-to-back stays: should both directions be allowed? | PO | If both allowed: API-014 becomes Fail and a bug is opened. If not: API-013 becomes Fail |
| PO-9 | API-056 | Should the booking record keep email and phone? | PO | If yes: a bug is opened against the booking service, and the booking cases check stored contact details again |

## Waiting for the QA lead

| Item | What it waits for | Owner | Source |
|---|---|---|---|
| What happens next to the candidates, starting with CAND-22 | The Reporter's scope rule reads: "Candidates (`CAND-xx`) stay in `bugs/CANDIDATES.md` until the lead sets their severity or promotes them to a BUG file." The QA lead set every candidate's severity on 2026-12-02 (CAND-22: High). The same definition says "Only BUG items go to Jira" and "Never draft a CAND item". The sources don't say whether CAND-22, or any other candidate, now gets a Jira ticket, a BUG file, or neither. The cycle 1 conclusion calls CAND-22 "the most urgent". | QA lead | [reporter.md](https://github.com/jjservaldez/ai-qa-team/blob/main/.claude/agents/reporter.md) · [CANDIDATES.md](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/CANDIDATES.md) · [docs triage](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/docs/2026-12-02-triage.md) |
| Promote candidates CAND-08 to CAND-22 | "A candidate becomes a bug once it is reproduced and the expected behavior is backed by an AC or a PO decision." CAND-08, CAND-10 and CAND-11 have the status "Needs PO decision" (PO-2, PO-4 and PO-3). | QA lead (promotes, per the scope rule) | [CANDIDATES.md](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/CANDIDATES.md) · [reporter.md](https://github.com/jjservaldez/ai-qa-team/blob/main/.claude/agents/reporter.md) |
| Screenshots on the Jira tickets | Attaching failed from the workspace; "the lead attaches them by hand if wanted". | QA lead | [Jira triage log](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/jira/TRIAGE.md) |

## Waiting for an agent or another role

| Item | What it waits for | Owner | Source |
|---|---|---|---|
| AC8 markers and BUG-05 tickets in the API design | Triage decision B makes API-015, 016, 017, 019a and 019b AC8 Fails, and the regression run tags BUG-05 on more cases than the design. `api/test-cases.md` doesn't carry those markers yet (for example API-016's row says only "Same as API-015."). Changed through review. | API Tester (through review) | [docs triage](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/docs/2026-12-02-triage.md), decision 4 · [API triage](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/api/2026-11-29-triage.md), decision B · [api/test-cases.md](https://github.com/jjservaldez/ai-qa-team/blob/main/api/test-cases.md) |
| Reporter's next version | Three notes from the 2026-12-02 triage: statements that complement each other are not "superseded" (BUG-02); quote each test case's expected result next to the bug's (BUG-07); the Glob tool couldn't list `bugs/jira/`. A changed definition is reviewed with [agent-definition.md](https://github.com/jjservaldez/ai-qa-team/blob/main/reviewer/checklists/agent-definition.md). | not named in source | [Jira triage log](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/jira/TRIAGE.md) |

## Planned work (README "Next steps")

From the [README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md), items 1 and 2. Item 3 points to this page.

| Item | What it waits for | Owner |
|---|---|---|
| More of the API suite in CI: Regression and the race, on a schedule, with their own baseline | Listed as next step 1; today CI runs only the Smoke ([api/README](https://github.com/jjservaldez/ai-qa-team/blob/main/api/README.md)). | not named in source |
| More skills: the bug report template and the repo review checklist | Listed as next step 2. Two skills exist: [env-health-check](https://github.com/jjservaldez/ai-qa-team/blob/main/.claude/skills/env-health-check/SKILL.md) and [run-prompt-version](https://github.com/jjservaldez/ai-qa-team/blob/main/.claude/skills/run-prompt-version/SKILL.md). | not named in source |

## Open checks from the runs

| Item | What it waits for | Owner | Source |
|---|---|---|---|
| Verify BUG-03 (SM-6) on the public demo | The 2026-11-26 triage asked for a BUG-03 re-check. The re-check on the local copy gave TC-038 Pass, "BUG-03 not reproduced on this local copy", and its triage says that Pass "applies to the local copy only and is not evidence against BUG-03". The bug's status is still "Not reproduced on local. Verify on the demo". The demo has been down since 2026-11-23. | not named in source | [11-case run](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/execution-2026-11-26-smoke-11-executor.md), triage item 4 · [re-check](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/recheck-2026-11-26-tc053-tc038-executor.md), triage item 4 · [bugs/README.md](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/README.md) |
| CAND-22: open a single inbox message without a token | Not tested yet. CANDIDATES.md: "Opening a single message (with email and phone) does need the token at the BFF (not tested without it yet)." This is a reading of the code, not a run result. | not named in source | [CANDIDATES.md](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/CANDIDATES.md), CAND-22 |
| Verify CAND-10, CAND-12, CAND-14 on the public demo | The demo, down since 2026-11-23 | not named in source | [CANDIDATES.md](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/CANDIDATES.md) |
| TC-008 and TC-016: is the stored name garbled? | A view of the stored value. The runs had no admin access; the Executor never uses admin credentials. | not named in source | [2026-11-25 Smoke](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/execution-2026-11-25-smoke.md) · [2026-11-25 Full](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/execution-2026-11-25-regression-full.md) · [11-case run](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/execution-2026-11-26-smoke-11-executor.md) · [executor.md](https://github.com/jjservaldez/ai-qa-team/blob/main/.claude/agents/executor.md) |
| TC-046: stored XSS | "stored XSS was not verified because that needs the admin view" | not named in source | [2026-11-25 Full](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/execution-2026-11-25-regression-full.md) |
| TC-035: "must not reach Booking Confirmed" | NOT VERIFIED, because the steps don't submit. After the split, TC-053's note says "TC-048 covers submitting reversed dates"; no source says whether that closes this point. | not named in source | [11-case run](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/execution-2026-11-26-smoke-11-executor.md), Deviation 4 · [execution-copy.csv](https://github.com/jjservaldez/ai-qa-team/blob/main/test-suite/execution-copy.csv) |

## Open items from the limitations

From the [README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md) "Limitations", unless another source is linked.

| Item | What it waits for | Owner |
|---|---|---|
| Show the cause of CAND-19's 31 s from logs | The service's access log ([CANDIDATES.md](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/CANDIDATES.md)); today the cause (likely retries in the frontend's API layer, the BFF) is inferred | not named in source |
| A case for 5xx responses in the UI suite | No case covers them yet; also BACKLOG #5 (see [Coverage backlog](#coverage-backlog)) | not named in source |
| Firmer consistency figures for the Designer | More than two runs per prompt version | not named in source |
| Designer prompt v6 | Drafted, not run yet ([CHANGELOG](https://github.com/jjservaldez/ai-qa-team/blob/main/prompts/CHANGELOG.md)) | not named in source |
| Data Validator | Built, not wired in; its checklist `sql.md` is planned ([checklist index](https://github.com/jjservaldez/ai-qa-team/blob/main/reviewer/checklists/README.md)) | not named in source |

## Coverage backlog

Copied from [test-suite/BACKLOG.md](https://github.com/jjservaldez/ai-qa-team/blob/main/test-suite/BACKLOG.md): "Coverage gaps found in runs and reviews that are not yet in the suites (UI: `execution-copy.csv`; API: `api/test-cases.md`). Each one needs a case designed, reviewed and triaged before it is added." A ticket written "BACKLOG #n" in a run or design file points to row n of this list.

**Owner:** the QA lead adds the items to the backlog ("the lead adds them to `test-suite/BACKLOG.md`", [api-tester.md](https://github.com/jjservaldez/ai-qa-team/blob/main/.claude/agents/api-tester.md)). Who designs each case is not named in the source.

| # | Gap | Related AC / ticket | Found in | Date |
|---|---|---|---|---|
| 1 | "View Details" in Similar Rooms carries reversed dates on to the other rooms | AC11, AC12 · BUG-02 | Re-check review (seen in TC-053) | 2026-11-26 |
| 2 | The availability API (`GET /api/room?checkin…&checkout…`) accepts a reversed date range and lists all rooms. The file adds: "Covered by API-008 since 2026-11-29 (confirmed)." | AC11 · BUG-02 | Re-check review (seen in TC-053) | 2026-11-26 |
| 3 | Moving Check In past an existing Check Out | AC11 · CAND-17 | Re-check review (seen in TC-053) | 2026-11-26 |
| 4 | Back and refresh on a room page with reversed dates | AC11 · BUG-02 | Re-check review | 2026-11-26 |
| 5 | No case covers how the app handles 5xx responses | — · CAND-09 | 11-case Smoke review | 2026-11-26 |
| 6 | API: more invalid email formats (`a@b`, `name@domain..com`) | AC6 | API cases review | 2026-11-29 |
| 7 | API: phone containing letters (the AC only states a length) | AC7 | API cases review | 2026-11-29 |
| 8 | API: stored script injection in guest names shown in the admin UI | Security | API cases review | 2026-11-29 |
| 9 | API: behavior when a backend service is down (the BFF returns `500 []`); needs a controlled environment | — · CAND-09 | API cases review | 2026-11-29 |

The reviews named in "Found in" are linked from each row of [BACKLOG.md](https://github.com/jjservaldez/ai-qa-team/blob/main/test-suite/BACKLOG.md).
## Corrections waiting in source files

Found by the Peer Reviewer in the second review of this site and sent here by the QA lead's triage ([docs triage](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/docs/2026-12-02-triage.md), "Round 2", point 4). They are not fixed in this pull request.

| Item | What is wrong | Owner | Source |
|---|---|---|---|
| api/README lists hypotheses "H-1 to H-6" | [api/README](https://github.com/jjservaldez/ai-qa-team/blob/main/api/README.md) describes endpoint-map.md as having "hypotheses H-1 to H-6"; [endpoint-map.md](https://github.com/jjservaldez/ai-qa-team/blob/main/api/endpoint-map.md) and [api/test-cases.md](https://github.com/jjservaldez/ai-qa-team/blob/main/api/test-cases.md) have H-1 to H-7 (H-7 is CAND-22). | not named in source (no agent definition lists api/README.md as a file it may write) | [round-2 review A](https://github.com/jjservaldez/ai-qa-team/blob/main/reviewer/results/docs-site-2026-12-02-round2-review-a.md), "Source issues seen" |
| L-25 says "TC-055 was added" | [lessons-learned.md](https://github.com/jjservaldez/ai-qa-team/blob/main/lessons-learned.md), L-25: "TC-055 was added to cover it" (CAND-09). [execution-copy.csv](https://github.com/jjservaldez/ai-qa-team/blob/main/test-suite/execution-copy.csv) has no TC-055; it has 53 cases. | QA lead (the [README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md) team table gives lessons-learned.md as the QA lead's file) | [round-2 review A](https://github.com/jjservaldez/ai-qa-team/blob/main/reviewer/results/docs-site-2026-12-02-round2-review-a.md), "Source issues seen" |
| test-suite/README lists TC-035 under BUG-01 | The "Bug traceability" table of [test-suite/README](https://github.com/jjservaldez/ai-qa-team/blob/main/test-suite/README.md) lists TC-035 under BUG-01; the "Related bug" column of [execution-copy.csv](https://github.com/jjservaldez/ai-qa-team/blob/main/test-suite/execution-copy.csv) gives TC-035 only BUG-02. | not named in source (no agent definition lists test-suite/README.md as a file it may write) | [round-2 review A](https://github.com/jjservaldez/ai-qa-team/blob/main/reviewer/results/docs-site-2026-12-02-round2-review-a.md), "Source issues seen" |
