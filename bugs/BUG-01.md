# BUG-01 · Booking panel crashes when the server rejects a booking

| Field | Value |
|---|---|
| Jira | [SM-4](https://joseserna-qa.atlassian.net/browse/SM-4) (created 2026-12-01 from `bugs/jira/BUG-01.draft-v3.md`, approved by the QA lead) |
| Severity | High |
| Priority | High |
| Component | Room page → "Book This Room" panel |
| Environment | https://automationintesting.online · Google Chrome on macOS |
| Reproducibility | Always (3 different paths, see below) |
| Related AC | AC10 (already-booked dates), AC11 (Check Out after Check In) |
| Found by | Exploratory testing (paths A and B); path C from AI-generated test case v2 TC-030 |
| Date | 2026-10-17, path C on 2026-10-19 |

## Summary

When the booking request is rejected (dates already taken, or an invalid date range), the app doesn't show a message. The browser shows "This page couldn't load". After reloading, the URL loses the dates and the booking panel shows a loading spinner indefinitely. The user gets no explanation and can't continue from that page.

## Steps to reproduce

**Path A: dates already booked**
1. Open `https://automationintesting.online/reservation/3?checkin=2026-10-17&checkout=2026-10-18` (Suite).
2. Click "Reserve Now", enter valid data (Firstname `John`, Lastname `Doe`, Email `test@test.com`, Phone `12312322222`), click "Reserve Now". Result: "Booking Confirmed".
3. Open the same URL again right away.
4. Click "Reserve Now", enter valid data, click "Reserve Now".

**Path B: Check Out before Check In**
1. On the home page, set Check In `17/10/2026` and Check Out `02/10/2026`, click "Check Availability".
2. Click "Book now" on the Double room.
3. Click "Reserve Now", enter valid data, click "Reserve Now".

**Path C: Check Out equal to Check In**
1. On the home page, set Check In and Check Out to `22/10/2026`, click "Check Availability".
2. Click "Book now" on the Double room.
3. Click "Reserve Now", enter valid data, click "Reserve Now".

**Note on dates (QA lead, 2026-11-30):** the dates in paths A to C are the dates of the October runs. To reproduce today, use dates in the future; past dates may be rejected for another reason (see PO-2).

## Expected result

The booking is not created. A clear message explains why (for example "These dates are not available" or "Check Out must be after Check In"). The page stays usable so the user can choose other dates.

## Actual result

- The browser shows "This page couldn't load" with Reload / Back.
- After Reload, the URL is `/reservation/{roomId}` without the date parameters, and the "Book This Room" panel shows a spinner that never finishes.
- No message explains what happened.

## Evidence

| Path | Screenshot |
|---|---|
| A: second booking of the same Suite dates | ![Crash after rebooking](evidence/BUG-01-a-crash.jpg) |
| A: after reload, URL without dates and panel stuck loading | ![Spinner](evidence/BUG-01-a-spinner.jpg) |
| B: Check Out before Check In | ![Crash reversed dates](evidence/BUG-01-b-crash.jpg) |
| C: same-day booking | ![Crash same day](evidence/BUG-01-c-crash.jpg) |

## Notes

- Likely cause (hypothesis, not confirmed): the backend correctly rejects the booking, but the frontend doesn't handle the error response.
- Path B and C also show a wrong price before submitting (see BUG-02).
- Not caused by the demo's data reset: path A was repeated immediately after a confirmed booking.

## Re-test on the local copy (2026-11-25 and 2026-11-26)

**Environment:** Local copy of restful-booker-platform, commit `efe2deb` (2026-10-23), http://localhost:3003 · Claude desktop browser pane, 1280×900 · executed by the agent, re-checks 2026-11-26
**Result:** reproduced in 6 cases: TC-031 (exact overlap), TC-032 (partial overlap), TC-033 (two tabs), TC-034 (double click), TC-036 (same day), TC-048 (reversed dates). **Reproducibility: 6/6 paths.**

**Evidence (network + console, E2):**
- Every path: `POST /api/booking` → **409**, body `{"error":"Failed to create booking"}` (captured on 2026-11-26 for TC-033, TC-036 and TC-048; status also seen in the network log for TC-031 and TC-034).
- Console: `Uncaught TypeError: Cannot read properties of undefined (reading 'length') at BookingForm`.
- Then the page is replaced by "This page couldn't load".

**Cause (no longer only a hypothesis):** the frontend reads `.length` from the error response as if it were a list of validation errors. This response has a single `error` string, so the render throws. The server does its job: no extra or double booking was stored in any path, confirmed through `/api/report/room/{id}`.

**Worst path (TC-034, see CAND-15):** on a double click, the first POST returns 201 and the booking is created. The second returns 409 and the page crashes. The user sees an error after a booking that worked.

**Note for the developers:** the server answers **409 Conflict** to invalid date ranges as well, not only to taken dates. 400 would describe a validation error better.

## API evidence (local copy, 2026-11-29)

From the API suite (`runs/api/`, cases in `api/test-cases.md`):
- **The business rule works.** A duplicate booking (API-011) and overlapping bookings (API-012, API-018) are rejected with 409, and nothing is stored. Twenty rounds of two simultaneous requests are planned for the next run (API-055); the first single round stored exactly one booking.
- **The contract between layers is what breaks.** The booking service answers 409 with an **empty body** (API-041b, service called directly). The BFF then makes up `{"error":"Failed to create booking"}`. Validation errors, on the other hand, come back as `{"errors":[...]}`, which is the shape the booking form reads. So on a 409 the form reads `errors.length` on `undefined` and crashes.
- **Other ways in:** the same 409 body comes back for reversed dates and 0 nights (API-015, API-016; see PO-7) and for back-to-back stays that end on another stay's Check In day (API-014; see PO-8). CAND-18 adds another route, because availability offers rooms that are already partly booked.
