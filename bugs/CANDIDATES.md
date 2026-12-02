# Candidates (CAND-08 to CAND-22)

A candidate becomes a bug once it is reproduced and the expected behavior is backed by an AC or a PO decision. Every entry says which environment it was seen in.

**Severity:** set by the QA lead on 2026-12-02 for every candidate (before that, the column held proposals; see L-38). CAND-22 was already set to High in the API triage of 2026-11-29.

- **Local:** restful-booker-platform at commit `efe2deb`, http://localhost:3003, run 2026-11-25 (re-checks 2026-11-26).
- **Local API:** the same copy, tested through its API layer with Postman/Newman on 2026-11-29 (`runs/api/`, cases in `api/test-cases.md`).
- **Demo:** https://automationintesting.online (down since 2026-11-23).

| ID | Severity (QA lead, 2026-12-02) | Summary | TCs | Seen on | Status |
|---|---|---|---|---|---|
| CAND-08 | Medium | Past dates are accepted **and booked** | TC-037, API-019c | Demo 11-23 (home only) · Local 11-25 (booking stored) · Local API 11-29 | Needs PO decision (PO-2) |
| CAND-09 | Medium | Endless spinner when the room API fails (500) | — | Demo 11-23 | Candidate |
| CAND-10 | Low | The calendar shades the check-out day as "Selected" | TC-001, 002, 011, 013, 038, 049 | Local 11-25 | Needs PO decision (PO-4) · verify on demo |
| CAND-11 | Low | Leading and trailing spaces count toward name length | TC-018 | Local 11-25 | Needs PO decision (PO-3) |
| CAND-12 | Medium | Room URL without dates: the booking panel spins forever | TC-039 | Local 11-25 | Candidate · verify on demo |
| CAND-13 | Medium | Invalid date params: the Price Summary shows £NaN | TC-040 | Local 11-25 | Candidate · linked to BUG-02 |
| CAND-14 | Medium | Room that doesn't exist: API 500 and an error page (should be 404) | TC-041, API-003, API-040 | Local 11-25 · Local API 11-29 (origin: room service) | Candidate · verify on demo |
| CAND-15 | High | The submit button isn't disabled after the first click: double POST, and an error shown after a booking that worked | TC-034 | Local 11-25 | Candidate |
| CAND-16 | Low | The booking summary says "1 nights" (wrong plural) for a 1-night stay | TC-006 | Local 11-26 | Candidate |
| CAND-17 | Medium | Moving Check In past the current Check Out leaves Check Out before Check In, with no warning | TC-053 | Local 11-26 | Candidate · linked to BUG-02 |
| CAND-18 | High | Availability lists a room that is already booked for part of the searched dates | API-007 | Local API 11-29 | Candidate · linked to BUG-01 |
| CAND-19 | Low | A booking without dates gets a 500, after 31 s | API-017 | Local API 11-29 | Candidate |
| CAND-20 | Medium | The API accepts a booking with no email and no phone | API-025, API-026 | Local API 11-29 | Candidate |
| CAND-21 | Low | The API accepts a booking for a room that doesn't exist | API-027 | Local API 11-29 | Candidate |
| CAND-22 | High | The admin inbox list can be read without logging in: guest names are exposed | API-057 | Local API 11-29 | Candidate (verdict Question: no AC; QA lead set High) |

---

## CAND-08 · Past dates are accepted and booked
- **Demo, 11-23:** the home page offers all rooms for 10/10/2026 → 12/10/2026, with no message.
- **Local, 11-25 (TC-037):** same on the home page. Submitting valid data gives "Booking Confirmed" 2026-10-10 - 2026-10-12, and the booking is stored (`/api/report/room/1`). So the backend accepts past dates too.
- **Local API, 11-29 (API-019c):** `POST /api/booking` for room 2, 2026-11-19 to 2026-11-21 (ten days before the run) → **201**, stored. The test deleted it right away.
- **Open question:** no AC covers past dates, so this is a question for the PO (PO-2).

## CAND-09 · Endless spinner when the room API fails
- **Demo, 11-23:** while `GET /api/room/{id}` returned 500, the room page spun forever and showed no message.
- **Console:** `SyntaxError: Unexpected token 'I', "Internal S"... is not valid JSON`.
- **Pattern:** the read-side twin of BUG-01, a missing error handler. See also CAND-14.

## CAND-10 · The calendar shades the check-out day
- **Local, 11-25:** the "Selected" bar always runs from check-in through check-out, including check-out. For example, 14–16 Dec shades 14, 15 and 16.
- **Seen in:** TC-001, 002, 011, 013, 038 and 049.
- **TC-015** shows a new booking can start on another booking's check-out day, so this looks like a display issue only.
- **Possible version difference:** the UI map, written from the demo, says the bar covers the nights. Verify on the demo.

![Calendar, TC-001: the bar covers 14–16 December](evidence/local-CAND-10-calendar-tc001.jpg)

## CAND-11 · Spaces count toward name length
- **Local, 11-25 (TC-018):** Firstname "  Al  " (two spaces, Al, two spaces), typed with real keystrokes → "Booking Confirmed".
- **Inconsistent rules:** the blank check trims spaces. "   " gives "Firstname should not be blank" (TC-022). The length check does not trim.

