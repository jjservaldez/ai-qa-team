# API test cases (v3.5)

**Scope:** the booking flow's API, as the browser reaches it: the BFF at `{{baseUrl}}` = `http://localhost:3003/api`, on the **local copy** (commit `efe2deb`). A few "layer isolation" cases call the Java services directly, to show which layer a defect lives in. See [endpoint-map.md](endpoint-map.md).
**Status:** v2, v3, v3.1 and v3.2 ran on 2026-11-29, and v3.4 ran on 2026-11-29 at 22:26 (see `runs/api/`). v3.5 applies the QA lead's triage of the review of that run. The change log at the end lists every version.
- v1 was reviewed in [`reviewer/results/api-test-cases-review-a.md`](../reviewer/results/api-test-cases-review-a.md).
- v2 applies the QA lead's triage of that review.
- v3 applies the triage of the first run's review, [`api-run-2026-11-29-review-a.md`](../reviewer/results/api-run-2026-11-29-review-a.md). See the change log at the end.
- Hypotheses H-1 to H-7 come from reading the code. A case built on one is marked "(H-n)" and only counts as a finding after it runs. Their results are in [endpoint-map.md](endpoint-map.md).

## Conventions

### Dates
- The run date **D** is computed **once**, in the Setup folder. It is stored as the collection variable `runDate` and never recomputed during the run. Every date is `D+N`, sent as `YYYY-MM-DD`, and compared as a string.
- All cases use **D+290 to D+450** (API-019c uses D-10 to D-8). That window is far from the UI suite's fixed dates.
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
- **[Conv]** and **[ACn, assumption]**: the part based on HTTP convention, or on a reading of an AC that the AC doesn't state. A mismatch is **Question**, and a Question still gets a ticket (L-33). A case can't override this with its own "is a Fail" (QA lead decision, 2026-11-29). The exception: **a 5xx answer to client input is always Fail**, because the server failed instead of rejecting the input.
- **AC8 covers every field of the booking, including Check In and Check Out** (QA lead decision, 2026-11-29). A date error whose message doesn't name the date field is an AC8 Fail. A format message that names the kind of value ("must be a well-formed email address") counts as naming the field (QA lead interpretation, API-023).
- **A valid booking being accepted (any 2xx) is [AC9]**; a mismatch is Fail. **The exact 201 is [Conv]** (QA lead decision, 2026-11-29).
- **Security and integrity checks that no AC covers** (no data without a token, a booking unchanged after an unauthorized PUT, inbox privacy) are **Question + ticket**, with the severity carrying the weight (QA lead decision, 2026-11-29).
- **In the collection**, every check's name starts with the verdict its failure produces: `[Fail]`, `[Question]`, `[Blocked]` or `[Info]`. These tags are how this rule is applied; `verdicts.js` reads them.
- A different 4xx from the one expected (409 instead of 400, 403 instead of 401) is **Question**, logged for the PO or devs, the same way as PO-7.

