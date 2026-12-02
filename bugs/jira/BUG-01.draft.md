# Jira draft: BUG-01

Duplicate check (2026-11-30, project `SM` on joseserna-qa.atlassian.net): `project = SM AND (text ~ "BUG-01" OR summary ~ "crash" OR summary ~ "booking panel" OR text ~ "couldn't load")` returned no issues. Project `SM` currently has no issues.

## 1. Fields

| Field | Value |
|---|---|
| Issue type | Bug |
| Summary | [BUG-01] Booking panel crashes when the server rejects a booking |
| Priority | High (stated in the file) |
| Labels | `severity-high`, `needs-po-decision`, `env-demo`, `env-local`, `env-local-api` |

## 2. Description

### Summary
When the booking request is rejected (dates already taken, or an invalid date range), the app doesn't show a message. The browser shows "This page couldn't load". After reloading, the URL loses the dates and the booking panel shows a loading spinner indefinitely. The user gets no explanation and can't continue from that page.

### Environment(s)
- **Demo:** https://automationintesting.online · Google Chrome on macOS · 2026-10-17 (paths A and B), 2026-10-19 (path C).
- **Local:** local copy of restful-booker-platform, commit `efe2deb` (2026-10-23), http://localhost:3003 · Claude desktop browser pane, 1280×900 · executed by the agent on 2026-11-25, re-checks 2026-11-26.
- **Local API:** the same local copy, tested through its API layer (API suite, `runs/api/`) · 2026-11-29.

### Steps to reproduce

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

Re-test on the local copy: reproduced in 6 cases: TC-031 (exact overlap), TC-032 (partial overlap), TC-033 (two tabs), TC-034 (double click), TC-036 (same day), TC-048 (reversed dates). **Reproducibility: 6/6 paths.**

### Expected result
The booking is not created. A clear message explains why (for example "These dates are not available" or "Check Out must be after Check In"). The page stays usable so the user can choose other dates.

*Rests on:* AC10 (already-booked dates) and AC11 (Check Out after Check In), as listed under "Related AC" in the source file. Open PO question on the status code: PO-7.

### Actual result
- The browser shows "This page couldn't load" with Reload / Back.
- After Reload, the URL is `/reservation/{roomId}` without the date parameters, and the "Book This Room" panel shows a spinner that never finishes.
- No message explains what happened.

Local copy (network + console):
- Every path: `POST /api/booking` → **409**, body `{"error":"Failed to create booking"}` (captured on 2026-11-26 for TC-033, TC-036 and TC-048; status also seen in the network log for TC-031 and TC-034).
- Console: `Uncaught TypeError: Cannot read properties of undefined (reading 'length') at BookingForm`.
- Then the page is replaced by "This page couldn't load".

Worst path (TC-034, see CAND-15): on a double click, the first POST returns 201 and the booking is created. The second returns 409 and the page crashes. The user sees an error after a booking that worked.

### Evidence
- [bugs/evidence/BUG-01-a-crash.jpg](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/BUG-01-a-crash.jpg): path A, "This page couldn't load" on `/reservation/3?checkin=2026-10-17&checkout=2026-10-18`.
- [bugs/evidence/BUG-01-a-spinner.jpg](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/BUG-01-a-spinner.jpg): path A after Reload, URL `/reservation/3` without dates, booking panel showing a spinner.
- [bugs/evidence/BUG-01-b-crash.jpg](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/BUG-01-b-crash.jpg): path B, "This page couldn't load" on `/reservation/2?checkin=2026-10-17&checkout=2026-10-02`.
- [bugs/evidence/BUG-01-c-crash.jpg](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/BUG-01-c-crash.jpg): path C, "This page couldn't load" on `/reservation/2?checkin=2026-10-22&checkout=2026-10-22`.
- [api/test-cases.md](https://github.com/jjservaldez/ai-qa-team/blob/main/api/test-cases.md): the API cases the source file cites (API-011, 012, 014, 015, 016, 018, 041, 055).
- [runs/api/](https://github.com/jjservaldez/ai-qa-team/tree/main/runs/api): the API suite runs the source file cites (folder; the file names no single run file).

### Cause
Status in the source file: **confirmed by network + console evidence** on the local copy (2026-11-26), and explained further by the API suite (2026-11-29). The October note called it a hypothesis; the re-test section says it is "no longer only a hypothesis".

- The frontend reads `.length` from the error response as if it were a list of validation errors. This response has a single `error` string, so the render throws. The server does its job: no extra or double booking was stored in any path, confirmed through `/api/report/room/{id}`.
- From the API suite: the business rule works. A duplicate booking (API-011) and overlapping bookings (API-012, API-018) are rejected with 409, and nothing is stored. The contract between layers is what breaks: the booking service answers 409 with an **empty body** (API-041b, service called directly). The BFF then makes up `{"error":"Failed to create booking"}`. Validation errors come back as `{"errors":[...]}`, which is the shape the booking form reads. So on a 409 the form reads `errors.length` on `undefined` and crashes.
- Note for the developers: the server answers **409 Conflict** to invalid date ranges as well, not only to taken dates. 400 would describe a validation error better (open question PO-7).

### Related
- Bugs and candidates: BUG-02 (wrong price on paths B and C), CAND-15 (double click), CAND-18 (availability offers rooms that are already partly booked: another route to this crash).
- PO questions: PO-7 (409 vs 400 for invalid date ranges), PO-8 (back-to-back stays; API-014 gets the same 409 body).
- UI test cases: v2 TC-030 (origin of path C), TC-031, TC-032, TC-033, TC-034, TC-036, TC-048.
- API test cases: API-011, API-012, API-014, API-015, API-016, API-018, API-041b, API-055 (planned: twenty rounds of two simultaneous requests; the first single round stored exactly one booking).

### Source
[bugs/BUG-01.md](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/BUG-01.md). The repository file is the source of truth; this ticket mirrors it.

## 3. Differences from the source
- The source has no single "Steps to reproduce" for the local re-test; the draft lists the six local cases by ID only, as the file does, without their individual steps.
- The local re-test evidence (network log, console) is described in the file but not linked to any file, so no evidence link is given for it. The `runs/api/` folder is linked as a folder because the file names no single run file.
- The file's note "Not caused by the demo's data reset: path A was repeated immediately after a confirmed booking." is left out of the description.
- The draft combines the October hypothesis and the later confirmed cause into one Cause section, keeping the file's own wording of each status.
- The source maps AC10/AC11 to the bug as a whole, not per path; the draft does the same.
