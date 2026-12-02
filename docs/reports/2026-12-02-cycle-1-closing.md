---
title: Cycle 1 closing report
---

# Cycle 1 closing report

Last updated: 2026-12-02 (commit 0eaecd6 plus the changes in this pull request) · Back to [the team](../index.md) · Terms: [glossary](../index.md#terms-used-on-this-site) · See also [Next steps](../next-steps.md) and the [Traceability matrix](../traceability.md)

Every number below is copied from the linked file. Where two sources show different values, both are given.

## Scope

Cycle 1 covers:

1. **Test design:** Designer prompt versions v1 to v5, each run twice (v1 once, reviewed twice) and reviewed by the Peer Reviewer ([comparison](https://github.com/jjservaldez/ai-qa-team/blob/main/reviewer/results/comparison-across-versions.md)). v6 is a draft, not run ([CHANGELOG](https://github.com/jjservaldez/ai-qa-team/blob/main/prompts/CHANGELOG.md)).
2. **UI execution:** Smoke, Regression and Full on 2026-11-25; Executor-agent Smoke runs and a re-check on 2026-11-26.
3. **API testing:** Smoke, Regression with layer isolation, and a race test on 2026-11-29.
4. **API Smoke in CI:** GitHub Actions with a baseline check, from 2026-11-30.
5. **Jira:** tickets SM-4 (2026-12-01) and SM-5 to SM-10 (2026-12-02) for BUG-01 to BUG-07.

The story under test is the Shady Meadows B&B booking flow, with 12 ACs ([story and ACs](https://github.com/jjservaldez/ai-qa-team/blob/main/reviewer/inputs/story-and-acs.md)). The ACs were written from observed behavior, because the app has no official requirements ([README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md), Method).

**Suite size: 52 or 53 cases.** The two numbers describe two files:
- The reviewed suite, [final-test-suite.csv](https://github.com/jjservaldez/ai-qa-team/blob/main/test-suite/final-test-suite.csv), is the one the [README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md) calls the "final 52-case suite". The 2026-11-25 runs had 8 Smoke, 16 Regression and 28 Full cases (table below), and the README's "3 of my 52 verdicts" appears under those results.
- The execution copy, [execution-copy.csv](https://github.com/jjservaldez/ai-qa-team/blob/main/test-suite/execution-copy.csv), which the Executor and the [traceability matrix](../traceability.md) use, has 53 cases (the matrix's count). TC-053 was added on 2026-11-26 ("Added by QA lead (2026-11-26 triage, split from TC-035)", its Source column; [triage](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/execution-2026-11-26-smoke-11-executor.md), item 1). After the same day's triage, TC-031, TC-035 and TC-038 moved into Smoke ([README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md)).
- The [suite README](https://github.com/jjservaldez/ai-qa-team/blob/main/test-suite/README.md) describes both files. Its heading, "Full suite (52 cases)", links final-test-suite.csv, which keeps 52 cases and its original levels. Its level table (Smoke 11, Regression 14, Full 28, with TC-053 in Regression) describes the 53-case execution copy: TC-031, TC-035 and TC-038 moved to Smoke "in the execution copy only; `final-test-suite.csv` keeps the original levels", and "The execution copy now has 53 cases" (same file, "Execution copy").

## Environment

Source: [README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md), "Environment and how to run it".

| | |
|---|---|
| App | restful-booker-platform, commit `efe2deb` (2026-10-23), local copy at http://localhost:3003 |
| Tools | JDK 27, Maven 3.9.14, Node 24 |
| Health check before every run | `GET /api/room/1`, `/2`, `/3` return 200 |
| API Smoke in CI | GitHub Actions, Java 26 and Maven 3.9.14, same commit ([workflow](https://github.com/jjservaldez/ai-qa-team/blob/main/.github/workflows/api-smoke.yml)) |
| Public demo | automationintesting.online, down since 2026-11-23 |

**Results apply only to this local copy.** Which files say so:
- "Development build" and "results apply only to this (local) copy": the 2026-11-26 [re-check](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/recheck-2026-11-26-tc053-tc038-executor.md) and every API run table ([v32-smoke.md](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/api/v32-smoke.md), [v32-regression.md](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/api/v32-regression.md), [2026-11-29-2146-smoke.md](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/api/2026-11-29-2146-smoke.md), [2026-11-29-2226-smoke.md](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/api/2026-11-29-2226-smoke.md)).
- "Results apply only to this local copy", without "development build": the [11-case Executor Smoke](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/execution-2026-11-26-smoke-11-executor.md). Its triage (item 3) then required the header to say the app is a development build.
- The 2026-11-25 runs and the first 2026-11-26 Executor run state neither.
- The README Limitations call the API tests' copy a "development build".

## Metrics per suite

### Design (Designer prompt v1–v5)

From the [README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md) "Results"; per-run detail in the [comparison across versions](https://github.com/jjservaldez/ai-qa-team/blob/main/reviewer/results/comparison-across-versions.md).

| | v1 | v2 | v3 | v4 | v5 |
|---|---|---|---|---|---|
| Reviewer blockers per run | 5–7 | 4–6 | 1–2 | 1–3 | 0 |
| Review comments per case | 0.78–0.83 | 0.76–0.82 | 0.50–0.58 | 0.37–0.46 | 0.44–0.47 |

**Limits of these numbers** (comparison file, dated 2026-11-24, "Limits of this comparison"): "Only v1 has two reviewer passes"; v2 and v3 have one pass per run, "so the differences between runs of the same version are partly reviewer variation"; "Comment counts are a rough measure"; "Only v1 has a human triage (7 comments). The v2 and v3 comments have not been triaged, so their precision is unknown." A later lesson adds that one reviewer pass finds roughly half of what several passes find ([L-37](https://github.com/jjservaldez/ai-qa-team/blob/main/lessons-learned.md)).

### UI execution (2026-11-25 and 2026-11-26)

| Run | Cases | Time (agent) | Pass | Question | Fail | Source |
|---|---|---|---|---|---|---|
| Smoke, 2026-11-25 | 8 | 3 min 44 s | 5 | 1 | 2 | [README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md) · [run](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/execution-2026-11-25-smoke.md) |
| Regression, 2026-11-25 | 16 | 4 min 29 s | 0 | 3 | 13 | [README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md) · [run](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/execution-2026-11-25-regression-full.md) |
| Full, 2026-11-25 | 28 | 8 min 55 s | 19 | 5 | 4 | [README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md) · [run](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/execution-2026-11-25-regression-full.md) |
| Smoke, Executor agent, 2026-11-26 | 8 | 5 min 25 s | 5 | 1 | 2 | [README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md) · [run](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/execution-2026-11-26-smoke-executor.md) |
| Smoke, Executor agent, 11 cases, 2026-11-26 | 11 | 5 min 26 s | 7 | 0 | 4 | [README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md) · [run](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/execution-2026-11-26-smoke-11-executor.md) |
| Re-check TC-053, TC-038, 2026-11-26 | 2 | 2 min 20 s | 1 | 0 | 1 | [run](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/recheck-2026-11-26-tc053-tc038-executor.md) |

**Blocked cases.** The three 2026-11-26 run files each report 0 Blocked. The 2026-11-25 Regression and Full totals list no Blocked case. The 2026-11-25 Smoke file has no totals section; its counts above come from the README.

- **Regression counts before and after triage.** The [run file](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/execution-2026-11-25-regression-full.md) totals say 1 Question and 15 Fail; its "Totals after triage" (2026-11-25, QA lead) say 3 Question and 13 Fail, after TC-017 and TC-052 moved from Fail to Question. The table above uses the after-triage counts, as the README does.
- **Executor agent vs. the 2026-11-25 run.** The Executor agent's first Smoke run matched all 8 of the 2026-11-25 verdicts ([README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md)).
- **Data check after Full (2026-11-25).** The [run file](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/execution-2026-11-25-regression-full.md) says: "32 bookings in total: 3 seeded, plus 4 from Smoke, 5 from Regression and 20 from Full. Each matches one 'Booking Confirmed' seen, except TC-034: 1 stored, but the user saw an error page." It also found no booking for the rejected cases' dates and no double booking in TC-033. The [README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md) gives the same result: "32 bookings: 3 seeded, plus one for each 'Booking Confirmed', except TC-034, which stored a booking while the user saw an error page (CAND-15). No rejected case stored anything, and there were no double bookings."
- **The Peer Reviewer changed 3 of 52 verdicts** of the 2026-11-25 runs, because the QA lead had applied the verdict rules inconsistently ([README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md); reviews in [reviewer/results/](https://github.com/jjservaldez/ai-qa-team/tree/main/reviewer/results)).
- **BUG-03 re-check.** The 2026-11-26 triage said "BUG-03 gets a re-check" ([11-case run](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/execution-2026-11-26-smoke-11-executor.md), item 4). The [re-check](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/recheck-2026-11-26-tc053-tc038-executor.md) gave TC-038 Pass: "BUG-03 not reproduced on this local copy". Its triage (item 4): "TC-038's Pass applies to the local copy only and is not evidence against BUG-03."

### API (2026-11-29, collection v3.2)

| Run | Cases | Time | Pass | Fail | Question | Blocked | Info | Source |
|---|---|---|---|---|---|---|---|---|
| Smoke | 5 | 1 s | 3 | 1 | 1 | 0 | 0 | [v32-smoke.md](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/api/v32-smoke.md) |
| Regression + layer isolation | 48 | 34 s (run file) · 35 s (README) | 24 | 12 | 7 | 0 | 5 | [v32-regression.md](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/api/v32-regression.md) |
| Race: two identical bookings at once | 20 rounds | < 1 s (README) · see note (run file) | 20 rounds Pass | 0 | 0 | — | — | [v32-race.md](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/api/v32-race.md) · [README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md) |

**Gate.** Both suites are **RED**: green only if every case is Pass (QA lead decision 2026-11-29, in each run file).
- **Smoke:** RED is expected while BUG-01 and BUG-05 are open. The Smoke baseline expects API-011 as Question (BUG-01) and API-020 as Fail (BUG-05) ([api/README](https://github.com/jjservaldez/ai-qa-team/blob/main/api/README.md)).
- **Regression:** the [run file](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/api/v32-regression.md) ties its Fails to BUG-02, BUG-05, PO-7, CAND-14, CAND-19 and CAND-20, and its Questions to BUG-02, CAND-08, CAND-18, CAND-21, CAND-22, PO-2, PO-8 and BACKLOG #2. No source says when Regression would turn green.

- **Time.** The README gives 35 s for Regression; the v3.2 run file says 34 s. The 35 s matches the earlier "final" run ([final-regression.md](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/api/final-regression.md)). Both are shown; the run file is the primary source.
- **Race.** In 20 of 20 rounds the two requests overlapped in time and exactly one booking was stored; nothing was left behind ([v32-race.md](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/api/v32-race.md)). The run file gives no total time, only client timings per round, measured from the start of the race: round 1 runs at 42–52 ms, round 20 ends at 1694 ms. The README's "< 1 s" doesn't say what it measures.
- **Hypotheses.** Reading the app's code gave 7 hypotheses; the runs confirmed 6 and refuted 1 ([README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md)). The refuted one is H-1, which said the 500 for a missing room starts in the BFF; the runs showed it starts in the room service, and the BFF only passes it on ([endpoint-map.md](https://github.com/jjservaldez/ai-qa-team/blob/main/api/endpoint-map.md); [CANDIDATES.md](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/CANDIDATES.md), CAND-14).
- **12 Fails, 4 root causes,** as the [README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md) groups them: BUG-05, CAND-14, CAND-19, CAND-20. The 12 Fails are in [v32-regression.md](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/api/v32-regression.md).

### API Smoke runs with the API Tester agent (2026-11-29)

The API Tester agent checked before and reported after; the QA lead ran Newman. The run files give the start time in UTC, which falls on 2026-11-30 (2146: "2026-11-30T03:46:20.215Z"; 2226: "Run date D: 2026-11-29 (local date on the Mac) · Started: 2026-11-30T04:26:39.589Z (UTC)").

| Run | Design version | Cases | Duration | Pass | Fail | Question | Blocked | Info | Gate | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-29-2146 | not stated in the run file or the design | 5 | 2 s | 3 | 1 | 1 | 0 | 0 | RED | [run](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/api/2026-11-29-2146-smoke.md) |
| 2026-11-29-2226 | v3.4 | 5 | 1 s | 3 | 1 | 1 | 0 | 0 | RED | [run](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/api/2026-11-29-2226-smoke.md) · [API triage](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/api/2026-11-29-triage.md) ("Check of design v3.4") · [api/test-cases.md](https://github.com/jjservaldez/ai-qa-team/blob/main/api/test-cases.md), Status ("v3.4 ran on 2026-11-29 at 22:26") |

- **Same verdicts in both runs:** API-011 Question (BUG-01) and API-020 Fail (BUG-05). The triage records run 2226 as "the same verdicts as run 2146".
- **Run 2146's design version.** The design's change log names v3.4 as the "triage of the review of Smoke run 2026-11-29-2146", so v3.4 came after that run; no source says which version it ran.

### API Smoke in CI (from 2026-11-30)

From the [README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md) and [api/README](https://github.com/jjservaldez/ai-qa-team/blob/main/api/README.md). The CI job results themselves are in GitHub Actions, not in the repository.

- **First runs:** 3 Pass, 1 Fail, 1 Question, the same as the local runs, and the baseline check passed. About 4 minutes per job.
- **The job fails** when a verdict differs from [api/baseline/smoke.json](https://github.com/jjservaldez/ai-qa-team/blob/main/api/baseline/smoke.json) in either direction, a case is missing or new, or setup or cleanup has a problem (QA lead decision 2026-11-30, option A).

## Bugs and Jira keys

Severity and priority from each bug file's rows; titles and status from [bugs/README.md](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/README.md) (dated 2026-11-26); Jira keys from each bug file and the [Jira triage log](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/jira/TRIAGE.md).

| Bug | Severity | Priority | Title | Status (2026-11-26) | Jira |
|---|---|---|---|---|---|
| [BUG-01](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/BUG-01.md) | High | High | Booking panel crashes when the server rejects a booking | Reproduced on local, 6 paths. Cause confirmed by network + console evidence | [SM-4](https://joseserna-qa.atlassian.net/browse/SM-4) (2026-12-01) |
| [BUG-02](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/BUG-02.md) | High | High | Invalid date range shows negative or zero nights | Reproduced on local. The server rejects these ranges; the defect is client-side | [SM-5](https://joseserna-qa.atlassian.net/browse/SM-5) (2026-12-02, relates to SM-4) |
| [BUG-06](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/BUG-06.md) | High | High | A calendar click lowers the price, but the original range is booked | Reproduced on local (3/3 overall) | [SM-9](https://joseserna-qa.atlassian.net/browse/SM-9) (2026-12-02) |
| [BUG-03](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/BUG-03.md) | Medium | Medium | "View Details" in Similar Rooms loses the dates | **Not reproduced on local.** Verify on the demo | [SM-6](https://joseserna-qa.atlassian.net/browse/SM-6) (2026-12-02) |
| [BUG-04](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/BUG-04.md) | Medium | Low (needs product decision) | Names made only of digits are accepted | Reproduced · **Needs PO decision** (PO-1) | [SM-7](https://joseserna-qa.atlassian.net/browse/SM-7) (2026-12-02) |
| [BUG-05](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/BUG-05.md) | Low | Medium | Validation messages don't name the field | Reproduced · AC8 clarified, waiting for PO confirmation (PO-6) | [SM-8](https://joseserna-qa.atlassian.net/browse/SM-8) (2026-12-02) |
| [BUG-07](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/BUG-07.md) | Low | Low | "Amenities" link goes nowhere | Reproduced · **Needs PO decision** (PO-5) | [SM-10](https://joseserna-qa.atlassian.net/browse/SM-10) (2026-12-02) |

**How the ticket text was made** ([Jira triage log](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/jira/TRIAGE.md)):
- **BUG-01 (SM-4):** the log records Peer Reviewer reviews of drafts v1 and v2. Draft v3 was written with the Reporter's v3 definition; "the QA lead approved the text on 2026-12-01". The log records no review of v3.
- **BUG-02 to BUG-07 (SM-5 to SM-10):** drafted by the Reporter and reviewed by the Peer Reviewer. "The mechanical fixes from the reviews … were applied in `bugs/jira/BUG-0x.ticket.md`, which holds the exact text sent to Jira. The Reporter's drafts are kept unchanged."

The Jira labels for each ticket are in that log.

## Candidates

Candidates are possible bugs not yet promoted to a bug report. Copied from [CANDIDATES.md](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/CANDIDATES.md). The severity column is the QA lead's decision of 2026-12-02. Before that date the column held proposals only. The history of that column is in [lesson L-38](https://github.com/jjservaldez/ai-qa-team/blob/main/lessons-learned.md). CAND-22's High had already been set in the API triage of 2026-11-29 ([CANDIDATES.md](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/CANDIDATES.md), "Severity"; [API triage](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/api/2026-11-29-triage.md): "CAND-22 … severity **High**").

| ID | Severity (QA lead, 2026-12-02) | Summary | Status |
|---|---|---|---|
| CAND-08 | Medium | Past dates are accepted and booked | Needs PO decision (PO-2) |
| CAND-09 | Medium | Endless spinner when the room API fails (500) | Candidate |
| CAND-10 | Low | The calendar shades the check-out day as "Selected" | Needs PO decision (PO-4) · verify on demo |
| CAND-11 | Low | Leading and trailing spaces count toward name length | Needs PO decision (PO-3) |
| CAND-12 | Medium | Room URL without dates: the booking panel spins forever | Candidate · verify on demo |
| CAND-13 | Medium | Invalid date params: the Price Summary shows £NaN | Candidate · linked to BUG-02 |
| CAND-14 | Medium | Room that doesn't exist: API 500 and an error page | Candidate · verify on demo |
| CAND-15 | High | Submit button not disabled after the first click: double POST | Candidate |
| CAND-16 | Low | The booking summary says "1 nights" | Candidate |
| CAND-17 | Medium | Check Out is left before a new Check In, with no warning | Candidate · linked to BUG-02 |
| CAND-18 | High | Availability lists a room booked for part of the searched dates | Candidate · linked to BUG-01 |
| CAND-19 | Low | A booking without dates gets a 500, after 31 s | Candidate |
| CAND-20 | Medium | The API accepts a booking with no email and no phone | Candidate |
| CAND-21 | Low | The API accepts a booking for a room that doesn't exist | Candidate |
| CAND-22 | High | The admin inbox list can be read without logging in | Candidate (verdict Question: no AC; QA lead set High) |

The Reporter's scope rule: "Candidates (`CAND-xx`) stay in `bugs/CANDIDATES.md` until the lead sets their severity or promotes them to a BUG file" (QA lead decision, 2026-11-30, [reporter.md](https://github.com/jjservaldez/ai-qa-team/blob/main/.claude/agents/reporter.md)). See [Next steps](../next-steps.md) for what that leaves open.

## Open PO questions

All nine are *pending* in the [PO decision log](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/PO-DECISIONS.md):

| # | Ticket | Question (short) |
|---|---|---|
| PO-1 | BUG-04 | Can names contain only digits? Which characters are allowed? |
| PO-2 | CAND-08 | Can a booking be made for past dates? |
| PO-3 | CAND-11 | Are leading and trailing spaces trimmed before the length check? |
| PO-4 | CAND-10 | Should the calendar shade only the nights, or also the check-out day? |
| PO-5 | BUG-07 | Is the top navigation in scope for this story? |
| PO-6 | BUG-05 | Confirm AC8 as clarified by QA: each error message names its field. |
| PO-7 | BUG-01 | The server returns 409 for invalid date ranges: intended, or should it be 400? |
| PO-8 | API-014 | Back-to-back stays are treated differently at start and end: should both be allowed? |
| PO-9 | API-056 | Should the booking record keep the guest's email and phone? |

## Open risks

Each item is stated in the linked source. Severities are the QA lead's ([CANDIDATES.md](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/CANDIDATES.md)).

- **CAND-22 (High, Candidate):** the admin inbox list is readable without login and exposes guest names.
- **CAND-15 (High, Candidate):** a double click sends two POSTs and shows an error after a booking that worked.
- **CAND-18 (High, Candidate):** availability offers rooms booked for part of the dates, which then hit BUG-01's crash.
- **The public demo has been down since 2026-11-23.** BUG-03 (SM-6) did not reproduce on the local copy and still needs a check on the demo; CAND-10, CAND-12 and CAND-14 are marked "verify on demo" ([bugs/README.md](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/README.md), [CANDIDATES.md](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/CANDIDATES.md)).
- **CI runs only the Smoke suite.** API Regression and the race still run by hand ([README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md), Limitations).
- **Nine PO questions are open,** and several verdicts depend on them (for example TC-017 on PO-1, API-013/API-014 on PO-8) ([PO decision log](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/PO-DECISIONS.md)).
- **Jira tickets link their screenshots from GitHub; they are not attached,** because attaching failed from the workspace ([Jira triage log](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/jira/TRIAGE.md)).

## Limitations

From the [README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md), "Limitations":

- Two runs per prompt version; more runs would give a firmer consistency figure.
- The Executor is an agent session run by hand. Its timings are agent speed, not a manual estimate, and some fields were set by script; each case records its method.
- The reference bugs were found by the same person who reviewed the output.
- The local build and the public demo can differ (BUG-03, CAND-10).
- The API tests ran only on the local copy (development build) and in CI with the same build. CI runs only the Smoke; Regression and the race still run by hand. The cause of CAND-19's 31 s (likely retries in the frontend's API layer, the BFF) is inferred, not yet shown from logs.
- Smoke is a short gate with deliberate partial coverage: AC5–AC7 and AC11 have more cases in Regression and Full, concurrency is in Regression (TC-033) and Full (TC-034), refresh and Back are in Full (TC-042, TC-044, TC-045), and no case yet covers 5xx responses.
- Open coverage gaps that are not in the suites yet are in the coverage backlog ([test-suite/BACKLOG.md](https://github.com/jjservaldez/ai-qa-team/blob/main/test-suite/BACKLOG.md); listed on [Next steps](../next-steps.md#coverage-backlog)).

From other sources:

- **Design metrics:** only v1's reviewer comments were triaged by a person; v2 and v3 precision is unknown ([comparison](https://github.com/jjservaldez/ai-qa-team/blob/main/reviewer/results/comparison-across-versions.md), 2026-11-24).
- **Checks marked NOT VERIFIED or not done in the UI runs:**
  - TC-008: whether the stored name is garbled, "not verified: the UI shows only dates and the run had no admin access" ([2026-11-25 Smoke](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/execution-2026-11-25-smoke.md)); the stored spelling in Admin is NOT VERIFIED again on 2026-11-26 ([11-case run](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/execution-2026-11-26-smoke-11-executor.md)).
  - TC-016: "no garbled text" was NOT VERIFIED for the stored value ([2026-11-25 Full](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/execution-2026-11-25-regression-full.md)).
  - TC-046: "stored XSS was not verified because that needs the admin view" (same file).
  - TC-035: "a booking with valid data must not reach Booking Confirmed" is NOT VERIFIED, because the steps don't submit ([11-case run](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/execution-2026-11-26-smoke-11-executor.md), Deviation 4). The case was split on 2026-11-26; the new TC-053 notes that "TC-048 covers submitting reversed dates" ([execution-copy.csv](https://github.com/jjservaldez/ai-qa-team/blob/main/test-suite/execution-copy.csv)).
- **Traceability gaps:** the [traceability matrix](../traceability.md) lists AC2, AC3, AC9 and AC12 as ACs with no API case marker. For AC9 the matrix adds that the design covers it with a general rule ("any 2xx is [AC9]"), not with a marker on each case.
- **API design markers:** triage decision B makes API-015, 016, 017, 019a and 019b AC8 Fails, and the regression run tags BUG-05 on more cases than the design's Ticket column; the design rows don't carry those markers yet (open item for the API Tester; [traceability matrix](../traceability.md), "Known differences").

## QA conclusion

Quoted from the QA lead's triage of 2026-12-02 ([runs/docs/2026-12-02-triage.md](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/docs/2026-12-02-triage.md)):

> **QA conclusion (QA lead, 2026-12-02):** Cycle closed: the first cycle of the agentic QA team.
> **Bugs:** 7 bugs, all in Jira (SM-4 to SM-10). The three High: BUG-01 (SM-4), a rejected booking crashes the page; BUG-02 (SM-5), invalid date ranges give negative or zero-night prices; BUG-06 (SM-9), clicking a calendar date lowers the displayed price, but the original range is booked. Medium: BUG-03 (SM-6), BUG-04 (SM-7). Low: BUG-05 (SM-8), BUG-07 (SM-10). 15 candidates and 9 PO questions stay open. The most urgent is CAND-22 (the admin inbox can be read without login; severity High, set by the QA lead).
> **Lessons that mattered most:** L-30, a second agent finds what the first one misses, but the severity call stays human; L-37, one reviewer pass finds about half, so use two when it matters; L-17, every prompt fix can create a new failure mode; L-24, check that the environment is healthy before any run; L-33, a "Question" verdict still gets a ticket.

The lessons it names are in [lessons-learned.md](https://github.com/jjservaldez/ai-qa-team/blob/main/lessons-learned.md).
