# API test cases (v2)

**Scope:** the booking flow's API, as the browser reaches it: the BFF at `{{baseUrl}}` = `http://localhost:3003/api`, on the **local copy** (commit `efe2deb`). A few "layer isolation" cases call the Java services directly, to show which layer a defect lives in. See [endpoint-map.md](endpoint-map.md).
**Status:** designed 2026-11-29, not run yet.
- v1 was reviewed in [`reviewer/results/api-test-cases-review-a.md`](../reviewer/results/api-test-cases-review-a.md).
- v2 applies the QA lead's triage of that review (see the change log at the end).
- Hypotheses H-1 to H-6 come from reading the code. A case built on one is marked "(H-n)" and only counts as a finding after it runs.

## Conventions

### Dates
- The run date **D** is computed **once**, in the Setup folder. It is stored as the collection variable `runDate` and never recomputed during the run. Every date is `D+N`, sent as `YYYY-MM-DD`, and compared as a string.
- All cases use **D+290 to D+400**. That window is far from the UI suite's fixed dates.
- **Every case that can create a booking has its own window**, with a free night between windows (see the window map). No two cases share a room and night.

### Valid guest
| Field | Value |
|---|---|
| `firstname` | `Maria` |
| `lastname` | `Gonzalez` |
| `email` | `maria.gonzalez@example.com` |
| `phone` | `01234567890` (11 characters) |
| `depositpaid` | `false` |

Request body template:
```json
{"roomid": 1, "firstname": "Maria", "lastname": "Gonzalez", "depositpaid": false,
 "email": "maria.gonzalez@example.com", "phone": "01234567890",
 "bookingdates": {"checkin": "<D+N>", "checkout": "<D+M>"}}
```

### Verdict rule (suite level, QA lead decision 2026-11-29)
Each expected result marks its parts:
- **[AC]**: the part an acceptance criterion requires. A mismatch is **Fail**.
- **[Conv]**: the part based on HTTP convention or an assumption. A mismatch is **Question**, except that **a 5xx answer to client input is always Fail**: the server failed instead of rejecting the input.
- A different 4xx from the one expected (409 instead of 400, 403 instead of 401) is **Question**, logged for the PO or devs, the same way as PO-7.

### Counting bookings
"No booking stored" and "exactly one booking" are checked with the admin list (`GET /booking?roomid=N` with the token), filtered to the case's nights. The public summary is not used for counting.

### Bookings a defect creates
When a case expects a rejection but gets a 201, its test script **immediately finds and deletes** that booking (admin list + `DELETE`), before the next case runs. One defect can't then cause failures in later cases.

### Response time
Each response's time is recorded. Over 2 s is reported in the run notes but **does not change the verdict**: there is no AC for it.

### Run order and folders
Every suite runs as **00 Setup → suite folder → 99 Cleanup**.

**00 Setup:**
1. Stop the run if `adminPassword` is empty.
2. Compute `runDate`.
3. Log in (API-031).
4. Check that rooms 1, 2 and 3 exist.
5. **Cleanup by query** (below).
6. Regression only: create the anchor booking A (room 1, D+300 to D+302) and check it is the only booking in room 1 in D+290 to D+400.

**99 Cleanup:** cleanup by query, then check that nothing is left.

**Cleanup by query:** for every room returned by `GET /room`, plus room 999, `GET /booking?roomid=N` with the token. Then delete every booking with a Check In or Check Out between D+290 and D+400, including bookings with reversed dates. It runs before and after every suite, so a run that stops midway is cleaned up by the next one.

## Window map

| Room | Window | Used by |
|---|---|---|
| 1 | D+298 to D+304 | Anchor A (D+300 to D+302), API-006, API-007, API-011 to API-014, API-018 |
| 2 | D+308 to D+316 | API-015, API-016, API-017, API-019 (each on its own nights) |
| 2 | D+390 to D+392 | API-055 (race) |
| 3 | D+340 to D+376 | Validation and boundary cases, one window each (listed in the tables) |
| any | D+380 to D+382 | API-005 and API-008 (searches only, nothing is booked) |
| 999 | D+352 to D+353 | API-027 |

