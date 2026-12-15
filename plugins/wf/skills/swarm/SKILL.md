---
name: swarm
description: >-
  Break a GitHub spec or plan into tasks and deliver them with sequential or parallel worktree workers as verified commits on one draft PR. Use for /swarm, 'swarm this spec', 'swarm this plan', or 'swarm these tasks'. Use codey for a single implementation request.
---

# Swarm

Deliver verified task commits on one integration branch, a draft PR, and an implementation handoff. The caller owns app verification, code review and address, stacking, final cleanup, and spec closure. Swarm runs no chore, review, or address.

## Inputs and constraints

- **Input:** GitHub spec issue URL, plan file, or inline plan. Native sub-issues are tasks; native blockers are graph edges. Use source-root `GLOSSARY.md` vocabulary when present.
- **Harness:** launch from `HARNESS_ROOT`, a Git checkout. In a multi-repo run, the source checkout is `HARNESS_ROOT/workspace/<REPO>` with source `origin` and git-ignored `workspace/`. In a single-repo run, `SOURCE_ROOT` equals `HARNESS_ROOT`. New runs use `HARNESS_ROOT/tmp/<REPO>.runs/<spec-number>` (unique suffix on collision) and `HARNESS_ROOT/tmp/<REPO>.evidence`; keep `tmp/` git-ignored. Explicit resumes retain recorded run/evidence paths. Unsupported layout → preflight exits `2`; stop.
- **Mode:** `sequential` by default; `parallel` is experimental and requires an explicit request. Parallel only: `max-parallel=<positive integer>` (default 3). Resume takes an absolute prior `RUN_DIR` and reuses its verified routing, mode, cap, and base.
- **GitHub:** use `GH_TOOL` for issue, PR, label, and graph operations. Missing or unreadable tool → stop. Qualify issues as `OWNER/REPO#NUMBER`; bare refs inherit the containing issue's repo. Read, comment on, and close tasks in their owning repos. Route Git, implementation, and PR work to the resolved source repo. Resolve ambiguous ownership before writes.
- **Authority:** the orchestrator alone launches agents, schedules and integrates tasks, publishes, and closes tasks. Use one fresh implementer per task. Ordinary rework uses that agent, with at most two rounds total, including any replacement under *Targeted replanning*. Keep the PR draft and the spec open.
- **Isolation:** follow [execution.md](./references/execution.md) for all worktree creation, writes, and removals. Preserve existing work. Apply *Worker authority* to every implementer launch and rework.

## Prepare the run

1. Follow *GitHub operations*, then validate the input, mode, worker cap, and runtime delegation (including background execution in parallel) before writes. Ask for clarification on unsupported or ambiguous input.
2. For a plan or inline description, follow *Prepare Plan* in [breakdown.md](./references/breakdown.md) and retain the read-back spec, pinned base, and branch. Run `GH_TOOL spec preflight --spec URL --mode MODE` with any supplied cap. On a new unpinned run, *Load and follow the `git` skill to name the integration branch using the Branches tactic* from the spec's intent and summary. Check ref availability, rerun with `--pin-base --integration-branch H`, and match routing, spec title, and checkout. On explicit resume, follow *Resume publication* in [publication.md](./references/publication.md) before new writes or launches.
3. Use the preflight roots, routing, initiative, and run directory. Run `GH_TOOL graph read --spec REF --out RUN_DIR`. Zero tasks → follow *Breakdown Initiative* in [breakdown.md](./references/breakdown.md) (`design` `tasks` route, `caller-auto`). Then apply *Model routing* and follow [Launch planner](./agents/planner.md) in read-only `analyze` mode.

## Execute the task graph

