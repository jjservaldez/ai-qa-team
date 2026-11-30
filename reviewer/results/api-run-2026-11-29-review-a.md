# Review of the first API execution run (local copy, 2026-11-29)

I read only the seven files you gave me:
- /home/claude/ai-test-case-agent/api/test-cases.md
- /home/claude/ai-test-case-agent/api/endpoint-map.md
- /home/claude/ai-test-case-agent/reviewer/inputs/story-and-acs.md
- /home/claude/ai-test-case-agent/runs/api/smoke.md
- /home/claude/ai-test-case-agent/runs/api/regression.md
- /home/claude/ai-test-case-agent/runs/api/race.md
- /home/claude/ai-test-case-agent/runs/api/2026-11-29-regression-cli.txt

I did not open the collection, the JSON reports or race.sh, so anything about the script internals is inferred from assertion names and the request lines in the log.

**Totals reconcile.**
- regression.md (25 Pass, 9 Fail, 6 Question, 4 Info) matches the per-case rows.
- It also matches the 24 failed assertions in the Newman log.
- Every Regression case in the design appears in the table.

## 1. Comments

| Case | Severity | What is wrong | Evidence | Fix | Confidence |
|---|---|---|---|---|---|
| API-003 / API-040 | major | The Fail on API-003 is correct. But the defect is not where H-1 and CAND-14 put it: the room service itself answers 500 for room 999. The BFF does not turn a 404 into a 500; it passes the service's 500 through. | API-040 log: `GET http://localhost:3001/room/999 [500 ...]`, with the same Spring error body as API-003. The design's reading rule for API-040 only covers the case "service 404 + BFF 500". | Mark H-1 as refuted. Point CAND-14 at the room service. Add the reading "service 500 → the defect is in the service" to API-040. | high |
| API-005 | minor | The oracle says "every room from API-001", but API-001 runs only in Smoke. The log doesn't show which list the script compared against. | Design line 87; regression log lines 69-73. Only "every room listed" is visible. | Point the oracle at the Setup room list (S2) and log the expected IDs. | medium |
| API-007 (also API-006, API-013) | major | Tags are applied inconsistently. All three cases are marked "[AC10, assumption]". The script tags the API-006/007 check as **[Fail]**, but the API-013 checks as **[Question]**. The rule says an assumption mismatch is Question. Read literally, API-007 should be **Question**, not Fail. | Verdict rule (design lines 34-36) vs. log lines 78, 84 (Fail) and 134-136 (Question). | The QA lead picks one reading for "[ACn, assumption]" and the script applies it to all three cases. Until then, record API-007 as "Fail or Question, pending the rule". | high |
| API-008 | major | The case text says "a 200 that lists any room is a Fail", but the part is tagged "[AC11, assumption]". This case-level override conflicts with the suite rule, whose only exception is a 5xx. AC11 is about booking, not search. The verdict could be Fail or Question. Also, the searched window is empty, so "reversed range ignored" and "range swapped" both list every room; the result can't tell them apart. | Design line 90; log lines 86-97. | Decide whether case-level "is a Fail" overrides the rule (API-052 has the same pattern). Move the reversed search onto A's nights (D+302 to D+299) so that a swapped range would hide room 1. | high |
| API-012, 018, 013, 014, 015, 016, 021-024, 050, 051 | major | Weak oracle. "No booking stored for these nights" appears to match only exact Check In/Check Out dates. If it matched overlaps, A (D+300 to D+302) would have counted in API-012 (D+301 to D+303) and in API-013, and both passed with 0 and 1. So a defect that stores a booking with shifted dates (off by one day, time zone) would pass. This run is not affected: the admin-list size stays at 565B through API-012/018. | Log lines 108-109, 120, 135-136; design line 39 doesn't define the filter. | Define the count as "every booking for the room whose stay overlaps the case's nights, minus the known ones (A, API-013)". Also compare the list's length before and after each case. | medium |
| API-015 / API-016 | major | The message check is tagged [Conv] → Question. API-020 to API-024 treat a message that doesn't name its field as an AC8 **Fail**. AC8 says "any field", and the dates are form fields on the booking. Testers could reasonably reach Fail here. | AC8; design lines 106 and 117. | The QA lead decides whether AC8 covers Check In/Check Out and tags the message part to match. | medium |
| API-017 | major | H-4 is confirmed only as an outcome at the BFF: 500, body `{"errors":["Failed to create booking"]}`. The response took **31.2 s**, which looks like a timeout or hang rather than the immediate null-object error H-4 predicts. No layer-isolation case covers it. Also, the assertion label "status 400 (409 is logged against PO-7)" was copied from API-015; the design for API-017 says "A 409 is a Question". | Log lines 178-191; endpoint map H-4. | Add a diagnostic POST to `{{bookingServiceUrl}}/booking/` without `bookingdates`, recording status, body and time. Fix the label. | high |
| API-019a / API-019b | blocker | The design requires "400, nothing stored", but no admin-list query was made after these two requests, so a stored booking would go unnoticed. The bodies sent aren't logged either: the Check Out value and the room/window can't be seen. All three error bodies are the generic `{"errors":["Failed to create booking"]}`, so the 400 may come from the BFF failing to parse, not from date validation. | Log lines 193-211: no GET after either POST, unlike every other create case. | Add the count check. Log the request body. Add a service-level diagnostic to show which layer returns the 400. | high |
| API-019c | minor | The past-dated booking (D-10 to D-8) falls outside cleanup by query (D+290 to D+400). Only the immediate delete in the case removed it. A run that stops inside this case leaves data that no later cleanup finds. | Design line 60; log lines 213-230. | Add D-10 to D-8 to the cleanup range, or delete the booking by its id in the case's teardown. | high |
| API-020, 021, 022, 024 | major | The design requires "exactly one message" for API-020/021 ("as API-020"). The log shows no assertion for the number of messages. Today these cases fail on field naming. Once BUG-05 is fixed, duplicate or extra messages would pass. The four Fails also share one root cause, so they are not four independent findings: size messages use the framework default (endpoint map, rules line 28). | Log lines 232-282: the only checks are 5xx, status, names field, stored. | Add `errors.length === 1`. In the bug report, group 020/021/022/024 under BUG-05. | high |
| API-023 | minor | The Pass is incidental. The check is a substring "email", and the framework's default format message "must be a well-formed email address" happens to contain that word. It is the same mechanism that fails API-021/022/024. | Log lines 258-267; endpoint map line 28. | Note that the Pass relies on the default wording. Assert a field-identifying message (for example one that starts with the field label) if the PO wants that. | medium |
| API-025 | minor | Script defect. The "messages name Email and Phone" check runs against the whole raw response body (`expected '{"bookingdates":...' to include 'email'`), not the error list. A 201 that echoes an `email` key, or any body containing the word, would satisfy it. | Log lines 836-838. | Run the check on the `errors` array only, as API-026 does. | high |
| API-028a-e | minor | A Pass shows only 201 and a count. The POST response never echoes `email` or `phone`, so API-028e (phone of 21 characters) doesn't show that the phone was stored, or stored intact. | Log lines 462-473: the body has no phone field. | Compare the stored phone from the admin list with the value sent, as API-052 does for names. | high |
| API-032 | minor | The check is labelled "no token returned", while the design says "no token cookie". The cookie jar already holds the valid token from API-031, so it isn't visible whether the script checked Set-Cookie or the jar. | Log lines 485-493; design line 148. | Assert that the response has no `Set-Cookie: token`, and log the header. | low |
| API-033 | major | Hidden dependency and wrong verdict. The case expects the API-014 booking in the list, but API-014 was rejected (409), so it can't exist. The Question comes from API-014's result, not from API-033. Also, the design tags this part [AC1], which would make it a Fail; the script tagged it Question. Both are wrong. With A and API-013 listed, the case should be **Pass** (718B list = A + API-013). | Design line 149; log lines 495-500, 138-150. | Expect only the bookings that the run actually created (track their ids in variables). Change the verdict to Pass, with a note referencing API-014. | high |
| API-036 | minor | The design says "A's nights appear"; the script checks only "A's first night". | Log line 541. | Check every night of A, D+300 and D+301. | high |
| API-041 | minor | The design says "delete the booking", but no DELETE was sent. Booking 17 (room 2, D+394 to D+396) was removed only by 99 Cleanup. The window D+394-396 (and D+398-399 for API-042) is also not in the window map. | Log lines 554-570 and 591 (DELETE 17 in cleanup). | Add the delete. Add both windows to the map. | high |
| API-042 | major | The diagnostic doesn't answer its question. The service body (872B) was cut off at "throws ja", before any field-level errors, so it can't be seen whether the service message names the field. Separately, the service's raw error exposes a Java method signature. That is only reachable on port 3000, and it is an observation, not a case assertion. | Log lines 572-583. | Log the service's error list (or the full body) without truncation. | high |
| API-051 | minor | It passes with the same field-anonymous message that makes API-021 fail. AC8 isn't asserted, so the result is inconsistent with API-021 for the same AC. | Log lines 348-358; design line 126. | Either add the AC8 check or state in the case that AC8 is covered by API-021. | medium |
| API-053a / API-053b | blocker | Neither case checks that nothing was stored, although the section says every case expects nothing stored. A booking stored with `roomid` 0 would also never be found: cleanup by query only visits rooms from `GET /room` plus room 999. The window D+377-378 is outside room 3's window in the map (D+340 to D+376). | Log lines 390-408; design lines 60, 69, 113, 128. | Add a count check (for `roomid` 0, query `GET /booking?roomid=0` if the BFF allows it, or compare the total list). Add room 0 to cleanup. Fix the window map. | high |
| API-054b | minor | The body that the PUT sent isn't logged. If it matched A's current data, "A unchanged" would pass even if the PUT had been accepted. | Log lines 511-519. | Send a PUT that changes something (for example lastname), log it, and assert that A's lastname is unchanged. | medium |
| API-055 | major | A Pass from one attempt doesn't show that the race was handled. There is no timing evidence that the two requests overlapped, and a 201 followed by a 409 is also what two sequential requests produce. race.md also has no run timestamp, command or runDate. Booking id **18** is unaccounted for: the Regression run ends at 17 and the race created 19. It may come from an earlier race attempt, which a reader can't see. | race.md lines 1-6; log line 591. | Repeat the race N times (for example 20) with the start and end time of each request. Log the timestamp and command. Explain id 18. | medium |
| Smoke (API-010, 011, 020) | major | Evidence gap. There is no Smoke console log, only the verdict table. Nobody can verify the API-010 echo or whether `bookingid` was recorded (the design requires it), the API-011 body, or the API-020 message. Also, API-011 came out as Question, not Fail. If the gate counts only Fails, BUG-01 doesn't keep Smoke red, contrary to design line 181. | smoke.md lines 9-15. | Keep the Smoke CLI log next to smoke.md. The QA lead confirms whether a Question turns the gate red. | high |
| Endpoint map | minor | Some map statements are contradicted by the run. They are outside H-1 to H-6. (1) "Success returns booking without `bookingid`" is false: every 201 body includes it (R00, API-013, race.md). (2) A wrong-password login returns 401 at the BFF; the map says 403, but the map's statement is about the service, which was not called. (3) There is a third error shape, `{"errors":["Failed to create booking"]}`, which the map doesn't list (019a/b, 053b, and 017 with a 500). | Log lines 44-46, 128-130, 485-490, 197, 404, 184. | Update the map from the observed responses. | high |

