# Checklist: agent definition (v1)

Use for: a new or changed agent in `.claude/agents/` (or a skill in `.claude/skills/`).
Inputs that go with it: the definition, the documents it must agree with (the design or rules it applies, the README with its commands, the latest triage), and one sibling agent for comparison.

Written from the findings of `reviewer/results/api-tester-agent-review-a.md` (2026-11-29).

## What to check

1. **Conflicting rules.** Two rules that can't both be followed, or a task the agent is given that a "never" forbids. Two runs would settle it differently.
2. **Destructive actions and hosts.** What the agent may delete or change, where, and with whose authorization. Anything destructive outside the local copy needs the lead's instruction per step.
3. **Files it may write.** A closed list of files and when. Raw outputs, reviews, triage files and earlier runs are never overwritten; output names never collide with earlier runs.
4. **Secrets.** Passwords, tokens and cookies are never asked for, typed, printed, logged or committed. The check it runs to see that a secret is present doesn't print it.
5. **Missing or broken inputs.** For every input, script, port or tool: what the agent does when it's missing or errors. It stops and marks the work Blocked; it never rebuilds an input from other documents.
6. **Consistency with the rules it applies.** The definition matches the design, the verdict rule, the README commands and the decisions in force. Where a sibling agent handles the same thing (commit, evidence, verdicts), the two agree or the difference is explained.
7. **Scope and stop points.** What is the agent's call and what is the QA lead's (severity, ticket IDs, triage, backlog, commits). Where it stops and hands over.
8. **Evidence and honesty.** It can't report Pass without a check that ran; outcomes include "inconclusive"; its report says what it couldn't do.

## After the pass: the definition as a whole

- Concurrency: what happens if another agent or the lead uses the same environment at the same time.
- Tools allowlist in the frontmatter matches what the definition needs.
- A new team member could follow it without asking anything.

## Output (this checklist)

### 1. Comments

| # | Section | Severity | What is wrong | Evidence | Concrete fix | Confidence |
|---|---|---|---|---|---|---|

- **Severity:** **blocker**: following the definition can cause data loss, a leaked secret or a wrong verdict; **major**: two runs would behave differently; **minor**: clarity.

### 2. Summary

Counts by severity, the three changes you would make first, and what you could not check, and why.
