# Publication

Orchestrator only. Publish each integrated task, then the chore, then hand off. Read back every write before claiming success.

## Publication checkpoint

Orchestrator is sole writer of `checkpoint`, outside the integration worktree. *Use `github` skill: save the checkpoint atomically from a separate input file using the Specs and issues tactic* (**Hand to a tool**); remove only input files this run owns.

- `run`: stable `id` (UUID or hyphen-separated alphanumerics), `specRef`, `sourceRepository`, `baseBranch`, `baseCommit`, `integrationBranch`, `worktreePath`. Save before the first launch; keep on resume. Record execution mode `single | multi` in `executionMode`; single task uses the integration branch and worktree, not a second ownership record.
- `tickets`: keyed by task `key` (local ID with `ref` = same ID; issue tasks: effective-graph `key` with qualified `ref`). Fields: reserved `branch`, `worktreePath`; as verified: `commit`, `verifiedAt`, `evidence` paths, `pushedHead`, `prNumber`, `prUrl`; issue tasks add `evidenceCommentId`, `closure`. Unknown fields null. Persist exact body file and inputs before each write. Preserved unfinished work records launch base, worktree, branch.
- No-change: same key, null commit, exact checked SHA; no remote fields.
- Optional `chore`: PR identity, starting head, worker scopes and ownership, evidence pointers, verified cleanup commits, final head, status `planned | verified | published | blocked`. Persist before writes and after each transition; keep prior attempts when the task tip changes.

## Task publication

1. **Validated locally.** Record integration SHA and evidence. Require clean integration worktree, expected branch and ancestry. Local tasks: every blocker done in `tasks`. Issue tasks: refresh labels/state; HITL or closed without completion → preserve, block.
2. **Pushed.** Remote already at the integration SHA → record. Absent or at the expected prior head → *Use `git` skill: push `INTEGRATION_BRANCH` from `WORKTREE_PATH` to the source remote, expecting `INTEGRATION_SHA` over the prior head (or absent), setting upstream, using the Branches tactic*; record the remote head. Unexpected head → preserve, block.
3. **Draft PR.** Apply *Pull request*; record PR number and URL.
4. **Evidence.** Body: integration SHA, validation, PR URL; keep exact text for retries. Local tasks: save `evidence` under the task ID and reuse it as *Pull request* input. Issue tasks: *Use `github` skill: comment on the task in its owning repository from a body file with the run ID using the Issues tactic*; record comment ID. Duplicate markers or changed text → reconcile.
5. **Done.** Local tasks: mark done in `tasks`. Issue tasks: *Closure*. Update the checkpoint. Failure → preserve checkpoint, return to the graph loop.

## Pull request

Only a verified commit ahead of base with a confirmed pushed head. First *Run `polish` skill: route `github`, write PR bullets, PR description, TL;DR* for the changes file. *Use `github` skill: draft PR metadata using the Pull requests tactic* from initiative ID, head/base, actual decisions, rationale, observed verification, plain references. Then *Use `github` skill: publish the managed draft PR using the Pull requests tactic* with source repository, base, head, title, initiative ID, changes file, evidence file, refs.

- Changes file: *Run `polish` skill: route `github`, write PR bullets, PR description, TL;DR, decisions, non-obvious effects, outside-diff facts.* Never one bullet per task or file. Zero bullets is valid. Evidence file: critical verification bullets. Refs: the spec and every integrated issue task only. Exclude no-change-verified, deferred, and skipped tasks from PR refs; track them separately from implemented coverage.
- **Read back:** *Use `github` skill: read the PR for source repository, head, initiative ID and expected refs using the Pull requests tactic*. Compare draft state, base, branch, pushed SHA, rationale, coverage. Checks `pending | failed | absent | passed`; required pending or failed checks block spec closure.

## Closure

Issue tasks only. After SHA, pushed head, PR, evidence comment are verified: *Use `github` skill: close the task with the run ID and evidence comment using the Issues tactic*. Keep the spec open. No-change, skipped, deferred, cancelled tasks keep their tracker state.

## Chore publication

Keep task checkpoint entries and evidence SHAs unchanged. Chore commits stay separate ordinary commits; never amend task commits. Record each integrated commit before pushing. Push as in *Task publication* step 2, read back, refresh the same draft via *Pull request* with cumulative changes and verification, task coverage unchanged; no new PR, task comments or closures. Verify same PR number, draft, base, final head, then checkpoint `published`. No changes (including orchestrator-verified no-cleanup): starting head = final head; record investigation and cumulative verification evidence, verify the PR, checkpoint `published`, no push.

## Final description

After *Chore publication*, also when chore changed nothing. *Use `git` skill: read the net diff from the PR merge base to the final head using the History tactic.* *Use `github` skill: read the current PR body using the Pull requests tactic*. *Run `polish` skill: route `github`, write PR bullets, PR description, TL;DR* into a new changes file from that diff and the current bullets; drop bullets that are irrelevant or unsupported by the final diff. Republish via *Pull request* with the same head, evidence and refs, then read back. Text outside the managed block stays.

## Publication verification

1. Implementation and chore changes verified, committed, pushed, worktree clean; chore checkpoint `published` for the exact final head.
2. *Use `github` skill: read the PR with the initiative ID and expected refs for the spec and every integrated issue task using the Pull requests tactic*; draft points to the pushed head and covers spec and implemented tasks.
3. Spec mode only: *Use `github` skill: refresh the graph read using the Specs and issues tactic.* Tracker changes invalidating completion → `blocked`. Keep open no-change issue tasks visible for the caller's closure gate.
4. Missing push, coverage, metadata or unreadable evidence → fix and read back, or `blocked` with the spec open.

## Implementation handoff

Save data-only `handoff`; pass its store pointer, never internal scripts or references. `null` for unavailable scalars, `[]` for none; missing required state → `blocked` with partial values kept. `already-satisfied`: null PR and pushed-head fields, no publication verification.

Save JSON only: `{ status("ready" | "already-satisfied" | "blocked"), blockers(string[]), specRef(string), specUrl(string), sourceRepository(string), trackerRepository(string), prUrl(string | null), store("sql" | "json"), initiativeId(string), remote(string), integrationBranch(string), baseBranch(string), baseCommit(string), headCommit(string | null), harnessRoot(string), sourceRoot(string), worktreesRoot(string), worktreePath(string | null), runDir(string | null), specFile(string), graphFile(string | null), tasksFile(string), plannerFile(string), modelOutcomesFile(string), tasks({ id(string), file(string | null), commit(string | null), status("integrated" | "base-verified" | "no-change-verified" | "deferred" | "blocked"), verifiedAt(string | null), evidence(string[]), evidenceCommentId(string | null), closure("completed" | "open" | "closed-other" | null) }[]), publication: { verified(boolean), draft(boolean), checks("passed" | "pending" | "failed" | "absent"), problems(string[]) } }`.

- `status`: `ready` = integrated changes, verified publication; `already-satisfied` = verified zero-change run on base; else `blocked` with `blockers`.
- `sourceRepository`, `trackerRepository`: `owner/repo`. `headCommit`: final pushed SHA.
- Paths absolute, resolved once; `runDir` JSON store only; `worktreePath` `null` once removed.
- `*File`: store pointers to `spec`, `effective-graph` (issue tasks, else `null`), `tasks`, `planner`, `model-outcomes`.
- `tasks`: every task; `id` local ID or qualified ref; `verifiedAt` exact evidence SHA; `file`, `evidenceCommentId`, `closure`: issue tasks only, `null` for local tasks. Empty only with a blocker.
- `publication`: read-back results; `problems`: metadata, coverage, posting failures.
