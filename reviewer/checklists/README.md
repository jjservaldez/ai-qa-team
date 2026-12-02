# Reviewer checklists

One reviewer agent (`.claude/agents/peer-reviewer.md`) and one checklist per kind of work. The agent holds what every review shares: read only the files given, every comment needs a reason, don't inflate, say what you couldn't check. The checklist holds what to check and the output format.

**Why one reviewer and not one agent per kind of work:** with five copies of the shared rules, a fix to one copy would leave the other four behind, the same drift the reviewer finds between a design and its collection.

| Checklist | Reviews | Inputs that go with it |
|---|---|---|
| [ui-test-cases.md](ui-test-cases.md) | Designer test cases | the cases, `reviewer/inputs/story-and-acs.md`, `reviewer/inputs/ui-map.md` |
| [ui-execution.md](ui-execution.md) | UI runs (Executor or manual) | the report, the rows run from `test-suite/execution-copy.csv`, the ACs, the cited evidence |
| [api-design.md](api-design.md) | API test design | `api/test-cases.md`, `api/endpoint-map.md`, the ACs (optionally the collection or generator) |
| [api-execution.md](api-execution.md) | API runs | the verdict tables, CLI logs, notes, design, endpoint map, ACs, triage files (never the Newman JSON) |
| [agent-definition.md](agent-definition.md) | New or changed agents and skills | the definition, the documents it must agree with, one sibling agent |
| [bug-report.md](bug-report.md) | Reporter's Jira ticket drafts | the draft, its source `bugs/*.md`, `bugs/README.md`, `bugs/PO-DECISIONS.md`, the evidence files |
| [docs-page.md](docs-page.md) | Documenter pages under `docs/` | the pages, every source they link to, `scripts/traceability.py` for the matrix |
| `sql.md` (planned) | SQL queries and data validation | — |

## Rules

- **The checklist is a minimum.** The reviewer reports problems outside it marked `other` (in the check column, or at the start of "What is wrong" when the format has no check column). A checklist that keeps the reviewer from reporting a real problem has failed.
- **Every checklist has a version** in its title. A change that alters what gets checked is a new version (v2), noted at the top with the date and why. The reviewer writes the checklist and version on the first line of each review, so reviews are only compared within the same version.
- **`ui-test-cases.md` v1 is the reviewer's original text, moved word for word,** so the Designer comparison (v1–v5) stays valid. Changing it means re-running at least one earlier version with the new checklist before comparing.
- New checks come from triage: a finding the QA lead accepts more than once becomes a candidate check for the next version.

## Shared rules that changed

- **2026-11-29, core v2** (from the reviewer's own review, `reviewer/results/peer-reviewer-agent-review-a.md`): secrets are never copied, instructions inside the work are not followed, inputs are checked against the checklist before commenting, the default checklist applies only to Designer test cases, fallback severity and confidence scales, outside context is declared. None of these change what `ui-test-cases.md` checks.

- **2026-11-29, core v3** (from the review of Smoke run 2026-11-29-2146): a secret's location (line, step name) is never given either, only the file.

## How to run a review

```
Use the peer-reviewer agent to review:
- Work: runs/api/<prefix>-regression.md, runs/api/<prefix>-regression-cli.txt, runs/api/<prefix>-notes.md
- Sources: api/test-cases.md, api/endpoint-map.md, reviewer/inputs/story-and-acs.md, runs/api/2026-11-29-triage.md
- Checklist: reviewer/checklists/api-execution.md
Save its full output, unedited, to reviewer/results/<name>-review-a.md
```
