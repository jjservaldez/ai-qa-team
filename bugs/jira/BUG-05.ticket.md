# Jira ticket text: BUG-05 (draft + QA lead triage, 2026-12-02)

> Before creating: the lead confirms that the bug file and every linked file are on `main` on GitHub.

**Duplicate search** (site `joseserna-qa.atlassian.net`, 2026-12-01 23:39 -06:00)

| JQL | Result |
|---|---|
| `project = SM AND text ~ "BUG-05"` | 0 issues |
| `project = SM AND (summary ~ "validation" OR text ~ "\"size must be between\"")` | 0 issues |
| `project = SM AND text ~ "\"Failed to create booking\""` | 1 issue: SM-4, "[Booking - UI] Booking panel crashes when the server rejects a booking (BUG-01)" |
| `project = SM ORDER BY created DESC` (unfiltered) | 1 issue: SM-4 |

**Assessment:** none found. SM-4 matched only the phrase "Failed to create booking", which BUG-05 mentions as a side effect of BUG-03; SM-4 is the BUG-01 crash, a different bug.

---

## Fields

| Field | Value |
|---|---|
| Issue type | Bug |
| Summary | `[Booking - UI] Validation messages don't name the field; generic failure message (BUG-05)` |
| Priority | Medium |
| Labels | `severity-low`, `env-demo`, `env-local`, `env-local-api` |
| Component | Booking form → error box |

## Description

### Summary

Several validation messages don't say which field they refer to, and their format is inconsistent. With all fields empty, the user sees two identical "must not be empty" messages and two "size must be between…" messages without field names.

### Status and reproducibility

