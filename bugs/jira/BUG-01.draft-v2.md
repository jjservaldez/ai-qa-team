# Jira draft: BUG-01 (v2)

Redraft from the sources by the Reporter agent, 2026-11-30. Not created in Jira. Next step: Peer Reviewer (`reviewer/checklists/bug-report.md`), then QA lead approval.

## Duplicate search (2026-11-30 14:08, UTC-6, site joseserna-qa.atlassian.net)

| JQL | Results |
|---|---|
| `project = SM AND text ~ "BUG-01"` | 0 |
| `project = SM AND (summary ~ "crash" OR summary ~ "crashes")` | 0 |
| `project = SM AND (text ~ "\"couldn't load\"" OR text ~ "409" OR summary ~ "booking panel")` | 0 |
| `project = SM ORDER BY created DESC` (sanity check) | 0 |

**Assessment: none.** Note: the unfiltered search also returned no issues, so project SM is either empty or not visible to this account (see Differences). The lead re-runs the exact-ID search just before creating the ticket.

## Fields

| Field | Value |
|---|---|
| Issue type | Bug |
| Summary | [Booking - UI] Booking panel crashes when the server rejects a booking (BUG-01) |
| Priority | High |
| Labels | `severity-high`, `env-demo`, `env-local`, `env-local-api` |
| Component | Room page → "Book This Room" panel |

## Description

### Summary

When the booking request is rejected (dates already taken, or an invalid date range), the app doesn't show a message. The browser shows "This page couldn't load". After reloading, the URL loses the dates and the booking panel shows a loading spinner indefinitely. The user gets no explanation and can't continue from that page.

### Status and reproducibility

- **Status (bugs/README.md, 2026-11-26):** Reproduced on local, 6 paths. Cause confirmed by network + console evidence.
- **Reproducibility, demo (2026-10-17; path C on 2026-10-19):** Always (3 different paths, see below).
- **Reproducibility, local copy (2026-11-25, re-checks 2026-11-26):** reproduced in 6 cases: TC-031 (exact overlap), TC-032 (partial overlap), TC-033 (two tabs), TC-034 (double click), TC-036 (same day), TC-048 (reversed dates). **Reproducibility: 6/6 paths.**

### Environment(s)

- **Demo:** https://automationintesting.online · Google Chrome on macOS. Runs on 2026-10-17 (paths A and B) and 2026-10-19 (path C). Per bugs/README.md, the demo is down since 2026-11-23.
- **Local:** Local copy of restful-booker-platform, commit `efe2deb` (2026-10-23), http://localhost:3003 · Claude desktop browser pane, 1280×900 · executed by the agent, 2026-11-25, re-checks 2026-11-26. Upstream repo: https://github.com/mwinteringham/restful-booker-platform at commit `efe2deb`.
- **Local API:** the same copy, tested through its API layer with Postman/Newman on 2026-11-29 (`runs/api/`).

### Steps to reproduce

**Path A: dates already booked**
1. Open `https://automationintesting.online/reservation/3?checkin=2026-10-17&checkout=2026-10-18` (Suite).
2. Click "Reserve Now", enter valid data (Firstname `John`, Lastname `Doe`, Email `test@test.com`, Phone `12312322222`), click "Reserve Now". Result: "Booking Confirmed".
3. Open the same URL again right away.
4. Click "Reserve Now", enter valid data, click "Reserve Now".

Note: Not caused by the demo's data reset: path A was repeated immediately after a confirmed booking.

**Path B: Check Out before Check In**
1. On the home page, set Check In `17/10/2026` and Check Out `02/10/2026`, click "Check Availability".
2. Click "Book now" on the Double room.
3. Click "Reserve Now", enter valid data, click "Reserve Now".

**Path C: Check Out equal to Check In**
1. On the home page, set Check In and Check Out to `22/10/2026`, click "Check Availability".
2. Click "Book now" on the Double room.
3. Click "Reserve Now", enter valid data, click "Reserve Now".

**Note on dates (QA lead, 2026-11-30):** the dates in paths A to C are the dates of the October runs. To reproduce today, use dates in the future; past dates may be rejected for another reason (see PO-2).

#### Re-test cases (from `test-suite/execution-copy.csv`)

