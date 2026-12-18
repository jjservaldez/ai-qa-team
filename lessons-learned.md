# Lessons Learned

Running log of lessons from building and evaluating the AI test-case agent. Each entry: what happened, the lesson, and how it changes the work.

## Exploration and requirements

### L-01 · Acceptance criteria must come from the real app, not assumptions
**What happened:** The first instinct was to write ACs for the Shady Meadows booking form from what a booking form "usually" does.
**Lesson:** ACs invented without looking at the app make the agent generate tests for rules that don't exist, and the evaluation becomes meaningless.
**Applied:** ACs were derived from five recorded exploratory sessions, and the README states they come from exploration, not official requirements.

### L-02 · In exploration, submit after every change
**What happened:** In one session, invalid names ("Jose123123", symbols) and "test@test" were typed but corrected before clicking "Reserve Now". Only the last state was submitted, so we couldn't tell whether the app accepts those values.
**Lesson:** An input you type but never submit tells you nothing about validation.
**Applied:** Follow-up sessions submitted after each invalid value.

### L-03 · Re-test state-dependent bugs immediately
**What happened:** A second booking of the same dates in the Double room was confirmed 10 minutes after the first, which looked like a double-booking bug. The demo resets its data periodically. When retested right after a confirmed booking (Suite), the duplicate was blocked.
**Lesson:** On shared or demo environments, a state-dependent "bug" can be a data reset. Reproduce it with no time gap before reporting.
**Applied:** The double-booking finding was withdrawn and replaced by the real issue (the page crashes instead of showing a message).

### L-04 · Update conclusions when new evidence appears
**What happened:** Email was first recorded as "only checks not empty" because "test@test" was accepted. A later session showed "test.com" is rejected with "must be a well-formed email address".
**Lesson:** One accepted value doesn't prove there is no validation. The rule was permissive, not missing.
**Applied:** AC6 and the findings were corrected.

