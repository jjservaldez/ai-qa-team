Checklist: docs-page v1

I found no blockers. There are 4 major and 6 minor comments. Of the 43 comments from round 1, 36 are fixed, 6 are partly fixed and 1 is not fixed (it is the QA lead's git action). The most important new finding: the traceability matrix leaves API-026 out of the AC5 and AC6 rows, because the script does not read the AC range "AC4–AC7".

### 1. Comments

| # | Page | Check | Severity | What is wrong | Evidence (page text and source file) | Concrete fix | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | docs/traceability.md | 1 / other | major | The AC5 and AC6 rows leave out API-026. The design marks API-026 with the range "[AC4–AC7, AC8]". The script's `ac_list` only finds literal `AC\d+`, so it reads AC4, AC7 and AC8 and drops AC5 and AC6. A reader sees less API coverage for AC5 and AC6 than the design has. Neither the page nor the hand-off mentions this. | api/test-cases.md, API-026: "[AC4–AC7, AC8] Rejected, with messages naming Firstname, Lastname, Email and Phone". Matrix AC5: "1: API-022 (Fail)". Matrix AC6: "2: API-023 (Pass), API-025 (Fail)". The AC4 and AC7 rows do list API-026. scripts/traceability.py `ac_list`: `re.findall(r'AC\d+', text)`. | Make the script expand AC ranges, or ask the API Tester to write the markers out in full (through review). Then regenerate. Add a line to the Documenter's hand-off rules: check the script's output against the design for range markers. | high |
| 2 | docs/traceability.md ("How to read it") | 3 | major | The note lists "Two known differences from the triage and the run tables". There are more. The AC8 row also leaves out API-051 and API-025, which failed AC8 checks in the latest run, and the note does not cover them. A reader would take the AC8 row plus the two listed exceptions as complete. | v32-regression.md: API-051 "[Fail] AC8: the message names the field (firstname)". API-025 "[Fail] AC8: the error messages name Email and Phone". api/test-cases.md: API-051 Expected is only "[AC4] Rejected…", although change log v3 says "API-051 asserts AC8 too". API-025 is marked "[AC6, AC7]". Matrix AC8 row: API-020, 021, 022, 023, 024, 026, 050. | Change the note to "Known differences include…" and list API-051 and API-025 (AC8 in the run, no AC8 marker in the design). Add both to the API Tester's open item on next-steps.md. | high |
| 3 | docs/next-steps.md (and docs/reports/…-closing.md) | 6 | major | Backlog items in the sources are missing. The 2026-11-26 re-check triage sends three new coverage gaps to `test-suite/BACKLOG.md`. The API design change log v2 sends four more there. The closing report names "BACKLOG #2" as a ticket for a Regression Question, but no page says what the backlog is or what is in it. The README sends readers to next-steps.md for "Everything else that is open". | runs/recheck-2026-11-26-tc053-tc038-executor.md, triage item 5. api/test-cases.md, change log v2: "To the backlog: more invalid emails, a phone with letters, stored script injection, and a backend service that is down". runs/api/v32-regression.md: API-008 ticket "BACKLOG #2 · BUG-02". Closing report, Gate bullet: "…PO-8 and BACKLOG #2". README.md line 204. | Add a "Backlog" section to next-steps.md, taken from test-suite/BACKLOG.md with its owner. Define "BACKLOG #n" in the glossary. | medium (test-suite/BACKLOG.md was not given to me, so I can't list its contents) |
| 4 | all pages | 4 / 8 | major | "Last updated: 2026-12-02 (commit 0eaecd6 plus the changes in this pull request)" doesn't name a commit the pages were built from. The matrix uses different wording ("built from commit 0eaecd6; uncommitted changes, if any, are not in that commit"). It was built from a script the assistant changed, and no commit is named for that change. The hand-off says confirming the files are on `main` "stays with you", so the round-1 404 risk is still open. | Each page's header line. Matrix line 9. Hand-off: "`git rev-parse --short HEAD` = 0eaecd6" and "Confirming the files are on `main` stays with you". documenter.md §1: "the commit it was built from". | After merge, rebuild the pages and regenerate the matrix from the merged commit, so every page shows the same real hash. The QA lead confirms on `main` that the linked files exist before publishing. | low (needs git to verify) |
| 5 | docs/traceability.md (Gaps) | 1 | minor | "API-016 and API-019 are AC8 Fails by triage decision B" is wrong for API-019. Decision B covers only 019a and 019b. API-019c is a Question (CAND-08, PO-2). | runs/api/2026-11-29-triage.md, decision B: "(API-015, 016, 017, 019a, 019b)". v32-regression.md: API-019c is a Question, CAND-08 · PO-2. | Change the script text to "API-016, API-019a and API-019b". | high |
| 6 | docs/index.md, docs/traceability.md | 10 / site | minor | The index says "Every page links back to this list". traceability.md has no glossary link and no link back to the index, as the hand-off admits. | index.md line 20. traceability.md header. Hand-off, "Not applied": "`docs/traceability.md` … has none". | Have the script write a "Back to the team · Terms: glossary" line, or remove "Every" from the index. | high |
| 7 | docs/reports/2026-12-02-cycle-1-closing.md (Candidates) | 1 | minor | "CAND-22's High had already been set in the API triage of 2026-11-29" links to L-38. L-38 doesn't mention CAND-22. | lessons-learned.md, L-38 (only CAND-15, CAND-16, CAND-17, CAND-18). The statement is in bugs/CANDIDATES.md line 5 and runs/api/2026-11-29-triage.md, "After the final run": "CAND-22 … severity **High**". | Link CANDIDATES.md or the API triage for the CAND-22 sentence. Keep L-38 only for the column history. | high |
| 8 | docs/reports/2026-12-02-cycle-1-closing.md (Scope) | 3 | minor | The page says the suite README's heading "still says 'Full suite (52 cases)'", as if the heading were out of date. That heading links final-test-suite.csv, which keeps 52 cases and its original levels. The part that doesn't fit is the level table (11/14/28, which includes TC-053): it describes the execution copy. | test-suite/README.md line 5 (heading and link). Line 99: moved to Smoke "in the execution copy only; `final-test-suite.csv` keeps the original levels". Line 100: "The execution copy now has 53 cases". | Say the level table describes the 53-case execution copy, while the 52-case heading refers to final-test-suite.csv. | medium |
| 9 | docs/next-steps.md (Waiting for the QA lead) | 2 / other | minor | "Promote or close candidates CAND-08 to CAND-22" adds a "close" outcome that no source names. The sources describe only promotion ("becomes a bug" or "promotes them to a BUG file"). | bugs/CANDIDATES.md line 3. reporter.md, Scope. | Write "Promote candidates…", or add "close" only with a source. | medium |
| 10 | runs/docs/2026-12-02-documenter-handoff-2.md | other | minor | Two items under "Things that look wrong" don't match the files as I read them. (a) "README 'Lessons learned' still says '37 lessons'": README.md line 166 says "38 lessons". (b) The Gaps line "still lists API-016 and API-019 with that description": the matrix already says "API-016 and API-019 are AC8 Fails by triage decision B". Either the hand-off is wrong or the files changed after it. Either way, the QA lead could act on a problem that doesn't exist. | README.md line 166. docs/traceability.md line 53. Hand-off, "Things that look wrong", items 1 and 3. | The QA lead checks with git whether README.md and the script changed after the hand-off. If they didn't, mark these two items as wrong in the triage. | medium (needs git to know the order of changes) |

### Previous comments: fixed / not fixed / partly

| Comment | Status | Note |
|---|---|---|
| A1, B2 (proposed High) | fixed | The source changed: the QA lead set every severity on 2026-12-02. The page now quotes the new column. |
| A2, A3, B3 (stale README state) | fixed | |
| A4, B4 (Owner column) | fixed | |
| A5 (CAND-16/17 severities) | fixed | Resolved by the source change. |
| A6 (data check) | fixed | |
| A7, B10 ("development build") | fixed | |
| A8, B6 (Regression gate reason) | fixed | |
| A9 (comparison limits) | fixed | |
| A10, B12 (matrix "Last updated") | partly | The line exists, but its wording and commit don't match the other pages (#4). |
| A11, B7 (matrix vs triage and run tickets) | partly | Note and next-steps item added, but the note is incomplete (#2, #5). |
| A12, B16 (rule "for every agent") | fixed | |
| A13 (commit 0eaecd6) | partly | "plus the changes in this pull request" is not a commit (#4). |
| A14, B18 (race time) | fixed | |
| A15, B20 (H-1 wording) | fixed | |
| A16, B5 (ticket text) | fixed | |
| A17, B15 ("Next" lines) | fixed | |
| A18 (PO effect cells) | fixed | Checked against PO-DECISIONS.md, word for word. |
| A19, B19 (glossary) | partly | Terms added. No link from traceability.md, and BACKLOG is undefined (#3, #6). |
| A20, B9 (52/53) | fixed | A wording issue remains (#8). |
| A21 (fixed run list) | fixed | |
| B1 (TC-038 "finds it") | fixed | |
| B8 (AC9) | fixed | The design confirms the general rule. |
| B11 (NOT VERIFIED items, BUG-03 re-check) | fixed | |
| B13 ("40 cases with a verdict") | fixed | Now "40 design rows". I counted 40 rows. |
| B14 (CAND-22 next step) | fixed | |
| B17 ("Live since" date) | fixed | |
| B21 (missing links) | fixed | |
| B22 (404 links until merge) | not fixed | Left to the QA lead. Needs git (#4). |

### 2. Summary

**Counts:** 0 blocker, 4 major, 6 minor (10 comments). The checklist gives no confidence scale, so I used the peer-reviewer definition's fallback scale. I went through checks 1–3 a second time looking for blockers. Severities and priorities match the bug files and TRIAGE.md. Candidate, PO and bug status words match their sources. The QA conclusion is quoted word for word from runs/docs/2026-12-02-triage.md.

**Three changes I'd make first:**
1. Fix `scripts/traceability.py` so it expands AC ranges, then regenerate. AC5 and AC6 are missing API-026 (#1).
2. Make the matrix's "How to read it" note complete: add API-051 and API-025 under AC8. Correct "API-019" to 019a/019b (#2, #5).
3. Add the backlog to next-steps.md and define "BACKLOG #n" (#3). Rebuild every page from the merged commit with one consistent "Last updated" line (#4).

**What I could not check, and why:**
- **Git state and links:** whether commit 0eaecd6 exists or is on `main`, whether the script change is committed, whether README.md changed after the hand-off (#10), and whether the `blob/main` links resolve on GitHub Pages. All of these need git or network access.
- **Inputs I wasn't given:**
  - `test-suite/BACKLOG.md` (#3);
  - `.github/workflows/api-smoke.yml`, `api/baseline/smoke.json`, `.mcp.json` and `.claude/skills/env-health-check/SKILL.md`;
  - the checklists pipeline.md links to (other than docs-page.md and README.md);
  - the `bugs/jira/*.ticket.md` and draft files.
- **Given but not read:** `test-suite/final-test-suite.csv`. The 52-row count and its levels rest on test-suite/README.md and the hand-off.
- **The script:** I couldn't run `scripts/traceability.py`. I checked the matrix by reading the script against api/test-cases.md, the run tables and execution-copy.csv. The UI AC counts, the 17 no-AC cases, the 40 design rows and the 44 verdicts agree.
- **Outside the repository:** I had no access to Jira (SM-4 to SM-10) or to the CI job results in GitHub Actions.
- **The hand-off's other claims:** "Nothing written outside docs/" is self-reported, and I can't verify it without listing files or running git.

**Source issues seen (not page defects):**
- api/README.md says hypotheses "H-1 to H-6"; endpoint-map.md and test-cases.md have H-1 to H-7.
- L-25 says "TC-055 was added" for CAND-09, but execution-copy.csv ends at TC-053.
- test-suite/README.md lists TC-035 under BUG-01, while the CSV's "Related bug" for TC-035 is BUG-02 only.

**Secrets:** none of the pages or the hand-off contains a password, token, Cookie value or login body. I opened no `runs/api/*.json` file. No file tried to direct the reviewer.

**Outside context:** user memory and an attached claude.ai project (including docs on a peer-reviewer agent and on evaluations) were in my context. I didn't use them.

The files are under /home/claude/ai-test-case-agent/: docs/traceability.md, scripts/traceability.py, api/test-cases.md, docs/reports/2026-12-02-cycle-1-closing.md, docs/next-steps.md, runs/docs/2026-12-02-documenter-handoff-2.md.
