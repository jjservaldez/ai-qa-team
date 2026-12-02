Checklist: bug-report v2 (Jira ticket draft)

Inputs: everything the checklist lists was provided. I did not list the folder `bugs/evidence/`. I opened the three evidence files that the bug files link by name: `BUG-04-form.jpg`, `BUG-04-confirmed.jpg` and `BUG-05-errors.jpg`. Neither draft is unfinished.

## BUG-04: /home/claude/ai-test-case-agent/bugs/jira/BUG-04.draft.md

### 1. Comments

| # | Draft section | Severity | What is wrong | Evidence | Concrete fix | Confidence |
|---|---|---|---|---|---|---|
| 1 | BUG-04 · Fields → Priority | minor | other: The value "Low (needs product decision)" is copied word for word as the rule requires, but it is not a valid Jira priority. Whoever creates the ticket will have to cut it down to "Low", which means changing a value the lead set, without a record. | BUG-04.md Priority row; reporter.md §2 Priority | The lead confirms that the Jira field is set to `Low`. The words "(needs product decision)" stay in the Status line, where they already are, and go under Differences. | medium |
| 2 | BUG-04 · Steps → TC-017 Notes | minor | The note inside the ticket says "Until the rule is confirmed this case fails and is tracked as BUG-04". The ticket's own Status section says the verdict is **Question**, not Fail. A developer gets two different answers on whether this is a confirmed defect. The draft only flags the conflict under Differences, which is not part of the Jira text. | execution-copy.csv TC-017 Notes; BUG-04.md last paragraph; PO-DECISIONS.md PO-1 and its header (verdict Question) | Before creating, the lead either corrects the CSV note or approves adding one line in the ticket under the TC-017 heading: "Verdict is Question pending PO-1; see Status". The quote itself stays word for word. | high |

Everything else matches the sources. Steps, expected and actual results are word for word from BUG-04.md and the TC-017 row in the CSV. The summary uses the bug file's title. Module Booking, Layer UI, under 120 characters. Labels `severity-medium`, `env-demo`, `env-local` and `needs-po-decision` match the README status. Component is copied. The expected result rests on "no AC; see PO-1". The evidence captions are the bug file's own, and both screenshots match them: the form shows Jos123 / 123123423 / test@test / 12312322222 and a leftover phone-length message, and the confirmation shows 2026-10-17 - 2026-10-18. No secrets.

## BUG-05: /home/claude/ai-test-case-agent/bugs/jira/BUG-05.draft.md

### 1. Comments

| # | Draft section | Severity | What is wrong | Evidence | Concrete fix | Confidence |
|---|---|---|---|---|---|---|
| 1 | BUG-05 · Status and reproducibility | major | The Status line says "the bug reproduces on the local copy" without any limit. The ticket title, though, includes "generic failure message", and Actual result bullet 3 covers "Failed to create booking". That part only happens through BUG-03, which the README marks **"Not reproduced on local"**. The draft gives no steps to trigger it, the demo is down, and the local re-test table does not list that message. A developer would try to reproduce the whole title on local and fail on that part. The reporter rule says that when a bug was not reproduced somewhere, the Status section says so first. The draft mentions this only under Differences, which is not in the Jira text. | README.md table rows BUG-03 and BUG-05; BUG-05.md Actual result bullet 3 and re-test table (no "Failed to create booking"); reporter.md §2 "If the bug was not reproduced somewhere, say it here, first" | Add one line first in Status: "The 'Failed to create booking' part depends on BUG-03, which was not reproduced on the local copy (README, 2026-11-26), and the demo is down; only the field-name messages reproduce on http://localhost:3003." | high |
| 2 | BUG-05 · Actual result | minor | The bullets "Step 3 shows 7 messages" and "Step 4 shows only…" refer to Path 1. In the draft, though, they come after ten test cases that each have their own numbered steps (for example TC-029 step 3 is also an all-empty submit). A reader can't tell which "Step 3" is meant. The BUG-04 draft avoids this by prefixing "Demo (2026-10-17):". | Draft Actual result section; BUG-05.md Actual result | Prefix the bullets with "Path 1 (demo, 2026-10-17):" and leave the quoted text unchanged. | high |

Everything else matches the sources. Path 1 and its note are word for word. I compared TC-019, 020, 021, 023, 024, 027, 028, 029, 030 and 050 (preconditions, steps, test data, expected result, notes) field by field with the CSV, and they match apart from formatting. Joining the test data onto one line is listed under Differences. The local-URL notice is present. The expected result rests on AC8 as clarified by QA, with PO-6 pending. Leaving out `needs-po-decision` is correct, because the README status does not say "Needs PO decision". The Cause section quotes the dated 2026-11-29 statement and lists the 2026-10-17 "looks like" note as superseded. The screenshot `BUG-05-errors.jpg` shows exactly the 7 messages in the quoted order. No secrets; the only personal data is test data.

On the open question in the draft's Differences about label `env-local-api`: I think the label is correct. BUG-05.md reports API-020, 021, 022 and 024 as Fails on the same symptom ("without the field name"; "One root cause, four Fails"). So the failure itself was seen through the API, not only its cause. Under reporter.md §2 Labels, that environment gets a label. The lead decides.

## 2. Summary

**Ready for the QA lead's approval:** BUG-04: yes after fixes. BUG-05: yes after fixes.

**Counts:** blocker 0 · major 1 (BUG-05 #1) · minor 3 (BUG-04 #1 and #2, BUG-05 #2). Severity and confidence use the checklist's own scale.

**What I could not check, and why:**
- **Duplicate searches in Jira** (both drafts): I have no access to Jira, so the JQL results and the claim that SM holds only SM-4 need verification.
- **Whether the linked files are on `main` on GitHub:** this needs git or GitHub access. Both drafts correctly leave it to the lead.
- **The local copy on port 3003:** whether a developer who builds the upstream repo at `efe2deb` gets the app at http://localhost:3003 is not stated in any source I was given. Needs verification.
- **BUG-05's API evidence:** the API-xxx cases, the `runs/api/` reports and the API test cases file were not provided, and BUG-05.md links none. The API claims are checked only against the bug file's text.
- **The evidence folder:** I could not list `bugs/evidence/`. I can't rule out other BUG-04 or BUG-05 files there that the bug files don't link.
- **Context outside the review:** my context also held the user's memory snapshot and the attached project's list of document names. I did not use either.
