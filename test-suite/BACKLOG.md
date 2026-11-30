# Coverage backlog

Coverage gaps found in runs and reviews that are not yet in the suites (UI: `execution-copy.csv`; API: `api/test-cases.md`). Each one needs a case designed, reviewed and triaged before it is added.

| # | Gap | Related AC / ticket | Source | Date |
|---|---|---|---|---|
| 1 | "View Details" in Similar Rooms carries reversed dates on to the other rooms | AC11, AC12 · BUG-02 | [Re-check review](../reviewer/results/recheck-2026-11-26-tc053-tc038-review-a.md) (seen in TC-053) | 2026-11-26 |
| 2 | The availability API (`GET /api/room?checkin…&checkout…`) accepts a reversed date range and lists all rooms. **Covered by API-008 since 2026-11-29 (confirmed).** | AC11 · BUG-02 | [Re-check review](../reviewer/results/recheck-2026-11-26-tc053-tc038-review-a.md) (seen in TC-053) | 2026-11-26 |
| 3 | Moving Check In past an existing Check Out | AC11 · CAND-17 | [Re-check review](../reviewer/results/recheck-2026-11-26-tc053-tc038-review-a.md) (seen in TC-053) | 2026-11-26 |
| 4 | Back and refresh on a room page with reversed dates | AC11 · BUG-02 | [Re-check review](../reviewer/results/recheck-2026-11-26-tc053-tc038-review-a.md) | 2026-11-26 |
| 5 | No case covers how the app handles 5xx responses | — · CAND-09 | [11-case Smoke review](../reviewer/results/execution-2026-11-26-smoke-11-executor-review-a.md) | 2026-11-26 |
| 6 | API: more invalid email formats (`a@b`, `name@domain..com`) | AC6 | [API cases review](../reviewer/results/api-test-cases-review-a.md) | 2026-11-29 |
| 7 | API: phone containing letters (the AC only states a length) | AC7 | [API cases review](../reviewer/results/api-test-cases-review-a.md) | 2026-11-29 |
| 8 | API: stored script injection in guest names shown in the admin UI | Security | [API cases review](../reviewer/results/api-test-cases-review-a.md) | 2026-11-29 |
| 9 | API: behavior when a backend service is down (the BFF returns `500 []`); needs a controlled environment | — · CAND-09 | [API cases review](../reviewer/results/api-test-cases-review-a.md) | 2026-11-29 |