### Counting bookings
Before every request that could create a booking, the script takes a **snapshot of every booking id** in every room, plus rooms 0 and 999, using the admin list (`GET /booking?roomid=N` with the token). After the request it takes the snapshot again.
- "Nothing stored" means no new id in any room.
- "Exactly one booking" means one new id, whose room, names and dates match what was sent.
- Email and phone are **not part of the booking record** (the admin list never returns them, and the code's bookings table has no columns for them). They go to the admin inbox as a message, which API-056 checks. Whether the booking should keep them is PO-9.

This doesn't depend on the dates, so a booking stored with shifted dates or in another room is still caught. The public summary is not used for counting.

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
6. Regression only: create the anchor booking A (room 1, D+300 to D+302) and check it is the only booking in room 1 in D+290 to D+450.

**99 Cleanup:** cleanup by query, then check that nothing is left.

**Cleanup by query:** for every room returned by `GET /room`, plus rooms 0 and 999, `GET /booking?roomid=N` with the token. Then delete every booking with a Check In or Check Out between D-15 and D-1, or between D+290 and D+450, including bookings with reversed dates. It runs before and after every suite, so a run that stops midway is cleaned up by the next one.

## Window map

| Room | Window | Used by |
|---|---|---|
| 1 | D+298 to D+304 | Anchor A (D+300 to D+302), API-006, API-007, API-011 to API-014, API-018 |
| 2 | D+308 to D+316 | API-015, API-016, API-017, API-019 (each on its own nights) |
| 2 | D+390 to D+449 | API-055 (race): round *i* books D+390+3*i* to D+392+3*i* |
| 1 | D+384 to D+386 | API-041 (service, deleted at once) |
| 2 | D+320 to D+321 | API-056 (inbox check) |
| 3 | D+398 to D+399 | API-042 (service) |
| any | D+378 to D+379 | API-053 (`roomid` 0 and `"abc"`) |
| 2 | D-10 to D-8 | API-019c (past dates) |
| 3 | D+340 to D+376 | Validation and boundary cases, one window each (listed in the tables) |
| any | D+380 to D+382 | API-005 and API-008 (searches only, nothing is booked) |
| 999 | D+352 to D+353 | API-027 |

## Rooms (read)

| ID | Suite | Request | Expected | Ticket |
|---|---|---|---|---|
| API-001 | Smoke | `GET /room` | [Conv] 200. A `rooms` list that includes rooms 1, 2 and 3, each with `roomid`, `roomName` (string), `type` (string) and `roomPrice` (number > 0). These fields are asserted. A **5xx** is a Fail. The response is logged. | none |
| API-002 | Smoke | `GET /room/1` | [Conv] 200. Room 1, with the same name and price that API-001 saved to variables. If API-001's variables are missing, the result is Question. A **5xx** is a Fail. The response is logged. | none |
| API-003 | Regression | `GET /room/999` | [Conv] 404. A **5xx is a Fail**. | CAND-14 (H-1) |

## Availability

These cases run right after Setup, while the only booking is anchor A.

| ID | Suite | Request | Expected | Ticket |
|---|---|---|---|---|
| API-005 | Regression | `GET /room?checkin=D+380&checkout=D+382` | [Conv] 200, listing every room from Setup step S2. | — |
| API-006 | Regression | `GET /room?checkin=D+299&checkout=D+303` (A is fully inside) | [AC10, assumption] 200. Room 1 is not listed; rooms 2 and 3 are. | — |
| API-007 | Regression | `GET /room?checkin=D+301&checkout=D+304` (A overlaps the start) | [AC10, assumption] 200. Room 1 is not listed, because it can't be booked for those nights. | (H-2) |
| API-009 | Regression | `GET /room?checkin=D+298&checkout=D+301` (A overlaps the end of the search) | [AC10, assumption] 200. Room 1 is not listed. | CAND-18 (H-2) |
| API-008 | Regression | `GET /room?checkin=D+302&checkout=D+299` (reversed, over A) | [AC11, assumption] A 4xx with a message about the dates, **or** a 200 with an empty list. A 200 that lists rooms is a Question; the listed rooms show whether the range was ignored (all rooms) or swapped (room 1 missing). A **5xx** is a Fail. | BACKLOG #2 |

## Create a booking (room 1 and room 2)

Order: API-011, 012, 018, 013, 014 (conflict cases before the back-to-back cases).
- In **Smoke**, API-010 creates booking A.
- In **Regression**, Setup has already created A, and API-010 is not repeated.

| ID | Suite | Request | Expected | Ticket |
|---|---|---|---|---|
| API-010 | Smoke | `POST /booking`: template, room 1, D+300 to D+302 | [Conv] 201. [AC1] The body echoes `roomid`, `firstname`, `lastname`, `checkin` and `checkout` exactly as sent. The admin list shows exactly one booking for those nights. Whether the body includes a `bookingid` is recorded. | none |
| API-011 | Smoke | The same request again | **Precondition:** A (from API-010) is in room 1's admin list, or the case is **Blocked**. [AC10] The admin list still shows exactly one booking for D+300 to D+302, and it is A (same id). [Conv] 409. The body shape is recorded; if it isn't the `errors` array that validation errors use, that is logged against BUG-01 as Question. | BUG-01 |
| API-012 | Regression | Room 1, D+301 to D+303 (partial overlap) | [AC10] No booking is stored for those nights. [Conv] 409. | — |
| API-018 | Regression | Room 1, D+299 to D+303 (encloses A) | [AC10] No booking is stored. [Conv] 409. | — |
| API-013 | Regression | Room 1, D+302 to D+304 (starts on A's Check Out day) | **Precondition:** the admin list shows A. If it doesn't, the result is **Blocked**. [AC10, assumption: back-to-back is allowed] 201, with exactly one new booking for those nights. A 409 is a Question. | TC-015 parity |
| API-014 | Regression | Room 1, D+298 to D+300 (ends on A's Check In day) | Same precondition as API-013. [AC10, assumption] 201. A 409 is a Question, recorded against H-3 as an asymmetry with API-013. | (H-3) |
| API-015 | Regression | Room 2, Check In D+311, Check Out D+309 (reversed) | [AC11] No booking is stored. [Conv] A 4xx whose message mentions Check In or Check Out. A generic message like "Failed to create booking" is a Question for clarity. A 409 instead of a 400 is a Question (PO-7). A **5xx** is a Fail. | BUG-02, PO-7 |
| API-016 | Regression | Room 2, Check In = Check Out = D+313 (0 nights) | Same as API-015. | BUG-02 |
| API-017 | Regression | Room 2, template without `bookingdates` | [AC11] No booking is stored. [Conv] 400 with a message about the dates. A 409 is a Question. A **5xx** is a Fail. | (H-4) |
| API-019 | Regression | Room 2, three requests (019a D+315–316, 019b D+317–318, 019c D-10 to D-8): Check In `2026-13-45`; Check In `abc`; dates in the past (D-10 to D-8) | Each result is reported on its own. For the invalid formats: [Conv] 400, nothing stored, and a **5xx** is a Fail. For the past dates: [assumption, no AC covers past dates] a rejection is expected; a 201 is a Question that links to CAND-08 (past dates are accepted in the UI), and the booking is deleted right away. | CAND-08 · PO-2 |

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
| API-053 | Regression | D+378–379 | `roomid` 0, then `roomid` `"abc"` | [Conv] 400 for both. A **5xx** is a Fail. | — |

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
| API-031 | Setup | `POST /auth/login`, body `{"username": "admin", "password": "{{adminPassword}}"}` | [Conv] 200, with the token in the body (`{"token": ...}`). Later requests send it as a `Cookie: token=...` header set by the script. If this fails, the run stops. | — |
| API-030 | Regression | `GET /booking?roomid=1` without a token | [Conv] 401 or 403, and no booking data in the body. | — |
| API-032 | Regression | `POST /auth/login` with a wrong credential | [Conv] 401 or 403, and no token cookie. | — |
| API-033 | Regression | `GET /booking?roomid=1` with the token | [AC1] 200. A is listed with the dates sent, and so is every other room-1 booking this run actually created (tracked by id). | — |
| API-035 | Regression | `DELETE /booking/{A's id}` without a token | [Conv] 401 or 403, and A is still in the admin list. Runs before 99 Cleanup. | — |
| API-056 | Regression | `POST /booking` for room 2, D+320 to D+321, with a unique name, email and phone; then `GET /message` and `GET /message/{id}` with the token; then delete the message | [Fail] 201. [Question, PO-9] A message for this booking is in the admin inbox and carries the email and phone that were sent. | PO-9 |
| API-057 | Regression | `GET /message` without a token | [Question, assumption: the admin inbox is private] 401 or 403. The note records whether guest names are listed and that no auth header was sent. | CAND-22 (H-7) |
| API-036 | Regression | `GET /report/room/1` | [Conv] 200. The `report` list has an entry with `start` exactly D+300 and `end` exactly D+302 (A's stay). | — |
| API-054 | Regression | `GET /booking/{A's id}`, and a `PUT` that changes A's lastname to `Changed`, both without a token | [Conv] 401 or 403 for both. [Fail] A's lastname is still `Gonzalez`. | — |

## Run outside the collection

| ID | Suite | How | Expected | Ticket |
|---|---|---|---|---|
| API-055 | Regression | Script `api/scripts/race.js` (20 rounds by default): in each round, two identical `POST /booking` requests for room 2 are sent at the same time. The script records when each request started and ended, counts what was stored with the admin list, and deletes it. | [AC10] Exactly one booking is stored in every round. Two stored bookings in any round is a **Fail**. Statuses other than one 201 and one 409 are a Question. The report says in how many rounds the two requests really overlapped. | — |

## Layer isolation (diagnostic, verdict "Info")

These cases don't pass or fail. They record which layer produced a result.

**Precondition:** ports 3000 and 3001 are reachable from the Mac. If they aren't, the result is Blocked.
- `{{roomServiceUrl}}` = `http://localhost:3001`
- `{{bookingServiceUrl}}` = `http://localhost:3000`

| ID | Pairs with | Request | How to read it |
|---|---|---|---|
| API-040 | API-003 | `GET {{roomServiceUrl}}/room/999` | If the service returns 404 and API-003 returned 500, the BFF turns the 404 into a 500. If the service itself returns 500, the defect is in the room service (the 2026-11-29 result). |
| API-041 | API-011 | Two identical `POST {{bookingServiceUrl}}/booking/` for room 1, D+384 to D+386; record the second response; delete the booking. | Shows the service's own 409 body. If it's empty, the `{"error": ...}` that API-011 saw comes from the BFF. |
| API-042 | API-020 | `POST {{bookingServiceUrl}}/booking/` with firstname `Al`, room 3, D+398 to D+399 | Records the service's `fieldErrors` in full: shows whether the message that doesn't name the field comes from the service itself. |
| API-043 | API-017 | `POST {{bookingServiceUrl}}/booking/` without `bookingdates` | Records status, body and time. A fast 500 here and a slow one at the BFF would mean the BFF retries before giving up. |

## Suites

| Suite | Folders | Cases |
|---|---|---|
| Smoke | 00 Setup → 10 Smoke → 99 Cleanup | API-001, 002, 010, 011, 020 (plus 031 and the cleanup) |
| Regression | 00 Setup (with anchor A) → 20 Regression → 30 Layer isolation → 99 Cleanup, then `race.js` | All the others |

**Gate rule (QA lead decision, 2026-11-29):** a suite is **green only if every case is Pass**; a Question in a critical flow is not green. The Smoke suite is expected to stay red while BUG-01 and BUG-05 are open, the same as the UI Smoke suite.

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

**v3 (2026-11-29), triage of the first run's review:**
- Verdict rule: "[ACn, assumption]" and case-level "is a Fail" now follow the suite rule (Question). API-006, 007, 008 and 052 change accordingly.
- AC8 covers the date fields: API-015, 016, 017, 019a and 019b assert that the message names Check In or Check Out.
- Gate rule: green only if every case is Pass.
- "Nothing stored" and "exactly one booking" use before-and-after snapshots of every booking id, so shifted dates and other rooms are caught. API-019a/b, 053a/b and 026 now check it.
- Cleanup also covers room 0, past dates (D-15 to D-1) and up to D+450.
- AC8 cases assert exactly one message; API-051 asserts AC8 too.
- API-025 checks the error list, not the whole body.
- Accepted bookings compare every stored field, including email and phone (API-028e).
- API-033 expects only the bookings the run created. API-036 checks the whole stay. API-054b sends a real change.
- API-008 now searches over A's nights, to tell "ignored" from "swapped".
- API-032 checks the Set-Cookie header.
- API-041 deletes what it creates; API-042 records the full field errors; new API-043 (service call without dates).
- Request bodies are logged (never a password).
- The race runs 20 rounds with timings.
- The Smoke console log is kept.

**v3.1 (2026-11-29), after the v3 run:**
- The per-case check that stored email and phone match was removed. The booking record doesn't hold them, so the check produced the same Question in nine cases.
- API-056 checks where contact details actually go (the admin inbox), and API-057 checks that the inbox list isn't public (H-7).
- PO-9 asks whether bookings should keep contact details.

**v3.2 (2026-11-29), triage of the final run's review:**
- Decisions: accepted = any 2xx is [AC9] and the exact 201 is [Conv]; security and integrity checks without an AC are Question + ticket; API-023's format message counts as naming the field; the `[Fail]`/`[Question]`/`[Blocked]`/`[Info]` tags are part of the rule.
- **Inbox hygiene:** Setup records the highest message id (S4); 99 Cleanup deletes the booking messages the run created and checks none are left; race.js does the same; `scripts/clean-inbox.js` removes the backlog from earlier runs once.
- API-013/014 and API-056 compare the stored booking; API-056 takes a snapshot.
- The date cases assert exactly one message.
- API-019b and API-041 get their own nights; API-052 follows decision A fully.
- New **API-009**: availability overlapping the *start* of A (the other side of H-2).
- Service calls and the race log the body sent; every case logs whether an auth header was sent.
- The race uses the same run date as the collection, logs ids and which request got the 201, counts across every room and checks nothing is left.
- Run reports get a Ticket column.

**v3.3 (2026-11-29), API Tester agent review:**
- API-053 moves to D+378–379, so it no longer shares a free night with API-020 and API-021.
- API-041's row now matches the window map and the collection (room 1, D+384 to D+386).
- The collection generator is in the repo: `python3 api/generator/gen.py` writes the collection and the environment.
- `verdicts.js` reports a case as **Blocked** when no check besides `[Status]` ran.

**v3.4 (2026-11-29), triage of the review of Smoke run 2026-11-29-2146:**
- **Newman and `race.js` are run by the QA lead** (Claude Code blocks an agent from running a command that carries the password). The CLI log starts with the command (password as a variable name), the run date D, the app commit read with git at run time and the collection hash. `verdicts.js` prints D.
- API-001 and API-002 log their response and auth-header presence (`L.record()`) and assert no 5xx.
- API-011: precondition "A is in room 1" (Blocked otherwise), and the AC10 check now asserts that A is still the only booking for D+300 to D+302.
- S4 asserts the inbox baseline is a number; every cleanup DELETE asserts 202, named by id.
- Every API case without a ticket says `Ticket: none`.
- Step S1 and API-032 renamed so that no request name contains the local admin credential; a case-sensitive search for it in a log now means a real leak.

**v3.5 (2026-11-30), triage of the review of Smoke run 2026-11-29-2226:**
- **Inbox cleanup only deletes this run's messages:** every body the run sends records its guest name, and C1 deletes only new booking messages with one of those names. Other new messages are listed and kept. C2 checks the run's own messages.
- Booking cases that must be rejected under an AC (`[Fail]`) also assert "rejected (not 2xx)"; API-011 asserts it as AC10.
- Every snapshot logs, per room, the status and the booking ids; every "created" check logs the new ids; API-011 logs the id of A it compares.
- The run header (CLI log and `verdicts.js`) names the host, and the CLI log keeps the full collection sha256.
- The API Tester does its pre-run checks before the QA lead runs Newman, and only reports from the files after it.
