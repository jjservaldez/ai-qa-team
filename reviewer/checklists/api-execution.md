# Checklist: API test run (v1)

Use for: an API run by the API Tester or the QA lead (`runs/api/<prefix>-*.md`, `*-cli.txt`, `*-notes.md`).
Inputs that go with it: the verdict table(s), the CLI log(s), the race report if any, the agent's notes, `api/test-cases.md`, `api/endpoint-map.md`, `reviewer/inputs/story-and-acs.md` and the triage file(s) with decisions in force. **Never the Newman JSON**: it holds the login body.

Written from the findings of the two API run reviews (2026-11-29).

## What to check in every case

1. **Verdict vs. rule.** The verdict follows the design's marker and the written verdict rule. Flag every check whose name tag (`[Fail]`, `[Question]`, `[Blocked]`, `[Info]`) doesn't match the design marker, even if nothing failed today.
2. **Checks that didn't run.** A case with no checks besides `[Status]`, a skipped request or a script error is Blocked, never Pass.
3. **Weak Pass.** A Pass that rests on a weaker check than the design requires (containment instead of equality, counting ids instead of comparing stored values, "a message" instead of "exactly one message").
4. **Evidence.** For each case the log shows the body sent (never the login body), the status, the response body and whether an auth header was sent. The race shows ids per round and which request got the 201. Missing evidence is a comment.
5. **Hypotheses.** Each outcome (confirmed, refuted, inconclusive, not tested) follows from cited log lines. One data point that can't tell two causes apart is inconclusive, not confirmed.
6. **Hygiene.** The run left nothing behind: cleanup checks passed, defect bookings were deleted, inbox messages from the run were removed and nothing else was. The race and anything run after 99 Cleanup are covered too.
7. **Accepted fixes.** Every fix accepted in earlier triage is present in this run. A fix that is missing is a comment, with the triage line.
8. **Environment and secrets.** The run header has the host, the commit read with git and the run date. No password, token or Cookie value appears in any file given.

## After the case-by-case pass: the run as a whole

- Every case in the suite's folders is in the table; counts and the gate line match the table.
- Root causes: Fails grouped as one finding share a ticket or layer-isolation evidence.
- New behavior is on a `NEW-CANDIDATE:` line, with evidence and layer, **without severity**.
- Data dependencies between cases: which verdicts change if another case fails.

## Output (this checklist)

### 1. Comments, by case ID

| Case | Severity | What is wrong | Evidence | Concrete fix | Confidence |
|---|---|---|---|---|---|

Add the check number in "What is wrong" when it helps (for example "Check 3:").

### 2. Accepted review comments vs. this run's evidence

One row per earlier accepted fix: present / missing / partly, with the evidence.

### 3. Hypotheses

One line per hypothesis the run touched, with the outcome and the log lines.

### 4. Hygiene and evidence gaps

### 5. Summary

Verdicts you would change (case, from, to, why), counts by severity, and what you could not check, and why.
