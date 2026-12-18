# Task 03: Design v3.9.1 - API-017 both dates, API-044b in Layer isolation

**Priority:** HIGH

**Owner:** API Tester

**Description:** Decisions 2-4 of the v3.9 triage: API-017 needs both date fields named (or bookingdates); API-044b moves into 30 Layer isolation; two more "How to read it" readings for API-044/044b.

**Acceptance criteria:**
- [ ] Design v3.9.1 and the regenerated collection; Smoke, Setup and Cleanup unchanged.
- [ ] `check-markers.py`, `test-check-markers.py` and `selftest-dates.js` exit 0.
- [ ] Short review by the Peer Reviewer, then the QA lead triage.

**Dependencies:** 02

**Parent:** 01

**Children:** None

**Sources:** `runs/api/2026-12-07-design-v3.7-triage.md`, section "After the v3.9 review"

## Hand-off (round 1, API Tester, 2026-12-17)

Full notes: `runs/api/2026-12-07-design-v3.9-notes.md`, section "v3.9.1" (branch `api-design-markers`).

- **API-017:** the name check now also requires, unless a message names `bookingdates`, that the messages together name both Check In and Check Out (new `CHECK_OUT_RE`, `BOOKINGDATES_RE`). API-015/016 unchanged.
- **API-044b** moved into `30 Layer isolation` after API-044; the request is byte-identical. `90 Pending review` is empty.
- **API-044/044b:** readings (8) a 4xx other than 409 that names no date field, and (9) a non-2xx answer with a new booking in the after-snapshot.
- **Collection:** only API-017's name check and the collection description changed; Setup, Smoke and Cleanup byte-identical; sha256 `1de94593d1245c8d2630b60c3de8165af4877c8cb00eb31ddd9bb6b2627d6954`.
- **Checks:** `check-markers.py` exit 0; `test-check-markers.py` exit 0. The self-test needs the patch in the notes (the API Tester can't write `api/scripts/`): with it, 0 unexpected against v3.9.1; six mutated generators all caught.
- **Open:** API-017 still passes a single message naming `bookingdates.checkin`, or "Check In must be before Check Out" (both by the rule as decided). The app commit check (`efe2deb`) must run on the Mac before the run.

## Review (round 1, Peer Reviewer, 2026-12-17): `reviewer/results/api-design-v3.9.1-review.md`

0 blockers, 1 major, 2 minor. Ready for the Regression run on the design side.
- Major: `BOOKINGDATES_RE` also matches `bookingdates.checkin`, so one message naming only Check In by its path passes API-017 (fix: don't count `bookingdates.` followed by a field). Doesn't change the expected verdict on the bodies seen so far.
- Minor: API-044b's window is written differently from API-044's (D+326–328 including its free nights); the self-test doesn't test the window-note bounds.
- Open question answered by the assistant: `api/scripts/verdicts.js` gives Blocked when a `[Blocked]` check fails even if `[Info] recorded` passed (line 55 runs after line 52).

Waiting for the QA lead's decision.
