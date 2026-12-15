# Publication

Orchestrator-only stack publication, per-task review, alignment, handoff, and resume procedures. Each verified task becomes one draft stack PR; the integration branch carries one aggregate draft PR with all changes. Read back every write before claiming success.

## Contents

- Publication checkpoint
- Task publication
- Layer pull request
- Aggregate pull request
- Review and address
- Align next task
- Chore layer
- Closure
- Publication verification
- Implementation handoff
- Resume publication

## Publication checkpoint

The orchestrator is the sole writer of `RUN_DIR/publication-checkpoint.json`, outside the integration worktree. Save it atomically with `GH_TOOL run checkpoint --run-dir RUN_DIR --input FILE` from a separate input file; remove only temporary input files this run owns.

- `run`: generated stable `id` (UUID or alphanumeric segments separated by hyphens), `specRef`, `sourceRepository`, `baseBranch`, `baseCommit`, `integrationBranch`, `worktreePath`, `mode` (`sequential`). Save before the first worker launch; preserve the identity on resume.
- `tickets`: object keyed by the task's `key` in `stack.json`. Each entry holds `ref` and, as it advances: `commit`, `verifiedAt`, `evidence` paths, `layerBranch`, `layerBase`, `layerTip`, `layerPrNumber`, `layerPrUrl`, `review` (`status`, posted comment IDs), `address` (`status`, open thread IDs with the action needed), `pushedHead`, `evidenceCommentId`, `closure`, `alignedNext` (ref or null). Unknown fields are null. `layerBranch` and `layerPrNumber` never change once recorded. Persist the exact body file and publication inputs before sending a write.
- `aggregate`: `prNumber`, `prUrl`, `pushedHead`. `stack`: `linked`, `linkError`, ordered layer PR numbers.
- No-change evidence: same task key, null commit, exact checked SHA; no layer, no remote publication.
- Chore: record verified evidence and the SHA before its layer push so an interrupted push can be reconciled.

## Task publication

1. **Validated locally.** Record the exact integration SHA and evidence. Require a clean integration worktree, the expected branch and ancestry, and the approved result. Refresh the task labels/state; HITL or closed without completion → preserve and block the task.
2. **Layer pushed.** Follow execution *Stack layers* Create and Push; record `layerBranch`, `layerBase`, `layerTip`.
3. **Integration pushed.** Inspect the remote integration head. Already at the verified SHA → record it. Absent or at the expected prior head → `GIT_TOOL branch push --checkout WORKTREE_PATH --repo SOURCE_REPOSITORY --remote REMOTE --name INTEGRATION_BRANCH --expected INTEGRATION_SHA --previous PRIOR_SHA_OR_ABSENT --set-upstream`. Unexpected head → preserve and block.
4. **Aggregate verified.** Apply *Aggregate pull request*.
5. **Layer PR verified.** Apply *Layer pull request*.
6. **Reviewed and addressed.** Apply *Review and address*; then execution *Stack layers* Sync after address. Layer tip changed → repeat step 3 and *Aggregate pull request* for the new head.
7. **Evidence verified.** `GH_TOOL issue comment REF --body-file F --run-id ID` in the task's owning repository, with a body recording the layer tip SHA, validation, layer PR URL, aggregate PR URL, posted and open review threads. Keep its exact text for retries. The helper reuses the matching marked comment and reads back new comments; duplicate markers or changed text require reconciliation. Record the comment ID.
8. **Closure verified.** Apply *Closure*; update the checkpoint and pass the task as `--done` to `stack next`.
9. **Aligned.** Apply *Align next task*.

Any step fails → preserve the checkpoint and return the failure to the stack loop; the stack never advances past an unverified layer.

## Layer pull request

*Load and follow the `github` skill to open and link a stack of PRs using the Stacks tactic, and draft PR metadata using the Pull requests tactic*.

1. Title per PR format for the task; body = PR format sections for this task only, plus its Merge safety summary, `Stack: <position>/<known total>`, the aggregate URL, and a standalone last line `<!-- implement:aggregate AGGREGATE_URL -->`.
2. `GH_TOOL pr open --repo R --head LAYER_BRANCH --base BELOW --expected LAYER_TIP --title T --body-file F --draft`; `BELOW` = previous layer branch, or the base branch for the first layer. Record the number and URL.
3. `GH_TOOL stack link --repo R --checkout SOURCE_ROOT --base BASE_BRANCH --prs N…` with every layer PR so far, bottom first. `problems` → block. `linked: false` → record `linkError` as a warning; the verified base chain stays authoritative.

## Aggregate pull request

One draft PR from `INTEGRATION_BRANCH` to the base branch with all changes; never merged by this run. *Load and follow the `github` skill to draft PR metadata using the Pull requests tactic* from the canonical initiative ID, verified head/base, intent, rationale, actual changes, observed verification, and plain references. Then:

```bash
GH_TOOL pr publish --source-repository R --base B --head INTEGRATION_BRANCH --title T --initiative-id I --rationale-file F --changes-file F --evidence-file F --refs REF…
```

