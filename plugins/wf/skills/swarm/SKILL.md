---
name: swarm
description: >-
  Implement a GitHub spec, inline request, plan or sketch with one or more agents as verified commits on one draft PR. Use for /swarm, 'swarm this', 'swarm this spec', or 'swarm these tasks'.
---

# Swarm

Deliver verified task commits on one integration branch, a draft PR, and an implementation handoff. Swarm owns planning, execution, post-task chore and local workspace cleanup. Caller owns app verification, code review and address, stacking, spec closure.

Track phases as todos `phase-prepare`, `phase-breakdown`, `phase-execute`, `phase-chore`, `phase-handoff`. Read applicable references fully before use.

## Inputs and constraints

- **Input:** GitHub spec issue URL (**spec mode**), or an inline request, plan file or sketch (**request mode**).
- **Keep worktree:** retain the integration worktree and local branch only when the caller requests it; otherwise follow *Cleanup* in [Integration](references/integration.md).
- **Request mode:** the request is the spec: save it verbatim as the `spec` snapshot; run key and spec-ref fields = `request:<slug>`. Source repository = the one the request names, else the current checkout; base = its current branch; `INITIATIVE_ID` from the request; unresolvable → ask. Skip spec preflight and tracker reads. Rest of the workflow unchanged.
- **Tasks:** Ignore spec sub-issues. Decompose the parent spec or request into local tasks; reuse stored tasks on resume.
- **Harness:** launch from `HARNESS_ROOT`, a Git checkout. Multi-repo: source checkout `HARNESS_ROOT/workspace/<REPO>`, remote `origin`, git-ignored `workspace/`. Single-repo: `SOURCE_ROOT` = `HARNESS_ROOT`. Other layouts → preflight rejects; stop.
- **Routing (spec mode):** tracker repository = the spec's. Source repository = exactly one `repo:target:` label; base = exactly one `repo:base:` label; `INITIATIVE_ID` = spec title prefix before first `:`. Missing or conflicting → resolve before writes; only a user-confirmed older unlabeled spec may supply source repository and base explicitly.
- **GitHub:** only the orchestrator uses the `github` skill, except read-only lookups through Planner research. Unusable tooling → stop; failed operation → report, stop dependent work. Qualify the spec `OWNER/REPO#NUMBER`. Route Git, implementation and PR work to the source repository. Empty or 404 spec read = failure.
- **Authority:** orchestrator alone launches planning, implementation and chore agents, schedules, integrates, publishes, marks tasks done. Planner may delegate read-only investigation through `research`. One fresh implementer per task; rework uses that agent, at most two rounds total including replacements. Keep the PR draft and the spec open.
- **Isolation:** all worktree creation, writes, removals per [Integration](references/integration.md); preserve existing work. Apply *Worker authority* in [Coder prompt](agents/coder-prompt.md) to every launch and rework.
- **Run state:** every artifact (tasks, status, attempts, evidence, worktrees, checkpoint) lives in the [Store](references/store.md). Body files live outside the repository; remove only those this run created.

## Phase A: Prepare the run

1. **Validate** input, runtime delegation (including background execution) before writes. Ambiguous → ask. Choose the store per [Store](references/store.md).
2. **Resume.** Explicit resume → follow [Resume](references/resume.md) before new writes or launches.
3. **Preflight.** Request mode → check the source checkout and name the branch only. *Use `github` skill: run spec preflight for the spec using the Specs and issues tactic.* New unpinned run: *Use `git` skill: name the integration branch from the spec's intent using the Branches tactic*; check ref availability; rerun preflight pinning base and branch; match routing, spec title, checkout.
4. **Read the spec.** Spec mode only: *Use `github` skill: read the parent spec with comments using the Issues tactic; retrieve its artifacts using Issue artifacts* (**Hand to a tool**). Save the snapshot and artifacts in the store.

**Done when:** routing, pinned base, store and spec snapshot resolved.

## Phase B: Break down

Follow [Planning](references/planning.md): select scope, decompose new scope into tasks, analyze dependencies and save tasks and planner. Delegate complex planning with the [Planner prompt](agents/planner-prompt.md).

Before Phase C, print all tasks without pausing. Columns: `Task,Depends on` (titles from `blockedBy` and inferred `planner` edges; else `—`).

## Phase C: Execute the task graph

Use [Integration](references/integration.md) for workspace assignment, result integration and release.

