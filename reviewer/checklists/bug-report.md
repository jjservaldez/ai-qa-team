# Checklist: Jira ticket draft (v2)

Use for: a Reporter draft (`bugs/jira/<ID>.draft.md`) before the QA lead approves it.
v2 (2026-11-30): after the first draft's review, checks 3, 6 and 9 follow the QA lead's decisions (summary prefix, English, status line, BUG items only).

Inputs that go with it: the draft, the item's source file (`bugs/BUG-xx.md` or its section in `bugs/CANDIDATES.md`), `bugs/README.md`, `bugs/PO-DECISIONS.md`, and the evidence files the source links to (or a listing of `bugs/evidence/`), and `test-suite/execution-copy.csv` when the draft quotes test-case steps.

## What to check

1. **Faithful to the source.** Steps, expected and actual results match the source file word for word (formatting aside). Flag anything added, dropped or reworded that changes meaning.
2. **No new claims.** Every statement in the draft can be pointed to in the source or in an evidence file. A cause marked "hypothesis" in the source stays a hypothesis.
3. **Reproducible by a stranger.** A developer who never saw the repo could follow the steps: environment (URL or commit and upstream repo), test data, starting page and every path are there. The status line says whether and where the bug currently reproduces (for example, the demo is down).
4. **Expected result has a basis.** The draft names the AC or PO decision behind the expected result, or says there is none.
5. **Evidence.** Every evidence link points to a file that exists, and the draft's description of it matches the file. Evidence for each environment the draft claims is present.
6. **Fields.** Summary is `[<Module> - <Layer>] <title> (<ID>)`, with the module from the definition's table (or NOT SET) and under 120 characters; priority and severity come from the lead (source file), never chosen by the Reporter; labels follow the definition (severity, environments, and `needs-po-decision` only when the README status says so); Component is copied.
7. **Duplicates.** The draft says how it searched Jira for duplicates, and the result.
8. **Secrets and personal data.** No password, token, Cookie or login body, and no location of one. Only data the tester entered.
9. **Language and scope.** The draft is in English, and it drafts a BUG item (never a CAND item).

## Output

### 1. Comments

| # | Draft section | Severity | What is wrong | Evidence | Concrete fix | Confidence |
|---|---|---|---|---|---|---|

- **Severity:** **blocker**: the ticket would mislead a developer or leak a secret; **major**: a developer could reproduce something different, or a field isn't the lead's; **minor**: clarity.
- **Confidence:** **high**: the source shows it directly; **medium**: a reasonable reading; **low**: needs verification.

### 2. Summary

Ready for the QA lead's approval: yes / yes after fixes / no. Counts by severity, and what you could not check, and why.