- `--changes-file`: a stack section listing layer PRs bottom first with task refs, then the actual change summary. State that the stack PRs are the merge path and this PR closes after they merge.
- `--rationale-file`: terse `-` bullets grounded in the spec/tasks. `--refs`: the spec and every verified integrated task.
- The helper creates or updates a matching open draft, preserves user-authored text, and converts legacy managed closing references to plain references.
- **Read back** with `GH_TOOL pr read --source-repository R --head INTEGRATION_BRANCH --initiative-id I --expect-refs REF…`. Compare draft state, base, branch, pushed SHA, rationale, and coverage. Record `aggregate`.

## Review and address

Run in the orchestrator session; `review` refuses wrapper subagents.

1. *Load and follow the `review` skill to review code changes and publish findings as PR comments, using route `code`* with the layer PR URL and `SOURCE_ROOT`. The layer PR diff is this task only. Record selected axes, posted comment IDs, and coverage. A failed or incomplete review → one retry; still failing → block the task.
2. No posted findings and no open threads → `address` `skip`; continue.
3. *Load and follow the `review` skill to group and investigate PR comments, apply fixes, and reply to every thread, using route `address`* with the layer PR URL, from `SOURCE_ROOT` as the current directory (its repository check reads it). It owns a worktree on `LAYER_BRANCH`, commits, pushes, replies, and resolves fixed threads. Fix each issue or close it with a concrete reply. Keep open only threads needing user action; record each with the action needed.
4. One remediation round per layer: rerun step 3 once when its gate still returns `proceed` after the push; then stop. Unverified fix or failed push → block the task.
5. Verify the remote layer head, then return to *Task publication*.

## Align next task

After closure, take `next` from a fresh `stack next`; none or `stop` set → skip. Write `RUN_DIR/notes/align-<key>.json` with the delivered task ref, layer PR URL, `layerBase..layerTip`, review outcomes and open threads, the next task ref and its refreshed snapshot path. Follow *Launch planner* in `align` mode with `{{analysisContext}}` pointing there and `{{baseCommit}}` = `layerTip`. Verify only the next task changed and its body reads back; merge `result.envelope` into the persisted planner envelope and record `alignedNext`. Failed alignment or a reported scope gap → block that task and its dependants with the gap.

## Chore layer

A verified chore commit becomes the top layer: Stack layers Create/Push with slug `chore`, *Layer pull request*, *Review and address*, Sync, integration push, and aggregate update. No task evidence or closure. Verified no-change → no layer.

## Closure

After the layer tip, pushed heads, layer PR, review outcome, and evidence comment are verified, run `GH_TOOL issue close REF --run-id ID --evidence-comment N`. The helper verifies the marked comment belongs to this task and run, closes as completed, and reads back the state; it reuses a completed closure only with matching evidence. Keep the spec open. No-change, stopped, or cancelled tasks retain their observed tracker state.

## Publication verification

1. Confirm implementation and chore changes are verified, committed, and pushed with a clean worktree; distinguish verified chore no-change from missing evidence.
2. `GH_TOOL stack read --pr TOP_LAYER_PR --trunk BASE_BRANCH`: layers equal the recorded layer PRs bottom first, every layer is an open draft, and the top layer head equals `INTEGRATION_BRANCH` head.
3. `GH_TOOL pr read` with `--initiative-id` and `--expect-refs` for every integrated task; confirm the aggregate draft PR points to the exact pushed head and covers the spec and implemented tasks. Report checks as `pending`, `failed`, `absent`, or `passed`.
4. Refresh `GH_TOOL graph read`. Preserve each qualified task identity, validation and evidence pointers, observed closure, and blocker in the handoff. Report verified no-change separately; keep an open no-change task visible for the caller's spec closure gate. If tracker changes invalidate completion, return a blocked handoff.
5. Preserve the source, PRs, final pushed SHA, worktree, checkpoint, and run/evidence pointers. Missing push, coverage, metadata, or unreadable evidence → fix and read back, or return a blocked handoff with the spec open.

## Implementation handoff

Write data-only `RUN_DIR/implementation-handoff.json`; pass its absolute path, never internal scripts/references. Use `null` for unavailable scalar data and `[]` for no entries; missing required state makes `status` `blocked`. An `already-satisfied` handoff has null PR and pushed-head fields, empty `stack.layers`, no publication verification, and no chore.