1. **Refresh.** Recompute readiness per *Frontier* in [Planning](references/planning.md).
2. **Select from the ready frontier.** Select eligible ready tasks, confirm acceptance, producer contracts and feasible verification (also for rework). Material gaps block dependent work; routine choices go to workers. Share notes via `NOTES_DIR`. Before the first launch: *Integration setup* in [Integration](references/integration.md) (or reuse the verified resume worktree) and the *Publication checkpoint* in [Publication](references/publication.md). Follow *Assign workspaces* in Integration.
3. **Dispatch.** Each selected task or rework:
   - **Select agent.** Resolve the registered `codey` agent. Fallback to default agent only when Codey is confirmed unavailable before launch. Reconcile uncertain launches; invalid results go through rework. For either agent, *Use `subagents` skill: select `coder` profile for `codey`.*
   - **Prepare.** Verify assigned absolute worktree and recorded starting state; set worker CWD there where supported. Record integration HEAD at launch (`historyTip`). *Use `git` skill: get the WF task subject and body requirements using the Commits tactic.*
   - **Launch** with the [Coder prompt](agents/coder-prompt.md) brief, identical for both agents. Refresh the parent spec snapshot and artifacts when needed; pass file pointers via **Hand to a tool**, not inline bodies. Restore missing inputs before rework.
4. **Settle.** Settle against recorded workspace and start SHA. Serialize integration writes; reserve conflicts through settlement.
   - **Before integration.** Check actual branch, HEAD, index, diff, final-tree verification evidence. Commit mode → clean worktree, `result.commit` equals HEAD, exactly one commit above recorded base, expected subject, diff matching scope and `result.files`. A null commit requires the starting HEAD, clean worktree, *Evidence*. Edit-only → original HEAD, branch/rebase state, index intact. Record each attempt in `model-outcomes`: agent, observed model and effort, fallback/replacement reason, rework, validation outcome, `result.gotchas`.
   - **Integrate.** Refresh changed source evidence. Apply *Integrate a result* and publish, or record no-change *Evidence*. Only verified evidence releases dependants. Follow *Release workspace*.
   - **Failure.** Unexpected Git state or uncertain publication → preserve, block publication; in the integration worktree stop launches and pushes until reconciled. Invalidated planning evidence → *Replanning*. Other failure, invalid JSON, evidence gaps, out-of-scope edits → rework with the same agent up to the cap; then preserve, report blocker, stop that task.
5. **Repeat or exit.** Nothing eligible while workers run → wait for a result. Once no worker can progress:
   - **Blocked:** unresolved work, empty graph, or failed/uncertain integration or publication. Preserve work, report exact blockers; include the graph report if no task was runnable.
   - **Already satisfied:** nonempty graph, every in-scope task verified at `BASE_COMMIT`, no new changes. Skip PR operations and Phase D.
   - **Changes complete:** all in-scope work accounted for, integrated in a verified draft PR. Continue to Phase D.

## Phase D: Chore

Changes-complete path only.

1. **Read the PR.** Require a clean integration worktree and remote head equal to `HEAD`. *Use `github` skill: read the existing draft PR using the Pull requests tactic.* Verify repository, base, branch, head. Review scope = PR merge base; task evidence stays at `BASE_COMMIT`.
2. **Checkpoint.** Reconcile the chore checkpoint in [Publication](references/publication.md). Verified for the current head → skip to step 6. Else record starting head, PR identity, planned worker scopes.
3. **Launch.** Assess cumulative changes against [Chore prompt](agents/chore-prompt.md) cleanup criteria. No cleanup needed → record investigation evidence and proceed to verification. Otherwise *Use `subagents` skill: select `reasoner` profile for `chorey`.* Delegate non-trivial cleanup to one or more `chorey` agents partitioned by independent ownership. Assign disjoint write scopes; shared edits get one owner. Brief: Chore prompt, assigned workspace, pinned PR range, spec/evidence pointers, allowed paths, ordinary (never `ccode`) commit subject and body requirements. Each worker → commit mode in its own managed worktree from the pinned head (*Use `git` skill: apply the Worktrees tactic*); record ownership and starting SHA outside each.
4. **Settle.** Inspect actual edits, paths, verification evidence; require a clean worktree and exactly one commit above the starting SHA, or verified no-change. Orchestrator alone integrates, serialized, per *Integrate a result* in [Integration](references/integration.md); preserve conflicts and failed work. Never publish partial cleanup.
5. **Verify.** *Use `testing` skill: run affected cumulative builds and tests.* Revalidate affected task acceptance at the final tree. No changes still need completed investigation evidence. Failure → preserve, handoff `blocked`.
6. **Publish.** *Chore publication*, *Final description*, then *Publication verification* in [Publication](references/publication.md). Follow *Release workspace* in [Integration](references/integration.md) for chore workers. Unverified chore or publication → handoff `blocked`.

**Done when:** chore checkpoint is `published` for the final head, or handoff is `blocked`.

## Phase E: Hand off

1. **Completeness sweep.** Multi-part work only: map requirements to implementation and applicable evidence; resolve gaps or record deferrals.
2. **Clean up.** *Cleanup* in [Integration](references/integration.md).
3. On every exit with a resolved run directory, write the *Implementation handoff* (`ready`, `already-satisfied` or `blocked`) in [Publication](references/publication.md); preserve the remote integration branch, draft PR and store. Preflight failed earlier → report the failure directly.

## Output

Report spec, tasks, PR, handoff status and pointers; material decisions, verification, commits, skipped checks and blockers; per-task model outcomes; chore outcome and preserved local worktrees and branches. Distinguish incomplete or unverified results.
