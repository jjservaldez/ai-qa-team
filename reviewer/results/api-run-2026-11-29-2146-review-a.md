Checklist: api-execution v1 ("Checklist: API test run (v1)")

# Peer review: API Smoke run 2026-11-29-2146

Work reviewed:
- /Users/jesusserna/Projects/ai-qa-team/runs/api/2026-11-29-2146-smoke.md
- /Users/jesusserna/Projects/ai-qa-team/runs/api/2026-11-29-2146-smoke-cli.txt
- /Users/jesusserna/Projects/ai-qa-team/runs/api/2026-11-29-2146-notes.md

Sources: /Users/jesusserna/Projects/ai-qa-team/api/test-cases.md, /Users/jesusserna/Projects/ai-qa-team/api/endpoint-map.md, /Users/jesusserna/Projects/ai-qa-team/reviewer/inputs/story-and-acs.md, /Users/jesusserna/Projects/ai-qa-team/runs/api/2026-11-29-triage.md

Inputs check: every input the checklist lists is present, except the race report. Smoke has no race, so that file is not applicable. I did not open the Newman JSON (`runs/api/2026-11-29-2146-smoke.json`). The work is complete: it has totals, a gate line and the summary table.

## 1. Comments, by case ID

| Case | Severity | What is wrong | Evidence | Concrete fix | Confidence |
|---|---|---|---|---|---|
| Run (secrets) | major | Check 8. The notes say the admin password matches text on line 6 of the CLI log. They also say that text is part of a request name. A reader can therefore narrow the password down to the few words on line 6. So the pointer works as a disclosure, even though the value itself is never quoted. The file is untracked and likely to be committed. The notes leave this to "the lead's judgment" and file it as a search-noise problem. It is a credential exposure in the files under review. | notes.md lines 62–66 and 108; cli.txt line 6 [redacted, not quoted] | Before anything is committed, take the location pointer out of the notes. The notes should say only that a match exists in fixed collection text. Then the QA lead decides whether to change the local admin password, or to accept the risk in writing. Renaming the request (notes line 108) still leaves the password guessable from the repo's history. | high that the pointer narrows the value. Needs verification that the match is real: I don't have the value. |
| Run (secrets) | major | Check 8. The notes searched for the password only in the CLI log (notes line 59: "I searched the log"). The step whose name holds the matching text also appears in the verdict table. If the notes' claim is true, the verdict table carries the same text. The notes don't mention that, and neither the table nor the notes were searched. | smoke.md line 25 (same step name as cli.txt line 6) [redacted]; notes.md lines 58–66 | Run the same safe search over smoke.md and notes.md, and record the result. Apply the fix in the row above to every file that matches. | medium (depends on the notes' unverified claim) |
| API-001, API-002 | major | Checks 4 and 7. v3.2 accepted that "every case logs whether an auth header was sent", and the checklist requires the response body. Neither is logged for these two cases. API-002 has no NOTE line at all. API-001's NOTE line lists field names only. The notes record the gap, but they file it as a new "design fix, needs review". It is an earlier accepted fix that is missing. | cli.txt lines 47–62; test-cases.md line 253; notes.md lines 48–49, 54 and 107 | Record it as a missing accepted fix, citing test-cases.md line 253 and triage.md line 44. Add `L.record()` (or an equivalent) to both cases, and re-run before relying on their Pass as evidenced. | high |
| API-001, API-002 | minor | Check 1. The notes say "Every case has `[Fail] no 5xx`". API-001 and API-002 have no such check: only [Status] and two [Question] checks each. A 500 on these GETs would come out as Question, not Fail. Whether the 5xx rule applies to a GET with no client input is not settled by the design (it does for API-003). The notes' tag cross-check is factually wrong as written. | cli.txt lines 49–51 and 60–62; notes.md line 24; test-cases.md lines 36 and 94 | Correct notes line 24. Ask the lead whether API-001 and API-002 should carry `[Fail] no 5xx`. | high (the claim is false). medium (whether the check is required) |
| API-011 | minor | Check 3. The design's [AC10] part is "the admin list still shows exactly one booking for D+300 to D+302". The check that ran is "no new booking in any room". That shows no new id appeared. It does not show that A is still there, unchanged, as the one booking for those nights. Today the outcome is supported indirectly: C1 deleted booking 4 after the run. But the Pass part rests on a weaker check than the design asks for. | test-cases.md line 117; cli.txt lines 123, 158 and 165 | Extend the check to assert that exactly one booking (A's id, A's dates) exists in room 1 for D+300 to D+302 after the duplicate. | medium |
| API-011 (dependency) | minor | other: "Data dependencies" in the run-as-a-whole checks. The notes list only that the dependency held today. They don't say which verdicts change if API-010 fails. API-011 has no precondition for A (API-013 has one, as Blocked). If API-010 didn't create A, API-011 would get a 201 and fire `[Fail] AC10`. That reports a false AC10 Fail instead of Blocked. API-002 has the same kind of dependency on API-001, but the design does cover it (Question). | notes.md lines 98–100; test-cases.md lines 117 and 120 | Add to the notes what happens to API-011 when API-010 fails. Propose a Blocked precondition for API-011 ("A is in the admin list"), the same as API-013's. | medium |
| Run header | minor | Check 8. The verdict table header gives "Started: 2026-11-30T03:46:20Z" (UTC) but not the run date D, 2026-11-29. D appears only in the log (line 12). Someone reading only the table sees a date that disagrees with the file prefix and with D, and all case windows are D-relative. The header also doesn't say the commit was read with git at run time. The notes take it from the header plus their own check at 21:41 (before this run, made by another person). | smoke.md lines 3 and 5; cli.txt lines 12–13; notes.md lines 15 and 17 | Add run date D (and its timezone) to the table header. Record how and when the commit was read for this run, for example the lead's `git rev-parse HEAD` at 21:46. | high |
| Run (pre-run checks) | minor | The health check, the "collection is current" check and the tag-against-marker check were all made at 21:41 by the API Tester, against a collection the Tester regenerated. Newman was run at 21:46 by the QA lead. Nothing in the files shows which collection and environment files the lead's Newman command used. The notes label these as context, but the no-mismatch tag claim (line 24) is about the collection that ran. | notes.md lines 20–24 | Record the lead's Newman command line, or the collection file path and hash used at 21:46. | low (needs verification) |
| Setup S3, S4; Cleanup C1 | minor | Check 6. These steps show "OK" in the table, but the only assertion each ran was [Status] on a GET. S4 doesn't assert that the inbox baseline was stored. C1 doesn't assert that `DELETE /booking/4` and `DELETE /message/2` returned 202. The notes admit they can match the 202s to the deletes only by order. The C2 checks pass, so nothing was left today. But if the baseline variable were unset, C2's inbox check could pass trivially. | cli.txt lines 26–44, 157–171 and 214; smoke.md lines 27–30; notes.md line 79 | Propose assertions: S4 baseline is a number; each C1 DELETE returned 202, named by id. | medium |
| API-001, API-002, API-010 (Ticket) | minor | The notes propose a design fix because "the definition asks for `Ticket: none`". The design, test-cases.md, gives "—" for these three cases, which is what the table shows. The "definition" is not among my inputs, so I can't confirm the conflict exists. | notes.md lines 42 and 106; test-cases.md lines 92, 93 and 116; smoke.md lines 15–17 | Cite the document and line that requires `Ticket: none`, or drop the proposal. | low (needs verification) |

## 2. Accepted review comments vs. this run's evidence

Only fixes that Smoke can show are assessed. Regression-only fixes (API-019, 025, 033, 036, 041, 042, 043, 054, 008, 032, the race) are out of scope for this run.

| Accepted fix (source) | Status | Evidence |
|---|---|---|
| Bookings counted with before/after snapshots of every id (triage line 21) | present | cli.txt lines 65–69/91–95, 100–104/118–122, 126–130/146–150 |
| Cleanup covers room 0, past dates, up to D+450 (triage line 22) | present | cli.txt lines 29, 35–36 and 181 |
| AC8 cases assert exactly one message (triage line 23) | present | cli.txt line 144 |
| Stored values compared (triage line 25) | present (API-010) | cli.txt line 97 |
| Request bodies logged, passwords never (triage line 27) | present for API-010, 011 and 020. Login body not logged. | cli.txt lines 73–77, 108–112, 134–138 and 16–19. See the secrets rows for line 6. |
| Smoke console log kept (triage line 28) | present | cli.txt exists |
| Any 2xx is [AC9] Fail; exact 201 is [Conv] Question (triage line 41) | present | cli.txt lines 84–85 |
| Inbox hygiene: S4 baseline, C1 deletes run messages, C2 checks (triage line 44; test-cases line 248) | present. `clean-inbox.js` not run, on the lead's instruction. | cli.txt lines 39–44, 160, 167–170 and 214 |
| Every case logs whether an auth header was sent (test-cases line 253) | partly: missing for API-001 and API-002 | cli.txt lines 47–62 |
| Run reports get a Ticket column (test-cases line 255) | present | smoke.md line 13 |
| Concurrency: confirm no other run is active (triage line 51) | partly: stated as the lead's confirmation, with no record in the files | notes.md line 81 |
| Commit check (triage line 54) | partly: commit in the header; no record of a git read at run time | smoke.md line 5; notes.md line 15 |
| Safe password check (triage line 54) | present in the run (`[Blocked] adminPassword is set`); see the secrets rows for how the notes reported it | cli.txt line 9 |
| `verdicts.js` marks a case with no checks as Blocked (triage line 54) | not exercised: every case had checks | cli.txt, all case blocks |

## 3. Hypotheses

- H-1 to H-7: not tested. Smoke has no case built on them. That agrees with notes.md line 85.
- The notes' three "observations agree with the map" items are consistent with endpoint-map.md (lines 13 and 28): 409 body `{"error": ...}` (cli.txt line 113), the framework size message (line 139), `bookingid` in the success body (line 79). None of them is a hypothesis outcome, and none needs an update.
- BUG-01 / BUG-05 sharing a cause in the BFF's error mapping: correctly left unshown, not grouped (notes.md line 97).

## 4. Hygiene and evidence gaps

- Hygiene holds on the log. C2 passes for bookings (cli.txt line 181) and inbox (line 214). The admin-list sizes after C2 (lines 176–180) are the same set as before the run (lines 29–33). The inbox list size after C2 (line 213, 334B) equals the S4 baseline (line 40). That supports "nothing left, message 1 untouched".
- C1's DELETE statuses are not asserted, and the 202 lines can't be matched to their requests with certainty (cli.txt lines 157–167). C2 covers the outcome.
- Evidence gaps: API-001 and API-002 log neither response body nor auth header (comment above). The login logs only its status, which is correct for the login body.
- The notes cite the 565B response on line 100 as room 1's list. The responses on those lines are printed interleaved, so the size can't be tied to a room. API-010's dependency is shown instead by lines 79 and 96.
- Credential exposure: see the two secrets rows. I did not quote line 6 or the step name on it.

## 5. Summary

Verdicts I would change: none. API-001, API-002 and API-010 Pass, API-011 Question (BUG-01) and API-020 Fail (BUG-05) all follow the tags and the verdict rule (cli.txt lines 117, 145 and 238–246). The counts (3/1/1/0/0), the 37 assertions with 2 failed, and Gate RED match the table and the log. All five Smoke cases are present. NEW-CANDIDATE: none is consistent with the log. API-001's and API-002's Pass is weakly evidenced (see the major comment).

Counts by severity: blocker 0, major 3, minor 7.

Severity and confidence follow the reviewer's default definitions, because the checklist defines neither.

What I could not check, and why:
- Whether the admin password really matches the text on line 6. I don't have the value and must not obtain it. I assessed only the notes' claim and its consequences.
- The collection scripts (`api/generator/gen.py`, the collection JSON): not given. So I could not check how the checks are implemented (for example, whether API-001 asserts string types, or whether API-002 asserts `roomid` 1). I judged from the check names in the log.
- The API Tester agent definition (the "Ticket: none" claim): not given.
- That no other run was active, which collection and environment files the lead's Newman used, the exit code 1 (reported by the lead, not in the log), the `git check-ignore` claim and the commit at run time. All of these need a command or the lead's terminal.
- The race report: not applicable to Smoke.

Context note: my context held the git status snapshot and recent commit list for this repository. I did not use it in this review.