## CAND-12 · Room URL without dates leaves the booking panel spinning forever
- **Local, 11-25 (TC-039):** `/reservation/1` loads the room details.
- "Book This Room" shows a spinner for 40 s or more, with no prompt, no Price Summary and no Reserve Now.
- Every API call returned 200.

![Spinner, TC-039](evidence/local-CAND-12-spinner-tc039.jpg)

## CAND-13 · Invalid date params show £NaN
- **Local, 11-25 (TC-040):** `/reservation/1?checkin=abc&checkout=xyz` → "£100 x NaN nights", £NaN, Total £NaN, with no prompt to pick dates.
- Submitting shows "Failed to create booking" in the red box: no crash, but no explanation either.
- **Linked to BUG-02:** the dates in the URL are not validated before the price is calculated.

## CAND-14 · Room that doesn't exist returns 500 and an error page
- **Local, 11-25 (TC-041):** `/reservation/99` → `GET /api/room/99` → **500** → "This page couldn't load".
- **Expected:** 404 and a clear "room not found" message, or a redirect home.
- **Local API, 11-29:** `GET /api/room/999` → 500 (API-003), and the room service called directly, `GET :3001/room/999`, → **500** with the same Spring error body (API-040). So the 500 starts in the **room service**; the BFF only passes it on. The code reading had suggested the opposite (H-1, refuted).

## CAND-15 · The submit button isn't disabled after the first click
- **Local, 11-25 (TC-034):** a real double click on "Reserve Now" sends two POSTs.
  - The first returns **201 Created**.
  - The second returns **409**, which triggers BUG-01's crash.
- Only one booking is stored, but the user sees "This page couldn't load" after a booking that succeeded, and may book again.
- **Separate from BUG-01:** even with good error handling, the second POST shouldn't be sent.

## CAND-16 · The booking summary says "1 nights"
- **Local, 11-26 (TC-006):** for a 1-night stay (2027-01-11 to 2027-01-12, room 1), the Price Summary reads "£100 x 1 nights".
- The amounts are correct (£100, £25, £15, Total £140). Only the plural is wrong; it should read "1 night".

## CAND-17 · Check Out is left before a new Check In
- **Local, 11-26 (TC-053 re-check):** on the home page, Check Out was prefilled as 27/11/2026. After Check In was set to 15/03/2027 with the date picker, Check Out stayed at 27/11/2026, before the new Check In, with no warning.
- The "Book now" links then carried `checkin=2027-03-15&checkout=2026-11-27`.
- **Linked to BUG-02:** the same missing date-range validation, reached by changing Check In instead of Check Out.

## CAND-18 · Availability lists a room that is booked for part of the dates
- **Local API, 11-29 (API-007):** room 1 is booked D+300 to D+302 (2027-09-25 to 2027-09-27). `GET /api/room?checkin=2027-09-26&checkout=2027-09-29` → 200 and **room 1 is listed**. Booking it then gets a 409, which in the UI is BUG-01's crash.
- A search that contains the whole booking (API-006, 2027-09-24 to 2027-09-28) does hide room 1. Only partial overlaps are missed.
- **Likely cause (from the code, hypothesis H-2):** the availability query only finds bookings that lie entirely inside the searched range.
- **Expected (assumption based on AC10, verdict Question):** a room that can't be booked for the searched nights isn't offered.

## CAND-19 · A booking without dates gets a 500 after 31 s
- **Local API, 11-29 (API-017):** `POST /api/booking` with valid guest data and no `bookingdates` → **500** `{"errors":["Failed to create booking"]}` after **31.2 s**. Nothing is stored.
- Expected: a 400 with a message about the dates, at once (AC8, AC11).
- **Local API, 11-29 (v3 run, API-043):** the booking service called directly answers **500 in 7 ms**. So the error starts in the booking service, and the 31 s are added at the BFF. The BFF's fetch helper retries failed calls, which is the likely cause; the service's access log would show it.

## CAND-20 · The API accepts a booking with no email and no phone
- **Local API, 11-29 (API-025):** a booking without `email` and `phone` → **201**, stored (deleted right away by the test). With an empty body (API-026), the errors name Firstname and Lastname but not Email or Phone.
- AC6 and AC7 make both required, and the UI enforces it, but the server doesn't: anything that calls the API directly can create bookings with no way to contact the guest.

## CAND-21 · The API accepts a booking for a room that doesn't exist
- **Local API, 11-29 (API-027):** `POST /api/booking` with `roomid` 999 → **201**, stored and listed under `roomid=999` (deleted right away by the test).
- Expected (assumption, verdict Question): a 4xx saying the room doesn't exist.

## CAND-22 · The admin inbox list can be read without logging in
- **Local API, 11-29 (API-057, final run):** `GET /api/message` with no auth header → **200** and the full list: 61 messages with ids, guest names ("Maria Gonzalez", "José Gonzalez", ...), subjects and read state. The same list an admin sees.
- The code agrees: neither the BFF route nor the message service checks a token for the list. Opening a single message (with email and phone) does need the token at the BFF (not tested without it yet).
- **Expected (assumption, no AC):** the inbox is for the admin only. **Verdict:** Question, per the suite rule; severity High (QA lead), because it exposes guests' personal data to anyone.
