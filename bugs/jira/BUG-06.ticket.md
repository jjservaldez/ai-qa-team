# Jira ticket text: BUG-06 (draft + QA lead triage, 2026-12-02)

> Before creating: the lead confirms that the bug file and every linked file are on `main` on GitHub.

## Duplicate search (2026-12-01 23:38-23:39 CST, site joseserna-qa.atlassian.net)

| JQL | Result |
|---|---|
| `project = SM AND text ~ "BUG-06"` | 0 issues |
| `project = SM AND (summary ~ "calendar" OR summary ~ "price")` | 0 issues |
| `project = SM ORDER BY created DESC` (unfiltered) | 1 issue: SM-4, "[Booking - UI] Booking panel crashes when the server rejects a booking (BUG-01)" |

**Assessment: none found.** SM-4 is BUG-01, a different defect. The lead re-runs the exact-ID search just before creating the ticket.

## Fields

| Field | Value |
|---|---|
| Issue type | Bug |
| Summary | [Booking - UI] A calendar click lowers the price, but the original range is booked (BUG-06) |
| Priority | High |
| Labels | `severity-high`, `env-demo`, `env-local` |
| Component | Room page → "Book This Room" calendar and Price Summary |

## Description

### Summary

On the room page, clicking a single date in the calendar changes the Price Summary to 1 night, but the calendar keeps showing the original range and the URL doesn't change. If the user submits, the original range is booked. The user sees a lower price than the stay they actually book.

### Status and reproducibility

