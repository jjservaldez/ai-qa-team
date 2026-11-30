# Checklist: API test design (v1)

Use for: the API test cases (`api/test-cases.md`) and, when given, the collection or its generator.
Inputs that go with it: the design, `api/endpoint-map.md`, `reviewer/inputs/story-and-acs.md`, and optionally the collection, `api/generator/` and the bug and candidate lists.

Written from the findings of `reviewer/results/api-test-cases-review-a.md` and the two API run reviews (2026-11-29).

## What to check in every case

1. **Marker and verdict.** Every part of the expected result is marked (`[AC]`, `[Conv]`, `[ACn, assumption]`, or a security check without an AC), and the verdict for a mismatch follows the suite's written rule. A 5xx to client input is a Fail. Flag per-case exceptions to the rule.
2. **Weak oracle.** Imagine a realistic defect in exactly what the case is about (a 500 with an empty list, a stored booking with shifted dates, a message that doesn't name the field). Would the case still pass? Say which defect slips through.
3. **Claims the sources don't support.** Field names, status codes, response shapes or behavior that the endpoint map and the ACs don't state, used as if confirmed. Code-derived claims are hypotheses (H-n) until a run confirms them.
4. **"Nothing stored" and counting.** Checks that something was or wasn't stored use a before/after snapshot of every booking id in every room (plus rooms 0 and 999), not a filter by exact dates, and compare the stored values when one booking is expected.
5. **Data and dates.** Dates are relative to one run date D, computed once. Every case that can create a booking has its own room and nights in the window map, with a free night on each side, and the case row matches the window map. Data is literal and typeable.
6. **Dependencies and run order.** A case that needs another case's data or token says so, and gets it from the suite's own setup. Check what happens when a suite runs alone, and when an earlier case fails or leaves data behind.
7. **Hygiene.** A booking created by a defect is deleted at once. Cleanup before and after each suite covers every side effect the suite can cause (bookings, dateless bookings, inbox messages), and only what the suite created.
8. **Traceability.** Every case names an existing ticket (bug, candidate, PO question, backlog item) or `none`. The suite (Smoke or Regression) and the AC links match what the case tests.

## After the case-by-case pass: the suite as a whole

- ACs with no API case, or only happy-path coverage.
- Layer isolation: for each Fail the suite expects, is there a case that shows which layer (BFF or service) it comes from?
- Security: authentication on admin endpoints, data exposed without a token, tokens or passwords in logs.
- Concurrency, retries and timeouts, very long values, special characters.
- If the collection or generator is given: every check-name tag matches its design marker, and every case in the design exists in the collection.

## Output (this checklist)

Same as `ui-test-cases.md`: comments table (`Case | Check # | Severity | Comment | Reason / evidence | Suggested fix | Confidence`), suite-level findings with "applies" / "does not apply", and a summary. Severity: **blocker**: a defect would pass, or the case can't run; **major**: two runs could reach different verdicts; **minor**: clarity or traceability.