## Rooms (read)

| ID | Suite | Request | Expected | Ticket |
|---|---|---|---|---|
| API-001 | Smoke | `GET /room` | [Conv] 200. A list of rooms that includes rooms 1, 2 and 3, each with an id, a name, a type and a numeric price greater than 0. The exact field names are recorded on the first run, after checking Swagger; until then they are not part of the verdict. | — |
| API-002 | Smoke | `GET /room/1` | [Conv] 200. Room 1, with the same name and price that API-001 saved to variables. If API-001's variables are missing, the result is Question. | — |
| API-003 | Regression | `GET /room/999` | [Conv] 404. A **5xx is a Fail**. | CAND-14 (H-1) |

## Availability

These cases run right after Setup, while the only booking is anchor A.

| ID | Suite | Request | Expected | Ticket |
|---|---|---|---|---|
| API-005 | Regression | `GET /room?checkin=D+380&checkout=D+382` | [Conv] 200, listing every room from API-001. | — |
| API-006 | Regression | `GET /room?checkin=D+299&checkout=D+303` (A is fully inside) | [AC10, assumption] 200. Room 1 is not listed; rooms 2 and 3 are. | — |
| API-007 | Regression | `GET /room?checkin=D+301&checkout=D+304` (A overlaps the start) | [AC10, assumption] 200. Room 1 is not listed, because it can't be booked for those nights. | (H-2) |
| API-008 | Regression | `GET /room?checkin=D+382&checkout=D+380` (reversed) | [AC11, assumption] A 4xx with a message about the dates, **or** a 200 with an empty list. A 200 that lists any room is a Fail. A **5xx** (including `500 []`) is a Fail. | BACKLOG #2 |

## Create a booking (room 1 and room 2)

Order: API-011, 012, 018, 013, 014 (conflict cases before the back-to-back cases).
- In **Smoke**, API-010 creates booking A.
- In **Regression**, Setup has already created A, and API-010 is not repeated.

