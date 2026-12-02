# Checklist: documentation page (v1)

Use for: pages the Documenter writes under `docs/` (the GitHub Pages site), including cycle closing reports and the traceability matrix.
Inputs that go with it: the page or pages, every source file the pages link to or name, and, for `docs/traceability.md`, the script `scripts/traceability.py`.

Written 2026-12-02, before the first Documenter run, from the rules in `.claude/agents/documenter.md` and the findings that recurred in the Reporter reviews (statements that don't match their source, status words upgraded).

## What to check

1. **Every number matches its source.** Open the linked file and compare. A number with no link, a link to the wrong file, or a number the source doesn't state (rounded, recomputed, summed across sources without saying so) is a comment.
2. **Status words are the source's own.** A Candidate called a bug, a Question called a Fail, a pending PO decision called settled, a severity or priority that differs from the bug file or the triage: each is a **blocker**.
3. **Sources that disagree** are both shown with their dates, or the page says which one it follows and why.
4. **Dates and freshness.** Absolute dates; a "Last updated" line with a date and a commit. A page that describes a superseded state (an old count, a "Planned" agent that is live) as current.
5. **Contracts match the definitions.** For pages that describe agents: inputs, files each agent may write, "never" rules and handoffs agree with `.claude/agents/*.md` and `reviewer/checklists/README.md`. An agent listed with a capability its definition forbids is a **blocker**.
6. **Open items are present.** Limitations, open PO questions, Candidates and Blocked work that the sources list are not dropped from a page that reports results.
7. **Conclusions belong to the QA lead.** A closing report's QA conclusion is quoted from the lead (triage or task) or marked pending; the Documenter never writes its own verdict on the cycle.
8. **Links work on GitHub Pages.** Links to repo files are full `https://github.com/jjservaldez/ai-qa-team/blob/main/...` URLs; links between pages are relative `.md` paths to pages that exist.
9. **Secrets.** No password, token, Cookie value or login body, and no pointer to where one is.
10. **Readable by an outsider.** Terms (Smoke, Regression, AC, BFF, CAND, PO) explained once; no internal shorthand without a definition.

## After the pass: the site as a whole

- The pages agree with each other (the same count or status on two pages).
- A reader who lands on `index.md` can reach every page.

## Output (this checklist)

### 1. Comments

| # | Page | Check | Severity | What is wrong | Evidence (page text and source file) | Concrete fix | Confidence |
|---|---|---|---|---|---|---|---|

- **Severity:** **blocker**: a reader would be misled about a result, a status or what an agent may do; **major**: a number or claim that can't be checked, or a missing open item; **minor**: clarity or links.

### 2. Summary

Counts by severity, the three changes you would make first, and what you could not check, and why.
