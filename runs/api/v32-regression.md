# API run (Regression)

Report: `runs/api/regression.json` · Started: 2026-11-30T00:04:21.518Z · Duration: 34 s

Environment: local copy of restful-booker-platform at `efe2deb8ce02db541adbf9d3a6604caf5fbdaae6`, started with `run_locally.sh` (development build). Results apply only to this copy.

| Pass | Fail | Question | Blocked | Info |
|---|---|---|---|---|
| 24 | 12 | 7 | 0 | 5 |

**Gate: RED** (green only if every case is Pass; QA lead decision 2026-11-29).

| Case | Verdict | Ticket | Status | Time (ms) | Failed checks |
|---|---|---|---|---|---|
| API-003 GET room 999 | Fail | CAND-14 | 500 | 16 | [Fail] no 5xx for client input<br>[Question] 404 |
| API-005 Availability, free window | Pass | — | 200 | 17 | — |
| API-006 Availability, A fully inside | Pass | — | 200 | 15 | — |
| API-007 Availability, partial overlap with A | Question | CAND-18 | 200 | 11 | [Question] room 1 not listed (assumption based on AC10; H-2, CAND-18) |
| API-009 Availability, overlap with the start of A | Question | CAND-18 | 200 | 18 | [Question] room 1 not listed (assumption based on AC10; H-2, CAND-18) |
| API-008 Availability, reversed range over A (D+302 to D+299) | Question | BACKLOG #2 · BUG-02 | 200 | 11 | [Question] a 4xx, or a 200 with no rooms listed (assumption based on AC11) |
| API-012 Partial overlap (room 1, D+301-303) | Pass | — | 409 | 5 | — |
| API-018 Encloses A (room 1, D+299-303) | Pass | — | 409 | 5 | — |
| API-013 Back-to-back after A (D+302-304) | Pass | — | 201 | 13 | — |
| API-014 Back-to-back before A (D+298-300) | Question | PO-8 | 409 | 4 | [Question] 201, back-to-back allowed (assumption; H-3, PO-8) |
| API-015 Reversed dates (room 2, D+311 to D+309) | Fail | BUG-02 · PO-7 · BUG-05 | 409 | 5 | [Question] status 400 (409 is a Question, PO-7)<br>[Fail] AC8: exactly one message<br>[Fail] AC8: the message names Check In or Check Out |
| API-016 Same day, 0 nights (room 2, D+313) | Fail | BUG-02 · PO-7 · BUG-05 | 409 | 4 | [Question] status 400 (409 is a Question, PO-7)<br>[Fail] AC8: exactly one message<br>[Fail] AC8: the message names Check In or Check Out |
| API-017 No bookingdates (room 2) | Fail | CAND-19 · BUG-05 | 500 | 31211 | [Fail] no 5xx for client input<br>[Question] status 400 (409 is a Question)<br>[Fail] AC8: the message names Check In or Check Out |
| API-019a Invalid date 2026-13-45 | Fail | BUG-05 | 400 | 10 | [Fail] AC8: the message names Check In or Check Out |
| API-019b Invalid date abc | Fail | BUG-05 | 400 | 5 | [Fail] AC8: the message names Check In or Check Out |
| API-019c Past dates (room 2, D-10 to D-8) | Question | CAND-08 · PO-2 | 201 | 37 | [Question] rejected (no AC covers past dates; CAND-08, PO-2)<br>[Question] nothing stored (no new booking in any room) |
| API-021 Firstname 19 chars | Fail | BUG-05 | 400 | 6 | [Fail] AC8: the message names the field (firstname) |
| API-022 Lastname 31 chars | Fail | BUG-05 | 400 | 7 | [Fail] AC8: the message names the field (lastname) |
| API-023 Email test.com | Pass | BUG-05 (format message accepted as naming the field) | 400 | 6 | — |
| API-024 Phone 10 chars | Fail | BUG-05 | 400 | 13 | [Fail] AC8: the message names the field (phone) |
| API-050 Firstname blank | Pass | — | 400 | 5 | — |
| API-051 Firstname 10,000 chars | Fail | BUG-05 | 400 | 6 | [Fail] AC8: the message names the field (firstname) |
| API-025 No email and no phone | Fail | CAND-20 | 201 | 4 | [Fail] AC6/AC7: rejected (email and phone are required; CAND-20)<br>[Fail] AC8: the error messages name Email and Phone<br>[Fail] nothing stored (no new booking in any room) |
| API-026 Empty body | Fail | CAND-20 · BUG-05 | 400 | 5 | [Fail] AC8: messages name Firstname, Lastname, Email and Phone |
| API-027 Room 999 does not exist | Question | CAND-21 | 201 | 10 | [Question] rejected with a 4xx (assumption; H-6, CAND-21)<br>[Question] nothing stored (no new booking in any room) |
| API-052a Lastname O'Brien | Pass | — | 201 | 11 | — |
| API-052b Firstname José | Pass | — | 201 | 10 | — |
| API-053a roomid 0 | Pass | — | 400 | 11 | — |
| API-053b roomid "abc" | Pass | — | 400 | 5 | — |
| API-028a firstname 3 | Pass | — | 201 | 10 | — |
| API-028b firstname 18 | Pass | — | 201 | 10 | — |
| API-028c lastname 3 | Pass | — | 201 | 10 | — |
| API-028d lastname 30 | Pass | — | 201 | 10 | — |
| API-028e phone 21 | Pass | — | 201 | 10 | — |
| API-030 Admin list without token | Pass | — | 401 | 4 | — |
| API-032 Login with wrong password | Pass | — | 401 | 6 | — |
| API-033 Admin list with token (room 1) | Pass | — | 200 | 8 | — |
| API-054a GET booking A without token | Pass | — | 403 | 5 | — |
| API-054b PUT booking A without token | Pass | — | 403 | 5 | — |
| API-035 DELETE booking A without token | Pass | — | 403 | 6 | — |
| API-056 Contact details reach the admin inbox | Pass | PO-9 | 201 | 11 | — |
| API-057 Admin inbox list without token | Question | CAND-22 | 200 | 6 | [Question] 401 or 403 (assumption: the admin inbox is private; H-7) |
| API-036 Report for room 1 | Pass | — | 200 | 36 | — |
| API-040 Room service: GET room 999 | Info | — | 500 | 19 | — |
| API-041a Booking service: first POST (room 1, D+384-386) | Info | — | 201 | 10 | — |
| API-041b Booking service: duplicate POST, then delete | Info | — | 409 | 2 | — |
| API-042 Booking service: firstname Al (room 3, D+398-399) | Info | — | 400 | 2 | — |
| API-043 Booking service: no bookingdates (room 2) | Info | — | 500 | 5 | — |

## Setup and cleanup

| Step | Result | Failed checks |
|---|---|---|
| S1 Start run: date, password check | OK | — |
| API-031 Login | OK | — |
| S2 Rooms 1-3 exist | OK | — |
| S3 Cleanup by query (before) | OK | — |
| S4 Record the inbox baseline | OK | — |
| R00 Create anchor A (room 1, D+300-302) | OK | — |
| R01 Anchor A is the only booking in room 1 | OK | — |
| C1 Cleanup by query (after) | OK | — |
| C2 Nothing left in the window | OK | — |