### L-05 · Group symptoms by likely root cause
**What happened:** The page crashed in two different flows: booking dates already taken, and booking with Check Out before Check In.
**Lesson:** Two crashes with the same pattern (backend rejects, frontend doesn't handle the error) are one bug with two reproduction paths. One report with both paths is stronger than two separate reports.
**Applied:** Merged into BUG-01.

## Evaluating the agent

### L-06 · Run the agent in a clean context
**What happened:** The chat where the exploration happened already knew every bug.
**Lesson:** Generating test cases in that same context would leak the answers and inflate the results.
**Applied:** Prompt v1 was run in a new chat with no project context.

### L-07 · The agent finds the right scenarios but writes weak oracles
**What happened:** v1 generated cases that reach 3 of the 5 known bugs (TC-014, TC-015, TC-016), but their expected result was only "the booking is not created". A page crash also produces no booking, so a tester following the case literally would mark Pass.
**Lesson:** Coverage of scenarios is not the same as the ability to detect defects. The expected result (the test oracle) decides whether a bug is caught.
**Applied:** Added the metric "Expected result strong enough" and planned v2 to require checks on user-facing messages, no error page, and price consistency.

### L-08 · Separate agent misses from requirement gaps
**What happened:** No v1 case caught BUG-04 (names accept digits only), but no AC said names must be letters.
**Lesson:** A miss can come from the agent or from incomplete requirements. Classifying each miss avoids blaming the agent for a gap in the input.
**Applied:** Misses are tagged as "agent miss" or "AC gap" in the evaluation.

### L-09 · Polished AI output lowers the reviewer's guard
**What happened:** The first manual review of the 40 v1 cases scored 40/40 on validity, executability, no hallucination, no duplicates and correct category. A peer review then found two duplicates (TC-029 = TC-002, TC-007 ≈ TC-001), ambiguous steps (TC-002, TC-029, TC-032, TC-036) and 5 weak oracles.
**Lesson:** Good formatting, fluent English and correct arithmetic make AI output look finished. A perfect score across the board is a signal to review again, not a result.
**Applied:** Every review now gets a second pass that looks specifically for duplicates, ambiguity and weak oracles.

### L-10 · Define custom metrics explicitly
**What happened:** "Expected result strong enough" was unclear until it was tied to a concrete question.
**Lesson:** A metric you invented needs a written definition, or reviewers will score it differently.
**Applied:** Definition: *imagine a realistic bug in what the case tests; if a tester follows the expected result literally, would they mark Fail?* Based on the test-oracle concept and the logic of mutation testing.

### L-13 · Improve the prompt with general heuristics, not the known answers
**What happened:** While writing v2, the easy fix was to tell the agent "check that the price is never negative" or "test the Similar Rooms link", which would catch BUG-02 and BUG-03 directly.
**Lesson:** Hints that describe the known bugs inflate the score on this app and teach nothing that transfers to the next one. That is overfitting the prompt to the test set.
**Applied:** v2 uses generic heuristics ("derived values must stay consistent with the inputs", "for rejected actions, check message, no error page, page still usable").

### L-14 · Change one variable per prompt version
**What happened:** v2 could have added both new instructions and a map of the UI (button names, the Similar Rooms section, URL parameters).
**Lesson:** If two things change at once, you can't tell which one moved the results.
**Applied:** v2 changes only the instructions; the user input is identical to v1. A UI map, if needed, goes in v3.

### L-15 · Keep documentation out of the prompt file
**What happened:** The v2 prompt file started with a "Changes from v1" note that said the hints were "not descriptions of the known bugs". Pasting the whole file would have told the model that known bugs exist. Caught by Jose before running it.
**Lesson:** Anything in the file you paste is part of the prompt. Notes for humans can leak information or bias the model.
**Applied:** Prompt files now hold only the text sent to the model; version notes moved to `prompts/CHANGELOG.md`.

### L-16 · One run is not a measurement
**What happened:** v2 was run twice with the identical prompt. Both runs detected 4 of 5 known bugs, but only run 1 tested names with digits only (BUG-04 scenario). Run 2 never generated it.
**Lesson:** LLM output varies between runs. A result from a single run can over- or under-state what the prompt does.
**Applied:** Each prompt version is run at least twice, and results report both runs plus the overlap between them.

### L-17 · A prompt fix can create a new failure mode
**What happened:** v2 told the model to "state where the tester must look" to make oracles concrete. Without a description of the UI, it named verification points it could not know ("the calendar highlights the selected dates", "the dates are shown as unavailable") without flagging them as assumptions. Three cases were first scored as hallucinations; two were reversed after re-checking the app (see L-20), and one was confirmed (booked dates are not marked on the calendar).
**Lesson:** Every instruction has side effects. Re-run the whole rubric after each change, not only the metric you were trying to improve.
**Applied:** v1 vs v2 compares all metrics. v3 gives the model a UI map so it doesn't have to guess.

### L-18 · Check output formatting, not only content
**What happened:** In both v2 runs, the script-injection test data came out HTML-escaped (`&lt;script&gt;`). It reads fine in a rendered table, but a tester copying it would type the escaped text and the test would check nothing.
**Lesson:** LLM output can be correct in meaning and broken as an artifact. Test data has to be usable exactly as written.

### L-19 · Ask "what made you think that?" before changing a score
**What happened:** TC-026 and TC-030 were first scored as not executable. TC-026 needed the precondition from another case to make sense; for TC-030, the reviewer didn't expect the app to accept the same date for Check In and Check Out, then checked it in the app and found it does.
**Lesson:** A reviewer's "N" often points at something real (here, a cross-case dependency and an untested assumption about the app). Asking for the reason before overriding it surfaces those, and checking the app settles doubts better than arguing.

### L-20 · The reviewer can be wrong too: check the app
**What happened:** The peer review marked TC-001 and TC-004 as hallucinations because "the room calendar doesn't highlight the selected dates". That came from an earlier recording where the selected range was in December while the calendar showed October. A later recording with dates in the current month showed the calendar does mark the selected nights ("Sel…"). The two scores were reversed and the UI map for v3 was corrected before running it.
**Lesson:** An observation from one session can be an artifact of that session's data. Before a review claim becomes a score, or a fact goes into a prompt, confirm it in the app.

### L-21 · Two observations that contradict each other are not a reproduction
**What happened:** In one session, the booked room disappeared from the home page after "Return home". In the next session, the same steps showed all three rooms, and a different room disappeared when checking today–tomorrow. The app is a public demo where other people book the same default dates.
**Lesson:** When the same steps give different results and the environment is shared, the likely cause is the data, not the code. Calling it "reproduced" would put a weak bug in the portfolio.
**Applied:** Logged as an observation (OBS-01), not a bug. A bug needs consistent steps and results in data you control.

### L-22 · Score the test case, not the app
**What happened:** v3 TC-036 (same-day Check In and Check Out) expects a clear message. In the app no message appears, so the first review marked the case as not executable and as a hallucination.
**Lesson:** When the app doesn't do what a correct expected result says, the test fails, and that is the test doing its job. The rubric judges whether the case is valid, runnable and well-specified, not whether the app passes it. The real issue in TC-036 was elsewhere: its price check guarded against the wrong value (£140) instead of the actual risk (0 nights, £40 in fees).

### L-23 · The AI suite was strong on data and weak on "things going slightly wrong"
**What happened:** A gap analysis of v3 against 10 scenarios AI usually misses (from a post by Raghvendra Singh, QA II @ Amazon) found:
- **Covered (3):** unusual data, Back/refresh, two tabs.
- **Partial (2):** double click without a slow network; stale form.
- **Gaps (3):** time zone/midnight, network timeout while submitting, partial API failures.
- **Not applicable (2):** permissions, old data with new code.

**Lesson:** The agent covers what the requirements describe. Failures of the network, the clock and other services are not in the ACs, so it doesn't think of them unless asked.
**Applied:** v4 added environment failures to the real-user scenarios and asked the agent to list what it did not cover and why.

### L-29 · Per-case verdict rules create new contradictions; use one rule for the whole suite
**What happened:** v4 asked the agent to give every case one verdict rule, to say whether browser-level blocking counts as Pass, and to use "question for the product owner" when the ACs don't decide. The vague either/or oracles disappeared, but each case invented its own rule:
- A truncated field is called Pass in the notes and Fail in the inherited expected result.
- "No prompt = question for the PO" turned an AC12 violation into something that can never fail.
- Two cases judge a rejected apostrophe differently.

**Lesson:** This is L-17 again: a fix for one failure mode created another. Verdict rules written case by case drift apart. Consistency has to be defined once, at suite level.
**Applied:** Planned for v5: one suite-level verdict rule applied everywhere (rejected with a clear message = Pass; crash or error page = Fail; behavior the ACs don't define = Question), with "Question" never used to soften something an AC does require.

### L-30 · A second agent finds what the first one misses, but the severity call stays human
**What happened:** A read-only reviewer agent, run in a fresh context with only the cases, the ACs and the UI map, reviewed v1 twice.
- **Both passes found all 11 problems of the earlier review.**
- **The second pass repeated 6 of the 7 comments the QA lead had accepted from the first.**
- **Each pass added findings of its own.** One was a scenario that matches a real bug found during exploration (BUG-06), deduced from the UI map alone.
- **Severity was not stable.** The same finding was a blocker in one pass and major in the other.

**Lesson:** Two independent passes find more than one, and a reviewer with its own context doesn't share the generator's blind spots. Severity labels from an LLM are not reliable enough to act on by themselves.
**Applied:** The reviewer runs on every generated suite. The QA lead triages its comments and owns the final severity.

### L-31 · An attack payload has to be one that would actually fire
**What happened:** Every version used `<script>alert(1)</script>` to test script injection. The v4 review pointed out that a `<script>` tag inserted into a page as HTML does not run in modern browsers. A real injection bug would pass the test unnoticed. It suggested an event-handler payload (`<img src=x onerror=alert(1)>`) and checking the page's elements in DevTools.
**Lesson:** A security test is only as good as its payload. "No alert appeared" proves nothing if the payload could never have shown one.
**Applied:** Security cases use payloads that execute when rendered, and check the DOM as well as the visible page.

### L-32 · "Same steps as TC-0xx" copies the base case's data too
**What happened:** In v4 run 2 and v5 run 2, the negative cases for name, email and phone were written as "Same steps as TC-011", with only the Test Data changed. TC-011's steps contain its own data ("leave Firstname empty", "click into Lastname"). A tester who follows the steps literally leaves Firstname empty in TC-012 as well, gets an extra error and marks a Fail that isn't real. The reviewer flagged it as major in 8 cases.
**Lesson:** Referencing another case saves space, but the steps it points to must be generic. Steps that carry data make the shortcut inherit the wrong input. This is the same family as L-11 and L-29: whatever the tester has to fill in on their own, two testers will fill in differently.
**Applied:** Candidate rule for v6: a case may reuse another case's steps only if those steps contain no test data ("type the values from the Test Data column"); otherwise it writes its own steps.

### L-33 · A "Question" verdict still gets a ticket
**What happened:** On the local run, several behaviors had no AC behind them: digit-only names (BUG-04), a dead nav link (BUG-07), past dates (CAND-08), the check-out day shaded in the calendar (CAND-10) and padded names (CAND-11). The peer reviewer correctly turned two Fails into Questions, because no AC was broken. The QA lead's concern was that Question could read as "nothing to report", which leaves no QA evidence.
**Lesson:** The verdict and the ticket answer different questions. The verdict asks whether the app meets the spec. The ticket says QA observed something. A behavior with no AC still gets a ticket, with status "Needs PO decision". The PO's answer is written into the ticket, and that answer is the evidence. A clarification QA makes itself, like AC8 here, is also a question for the PO until it is confirmed.
**Applied:** Added a PO decision log (PO-1 to PO-6) to the bug reports. TC-017 and TC-052 are now Question, linked to their tickets. When the PO decides, the related cases become Fail, or their oracles are updated.

### L-36 · Save the agent's raw output byte for byte, from the transcript
**What happened:** On 2026-11-26 the main session saved the peer reviewer's output after removing a two-space indent. It declared the change, and the content was the same, but it broke the rule that raw output stays unedited. For the next reviews, the session copied the text straight from the subagent's transcript, without retyping it, and reported the file size.
**Lesson:** "Unedited" has to mean byte for byte. Small formatting changes look harmless, but once retyping is allowed, nobody can tell which differences came from the agent and which from the copy. Copying from the source, not from what the session shows, is what makes the file trustworthy evidence.
**Applied:** Review prompts now ask to save the output "byte for byte, including whitespace". The session copies it from the subagent's transcript and reports the size and any missing final newline.

### L-37 · One reviewer pass finds about half
**What happened:** On 2026-11-29 the reviewer was split into a shared core and checklists, and v5-run1 was reviewed again to check that nothing was lost. The two checklist passes gave 10 and 14 comments against 21 in the original review, and had only 6 findings in common. A control pass with the original text, the same day, gave 15 and found 11 of the original 21. Between them, the two checklist passes found 18 of the 21.
**Lesson:** The drop came from the sample, not from the change. One pass of an LLM reviewer catches roughly half of what several passes find, and which half changes from run to run. Comparing single passes (one version against another, or before and after a prompt change) measures noise as much as quality.
**Applied:** Two passes per deliverable when the result matters (a Designer version, a run that decides a gate), with the QA lead triaging the union. Any change to the reviewer is checked against a control pass made the same day. Differences under about 10 comments between single-pass reviews are read as noise. Details: `reviewer/results/checklist-trial-v5-run1.md`.

### L-38 · A status word loses its meaning when it loses its qualifier
**What happened:** On 2026-12-02 the Documenter's first closing report called CAND-15 and CAND-18 "High". The sources disagreed: `bugs/CANDIDATES.md` had "High" in a "Proposed severity" column, the API triage said the candidates' severities were "pending (QA lead)", and `bugs/README.md` called CAND-18 one of "the two High ones". The Documenter dropped the qualifier and took the strongest version. Both Peer Reviewer passes flagged it as a blocker.
**Lesson:** "Proposed High" is not "High", and a column that holds proposals invites exactly this mistake. A severity in a QA repo should be either the QA lead's decision, with a date, or explicitly not set. When two sources disagree on a status, the dated decision of the lead wins, and an agent never resolves the conflict by picking one.
**Applied:** On 2026-12-02 the QA lead set the severity of every candidate (CAND-18 confirmed High; CAND-16 Low and CAND-17 Medium, which had none). The candidates table now has one column, "Severity (QA lead, 2026-12-02)", instead of "Proposed severity". The Documenter's definition already forbade upgrading status words; the docs checklist (`reviewer/checklists/docs-page.md`, check 2) treats it as a blocker.

## Running the tests

### L-39 · What can be checked mechanically is not left to the reviewer
**What happened:** In the API design reviews of 2026-12-02 to 2026-12-07, every round found more places where a check's verdict tag (Fail or Question) disagreed with the marker of its design row. Five rounds in, the list was still growing: a reviewer reads rows one by one and finds about half of what is there (L-37). The first script written to check it was weaker than claimed, and the next review found that too.
**Lesson:** When a rule can be stated exactly, make it a script, put the convention it relies on in writing, and test the script by planting mistakes. Keep the reviewer for judgment, and write down what the script can't see, so nobody reads its "OK" as more than it is.
**Applied:** the marker convention in `api/test-cases.md` (design v3.9), `api/scripts/check-markers.py` with its mutation tests (11 planted mistakes caught, 3 known misses listed), and `api/scripts/selftest-dates.js`, on branch `api-design-markers` (task 02). Running them in CI is task 07.

### L-40 · Keep the state of the work in the repository, not in the session
**What happened:** This conversation was cut off and summarized several times, and the work paused for days at a time. Each restart began by rebuilding the state from a summary: which branch held what, which decisions were open, what came next. The API design change that started on 2026-12-02 as "add AC8 markers" ran to five design versions before anyone could see that it had grown, because nothing outside the session tracked it.
**Lesson:** The state of the work belongs in the repository, where any session or person can read it: a board with one card per task, its owner, its hand-off, its review and the lead's decision. If the board and a summary disagree, the board wins. Nobody approves their own work, and a task that outgrows its card becomes a parent with children, so growth is visible.
**Applied:** `tasks/board/` (2026-12-17), adapted from Carlos Ollés's board and skills (`tasks/README.md` names the sources). The API design work is task 01 (parent) with children 02 to 06.
### L-24 · Check that the environment is healthy before starting a run
**What happened:** On 2026-11-23 the run started and only then showed that every room page loaded forever. `GET /api/room/{id}` was returning 500 while the home page and `GET /api/room` worked fine.
**Lesson:** If the home page works, that doesn't mean the flow works. Without a health check, time goes into "running" cases that can only fail for environment reasons, and blocked cases can be mistaken for product failures.
**Applied:** The test plan's entry criteria require `GET /api/room/{1,2,3}` to return 200 before Smoke starts. Cases that can't run are marked Blocked with the cause and the time window.

### L-25 · An outage can still reveal a real product bug
**What happened:** During the outage, the browser console showed `SyntaxError: Unexpected token 'I', "Internal S"... is not valid JSON`. The frontend tries to read the plain-text error as JSON, the promise fails without being caught, and the spinner never stops.
**Lesson:** Keep two things separate. The 500 is an environment problem (not reported). The UI having no error handling is a product bug, and an outage is the only way to see it on a public demo. The console turned "I saw a spinner" into specific evidence.
**Applied:** Logged as CAND-09 with console and network evidence. TC-055 was added to cover it.

### L-26 · Fixed dates in test cases expire
**What happened:** By the time the suite was run, TC-001 (9–11 Nov), TC-002 ("today" = 19 Oct) and TC-004 (23–25 Nov) had dates that were in the past or about to be. Run as written, they would test past-date handling instead of the happy path.
**Lesson:** Test data with fixed dates has a shelf life. A case that expires quietly turns into a different test.
**Applied:** Dates moved in the execution sheet, TC-002 made relative to the execution day, "no past dates in the sheet" added to the entry criteria, and v4 asks for dates relative to the execution date.

### L-27 · Fix the execution copy, not the agent's original output
**What happened:** The expired dates appeared in the AI's original output ("v3-run1 test cases") and in the execution sheet.
**Lesson:** The agent's raw output is the evidence for evaluating it. Editing it to make it runnable erases what the agent actually produced.
**Applied:** Dates were changed only in "Execution - final suite". The raw runs stay as generated.

### L-28 · When an agent drives the browser, confirm that it can actually see the page
**What happened:** With the browser pane hidden, the page had a 0×0 viewport and the agent read an empty page, even though the HTML was loaded. Setting a 1280×900 viewport fixed it.
**Lesson:** An empty read from an agent can be a tooling problem, not an empty page. Before concluding anything, check the agent's own setup: viewport, network log and status codes.
**Applied:** Runs record the viewport and start by checking the network log, not only the visible text.

### L-34 · Tool versions are part of the environment
**What happened:** Setting up the local copy on 2026-11-25, Maven 3.10.2 rejected the POM version `2.2.${revision}` and the build failed. `build_locally.sh` kept going anyway, so the screen showed an unrelated error ("Unable to access jarfile"). Maven 3.9.14 built the same commit without changes. Separately, starting the app with `-e true` ran the project's own end-to-end tests, which created a room and bookings before the suite even started.
**Lesson:** Pinning the app's commit is not enough. The build tools, their versions and the start options decide whether the environment works and what data it starts with. When a build fails, read the build tool's own log, not the last line on the screen.
**Applied:** The environment table records the app commit and the tool versions (Java, Maven, Node, Claude Code, Playwright MCP). The app starts with `run_locally.sh` without `-e`. The health check confirms 3 seeded bookings before every run, and the Executor reads the app commit with `git rev-parse HEAD`.

## Writing test cases

### L-11 · Say where to verify
**What happened:** TC-002, TC-029 and TC-032 expect the room page to "show" the dates without saying where. The calendar does mark the selected nights ("Sel…"), but it always opens on the current month, so a range in a later month is only visible after clicking Next. The URL and the nights in the price summary are the reliable checks.
**Lesson:** An expected result needs a concrete place to look, or the tester has to guess.

### L-12 · Browser Back and in-app navigation are different tests
**What happened:** TC-032 says "return to the home page" without saying how.
**Lesson:** Browser Back can restore a cached page with old state, while a nav link reloads it. They exercise different behavior and should be separate cases.

### L-35 · Don't check messages by their position
**What happened:** TC-029 submits an empty form and gets 7 error messages. In the 25-Nov and 26-Nov runs, the same 7 messages came back in a different order. The server doesn't return them in a fixed order.
**Lesson:** An oracle like "the third message says X" passes or fails by chance. Check messages by content and by the field they belong to, not by their place in the list.
**Applied:** TC-029's oracle checks that each invalid field has a message that names it (AC8), in any order. New cases follow the same rule.
