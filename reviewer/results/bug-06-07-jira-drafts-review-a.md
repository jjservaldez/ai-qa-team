Checklist: bug-report v2 (Jira ticket draft)

Both drafts are usable once fixed. Neither has a blocker. Each has one major comment: for BUG-06, the demo steps now use past dates; for BUG-07, the test case's expected result conflicts with the bug file's.

All inputs the checklist names were provided and read. Evidence opened: BUG-06-before.jpg, BUG-06-after.jpg, BUG-06-confirmed.jpg, local-BUG-06-before-click-tc049.jpg, BUG-07-amenities.jpg.

## BUG-06 (/home/claude/ai-test-case-agent/bugs/jira/BUG-06.draft.md)

### 1. Comments

| # | Draft section | Severity | What is wrong | Evidence | Concrete fix | Confidence |
|---|---|---|---|---|---|---|
| 1 | BUG-06 / Steps to reproduce, Path 1 | major | `other:` Path 1 uses dates that are now in the past (2026-11-20 to 2026-11-23; today is 2026-12-01). Step 3, "click Next to show November 2026", also no longer works from a December calendar. If the demo comes back, a developer following Path 1 would be booking past dates. Whether past dates can be booked is an open PO question (PO-2, CAND-08), so the result could differ from the reported bug. Nothing in the draft warns about this. | Bug file steps 1 and 3; PO-DECISIONS.md PO-2; today's date | Add under Differences: "Path 1 dates are in the past as of 2026-12-01; reproduce with Path 2 / TC-049 dates (September 2027)". The lead decides whether to add a dated note to the bug file. Keep the steps themselves word for word. | high |
| 2 | BUG-06 / Fields → Summary | minor | Cutting at a word boundary made the summary end with "...but the original range is (BUG-06)". The word that carries the defect ("booked") is gone and the sentence no longer makes sense. The draft lists the cut under Differences, but a developer reading the summary loses what the bug actually does. | Draft line 20; bug file title; README title column | Ask the lead for a shorter title. One option the sources already give is the README's title: `[Booking - UI] A calendar click lowers the price, but the original range is booked (BUG-06)`. | high |
| 3 | BUG-06 / Actual result | minor | `other:` The actual result says "Step 5" and "Step 6", meaning Path 1's numbering, but it comes right after the TC-049 block, where step 5 is "Click Reserve Now" and step 6 is "Check the panel". It also quotes November 2026 values, while the only environment that works today (local) uses September 2027. A reader could match the actual result to the wrong steps. | Draft lines 64-81 vs 90-94 | Label the steps "Path 1 (demo), step 5 / step 6". Point to Path 2 for the local values (£190; confirmed 2027-09-06 - 2027-09-09). | medium |
| 4 | BUG-06 / Evidence | minor | The draft carries the `env-local` label, but the only local file shows the state before the click. The local failure (£190, then a 3-night confirmation, checked through `/api/report/room/2`) rests on text alone. The draft says so, but checklist check 5 asks for evidence for every environment the draft claims. Also, local-BUG-06-before-click-tc049.jpg has no address bar, so nothing in the image itself shows it was taken on localhost. | local-BUG-06-before-click-tc049.jpg; draft line 103 | The lead decides whether to attach a local after-click screenshot and a confirmation screenshot, or to accept text-only evidence. If accepting, add under Differences that the local screenshot has no visible URL. | high |
| 5 | BUG-06 / Differences from the source | minor | `other:` The draft says the contents of `bugs/jira/` "could not be listed". The reporter definition gives the Reporter the Glob tool. If an earlier BUG-06 draft exists, this file breaks the rules "use the next free draft number" and "never overwrite". | reporter.md frontmatter `tools:` and the files table; draft line 136 | Needs verification: the lead lists `bugs/jira/` and confirms that no earlier BUG-06 draft was overwritten. | low |

Checked with no finding:
- Paths 1 and 2 and the Single-room note match the bug file word for word.
- The TC-049 block matches the CSV, and the AC9 difference is disclosed.
- The expected result has a basis: AC1 and AC2, from the file.
- The cause stays a hypothesis.
- Priority and labels come from the file and README (correctly without `needs-po-decision`).
- Component copied; module Booking matches the table.
- Found by is word for word.
- The four evidence captions match the images: £490 and 3 nights before the click; £190, 1 night and the form filled after; 2026-11-20 - 2026-11-23 on the confirmation.
- Duplicate search was recorded, with an assessment.
- The status line says where the bug reproduces today.
- English; a BUG item.

