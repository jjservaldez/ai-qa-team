Checklist: bug-report v2 (Jira ticket draft)

All inputs the checklist lists are present: both drafts, BUG-02.md, BUG-03.md, bugs/README.md, bugs/PO-DECISIONS.md, test-suite/execution-copy.csv and the reporter definition. I opened the four evidence images linked by the bug files: BUG-02-a-negative.jpg, BUG-02-b-zero.jpg, BUG-03-nan.jpg and BUG-03-failed.jpg. All four exist. Their address bars and Price Summaries match the drafts' captions and actual results.

### 1. Comments: BUG-02

| # | Draft section | Severity | What is wrong | Evidence | Concrete fix | Confidence |
|---|---|---|---|---|---|---|
| 1 | BUG-02 · Cause | major | The draft labels the Notes statement "superseded", but the source never says that. The Notes say the room page computes the price from URL parameters without validating them. The 2026-11-26 New finding does not contradict this: it says the server rejects the range and the defect is client-side, which includes the Price Summary. Calling it superseded tells a developer the room-page check is no longer needed, so a fix to the home page alone would look complete while TC-048 (URL tampering) still fails. The draft also contradicts itself: "Other ways in" relies on the same Notes statement. The Notes have no date, so "October 2026" is the Reporter's inference (disclosed under Differences). The definition's "list earlier statements as superseded" rule caused this, because it assumes the newer statement replaces the older one. | BUG-02.md Notes and "New finding (2026-11-26)" paragraph; draft Cause vs draft "Other ways in"; reporter.md section 2 Cause rule | Present the Notes statement as current and undated, alongside the New finding, for example "Notes (undated, not contradicted by the newer finding): …". Remove "superseded" and "October 2026". Optionally ask the lead to clarify the definition's rule for statements that complement each other. | medium |
| 2 | BUG-02 · Status and reproducibility / Steps to reproduce | minor | The status line sends the developer to the local copy, but the first steps shown are Variants A/B. Those were run on the demo in October 2026, use dates now in the past and use the Double room (£150). The local reproduction used the TC-035/036/048 data (2027 dates, £100 rates). A developer on local who follows Variant A/B gets different numbers from the Actual result, and past dates bring in the open PO-2 question. The draft does not say which block to use on local. | Draft Status line; Variants A/B (dates 17/10/2026, 22/10/2026); local Actual result (£100 x -2 nights); PO-DECISIONS PO-2 | Above Variants A/B, add: "Variants A/B ran on the demo (Oct 2026, dates now past). To reproduce on the local copy, use TC-035/TC-036/TC-048 below." List this under Differences as an added note. | medium |
| 3 | BUG-02 · Related / Found by | minor | "TC-030" refers to v2 TC-030. In the execution-copy.csv the draft cites for the other cases, TC-030 is "Several invalid fields at once, then corrected", which has nothing to do with this bug. A developer who looks it up finds the wrong case. Writing "(v2, …)" helps, but the ID sits in the same list as the current suite IDs. | Draft Related "TC-030 (v2, …)"; execution-copy.csv TC-030 row | Under Related, write "v2 TC-030 (earlier suite version; not TC-030 in execution-copy.csv)", or move it out of the Test cases line. | medium |

### 1. Comments: BUG-03

| # | Draft section | Severity | What is wrong | Evidence | Concrete fix | Confidence |
|---|---|---|---|---|---|---|
| 1 | BUG-03 · Status and reproducibility / Differences | major | The draft reports "Not reproduced on local" but does not say that the local re-test (TC-038) was not the reported path. TC-038 starts from /reservation/1 (Single) with April 2027 dates and does not submit a booking. The reported path starts from /reservation/3 (Suite) with 2026-10-17/18 dates and submits at step 5. The "booking fails" part was never re-tested on local, according to the file. A lead or developer could read the non-reproduction as covering the whole report and lean toward "fixed in this build". | BUG-03.md steps 1 and 5 vs Re-test section (TC-038 only); execution-copy.csv TC-038 Notes "This case does not submit a booking" | Under Status and Differences, add: "The bug file reports only TC-038 on local (from /reservation/1, 2027 dates, no submit). The file's path (from /reservation/3, with submit) has no local result." Do not claim it was never run; say the file reports no result. | medium |
| 2 | BUG-03 · Steps to reproduce | minor | Steps 1 and 5 use 2026-10-17/18, which is now in the past. When the demo is back, the verification this ticket waits for will submit a past-dated booking. If the dates are then kept (bug fixed), the submission could still fail for a past-date reason (PO-2 open, CAND-08) and look like a reproduction of "booking fails". The draft does not flag this. | BUG-03.md step 1 URL; today 2026-12-01; PO-DECISIONS PO-2 | Keep the steps word for word, but add under Differences (and as a note above the steps) that the dates are now past and that the verifier should use future dates or judge only steps 1–4. | medium |

### 2. Summary

Ready for the QA lead's approval: **yes after fixes** (both drafts).

Counts: blocker 0, major 2 (one per draft), minor 3 (BUG-02: 2, BUG-03: 1).

Checks that passed with no comment:
- Summary format, module (Availability for BUG-02, Rooms for BUG-03, both per the definition's table) and length under 120 characters.
- Priority and severity copied from the files.
- Labels: env labels match the environments where the failure was seen, and `needs-po-decision` is correctly absent.
- Component copied.
- TC-035/036/048/038 preconditions, steps, data and expected results match the CSV word for word.
- Expected-result basis named (AC11/AC2, AC12).
- Cause for BUG-03 is kept as "Possible explanations".
- Evidence captions match the files.
- English only, both drafts are BUG items, and no secrets.
- The BUG-03-failed.jpg screenshot shows form values; they look like tester-entered data, and the draft does not copy them.

What I could not check:
- **Jira (needs verification):** I have no Jira access. I could not confirm the JQL results, that SM-4 exists, or what the BUG-02 draft says SM-4's Related section contains ("Path B and C also show a wrong price…", shared TC-036/TC-048). I also could not confirm that BUG-03 has no duplicate.
- **Evidence folder (needs verification):** I cannot list bugs/evidence/, so I opened only the four files the bug files link. If other BUG-02-* or BUG-03-* files exist (for example local re-test screenshots), the drafts' "file evidence for the demo only" statements would need rechecking.
- **GitHub:** I could not confirm that the GitHub links resolve on `main`. The drafts correctly leave this to the lead.
- **CAND-13:** I could not check it because bugs/CANDIDATES.md was not given. The BUG-02 draft describes it only in the bug file's words.

Severity and confidence follow the checklist's own definitions.

Context note: this session carried project documents (names only, not opened) and a user memory snapshot. I did not use either for this review, and nothing in them shaped the comments.
