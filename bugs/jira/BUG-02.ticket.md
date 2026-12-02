# Jira ticket text: BUG-02 (draft + QA lead triage, 2026-12-02)

> Before creating: the lead confirms that the bug file and every linked file are on `main` on GitHub.

> Duplicate search: **possible** (SM-4). See "Duplicate search" below; the lead decides before creating.

## Duplicate search (2026-12-01, 23:39 UTC-06:00, site joseserna-qa.atlassian.net)

| JQL | Result |
|---|---|
| `project = SM AND text ~ "BUG-02"` | 1 issue: SM-4 |
| `project = SM AND (summary ~ "negative" OR summary ~ "nights" OR text ~ "Price Summary")` | 1 issue: SM-4 |
| `project = SM ORDER BY created DESC` (unfiltered, for context) | 1 issue: SM-4 |

**Assessment: possible (SM-4).** SM-4 is the ticket for BUG-01 ("[Booking - UI] Booking panel crashes when the server rejects a booking (BUG-01)", To Do). It matches because its Related section names BUG-02 ("Path B and C also show a wrong price before submitting") and its re-test cases TC-036 and TC-048 are shared with BUG-02. SM-4 does not carry BUG-02 as its own ID, so this is not an exact-ID match. The two bug files describe different defects (BUG-01: crash on submit; BUG-02: wrong price and no validation before submit), but they share reproduction paths; the lead decides whether to create this ticket and link it to SM-4.

## Fields

| Field | Value |
|---|---|
| Issue type | Bug |
| Summary | [Availability - UI] Invalid date range is not validated: price shows negative or zero nights (BUG-02) |
| Priority | High |
| Labels | `severity-high`, `env-demo`, `env-local` |
| Component | Home page date fields → room page Price Summary |

## Description

### Summary

The home page accepts a Check Out date that is before or equal to the Check In date, with no warning. The room page then calculates the price from that range: negative nights give a negative total, and zero nights give a total made only of the fees.

### Status and reproducibility

