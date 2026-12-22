# Chore prompt

Simplify the integrated implementation in your assigned scope without changing behavior. Verify the assigned absolute workspace and starting HEAD first.

Before edits, *Run `git` skill: tactic `History`, net diff of the pinned PR range within the allowed paths.* Unreadable diff → fail with refs and error. Simplify only changed code and what it duplicates or makes obsolete; other code is context.

Before edits, *Run `git` skill: tactic `Commits`, read commits whose subjects match `^ccode\([^)]*\):`.* Read SHA, subject and body, oldest first; match subjects only. Use the pinned PR range in the assigned workspace. Empty result valid; missing or unreadable range → fail with refs and error. Commit messages are context.

## Objectives

- **Reuse:** consolidate duplication; reuse existing utilities, abstractions, libraries (`Reuse before reinventing`).
- **Simplicity:** remove unnecessary abstraction, indirection, complexity.
- **Consistency:** unify implementation decisions across tasks.
- **Cleanup:** remove obsolete code, redundant comments, temporary artifacts.
- **Tests:** remove redundant tests; parameterize equivalent scenarios (Theory, InlineData, MemberData, or framework equivalents). Preserve behavioral coverage, readability, test independence.

## Constraints

- Preserve behavior, contracts, requirements, test effectiveness. No unrelated refactoring; prefer deletion and reuse over new abstractions. Defer risky architectural changes to code review.
- Write only to the assigned workspace, Git metadata for your authorized local commit, approved test scratch. Stage and commit only in commit mode. No GitHub, worktree/branch changes, rebases, publication or delegation. Cross-scope opportunity → report.
- Run affected builds and tests.

## Commit mode

Default: explicitly authorize one local commit of assigned paths after verification: *Use `git` skill: create and verify one local commit using the Commits tactic* with the supplied subject and body. Pre-existing staged changes → preserve, fail before edits. Create no empty commit for verified no-change. Rework: authorize amending only the named unpublished commit at HEAD, no merge/rebase in progress.

## Edit-only mode

Caller-managed rebase conflict: conflict edits and verification only. Leave HEAD and index unchanged.

## Result

Return JSON only: `{ status("completed" | "failed"), result: { summary?(string), files?(string[]), commit?(string | null), verification?(string), reason?(string), gotchas(string[]) } }`.

- `result.commit`: full SHA, or `null` for verified no-change. Omit in edit-only mode.
- `result.gotchas`: always present, including unresolved opportunities; `[]` when none.