1. **Refresh and validate.** After planning, before each task selection, and after each verified publication or no-change result, rerun `GH_TOOL graph read --spec REF --out RUN_DIR` and recompute from the persisted planner envelope:

   `GH_TOOL graph frontier --graph RUN_DIR/graph.json --planner RUN_DIR/planner.json --out RUN_DIR/effective-graph.json --done REF…`

   Pass only qualified refs with *Completion evidence*, including verified external blockers. Omit `--done` if empty. Validate spec identity, task coverage, blocker refs, and acyclicity. Reject cycles by naming them. Preserve inferred blockers across native refreshes. Missing, stale, or invalid planner coverage → stop affected launches and reanalyze. Use only `effective-graph.json` for readiness, selection, reporting, and handoff.

   Revalidate completion evidence when source or tracker evidence changes. Tracker closure alone provides no proof. Open `hitl` tasks receive no delegation, implementation, comments, or closure. Their unsatisfied dependants are deferred transitively. Closed HITL blockers require proof at `BASE_COMMIT`. Unverified closed tasks and unresolved external blockers stay unresolved.

   Keep each task's status and exact blocker or evidence in the run-local map. Continue independent eligible work. Show the *Graph report* after planning and before the first parallel launch. If input evidence invalidates dependency, contract, footprint, verification, scope, or model assumptions, pause affected work and follow *Targeted replanning*.

2. **Select from the ready frontier.** Consider only in-scope ready tasks outside the in-flight and stopped sets. Re-read labels and confirm concrete acceptance outcomes, required producer contracts, feasible verification, and the validated implementer. Apply these gates before rework too. Material gaps block the task and its dependent chain; record the exact gap. Leave routine implementation choices and infrastructure-only gaps to the worker. Explore scope and test seams as needed; save shared notes under `NOTES_DIR` and pass pointers. A planner conflict without a kind is `file` only with path evidence; otherwise it is `soft`.

   When a task can launch, follow *Integration setup* in [execution.md](./references/execution.md) once or reuse the verified resume worktree. Initialize or reconcile the *Publication checkpoint* in [publication.md](./references/publication.md) before the first launch. Follow only the chosen mode's section of execution.md: *Sequential* takes one task and waits for settlement; *Parallel* uses up to `MAX_PARALLEL` slots and respects file-conflict reservations and priority rules. Soft conflicts are advisory. Capacity limits and file conflicts never become blocker edges.

3. **Dispatch and settle.** Follow [Launch implementer](./agents/implementer.md) for each selected task. As results arrive, verify them against the recorded workspace, starting SHA, and acceptance evidence. If source or tracker evidence changed, repeat step 1 and revalidate affected prerequisites before integration. Serialize integration writes. Apply mode-specific integration checks and *Task publication*, or record verified no-change evidence per *Completion evidence*. Only verified closure after publication or verified no-change evidence releases dependants. Hold parallel slots and conflict reservations through settlement. Finish task worktree cleanup or record why it is preserved. Uncertain publication or unsafe integration state → preserve work and stop launches and integration writes until reconciled.

4. **Repeat or exit.** Recompute the frontier after settlement before dispatching more work. If nothing is eligible and workers can still make progress, wait for a result. Once no worker can make progress, choose one outcome:
   - **Blocked:** unresolved work, an empty graph, or failed or uncertain integration/publication. Preserve work and report exact blockers. Include the graph report if no task was runnable.
   - **Already satisfied:** a nonempty graph with every in-scope task verified at `BASE_COMMIT`, no unresolved work, and no new changes. Skip PR operations.
   - **Changes complete:** all in-scope work accounted for and integrated changes in a verified draft PR. Continue to *Finalize and hand off*.

## Finalize and hand off

1. On the changes-complete path, require a clean integration worktree and the remote head equal to `HEAD`, then run *Publication verification*. Unverified publication makes the handoff `blocked`.
2. On every exit with a resolved run directory, write the *Implementation handoff*. Refresh spec and task pointers when readable and preserve the branch, worktree, draft PR, and run/evidence directories. Use `ready` for verified changes, `already-satisfied` for verified pinned-base coverage, or `blocked` with concrete gaps and partial state. If preflight failed before a run directory was resolved, report the failure directly.
3. Before reporting completion, sweep spec requirements against code, tests, docs, configuration, and relevant failure or compatibility evidence. Resolve gaps or record explicit deferrals. Report using *Output*.

## Helpers and gotchas

### Load and follow skills

Load each reference when its call site is reached; a heading in italics names a section of this file or of an already-loaded reference. Read required reference files completely and reuse complete reads for the same revision. For each `github` or `git` skill call, follow the full skill and the selected tactic or route before acting.

