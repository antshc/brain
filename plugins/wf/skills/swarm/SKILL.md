---
name: swarm
description: >-
  Break a GitHub spec or an inline request, plan or sketch into tasks and deliver them with parallel worktree workers as verified commits on one draft PR. Use for /swarm, 'swarm this', 'swarm this spec', or 'swarm these tasks'. Use codey for a single implementation request.
---

# Swarm

Deliver verified task commits on one integration branch, a draft PR, and an implementation handoff. Swarm owns planning, execution, post-task chore and worktree cleanup. Caller owns app verification, code review and address, stacking, spec closure.

Track phases as todos `phase-prepare`, `phase-breakdown`, `phase-execute`, `phase-chore`, `phase-handoff`; never tasks. Read each reference fully when its step is reached. Italic name = section of the linked file.

## Inputs and constraints

- **Input:** GitHub spec issue URL (**spec mode**), or an inline request, plan file or sketch (**request mode**).
- **Keep worktree:** only when the caller requests it; else *Cleanup* in [Integration](references/integration.md) removes the integration worktree.
- **Request mode:** the request is the spec: save it verbatim as the `spec` snapshot; run key and spec-ref fields = `request:<slug>`. Source repository = the one the request names, else the current checkout; base = its current branch; `INITIATIVE_ID` from the request; unresolvable → ask. Skip spec preflight, graph read, tracker refs and closure; task source = local tasks. Rest of the workflow unchanged.
- **Task source:** fixed at first graph read. Store holds `tasks` for this run → **local tasks** (resume). Else spec has native sub-issues → **issue tasks**: sub-issues loaded into the planner as the tasks; native blockers plus planner-inferred edges; no local decomposition. Else decompose into **local tasks**.
- **Harness:** launch from `HARNESS_ROOT`, a Git checkout. Multi-repo: source checkout `HARNESS_ROOT/workspace/<REPO>`, remote `origin`, git-ignored `workspace/`. Single-repo: `SOURCE_ROOT` = `HARNESS_ROOT`. Other layouts → preflight rejects; stop.
- **Routing (spec mode):** tracker repository = the spec's. Source repository = exactly one `repo:target:` label; base = exactly one `repo:base:` label; `INITIATIVE_ID` = spec title prefix before first `:`. Missing or conflicting → resolve before writes; only a user-confirmed older unlabeled spec may supply source repository and base explicitly.
- **GitHub:** only the orchestrator uses the `github` skill. Unusable tooling → stop; failed operation → report, stop dependent work. Qualify issues `OWNER/REPO#NUMBER`; bare refs inherit the containing issue's repo. Local tasks are IDs, never issues. Route Git, implementation, PR work to the source repository. Empty or 404 read = failure, never an empty spec or graph. Text relationships only when native sub-issues/blockers are confirmed unavailable; report that mode.
- **Authority:** orchestrator alone launches agents, schedules, integrates, publishes, closes tasks. One fresh implementer per task; rework uses that agent, at most two rounds total, including any replacement under *Replanning* in [Analysis](references/analysis.md). Keep the PR draft and the spec open.
- **Isolation:** all worktree creation, writes, removals per [Integration](references/integration.md); preserve existing work. Apply *Worker authority* in [Coder prompt](agents/coder-prompt.md) to every launch and rework.
- **Run state:** every artifact (tasks, status, attempts, evidence, worktrees, checkpoint) lives in the [Store](references/store.md). Tracker state stays separate from Git evidence. Body files live outside the repository; remove only those this run created.

## Phase A: Prepare the run

