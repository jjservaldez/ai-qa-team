# Jira ticket text: BUG-04 (draft + QA lead triage, 2026-12-02)

> Before creating: the lead confirms that the bug file and every linked file are on `main` on GitHub.

**Duplicate search** (site `joseserna-qa.atlassian.net`, 2026-12-01 23:39 -06:00)

| JQL | Result |
|---|---|
| `project = SM AND text ~ "BUG-04"` | 0 issues |
| `project = SM AND (summary ~ "digits" OR text ~ "Firstname Lastname digits")` | 0 issues |
| `project = SM ORDER BY created DESC` (unfiltered) | 1 issue: SM-4, "[Booking - UI] Booking panel crashes when the server rejects a booking (BUG-01)" |

**Assessment:** none found. The only issue in SM is SM-4 (BUG-01), a different bug.

---

## Fields

| Field | Value |
|---|---|
| Issue type | Bug |
| Summary | `[Booking - UI] First and last name accept values made only of digits (BUG-04)` |
| Priority | Low |
| Labels | `severity-medium`, `env-demo`, `env-local`, `needs-po-decision` |
| Component | Booking form → Firstname, Lastname |

## Description

### Summary

The name fields only check length (Firstname 3–18, Lastname 3–30). A booking is confirmed with a first name that contains digits and a last name made only of digits.

### Status and reproducibility

- **Status (bugs/README.md, 2026-11-26):** Reproduced · **Needs PO decision** (PO-1).
- **Reproducibility:** Always (original report, 2026-10-17). Re-test on the local copy 2026-11-25 (re-checks 2026-11-26): reproduced (TC-017).
- **Where it reproduces today:** the demo (https://automationintesting.online) has been down since 2026-11-23; the bug reproduces on the local copy, http://localhost:3003.
- From the bug file: "**Status: Needs PO decision (PO-1).** AC4 and AC5 only define length, so the test case verdict is **Question**, not Fail. The ticket stays open with its evidence until the PO answers. If digits-only names are not allowed, the PO adds the rule to AC4/AC5 and TC-017 becomes Fail (L-33)."

### Environment(s)

- **Demo:** https://automationintesting.online · Google Chrome on macOS · 2026-10-17. README: down since 2026-11-23.
- **Local copy:** restful-booker-platform, commit `efe2deb` (2026-10-23), http://localhost:3003 · Claude desktop browser pane, 1280×900 · executed by the agent on 2026-11-25, re-checks 2026-11-26. Upstream repo: https://github.com/mwinteringham/restful-booker-platform at commit `efe2deb`.

### Steps to reproduce

**Path 1: demo (2026-10-17)**

1. Open `https://automationintesting.online/reservation/2?checkin=2026-10-17&checkout=2026-10-18` (Double).
2. Click "Reserve Now".
3. Enter Firstname `Jos123`, Lastname `123123423`, Email `test@test`, Phone `12312322222`.
4. Click "Reserve Now".

Notes from the bug file:
- The same booking also used `test@test` as email, which the app accepts. It is technically a valid format, so it's recorded as an observation, not part of this bug.
- Logged as a question for the product owner: should names allow digits at all?

**Path 2: local copy re-test (2026-11-25)**

Result: reproduced (TC-017). Firstname `12345`, Lastname `67890` → "Booking Confirmed" 2027-01-25 - 2027-01-26, with no message.

The test case below uses the demo URL; the 2026-11-25/26 re-test ran it on http://localhost:3003. Its steps are kept word for word.

#### TC-017 · Names made only of digits (AC4, AC5)

- **Preconditions:** Open in the address bar: https://automationintesting.online/reservation/1?checkin=2027-01-25&checkout=2027-01-26
- **Steps:**
  1. Click "Reserve Now".
  2. Type the test data.
  3. Click "Reserve Now".
  4. Check the panel.
- **Test data:**
  - Firstname: 12345
  - Lastname: 67890
  - Email: maria.gonzalez@example.com
  - Phone: +523312345678
- **Expected result:** No "Booking Confirmed". Red box with a bullet that names Firstname or Lastname and says a name can't be only digits. Form still usable; no error page.
- **Notes (test suite):** Pending PO decision: the ACs only define length. Until the rule is confirmed this case fails and is tracked as BUG-04. Real names with accents, apostrophes and hyphens must still pass (TC-008).
- **Verdict (QA lead triage, 2026-12-02):** Question, pending PO-1; see Status. The note above predates that decision.

### Expected result

Names made only of digits are rejected with a clear message. (No acceptance criterion defines allowed characters, so this needs a product decision. Real names with accents, apostrophes and hyphens, such as `José O'Brien-Núñez`, must still be accepted.)

**Rests on:** no AC; see PO-1. AC4 and AC5 define length only.

### Actual result

- Demo (2026-10-17): "Booking Confirmed" for 2026-10-17 - 2026-10-18.
- Local copy (2026-11-25): Firstname `12345`, Lastname `67890` → "Booking Confirmed" 2027-01-25 - 2027-01-26, with no message.

### Evidence

- [BUG-04-form.jpg](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/BUG-04-form.jpg): Form values just before the final submit (the red box is left over from the previous attempt with a 10-digit phone)
- [BUG-04-confirmed.jpg](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/BUG-04-confirmed.jpg): Confirmation

File evidence: demo only. The local-copy re-test is text-only in the bug file.

### Cause

The bug file states no cause beyond its Summary: "The name fields only check length (Firstname 3–18, Lastname 3–30)."

### Other ways in

None listed in the bug file.

### Related

- PO-1 (`bugs/PO-DECISIONS.md`): "Can names contain only digits? Which characters are allowed?" (pending)
- AC4, AC5; TC-017; L-33

### Source

https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/BUG-04.md

The repository file is the source of truth; this ticket mirrors it.

### Found by

Exploratory testing

---

## Differences from the source

- The TC-017 note in `test-suite/execution-copy.csv` says "Until the rule is confirmed this case fails", while the bug file (re-test section) says the verdict is **Question**, not Fail. Both are quoted as written; the lead should decide whether the CSV note is out of date.
- TC-017's note cites TC-008; it is quoted inside the case but not listed under Related, because the bug file itself doesn't name it.
- The bug file's Summary is the only statement close to a cause; no cause section exists, so nothing is marked as confirmed or hypothesis.
- The README lists the bug's title as "Names made only of digits are accepted"; the summary uses the bug file's title, as the definition requires.

## Secrets check

Password, token, Cookie, login body: absent.
