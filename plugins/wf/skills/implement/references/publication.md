# Publication

Both modes publish each task after the orchestrator validates its commit on the integration branch. Read back every write before claiming success.

## Publication checkpoint

The orchestrator is the sole writer of `RUN_DIR/publication-checkpoint.json`, outside the integration worktree. Save it atomically with `GH_TOOL run checkpoint --run-dir RUN_DIR --input FILE` from a separate input file; remove only temporary input files this run owns.

- `run`: generated stable `id` (UUID or alphanumeric segments separated by hyphens), `specRef`, `sourceRepository`, `baseBranch`, `baseCommit`, `integrationBranch`, `worktreePath`, `mode`, `maxParallel`. Save before the first worker launch; preserve the identity on resume.
- `tickets`: object keyed by the effective graph task's `key`. Each entry holds `ref`; in parallel mode the reserved worker `branch` and `worktreePath` (omitted before reservation and in sequential mode); and verified state as it advances: `commit`, `verifiedAt`, `evidence` paths, `pushedHead`, `prNumber`, `prUrl`, `evidenceCommentId`, `closure`. Unknown publication fields are null. Persist the exact body file and publication inputs before sending a write. Record the launch base and worktree/branch when preserving unfinished work.
- No-change evidence: same task key, null commit, exact checked SHA; no remote publication checkpoints.
- Chore: record verified evidence and the SHA before its push so an interrupted push can be reconciled.

## Task publication

1. **Validated locally.** Record the exact integration SHA and evidence. Require a clean integration worktree, the expected branch and ancestry, and the approved result. Refresh the task labels/state; HITL or closed without completion → preserve and block the task.
2. **Pushed.** Inspect the remote head. Already at the verified integration SHA → record it without pushing. Absent or at the expected prior head with a fast-forward update → `GIT_TOOL branch push --checkout WORKTREE_PATH --repo SOURCE_REPOSITORY --remote REMOTE --name INTEGRATION_BRANCH --expected INTEGRATION_SHA --previous PRIOR_SHA_OR_ABSENT --set-upstream`. Confirm and record the remote head. Unexpected head → preserve and block.
3. **Draft PR verified.** Apply *Pull request* with the pushed SHA; record the verified PR number and URL.
4. **Evidence verified.** `GH_TOOL issue comment REF --body-file F --run-id ID` in the task's owning repository, with a body recording the integration SHA, validation, and PR URL. Keep its exact text for retries. The helper reuses the matching marked comment and reads back new comments; duplicate markers or changed text require reconciliation. Record the comment ID.
5. **Closure verified.** Apply *Closure*; update the checkpoint and make the verified completion available to the frontier. Publication fails → preserve the checkpoint and return the failure to the [graph loop](../SKILL.md#execute-the-task-graph).

## Pull request

Publish only a verified commit ahead of the base with a confirmed pushed head. *Load and follow the `github` skill to draft PR metadata using the Pull requests tactic* from the canonical initiative ID, verified head/base, intent, rationale, actual changes, observed verification, and plain references. Then:

```bash
GH_TOOL pr publish --source-repository R --base B --head H --title T --initiative-id I --rationale-file F --changes-file F --evidence-file F --refs REF…
```

- `--rationale-file`: terse `-` bullets grounded in the spec/tasks. `--refs`: the spec and every verified integrated task; track deferred or no-change status separately from implemented coverage.
- The helper creates or updates a matching open draft, preserves user-authored text, and converts legacy managed closing references to plain references.
- **Read back** with `GH_TOOL pr read --source-repository R --head H --initiative-id I --expect-refs REF…`. Compare draft state, base, branch, pushed SHA, rationale, and coverage. Report checks as `pending`, `failed`, `absent`, or `passed`; required pending or failed checks block spec closure.

## Closure

After the integration SHA, pushed head, PR, and evidence comment are verified, run `GH_TOOL issue close REF --run-id ID --evidence-comment N`. The helper verifies the marked comment belongs to this task and run, closes as completed, and reads back the state; it reuses a completed closure only with matching evidence. Keep the spec open. No-change, skipped, deferred, or cancelled tasks retain their observed tracker state.

## Publication verification

1. Confirm implementation and chore changes are verified, committed, and pushed with a clean worktree; distinguish verified chore no-change from missing evidence.
2. `GH_TOOL pr read` with `--initiative-id` and `--expect-refs` for every integrated task; confirm the draft PR points to the exact pushed head and covers the spec and implemented tasks.
3. Refresh `GH_TOOL graph read`. Preserve each qualified task identity, validation and evidence pointers, observed closure, and blocker in the handoff. Report verified no-change separately in mixed runs; keep an open no-change task visible for the caller's spec closure gate. If tracker changes invalidate completion, return a blocked handoff.
4. Preserve the source, PR, final pushed SHA, worktree, checkpoint, and run/evidence pointers. Missing push, coverage, metadata, or unreadable evidence → fix and read back, or return a blocked handoff with the spec open.
