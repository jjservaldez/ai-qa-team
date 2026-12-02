# Jira ticket text: BUG-03 (draft + QA lead triage, 2026-12-02)

> Before creating: the lead confirms that the bug file and every linked file are on `main` on GitHub.

## Duplicate search (2026-12-01, 23:39 UTC-06:00, site joseserna-qa.atlassian.net)

| JQL | Result |
|---|---|
| `project = SM AND text ~ "BUG-03"` | 0 issues |
| `project = SM AND (summary ~ "Similar Rooms" OR summary ~ "View Details" OR text ~ "NaN")` | 0 issues |
| `project = SM ORDER BY created DESC` (unfiltered, for context) | 1 issue: SM-4 (BUG-01's ticket, unrelated) |

**Assessment: none found.**

## Fields

| Field | Value |
|---|---|
| Issue type | Bug |
| Summary | [Rooms - UI] "View Details" in Similar Rooms loses the selected dates (£NaN, booking fails) (BUG-03) |
| Priority | Medium |
| Labels | `severity-medium`, `env-demo` |
| Component | Room page → "Similar Rooms You Might Like" |

## Description

### Summary

From a room page with dates selected, "View Details" on a similar room opens it with `checkin=null&checkout=null`. The Price Summary shows "NaN", and submitting a booking fails with a generic message.

### Status and reproducibility

- **Not reproduced on the local copy** (http://localhost:3003, re-test 2026-11-25, re-checks 2026-11-26): TC-038 kept the dates.
- **What the local re-test covered:** the bug file reports only TC-038 on local (from /reservation/1, April 2027 dates, no submit). The file's own path (from /reservation/3, with the submit at step 5) has no local result.
- **Where it reproduces today:** it was seen only on the demo (https://automationintesting.online), which has been down since 2026-11-23. It cannot be re-checked there until the demo is back; it does not reproduce on the local copy.
- **Status (bugs/README.md, 2026-11-26):** **Not reproduced on local.** Verify on the demo.
- **Status (bug file):** "still open, waiting to be verified on the demo. The demo has been down since 2026-11-23. Do not close it on the strength of a different environment."
- **Reproducibility (bug file):** Always (demo, 2026-10-17).

### Environment(s)

- **Demo (where the bug was seen):** https://automationintesting.online · Google Chrome on macOS · 2026-10-17. Down since 2026-11-23 (README).
- **Local copy (not reproduced):** Local copy of restful-booker-platform, commit `efe2deb` (2026-10-23), http://localhost:3003 · Claude desktop browser pane, 1280×900 · executed by the agent, re-checks 2026-11-26. Upstream repo: https://github.com/mwinteringham/restful-booker-platform at commit `efe2deb`.

### Steps to reproduce

**Note (QA lead triage, 2026-12-02):** the dates below are from the October 2026 run and are now in the past. When verifying on the demo, use future dates; past dates may fail for another reason (see PO-2).

1. Open `https://automationintesting.online/reservation/3?checkin=2026-10-17&checkout=2026-10-18` (Suite).
2. Scroll to "Similar Rooms You Might Like".
3. On the Double card, click "View Details".
4. Check the URL and the Price Summary.
5. Click "Reserve Now", enter valid data, click "Reserve Now".

**Re-test case (from `test-suite/execution-copy.csv`)**

The steps below use the demo URL (https://automationintesting.online); the 2026-11-25 re-test ran them on http://localhost:3003. Steps are kept word for word.

#### TC-038: "View Details" in Similar Rooms keeps the selected dates

- **Preconditions:** Browser open.
- **Steps:**
  1. Open https://automationintesting.online/reservation/1?checkin=2027-04-05&checkout=2027-04-07.
  2. Scroll to "Similar Rooms You Might Like".
  3. On the Double card click "View Details".
  4. Check the URL, room name, calendar (click "Next" to April 2027) and Price Summary.
- **Test data:** None
- **Expected result:** The Double room page opens. Only the URL, the "Selected" bar and the Price Summary count for the verdict. Either: URL is /reservation/2?checkin=2027-04-05&checkout=2027-04-07, "Selected" bar starting on 5 April and covering 5 and 6 April 2027 (whether the check-out day, 7 April, is also highlighted is not asserted; see PO-4), Price Summary £150 × 2 nights = £300, £25, £15, Total £340; or a clear prompt asks to select dates. Fail if the URL, the "Selected" bar or the Price Summary shows dates the user did not select (for example today/tomorrow). The calendar opening on another month (for example the current one) with today highlighted is not a failure.
- **Notes (CSV):** This case does not submit a booking.

### Expected result

The Double room opens with the same dates (17–18 October), or the page asks the user to select dates before booking.

Rests on: **AC12** (reaching a room from any path keeps the dates or asks for them), per the bug file's Related AC row.

### Actual result

Demo (2026-10-17):

- URL: `/reservation/2?checkin=null&checkout=null`.
- Price Summary: "£150 x NaN nights = £NaN", Total £NaN.
- After opening the form, the summary changes to "1 nights, £190" with no dates selected.
- Submitting shows "Failed to create booking" in the red error box.

Local copy (re-test 2026-11-25), **not reproduced**:

- **TC-038:** a real click on "View Details" (Double) from `/reservation/1?checkin=2027-04-05&checkout=2027-04-07` opens `/reservation/2?checkin=2027-04-05&checkout=2027-04-07`, Double Room, £150 x 2 nights = £300, Total £340. The dates are kept.

### Evidence

- [BUG-03-nan.jpg](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/BUG-03-nan.jpg): URL with null dates, £NaN
- [BUG-03-failed.jpg](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/BUG-03-failed.jpg): "Failed to create booking"

File evidence exists for the **demo** only (the two screenshots above). The **local copy** re-test (not reproduced) has text-only evidence in the bug file.

### Cause

The bug file states no cause for the failure. For the non-reproduction on the local copy it gives only **"Possible explanations"**: "it was fixed in this build, or the public demo runs an older build."

### Other ways in

None listed in the bug file.

### Related

- Acceptance criteria: AC12
- Test cases: TC-038
- PO questions: PO-4 (named in TC-038's expected result, calendar check-out shading; not in the bug file itself)

### Source

https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/BUG-03.md. The repository file is the source of truth; this ticket mirrors it.

### Found by

Exploratory testing

## Differences from the source

- Summary length is under 120 characters; nothing cut. The bug file's full title is used, including "(£NaN, booking fails)".
- The bug file says the local re-test was on 2026-11-25, while its environment line says "re-checks 2026-11-26"; both dates are kept as written, and the draft does not say which date TC-038 ran on beyond the file's own heading (2026-11-25).
- Step 5 says "enter valid data" without values; the evidence screenshot BUG-03-failed.jpg shows tester-entered data in the form, which the draft does not add to the steps.
- PO-4 appears only inside the quoted TC-038 expected result, not in the bug file; it is listed under Related for that reason only.
- No run report was opened: the bug file links none for the TC-038 re-test.
- Screenshots opened: both. Their address bars show `/reservation/2?checkin=null&checkout=null`, consistent with the file; captions are the file's own.
- Reproduction today: neither environment can currently show the failure (demo down, local not reproduced). The lead may want to hold creation until the demo is back, per the bug file's "Verify on the demo"; that choice is the lead's.

## Secrets check

Password, token, Cookie, login body: absent.
