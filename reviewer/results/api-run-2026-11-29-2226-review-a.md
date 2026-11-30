Checklist: api-execution v1 ("Checklist: API test run (v1)")

All inputs listed in the checklist were given: the verdict table, the CLI log, the agent's notes, `api/test-cases.md`, `api/endpoint-map.md`, `story-and-acs.md` and the triage file. Smoke has no race report. The run is complete: it has totals, a gate line and a Newman summary.

### 1. Comments, by case ID

| Case | Severity | What is wrong | Evidence | Concrete fix | Confidence |
|---|---|---|---|---|---|
| API-020 | minor | Check 1: the design tags "Rejected" as [AC4], so it should have a `[Fail]` check. The log has no `[Fail]` "rejected (not 2xx)" check. Only `[Question] status 400` and `[Fail] nothing stored` cover rejection. If the API answered 2xx without storing anything, the result would be Question, not Fail. API-010 has the matching `[Fail] accepted (2xx; AC9)` check for the opposite case. The notes say "no mismatches" and "API-020: same as 2146". | test-cases.md line 133 ("[AC4] Rejected, nothing stored ... [Conv] 400"); CLI 180–189; notes 21–24 | Add `[Fail] AC4: rejected (not 2xx)` to API-020, or have the lead record that "[AC4] rejected" means "nothing stored" only. Correct the "no mismatches" line in the notes. | medium |
| Run (99 Cleanup, inbox) | major | Checks 6 and 7: C1 deletes every booking message above the S4 baseline. It doesn't limit itself to messages tied to this run's bookings or names. The agent definition requires that limit: "Other new messages are listed, not deleted". It is also an accepted fix in the agent-review triage ("exact cleanup scope"). So that fix is only partly present. The log doesn't show message 3's content, so I can't confirm it belongs to API-010. The notes justify the deletion with "the lead confirmed no other run was active", but none of the files I was given records that confirmation. | api-tester.md lines 75–78; triage line 54; CLI 195–210; notes 126 | Filter C1's message deletion by this run's names or booking ids. List other new messages without deleting them. In the CLI log, record the name or booking each deleted message belongs to. Put the lead's "no other run active" confirmation in the run files. | medium |
| Run (snapshots, API-010/011) | minor | Check 4: the snapshot checks only print pass or fail. They never log the new ids they find. The notes say "API-010 found exactly one new booking id, 5 (lines 113 and 130)", but line 130 shows only a passed check. The id 5 comes from the POST response, not from the snapshot. API-011's "it is A (same id)" has the same gap: `anchorId` is never logged, which the notes admit. The notes also cite a "room-1 list call" at line 139, but that line is a response, not a request. | CLI 113, 130–131, 151, 155; notes 81, 88, 117 | Log the new ids from the before and after snapshots, and A's `anchorId`. Correct the line 139 citation. | high |
| Run (CLI log readability) | minor | other: Newman prints the requests sent with `pm.sendRequest` first and their responses later, all together. So you can't tell which response belongs to which snapshot request. In C1 the line `DELETE …/message/3` carries `[200 OK, 565B]`, which is a booking-list response. The real 202s come later. The named DELETE assertions added in v3.4 fix this for the DELETEs only, not for the snapshot GETs. | CLI 31–35, 99–103, 195–201 | Have each snapshot callback log "room N: status, ids". | high |
| Run (header) | minor | Check 8: neither `smoke.md` nor the CLI header (lines 1–2) states the host. `smoke.md` only says "local copy". The host shows up only in the request URLs. | smoke.md lines 3–5; CLI lines 1–2 | Add `baseUrl` (for example `http://localhost:3003/api`) to the `verdicts.js` header and to CLI line 2. | high |
| Notes (pre-run duties) | minor | other: section 2 of the agent definition requires several checks before the run, followed by "ready to run". The notes show that the commit check and the health check were done only after the run. They don't say whether the tag and window checks came before or after. They don't say whether the safe password check was run or skipped, although the definition says to "say so". | api-tester.md lines 52–57, 64; notes 15, 20–27 | Do the commit, health, tag and window checks before the lead runs Newman, and timestamp them in the notes. State whether the password check was run. | high |
| Notes (credential search) | minor | Check 8 / other: the notes say no password value appears in the final notes. However, they describe what kind of value the credential is and how it got into the first draft. Like a location, that narrows the secret down. The agent definition only allows "present" or "absent". I don't have the value, so I can't confirm the notes' "no match" claims for any of the three files. | 2026-11-29-2226-notes.md, [redacted] | Report only "present" or "absent" for each file, with no description of the credential. | medium |
| Run (collection identity) | minor | The CLI log records a 12-character prefix of the sha256, not the full hash. The notes say the committed collection is byte-identical to a fresh `gen.py` output made "in the scratchpad". I can't verify that from the files given. Whether that scratchpad is inside the files the agent may write also needs verification. | CLI line 2; notes 16; api-tester.md lines 20–26 | Log the full sha256. Say where the regenerated file was written. | low (needs verification) |
| Source (design) | minor | other: `api/test-cases.md` is titled "(v3.2)", and its Status line stops at v3.1. Its change log goes up to v3.4. The notes say the run used "design v3.4". The design's own header doesn't let you confirm which version the collection implements. | test-cases.md lines 1–4, 257–269 | Update the title and Status line to v3.4. | high |