1. **Validate** input, runtime delegation (including background execution) before writes. Ambiguous → ask. Choose the store per [Store](references/store.md).
2. **Resume.** Explicit resume → follow [Resume](references/resume.md) before new writes or launches.
3. **Preflight.** Request mode → check the source checkout and name the branch only. *Use `github` skill: run spec preflight for the spec using the Specs and issues tactic.* New unpinned run: *Use `git` skill: name the integration branch from the spec's intent using the Branches tactic*; check ref availability; rerun preflight pinning base and branch; match routing, spec title, checkout.
4. **Read the graph.** *Use `github` skill: read the graph into the run store using the Specs and issues tactic* (**Hand to a tool**). Resolve the task source.

**Done when:** routing, pinned base, store and task source resolved, or exact failure reported.

## Phase B: Break down

1. **Decompose.** Local tasks (new) → follow [Decompose](references/decompose.md). Local tasks (resume) → reload the store. Issue tasks → skip; load the sub-issues as they are into the planner.
2. **Analyze.** Follow [Analysis](references/analysis.md) for every source (the `brainy` agent); save `planner`; show the *Graph report* before the first launch.

## Phase C: Execute the task graph

1. **Refresh.** After breakdown, before each task selection, and after each verified publication or no-change result, *Use `github` skill: re-read the graph into the run store using the Specs and issues tactic* and recompute the frontier per *Frontier* in [Analysis](references/analysis.md). Issue tasks: *Use `github` skill: compute the effective graph and ready frontier from `graph` and `planner` into `effective-graph` using the Specs and issues tactic*.
2. **Select from the ready frontier.** In-scope ready tasks outside the in-flight and stopped sets; issue tasks: re-read labels. Confirm concrete acceptance outcomes, producer contracts, feasible verification; same gates before rework. Material gap → block the task and its dependent chain, record the gap. Routine implementation choices and infrastructure-only gaps go to the worker. Shared notes → `NOTES_DIR`, pass pointers. Before the first launch: *Integration setup* in [Integration](references/integration.md) (or reuse the verified resume worktree) and the *Publication checkpoint* in [Publication](references/publication.md). Follow *Select tasks* in [Integration](references/integration.md): every ready task without a file conflict, with file-conflict reservations. Soft conflicts are advisory. File conflicts never become blocker edges.
3. **Dispatch.** Each selected task or rework:
   - **Select agent.** Resolve the registered `codey` agent. Only if the runtime confirms Codey is unavailable before the worker starts, use the default agent type with the same prompt. Uncertain launch → reconcile before starting another worker. A failed, incomplete or invalid Codey result goes through rework, not fallback. For either agent, *Use `subagents` skill: select `coder` profile for `codey`.*
   - **Prepare.** Verify the assigned absolute worktree (`TICKET_WORKTREE(key)`), branch or caller-managed rebase state, HEAD, index; set worker CWD there where supported. Record `@prevHead` (kept through rework), task base, starting HEAD and index, and the integration HEAD at launch (`historyTip`). *Use `git` skill: get the WF task subject and body requirements using the Commits tactic.*
   - **Launch** with the [Coder prompt](agents/coder-prompt.md) brief, identical for both agents. Refresh `spec` and `snapshots` first; pass files via **Hand to a tool**, never inline bodies, comments or logs. Worker-reported missing inputs → restore before rework.
4. **Settle.** As results arrive, verify against the recorded workspace and starting SHA. Serialize integration writes. Hold conflict reservations through settlement.
   - **Before integration.** Check actual branch, HEAD, index, diff, final-tree verification evidence. Commit mode → clean worktree, `result.commit` equals HEAD, exactly one commit above recorded base, expected subject, diff matching scope and `result.files`. A null commit requires the starting HEAD, clean worktree, *Evidence*. Edit-only → original HEAD, branch/rebase state, index intact. Record each attempt in `model-outcomes`: agent, observed model and effort, fallback/replacement reason, rework, validation outcome, `result.gotchas`.
   - **Integrate.** Source evidence changed → step 1 first. Apply *Integrate a result* in [Integration](references/integration.md), then *Task publication* in [Publication](references/publication.md); or record verified no-change *Evidence*. Only verified publication or verified no-change evidence releases dependants. Then remove the task worktree or record why preserved.
   - **Failure.** Unexpected Git state or uncertain publication → preserve, block publication; in the integration worktree stop launches and pushes until reconciled. Invalidated planning evidence → *Replanning*. Other failure, invalid JSON, evidence gaps, out-of-scope edits → rework with the same agent up to the cap; then preserve, report blocker, stop that task.
