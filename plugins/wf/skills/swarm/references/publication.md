# Publication

Orchestrator-only publication, handoff, and resume procedures. Both modes publish each task after the orchestrator validates its commit on the integration branch. Read back every write before claiming success.

## Publication checkpoint

The orchestrator is the sole writer of `RUN_DIR/publication-checkpoint.json`, outside the integration worktree. Save it atomically with `GH_TOOL run checkpoint --run-dir RUN_DIR --input FILE` from a separate input file; remove only temporary input files this run owns.

- `run`: generated stable `id` (UUID or alphanumeric segments separated by hyphens), `specRef`, `sourceRepository`, `baseBranch`, `baseCommit`, `integrationBranch`, `worktreePath`, `mode`, `maxParallel`. Save before the first worker launch; preserve the identity on resume.
- `tickets`: object keyed by the effective graph task's `key`. Each entry holds `ref`; in parallel mode the reserved worker `branch` and `worktreePath` (omitted before reservation and in sequential mode); and verified state as it advances: `commit`, `verifiedAt`, `evidence` paths, `pushedHead`, `prNumber`, `prUrl`, `evidenceCommentId`, `closure`. Unknown publication fields are null. Persist the exact body file and publication inputs before sending a write. Record the launch base and worktree/branch when preserving unfinished work.
- No-change evidence: same task key, null commit, exact checked SHA; no remote publication checkpoints.

- Optional `chore`: PR identity, starting head, worker scopes and ownership records, evidence pointers, verified cleanup commits, final head and status (`planned`, `verified`, `published`, `blocked`). Persist before writes and after each verified transition; retain prior attempts when the task tip changes. The existing checkpoint helper preserves this additional data.

## Task publication

1. **Validated locally.** Record the exact integration SHA and evidence. Require a clean integration worktree, the expected branch and ancestry, and the approved result. Refresh the task labels/state; HITL or closed without completion → preserve and block the task.
2. **Pushed.** Inspect the remote head. Already at the verified integration SHA → record it without pushing. Absent or at the expected prior head with a fast-forward update → `GIT_TOOL branch push --checkout WORKTREE_PATH --repo SOURCE_REPOSITORY --remote REMOTE --name INTEGRATION_BRANCH --expected INTEGRATION_SHA --previous PRIOR_SHA_OR_ABSENT --set-upstream`. Confirm and record the remote head. Unexpected head → preserve and block.
3. **Draft PR verified.** Apply *Pull request* with the pushed SHA; record the verified PR number and URL.
4. **Evidence verified.** `GH_TOOL issue comment REF --body-file F --run-id ID` in the task's owning repository, with a body recording the integration SHA, validation, and PR URL. Keep its exact text for retries. The helper reuses the matching marked comment and reads back new comments; duplicate markers or changed text require reconciliation. Record the comment ID.
5. **Closure verified.** Apply *Closure*; update the checkpoint and make the verified completion available to the frontier. Publication fails → preserve the checkpoint and return the failure to the graph loop.

## Pull request

Publish only a verified commit ahead of the base with a confirmed pushed head. *Load and follow the `github` skill to draft PR metadata using the Pull requests tactic* from the canonical initiative ID, verified head/base, actual decisions, rationale where applicable, observed verification, and plain references. Then:

```bash
GH_TOOL pr publish --source-repository R --base B --head H --title T --initiative-id I --changes-file F --evidence-file F --refs REF…
```

- `--changes-file`: decision bullets grounded in the implementation; empty if none. `--evidence-file`: critical verification bullets. `--refs`: the spec and every verified integrated task; track deferred or no-change status separately from implemented coverage.
- The helper creates or updates a matching open draft, preserves user-authored text, and converts legacy managed closing references to plain references.
- **Read back** with `GH_TOOL pr read --source-repository R --head H --initiative-id I --expect-refs REF…`. Compare draft state, base, branch, pushed SHA, rationale, and coverage. Report checks as `pending`, `failed`, `absent`, or `passed`; required pending or failed checks block spec closure.

