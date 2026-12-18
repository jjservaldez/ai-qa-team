# Task 04: Regression confirmation run of design v3.9.1

**Priority:** HIGH

**Owner:** QA lead (Newman); API Tester (report)

**Description:** Run Setup, Regression, Layer isolation and Cleanup, plus the race, on the local copy at app commit efe2deb. The QA lead runs Newman (the command carries the password); the API Tester writes the verdicts and notes; the Peer Reviewer reviews them with `api-execution`.

**Acceptance criteria:**
- [ ] The CLI log header shows the expected collection sha256 and app commit.
- [ ] Verdicts and notes saved (`runs/api/<prefix>-*`); JSON reports kept out of git.
- [ ] API-044 and API-044b observed (hypotheses H-8 and H-9).
- [ ] Review and QA lead triage recorded.

**Dependencies:** 03

**Parent:** 01

**Children:** None

**Sources:** `api/README.md`, steps 2-6