## BUG-07 (/home/claude/ai-test-case-agent/bugs/jira/BUG-07.draft.md)

### 1. Comments

| # | Draft section | Severity | What is wrong | Evidence | Concrete fix | Confidence |
|---|---|---|---|---|---|---|
| 1 | BUG-07 / Expected result vs TC-052 | major | `other:` The ticket gives two expected results that don't agree. The bug file accepts "the link is removed if the section doesn't exist". TC-052 only passes if "the page scrolls to a visible Amenities section (or opens an amenities page)". A developer who removes the link would satisfy the ticket's expected result, but the regression case would still fail, because step 2 can no longer be run. The draft doesn't point this out. | Bug file Expected result; execution-copy.csv TC-052 Expected Result; draft lines 66 and 71 | Add under Differences that TC-052's expected result does not accept removing the link, and that both depend on PO-5 (pending). The lead decides which outcome the ticket asserts, or aligns TC-052. | high |
| 2 | BUG-07 / Expected result, "Rests on" | minor | "see PO-5 ('None of this story's ACs covers navigation')" credits that quote to PO-5, but it comes from the bug file's Status line. PO-5 in PO-DECISIONS.md is a question that is still pending. | Bug file line 41; PO-DECISIONS.md PO-5 | Write: "Rests on: no AC (bug file: 'None of this story's ACs covers navigation'); open question PO-5, pending." | high |
| 3 | BUG-07 / Differences (evidence description) | minor | "taken with the page already scrolled past the top" is a new claim. The screenshot only shows the page scrolled when it was captured; it cannot show where the page was before the click. The sentence also reads as if the reporter knows the position before the click. | BUG-07-amenities.jpg | Reword: "The screenshot shows the page scrolled below the top; it does not show the position before the click. 'Position doesn't change' rests on the file's text." | medium |
| 4 | BUG-07 / Environment(s), Path 1 | minor | `other:` The draft dates the demo observation 2026-10-19 (the bug file's report date). The screenshot's home-page date fields are prefilled with 17/10/2026 and 18/10/2026. The prefilled dates are today and tomorrow (README notes; TC-002), so the capture is most likely from 2026-10-17, which is inside the README's 10-17 to 10-19 exploration window. | BUG-07-amenities.jpg; README "Notes on this environment"; CSV TC-002 Step 2 | Write "bug file date 2026-10-19" rather than presenting it as the observation date, or add the discrepancy under Differences for the lead. | medium |
| 5 | BUG-07 / Differences from the source | minor | `other:` Same as BUG-06 #5: the draft says `bugs/jira/` "could not be listed", although the definition gives the Reporter Glob. | reporter.md `tools:`; draft line 113 | Needs verification: the lead confirms that no earlier BUG-07 draft was overwritten. | low |

Checked with no finding:
- Summary, module Navigation, priority Low and labels are correct, including `needs-po-decision`: the README status says "Needs PO decision".
- Component copied.
- Steps and the TC-052 block are word for word.
- The actual result matches the file.
- The evidence caption matches the image (URL `/#amenities`, no Amenities section visible).
- The draft does not present the cause as confirmed.
- Found by is word for word.
- Duplicate search was recorded.
- The status line says where the bug reproduces today.
- English; a BUG item.

## 2. Summary

**Ready for the QA lead's approval:**
- **BUG-06:** yes after fixes. 0 blocker, 1 major, 4 minor.
- **BUG-07:** yes after fixes. 0 blocker, 1 major, 4 minor.
- **Total:** 0 blocker, 2 major, 8 minor.

No secrets in either draft: no password, token, Cookie or login body. The only personal data is test data the tester entered and the file's "Found by" name.

**What I could not check:**
- **Jira:** no access, so I could not confirm the duplicate-search results or the timestamps of the searches.
- **Git:** no git access, so I could not confirm that the bug files and evidence are on `main`, or that the GitHub links resolve.
- **Evidence folder:** I had no tool to list `bugs/evidence/`. I opened only the five files the bug files link. If other files whose names start with BUG-06, BUG-07 or local-BUG-06 exist, I have not reviewed them.
- **`bugs/jira/`:** I could not list it either, so I could not confirm that no earlier draft was overwritten (comment 5 in each table).
- **Running application:** I could not check how the app behaves today, including whether past dates can still be booked (BUG-06 #1).

**Context present but not used:** the session holds project documents attached to the project (including a peer-reviewer agent document and earlier evaluations) and the user's memory. I did not read or use them for this review. Nothing in this report comes from memory.