## Closure

After the integration SHA, pushed head, PR, and evidence comment are verified, run `GH_TOOL issue close REF --run-id ID --evidence-comment N`. The helper verifies the marked comment belongs to this task and run, closes as completed, and reads back the state; it reuses a completed closure only with matching evidence. Keep the spec open. No-change, skipped, deferred, or cancelled tasks retain their observed tracker state.

## Chore publication

Keep task checkpoint entries and evidence SHAs unchanged. Record the chore result and cumulative verification evidence before publishing. Use the git skill Commits tactic for separate ordinary chore commits; never amend task commits. Record each verified local commit before any push. No-change result records the starting head as final head without creating a commit.

For changed results, use the Task publication guarded branch push with the recorded prior remote head and verified final SHA. Read back the remote head, then refresh the existing draft through *Pull request* with cumulative changes, verification and unchanged task coverage. Do not create a new PR or repeat task comments or closures. Verify the same PR number, draft, base and final head; checkpoint `published` only after read-back. On no changes verify the existing PR and checkpoint `published` without pushing.

## Publication verification

1. Confirm implementation and chore changes are verified, committed, and pushed with a clean worktree. Require a published chore checkpoint for the exact final head on the changes-complete path.
2. `GH_TOOL pr read` with `--initiative-id` and `--expect-refs` for every integrated task; confirm the draft PR points to the exact pushed head and covers the spec and implemented tasks.
3. Refresh `GH_TOOL graph read`. Preserve each qualified task identity, validation and evidence pointers, observed closure, and blocker in the handoff. Report verified no-change separately in mixed runs; keep an open no-change task visible for the caller's spec closure gate. If tracker changes invalidate completion, return a blocked handoff.
4. Preserve the source, PR, final pushed SHA, worktree, checkpoint, and run/evidence pointers. Missing push, coverage, metadata, or unreadable evidence → fix and read back, or return a blocked handoff with the spec open.

## Implementation handoff

Write data-only `RUN_DIR/implementation-handoff.json`; pass its absolute path, never internal scripts/references. Use `null` for unavailable scalar data and `[]` for no entries; missing required state makes `status` `blocked`. An `already-satisfied` handoff has null PR and pushed-head fields and no publication verification.

| Field | Content |
|---|---|
| `status`, `blockers` | `ready` after integrated changes and verified publication; `already-satisfied` for a verified zero-change run on base; otherwise `blocked` plus reasons. |
| `specRef`, `specUrl`, `sourceRepository`, `trackerRepository`, `prUrl` | Qualified spec identity and URLs; explicit source/tracker `owner/repo`. |
| `initiativeId`, `remote`, `integrationBranch`, `baseBranch`, `baseCommit`, `headCommit` | Validated routing, verified source remote, base SHA, final pushed SHA. |
| `harnessRoot`, `sourceRoot`, `worktreesRoot`, `worktreePath`, `runDir`, `evidenceRoot` | Absolute paths resolved once; roots outside the integration worktree. |
| `specFile`, `graphFile`, `plannerFile`, `modelOutcomesFile` | Refreshed absolute data pointers: spec snapshot, `effective-graph.json`, Swarm analysis, and worker-attempt evidence. Keep spec/task titles, bodies, and comments. |
| `tickets` | Every graph task: qualified `ref`, `file`, integrated `commit` or null, `status` (`integrated`, `base-verified`, `no-change-verified`, `deferred`, `blocked`), `verifiedAt` exact evidence SHA or null, `evidence` pointers, `evidenceCommentId`, observed `closure` (`completed`, `open`, or `closed-other`); empty only with an explicit blocker. |
| `publication` | Read-back `verified` boolean, `draft` boolean, `checks` (`passed`, `pending`, `failed`, `absent`), metadata/coverage and posting failures in `problems`. |

