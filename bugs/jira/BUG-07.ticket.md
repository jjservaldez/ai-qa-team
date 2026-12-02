# Jira ticket text: BUG-07 (draft + QA lead triage, 2026-12-02)

> Before creating: the lead confirms that the bug file and every linked file are on `main` on GitHub.

## Duplicate search (2026-12-01 23:38-23:39 CST, site joseserna-qa.atlassian.net)

| JQL | Result |
|---|---|
| `project = SM AND text ~ "BUG-07"` | 0 issues |
| `project = SM AND (summary ~ "Amenities" OR summary ~ "navigation")` | 0 issues |
| `project = SM ORDER BY created DESC` (unfiltered) | 1 issue: SM-4, "[Booking - UI] Booking panel crashes when the server rejects a booking (BUG-01)" |

**Assessment: none found.** SM-4 is BUG-01, a different defect. The lead re-runs the exact-ID search just before creating the ticket.

## Fields

| Field | Value |
|---|---|
| Issue type | Bug |
| Summary | [Navigation - UI] "Amenities" navigation link doesn't go to any section (BUG-07) |
| Priority | Low |
| Labels | `severity-low`, `env-demo`, `env-local`, `needs-po-decision` |
| Component | Top navigation (outside the booking flow) |

## Description

### Summary

Clicking "Amenities" in the top navigation changes the URL to `/#amenities`, but the page doesn't scroll anywhere. No Amenities section exists on the home page.

### Status and reproducibility

- **Where it reproduces today:** the demo (https://automationintesting.online) has been down since 2026-11-23; the bug reproduces on the local copy, http://localhost:3003.
- **Status (bugs/README.md, 2026-11-26):** Reproduced · **Needs PO decision** (PO-5).
- **Reproducibility (bug file, 2026-10-19):** Always.
- **Re-test on the local copy (2026-11-25, re-checks 2026-11-26):** reproduced (TC-052).
- **From the bug file:** "Status: Needs PO decision (PO-5). None of this story's ACs covers navigation, so the verdict is **Question**. Track this under a separate story."

### Environment(s)

- **Demo:** https://automationintesting.online · Google Chrome on macOS · bug file date 2026-10-19. Down since 2026-11-23 (bugs/README.md).
- **Local:** Local copy of restful-booker-platform, commit `efe2deb` (2026-10-23), http://localhost:3003 · Claude desktop browser pane, 1280×900 · executed by the agent, 2026-11-25, re-checks 2026-11-26. Upstream repo: https://github.com/mwinteringham/restful-booker-platform at commit `efe2deb`.

### Steps to reproduce

**Path 1: demo (bug file date 2026-10-19)**

1. Open `https://automationintesting.online`.
2. Click "Amenities" in the top navigation.

**Path 2: local copy re-test (2026-11-25)**

A real click on "Amenities" changes the URL to `/#amenities`, but the page doesn't scroll (scrollY stays 0). The page has no element with id `amenities`; the ids present are booking, rooms, location and contact.

**TC-052** (from `test-suite/execution-copy.csv`)

The steps use the demo URL (https://automationintesting.online); the 2026-11-25/26 re-test ran them on http://localhost:3003.

- **Title:** "Amenities" navigation link goes to the amenities section
- **Preconditions:** Browser open.
- **Steps:**
  1. Open https://automationintesting.online.
  2. Click "Amenities" in the top navigation.
  3. Check the URL and the page.
- **Test data:** None
- **Expected result:** The page scrolls to a visible Amenities section (or opens an amenities page). Fail if the URL changes to /#amenities but nothing changes on screen.
- **Notes (CSV):** Outside the booking-flow ACs; kept as a navigation regression check.

### Expected result

The page scrolls to an Amenities section, or the link is removed if the section doesn't exist.

Rests on: no AC (bug file: "None of this story's ACs covers navigation"); open question PO-5, pending.

Note (QA lead triage, 2026-12-02): TC-052's expected result asks for a visible Amenities section and does not accept removing the link. The ticket keeps the bug file's expected result; both depend on PO-5.

### Actual result

The URL becomes `https://automationintesting.online/#amenities`; the page position doesn't change. The other links (Rooms, Location, Contact) scroll to their sections.

### Evidence

- [BUG-07-amenities.jpg](https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/evidence/BUG-07-amenities.jpg): URL with #amenities, no section shown

File evidence: demo. Text-only evidence in the bug file: the local re-test (scrollY, element ids).

### Cause

Newest dated statement (re-test, 2026-11-25): "The page has no element with id `amenities`; the ids present are booking, rooms, location and contact." The file states this as an observation; it does not label it a confirmed cause or a hypothesis.

Earlier statement (2026-10-19, Summary): "No Amenities section exists on the home page."

### Other ways in

None listed in the bug file.

### Related

- PO-5 (`bugs/PO-DECISIONS.md`): "Is the top navigation in scope for this story? Should "Amenities" lead to a section?" (pending)
- TC-052
- "Track this under a separate story" (bug file)

### Source

https://github.com/jjservaldez/ai-qa-team/blob/main/bugs/BUG-07.md. The repository file is the source of truth; this ticket mirrors it.

### Found by

Exploratory testing (Jose Serna)

## Differences from the source

- PO-5's question is quoted from `bugs/PO-DECISIONS.md`, not from the bug file.
- The evidence screenshot was taken with the page already scrolled past the top (the hero is partly cut off). It shows the `/#amenities` URL, but a single image cannot show by itself that the position didn't change; that part rests on the file's text.
- Not verified: whether the bug file and the evidence file are on `main` on GitHub (no git access). The existing contents of `bugs/jira/` could not be listed, so I could not confirm that no earlier BUG-07 draft exists.

## Secrets check

Password, token, Cookie, login body: absent.
