# API test cases

**Scope:** the booking flow's API, as the browser reaches it (the BFF at `{{baseUrl}}` = `http://localhost:3003/api`), plus a small set of "layer isolation" cases that call the Java services directly to show which layer a defect lives in. See [endpoint-map.md](endpoint-map.md).
**Oracle source:** the acceptance criteria in [`reviewer/inputs/story-and-acs.md`](../reviewer/inputs/story-and-acs.md) and general HTTP conventions. Where the ACs don't decide a status code, the case says so and the verdict is Question, following the suite-level rule.
**Status:** designed 2026-11-29, not run yet. Hypotheses H-1 to H-6 come from reading the code; a case built on one is marked "(H-n)" and only counts as a finding after it runs.

## Conventions

- **Dates are relative to the run date D** and set in pre-request scripts (L-26). Cases use the far-future window D+300 to D+330, so they never collide with the UI suite's fixed dates.
- **Valid guest:** firstname `Maria`, lastname `Gonzalez`, email `maria.gonzalez@example.com`, phone `01234567890` (11 characters), `depositpaid` false.
- **Every booking a case creates is deleted at the end of the run** (API-034), so the collection can run repeatedly without restarting the app.
- **Contract checks on every response:** status code, `Content-Type: application/json` when there is a body, response time under 2 s.
- **Error shape:** the ACs don't define one. Cases record the shape they get. The expectation is that all booking errors use the same shape (`errors` array), because the UI reads it.

## Rooms (read)

| ID | Suite | Request | Expected | AC / ticket |
|---|---|---|---|---|
| API-001 | Smoke | `GET /room` | 200. A `rooms` array with at least 3 rooms. Each room has `roomid` (number), `roomName`, `type`, `roomPrice` (number > 0) and `features` (array). | Contract |
| API-002 | Smoke | `GET /room/1` | 200. `roomid` = 1, same name and price as in API-001. | Contract |
| API-003 | Regression | `GET /room/999` | 404, because the resource doesn't exist. A 500 is a Fail. | CAND-14 (H-1) |

## Availability

Preconditions for API-006 and API-007: API-010 has created a booking for room 1 from D+300 to D+302.

| ID | Suite | Request | Expected | AC / ticket |
|---|---|---|---|---|
| API-005 | Regression | `GET /room?checkin=D+320&checkout=D+322` (no bookings there) | 200. Every room from API-001 is listed. | AC1 |
| API-006 | Regression | `GET /room?checkin=D+299&checkout=D+303` (the booking is fully inside) | 200. Room 1 is **not** listed; the other rooms are. | AC10 |
| API-007 | Regression | `GET /room?checkin=D+301&checkout=D+304` (partial overlap with the booking) | 200. Room 1 is **not** listed, because it can't be booked for those dates. | AC10 (H-2) |
| API-008 | Regression | `GET /room?checkin=D+322&checkout=D+320` (reversed) | A 4xx that says the range is invalid, or an empty list. Listing every room as available is a Fail. | AC11, BACKLOG #2 |

## Create a booking

