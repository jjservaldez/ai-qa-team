Checklist: bug-report (Jira ticket draft) v1

Work reviewed: /home/claude/ai-test-case-agent/bugs/jira/BUG-01.draft.md
Sources: /home/claude/ai-test-case-agent/bugs/BUG-01.md, /home/claude/ai-test-case-agent/bugs/README.md, /home/claude/ai-test-case-agent/bugs/PO-DECISIONS.md, and the four images in /home/claude/ai-test-case-agent/bugs/evidence/ (BUG-01-a-crash.jpg, BUG-01-a-spinner.jpg, BUG-01-b-crash.jpg, BUG-01-c-crash.jpg).

### 1. Comments

| # | Draft section | Severity | What is wrong | Evidence | Concrete fix | Confidence |
|---|---|---|---|---|---|---|
| 1 | Evidence (`runs/api/` link) | blocker | The draft links the whole `runs/api/` folder. The README says this folder holds the Postman/Newman runs, and Newman reports can contain the login body or a token. I was not given the folder, so I can't tell whether the link exposes a secret. | README "Local API … Postman/Newman … (`runs/api/`)"; draft Evidence, last bullet | Before the ticket is published, the lead checks the folder's contents. Then either link only files that are known to be clean, or drop the folder link and cite the case IDs alone. | low (needs verification) |
| 2 | Environment(s) / Steps to reproduce | major | A developer can't reproduce this from the ticket. Paths A–C run only on the demo, which the README says has been down since 2026-11-23. The ticket doesn't say the demo is down. The six local cases (TC-031…TC-048) appear as IDs only, with no steps and no link to the test cases, so the local re-test can't be followed. The local environment has a commit hash but no repository URL for restful-booker-platform. | README Environments: "Down since 2026-11-23"; draft line 42; Differences item 1 | Say in Environment(s) that the demo is down. Link the test-case file for the TC IDs, or have the lead add local steps to BUG-01.md. Add the upstream repository URL next to commit `efe2deb`. | high |
| 3 | Steps to reproduce (Path A, B, C) | major | Every path uses October 2026 dates, which are now in the past. The README says state-dependent bugs were reproduced with far-future dates to avoid interference. PO-2 (are past-date bookings allowed?) is still pending. A developer who replays these dates today could get a different result, such as a past-date rejection, and never reach this crash. | README "Notes on this environment"; PO-DECISIONS PO-2; draft lines 27, 33, 38 | Ask the lead to add a line to BUG-01.md saying the dates were the run dates and to use future dates. Mirror that line in the ticket. The Reporter should not change the dates alone. | medium |
| 4 | Fields (Labels) | major | The label `needs-po-decision` is not supported by the sources. The README status for BUG-01 has no "Needs PO decision", while BUG-04 and BUG-07 do. PO-DECISIONS applies that status when behavior has no AC behind it, and BUG-01 rests on AC10/AC11. PO-7 is a question about the API contract and does not decide the expected result. So the Reporter chose this label, not the lead. | README status table row BUG-01 vs BUG-04/BUG-07; PO-DECISIONS intro and PO-7; draft line 12 | Remove `needs-po-decision`, or get the lead to confirm it and record that in BUG-01.md. Keep PO-7 under Related. | medium (label definition not given to me) |
| 5 | Evidence | major | The ticket claims three environments (Demo, Local, Local API), but there are evidence files only for the Demo. The local network and console capture ("E2") and the API results are described in text with no file. The draft admits this in Differences item 2, but the ticket itself doesn't tell the developer. | BUG-01.md "Evidence (network + console, E2)" has no file; checklist check 5; draft Differences item 2 | If the E2 captures exist as files, attach them. If not, add a line in the ticket's Evidence section saying the Local and Local API evidence is text only. | high |
| 6 | Evidence (all links) | major | Every link points to `github.com/jjservaldez/ai-qa-team/...`. None of the sources names this repository, and the local folder has a different name (`ai-test-case-agent`). I can't confirm that the links resolve, that the files are pushed, or that the repository is public. If the links are broken, the ticket has no evidence at all. | Draft lines 62–67, 83; no repository URL in any source | Check every link on the live repository before approval, or attach the four screenshots to the Jira issue directly. | low (needs verification) |
| 7 | Cause | minor | The draft writes "Status in the source file: **confirmed** by network + console evidence". BUG-01.md says "no longer only a hypothesis". "Confirmed" comes from the README status table. The draft then claims it keeps "the file's own wording", which is not the case. | BUG-01.md line 71; README BUG-01 row; draft lines 70, 89 | Quote BUG-01.md ("no longer only a hypothesis"), or name the README as the source of "confirmed". | high |
| 8 | Cause / Related | minor | The draft drops the API evidence that reversed dates and 0-night ranges return the same 409 body (API-015, API-016). That is a direct API route into the crash. In the draft, API-015 and API-016 appear only as bare IDs, and Differences doesn't mention the omission. | BUG-01.md API evidence, "Other ways in"; draft lines 73–80 | Add the "Other ways in" bullet to the Cause section, or list the omission in Differences. | high |
| 9 | Fields | minor | The source fields Component ("Room page → 'Book This Room' panel"), Reproducibility ("Always (3 different paths)") and Found by are left out of the ticket. Differences doesn't list these omissions. Component in particular is what routes the ticket to the right team. | BUG-01.md field table, lines 7, 9, 11 | Add Component to Fields and Found by to the Description, or list the omissions in Differences. | high |
| 10 | Description (omitted note) | minor | The draft leaves out "Not caused by the demo's data reset: path A was repeated immediately after a confirmed booking." The README calls data resets a known source of noise on the demo. Without this note, a developer could dismiss path A as a reset artifact. The omission is disclosed, but nothing is gained by it. | BUG-01.md line 59; README "Notes on this environment"; draft Differences item 3 | Put the note back under Path A. | medium |

### 2. Summary

Ready for the QA lead's approval: **yes after fixes**. Comment 1 must be resolved before anything is published.

Counts: blocker 1 (low confidence, needs verification), major 5, minor 4.

Checks that passed:
- The summary has the ID and is about 65 characters.
- Priority High matches the source.
- `severity-high` matches the lead's Severity High.
- Steps, expected result and actual result match BUG-01.md word for word.
- The expected result names AC10/AC11 and PO-7.
- The duplicate search is described, with its JQL and result.
- Each screenshot matches its description: the URLs for a-crash, b-crash and c-crash are correct, and a-spinner shows `/reservation/3` with no dates and a spinner in the panel.
- No secret appears in the draft. The only personal data is the test data from the source.

What I could not check, and why:
- **The text of AC10/AC11.** The user story was not given, so I can't confirm that the ACs say what the expected result claims.
- **The label definition.** No definition file was given, so comment 4 rests on the README and PO-DECISIONS only.
- **The contents of `runs/api/` and `api/test-cases.md`.** Not given (comment 1, and the API claims in Cause and Related).
- **Whether the E2 network and console captures exist as files.** Not given.
- **The GitHub link targets and the Jira duplicate search result.** Checking them needs network or Jira access, which I didn't use.
- **BUG-02.md, CANDIDATES.md (CAND-15, CAND-18) and the TC-0xx test cases.** Not given, so the cross-references under Related are unverified.

Severity and confidence follow the checklist's definitions.

My context also contained the attached project's document list and user memory. I did not use either in this review.
