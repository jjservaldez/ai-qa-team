# API run (Regression)

Report: `runs/api/regression.json` · Started: 2026-11-29T23:41:57.896Z · Duration: 35 s

Environment: local copy of restful-booker-platform at `efe2deb8ce02db541adbf9d3a6604caf5fbdaae6`, started with `run_locally.sh` (development build). Results apply only to this copy.

| Pass | Fail | Question | Blocked | Info |
|---|---|---|---|---|
| 16 | 12 | 12 | 0 | 5 |

**Gate: RED** (green only if every case is Pass; QA lead decision 2026-11-29).

| Case | Verdict | Status | Time (ms) | Failed checks |
|---|---|---|---|---|
| API-003 GET room 999 | Fail | 500 | 15 | [Fail] no 5xx for client input<br>[Question] 404 |
| API-005 Availability, free window | Pass | 200 | 54 | — |
| API-006 Availability, A fully inside | Pass | 200 | 13 | — |
| API-007 Availability, partial overlap with A | Question | 200 | 12 | [Question] room 1 not listed (assumption based on AC10; H-2, CAND-18) |
| API-008 Availability, reversed range over A (D+302 to D+299) | Question | 200 | 14 | [Question] a 4xx, or a 200 with no rooms listed (assumption based on AC11) |
| API-012 Partial overlap (room 1, D+301-303) | Pass | 409 | 8 | — |
| API-018 Encloses A (room 1, D+299-303) | Pass | 409 | 6 | — |
| API-013 Back-to-back after A (D+302-304) | Pass | 201 | 14 | — |
| API-014 Back-to-back before A (D+298-300) | Question | 409 | 6 | [Question] 201, back-to-back allowed (assumption; H-3, PO-8) |
| API-015 Reversed dates (room 2, D+311 to D+309) | Fail | 409 | 4 | [Question] status 400 (409 is a Question, PO-7)<br>[Fail] AC8: the message names Check In or Check Out |
| API-016 Same day, 0 nights (room 2, D+313) | Fail | 409 | 14 | [Question] status 400 (409 is a Question, PO-7)<br>[Fail] AC8: the message names Check In or Check Out |
| API-017 No bookingdates (room 2) | Fail | 500 | 31130 | [Fail] no 5xx for client input<br>[Question] status 400 (409 is a Question)<br>[Fail] AC8: the message names Check In or Check Out |
| API-019a Invalid date 2026-13-45 | Fail | 400 | 9 | [Fail] AC8: the message names Check In or Check Out |
| API-019b Invalid date abc | Fail | 400 | 7 | [Fail] AC8: the message names Check In or Check Out |
| API-019c Past dates (room 2, D-10 to D-8) | Question | 201 | 28 | [Question] rejected (no AC covers past dates; CAND-08, PO-2)<br>[Question] nothing stored (no new booking in any room) |
| API-021 Firstname 19 chars | Fail | 400 | 6 | [Fail] AC8: the message names the field (firstname) |
| API-022 Lastname 31 chars | Fail | 400 | 5 | [Fail] AC8: the message names the field (lastname) |
| API-023 Email test.com | Pass | 400 | 5 | — |
| API-024 Phone 10 chars | Fail | 400 | 8 | [Fail] AC8: the message names the field (phone) |
| API-050 Firstname blank | Pass | 400 | 6 | — |
| API-051 Firstname 10,000 chars | Fail | 400 | 6 | [Fail] AC8: the message names the field (firstname) |
| API-025 No email and no phone | Fail | 201 | 6 | [Fail] AC6/AC7: rejected (email and phone are required; CAND-20)<br>[Fail] AC8: the error messages name Email and Phone<br>[Fail] nothing stored (no new booking in any room) |
| API-026 Empty body | Fail | 400 | 6 | [Fail] AC8: messages name Firstname, Lastname, Email and Phone |
| API-027 Room 999 does not exist | Question | 201 | 14 | [Question] rejected with a 4xx (assumption; H-6, CAND-21)<br>[Question] nothing stored (no new booking in any room) |
| API-052a Lastname O'Brien | Question | 201 | 15 | [Question] stored email is visible in the admin list<br>[Question] stored phone is visible in the admin list |
| API-052b Firstname José | Question | 201 | 12 | [Question] stored email is visible in the admin list<br>[Question] stored phone is visible in the admin list |
| API-053a roomid 0 | Pass | 400 | 6 | — |
| API-053b roomid "abc" | Pass | 400 | 6 | — |
| API-028a firstname 3 | Question | 201 | 15 | [Question] stored email is visible in the admin list<br>[Question] stored phone is visible in the admin list |
| API-028b firstname 18 | Question | 201 | 11 | [Question] stored email is visible in the admin list<br>[Question] stored phone is visible in the admin list |
| API-028c lastname 3 | Question | 201 | 12 | [Question] stored email is visible in the admin list<br>[Question] stored phone is visible in the admin list |
| API-028d lastname 30 | Question | 201 | 13 | [Question] stored email is visible in the admin list<br>[Question] stored phone is visible in the admin list |
| API-028e phone 21 | Question | 201 | 16 | [Question] stored email is visible in the admin list<br>[Question] stored phone is visible in the admin list |
| API-030 Admin list without token | Pass | 401 | 5 | — |
| API-032 Login with wrong password | Pass | 401 | 7 | — |
| API-033 Admin list with token (room 1) | Pass | 200 | 11 | — |
| API-054a GET booking A without token | Pass | 403 | 7 | — |
| API-054b PUT booking A without token | Pass | 403 | 7 | — |
| API-035 DELETE booking A without token | Pass | 403 | 5 | — |
| API-036 Report for room 1 | Pass | 200 | 245 | — |
| API-040 Room service: GET room 999 | Info | 500 | 22 | — |
| API-041a Booking service: first POST (room 2, D+394-396) | Info | 201 | 15 | — |
| API-041b Booking service: duplicate POST, then delete | Info | 409 | 1 | — |
| API-042 Booking service: firstname Al (room 3, D+398-399) | Info | 400 | 2 | — |
| API-043 Booking service: no bookingdates (room 2) | Info | 500 | 7 | — |

## Setup and cleanup

| Step | Result | Failed checks |
|---|---|---|
| S1 Start run: date, password check | OK | — |
| API-031 Login | OK | — |
| S2 Rooms 1-3 exist | OK | — |
| S3 Cleanup by query (before) | OK | — |
| R00 Create anchor A (room 1, D+300-302) | Problem | [Question] stored email is visible in the admin list<br>[Question] stored phone is visible in the admin list |
| R01 Anchor A is the only booking in room 1 | OK | — |
| C1 Cleanup by query (after) | OK | — |
| C2 Nothing left in the window | OK | — |