- **Where it reproduces today:** the demo (https://automationintesting.online) has been down since 2026-11-23; the bug reproduces on the local copy, http://localhost:3003.
- **Status (bugs/README.md, 2026-11-26):** Reproduced on local (3/3 overall).
- **Reproducibility (bug file, 2026-10-19):** Always (reproduced on Single and Double).
- **Re-test on the local copy (2026-11-25, re-checks 2026-11-26):** reproduced (TC-049). **Reproducibility: 3/3** (2 on the demo in October, 1 on the local copy).

### Environment(s)

- **Demo:** https://automationintesting.online · Google Chrome on macOS · 2026-10-19. Down since 2026-11-23 (bugs/README.md).
- **Local:** Local copy of restful-booker-platform, commit `efe2deb` (2026-10-23), http://localhost:3003 · Claude desktop browser pane, 1280×900 · executed by the agent, 2026-11-25, re-checks 2026-11-26. Upstream repo: https://github.com/mwinteringham/restful-booker-platform at commit `efe2deb`.

### Steps to reproduce

**Note (QA lead triage, 2026-12-02):** Path 1's dates are now in the past (and "Next to show November 2026" no longer applies). Reproduce with Path 2 / TC-049 (September 2027 dates).

**Path 1: demo (2026-10-19)**

1. Open `https://automationintesting.online/reservation/2?checkin=2026-11-20&checkout=2026-11-23` (Double, 3 nights).
2. Check the Price Summary: £150 x 3 nights = £450, Total £490.
3. In the calendar, click "Next" to show November 2026. The "Selected" bar covers 20–22 November.
4. Click a single day outside the selected range.
5. Check the Price Summary, the calendar and the URL.
6. Without reloading, click "Reserve Now", enter valid data (Firstname `john`, Lastname `doe`, Email `test@test.com`, Phone `12312322222`), click "Reserve Now".

Note from the bug file: Also reproduced on the Single room (URL 15–18 November): Total changed from £340 to £140 after the click.

**Path 2: local copy re-test (2026-11-25)**

1. `/reservation/2?checkin=2027-09-06&checkout=2027-09-09`, September 2027: £150 x 3 nights, Total £490.
2. One real mouse click on 20 September: the Price Summary changes to "£150 x 1 nights", Total **£190**. The calendar and the URL still show 6–9 September.
3. Submit: "Booking Confirmed" **2027-09-06 - 2027-09-09** (3 nights). `/api/report/room/2` confirms the stored range.

The user is shown £190 and booked for £490.

**TC-049** (from `test-suite/execution-copy.csv`)

The steps use the demo URL (https://automationintesting.online); the 2026-11-25/26 re-test ran them on http://localhost:3003.

- **Title:** Clicking a date in the room calendar keeps price, calendar, URL and booking consistent
- **Preconditions:** Double free for 2027-09-06 to 2027-09-09.
- **Steps:**
  1. Open in the address bar: https://automationintesting.online/reservation/2?checkin=2027-09-06&checkout=2027-09-09.
  2. Click "Next" until September 2027; check the calendar and the Price Summary.
  3. Click 20 September 2027 once.
  4. Check the calendar, the URL and the Price Summary.
  5. Click "Reserve Now", type the test data, click "Reserve Now".
  6. Check the panel.
- **Test data:** Firstname: Maria · Lastname: Gonzalez · Email: maria.gonzalez@example.com · Phone: +523312345678
- **Expected result:**
  - Step 2: "Selected" on 6, 7 and 8 September; £150 × 3 nights = £450, £25, £15, Total £490.
  - Step 4: Calendar, URL and Price Summary all describe the same stay (either all still 6–9 September and £490, or all the new selection). Fail if the Price Summary total does not match the dates in the URL and calendar.
  - Step 6: "Booking Confirmed" shows the same dates the Price Summary showed just before submitting.
- **Notes (CSV):** How a single click should change the selection is not in the ACs; this case only requires consistency.

### Expected result

Either the click changes the selection everywhere (calendar, URL, price and booking stay consistent), or clicking a date has no effect. The price shown before submitting always matches the dates that get booked.

Rests on: AC1 (the dates chosen are the dates booked), AC2 (price summary).

### Actual result

- Path 1 (demo), step 5: the Price Summary changes to **£150 x 1 nights = £150, Total £190**. The "Selected" bar still covers 20–22 November, and the URL still says 20–23.
- Path 1 (demo), step 6: "Booking Confirmed" for **2026-11-20 - 2026-11-23** (3 nights, £490).
- Reloading the page restores the 3-night price.

### Evidence

- [BUG-06-before.jpg](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/BUG-06-before.jpg): Before the click: 3 nights, £490
- [BUG-06-after.jpg](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/BUG-06-after.jpg): After the click: 1 night, £190, form filled
- [BUG-06-confirmed.jpg](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/BUG-06-confirmed.jpg): Confirmation: 20–23 November booked
- [local-BUG-06-before-click-tc049.jpg](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/local-BUG-06-before-click-tc049.jpg): Before the click (local)

File evidence: demo (Double room: before, after, confirmation) and local (before the click only). Text-only evidence in the bug file: the local after-click price, the local confirmation and the `/api/report/room/2` check; the Single-room reproduction on the demo.

### Cause

Only statement in the file (Notes, 2026-10-19): "The click updates some internal state used by the Price Summary, while the calendar display, URL and booking request use the original dates (hypothesis)."

The 2026-11-25 re-test adds no cause statement. No superseded statements.

### Other ways in

None listed in the bug file.

### Related

- AC1, AC2
- TC-049
- `/api/report/room/2` (used in the re-test to confirm the stored range)

### Source

https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/BUG-06.md. The repository file is the source of truth; this ticket mirrors it.

### Found by

Jose Serna, while verifying how the room calendar displays a selection (for the AI agent's UI map). Not found by any version of the AI-generated test cases.

## Differences from the source

- **Summary cut:** with the full title the summary is 121 characters (limit 120). The title was cut at a word boundary; the dropped word is "booked". Full title: "Clicking a date in the room calendar lowers the displayed price, but the original range is booked". The lead may prefer to shorten the title differently.
- The Notes impact line ("Impact: in a real booking system this would show the guest a lower price than the stay being booked, or charge a different amount than displayed.") is not copied into the description.
- TC-049 in the CSV lists ACs "AC1, AC2, AC9"; the bug file names only AC1 and AC2. The expected result cites the bug file's ACs only.
- TC-049's CSV test data (Maria Gonzalez) is copied as written; the bug file's local re-test does not say which data it submitted.
- The Single-room reproduction (£340 → £140) has no evidence file.
- Not verified: whether the bug file and the evidence files are on `main` on GitHub (no git access). The existing contents of `bugs/jira/` could not be listed, so I could not confirm that no earlier BUG-06 draft exists.

## Secrets check

Password, token, Cookie, login body: absent.
