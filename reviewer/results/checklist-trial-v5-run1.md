# Checklist trial: v5-run1 reviewed with ui-test-cases v1 (2026-11-29)

**Question:** after moving the checks into `reviewer/checklists/ui-test-cases.md` (word for word), does the reviewer still find what the original definition found?

**Inputs:** the same as the original review (`runs/v5-run1.md`, ACs, UI map). Passes a and b ran on core v1 (before the self-review fixes), with the same model and setup.

## Numbers

| Review | Comments | Blocker | Major | Minor |
|---|---|---|---|---|
| Original (2026-11-24), `v5-run1-review-a.md` | 21 | 0 | 9 | 12 |
| Checklist, pass a, `v5-run1-review-checklist-a.md` | 10 | 0 | 5 | 5 |
| Checklist, pass b, `v5-run1-review-checklist-b.md` | 14 | 0 | 5 | 9 |

## The original 21 findings, found again?

| # | Original finding | Pass a | Pass b |
|---|---|---|---|
| 1 | Decision 1: maxlength makes a cut value Pass (major) | — | suite-level only |
| 2 | Failed AVAIL precondition = Blocked hides app defects (major) | yes | — |
| 3 | Date allocations collide on a rerun (major) | suite-level | suite-level |
| 4 | TC-002/015/045 link AC1 without the home page | yes | yes |
| 5 | TC-003: escaped `José` in "view source" | — | — |
| 6 | TC-006: form state after F5 | yes | — |
| 7 | TC-010: how to enter the emoji | — | yes |
| 8 | TC-018: no AVAIL precondition (major) | yes | yes |
| 9 | TC-019: values kept after a rejected submit | — | yes |
| 10 | TC-024: trimmed value gives a length error (major) | — | — |
| 11 | TC-025/026/027: message text is an unlabeled assumption | yes | yes |
| 12 | TC-026: a defect cascades into TC-005 | — | — |
| 13 | TC-029: no branch when no card is shown (major) | yes | — |
| 14 | TC-032: past range may be rejected by AC10 | — | yes |
| 15 | TC-033/034/041: "asks the user to select dates" | — | yes |
| 16 | TC-036: 10 s vs. 60 s contradiction (major) | yes | yes |
| 17 | TC-037: silent booking never judged (major) | yes | — |
| 18 | TC-038: Back may land elsewhere | — | yes |
| 19 | TC-039: Lastname never rendered, XSS can't fail (major) | — | yes |
| 20 | TC-044: Double page with nothing shown | — | yes |
| 21 | TC-045: Today/Back behavior unsupported | yes | — |
| | **Found** | **10 of 21** | **13 of 21** |

- **Both passes together: 18 of 21.** Missed by both: #5 (TC-003), #10 (TC-024, major) and #12 (TC-026).
- **New in the checklist passes:** typed vs. picked dates (a); the R2 message location for AC10/AC11 errors, the booking horizon in TC-014/015, the reversed range in TC-030, the TC-037 reload time, and the raw URL in TC-041 (b).
- Every check number (2 to 8) still produced comments, and "other" was used for problems outside the list.

## Reading

A single pass now finds fewer comments (10 and 14, against 21 in the original pass and 19 in v5 run 2). Two passes of the same input differ a lot (only 6 findings in common), so one pass can't tell whether the drop comes from the move to a checklist or from normal variation. What is clear: **one pass misses findings; two passes recover most of them.** The comparison in `comparison-across-versions.md` used one pass per run, so its counts carry this variation too.

**Next step, open:** a control pass with the original definition (from git, `088f459`) on the same day and model would separate the two causes.
