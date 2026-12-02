# BUG-05 · Validation messages don't name the field; generic failure message

| Field | Value |
|---|---|
| Jira | [SM-8](https://joseserna-qa.atlassian.net/browse/SM-8) (created 2026-12-02 from `bugs/jira/BUG-05.ticket.md`, approved by the QA lead) |
| Severity | Low |
| Priority | Medium |
| Component | Booking form → error box |
| Environment | https://automationintesting.online · Google Chrome on macOS |
| Reproducibility | Always |
| Related AC | AC8 (invalid fields show error messages) |
| Found by | Exploratory testing |
| Date | 2026-10-17 |

## Summary

Several validation messages don't say which field they refer to, and their format is inconsistent. With all fields empty, the user sees two identical "must not be empty" messages and two "size must be between…" messages without field names.

## Steps to reproduce

1. Open any room page with valid dates, for example `https://automationintesting.online/reservation/2?checkin=2026-10-17&checkout=2026-10-18`.
2. Click "Reserve Now".
3. Leave all fields empty and click "Reserve Now".
4. Separately, enter valid values except Phone `1231232222` (10 digits) and click "Reserve Now".

## Expected result

Each message names the field and the rule, for example "Phone must be between 11 and 21 characters". Messages use a consistent format.

## Actual result

- Step 3 shows 7 messages: "size must be between 11 and 21", "must not be empty", "Lastname should not be blank", "Firstname should not be blank", "size must be between 3 and 30", "size must be between 3 and 18", "must not be empty".
- Step 4 shows only "size must be between 11 and 21".
- When a booking fails for other reasons (see BUG-03), the message is "Failed to create booking" with no cause.

## Evidence

| Step | Screenshot |
|---|---|
| All fields empty: 7 messages | ![Errors](evidence/BUG-05-errors.jpg) |

## Notes

- The wording ("size must be between…", "must not be empty") looks like default server-side validation messages passed through to the UI.

## Re-test on the local copy (2026-11-25)

**Environment:** Local copy of restful-booker-platform, commit `efe2deb` (2026-10-23), http://localhost:3003 · Claude desktop browser pane, 1280×900 · executed by the agent, re-checks 2026-11-26
**Result:** reproduced (TC-019, 020, 023, 024, 027, 028, 029, 050). Also seen in TC-021 and TC-030, outside their oracles.

| Message shown | Names the field? |
|---|---|
| size must be between 3 and 18 | No (Firstname) |
| size must be between 3 and 30 | No (Lastname) |
| size must be between 11 and 21 | No (Phone) |
| must not be empty (×2 on an empty form) | No (Email and Phone) |
| Firstname should not be blank / Lastname should not be blank | Yes |
| must be a well-formed email address | Yes ("email") |

**AC8 was clarified by QA on 2026-11-25:** "an error message is shown for each invalid field, and each message identifies the field it refers to". This is waiting for PO confirmation (PO-6). The Fail verdicts rest on the clarified AC8.

## API evidence (local copy, 2026-11-29)

- **The message comes from the booking service itself, not from the UI.**
  - Through the BFF, these all come back as `size must be between ...`, without the field name: firstname of 2 or 19 characters (API-020, API-021), lastname of 31 (API-022), phone of 10 (API-024), and a firstname of 10,000 characters.
  - Calling the service directly with firstname `Al` gives the same default message (API-042).
- **Messages that do name the field:** only the "not blank" ones ("Firstname should not be blank"). The email format message ("must be a well-formed email address") only says what kind of value it expects.
- **One root cause, four Fails:** the service uses the framework's default size message. One fix in the service covers API-020, 021, 022 and 024 (and API-051).