##### TC-031 · Booking the exact same dates again is rejected
- **Preconditions:** A Single booking exists for 2027-02-08 to 2027-02-10 (create it via https://automationintesting.online/reservation/1?checkin=2027-02-08&checkout=2027-02-10 with valid data).
- **Steps:**
  1. Open https://automationintesting.online.
  2. Set Check In 08/02/2027, Check Out 10/02/2027; click "Check Availability".
  3. Check "Our Rooms".
  4. Open in the address bar: https://automationintesting.online/reservation/1?checkin=2027-02-08&checkout=2027-02-10.
  5. Click "Reserve Now", type the test data, click "Reserve Now".
  6. Check the panel.
- **Test data:** Firstname: Lucia · Lastname: Ramirez · Email: lucia.ramirez@example.com · Phone: +523398765432

##### TC-032 · Partially overlapping dates are rejected
- **Preconditions:** A Single booking exists for 2027-02-15 to 2027-02-17.
- **Steps:**
  1. Open in the address bar: https://automationintesting.online/reservation/1?checkin=2027-02-16&checkout=2027-02-18.
  2. Click "Reserve Now", type the test data, click "Reserve Now".
  3. Check the panel.
- **Test data:** Firstname: Lucia · Lastname: Ramirez · Email: lucia.ramirez@example.com · Phone: +523398765432

##### TC-033 · Two tabs booking the same room and dates: only the first succeeds
- **Preconditions:** Suite free for 2027-03-01 to 2027-03-03.
- **Steps:**
  1. In tab A open https://automationintesting.online/reservation/3?checkin=2027-03-01&checkout=2027-03-03.
  2. In tab B open the same URL.
  3. In both tabs click "Reserve Now" and type the data for that tab.
  4. In tab A click "Reserve Now".
  5. In tab B (without refreshing) click "Reserve Now".
  6. Check both panels.
- **Test data:** Tab A: Maria / Gonzalez / maria.gonzalez@example.com / +523312345678 · Tab B: Lucia / Ramirez / lucia.ramirez@example.com / +523398765432

##### TC-034 · Double-clicking the submit button creates only one booking
- **Preconditions:** Double free for 2027-03-08 to 2027-03-10.
- **Steps:**
  1. Open https://automationintesting.online/reservation/2?checkin=2027-03-08&checkout=2027-03-10.
  2. Click "Reserve Now"; type the test data.
  3. Double-click "Reserve Now" quickly.
  4. Check the panel.
- **Test data:** Firstname: Maria · Lastname: Gonzalez · Email: maria.gonzalez@example.com · Phone: +523312345678
- **From the bug file (worst path, TC-034, see CAND-15):** on a double click, the first POST returns 201 and the booking is created. The second returns 409 and the page crashes. The user sees an error after a booking that worked.

##### TC-036 · Same-day Check In and Check Out (0 nights)
- **Preconditions:** Browser open.
- **Steps:**
  1. Open https://automationintesting.online.
  2. Set the test data dates; click "Check Availability".
  3. Check for a message.
  4. If possible, on the Single card click "Book now", check the Price Summary, click "Reserve Now", type valid data, click "Reserve Now".
- **Test data:** Check In: 17/03/2027 · Check Out: 17/03/2027 · Firstname: Maria · Lastname: Gonzalez · Email: maria.gonzalez@example.com · Phone: +523312345678

##### TC-048 · Reversed dates via URL tampering
- **Preconditions:** Browser open.
- **Steps:**
  1. Open in the address bar: https://automationintesting.online/reservation/1?checkin=2027-03-22&checkout=2027-03-20
  2. Check the Price Summary.
  3. Click "Reserve Now", type the test data, click "Reserve Now".
  4. Check the panel.
- **Test data:** Firstname: Maria · Lastname: Gonzalez · Email: maria.gonzalez@example.com · Phone: +523312345678

### Expected result

The booking is not created. A clear message explains why (for example "These dates are not available" or "Check Out must be after Check In"). The page stays usable so the user can choose other dates.

Rests on: **AC10** (already-booked dates) and **AC11** (Check Out after Check In), per the bug file's Related AC row.

### Actual result

- The browser shows "This page couldn't load" with Reload / Back.
- After Reload, the URL is `/reservation/{roomId}` without the date parameters, and the "Book This Room" panel shows a spinner that never finishes.
- No message explains what happened.

Local copy (network + console, from the bug file, 2026-11-26):
- Every path: `POST /api/booking` → **409**, body `{"error":"Failed to create booking"}` (captured on 2026-11-26 for TC-033, TC-036 and TC-048; status also seen in the network log for TC-031 and TC-034).
- Console: `Uncaught TypeError: Cannot read properties of undefined (reading 'length') at BookingForm`.
- Then the page is replaced by "This page couldn't load".

### Evidence

- [A: second booking of the same Suite dates](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/BUG-01-a-crash.jpg)
- [A: after reload, URL without dates and panel stuck loading](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/BUG-01-a-spinner.jpg)
- [B: Check Out before Check In](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/BUG-01-b-crash.jpg)
- [C: same-day booking](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/BUG-01-c-crash.jpg)

File evidence exists for the **demo** only (the four screenshots above). The **local** re-test (network + console) and the **local API** results are text-only in the bug file; it links no file for them.

### Cause

Newest dated statement (bug file, section "API evidence (local copy, 2026-11-29)"):

> **The contract between layers is what breaks.** The booking service answers 409 with an **empty body** (API-041b, service called directly). The BFF then makes up `{"error":"Failed to create booking"}`. Validation errors, on the other hand, come back as `{"errors":[...]}`, which is the shape the booking form reads. So on a 409 the form reads `errors.length` on `undefined` and crashes.

The same section states: "**The business rule works.** A duplicate booking (API-011) and overlapping bookings (API-012, API-018) are rejected with 409, and nothing is stored. Twenty rounds of two simultaneous requests are planned for the next run (API-055); the first single round stored exactly one booking."

Earlier statements (superseded):
- 2026-11-25/26, re-test on the local copy: "**Cause (no longer only a hypothesis):** the frontend reads `.length` from the error response as if it were a list of validation errors. This response has a single `error` string, so the render throws. The server does its job: no extra or double booking was stored in any path, confirmed through `/api/report/room/{id}`."
- 2026-10-17, original notes: "Likely cause (hypothesis, not confirmed): the backend correctly rejects the booking, but the frontend doesn't handle the error response."

Note for the developers (bug file): the server answers **409 Conflict** to invalid date ranges as well, not only to taken dates. 400 would describe a validation error better. (Open question PO-7.)

### Other ways in

- The same 409 body comes back for reversed dates and 0 nights (API-015, API-016; see PO-7) and for back-to-back stays that end on another stay's Check In day (API-014; see PO-8).
- CAND-18 adds another route, because availability offers rooms that are already partly booked.

### Related

- Bugs and candidates: BUG-02 (paths B and C also show a wrong price before submitting), CAND-15 (double click), CAND-18.
- PO questions: PO-2 (past dates), PO-7 (409 vs 400), PO-8 (back-to-back stays). See [bugs/PO-DECISIONS.md](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/PO-DECISIONS.md).
- Test cases: TC-030 (AI-generated suite v2, source of path C), TC-031, TC-032, TC-033, TC-034, TC-036, TC-048.
- API cases: API-011, API-012, API-014, API-015, API-016, API-018, API-041b, API-055, in [api/test-cases.md](https://github.com/jjservaldez/ai-qa-team/blob/main/api/test-cases.md); run results in `runs/api/`.
- Candidates list: [bugs/CANDIDATES.md](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/CANDIDATES.md).

### Source

[bugs/BUG-01.md](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/BUG-01.md). The repository file is the source of truth; this ticket mirrors it.

### Found by

Exploratory testing (paths A and B); path C from AI-generated test case v2 TC-030. Local re-test executed by the agent (2026-11-25, re-checks 2026-11-26).

## Differences from the source

- **Links not checked against GitHub.** All linked files are tracked in git locally, but `bugs/BUG-01.md` has uncommitted local changes, so the GitHub copy may not yet contain everything quoted here (for example the 2026-11-29 API section or the lead's 2026-11-30 note on dates). The folder `runs/api/` is named, not linked.
- **Jira:** every search on project SM, including the unfiltered `project = SM`, returned 0 issues. The duplicate assessment "none" holds only if SM is the right project and visible to this account; the lead should confirm before creating.
- **Test case URLs:** the steps from `test-suite/execution-copy.csv` use the demo base URL (`https://automationintesting.online`); the bug file says the re-test ran on the local copy at http://localhost:3003. Copied as written; not adapted.
- **TC rows shortened to:** Preconditions, Steps and Test Data. Columns left out: Category, AC ID, Expected Result, Priority, Suite, Notes, Source, Change from v3, Related bug. Test data reformatted from line breaks to one line (formatting only).
- **TC-030 steps not included:** it is the v2 test case behind path C, not a re-test case, and path C is already quoted word for word.
- **Cause:** the 2026-11-29 section carries no status words of its own (no "confirmed"/"hypothesis" label); it is quoted as written. The status words "no longer only a hypothesis" belong to the 2026-11-25/26 statement. Listing the earlier statements as superseded is the Reporter's ordering by date, not a statement in the file.
- **Evidence captions:** taken from the "Path" column of the bug file's Evidence table; the image alt texts ("Crash after rebooking", "Spinner", "Crash reversed dates", "Crash same day") are left out. All four screenshots were opened.
- **Not opened:** any `runs/api/*.json` file (by rule) and any other `runs/api/` file (the bug file links none). Local network/console evidence is text-only in the bug file; no local run file was opened.
- **Placement:** the bug file's "Worst path (TC-034)" paragraph is placed under TC-034, the local network/console bullets under Actual result, and the "Note for the developers" under Cause. Wording unchanged.

## Secrets check

Password, token, Cookie, login body: absent.
