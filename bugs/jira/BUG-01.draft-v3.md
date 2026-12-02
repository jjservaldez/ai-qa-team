# Jira draft: BUG-01 (draft v3)

> Before creating: the lead confirms that the bug file and every linked file are on `main` on GitHub.

**Duplicate search** (site `joseserna-qa.atlassian.net`, run 2026-12-01 23:22 CST, UTC-06:00):

| JQL | Result |
|---|---|
| `project = SM AND text ~ "BUG-01"` | 0 issues |
| `project = SM AND (summary ~ "crash" OR text ~ "couldn't load" OR summary ~ "booking panel")` | 0 issues |
| `project = SM ORDER BY created DESC` (unfiltered) | 0 issues |

**Assessment:** none found, search inconclusive: project SM returned 0 issues (empty or not visible). The lead re-runs the exact-ID search just before creating the ticket.

---

## Fields

| Field | Value |
|---|---|
| Issue type | Bug |
| Summary | [Booking - UI] Booking panel crashes when the server rejects a booking (BUG-01) |
| Priority | High |
| Labels | `severity-high`, `env-demo`, `env-local` |
| Component | Room page → "Book This Room" panel |

---

## Description

### Summary

When the booking request is rejected (dates already taken, or an invalid date range), the app doesn't show a message. The browser shows "This page couldn't load". After reloading, the URL loses the dates and the booking panel shows a loading spinner indefinitely. The user gets no explanation and can't continue from that page.

### Status and reproducibility