### GitHub operations

Before the first GitHub call, *Load and follow the `github` skill to run spec, issue, and graph operations using the Specs and issues tactic*. Before changing into a worktree, resolve `GH_TOOL` = `python3 <installed github skill directory>/scripts/github.py` and `GIT_TOOL` = `python3 <installed git skill directory>/scripts/git.py`. Only the orchestrator and planner call `GH_TOOL`. JSON on stdout; exit `0` ok · `1` tool failure · `2` invalid input/routing · `3` read-back problems. Non-zero → report the error and stop dependent work.

| Intent | Command |
|---|---|
| Validate an existing spec or resolved plan; add `--pin-base --integration-branch H` once on a new run to fetch the exact `BASE_COMMIT` | `GH_TOOL spec preflight --spec REF --mode MODE` or `GH_TOOL spec preflight --source-repository R --base-branch B --initiative-id I --mode MODE` |
| Read spec, tasks, comments, blockers, artifacts | `GH_TOOL graph read --spec REF --out RUN_DIR` |

The frontier command lives in *Execute the task graph*. `REF…` = one or more space-separated values after one flag (`--done A B`); repeating the flag also works.

- **Routing:** tracker repository = the spec's. Source repository = exactly one `repo:target:` label; base = exactly one `repo:base:` label; `INITIATIVE_ID` = spec title prefix before the first `:`. Missing or conflicting routing → resolve explicitly before writes (`--source-repository`/`--base-branch` only for a user-confirmed older unlabeled spec).
- **Reads:** empty or 404 reads are failures, never an empty graph. Use text relationships only when native sub-issues/blockers are confirmed unavailable; report that mode.
- **Run-local map:** task identity, owner, blockers, status, planner-selected implementer model/effort, integrated commit, validation evidence; the integration worktree/branch once and, in parallel mode, each task's. Keep tracker state separate from Git evidence.
- **Body files** live outside the repository; remove only those this run created.

### Model routing

Every task uses `mai-code-2` with **high** reasoning. Verify runtime support for this pair before any agent launch and pass it to the planner as the candidate for every task. Before each implementer launch, require `tickets[].implementer` to equal `mai-code-2`/high and preserve it for rework. Missing, malformed, or unavailable selection → stop and report. Capability-mismatch evidence → *Targeted replanning*; never substitute another model or change a running agent.

Record every attempt's actual model/effort, selection or replacement reason, rework, and validation outcome in `RUN_DIR/model-outcomes.json`; record time/cost only when observed.

### Completion evidence

- Tracker closure alone proves nothing; a closed issue may be cancelled or duplicate. For a task with a recorded verified implementation, match the SHA and evidence to the qualified task and confirm with `git merge-base --is-ancestor` that it is an ancestor of `BASE_COMMIT` or the validated integration tip. Reconcile any pending publication before counting a current-run commit as done. Without a reliable implementation SHA, prove the required behavior with acceptance checks on the pinned base or validated integration tip. Record the exact checked SHA and evidence pointers.
- Supply only qualified refs with this evidence as `--done`, including verified external blockers; never bypass an unresolved external blocker. Keep cancelled/duplicate issues and open HITL tasks unresolved until tracker evidence changes. Closed HITL blockers require verified evidence in the base. Track unverified closed tasks without delegating them; continue independent eligible work.
- Parallel no-change: compare the worker's starting SHA with the current validated integration tip; rerun affected acceptance checks on the current tip when intervening changes could affect them. Insufficient or stale evidence → withhold completion and report the exact gap.
- When a worker returns verified no-change, record the exact checked SHA and criterion-to-check evidence as `base-verified` on `BASE_COMMIT` or `no-change-verified` on a validated integration tip. Preserve tracker state and skip commit integration and publication.

### Graph report

Table of task, blocked by (`none` = explicit root), paths, conflicts with kind (`file`/`soft`) and a per-task conflict count; then ready frontier, critical path, deferred tasks with reason. List every node, including deferred tasks' blocker edges. Then spec artifact count (length of `graph.spec.artifacts`) or `artifacts_note`, and design sketch coverage from the planner notes when a sketch exists.