```json
{"status":"ready","blockers":[],"specRef":"tracker/repo#1","specUrl":"https://github.com/tracker/repo/issues/1","sourceRepository":"owner/repo","trackerRepository":"tracker/repo","prUrl":"https://github.com/owner/repo/pull/2","initiativeId":"PAY-12","remote":"origin","integrationBranch":"feat/refunds","baseBranch":"main","baseCommit":"<base SHA>","headCommit":"<pushed SHA>","harnessRoot":"/harness","sourceRoot":"/harness/workspace/repo","worktreesRoot":"/harness/.worktrees/repo","worktreePath":"/harness/.worktrees/repo/refunds","runDir":"/harness/tmp/repo.runs/1","evidenceRoot":"/harness/tmp/repo.evidence","specFile":"/harness/tmp/repo.runs/1/spec.json","graphFile":"/harness/tmp/repo.runs/1/effective-graph.json","plannerFile":"/harness/tmp/repo.runs/1/planner.json","modelOutcomesFile":"/harness/tmp/repo.runs/1/model-outcomes.json","tickets":[{"ref":"tracker/repo#3","file":"/harness/tmp/repo.runs/1/tickets/tracker_repo_3.json","commit":"<ticket SHA>","status":"integrated","verifiedAt":"<ticket SHA>","evidence":["/harness/tmp/repo.runs/1/ticket-3.md"],"evidenceCommentId":123,"closure":"completed"}],"publication":{"verified":true,"draft":true,"checks":"pending","problems":[]}}
```

Failure: same shape, `status: blocked`, concrete `blockers`, partial values preserved, unavailable values `null`; claim publication/closure only after read-back.

## Resume publication

1. **Match the run.** Read the checkpoint from the explicit `RUN_DIR`; match its spec and routing to current read-only preflight. Retain the recorded run/evidence paths, including legacy paths; preflight's new-run defaults do not relocate a resume. Use the recorded mode, worker cap, and branch (a verified run suffix is part of its identity); reconcile the branch against Git state. Verify the pinned SHA is locally available and the recorded worktree is registered on the recorded branch. Do not repin the base. A legacy run resumes only when the same facts can be reconstructed from handoff, Git, and tracker evidence; validate legacy snapshot refs and branch/worktree ownership before reusing a legacy path, and preserve and report legacy worktrees without a managed ownership record at cleanup.
2. **Reconcile state.** Compare local and remote integration heads against the recorded base and verified SHAs. Inspect every unsettled result and its evidence before counting it as done. Unexpected commits, dirty or ambiguous state, or missing proof → preserve work and return the exact blocker. Reconcile pending publications before new launches. Resume unfinished local work only when its identity and recorded starting state can be established. Managed worktree → *Load and follow the `git` skill to reuse the worktree using the Worktrees tactic* with `RUN_DIR/worktrees/integration.json` and the reconciled expected HEAD before launching workers; a missing caller record blocks reuse.
3. **Resume publication** from the first *Task publication* step without verified read-back. Lost push response → compare the remote head before retrying. Lost PR response → query by recorded number or qualified source/head and validate metadata before any retry. Evidence or closure → reuse the same run ID, input body, and comment ID; read back the exact evidence body again before retrying closure. Checkpoint each recovered step; recheck task labels and terminal state before writes. A previously verified closure changed → preserve tracker state and report the mismatch.
4. Reconcile optional chore state before new writes: compare recorded starting head, local commits, remote head, worktree ownership and evidence. Recover a lost push or PR response by read-back; never repeat a verified cleanup at the same head. Preserve incomplete or ambiguous edits and block until reconciled. A new task commit invalidates the previous chore result; retain its record and investigate the new combined diff.
5. Return to *Prepare the run* for a fresh graph read, then revalidate completion evidence in the graph loop. Retain the checkpoint, worktree, and all evidence on a blocked exit. Preserve any unverified local changes.
