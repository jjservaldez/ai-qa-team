# API run (Smoke)

Report: `runs/api/smoke.json` · Started: 2026-11-30T00:04:16.562Z · Duration: 1 s

Environment: local copy of restful-booker-platform at `efe2deb8ce02db541adbf9d3a6604caf5fbdaae6`, started with `run_locally.sh` (development build). Results apply only to this copy.

| Pass | Fail | Question | Blocked | Info |
|---|---|---|---|---|
| 3 | 1 | 1 | 0 | 0 |

**Gate: RED** (green only if every case is Pass; QA lead decision 2026-11-29).

| Case | Verdict | Ticket | Status | Time (ms) | Failed checks |
|---|---|---|---|---|---|
| API-001 GET rooms | Pass | — | 200 | 6 | — |
| API-002 GET room 1 | Pass | — | 200 | 10 | — |
| API-010 Create booking A (room 1, D+300-302) | Pass | — | 201 | 21 | — |
| API-011 Duplicate booking A | Question | BUG-01 | 409 | 5 | [Question] body uses the errors array (BUG-01) |
| API-020 Firstname too short (Al) | Fail | BUG-05 | 400 | 10 | [Fail] AC8: the message names the field (firstname) |

## Setup and cleanup

| Step | Result | Failed checks |
|---|---|---|
| S1 Start run: date, password check | OK | — |
| API-031 Login | OK | — |
| S2 Rooms 1-3 exist | OK | — |
| S3 Cleanup by query (before) | OK | — |
| S4 Record the inbox baseline | OK | — |
| C1 Cleanup by query (after) | OK | — |
| C2 Nothing left in the window | OK | — |
