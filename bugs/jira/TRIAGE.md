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

**BUG-01 draft v3** (`bugs/jira/BUG-01.draft-v3.md`): drafted with the v3 definition; awaiting the lead's approval of the exact ticket text.
