# Checklist: UI test cases (v1)

Use for: test cases written by the Designer (`runs/vN-runK.md`, `test-suite/*.csv`).
Inputs that go with it: the test cases, `reviewer/inputs/story-and-acs.md` and `reviewer/inputs/ui-map.md`.

**v1 is the reviewer's original checks and output, moved here word for word** (2026-11-29). Reviews v1-run1 to v5-run2 were made with this exact text, so new reviews stay comparable with them.

## What to check in every case

Work through the suite case by case. For each case, check:

1. **Duplicates.** Does another case test the same scenario with different wording or data that doesn't change the outcome? Name both case IDs.
2. **Ambiguous steps.** Could two testers follow the steps and do different things? Look for actions without a "how" (navigate, go back, select, return) and checks without a "where" (shows, displays, is visible).
3. **Weak oracle.** Apply this test: imagine a realistic defect in exactly what this case is about. If a tester follows the expected result literally, would they mark Fail? If the case would still pass (for example, it only says "the action does not succeed", and a crash or an error page would also satisfy that), the oracle is weak. Say which realistic defect would slip through.
4. **Claims about the UI that the sources don't support.** Any button, label, message, layout or behavior in the steps or the expected result that is not in the UI map or the ACs. Mark it as unsupported. Do not call it wrong unless a source contradicts it.
5. **Unusable test data.** Data that can't be typed as written (escaped characters, placeholders, line breaks inside values), lengths that miss the intended boundary, dates that will expire or depend on the day of execution without saying so, data that collides with another case's data.
6. **Hidden dependencies.** A case that only works if another case ran first, or that relies on state it doesn't set up in its preconditions.
7. **Traceability and category.** The AC links and the category (happy path, negative, edge/boundary, security, UX) match what the case actually tests.
8. **Expected result vs. the ACs.** The expected result follows the ACs. Where the ACs are silent, the case should say it is an assumption.

## After the case-by-case pass: the suite as a whole

- **Coverage gaps:** ACs with no case, or only happy-path coverage.
- **Conditions the suite ignores:** slow or dropped network, errors from the backend, the time of day and time zones, two sessions acting on the same data, refresh/back during or after a submit, data that looks valid but isn't (apostrophes, accents, emoji, very long values).
- For each gap, say whether it applies to this application, based on the sources. If it doesn't apply, say why in one line instead of skipping it silently.

## Output (this checklist)

### 1. Comments table

One row per comment, ordered by case ID:

| Case | Check # | Severity | Comment | Reason / evidence | Suggested fix | Confidence |
|---|---|---|---|---|---|---|

- **Severity:**
  - **blocker:** the case can't be executed, or a defect would pass undetected;
  - **major:** testers could reach different results;
  - **minor:** clarity or traceability.
- **Confidence:**
  - **high:** the sources show it directly;
  - **medium:** a reasonable reading of the sources;
  - **low:** needs verification in the app.

### 2. Suite-level findings

Coverage gaps and ignored conditions, each one with "applies" / "does not apply" and a one-line reason.

### 3. Summary

- Cases reviewed.
- Comments by check number and by severity.
- What you could not check, and why.
