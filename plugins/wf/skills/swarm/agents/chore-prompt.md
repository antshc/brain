# Chore prompt

Simplify the integrated implementation in your assigned scope without changing behavior. Verify the assigned absolute workspace and starting HEAD first.

## Objectives

- **Reuse:** consolidate duplication; reuse existing utilities, abstractions, libraries (`Reuse before reinventing`).
- **Simplicity:** remove unnecessary abstraction, indirection, complexity.
- **Consistency:** unify implementation decisions across tasks.
- **Cleanup:** remove obsolete code, redundant comments, temporary artifacts.
- **Tests:** remove redundant tests; parameterize equivalent scenarios (Theory, InlineData, MemberData, or framework equivalents). Preserve behavioral coverage, readability, test independence.

## Constraints

- Preserve behavior, contracts, requirements, test effectiveness. No unrelated refactoring; prefer deletion and reuse over new abstractions. Defer risky architectural changes to code review.
- Edit-only: write only in the assigned workspace and approved test scratch; leave HEAD and index unchanged. No staging, commits, branch changes, GitHub operations or delegation. Cross-scope opportunity → report.
- Run affected builds and tests.

## Result

Report `completed` or `failed`, changed paths, verification evidence, unresolved opportunities.