| ID | Suite | Request | Expected | AC / ticket |
|---|---|---|---|---|
| API-010 | Smoke | `POST /booking`: room 1, D+300 to D+302, valid guest | 201. The body echoes `roomid`, `firstname`, `lastname` and both dates exactly as sent. Then `GET /booking/summary?roomid=1` lists D+300 to D+302. Note whether the body has a `bookingid`; the cleanup step needs it. | AC1, AC9 |
| API-011 | Smoke | The same request as API-010 again | 409, and no second booking appears in the summary. The body is JSON with a message saying the dates are taken, in the same `errors` shape as validation errors. An empty body, or a shape the UI can't read, is a Fail. | AC10, BUG-01 |
| API-012 | Regression | Room 1, D+301 to D+303 (partial overlap) | 409, and the summary still shows one booking for those nights. | AC10 |
| API-013 | Regression | Room 1, D+302 to D+304 (starts on API-010's Check Out day) | 201. Back-to-back stays are allowed (TC-015 parity). | AC10 |
| API-014 | Regression | Room 1, D+298 to D+300 (ends on API-010's Check In day) | 201, the same as API-013 in the other direction. A 409 is a Fail. | AC10 (H-3) |
| API-015 | Regression | Room 2, Check In D+310, Check Out D+308 (reversed) | Rejected with a 4xx and a message that Check Out must be after Check In. No booking is stored. A 409 is recorded against PO-7 (wrong status for a validation error) but the verdict is Pass if nothing is stored and the message is clear. | AC11, BUG-02, PO-7 |
| API-016 | Regression | Room 2, Check In = Check Out = D+310 (0 nights) | Rejected with a 4xx and a clear message. No booking is stored. | AC11, BUG-02 |
| API-017 | Regression | Room 2, valid guest, no `bookingdates` object | 400 with a message about the dates. A 500 is a Fail. | AC11 (H-4) |

## Validation of guest details (AC4–AC8)

All cases use room 3, D+315 to D+317, valid guest except for the field under test, and expect **no booking stored** (checked with the summary).

| ID | Suite | Field under test | Expected | AC / ticket |
|---|---|---|---|---|
| API-020 | Smoke | firstname `Al` (2) | 400. `errors` has exactly one message, and it names Firstname. A message that doesn't name the field is a Fail. | AC4, AC8, BUG-05 |
| API-021 | Regression | firstname of 19 characters | 400, with one message that names Firstname. | AC4, AC8 |
| API-022 | Regression | lastname of 31 characters | 400, with one message that names Lastname. | AC5, AC8 |
| API-023 | Regression | email `test.com` | 400, with one message that names Email. | AC6, AC8 |
| API-024 | Regression | phone `0123456789` (10) | 400, with one message that names Phone. | AC7, AC8 |
| API-025 | Regression | no `email` and no `phone` keys | 400, with messages for Email and Phone, because the AC makes them required. A 201 is a Fail: the rule exists only in the UI. | AC6, AC7 (H-5) |
| API-026 | Regression | empty body `{}` | 400 with one message per required field. A 500 is a Fail. | AC4–AC8 |
| API-027 | Regression | `roomid` 999 (room doesn't exist), otherwise valid | A 4xx saying the room doesn't exist. A 201 is a Fail. | Contract (H-6) |

Boundary values that must be **accepted** (201, deleted afterwards) are covered by API-028:
- firstname of 3 and of 18 characters;
- lastname of 30 characters;
- phone of 11 and of 21 characters.

| ID | Suite | Request | Expected | AC / ticket |
|---|---|---|---|---|
| API-028 | Regression | Five bookings for room 3, each in its own window from D+318 to D+328, each with one boundary value | 201 for each. | AC4, AC5, AC7 |

## Auth, admin reads and cleanup

The admin password is the environment variable `adminPassword`. Its type is **secret** and its value is set by the QA lead in Postman. It is empty in the repository.

| ID | Suite | Request | Expected | AC / ticket |
|---|---|---|---|---|
| API-030 | Regression | `GET /booking?roomid=1` without a token | 401 or 403. No booking data in the body. | Security |
| API-031 | Smoke | `POST /auth/login` with `admin` / `{{adminPassword}}` | 200, with a `token` cookie set. | Setup |
| API-032 | Regression | `POST /auth/login` with a wrong password | 401 or 403. No token cookie. | Security |
| API-033 | Regression | `GET /booking?roomid=1` with the token | 200. The list contains the bookings that API-010, API-013 and API-014 created, with matching dates. Their `bookingid`s are saved for cleanup. | AC1 |
| API-034 | Smoke | `DELETE /booking/{id}` with the token, for every booking this run created. If API-033 didn't run (Smoke), the ids come first from `GET /booking?roomid` for rooms 1–3, filtered to this run's dates | 202 (or 200) for each. The summary no longer lists those dates. | Cleanup |
| API-035 | Regression | `DELETE /booking/{id}` without a token | 401 or 403. The booking is still listed. | Security |
| API-036 | Regression | `GET /report/room/1` | 200. The calendar data includes API-010's dates while the booking exists, matching the summary. | AC1 |

## Layer isolation (service called directly)

These cases repeat a BFF case against the Java service, to show where a defect lives. They use `{{roomServiceUrl}}` = `http://localhost:3001` and `{{bookingServiceUrl}}` = `http://localhost:3000`.

| ID | Pairs with | Request | What it tells us |
|---|---|---|---|
| API-040 | API-003 | `GET {{roomServiceUrl}}/room/999` | If this is 404 and API-003 is 500, the 500 comes from the BFF, not the room service (CAND-14). |
| API-041 | API-011 | Duplicate `POST {{bookingServiceUrl}}/booking/` | Shows the service's own 409 body. If it's empty, the BFF's `{"error": ...}` is invented in the BFF, and BUG-01's crash comes from the UI expecting `errors`. |
| API-042 | API-020 | `POST {{bookingServiceUrl}}/booking/` with firstname `Al` | Shows that the message without a field name comes from the service's validation, not from the UI (BUG-05). |

## Suites

| Suite | Cases | Purpose |
|---|---|---|
| Smoke (7) | API-001, 002, 010, 011, 020, 031, 034 | Fast gate before the UI suite |
| Regression (24) | All the others except layer isolation | Full check of the rules |
| Layer isolation (3) | API-040 to 042 | Diagnosis; run with Regression |
