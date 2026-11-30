# Checklist: UI test run (v1)

Use for: a UI run report from the Executor or the QA lead (`runs/execution-*.md`, `runs/recheck-*.md`).
Inputs that go with it: the run report, the rows of `test-suite/execution-copy.csv` that were run, `reviewer/inputs/story-and-acs.md`, the evidence files the report cites (screenshots, snapshots), and the UI map if there is one.

Written from how the 2026-11-25 and 2026-11-26 run reviews applied the test-case checks to runs (see their headers). This is a review of a run, not of a suite: judge whether each verdict follows from the case and the evidence.

## What to check in every case that ran

1. **Verdict vs. oracle and ACs.** Does the verdict follow the case's oracle literally? A Pass that needs a judgment call against the literal oracle (wording, plurals, notation) is a comment, even when the call is reasonable. A verdict outside the run's written verdict rule is a major.
2. **Ambiguous execution.** Could two executors run a step differently and reach different verdicts (typed vs. picked dates, which button, which page)? Say which step and what each would conclude.
3. **Oracle points the run didn't exercise.** Any point marked Pass that the steps never reached, or that the evidence can't show. It must be NOT VERIFIED or Blocked, never Pass.
4. **Claims the evidence doesn't back.** Every claim in the report (a URL, a message, a status code, "nothing was sent") must be visible in a cited evidence file. A claim backed only by the report's own text is a comment.
5. **Evidence: enough, not too much.** Each verdict has the evidence it needs, and no more: one file per oracle point that needs it, named with the case ID. Flag missing evidence, and also bulk evidence (videos, traces, many screenshots) that no verdict uses.
6. **Environment.** The report names the host, the build or commit (read from the app, not copied from a document) and the date. Results from a dev build say so.
7. **Data and state.** Test data was used as written; dates were valid on the day of the run; the run didn't depend on data left by another run, and the report says what it left behind.
8. **Known bugs and new findings.** A Fail that matches a known bug or candidate names it. New behavior is reported as a candidate with its evidence, **without severity**. A result that contradicts a known bug needs stronger evidence (the path that led there), not just the end state.

## After the case-by-case pass: the run as a whole

- Cases planned vs. cases reported: none missing, none added.
- Counts in the summary match the table.
- Verdict rules applied the same way across cases (L-28).
- Re-checks are marked as such and point to the run they re-check.

## Output (this checklist)

### 1. Comments table

| Case | Check # | Severity | Comment | Reason / evidence | Suggested fix | Confidence |
|---|---|---|---|---|---|---|

- **Severity:** **blocker**: the verdict is wrong, or a defect is hidden by a Pass; **major**: another executor could reach a different verdict, or the verdict rests on missing evidence; **minor**: clarity, traceability or evidence hygiene.
- **Confidence:** **high**: the evidence shows it directly; **medium**: a reasonable reading; **low**: needs verification in the app.

### 2. Run-level findings

Each finding with "applies" / "does not apply" and a one-line reason.

### 3. Summary

- Cases reviewed, and verdicts you would change (case, from, to, why).
- Comments by check number and by severity.
- What you could not check, and why.
