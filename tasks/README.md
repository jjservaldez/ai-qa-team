# Team board

The team's work, as a Kanban board kept in the repository. Each lane is a folder in [`board/`](board/); each task is a Markdown file. Bugs are not tasks: they live in [`bugs/`](../bugs/) and in Jira (project SM). This board holds the work around them: designs, runs, reviews, scripts, docs.

Adapted on 2026-12-17 from Carlos Ollés's board in [vinyl-shop-qa-showcase](https://github.com/CarlosOlles/vinyl-shop-qa-showcase/blob/main/tasks/README.md) and his `planning-and-task-breakdown` and `context-engineering` skills ([CarlosOlles/agent-skills](https://github.com/CarlosOlles/agent-skills), MIT, a fork of addyosmani/agent-skills). It is compatible with [Tasks.md](https://github.com/BaldissaraMatheus/Tasks.md), so the folders can also be opened as a board in a browser.

## Why

Sessions get cut off or run out of context, and the state of the work went with them: which branch holds what, what was decided, what comes next. The board puts that state in the repository. **If the board and any summary disagree, the board wins** (L-40).

## Lanes

`TODO` → `In Progress` → `To Review` → `In Review` → `Done`

- Every task starts in `TODO`.
- The owner moves it to `In Progress` when work starts, and to `To Review` only when the work and its own checks are finished, with a **Hand-off** section on the card.
- The Peer Reviewer moves it to `In Review`, reviews it with the right checklist, and adds a **Review** section with the result file.
- The QA lead triages the review and adds a **Decision** section. `Done` needs that decision. If changes are needed, the card goes back to `TODO` with the decision at the top (the only backward move).
- **Nobody approves their own work.** The reviewer is never the author, and only the QA lead moves a card to `Done`.
- Moving a card is part of the same commit as the work it describes.

## Parents and children

A task that turns out too big becomes a **parent** (`PARENT` after its number in the file name) with children, linked both ways (**Parent:** and **Children:**). The parent stays in `TODO` until every child is `Done`; then a reviewer checks that the parent's original goal is met, and the QA lead closes it.

## Card format

```markdown
# Task NN: Title

**Priority:** HIGHEST | HIGH | MEDIUM | LOW | LOWEST
**Owner:** the agent or person who does the work
**Description:** what and why
**Acceptance criteria:** a checklist
**Dependencies:** task numbers, or None
**Parent:** / **Children:**
**Sources:** the files and decisions it comes from

## Hand-off (round N, <owner>)
What was done, files, checks run and their results, decisions, open points. Agent output is linked, not pasted.

## Review (round N, Peer Reviewer): <result file>
## Decision (QA lead, <date>): Done | back to TODO, and why
```

## Before a session ends

Record on the board what is in each lane, the dependencies, and the next task, and commit it. A new session starts by reading this board, not a summary.