| Field | Content |
|---|---|
| `status`, `blockers` | `ready` after integrated changes and verified publication/chore; `already-satisfied` for a verified zero-change run on base; otherwise `blocked` plus reasons. |
| `specRef`, `specUrl`, `sourceRepository`, `trackerRepository`, `prUrl` | Qualified spec identity and URLs; explicit source/tracker `owner/repo`; `prUrl` = aggregate draft PR. |
| `stack` | `layers[]` bottom first: task `ref` (null for chore), `branch`, `prNumber`, `prUrl`, `tip`, `review` (`posted`, `open` thread IDs with needed action); `linked`, `linkError`. |
| `initiativeId`, `remote`, `integrationBranch`, `baseBranch`, `baseCommit`, `headCommit` | Validated routing, verified source remote, base SHA, final pushed SHA. |
| `harnessRoot`, `sourceRoot`, `worktreesRoot`, `worktreePath`, `runDir`, `evidenceRoot` | Absolute paths resolved once; roots outside the integration worktree. |
| `specFile`, `stackFile`, `plannerFile`, `modelOutcomesFile` | Refreshed absolute data pointers; `stackFile` is `stack.json`. Keep the planner envelope, model outcomes, and spec/task titles, bodies, and comments. |
| `tickets` | Every task in stack order: qualified `ref`, `file`, integrated `commit` or null, `status` (`integrated`, `base-verified`, `no-change-verified`, `stopped`, `pending`), `verifiedAt` exact evidence SHA or null, `evidence` pointers, `evidenceCommentId`, observed `closure` (`completed`, `open`, or `closed-other`); empty only with an explicit blocker. |
| `chore` | `status` (`verified`, `none-needed`, `failed`), `commits`, actual `model`, `effort`, validation `evidence` pointers (including skipped checks/errors). |
| `publication` | Read-back `verified` boolean, `draft` boolean (aggregate and every layer), `checks` (`passed`, `pending`, `failed`, `absent`), metadata/coverage and posting failures in `problems`. |

```json
{"status":"ready","blockers":[],"specRef":"tracker/repo#1","specUrl":"https://github.com/tracker/repo/issues/1","sourceRepository":"owner/repo","trackerRepository":"tracker/repo","prUrl":"https://github.com/owner/repo/pull/9","stack":{"layers":[{"ref":"tracker/repo#3","branch":"feat/refunds-01-schema","prNumber":7,"prUrl":"https://github.com/owner/repo/pull/7","tip":"<layer SHA>","review":{"posted":[11],"open":[]}}],"linked":true,"linkError":null},"initiativeId":"PAY-12","remote":"origin","integrationBranch":"feat/refunds","baseBranch":"main","baseCommit":"<base SHA>","headCommit":"<pushed SHA>","harnessRoot":"/harness","sourceRoot":"/harness/workspace/repo","worktreesRoot":"/harness/.worktrees/repo","worktreePath":"/harness/.worktrees/repo/refunds","runDir":"/harness/tmp/repo.runs/1","evidenceRoot":"/harness/tmp/repo.evidence","specFile":"/harness/tmp/repo.runs/1/spec.json","stackFile":"/harness/tmp/repo.runs/1/stack.json","plannerFile":"/harness/tmp/repo.runs/1/planner.json","modelOutcomesFile":"/harness/tmp/repo.runs/1/model-outcomes.json","tickets":[{"ref":"tracker/repo#3","file":"/harness/tmp/repo.runs/1/tickets/tracker_repo_3.json","commit":"<ticket SHA>","status":"integrated","verifiedAt":"<layer SHA>","evidence":["/harness/tmp/repo.runs/1/ticket-3.md"],"evidenceCommentId":123,"closure":"completed"}],"chore":{"status":"none-needed","commits":[],"model":"<actual model>","effort":"medium","evidence":["/harness/tmp/repo.runs/1/chore.md"]},"publication":{"verified":true,"draft":true,"checks":"pending","problems":[]}}
```

Failure: same shape, `status: blocked`, concrete `blockers`, partial values preserved, unavailable values `null`; claim publication/closure only after read-back.

## Resume publication

1. **Match the run.** Read the checkpoint from the explicit `RUN_DIR`; match its spec and routing to current read-only preflight. Retain the recorded run/evidence paths, including legacy paths; preflight's new-run defaults do not relocate a resume. A checkpoint with `mode` other than `sequential` or worker branches → stop; it predates stacked delivery. Use the recorded branch (a verified run suffix is part of its identity); reconcile it against Git state. Verify the pinned SHA is locally available and the recorded worktree is registered on the recorded branch. Do not repin the base.
2. **Reconcile state.** Compare local and remote integration and layer heads against the recorded base, layer bases, and tips. Read every recorded layer PR and the stack chain. Inspect every unsettled result and its evidence before counting it as done. Unexpected commits, dirty or ambiguous state, or missing proof → preserve work and return the exact blocker. Managed worktree → *Load and follow the `git` skill to reuse the worktree using the Worktrees tactic* with `RUN_DIR/worktrees/integration.json` and the reconciled expected HEAD before launching workers; a missing caller record blocks reuse.
3. **Resume publication** from the first *Task publication* step without verified read-back. Lost push response → compare the remote head before retrying. Lost PR response → query by recorded number or qualified source/head and validate metadata before any retry. Review/address → rerun the `address` gate; it decides remaining work from PR state. Evidence or closure → reuse the same run ID, input body, and comment ID; read back the exact evidence body again before retrying closure. Checkpoint each recovered step; recheck task labels and terminal state before writes. A previously verified closure changed → preserve tracker state and report the mismatch.
4. Return to *Prepare the run* for a fresh tracker snapshot, then revalidate completion evidence in the stack loop. Retain the checkpoint, worktree, and all evidence on a blocked exit. Resume chore only from verified recorded state; preserve any unverified local changes.
