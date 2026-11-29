# API run (Smoke)

Report: `runs/api/smoke.json` · Started: 2026-11-29T22:53:43.371Z · Duration: 1 s

| Pass | Fail | Question | Blocked | Info |
|---|---|---|---|---|
| 3 | 1 | 1 | 0 | 0 |

| Case | Verdict | Status | Time (ms) | Failed checks |
|---|---|---|---|---|
| API-001 GET rooms | Pass | 200 | 11 | — |
| API-002 GET room 1 | Pass | 200 | 28 | — |
| API-010 Create booking A (room 1, D+300-302) | Pass | 201 | 303 | — |
| API-011 Duplicate booking A | Question | 409 | 8 | [Question] body uses the errors array (BUG-01) |
| API-020 Firstname too short (Al) | Fail | 400 | 23 | [Fail] AC8: the message names the field (firstname) |

## Setup and cleanup

| Step | Result | Failed checks |
|---|---|---|
| S1 Start run: date, password check | OK | — |
| API-031 Login | OK | — |
| S2 Rooms 1-3 exist | OK | — |
| S3 Cleanup by query (before) | OK | — |
| C1 Cleanup by query (after) | OK | — |
| C2 Nothing left in the window | OK | — |