| ID | Suite | Request | Expected | Ticket |
|---|---|---|---|---|
| API-010 | Smoke | `POST /booking`: template, room 1, D+300 to D+302 | [Conv] 201. [AC1] The body echoes `roomid`, `firstname`, `lastname`, `checkin` and `checkout` exactly as sent. The admin list shows exactly one booking for those nights. Whether the body includes a `bookingid` is recorded. | — |
| API-011 | Smoke | The same request again | [AC10] The admin list still shows exactly one booking for D+300 to D+302. [Conv] 409. The body shape is recorded; if it isn't the `errors` array that validation errors use, that is logged against BUG-01 as Question. | BUG-01 |
| API-012 | Regression | Room 1, D+301 to D+303 (partial overlap) | [AC10] No booking is stored for those nights. [Conv] 409. | — |
| API-018 | Regression | Room 1, D+299 to D+303 (encloses A) | [AC10] No booking is stored. [Conv] 409. | — |
| API-013 | Regression | Room 1, D+302 to D+304 (starts on A's Check Out day) | **Precondition:** the admin list shows A. If it doesn't, the result is **Blocked**. [AC10, assumption: back-to-back is allowed] 201, with exactly one new booking for those nights. A 409 is a Question. | TC-015 parity |
| API-014 | Regression | Room 1, D+298 to D+300 (ends on A's Check In day) | Same precondition as API-013. [AC10, assumption] 201. A 409 is a Question, recorded against H-3 as an asymmetry with API-013. | (H-3) |
| API-015 | Regression | Room 2, Check In D+311, Check Out D+309 (reversed) | [AC11] No booking is stored. [Conv] A 4xx whose message mentions Check In or Check Out. A generic message like "Failed to create booking" is a Question for clarity. A 409 instead of a 400 is a Question (PO-7). A **5xx** is a Fail. | BUG-02, PO-7 |
| API-016 | Regression | Room 2, Check In = Check Out = D+313 (0 nights) | Same as API-015. | BUG-02 |
| API-017 | Regression | Room 2, template without `bookingdates` | [AC11] No booking is stored. [Conv] 400 with a message about the dates. A 409 is a Question. A **5xx** is a Fail. | (H-4) |
| API-019 | Regression | Room 2, three requests: Check In `2026-13-45`; Check In `abc`; dates in the past (D-10 to D-8) | Each result is reported on its own. For the invalid formats: [Conv] 400, nothing stored, and a **5xx** is a Fail. For the past dates: [assumption, no AC covers past dates] a rejection is expected; a 201 is a Question that links to CAND-08 (past dates are accepted in the UI), and the booking is deleted right away. | CAND-08 |

## Validation of guest details (room 3)

Each case uses the template with one field changed and has its own window. Every case expects [AC] **nothing stored**. Room 999 is checked for API-027.

| ID | Suite | Window | Field under test | Expected | Ticket |
|---|---|---|---|---|---|
| API-020 | Smoke | D+340–341 | firstname `Al` (2) | [AC4] Rejected, nothing stored. [AC8] Exactly one message, and it names Firstname; a message that doesn't is a **Fail**. [Conv] 400. | BUG-05 |
| API-021 | Regression | D+342–343 | firstname `Abcdefghijklmnopqrs` (19) | [AC4, AC8] As API-020. | — |
| API-022 | Regression | D+344–345 | lastname `Abcdefghijklmnopqrstuvwxyzabcde` (31) | [AC5, AC8] Rejected; one message that names Lastname. | — |
| API-023 | Regression | D+346–347 | email `test.com` | [AC6, AC8] Rejected; one message that names Email. | — |
| API-024 | Regression | D+348–349 | phone `0123456789` (10) | [AC7, AC8] Rejected; one message that names Phone. | — |
| API-025 | Regression | D+350–351 | no `email` and no `phone` keys | [AC6, AC7] Rejected, with messages for Email and Phone. A 201 is a **Fail**: the requirement exists only in the UI. The booking is deleted right away. | (H-5) |
| API-026 | Regression | none | empty body `{}` | [AC4–AC7, AC8] Rejected, with messages naming Firstname, Lastname, Email and Phone. [Conv] Messages for `roomid` and the dates are recorded but don't change the verdict. A 409 is a Question. A **5xx** is a Fail. | — |
| API-027 | Regression | D+352–353 | `roomid` 999 (doesn't exist) | [Conv, assumption] A 4xx saying the room doesn't exist. A 201 is a Question for the devs, and the booking is deleted right away. | (H-6) |
| API-050 | Regression | D+354–355 | firstname `"   "` (blank) | [AC4, AC8] Rejected; one message that names Firstname. | — |
| API-051 | Regression | D+356–357 | firstname of 10,000 characters | [AC4] Rejected. A **5xx** is a Fail. | — |
| API-052 | Regression | D+358–359 and D+360–361 | lastname `O'Brien`; firstname `José` | [assumption] 201 for both: valid names must be accepted. Both are deleted in 99 Cleanup. A rejection or a 5xx is a Fail. The stored names are compared character by character with what was sent. | — |
| API-053 | Regression | D+377–378 | `roomid` 0, then `roomid` `"abc"` | [Conv] 400 for both. A **5xx** is a Fail. | — |

**API-028 boundary values that must be accepted.** Each is its own sub-result: 201, the booking is stored, and it is deleted in 99 Cleanup.

| Sub-case | Value | Window |
|---|---|---|
| a | firstname of 3 characters | D+362–363 |
| b | firstname of 18 characters | D+365–366 |
| c | lastname of 3 characters | D+368–369 |
| d | lastname of 30 characters | D+371–372 |
| e | phone of 21 characters | D+374–375 |

## Auth and admin reads

The admin password is the environment variable `adminPassword`. Its type is **secret**. The QA lead sets it in Postman; it is empty in the repository.

| ID | Suite | Request | Expected | Ticket |
|---|---|---|---|---|
| API-031 | Setup | `POST /auth/login`, body `{"username": "admin", "password": "{{adminPassword}}"}` | [Conv] 200, and a `token` cookie is set. If this fails, the run stops. | — |
| API-030 | Regression | `GET /booking?roomid=1` without a token | [Conv] 401 or 403, and no booking data in the body. | — |
| API-032 | Regression | `POST /auth/login` with a wrong password | [Conv] 401 or 403, and no token cookie. | — |
| API-033 | Regression | `GET /booking?roomid=1` with the token | [AC1] 200. The list contains A, API-013 and API-014 with the dates that were sent. | — |
| API-035 | Regression | `DELETE /booking/{A's id}` without a token | [Conv] 401 or 403, and A is still in the admin list. Runs before 99 Cleanup. | — |
| API-036 | Regression | `GET /report/room/1` | [Conv] 200. A's nights appear in the calendar data. The field compared is recorded on the first run. | — |
| API-054 | Regression | `GET /booking/{A's id}` and `PUT /booking/{A's id}` without a token | [Conv] 401 or 403 for both, and A is unchanged. | — |

## Run outside the collection

| ID | Suite | How | Expected | Ticket |
|---|---|---|---|---|
| API-055 | Regression | Script `api/scripts/race.sh`: two identical `POST /booking` requests for room 2, D+390 to D+392, sent at the same time with `curl &`. The script then counts the bookings with the admin list. | [AC10] Exactly one booking is stored. One response is 201 and the other is 409. Two 201s is a **Fail**. | — |

## Layer isolation (diagnostic, verdict "Info")

These cases don't pass or fail. They record which layer produced a result.

**Precondition:** ports 3000 and 3001 are reachable from the Mac. If they aren't, the result is Blocked.
- `{{roomServiceUrl}}` = `http://localhost:3001`
- `{{bookingServiceUrl}}` = `http://localhost:3000`

| ID | Pairs with | Request | How to read it |
|---|---|---|---|
| API-040 | API-003 | `GET {{roomServiceUrl}}/room/999` | If the service returns 404 and API-003 returned 500, the BFF turns the 404 into a 500. |
| API-041 | API-011 | Two identical `POST {{bookingServiceUrl}}/booking/` for room 2, D+394 to D+396; record the second response; delete the booking. | Shows the service's own 409 body. If it's empty, the `{"error": ...}` that API-011 saw comes from the BFF. |
| API-042 | API-020 | `POST {{bookingServiceUrl}}/booking/` with firstname `Al`, room 3, D+398 to D+399 | Shows whether the message that doesn't name the field comes from the service itself. |

## Suites

| Suite | Folders | Cases |
|---|---|---|
| Smoke | 00 Setup → 10 Smoke → 99 Cleanup | API-001, 002, 010, 011, 020 (plus 031 and the cleanup) |
| Regression | 00 Setup (with anchor A) → 20 Regression → 30 Layer isolation → 99 Cleanup, then `race.sh` | All the others |

The Smoke suite is expected to stay **red** while BUG-01 and BUG-05 are open. That is the QA lead's decision, the same as for the UI Smoke suite: the gate shows that a critical flow is broken.

## Change log

**v2 (2026-11-29), triage of review A:**
- Per-suite Setup and Cleanup, with cleanup by query before and after every suite.
- A fixed run order; a window for every case; bookings created by a defect are deleted right away.
- Bookings are counted with the admin list.
- Tighter oracles: a 5xx is always Fail; the Pass/Fail/Question parts are marked.
- Response time doesn't change the verdict.
- Layer isolation cases are diagnostic ("Info").
- New cases from the coverage gaps:
  - API-018 (booking that encloses another)
  - API-019 (invalid date formats and past dates)
  - API-050 (blank name)
  - API-051 (very long name)
  - API-052 (`O'Brien` / `José`)
  - API-053 (`roomid` 0 and `"abc"`)
  - API-054 (GET and PUT by id without a token)
  - API-055 (race)
  - API-028c (lastname of 3 characters, replacing the redundant 11-character phone)
- To the backlog: more invalid emails, a phone with letters, stored script injection, and a backend service that is down.
- Kept (QA lead decision): Smoke includes API-011 and API-020 even though known bugs make them red.
