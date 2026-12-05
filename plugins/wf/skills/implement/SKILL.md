---
name: implement
description: >-
  Implement a GitHub spec or plan through a dependency-aware task graph, sequential or parallel workers, verified commits, and a draft PR. Use for 'implement this spec', 'execute this plan', or 'deliver these tasks'.
---

# Implement Spec

Deliver verified task commits on one integration branch, a draft PR, and an implementation handoff. The caller owns app verification, code review, final cleanup, and spec closure.

## Inputs and constraints

- **Input:** GitHub spec issue URL, plan file, or inline plan. Native sub-issues are tasks; native blockers are graph edges. Use source-root `GLOSSARY.md` vocabulary when present.
- **Harness:** launch from `HARNESS_ROOT`, a Git checkout. In a multi-repo run, the source checkout is `HARNESS_ROOT/workspace/<REPO>` with source `origin` and git-ignored `workspace/`. In a single-repo run, `SOURCE_ROOT` equals `HARNESS_ROOT`; put run and evidence directories under git-ignored `workspace/` or beside the checkout. Unsupported layout → preflight exits `2`; stop.
- **Mode:** `sequential` by default; `parallel` is experimental and requires an explicit request. Parallel only: `max-parallel=<positive integer>` (default 3). Resume takes an absolute prior `RUN_DIR` and reuses its verified routing, mode, cap, and base.
- **GitHub:** use `GH_TOOL` for issue, PR, label, and graph operations. Missing or unreadable tool → stop. Qualify issues as `OWNER/REPO#NUMBER`; bare refs inherit the containing issue's repo. Read, comment on, and close tasks in their owning repos. Route Git, implementation, and PR work to the resolved source repo. Resolve ambiguous ownership before writes.
- **Authority:** the orchestrator alone launches agents, schedules and integrates tasks, publishes, and closes tasks. Use one fresh implementer per task. Ordinary rework uses that agent, with at most two rounds total, including any [replacement](./references/replanning.md). Keep the PR draft and the spec open.
- **Isolation:** follow [worktrees.md](./references/worktrees.md) for all worktree creation, writes, and removals. Preserve existing work. Apply [Worker authority](#worker-authority) to every implementer and chore launch and rework.

## Prepare the run

1. Load [GitHub operations](./references/github.md), then validate the input, mode, worker cap, and runtime delegation (including background execution in parallel) before writes. Ask for clarification on unsupported or ambiguous input.
2. For a plan or inline description, follow [Prepare Plan](./references/breakdown.md#prepare-plan) and retain the read-back spec, pinned base, and branch. Run `GH_TOOL spec preflight --spec URL --mode MODE` with any supplied cap. On a new unpinned run, *Load and follow the `git` skill to name the integration branch using the Branches tactic* from the spec's intent and summary. Check ref availability, rerun with `--pin-base --integration-branch H`, and match routing, spec title, and checkout. On explicit resume, follow [Resume publication](./references/resume.md) before new writes or launches.
3. Use the preflight roots, routing, initiative, and run directory. Run `GH_TOOL graph read --spec REF --out RUN_DIR`. Existing tasks → launch the planner in read-only `analyze` mode. Zero tasks → follow [Breakdown Initiative](./references/breakdown.md#breakdown-initiative) with planner `breakdown` mode. Follow [Launch planner](./agents/planner.md), which loads [model routing](./references/model-routing.md) before launch.

## Execute the task graph

1. **Refresh and validate.** After planning, before each task selection, and after each verified publication or no-change result, rerun `GH_TOOL graph read --spec REF --out RUN_DIR` and recompute from the persisted planner envelope:

   `GH_TOOL graph frontier --graph RUN_DIR/graph.json --planner RUN_DIR/planner.json --out RUN_DIR/effective-graph.json --done REF…`

   Pass only qualified refs with [completion evidence](./references/completion-evidence.md), including verified external blockers. Omit `--done` if empty. Validate spec identity, task coverage, blocker refs, and acyclicity. Reject cycles by naming them. Preserve inferred blockers across native refreshes. Missing, stale, or invalid planner coverage → stop affected launches and reanalyze. Use only `effective-graph.json` for readiness, selection, reporting, and handoff.

   Revalidate completion evidence when source or tracker evidence changes. Tracker closure alone provides no proof. Open `hitl` tasks receive no delegation, implementation, comments, or closure. Their unsatisfied dependants are deferred transitively. Closed HITL blockers require proof at `BASE_COMMIT`. Unverified closed tasks and unresolved external blockers stay unresolved.

   Keep each task's status and exact blocker or evidence in the run-local map. Continue independent eligible work. Show the [graph report](./references/graph-report.md) after breakdown and before the first parallel launch. If input evidence invalidates dependency, contract, footprint, verification, scope, or model assumptions, pause affected work and follow [Targeted replanning](./references/replanning.md).

2. **Select from the ready frontier.** Consider only in-scope ready tasks outside the in-flight and stopped sets. Re-read labels and confirm concrete acceptance outcomes, required producer contracts, feasible verification, and the validated implementer. Apply these gates before rework too. Material gaps block the task and its dependent chain; record the exact gap. Leave routine implementation choices and infrastructure-only gaps to the worker. Explore scope and test seams as needed; save shared notes under `NOTES_DIR` and pass pointers. A planner conflict without a kind is `file` only with path evidence; otherwise it is `soft`.

   When a task can launch, follow [Integration setup](./references/worktrees.md#integration-setup) once or reuse the verified resume worktree. Initialize or reconcile the [publication checkpoint](./references/publication.md#publication-checkpoint) before the first launch. Load only the chosen mode. [Sequential](./references/sequential.md) takes one task and waits for settlement. [Parallel](./references/parallel.md) uses up to `MAX_PARALLEL` slots and respects file-conflict reservations and priority rules. Soft conflicts are advisory. Capacity limits and file conflicts never become blocker edges.

3. **Dispatch and settle.** Follow [Launch implementer](./agents/implementer.md) for each selected task. As results arrive, verify them against the recorded workspace, starting SHA, and acceptance evidence. If source or tracker evidence changed, repeat step 1 and revalidate affected prerequisites before integration. Serialize integration writes. Apply mode-specific integration checks and [Task publication](./references/publication.md#task-publication), or record [verified no-change evidence](./references/completion-evidence.md). Only verified closure after publication or verified no-change evidence releases dependants. Hold parallel slots and conflict reservations through settlement. Finish task worktree cleanup or record why it is preserved. Uncertain publication or unsafe integration state → preserve work and stop launches and integration writes until reconciled.

4. **Repeat or exit.** Recompute the frontier after settlement before dispatching more work. If nothing is eligible and workers can still make progress, wait for a result. Once no worker can make progress, choose one outcome:
   - **Blocked:** unresolved work, an empty graph, or failed or uncertain integration/publication. Preserve work and report exact blockers. Include the graph report if no task was runnable.
   - **Already satisfied:** a nonempty graph with every in-scope task verified at `BASE_COMMIT`, no unresolved work, and no new changes. Skip chore and PR operations.
   - **Changes complete:** all in-scope work accounted for and integrated changes in a verified draft PR. Continue to chore.

## Finalize and hand off

1. On the changes-complete path, follow [Launch chore](./agents/chore.md). Require a verified no-change result or one verified `chore:` commit, a clean integration worktree, and the remote head equal to `HEAD`. Run [Publication verification](./references/publication.md#publication-verification). A failed or missing result or unverified publication makes the handoff `blocked`.
2. On every exit with a resolved run directory, write the [Implementation handoff](./references/handoff.md). Refresh spec and task pointers when readable and preserve the branch, worktree, draft PR, and run/evidence directories. Use `ready` for verified changes, `already-satisfied` for verified pinned-base coverage, or `blocked` with concrete gaps and partial state. If preflight failed before a run directory was resolved, report the failure directly.
3. Before reporting completion, sweep spec requirements against code, tests, docs, configuration, and relevant failure or compatibility evidence. Resolve gaps or record explicit deferrals. Report using [Output](#output).

## Helpers and gotchas

### Load and follow skills

Load each reference when its call site is reached. Read required reference files completely and reuse complete reads for the same revision. For each `github` or `git` skill call, follow the full skill and the selected tactic or route before acting.

### Subagent launch contract

- Resolve absolute `AGENTS_ROOT` and `REFERENCES_ROOT` from the skill directory before changing into a worktree. Validate the selected agent file and the manifest paths are readable; stop and report the exact missing path.
- Attach `referencesRoot` and `referenceManifest` (all reference Markdown paths keyed relative to the root without `.md`). Set `requiredReferences` to the absolute paths for the launch's `refs` only. Follow the selected agent file's *Launch* instructions. When a launch uses a body, fill its placeholders and send only the body.
- Launch `general-purpose` agents with all available tools. Supply model settings at launch. Apply worker restrictions to `codey` where supported and record any control that the runtime cannot scope.

### Worker authority

Implementer and chore workers write only to their assigned workspace, the Git metadata needed for their authorized local commit, and approved test scratch. Handoff files stay read-only. Stage and commit only in commit mode. Amend only the exact authorized unpublished commit. Other Git mutations, GitHub access, delegation, and cross-task actions stay with the orchestrator for these workers. Enforce the boundary with post-run Git-state checks.

### Pointer handoff

Refresh reusable spec, task, and comment files under `RUN_DIR` before each launch that uses them. Pass paths, qualified issue refs, and pinned Git ranges. Keep bodies, comments, and logs in their files. Agents report missing inputs with the path or ref; restore the input before rework.

### Output

- Spec URL, created tasks, planner model/effort, PR URL/state, skipped infrastructure checks, and handoff path/status.
- Per task: chosen and actual model/effort, replacement reasons, attempts, validation and gotchas by agent/attempt, commit and evidence, observed closure or blocker. Include skipped HITL tasks and their dependants.
- Chore commit and model/effort, preserved worktree status, and exact failures or partial writes. Report read-back outcomes and identify unverified state.

### Gotchas

A verified worker commit still requires relevant checks on the cumulative integration result.
