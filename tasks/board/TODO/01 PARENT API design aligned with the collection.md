# Task 01 PARENT: API design aligned with the collection

**Priority:** HIGH

**Owner:** QA lead (aggregate review: Peer Reviewer)

**Description:** Make the API design (api/test-cases.md) and the generated collection agree, check by check, and confirm it in a run. Started as "add AC8 markers" on 2026-12-02 and grew over five design versions (v3.6 to v3.9.1) as each review found more mismatches. The parent closes only when every child is Done and a reviewer confirms this goal.

**Acceptance criteria:**
- [ ] Every check in the collection carries the marker of its design row, and `api/scripts/check-markers.py` exits 0.
- [ ] The date checks (AC8) catch a generic message and pass a correct fix (`api/scripts/selftest-dates.js` exits 0).
- [ ] A Regression confirmation run on the local copy gives the verdicts the design predicts, reviewed and triaged.
- [ ] The traceability matrix and the docs site reflect the new design.
- [ ] Aggregate review: APPROVED.

**Dependencies:** None

**Parent:** None

**Children:** 02, 03, 04, 05, 06

**Sources:** `runs/api/2026-12-02-design-v3.6-triage.md`, `runs/api/2026-12-07-design-v3.7-triage.md`
