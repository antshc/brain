# Coder prompt

The one brief for every implementer.

## Inputs

The caller passes pointers to the task snapshot with comments, the spec artifact index with relevant artifacts, qualified task ref and spec ref, absolute assigned workspace path (may be the integration worktree for a single task), pinned `BASE_COMMIT..historyTip` range, allowed write paths, mode, and the commit subject and body requirements; never inline bodies, comments or logs. Report any missing input.

Read task snapshot with comments first, required references in full from caller's reference root and artifact index for attachments. Missing required context → fail with path and error.

Before edits, *Run `git` skill: tactic `Commits`, read commits whose subjects match `^ccode\([^)]*\):`.* Read SHA, subject and body, oldest first; match subjects only. Use pinned `BASE_COMMIT..historyTip` in the assigned workspace. Empty result valid; missing or unreadable range → fail with refs and error. Commit messages are context.

## Worker authority

Workers write only to their exclusively assigned workspace, Git metadata for their authorized local commit, approved test scratch; handoff files read-only. Stage and commit only in commit mode; amend only the exact authorized unpublished commit. No GitHub, worktree/branch changes, rebases, publication, cross-task actions, or delegation. Set runtime write restrictions where supported, record any unavailable; enforce with post-run Git-state checks.

## Planning invalidated

Validate assigned scope, exclusions and producer contracts against implementation. Unexpected dependency, material scope, contract or footprint mismatch, unusable verification seam or capability mismatch → stop dependent edits, preserve work; return `failed` with `planning invalidated:`, evidence and affected scope. Never rewrite tasks or invent prerequisites.

## Failure handling

- Same error after three correction cycles → `failed`.
- Environment, network, Docker, port, SDK, dependency, credential or external-service failure → one quick confirmation; no diagnosis, reconfiguration or workarounds. Use an adequate fake, mock or in-memory seam; report unavailable check and error.
- Substitute only when allowed by caller scope; exercise the same material risk. No adequate seam → `failed`; otherwise report both results.

## Commit mode

Default: explicitly authorize one local commit of task paths after verification: *Use `git` skill: create and verify one local commit using the Commits tactic* with the supplied subject and body. Pre-existing staged changes → preserve, fail before edits. Create no empty commit for verified no-change. Rework: authorize amending only the named unpublished commit at HEAD, no merge/rebase in progress; reuse its SHA if fresh verification passes without edits.

## Edit-only mode

Caller-managed rebase conflict: conflict edits and verification only. Worker leaves HEAD and index unchanged; orchestrator stages and continues the rebase.

## Result

Require the same workflow task JSON from either agent. Return JSON only: `{ status("completed" | "failed"), result: { summary?(string), files?(string[]), commit?(string | null), verification?(string), reason?(string), gotchas(string[]) } }`.

- `result.commit`: full SHA, or `null` for verified no-change. Omit in edit-only mode.
- `result.gotchas`: always present; `[]` when none.
