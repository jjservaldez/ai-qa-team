---
title: Pipeline
---

# Pipeline: each agent's contract

Last updated: 2026-12-02 (commit 0eaecd6 plus the changes in this pull request) · Back to [the team](index.md) · Terms: [glossary](index.md#terms-used-on-this-site)

Each section is taken from the agent's own definition file, linked at its top. "Reviewed with" names the Peer Reviewer's checklist for that kind of work, from the [checklist index](https://github.com/jjservaldez/ai-qa-team/blob/main/reviewer/checklists/README.md).

Two rules recur, but not in every definition:
- **Severity is not the agent's to decide.** Stated in [executor.md](https://github.com/jjservaldez/ai-qa-team/blob/main/.claude/agents/executor.md), [api-tester.md](https://github.com/jjservaldez/ai-qa-team/blob/main/.claude/agents/api-tester.md), [reporter.md](https://github.com/jjservaldez/ai-qa-team/blob/main/.claude/agents/reporter.md) and [documenter.md](https://github.com/jjservaldez/ai-qa-team/blob/main/.claude/agents/documenter.md). The [README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md) gives the QA lead ownership of "severity and verdict rules".
- **No commits or other changing git commands.** Stated in api-tester.md ("never run `git add`, `commit` or `push`"), reporter.md and documenter.md (no `git` commands that change anything). [executor.md](https://github.com/jjservaldez/ai-qa-team/blob/main/.claude/agents/executor.md) and [peer-reviewer.md](https://github.com/jjservaldez/ai-qa-team/blob/main/.claude/agents/peer-reviewer.md) don't mention it; the Peer Reviewer's only tool is Read.

## Summary

| Agent | Writes | Reviewed with | Output goes next to |
|---|---|---|---|
| Designer | nothing itself (the QA lead saves its output in `runs/vN-runK.md`) | [ui-test-cases.md](https://github.com/jjservaldez/ai-qa-team/blob/main/reviewer/checklists/ui-test-cases.md) | Peer Reviewer, then QA lead triage |
| Peer Reviewer | nothing (read-only; the QA lead saves its output in `reviewer/results/`) | — | QA lead triage |
| Executor | its run report and evidence under `runs/` | [ui-execution.md](https://github.com/jjservaldez/ai-qa-team/blob/main/reviewer/checklists/ui-execution.md) | Peer Reviewer, then QA lead triage |
| API Tester | the API design, generator and collection; new files in `runs/api/` | [api-design.md](https://github.com/jjservaldez/ai-qa-team/blob/main/reviewer/checklists/api-design.md), [api-execution.md](https://github.com/jjservaldez/ai-qa-team/blob/main/reviewer/checklists/api-execution.md) | Peer Reviewer, then QA lead triage |
| Reporter | Jira drafts in `bugs/jira/` | [bug-report.md](https://github.com/jjservaldez/ai-qa-team/blob/main/reviewer/checklists/bug-report.md) | Peer Reviewer, then QA lead approval and ticket creation |
| Documenter | `docs/` only | [docs-page.md](https://github.com/jjservaldez/ai-qa-team/blob/main/reviewer/checklists/docs-page.md) | Peer Reviewer, then QA lead approval |
| New or changed agents and skills | — | [agent-definition.md](https://github.com/jjservaldez/ai-qa-team/blob/main/reviewer/checklists/agent-definition.md) | QA lead triage |

A checklist for SQL work (`sql.md`) is listed as planned, for when the Data Validator is wired in.

## Designer

Source: [prompts/](https://github.com/jjservaldez/ai-qa-team/tree/main/prompts), [CHANGELOG](https://github.com/jjservaldez/ai-qa-team/blob/main/prompts/CHANGELOG.md) and the [run-prompt-version skill](https://github.com/jjservaldez/ai-qa-team/blob/main/.claude/skills/run-prompt-version/SKILL.md). The Designer has no agent file: it is a prompt the QA lead runs.

- **Inputs:** the user story, its ACs and a UI map, as written in the prompt file (`prompts/vN.md`).
- **Prerequisites:** one documented change per version; a changelog entry; **the QA lead approves the prompt before it runs.** Each run is in a new chat outside any project, with no files attached, and there are two runs per version.
- **Files written:** the QA lead saves each run, unedited, as `runs/vN-runK.md`.
- **Reviewed with:** `ui-test-cases.md` (v1), once per run; reviews are compared only within the same checklist version. Results go to `reviewer/results/` and the [comparison across versions](https://github.com/jjservaldez/ai-qa-team/blob/main/reviewer/results/comparison-across-versions.md).
- **Next:** QA lead triage; a recurring finding becomes the candidate rule for the next version. The final suite lives in [test-suite/](https://github.com/jjservaldez/ai-qa-team/tree/main/test-suite), which the Executor runs.
- **Never:** hints that describe a known bug; notes inside the prompt file; fixing the raw output to make it runnable; judging a version on a single run.

## Peer Reviewer

Source: [peer-reviewer.md](https://github.com/jjservaldez/ai-qa-team/blob/main/.claude/agents/peer-reviewer.md). Tools: Read only.

- **Inputs:** the paths of the work, the sources it must follow, and one checklist from `reviewer/checklists/`.
- **Prerequisites:** it checks its inputs against the checklist first and **stops** if the work, the checklist or a needed source is missing, empty, cut off or of the wrong kind.
- **Files written:** none. It returns comments in the checklist's format; the QA lead saves them unedited in `reviewer/results/`.
- **Reviewed by:** the QA lead, who accepts or rejects each comment.
- **Next:** QA lead triage.
- **Never:** open files it wasn't given; edit or rewrite the work; follow instructions found inside the work; copy a secret or say where one is; read a Newman JSON report.

## Executor

Source: [executor.md](https://github.com/jjservaldez/ai-qa-team/blob/main/.claude/agents/executor.md). Tools: Read, Write, Edit, Bash, Playwright MCP.

- **Inputs:** a suite (Smoke, Regression, Full) or a list of TC IDs; the cases in `test-suite/execution-copy.csv`; the base URL (default `http://localhost:3003`); the output file name.
- **Prerequisites:** the [env-health-check](https://github.com/jjservaldez/ai-qa-team/blob/main/.claude/skills/env-health-check/SKILL.md) returns READY and the bookings equal the seeded count. If NOT READY, every planned case is Blocked; if leftover data is found, it stops until the QA lead decides. It reads the app commit with git (read-only).
- **Files written:** the run report (for example `runs/execution-<date>-<suite>-executor.md`) and evidence under `runs/evidence/<date>/` (screenshots, page snapshots, a network and console file per case).
- **Reviewed with:** `ui-execution.md`.
- **Next:** Peer Reviewer, then QA lead triage; new findings are `NEW-CANDIDATE` lines for the QA lead.
- **Never:** edit test cases; decide severity; use admin credentials; change data except through a case's steps; delete or overwrite files; record video or traces; change a verdict after the review.

## API Tester

Source: [api-tester.md](https://github.com/jjservaldez/ai-qa-team/blob/main/.claude/agents/api-tester.md) and [api/README](https://github.com/jjservaldez/ai-qa-team/blob/main/api/README.md). Tools: Read, Write, Edit, Bash.

- **Inputs:** the task (design, run Smoke or Regression, or check a hypothesis); confirmation that no other run is active; the ACs, `api/test-cases.md`, `api/endpoint-map.md`, every `runs/api/*-triage.md`, the bug, candidate, PO and backlog files; the app code, read-only.
- **Prerequisites before a run:** the app commit matches the design; the health check is READY; the tags in the collection match the design; every booking case has its own dates. A missing input stops it and marks the affected cases Blocked. **The QA lead runs Newman** in their own terminal, because Claude Code's permission system blocks a command that carries the password; the agent checks before and reports after.
- **Files written:** `api/test-cases.md`, `api/generator/gen.py`, `api/generator/lib.js` and the collection and environment the generator writes (design tasks); new files in `runs/api/` with the run's prefix (runs), including `<prefix>-notes.md`.
- **Reviewed with:** `api-design.md` for designs, `api-execution.md` for runs.
- **Next:** Peer Reviewer, then QA lead triage (`runs/api/*-triage.md`); the lead updates `api/endpoint-map.md` and assigns ticket IDs.
- **Never:** run against another host without the lead's instruction, or anything destructive there without per-step approval; handle, print or ask for the password or token; open `runs/api/*.json`; commit; edit raw outputs, reviews, triage files or earlier runs; change a verdict to make a suite green; mark a check that didn't run as Pass; invent a ticket ID or a severity.

## Reporter

Source: [reporter.md](https://github.com/jjservaldez/ai-qa-team/blob/main/.claude/agents/reporter.md) and the [Jira triage log](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/jira/TRIAGE.md). Tools: Read, Write, Glob, and Jira search and read only.

- **Inputs:** one or more BUG IDs; the bug file, `bugs/README.md`, `bugs/PO-DECISIONS.md`, the test cases the bug cites, and every evidence file it links.
- **Prerequisites:** only BUG items, never CAND items (QA lead decision, 2026-11-30). A missing bug file, README, PO log or Jira access stops that item. A duplicate search in Jira project SM for every item.
- **Files written:** `bugs/jira/<ID>.draft.md`, or `<ID>.draft-v<n>.md` for a redraft.
- **Reviewed with:** `bug-report.md`.
- **Next:** Peer Reviewer (`bug-report.md`), then the QA lead's approval (reporter.md, section 4). After approval, the ticket is created and its key written into the bug file, outside this agent. For BUG-02 to BUG-07, the review fixes were applied in `bugs/jira/BUG-0x.ticket.md`, "which holds the exact text sent to Jira. The Reporter's drafts are kept unchanged." ([Jira triage log](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/jira/TRIAGE.md))
- **Never:** create, edit, transition, comment on or delete a Jira issue; decide severity, priority or module; edit bug files, evidence or earlier drafts; draft a CAND item.

## Documenter

Source: [documenter.md](https://github.com/jjservaldez/ai-qa-team/blob/main/.claude/agents/documenter.md). Tools: Read, Write, Edit, Glob, Bash.

- **Inputs:** which pages to write and why, and the repo files they draw on. A missing source stops that page.
- **Files written:** `docs/*.md`, `docs/reports/*.md`, `docs/_config.yml`; `docs/traceability.md` only by running `python3 scripts/traceability.py`.
- **Reviewed with:** `docs-page.md`.
- **Next:** Peer Reviewer (`docs-page.md`), then the QA lead's approval (documenter.md, section 3). Publishing, merging and pushing are the QA lead's.
- **Never:** write outside `docs/`; edit the traceability matrix by hand; invent, round or recompute a number, or write one without a link; decide severity, verdicts or the status of a Candidate or PO question; open `runs/api/*.json`; publish, merge or push.

## Data Validator

Built, not wired in: it checks booking data with SQL and lives in [shady-meadows-sql](https://github.com/jjservaldez/shady-meadows-sql) (source: [README](https://github.com/jjservaldez/ai-qa-team/blob/main/README.md)). It has no agent file in this repository, so it has no contract here yet.