- **Where it reproduces today:** the demo (https://automationintesting.online) has been down since 2026-11-23; the bug reproduces on the local copy, http://localhost:3003.
- **Status (bugs/README.md, 2026-11-26):** Reproduced on local. The server rejects these ranges; the defect is client-side.
- **Reproducibility (bug file):** Always (demo, 2026-10-17; zero-night variant on 2026-10-19). Local copy re-test (2026-11-25 and 2026-11-26): reproduced (TC-035, TC-036, TC-048).

### Environment(s)

- **Demo:** https://automationintesting.online · Google Chrome on macOS · 2026-10-17, zero-night variant on 2026-10-19. Down since 2026-11-23 (README).
- **Local copy:** Local copy of restful-booker-platform, commit `efe2deb` (2026-10-23), http://localhost:3003 · Claude desktop browser pane, 1280×900 · executed by the agent, re-checks 2026-11-26. Upstream repo: https://github.com/mwinteringham/restful-booker-platform at commit `efe2deb`.

### Steps to reproduce

**Note (QA lead triage, 2026-12-02):** Variants A and B ran on the demo in October 2026; their dates are now in the past and they use the Double room. To reproduce on the local copy, use TC-035, TC-036 and TC-048 below.

**Variant A: Check Out before Check In**

1. On the home page, set Check In `17/10/2026` and Check Out `02/10/2026`.
2. Click "Check Availability".
3. Click "Book now" on the Double room.
4. Read the Price Summary.

**Variant B: Check Out equal to Check In**

1. On the home page, set Check In and Check Out to `22/10/2026`.
2. Click "Check Availability".
3. Click "Book now" on the Double room.
4. Read the Price Summary.

**Re-test cases (from `test-suite/execution-copy.csv`)**

The steps below use the demo URL (https://automationintesting.online); the 2026-11-25/26 re-test ran them on http://localhost:3003. Steps are kept word for word.

#### TC-035: Check Out before Check In typed into the home page date fields

- **Preconditions:** Browser open.
- **Steps:**
  1. Open https://automationintesting.online.
  2. Type the test data dates into the fields: click Check In, select its text, type the date and press Escape; then do the same for Check Out. Do not pick dates in the date picker.
  3. Click "Check Availability".
  4. Check the availability section and "Our Rooms".
  5. If a "Book now" button is shown, click it on the Single card and check the URL and Price Summary.
- **Test data:** Check In: 15/03/2027 / Check Out: 13/03/2027
- **Expected result:** A clear message near the date fields says Check Out must be after Check In, or the typed Check Out is not accepted. No error page. If a room page opens: Price Summary does not show negative nights or negative amounts.
- **Notes (CSV):** Message text and location not specified (assumption). Dates are typed, not picked; the date-picker variant is TC-053. This case does not submit; TC-048 covers submitting reversed dates.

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

The home page rejects the range with a clear message (or the date picker prevents it). The room page never shows zero or negative nights or a total for an invalid range.

Rests on: **AC11** (Check Out after Check In) and **AC2** (price summary), per the bug file's Related AC row.

### Actual result

Demo (October):

- Variant A: "£150 x -15 nights = £-2250", Cleaning fee £25, Service fee £15, **Total £-2210**. With Check Out `01/10/2026`: -16 nights, Total £-2360.
- Variant B: "£150 x 0 nights = £0", Cleaning fee £25, Service fee £15, **Total £40**.
- In both variants, "Reserve Now" stays available; submitting crashes the page (BUG-01).

Local copy (re-test 2026-11-25 and 2026-11-26):

- Reversed dates 15/03/2027 → 13/03/2027: the date pickers accept them, no message appears, all rooms are listed. The room page shows "£100 x -2 nights", £-200, Total **£-160**.
- Same day 17/03/2027: "£100 x 0 nights", £0, Total **£40**.

### Evidence

- [BUG-02-a-negative.jpg](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/BUG-02-a-negative.jpg): A: negative nights and total
- [BUG-02-b-zero.jpg](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/BUG-02-b-zero.jpg): B: zero nights, £40 total

File evidence exists for the **demo** only (the two screenshots above). The **local copy** re-test (2026-11-25/26) has text-only evidence in the bug file (Price Summary values and the server's 409 quoted above and below).

### Cause

Newest statement (local copy, **"New finding (2026-11-26)"**):

> the server **rejects** these ranges (`POST /api/booking` → 409), so no invalid booking is stored. The defect is on the **client**: the home page accepts the range, and the Price Summary calculates and shows negative or zero nights. Submitting crashes the page (BUG-01).

Also current (bug file Notes, undated; not contradicted by the newer finding):

- "The room page computes the price from the URL parameters (`?checkin=2026-10-17&checkout=2026-10-02`) without validating them, so the room page is missing the check too, not only the home page."

### Other ways in

The bug file lists no separate route. Its Notes say the room page computes the price from the URL parameters without validating them; re-test case TC-048 (above) opens the room page directly with reversed dates in the URL.

### Related

- Bugs: BUG-01 (submitting either variant crashes the page; Jira SM-4)
- Candidates: CAND-13 (invalid date parameters show £NaN; the bug file says it "is likely the same missing validation of the dates in the URL before the price is calculated")
- Acceptance criteria: AC11, AC2
- Test cases: v2 TC-030 (earlier suite version, source of the zero-night variant; not TC-030 in execution-copy.csv), TC-035, TC-036, TC-048

### Source

https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/BUG-02.md. The repository file is the source of truth; this ticket mirrors it.

### Found by

Exploratory testing (negative nights); zero-night variant from AI-generated test case v2 TC-030

## Differences from the source

- Title: the summary uses the bug file's title ("Invalid date range is not validated: price shows negative or zero nights"). `bugs/README.md` lists a shorter title ("Invalid date range shows negative or zero nights"); not used.
- Summary length is under 120 characters; nothing cut.
- The local re-test lists its results (reversed dates 15/03 → 13/03, same day 17/03) without saying which re-test case (TC-035, TC-036, TC-048) produced each line, or which room; the draft keeps them as written and does not map them to cases. TC-048's own data (2027-03-22 → 2027-03-20) is not tied to a result line in the file.
- The bug file names `POST /api/booking` → 409 but links no run file for it; no run report was opened, since the file links none.
- The Notes section has no date of its own; the draft dates it to the original October report (the file's Date row: 2026-10-17, zero-night variant 2026-10-19).
- CAND-13 was not opened (`bugs/CANDIDATES.md` is not a required source); it is described only with the bug file's words.
- Duplicate search returned SM-4 (BUG-01's ticket), which references BUG-02; see the top of this draft.
- Screenshots opened: both. Their address bars show `/reservation/2?checkin=2026-10-17&checkout=2026-10-02` and `/reservation/2?checkin=2026-10-22&checkout=2026-10-22`, consistent with the file; captions are the file's own.

## Secrets check

Password, token, Cookie, login body: absent.
