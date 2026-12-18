# AI QA Team

[![API Smoke (baseline check)](https://github.com/jjservaldez/ai-qa-team/actions/workflows/api-smoke.yml/badge.svg)](https://github.com/jjservaldez/ai-qa-team/actions/workflows/api-smoke.yml)

A team of AI agents that design, review and run manual test cases and API tests, led by a human QA lead. The case study tests a real booking flow end to end, through the UI and through its API. Every prompt, run, review and verdict is in this repo, unedited.

**App under test:** Shady Meadows B&B booking flow ([restful-booker-platform](https://github.com/mwinteringham/restful-booker-platform)) · **QA lead:** Jose Serna, QA Engineer

## The team

| Role | Status | What it does | Where |
|---|---|---|---|
| **Designer** | Live | Writes manual test cases from a user story, its acceptance criteria and a UI map | [prompts/](prompts/) (v1–v5, v6 draft) |
| **Peer Reviewer** | Live | Independent second set of eyes. Read-only, clean context. Reviews suites, UI and API runs, and agent definitions, each against its own [checklist](reviewer/checklists/README.md) | [.claude/agents/peer-reviewer.md](.claude/agents/peer-reviewer.md) · [reviewer/](reviewer/README.md) |
| **QA Lead** (human) | — | Approves prompts, triages every review comment, owns severity and verdict rules, talks to the PO | [lessons-learned.md](lessons-learned.md) |
| **Executor** | Live | Runs the cases in a real browser through Playwright MCP and records evidence. Defined as a subagent with the rules learned from the manual run and its reviews | [.claude/agents/executor.md](.claude/agents/executor.md) · [.mcp.json](.mcp.json) |
| **API Tester** | Live | Designs API cases from the ACs and from reading the app's code (with stated hypotheses), checks everything before a run, reports after it, and calls each service directly to show which layer a defect lives in. Newman runs by hand or in CI; the agent never handles the password | [.claude/agents/api-tester.md](.claude/agents/api-tester.md) · [api/](api/README.md) |
| **Data Validator** | Built, not wired in | Checks booking data with SQL; its `--check` mode is verified by mutation | [shady-meadows-sql](https://github.com/jjservaldez/shady-meadows-sql) |
| **Reporter** | Live | Turns bug reports into Jira ticket drafts in English, with evidence links and a duplicate search. It only drafts: the Reviewer checks each draft and I approve it before the ticket is created (BUG-01 to BUG-07 are SM-4 to SM-10) | [.claude/agents/reporter.md](.claude/agents/reporter.md) · [bugs/jira/](bugs/jira/TRIAGE.md) |
| **Documenter** | New | Keeps the [documentation site](https://jjservaldez.github.io/ai-qa-team/) in step with the repo: team page, agent contracts, cycle closing reports, next steps, and the generated traceability matrix. Writes only `docs/`; every number links to its source | [.claude/agents/documenter.md](.claude/agents/documenter.md) · [docs/](docs/index.md) |

```
Designer → Peer Reviewer → QA Lead → Executor (UI) / API Tester → Peer Reviewer (on results) → QA Lead → bug reports + PO decision log
  → Reporter (Jira drafts) → Peer Reviewer → QA Lead creates the ticket → Documenter (site) → Peer Reviewer → QA Lead
```

## Results

### Designing: 5 prompt versions, measured by the reviewer

| | v1 | v2 | v3 | v4 | v5 |
|---|---|---|---|---|---|
| Reviewer blockers per run | 5–7 | 4–6 | 1–2 | 1–3 | **0** |
| Review comments per case | 0.78–0.83 | 0.76–0.82 | 0.50–0.58 | 0.37–0.46 | 0.44–0.47 |

Two runs per version, each in a fresh chat. v1 is one run reviewed twice. Before the reviewer was trusted, it was measured against my own review of v1: it found 11 of my 11 findings in both passes, and I accepted all 7 of the comments I triaged. Details: [reviewer/results/comparison-across-versions.md](reviewer/results/comparison-across-versions.md)

### Executing on a local copy of the app (2026-11-25 and 2026-11-26)

| Suite | Cases | Time (agent) | Pass | Question | Fail |
|---|---|---|---|---|---|
| Smoke | 8 | 3 min 44 s | 5 | 1 | 2 |
| Smoke, Executor agent (2026-11-26) | 8 | 5 min 25 s | 5 | 1 | 2 |
| Smoke, Executor agent, 11 cases (2026-11-26) | 11 | 5 min 26 s | 7 | 0 | 4 |
| Regression | 16 | 4 min 29 s | 0 | 3 | 13 |
| Full | 28 | 8 min 55 s | 19 | 5 | 4 |

Executor total session 7 min 20 s, including the health check, the data check and the report.

- **The Executor agent's first Smoke run (2026-11-26) matched all 8 of the 25-Nov verdicts.** After its triage, Smoke has 11 cases: TC-031, TC-035 and TC-038 were added for AC10–AC12.
- **Every known bug that the cases cover reproduced, except BUG-03.** BUG-03 did not reproduce on this build.
- **BUG-01 now has a cause backed by evidence:** the server answers 409, and the frontend throws a TypeError reading that response.
- **The run found 6 new candidates (CAND-10 to CAND-15).** The worst is CAND-15: a double click sends two POSTs. The booking is created, but the user sees an error page.
- **Stored data matches what the UI showed:** 32 bookings: 3 seeded, plus one for each "Booking Confirmed", except TC-034, which stored a booking while the user saw an error page (CAND-15). No rejected case stored anything, and there were no double bookings.
- **The Peer Reviewer also reviewed the results:** 3 of my 52 verdicts changed because I had applied my own rules inconsistently, plus a set of method fixes.

Runs: [Smoke](runs/execution-2026-11-25-smoke.md) · [Regression + Full](runs/execution-2026-11-25-regression-full.md) · [Executor Smoke (2026-11-26)](runs/execution-2026-11-26-smoke-executor.md) · Reviews: [reviewer/results/](reviewer/results/) · [Executor Smoke review](reviewer/results/execution-2026-11-26-smoke-executor-review-a.md)

### Testing the API (2026-11-29)

The same booking flow, tested at the layer the browser calls (`localhost:3003/api`), with Postman and Newman. Design, collection and scripts: [api/](api/README.md).

| Run | Cases | Time | Pass | Fail | Question | Info |
|---|---|---|---|---|---|---|
| Smoke (v3.2) | 5 | 1 s | 3 | 1 | 1 | — |
| Regression + layer isolation (v3.2) | 48 | 35 s | 24 | 12 | 7 | 5 |
| Race: two identical bookings at once | 20 rounds | < 1 s | 20 | 0 | 0 | — |

- **Hypotheses before running.** Reading the app's code gave 7 hypotheses. The runs confirmed 6 and **refuted 1**: the 500 for a missing room starts in the room service, not in the frontend's API layer.
- **12 Fails, 4 root causes:**
  - error messages that don't name the field (BUG-05, which starts in the booking service);
  - a missing room returns 500 (CAND-14);
  - a booking without dates returns 500 after 31 s, when the service fails in 7 ms (CAND-19);
  - the API accepts a booking without email or phone (CAND-20).
- **BUG-01 explained at the API.** The server does block double bookings: 20 of 20 race rounds stored one booking. The crash comes from the contract between layers: a 409 with an empty body becomes a JSON shape the booking form can't read.
- **New findings the UI suite couldn't see:**
  - availability offers rooms that are already partly booked (CAND-18);
  - the API accepts a booking for a room that doesn't exist (CAND-21);
  - the admin inbox list is readable without login (CAND-22, High);
  - bookings don't keep email or phone (PO-9).
- **Four review rounds by the Peer Reviewer.** Each one changed how the suite verifies, not only what it found: snapshots of every booking id for "nothing stored", cleanup by query, and no shared dates between cases.

Runs and triage: [runs/api/](runs/api/) · [triage](runs/api/2026-11-29-triage.md) · Reviews: [design](reviewer/results/api-test-cases-review-a.md), [first run](reviewer/results/api-run-2026-11-29-review-a.md), [final run](reviewer/results/api-run-final-2026-11-29-review-a.md)

### The API Smoke in CI (2026-11-30)

Every pull request that touches `api/` runs the Smoke suite in GitHub Actions ([workflow](.github/workflows/api-smoke.yml)). The job builds the app at the pinned commit, starts it, runs the health check and Newman, and **compares every verdict with a baseline** ([api/baseline/smoke.json](api/baseline/smoke.json)). It takes about 4 minutes.

- **What makes it fail:** a verdict that changes in either direction, a missing or new case, or a setup or cleanup problem. Known bugs keep the suite gate RED (BUG-01 and BUG-05), and that is expected: a gate that is always red tells nobody anything, while a changed verdict always means something.
- **When a bug gets fixed,** its case turns Pass, the job fails on purpose, and the baseline changes only through the triage that confirms the fix.
- **Secrets:** the admin password comes from a repository secret. The job checks the run files for it before uploading them, and never uploads the Newman JSON (it holds the login body).
- **First runs:** 3 Pass, 1 Fail, 1 Question, the same as the local runs, and the baseline check passed. The verdict table and the baseline check are in each job's summary and artifact.
- **How it got here:** the API Tester agent couldn't run Newman, because Claude Code's permission system blocks a command that carries the password. So the QA lead runs it locally, CI runs it on every PR, and the agent checks before and reports after. Two more review rounds (design v3.4 and v3.5) made the logs show every id a check relies on, and limited the inbox cleanup to the run's own messages.

### Key findings

1. **A second agent finds what the first one misses, but the human decides.** The reviewer's severity labels weren't stable between passes, so every comment goes through my triage (L-30).
2. **Every prompt fix created a new failure mode.** For example, verdict rules written per case contradicted each other, so they moved to one suite-level rule (L-17, L-29).
3. **More prompt rules stopped paying off after v4.** The next gain came from the environment: a local copy with stable data and network and console access (L-24).
4. **A "Question" still gets a ticket.** If no AC covers a behavior, the verdict is Question. It is still reported, with "Needs PO decision", and the PO's answer becomes the evidence (L-33).
5. **Reading the code gives hypotheses, not findings.** The API suite stated 7 hypotheses before running; one was refuted. A code reading tells you where to look, and only the run can confirm it.
6. **The highest-severity bug came from a person.** No prompt version found [BUG-06](bugs/BUG-06.md), where the displayed price drops but the original stay is booked.

## Bugs

| ID | Severity | Summary | Status (2026-11-25) |
|---|---|---|---|
| [BUG-01](bugs/BUG-01.md) | High | A rejected booking (409) crashes the page | Reproduced on local by 6 cases; network and console evidence |
| [BUG-02](bugs/BUG-02.md) | High | Invalid date range gives negative or zero-night prices | Reproduced on local (client-side; the server rejects these ranges) |
| [BUG-06](bugs/BUG-06.md) | High | Clicking a calendar date lowers the price, but the original range is booked | Reproduced on local (shows £190, books £490) |
| [BUG-03](bugs/BUG-03.md) | Medium | "View Details" loses the dates | **Not reproduced on local build**; verify on demo |
| [BUG-04](bugs/BUG-04.md) | Medium | Names made only of digits are accepted | Reproduced · **Needs PO decision** (no AC requires letters) |
| [BUG-05](bugs/BUG-05.md) | Low | Error messages don't name the field | Reproduced against AC8 (clarified, PO confirmation pending) |
| [BUG-07](bugs/BUG-07.md) | Low | "Amenities" link goes nowhere | Reproduced · **Needs PO decision** (outside this story) |

New candidates from the local runs:
- **UI:**
  - past dates are booked (CAND-08);
  - the calendar shades the check-out day (CAND-10);
  - spaces count toward name length (CAND-11);
  - a room URL without dates spins forever (CAND-12);
  - invalid dates show £NaN (CAND-13);
  - a missing room returns 500 (CAND-14);
  - double submit (CAND-15);
  - "1 nights" (CAND-16);
  - Check Out is left before a new Check In (CAND-17).
- **API:**
  - partial overlaps are offered as available (CAND-18);
  - no dates gives a slow 500 (CAND-19);
  - email and phone aren't required by the API (CAND-20);
  - a booking for a room that doesn't exist is accepted (CAND-21);
  - the inbox list is readable without login (CAND-22).

PO questions PO-1 to PO-9. Each report in [bugs/](bugs/README.md) keeps its October evidence and adds a local re-test section. See also [CANDIDATES.md](bugs/CANDIDATES.md) and the [PO decision log](bugs/PO-DECISIONS.md).

## Environment and how to run it

The public demo (automationintesting.online) is shared, resets its data and has been down since 2026-11-23. **The evidence lives in this repo, not in the demo.** The 2026-11-25 run used a local copy pinned to a known version:

| | |
|---|---|
| App | restful-booker-platform, commit `efe2deb` (2026-10-23) |
| Tools | JDK 27, **Maven 3.9.14** (3.10 rejects the project's version format), Node 24 |
| Run | `bash build_locally.sh` once, then `bash run_locally.sh` → http://localhost:3003 |
| Health check before every run | `GET /api/room/1`, `/2`, `/3` return 200 (L-24) |
| API Smoke in CI | GitHub Actions, Java 26 and Maven 3.9.14, same commit: [.github/workflows/api-smoke.yml](.github/workflows/api-smoke.yml) |

To re-run the suite, reset the data first by restarting `run_locally.sh` without `-e`. The cases use fixed dates and would collide with earlier bookings.

## Method

1. **Exploratory testing** with screen recordings. Acceptance criteria were written from observed behavior, because there are no official requirements: [exploration.md](exploration.md)
2. **Prompt versions** that each change one documented thing. Prompt files contain only what is sent to the model; notes are in the [changelog](prompts/CHANGELOG.md).
3. **Clean runs:** every generation runs in a new chat with no project context, so the model never sees the known bugs.
4. **Peer review** by the reviewer agent. It reads only the files it is given and never edits them. I triage every comment.
5. **Execution** against a pinned local build. Each case records method, timing and evidence, and there is a data check through the API afterwards.
6. **Verdict rules defined once for the whole suite** (Pass / Fail / Blocked / Question). Behavior with no AC goes to the PO decision log, not to a silent Pass.

## What I'd do differently

- **Start on an environment I control.** Two recurring review findings, colliding reruns and stored XSS I couldn't see, were environment limits, not prompt problems. I spent two prompt versions learning that.
- **Write the verdict rules down completely before executing.** All three verdicts the reviewer changed came from applying my own rules inconsistently, and two rules ("wording only" and "outside oracle") were only written down partway through the run.

## Lessons learned

40 lessons, each with what happened, the lesson and what changed: [lessons-learned.md](lessons-learned.md). A few:

- **L-07:** reaching the scenario isn't the same as detecting the bug. The expected result decides.
- **L-09:** polished AI output lowers the reviewer's guard.
- **L-24:** check that the environment is healthy before a run. A working home page doesn't mean the flow works.
- **L-33:** a Question verdict still gets a ticket.

## Repository structure

```
.claude/agents/   peer-reviewer, executor and api-tester subagents
.github/workflows/ api-smoke: the API Smoke with a baseline check on every PR
.mcp.json         Playwright MCP (pinned version) for the executor
.claude/skills/   env-health-check (pre-run check, with script) · run-prompt-version (the v1–v5 process)
prompts/          Designer prompts v1–v6 and CHANGELOG
api/              API tests: endpoint map, test design, collection generator, Postman collection, Newman scripts, CI baseline
runs/             raw generator output per version, UI execution results, and API runs (runs/api/)
reviewer/         reviewer inputs, checklists per kind of work, unedited reviews, cross-version comparison
evaluation/       rubric reviews and the v1–v3 analysis
bugs/             bug reports with screenshot evidence
test-suite/       final 52-case suite (Smoke / Regression / Full) with traceability
exploration.md    acceptance criteria, observed rules, bug log
lessons-learned.md
```

## Limitations

- Two runs per prompt version. More runs would give a firmer consistency figure.
- The Executor is still an agent session I run by hand. Its timings are agent speed, not a manual estimate, and some fields were set by script instead of typed. Each case records its method.
- The reference bugs were found by the same person who reviewed the output.
- The local build and the public demo can differ (BUG-03, CAND-10). Each finding records which environment it was seen in.
- The API tests ran only on the local copy (development build) and in CI with the same build. CI runs only the Smoke; Regression and the race still run by hand. The cause of CAND-19's 31 s (likely retries in the frontend's API layer) is inferred, not yet shown from logs.
- Smoke is a short gate. Its partial coverage is deliberate: AC5–AC7 and AC11 have more cases in Regression and Full, concurrency is in Regression (TC-033) and Full (TC-034), refresh and Back are in Full (TC-042, TC-044, TC-045), and no case yet covers 5xx responses.

## Next steps

The team's open work, with owners and status, is on the board in [`tasks/board/`](tasks/board/) ([how it works](tasks/README.md)).


1. **More of the API suite in CI.** Regression and the race, on a schedule, with their own baseline.
2. **More skills.** The bug report template and the repo review checklist come next. Two already exist: [env-health-check](.claude/skills/env-health-check/SKILL.md) and [run-prompt-version](.claude/skills/run-prompt-version/SKILL.md).
3. **Everything else that is open** (PO questions, Candidates, re-checks on the demo) is tracked with its owner in [docs/next-steps.md](docs/next-steps.md).