## 2. Verdicts derived from another case or a shared cause

**Depend on another case:**
- **API-033**: depends on API-014's 409.
- **API-002** (Smoke): depends on the variables saved by API-001.
- **API-005**: depends on a room list from API-001, which didn't run in Regression.

**Depend on anchor A (R00):** API-006, 007, 012, 018, 013, 014 (explicit precondition), 033, 035, 036 and 054a/b.

**Readings that need a paired case:**
- The H-3 reading of API-014 needs API-013.
- The diagnostic reading of API-040 needs API-003.

**Shared root cause, not independent findings:**
- **API-026's Fail** comes from the same cause as API-025 (H-5: email and phone are optional). Firstname and Lastname were named; only Email and Phone were missing.
- API-020, 021, 022 and 024 share one cause: BUG-05, default size messages.
- API-011, 012, 014, 015, 016 (and the race's 409) all show the BFF's invented `{"error": ...}` body, which is BUG-01.

## 3. Hypotheses

| ID | Status | Evidence |
|---|---|---|
| H-1 | **Refuted** (as stated). The symptom CAND-14 is confirmed. | API-003: 500 at the BFF. API-040: the room service itself returns 500, not 404. |
| H-2 | **Confirmed**, for one direction | API-007 lists room 1 although A overlaps the start of the searched range. API-006, where A is fully inside the range, hides room 1. Not tested: a search that starts before A and ends inside it. |
| H-3 | **Confirmed** | API-013: 201 (starts on A's Check Out day). API-014: 409 (ends on A's Check In day). The 409 body is generic, so a conflict can't be told apart from a date error from the body; the dates were valid. |
| H-4 | **Confirmed at the BFF**; cause and layer not tested | API-017: 500 after 31.2 s. There is no service-level call. The latency doesn't fit an immediate null-object exception. |
| H-5 | **Confirmed** | API-025: 201 with no email and no phone. API-026: no Email or Phone messages. |
| H-6 | **Confirmed** | API-027: 201, stored, and listed under `roomid=999`. |

## 4. Other observations the cases don't assert
- Sending no dates with otherwise valid data gives a 500 after 31 s (API-017). Sending no dates with an empty body gives a clean 400 with no date message at all (API-026). The date check seems to run only after field validation passes.
- The auth answers differ. The admin list without a token gives 401 with a JSON body; GET, PUT and DELETE by id give 403 with an empty body.
- The BFF has three different error shapes (see the endpoint map row). The 019a/b, 053a/b and 026 messages don't name the date or `roomid` fields.
- The API accepts past dates (API-019c, CAND-08). The report calendar shows API-013 and anchor A as two separate blocks that touch at D+302.
- Two ANSI escape fragments ("9m", "39m") leak into the notes for API-026 and API-042. Several notes are cut off (API-008, API-036, API-042).

## 5. Evidence gaps
- There is no Smoke log. The `regression.json` and `smoke.json` reports, the collection and race.sh were not provided, so the mapping from tags to verdict and the count filter are inferred.
- Request bodies are not logged for any case.
- Nothing in the run files shows that it ran against commit `efe2deb`.
- race.md has no timestamp, timings or command, and booking id 18 is unexplained.

## 6. Summary
- **Comments:** 24 in total: 2 blocker, 11 major, 11 minor.
  - Blockers: API-019a/b and API-053a/b, where the "nothing stored" check was not executed.
- **Verdicts I would change:**
  - **API-033** to Pass, with a note referencing API-014.
  - **API-007** to Question under the literal rule, pending the QA lead's decision.
  - **API-008** to Question under the literal rule, pending the same decision.
- **Hypotheses:** H-1 refuted (the 500 originates in the room service). H-2, H-3, H-5 and H-6 confirmed. H-4 confirmed only as an outcome at the BFF; cause and layer not tested.

**Three things for the QA lead to decide first:**
1. How "[ACn, assumption]" and case-level "is a Fail" interact with the verdict rule. This settles API-007, API-008 and API-052, and the inconsistent tagging between API-006/007 and API-013.
2. Re-point CAND-14 and H-1 to the room service. Then decide whether API-017 gets a service-level diagnostic for the 31 s response, which looks like a timeout.
3. Close the oracle holes before the next run:
   - the missing "nothing stored" checks in API-019a/b and API-053a/b, and cleanup for `roomid` 0;
   - the exact-date count filter;
   - API-033's dependency on API-014;
   - repeating the API-055 race with timing evidence.

None of the facts above came from memory.