### Targeted replanning

Reanalyze only evidence-invalidated dependencies, contracts, footprints, verification seams, scope boundaries, or model capability assumptions; routine commits never trigger it.

1. Pause affected launches; let in-flight agents settle, preserve work and reservations, and validate their results against updated prerequisites before integration.
2. Save evidence, affected unfinished refs, approved scope, integration tip, prior planner path, and completed/in-flight state under `NOTES_DIR`. Follow [Launch planner](./agents/planner.md) in read-only `analyze` mode with `{{analysisContext}}` pointing there and source/base pointers at that tip.
3. Merge affected recommendations into the full persisted planner envelope; retain unaffected entries and valid inferred edges; remove an inferred edge only with explicit invalidating evidence. Recompute per *Execute the task graph* and revalidate conflicts, coverage, model routing, and HITL propagation before resuming.
4. Preserve task identities, native blockers, completed work, and approved scope; task rewrites, new scope, or unknown external blockers require explicit resolution. A cycle or unresolved gap blocks affected work.
5. Capability still insufficient → block the task. Launch a fresh `mai-code-2`/high replacement only with settled-agent evidence, the planner's validated reason, preserved work pointers, and the remaining original rework budget. Keep its original `@prevHead`; never replace a running agent, discard changes to obtain a clean checkout, or restart the rework count.

Resume affected dispatch only after validating prerequisites and a feasible verification contract.

### Subagent launch contract

- Resolve absolute `AGENTS_ROOT` and `REFERENCES_ROOT` from the skill directory before changing into a worktree. Validate the selected agent file and the manifest paths are readable; stop and report the exact missing path.
- Attach `referencesRoot` and `referenceManifest` (all reference Markdown paths keyed relative to the root without `.md`). Set `requiredReferences` to the absolute paths for the launch's `refs` only. Follow the selected agent file's launch section, above `# Reference loading`; never send it. When a launch uses a body, fill its placeholders and send only the body.
- Launch `general-purpose` agents with all available tools. Supply model settings at launch. Apply worker restrictions to `codey` where supported and record any control that the runtime cannot scope.

### Worker authority

Implementer workers write only to their assigned workspace, the Git metadata needed for their authorized local commit, and approved test scratch. Handoff files stay read-only. Stage and commit only in commit mode. Amend only the exact authorized unpublished commit. Other Git mutations, GitHub access, delegation, and cross-task actions stay with the orchestrator for these workers. Enforce the boundary with post-run Git-state checks.

### Pointer handoff

Refresh reusable spec, task, and comment files under `RUN_DIR` before each launch that uses them. Pass paths, qualified issue refs, and pinned Git ranges. Keep bodies, comments, and logs in their files. Agents report missing inputs with the path or ref; restore the input before rework.

### Output

- Spec URL, created tasks, planner model/effort, PR URL/state, skipped infrastructure checks, and handoff path/status.
- Per task: chosen and actual model/effort, replacement reasons, attempts, validation and gotchas by agent/attempt, commit and evidence, observed closure or blocker. Include skipped HITL tasks and their dependants.
- Preserved worktree status and exact failures or partial writes. Report read-back outcomes and identify unverified state.

### Gotchas

A verified worker commit still requires relevant checks on the cumulative integration result.

## Flow

```text
Flow: Swarm

1. Preflight spec or plan → pin base, integration branch, run dir
2. graph read
   → no tasks: /design tasks caller-auto
3. Planner analyze → graph, footprints, conflicts, model
4. Choose mode
   → A: sequential → Run Sequential
   → B: parallel → Run Parallel
5. Open/update one draft PR → handoff
6. End


Subflow A: Sequential

1. For each ready task:
   → codey in integration worktree → verify → commit
   → evidence comment → close task
2. Return


Subflow B: Parallel

1. For each ready frontier slot (max-parallel, no file conflicts):
   → In parallel: codey in task worktree → verify → commit
2. Join → integrate serially into integration branch → close task
3. Repeat until frontier empty
4. Return
```
