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

## 2026-12-02: BUG-02 to BUG-07 (QA lead)

Drafted by the Reporter (v3 definition) in three batches and reviewed by the Peer Reviewer (`reviewer/results/bug-02-03-…`, `bug-04-05-…`, `bug-06-07-jira-drafts-review-a.md`): 0 blockers, 4 major, 15 minor. QA lead decisions:
1. BUG-02 is a separate bug from SM-4 (BUG-01); created and linked to SM-4 as "relates to".
2. BUG-03 is created although it doesn't reproduce today, with "Not reproduced on local; verify on demo" first.
3. BUG-06 uses the README's shorter title (the bug file's title made the summary over 120 characters).
4. BUG-07 keeps the bug file's expected result and notes that TC-052 asks for more; both depend on PO-5.
5. BUG-05 keeps `env-local-api` (the failure itself is seen through the API).
6. BUG-04: Jira priority Low; the ticket adds "Verdict is Question, pending PO-1".

The mechanical fixes from the reviews (notes on past dates, "Path 1 (demo)" prefixes, BUG-02's undated cause kept current, BUG-03's local coverage, BUG-05's partial reproducibility) were applied in `bugs/jira/BUG-0x.ticket.md`, which holds the exact text sent to Jira. The Reporter's drafts are kept unchanged.

| Bug | Jira | Priority | Labels |
|---|---|---|---|
| BUG-02 | SM-5 (relates to SM-4) | High | severity-high, env-demo, env-local |
| BUG-03 | SM-6 | Medium | severity-medium, env-demo |
| BUG-04 | SM-7 | Low | severity-medium, env-demo, env-local, needs-po-decision |
| BUG-05 | SM-8 | Medium | severity-low, env-demo, env-local, env-local-api |
| BUG-06 | SM-9 | High | severity-high, env-demo, env-local |
| BUG-07 | SM-10 | Low | severity-low, env-demo, env-local, needs-po-decision |

The exact-ID search returned 0 issues right before creation. Screenshots are linked from GitHub, not attached (attaching fails from the workspace).

**Notes for the Reporter's next version:** statements that complement each other are not "superseded" (BUG-02); quote each test case's expected result next to the bug's (BUG-07); the Glob tool couldn't list `bugs/jira/` in the drafting runs.

