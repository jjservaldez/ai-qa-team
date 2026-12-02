# Reporter: triage log

## 2026-11-30 / 2026-12-01 (QA lead)

**Reporter definition review** (`reviewer/results/reporter-agent-review-a.md`, 19 comments): all accepted, applied as the Reporter v2 definition. QA lead decisions:
- Only BUG items go to Jira; CAND items wait until the lead sets their severity or promotes them.
- `needs-po-decision` only when the README status says so.
- Re-test steps are copied from `test-suite/execution-copy.csv`; the lead added a note on dates to BUG-01.md.
- Tickets in English; summary prefix `[<Module> - <Layer>]`, for example `[Booking - UI]`.

**BUG-01 draft v1 review** (`reviewer/results/bug-01-jira-draft-review-a.md`): the `runs/api/` blocker was checked (no `.json` is tracked in git; the repo is public and links resolve). The other comments were covered by the v2 definition.

**BUG-01 draft v2 review** (`reviewer/results/bug-01-jira-draft-v2-review-a.md`, 6 comments): all accepted, applied as the Reporter v3 definition:
- the status line says where the bug reproduces today (demo down, local copy works) and the base URL of copied test cases;
- each copied test case keeps its expected result;
- a "confirm it's on `main`" step at the top of every draft; the Reporter never claims git state;
- an empty project makes the duplicate search "inconclusive";
- `env-*` labels only where the failure itself was seen (no `env-local-api` for BUG-01);
- Found by is the file's row only.

**BUG-01 draft v3** (`bugs/jira/BUG-01.draft-v3.md`): drafted with the v3 definition; the QA lead approved the text on 2026-12-01. Created as **SM-4** after PR #27 reached `main` and the exact-ID search returned 0 issues (keys SM-1 to SM-3 went to Jira's sample tasks, deleted). The description is the draft's Description section with the Component line on top. The four screenshots are linked from GitHub; attaching them to the issue failed from the workspace (network), so the lead attaches them by hand if wanted.