5. **Repeat or exit.** Nothing eligible while workers run → wait for a result. Once no worker can progress:
   - **Blocked:** unresolved work, empty graph, or failed/uncertain integration or publication. Preserve work, report exact blockers; include the graph report if no task was runnable.
   - **Already satisfied:** nonempty graph, every in-scope task verified at `BASE_COMMIT`, no new changes. Skip PR operations and Phase D.
   - **Changes complete:** all in-scope work accounted for, integrated in a verified draft PR. Continue to Phase D.

## Phase D: Chore

Changes-complete path only.

1. **Read the PR.** Require a clean integration worktree and remote head equal to `HEAD`. *Use `github` skill: read the existing draft PR using the Pull requests tactic.* Verify repository, base, branch, head. Review scope = PR merge base; task evidence stays at `BASE_COMMIT`.
2. **Checkpoint.** Reconcile the chore checkpoint in [Publication](references/publication.md). Verified for the current head → skip to step 6. Else record starting head, PR identity, planned worker scopes.
3. **Launch.** *Use `subagents` skill: select `reasoner` profile for `chorey`.* Small PR → one fresh `chorey` agent; large PR → multiple `chorey` agents partitioned by component, responsibility, test ownership, plus cross-component duplication when applicable. Assign disjoint write scopes; shared edits get one owner. Brief: [Chore prompt](agents/chore-prompt.md), assigned workspace, pinned PR range, spec/evidence pointers, allowed paths, ordinary (never `ccode`) commit subject and body requirements. Each worker → commit mode in its own managed worktree from the pinned head (*Use `git` skill: apply the Worktrees tactic*); record ownership and starting SHA outside each.
4. **Settle.** Inspect actual edits, paths, verification evidence; require a clean worktree and exactly one commit above the starting SHA, or verified no-change. Orchestrator alone integrates, serialized, per *Integrate a result* in [Integration](references/integration.md); preserve conflicts and failed work. Never publish partial cleanup.
5. **Verify.** *Use `testing` skill: run affected cumulative builds and tests.* Revalidate affected task acceptance at the final tree. No changes still need completed investigation evidence. Failure → preserve, handoff `blocked`.
6. **Publish.** *Chore publication*, *Final description*, then *Publication verification* in [Publication](references/publication.md). *Use `git` skill: remove only verified recoverable clean worker worktrees using the Worktrees tactic.* Unverified chore or publication → handoff `blocked`.

**Done when:** chore checkpoint is `published` for the final head, or handoff is `blocked`.

## Phase E: Hand off

1. **Completeness sweep.** Map spec requirements to code, tests, docs, configuration, failure and compatibility evidence; resolve gaps or record explicit deferrals.
2. **Clean up.** *Cleanup* in [Integration](references/integration.md).
3. On every exit with a resolved run directory, write the *Implementation handoff* (`ready`, `already-satisfied` or `blocked`) in [Publication](references/publication.md); preserve branch, draft PR, store. Preflight failed earlier → report the failure directly.

## Output

Report:

- Spec URL, tasks (store pointer or issue refs), PR URL/state, skipped infrastructure checks, handoff pointer and status.
- Per task: implementer, observed model/effort, fallback or replacement reasons, attempts, validation, gotchas, commit and evidence, observed closure (issue tasks) or blocker; skipped HITL tasks and dependants.
- Chore: worker scopes, observed models, changes, verification, cleanup commits, publication, blockers.
- Integration worktree removed or kept; preserved worktrees, exact failures or partial writes, unverified state.
