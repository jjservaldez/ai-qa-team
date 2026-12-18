# Task 05: Confirm or correct the SM-8 comment and BUG-05 from API-044/044b

**Priority:** MEDIUM

**Owner:** QA lead's assistant

**Description:** The comment posted on SM-8 on 2026-12-07 and `bugs/BUG-05.md` say the booking service answers date errors with 409 and an empty body. That came from reading the code. API-044 (reversed dates) and API-044b (0 nights) observe it; correct both if the run shows otherwise.

**Acceptance criteria:**
- [ ] The run result for API-044/044b is quoted in `bugs/BUG-05.md`.
- [ ] The SM-8 comment is edited if needed, with the QA lead's OK.
- [ ] `api/endpoint-map.md` gets H-8 and H-9 with their result.

**Dependencies:** 04

**Parent:** 01

**Children:** None

**Sources:** `bugs/jira/TRIAGE.md` (2026-12-07)