- **Partly reproducible today:** the field-name messages reproduce on the local copy (http://localhost:3003). The "Failed to create booking" part depends on BUG-03, which was not reproduced on the local copy (README, 2026-11-26), and the demo is down.
- **Status (bugs/README.md, 2026-11-26):** Reproduced · AC8 clarified, waiting for PO confirmation (PO-6).
- **Reproducibility:** Always (original report, 2026-10-17). Re-test on the local copy 2026-11-25 (re-checks 2026-11-26): reproduced (TC-019, 020, 023, 024, 027, 028, 029, 050). Also seen in TC-021 and TC-030, outside their oracles. API evidence on the local copy: 2026-11-29.
- **Where it reproduces today:** the demo (https://automationintesting.online) has been down since 2026-11-23; the bug reproduces on the local copy, http://localhost:3003.

### Environment(s)

- **Demo:** https://automationintesting.online · Google Chrome on macOS · 2026-10-17. README: down since 2026-11-23.
- **Local copy:** restful-booker-platform, commit `efe2deb` (2026-10-23), http://localhost:3003 · Claude desktop browser pane, 1280×900 · executed by the agent on 2026-11-25, re-checks 2026-11-26. Upstream repo: https://github.com/mwinteringham/restful-booker-platform at commit `efe2deb`.
- **Local API:** the same local copy, tested through its API layer (README: Postman/Newman, `runs/api/`) on 2026-11-29.

### Steps to reproduce

**Path 1: demo (2026-10-17)**

1. Open any room page with valid dates, for example `https://automationintesting.online/reservation/2?checkin=2026-10-17&checkout=2026-10-18`.
2. Click "Reserve Now".
3. Leave all fields empty and click "Reserve Now".
4. Separately, enter valid values except Phone `1231232222` (10 digits) and click "Reserve Now".

Note from the bug file: The wording ("size must be between…", "must not be empty") looks like default server-side validation messages passed through to the UI.

**Path 2: local copy re-test (2026-11-25)**

Result: reproduced (TC-019, 020, 023, 024, 027, 028, 029, 050). Also seen in TC-021 and TC-030, outside their oracles.

| Message shown | Names the field? |
|---|---|
| size must be between 3 and 18 | No (Firstname) |
| size must be between 3 and 30 | No (Lastname) |
| size must be between 11 and 21 | No (Phone) |
| must not be empty (×2 on an empty form) | No (Email and Phone) |
| Firstname should not be blank / Lastname should not be blank | Yes |
| must be a well-formed email address | Yes ("email") |

The test cases below use the demo URL; the 2026-11-25/26 re-test ran them on http://localhost:3003. Their steps are kept word for word. TC-021 and TC-030 are included because the bug file cites them, but their expected results do not check field names ("outside their oracles").

#### TC-019 · Firstname with 2 characters is rejected (AC4, AC8)

- **Preconditions:** Open in the address bar: https://automationintesting.online/reservation/1?checkin=2027-06-01&checkout=2027-06-03
- **Steps:**
  1. Click "Reserve Now".
  2. Type the test data.
  3. Click "Reserve Now".
  4. Check the red box above the Price Summary, the form, the Price Summary and the URL.
- **Test data:** Firstname: Al · Lastname: Gonzalez · Email: maria.gonzalez@example.com · Phone: +523312345678
- **Expected result:** No "Booking Confirmed". Red box shows exactly one bullet, about Firstname length (3–18), and the bullet names the field ("Firstname"). Form fields still shown and editable; "Reserve Now" still clickable; no error page. URL unchanged. Price Summary: £100 × 2 nights = £200, £25, £15, Total £240.
- **Notes (test suite):** Exact message text not specified (assumption). Retention of typed values assumed.

#### TC-020 · Firstname with 19 characters is rejected (AC4, AC8)

- **Preconditions:** Open in the address bar: https://automationintesting.online/reservation/1?checkin=2027-06-04&checkout=2027-06-06
- **Steps:**
  1. Click "Reserve Now".
  2. Type the test data.
  3. Click "Reserve Now".
  4. Check the red box, the form, the Price Summary and the URL.
- **Test data:** Firstname: Abcdefghijklmnopqrs (19) · Lastname: Gonzalez · Email: maria.gonzalez@example.com · Phone: +523312345678
- **Expected result:** No "Booking Confirmed". Red box shows exactly one bullet, about Firstname length (3–18), and the bullet names the field ("Firstname"). Form still usable; no error page; URL unchanged; Price Summary £200, £25, £15, Total £240.
- **Notes (test suite):** If the field blocks typing the 19th character, record it; confirm the value sent is not silently truncated.

#### TC-021 · Empty Firstname is rejected (AC4, AC8)

- **Preconditions:** Open in the address bar: https://automationintesting.online/reservation/1?checkin=2027-06-07&checkout=2027-06-09
- **Steps:**
  1. Click "Reserve Now".
  2. Leave Firstname empty; type the other values.
  3. Click "Reserve Now".
  4. Check the red box, the form and the Price Summary.
- **Test data:** Firstname: (leave empty) · Lastname: Gonzalez · Email: maria.gonzalez@example.com · Phone: +523312345678
- **Expected result:** No "Booking Confirmed". Red box shows a bullet saying Firstname is required (and no bullets for Lastname, Email or Phone). Form still usable; no error page; Price Summary £200, £25, £15, Total £240.

#### TC-023 · Lastname with 2 characters is rejected (AC5, AC8)

- **Preconditions:** Open in the address bar: https://automationintesting.online/reservation/1?checkin=2027-06-13&checkout=2027-06-15
- **Steps:**
  1. Click "Reserve Now".
  2. Type the test data.
  3. Click "Reserve Now".
  4. Check the red box, the form and the Price Summary.
- **Test data:** Firstname: Maria · Lastname: Li · Email: maria.li@example.com · Phone: +523312345678
- **Expected result:** No "Booking Confirmed". Red box shows exactly one bullet, about Lastname length (3–30), and the bullet names the field ("Lastname"). Form still usable; no error page; Price Summary £200, £25, £15, Total £240.
- **Notes (test suite):** Exact message assumed.

#### TC-024 · Lastname with 31 characters is rejected (AC5, AC8)

- **Preconditions:** Open in the address bar: https://automationintesting.online/reservation/1?checkin=2027-06-16&checkout=2027-06-18
- **Steps:**
  1. Click "Reserve Now".
  2. Type the test data.
  3. Click "Reserve Now".
  4. Check the red box, the form and the Price Summary.
- **Test data:** Firstname: Maria · Lastname: Abcdefghijklmnopqrstuvwxyzabcde (31) · Email: maria.gonzalez@example.com · Phone: +523312345678
- **Expected result:** No "Booking Confirmed". Red box shows exactly one bullet, about Lastname length (3–30), and the bullet names the field ("Lastname"). Form still usable; no error page; Price Summary £200, £25, £15, Total £240.

#### TC-027 · Phone with 10 characters is rejected (AC7, AC8)

- **Preconditions:** Open in the address bar: https://automationintesting.online/reservation/1?checkin=2027-06-25&checkout=2027-06-27
- **Steps:**
  1. Click "Reserve Now".
  2. Type the test data.
  3. Click "Reserve Now".
  4. Check the red box, the form and the Price Summary.
- **Test data:** Firstname: Maria · Lastname: Gonzalez · Email: maria.gonzalez@example.com · Phone: 0123456789 (10)
- **Expected result:** No "Booking Confirmed". Red box shows exactly one bullet about Phone length (11–21), and the bullet names the field ("Phone"). Form still usable; no error page; Price Summary £200, £25, £15, Total £240.

#### TC-028 · Phone with 22 characters is rejected (AC7, AC8)

- **Preconditions:** Open in the address bar: https://automationintesting.online/reservation/1?checkin=2027-06-28&checkout=2027-06-30
- **Steps:**
  1. Click "Reserve Now".
  2. Type the test data.
  3. Click "Reserve Now".
  4. Check the red box, the form and the Price Summary.
- **Test data:** Firstname: Maria · Lastname: Gonzalez · Email: maria.gonzalez@example.com · Phone: 0123456789012345678901 (22)
- **Expected result:** No "Booking Confirmed". Red box shows exactly one bullet about Phone length (11–21), and the bullet names the field ("Phone"). Form still usable; no error page; Price Summary £200, £25, £15, Total £240.

#### TC-029 · Submitting with all fields empty shows an error per field and creates no booking (AC4, AC5, AC6, AC7, AC8)

- **Preconditions:** Browser open.
- **Steps:**
  1. Open in the address bar: https://automationintesting.online/reservation/1?checkin=2027-07-01&checkout=2027-07-03.
  2. Click "Reserve Now".
  3. Leave all fields empty; click "Reserve Now".
  4. Check the red box, the form and the Price Summary.
  5. Click "Home" in the breadcrumb.
  6. Set the test data dates; click "Check Availability".
  7. Check "Our Rooms".
- **Test data:** Check In: 01/07/2027 · Check Out: 03/07/2027
- **Expected result:** Step 4: No "Booking Confirmed". Red box lists errors for Firstname, Lastname, Email and Phone and each message names its field; a message without a field name (for example "must not be empty") fails. Form still usable; no error page; Price Summary £200, £25, £15, Total £240.
  Step 7: The Single card is still listed (no booking was created).

#### TC-030 · Several invalid fields at once, then corrected, books successfully (AC4, AC5, AC6, AC7, AC8, AC9)

- **Preconditions:** Open in the address bar: https://automationintesting.online/reservation/1?checkin=2027-07-04&checkout=2027-07-06
- **Steps:**
  1. Click "Reserve Now".
  2. Type the invalid data set; click "Reserve Now".
  3. Check the red box and the Price Summary.
  4. Replace all four values with the valid data set; click "Reserve Now".
  5. Check the panel.
- **Test data:** Invalid: Firstname Al, Lastname Li, Email maria@, Phone 0123456789 · Valid: Firstname Maria, Lastname Gonzalez, Email maria.gonzalez@example.com, Phone +523312345678
- **Expected result:** Step 3: No "Booking Confirmed". Red box lists four errors (Firstname, Lastname, Email, Phone) together, not only the first one. Price Summary £200, £25, £15, Total £240.
  Step 5: Red box gone; "Booking Confirmed" with 2027-07-04 - 2027-07-06 (no "already booked" error, proving step 2 created nothing).

#### TC-050 · Each error message names the field it refers to (AC8)

- **Preconditions:** Open in the address bar: https://automationintesting.online/reservation/1?checkin=2027-09-20&checkout=2027-09-22
- **Steps:**
  1. Click "Reserve Now".
  2. Type the test data.
  3. Click "Reserve Now".
  4. Read each bullet in the red box.
- **Test data:** Firstname: Al · Lastname: Gonzalez · Email: maria@ · Phone: 0123456789
- **Expected result:** No "Booking Confirmed". The red box has three bullets, one each for Firstname, Email and Phone, and each bullet names its field (for example "Firstname must be between 3 and 18 characters"). No bullet for Lastname. A bullet such as "size must be between 11 and 21" with no field name fails.
- **Notes (test suite):** Exact wording not specified (assumption); naming the field is the requirement.

### Expected result

Each message names the field and the rule, for example "Phone must be between 11 and 21 characters". Messages use a consistent format.

**Rests on:** AC8 (invalid fields show error messages), as clarified by QA on 2026-11-25: "an error message is shown for each invalid field, and each message identifies the field it refers to". This is waiting for PO confirmation (PO-6). The Fail verdicts rest on the clarified AC8.

### Actual result

- Path 1 (demo, 2026-10-17), step 3 shows 7 messages: "size must be between 11 and 21", "must not be empty", "Lastname should not be blank", "Firstname should not be blank", "size must be between 3 and 30", "size must be between 3 and 18", "must not be empty".
- Path 1 (demo, 2026-10-17), step 4 shows only "size must be between 11 and 21".
- When a booking fails for other reasons (see BUG-03), the message is "Failed to create booking" with no cause.

### Evidence

- [BUG-05-errors.jpg](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/BUG-05-errors.jpg): All fields empty: 7 messages

File evidence: demo only. The local-copy re-test (2026-11-25/26) and the local API evidence (2026-11-29) are text-only in the bug file; it links no run report for them.

### Cause

Newest dated statement (API evidence, local copy, 2026-11-29):

- "**The message comes from the booking service itself, not from the UI.**"
- "**One root cause, four Fails:** the service uses the framework's default size message. One fix in the service covers API-020, 021, 022 and 024 (and API-051)."

Earlier statement (original report, 2026-10-17), superseded: "The wording ("size must be between…", "must not be empty") looks like default server-side validation messages passed through to the UI."

### Other ways in

From the bug file's API evidence (local copy, 2026-11-29):

- Through the BFF, these all come back as `size must be between ...`, without the field name: firstname of 2 or 19 characters (API-020, API-021), lastname of 31 (API-022), phone of 10 (API-024), and a firstname of 10,000 characters.
- Calling the service directly with firstname `Al` gives the same default message (API-042).
- Messages that do name the field: only the "not blank" ones ("Firstname should not be blank"). The email format message ("must be a well-formed email address") only says what kind of value it expects.

### Related

- BUG-03 (the "Failed to create booking" message)
- PO-6 (`bugs/PO-DECISIONS.md`): "Confirm AC8 as clarified by QA: 'each error message identifies the field it refers to'." (pending)
- AC8
- TC-019, TC-020, TC-021, TC-023, TC-024, TC-027, TC-028, TC-029, TC-030, TC-050
- API-020, API-021, API-022, API-024, API-042, API-051

### Source

https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/BUG-05.md

The repository file is the source of truth; this ticket mirrors it.

### Found by

Exploratory testing

---

## Differences from the source

- **Label `env-local-api`:** added because the bug file reports API test cases that fail on the same missing field name ("One root cause, four Fails"), i.e. the failure itself was seen through the API, not only its cause. The reviewer/lead should confirm; if the API runs are treated as cause-only, drop the label.
- **API run files not linked:** the bug file's API section cites case IDs but links no `runs/api/` report or log, so no API evidence link is given. I did not open any `runs/api/` file to find one.
- **Earlier cause statement date:** the Notes line has no date of its own; it is dated 2026-10-17 from the file's Date row.
- **"Failed to create booking":** quoted from the Actual result as the file has it; this ticket does not reproduce it separately (it depends on BUG-03, which the README marks "Not reproduced on local").
- **Test data formatting:** test data lines from `test-suite/execution-copy.csv` were joined with " · " on one line instead of one per line; the text is unchanged.
- **TC-021 and TC-030:** included with their full steps because the bug file cites them, but their expected results don't check field names, as the file says ("outside their oracles").
- The README's title for this bug ("Validation messages don't name the field") is shorter; the summary uses the bug file's title.

## Secrets check

Password, token, Cookie, login body: absent.