- **Where it reproduces today:** the demo (https://automationintesting.online) has been down since 2026-11-23; the bug reproduces on the local copy, http://localhost:3003.
- **Status (bugs/README.md, 2026-11-26):** Reproduced on local, 6 paths. Cause confirmed by network + console evidence.
- **Reproducibility (bug file):**
  - Demo, 2026-10-17 (path C on 2026-10-19): Always (3 different paths, see below).
  - Local copy, 2026-11-25 and 2026-11-26: reproduced in 6 cases: TC-031 (exact overlap), TC-032 (partial overlap), TC-033 (two tabs), TC-034 (double click), TC-036 (same day), TC-048 (reversed dates). **Reproducibility: 6/6 paths.**

### Environment(s)

- **Demo:** https://automationintesting.online · Google Chrome on macOS · 2026-10-17, path C on 2026-10-19. Down since 2026-11-23 (README).
- **Local copy:** Local copy of restful-booker-platform, commit `efe2deb` (2026-10-23), http://localhost:3003 · Claude desktop browser pane, 1280×900 · executed by the agent, re-checks 2026-11-26. Upstream repo: https://github.com/mwinteringham/restful-booker-platform at commit `efe2deb`.
- **Local API (explains the cause only; the failure itself is seen in the browser):** the same copy, tested through its API layer with Postman/Newman on 2026-11-29 (`runs/api/`) (README).

### Steps to reproduce

**Note on dates (QA lead, 2026-11-30):** the dates in paths A to C are the dates of the October runs. To reproduce today, use dates in the future; past dates may be rejected for another reason (see PO-2).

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

Note: Path B and C also show a wrong price before submitting (see BUG-02).

**Re-test cases (from `test-suite/execution-copy.csv`)**

The steps below use the demo URL (https://automationintesting.online); the 2026-11-25/26 re-test ran them on http://localhost:3003. Steps are kept word for word.

#### TC-031: Booking the exact same dates again is rejected
- **Preconditions:** A Single booking exists for 2027-02-08 to 2027-02-10 (create it via https://automationintesting.online/reservation/1?checkin=2027-02-08&checkout=2027-02-10 with valid data).
- **Steps:**
  1. Open https://automationintesting.online.
  2. Set Check In 08/02/2027, Check Out 10/02/2027; click "Check Availability".
  3. Check "Our Rooms".
  4. Open in the address bar: https://automationintesting.online/reservation/1?checkin=2027-02-08&checkout=2027-02-10.
  5. Click "Reserve Now", type the test data, click "Reserve Now".
  6. Check the panel.
- **Test data:** Firstname: Lucia / Lastname: Ramirez / Email: lucia.ramirez@example.com / Phone: +523398765432
- **Expected result:** Step 3: The Single card is not listed. Step 6: No "Booking Confirmed". A clear message says the dates are not available. No error page; form still usable; Price Summary £200, £25, £15, Total £240.
- **Notes (CSV):** Booked dates are not marked on the calendar (known UI behavior), so the error message is the only signal. Exact text assumed.

#### TC-032: Partially overlapping dates are rejected
- **Preconditions:** A Single booking exists for 2027-02-15 to 2027-02-17.
- **Steps:**
  1. Open in the address bar: https://automationintesting.online/reservation/1?checkin=2027-02-16&checkout=2027-02-18.
  2. Click "Reserve Now", type the test data, click "Reserve Now".
  3. Check the panel.
- **Test data:** Firstname: Lucia / Lastname: Ramirez / Email: lucia.ramirez@example.com / Phone: +523398765432
- **Expected result:** No "Booking Confirmed". Clear message that the dates are not available. No error page; form still usable; Price Summary £100 × 2 nights = £200, £25, £15, Total £240.

#### TC-033: Two tabs booking the same room and dates: only the first succeeds
- **Preconditions:** Suite free for 2027-03-01 to 2027-03-03.
- **Steps:**
  1. In tab A open https://automationintesting.online/reservation/3?checkin=2027-03-01&checkout=2027-03-03.
  2. In tab B open the same URL.
  3. In both tabs click "Reserve Now" and type the data for that tab.
  4. In tab A click "Reserve Now".
  5. In tab B (without refreshing) click "Reserve Now".
  6. Check both panels.
- **Test data:** Tab A: Maria / Gonzalez / maria.gonzalez@example.com / +523312345678 · Tab B: Lucia / Ramirez / lucia.ramirez@example.com / +523398765432
- **Expected result:** Tab A: "Booking Confirmed" with 2027-03-01 - 2027-03-03. Tab B: no "Booking Confirmed"; clear message that the dates are not available; no error page; Price Summary £225 × 2 nights = £450, £25, £15, Total £490.

#### TC-034: Double-clicking the submit button creates only one booking
- **Preconditions:** Double free for 2027-03-08 to 2027-03-10.
- **Steps:**
  1. Open https://automationintesting.online/reservation/2?checkin=2027-03-08&checkout=2027-03-10.
  2. Click "Reserve Now"; type the test data.
  3. Double-click "Reserve Now" quickly.
  4. Check the panel.
- **Test data:** Firstname: Maria / Lastname: Gonzalez / Email: maria.gonzalez@example.com / Phone: +523312345678
- **Expected result:** One "Booking Confirmed" panel with 2027-03-08 - 2027-03-10. No "dates not available" error shown after the confirmation, no error page.
- **Notes (CSV):** Counting stored bookings needs Admin (no credentials). An "already booked" error after the double click suggests two requests were sent.

#### TC-036: Same-day Check In and Check Out (0 nights)
- **Preconditions:** Browser open.
- **Steps:**
  1. Open https://automationintesting.online.
  2. Set the test data dates; click "Check Availability".
  3. Check for a message.
  4. If possible, on the Single card click "Book now", check the Price Summary, click "Reserve Now", type valid data, click "Reserve Now".
- **Test data:** Check In: 17/03/2027 / Check Out: 17/03/2027 / Firstname: Maria / Lastname: Gonzalez / Email: maria.gonzalez@example.com / Phone: +523312345678
- **Expected result:** Step 3: A clear message says Check Out must be after Check In, or the date picker prevents the selection. Step 4 (if a room page opens): Price Summary does not show "0 nights" or a total made only of fees (£40). Submitting does not reach "Booking Confirmed" and does not show an error page; a clear message explains why.

#### TC-048: Reversed dates via URL tampering
- **Preconditions:** Browser open.
- **Steps:**
  1. Open in the address bar: https://automationintesting.online/reservation/1?checkin=2027-03-22&checkout=2027-03-20
  2. Check the Price Summary.
  3. Click "Reserve Now", type the test data, click "Reserve Now".
  4. Check the panel.
- **Test data:** Firstname: Maria / Lastname: Gonzalez / Email: maria.gonzalez@example.com / Phone: +523312345678
- **Expected result:** Step 2: Price Summary does not show negative nights (for example "-2 nights") or negative/zero-night totals presented as payable. Step 4: No "Booking Confirmed"; a clear message says Check Out must be after Check In; no error page; form usable.

### Expected result

The booking is not created. A clear message explains why (for example "These dates are not available" or "Check Out must be after Check In"). The page stays usable so the user can choose other dates.

Rests on: **AC10** (already-booked dates) and **AC11** (Check Out after Check In), per the bug file's Related AC row.

### Actual result

Demo (October):
- The browser shows "This page couldn't load" with Reload / Back.
- After Reload, the URL is `/reservation/{roomId}` without the date parameters, and the "Book This Room" panel shows a spinner that never finishes.
- No message explains what happened.

Local copy (re-test 2026-11-25 and 2026-11-26, network + console, E2):
- Every path: `POST /api/booking` → **409**, body `{"error":"Failed to create booking"}` (captured on 2026-11-26 for TC-033, TC-036 and TC-048; status also seen in the network log for TC-031 and TC-034).
- Console: `Uncaught TypeError: Cannot read properties of undefined (reading 'length') at BookingForm`.
- Then the page is replaced by "This page couldn't load".

**Worst path (TC-034, see CAND-15):** on a double click, the first POST returns 201 and the booking is created. The second returns 409 and the page crashes. The user sees an error after a booking that worked.

### Evidence

- [BUG-01-a-crash.jpg](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/BUG-01-a-crash.jpg): A: second booking of the same Suite dates
- [BUG-01-a-spinner.jpg](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/BUG-01-a-spinner.jpg): A: after reload, URL without dates and panel stuck loading
- [BUG-01-b-crash.jpg](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/BUG-01-b-crash.jpg): B: Check Out before Check In
- [BUG-01-c-crash.jpg](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/BUG-01-c-crash.jpg): C: same-day booking

File evidence exists for the **demo** only (the four screenshots above). The **local copy** re-test (2026-11-25/26) and the **local API** run (2026-11-29) have text-only evidence in the bug file (network status, response body and console error quoted above; API case results in the Cause section). The bug file refers to the API suite folder [`runs/api/`](https://github.com/jjservaldez/ai-qa-team/blob/main/runs/api/) and the cases in [`api/test-cases.md`](https://github.com/jjservaldez/ai-qa-team/blob/main/api/test-cases.md), but links no individual run file.

### Cause

Newest statement (API evidence, local copy, 2026-11-29; the file gives it no status label):

> - **The business rule works.** A duplicate booking (API-011) and overlapping bookings (API-012, API-018) are rejected with 409, and nothing is stored. Twenty rounds of two simultaneous requests are planned for the next run (API-055); the first single round stored exactly one booking.
> - **The contract between layers is what breaks.** The booking service answers 409 with an **empty body** (API-041b, service called directly). The BFF then makes up `{"error":"Failed to create booking"}`. Validation errors, on the other hand, come back as `{"errors":[...]}`, which is the shape the booking form reads. So on a 409 the form reads `errors.length` on `undefined` and crashes.

Earlier statements (superseded by the one above):
- 2026-11-25/26, **"Cause (no longer only a hypothesis)"**: "the frontend reads `.length` from the error response as if it were a list of validation errors. This response has a single `error` string, so the render throws. The server does its job: no extra or double booking was stored in any path, confirmed through `/api/report/room/{id}`."
- 2026-10 (demo): "Likely cause (hypothesis, not confirmed): the backend correctly rejects the booking, but the frontend doesn't handle the error response."

**Note for the developers (bug file):** the server answers **409 Conflict** to invalid date ranges as well, not only to taken dates. 400 would describe a validation error better. (Open PO question: PO-7.)

### Other ways in

- The same 409 body comes back for reversed dates and 0 nights (API-015, API-016; see PO-7) and for back-to-back stays that end on another stay's Check In day (API-014; see PO-8).
- CAND-18 adds another route, because availability offers rooms that are already partly booked.

### Related

- Bugs: BUG-02 (Path B and C also show a wrong price before submitting)
- Candidates: CAND-15 (double-click worst path), CAND-18
- PO questions: PO-2 (past dates), PO-7 (409 vs 400 for invalid date ranges), PO-8 (back-to-back stays)
- Test cases: TC-030 (v2, source of path C), TC-031, TC-032, TC-033, TC-034, TC-036, TC-048
- API cases: API-011, API-012, API-014, API-015, API-016, API-018, API-041b, API-055
- Folders and documents: `runs/api/`, `api/test-cases.md`, `bugs/PO-DECISIONS.md`

### Source

https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/BUG-01.md. The repository file is the source of truth; this ticket mirrors it.

### Found by

Exploratory testing (paths A and B); path C from AI-generated test case v2 TC-030

---

## Differences from the source

1. **API run files not cited individually.** The bug file names only the folder `runs/api/` and `api/test-cases.md`; it links no specific run `.md` or `-cli.txt` file, so none was opened or linked. `runs/api/*.json` was not opened (rule). The lead may add a specific run report link if wanted.
2. **TC-030 steps not copied.** TC-030 is cited in the Found by row as the v2 source of path C, not as a re-test case, so its CSV steps are not included; path C is copied from the bug file.
3. **Test data formatting.** Multi-line Test Data cells from the CSV were joined on one line with " / " separators; wording unchanged. CSV "Notes" are included only for TC-031 and TC-034 (the other cited cases have empty Notes).
4. **Local copy evidence folder not linked.** `runs/evidence/2026-11-26/` exists in the repo but the bug file does not link it, so it was not opened or cited; local re-test evidence is listed as text-only.
5. **Status date.** README status is dated 2026-11-26; it does not mention the 2026-11-29 API evidence.
6. **Summary length:** 79 characters; not cut.
7. **Jira search inconclusive:** project SM returned 0 issues on an unfiltered search.

## Secrets check

Password, token, Cookie, login body: absent.