### 2. Accepted review comments vs. this run's evidence

| Accepted fix (source) | Status | Evidence |
|---|---|---|
| API-001/002 log the response and auth header, and assert no 5xx (2146 review, comments 3–9 → v3.4) | present | CLI 54–75, 86–96 |
| API-011 precondition "A is in room 1" → Blocked | present | CLI 134 (extra room-1 GET), 151 |
| API-011 "A is still the only booking" | partly | Passed (CLI 155), but A's id is not logged |
| Run date D and git commit in the run header | present | CLI line 2; smoke.md lines 3–5 |
| Newman command in the CLI log, with the password as a variable name | present | CLI line 1 |
| S4 asserts the inbox baseline is a number | present | CLI 44–46 |
| Cleanup DELETEs assert 202, named by id | partly | C1 present (CLI 202, 207); the S3 DELETE assertion was not exercised (0 to delete) |
| S1 renamed so no request name contains the credential | present | CLI line 8 |
| `Ticket: none` (2146 comment 10, kept) | present | smoke.md table |
| Request bodies logged, never the login body (v3 triage) | present | CLI 107–111, 143–147, 172–176; API-031 shows status only |
| Snapshot-based counting covering rooms 0 and 999 (v3) | present | snapshot GETs on every create request |
| Cleanup covers room 0, D-15..D-1 and up to D+450 (v3) | present | CLI 37–38, 221 |
| AC8 asserts exactly one message (v3) | present | CLI 182 |
| Smoke console log kept (v3) | present | CLI file |
| Inbox hygiene: S4 baseline, C1 deletes the run's messages, C2 checks (v3.2) | present | CLI 44, 207, 283 |
| Exact inbox cleanup scope (agent-review triage) | partly | Deletes everything above the baseline, with no name filter (comment above) |
| Auth header logged for every case (v3.2) | present | CLI 54, 86, 111, 147, 176 |
| `verdicts.js` marks a case with no checks as Blocked (v3.3) | not exercised | Every case had checks |

### 3. Hypotheses

- H-1 to H-7: not tested. No Smoke case targets them. I agree with the notes.
- What the run observed matches the endpoint map, so no update is needed:
  - BFF 409 body `{"error":"Failed to create booking"}`: CLI 148; endpoint-map line 13.
  - The size message doesn't name the field: CLI 177; endpoint-map line 28.
  - The success body has `bookingid`: CLI 113; endpoint-map line 13.

### 4. Hygiene and evidence gaps

- No leftovers, as far as the log shows. C2's checks passed (CLI 221, 283). The response sizes support this:
  - the snapshot sizes in C2 match the multiset in S3 (412/265/265/416/418);
  - after API-010, one list grew from 412B to 565B;
  - the inbox list in C2 is 334B, the same as at the S4 baseline.
- No defect created a booking, so nothing had to be deleted right away.
- Gap: C1 deletes messages by baseline, not by this run's names. Message 3 can't be tied to API-010 from the log.
- Gap: the snapshot ids and API-011's `anchorId` are not logged.
- Gap: the S3 DELETE assertion has still not run against a real leftover.
- Every case has the required evidence: body sent, status, response body and auth header. Login shows status only.

### 5. Summary

**Verdicts I would change:** none. API-001, 002 and 010 Pass; API-011 Question (BUG-01); API-020 Fail (BUG-05); gate RED.

**Counts and grouping:**
- Counts match the table: 5 cases; 44 assertions, 2 failed; 63 requests (I recounted both totals).
- The two findings are correctly not grouped: different tickets, and no layer-isolation evidence.
- `NEW-CANDIDATE: none` is consistent with the log.
- Dependencies: API-011 depends on API-010, and API-002 on API-001's variables. Both are stated in the notes.

**Comments by severity:** blocker 0 · major 1 · minor 8.

The checklist doesn't define severity or confidence, so I used the default scales.

**What I could not check, and why:**
- Whether the password value is absent from the three files. I don't have the value.
- The health-check output, the git reads, the `git check-ignore` result, the `gen.py` regeneration and the "no other run active" confirmation. They need commands or files I wasn't given.
- The collection scripts themselves (for example, whether API-001 checks field types, or how API-011 compares the id). I only have check names.
- The 2146 run files the notes compare against. I wasn't given them, so the "+7 assertions" and "no verdict changed" claims are unverified.

I didn't read any Newman JSON. Project documents and user memory were present in my context. I didn't use them.

**Files reviewed:**
- /home/claude/ai-test-case-agent/runs/api/2026-11-29-2226-smoke.md
- /home/claude/ai-test-case-agent/runs/api/2026-11-29-2226-smoke-cli.txt
- /home/claude/ai-test-case-agent/runs/api/2026-11-29-2226-notes.md
