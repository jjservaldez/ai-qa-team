# API run (Regression)

Report: `runs/api/regression.json` · Started: 2026-11-29T22:57:00.744Z · Duration: 34 s

| Pass | Fail | Question | Blocked | Info |
|---|---|---|---|---|
| 25 | 9 | 6 | 0 | 4 |

| Case | Verdict | Status | Time (ms) | Failed checks |
|---|---|---|---|---|
| API-003 GET room 999 | Fail | 500 | 49 | [Fail] no 5xx for client input<br>[Question] 404 |
| API-005 Availability, free window | Pass | 200 | 96 | — |
| API-006 Availability, A fully inside | Pass | 200 | 12 | — |
| API-007 Availability, partial overlap with A | Fail | 200 | 9 | [Fail] room 1 not listed (assumption based on AC10; H-2) |
| API-008 Availability, reversed range | Fail | 200 | 9 | [Fail] AC11: a 4xx, or a 200 with no rooms listed |
| API-012 Partial overlap (room 1, D+301-303) | Pass | 409 | 6 | — |
| API-018 Encloses A (room 1, D+299-303) | Pass | 409 | 6 | — |
| API-013 Back-to-back after A (D+302-304) | Pass | 201 | 11 | — |
| API-014 Back-to-back before A (D+298-300) | Question | 409 | 5 | [Question] 201, back-to-back allowed (assumption; H-3) |
| API-015 Reversed dates (room 2, D+311 to D+309) | Question | 409 | 5 | [Question] status 400 (409 is logged against PO-7)<br>[Question] the message mentions Check In or Check Out |
| API-016 Same day, 0 nights (room 2, D+313) | Question | 409 | 6 | [Question] status 400 (409 is logged against PO-7)<br>[Question] the message mentions Check In or Check Out |
| API-017 No bookingdates (room 2) | Fail | 500 | 31204 | [Fail] no 5xx for client input<br>[Question] status 400 (409 is logged against PO-7)<br>[Question] the message mentions Check In or Check Out |
| API-019a Invalid date 2026-13-45 | Pass | 400 | 14 | — |
| API-019b Invalid date abc | Pass | 400 | 12 | — |
| API-019c Past dates (room 2, D-10 to D-8) | Question | 201 | 34 | [Question] rejected (no AC covers past dates; CAND-08)<br>[Question] no booking stored (past dates, CAND-08) for these nights |
| API-021 Firstname 19 chars | Fail | 400 | 9 | [Fail] AC8: the message names the field (firstname) |
| API-022 Lastname 31 chars | Fail | 400 | 7 | [Fail] AC8: the message names the field (lastname) |
| API-023 Email test.com | Pass | 400 | 8 | — |
| API-024 Phone 10 chars | Fail | 400 | 7 | [Fail] AC8: the message names the field (phone) |
| API-050 Firstname blank | Pass | 400 | 11 | — |
| API-025 No email and no phone | Fail | 201 | 7 | [Fail] AC6/AC7: rejected (email and phone are required)<br>[Fail] AC8: messages name Email and Phone<br>[Fail] no booking stored for these nights |
| API-026 Empty body | Fail | 400 | 8 | [Fail] AC8: messages name Firstname, Lastname, Email and Phone |
| API-027 Room 999 does not exist | Question | 201 | 19 | [Question] rejected with a 4xx (assumption; H-6)<br>[Question] no booking stored for room 999 for these nights |
| API-051 Firstname 10,000 chars | Pass | 400 | 8 | — |
| API-052a Lastname O'Brien | Pass | 201 | 12 | — |
| API-052b Firstname José | Pass | 201 | 14 | — |
| API-053a roomid 0 | Pass | 400 | 5 | — |
| API-053b roomid "abc" | Pass | 400 | 15 | — |
| API-028a firstname 3 | Pass | 201 | 15 | — |
| API-028b firstname 18 | Pass | 201 | 11 | — |
| API-028c lastname 3 | Pass | 201 | 12 | — |
| API-028d lastname 30 | Pass | 201 | 12 | — |
| API-028e phone 21 | Pass | 201 | 11 | — |
| API-030 Admin list without token | Pass | 401 | 4 | — |
| API-032 Login with wrong password | Pass | 401 | 7 | — |
| API-033 Admin list with token (room 1) | Question | 200 | 11 | [Question] API-013 and API-014 bookings listed |
| API-054a GET booking A without token | Pass | 403 | 16 | — |
| API-054b PUT booking A without token | Pass | 403 | 8 | — |
| API-035 DELETE booking A without token | Pass | 403 | 6 | — |
| API-036 Report for room 1 | Pass | 200 | 171 | — |
| API-040 Room service: GET room 999 | Info | 500 | 25 | — |
| API-041a Booking service: first POST (room 2, D+394-396) | Info | 201 | 11 | — |
| API-041b Booking service: duplicate POST | Info | 409 | 3 | — |
| API-042 Booking service: firstname Al (room 3, D+398-399) | Info | 400 | 6 | — |

## Setup and cleanup

| Step | Result | Failed checks |
|---|---|---|
| S1 Start run: date, password check | OK | — |
| API-031 Login | OK | — |
| S2 Rooms 1-3 exist | OK | — |
| S3 Cleanup by query (before) | OK | — |
| R00 Create anchor A (room 1, D+300-302) | OK | — |
| R01 Anchor A is the only booking in room 1 | OK | — |
| C1 Cleanup by query (after) | OK | — |
| C2 Nothing left in the window | OK | — |
