---
name: implement
description: >-
  Implement a GitHub spec or plan through a dependency-aware task graph, sequential or parallel workers, verified commits, and a draft PR. Use for 'implement this spec', 'execute this plan', or 'deliver these tasks'.
---

# Implement Spec

Turn a spec's task graph into verified task commits on one integration branch, a draft PR, and an *Implementation handoff*. Post-implementation verification, review, final cleanup, and spec closure belong to the caller.

## Contents

- Run: [Inputs](#inputs) · [Workflow](#workflow) · [Output](#output) · [Completion criteria](#completion-criteria)
- Shared instructions (apply throughout; cited by the workflow and agent *Launch* sections): [Constraints](#constraints) · [Load and follow skills](#load-and-follow-skills) · [Subagent launch contract](#subagent-launch-contract) · [Effective graph](#effective-graph) · [Completion evidence](#completion-evidence) · [Targeted replanning](#targeted-replanning) · [Graph report](#graph-report) · [Gotchas](#gotchas)

## Inputs

- **Input** — GitHub spec issue URL `https://github.com/OWNER/REPO/issues/NUMBER`, plan file path, or inline plan/description. Native sub-issues are **tasks**; native blockers form the **task graph**.
- **Routing** — spec labels `repo:target:<owner/repo>` and `repo:base:<branch>`; use source-root `GLOSSARY.md` vocabulary when present.
- **Harness** — run from `HARNESS_ROOT` (a git checkout) in one layout:
  - Multi-repo: the source repository's primary checkout at `HARNESS_ROOT/workspace/<REPO>` (`origin` = source repository; `workspace/` git-ignored).
  - Single-repo: `HARNESS_ROOT` is that checkout (`SOURCE_ROOT` = `HARNESS_ROOT`); run and evidence dirs go under git-ignored `HARNESS_ROOT/workspace/`, else beside `HARNESS_ROOT`.
  - Neither → `preflight` exits `2`; report and stop.
- **`mode`** — `sequential` (default, recommended) | `parallel` (experimental; use only when asked).
- [**`max-parallel=<positive integer>`**] — parallel only; default 3. Scheduling always follows the task graph.
- [**Resume**] — absolute prior `RUN_DIR`; reuse its recorded routing, mode, and base after verification.

## Constraints

- **GitHub:** **MUST** perform every GitHub issue, PR, label, and graph operation through `GH_TOOL` per [GitHub operations](./references/github.md#github-operations), never raw `gh`. Missing or unreadable `GH_TOOL` → stop and report.
- **Repository identity:** track every issue as `OWNER/REPO#NUMBER` in its owning repository; bare references inherit the containing issue's repository; tasks may live outside the tracker. Route issue reads/comments/closures to the owning repository, and Git/implementation/PR operations only to the resolved source repository. Resolve ambiguity before writes; **MUST NOT** infer ownership from checkout, PR repository, or matching issue number.
- **HITL:** re-read labels at selection. Skip `hitl` tasks without implementation, delegation, comments, or closure. An open skipped task never satisfies dependants; only closed tasks with results verified in the integration base do. Record skipped tasks separately from implemented coverage; keep the spec open while any remain open.
- **One task = one subagent:** fresh implementer per task; sequential waits for each result, parallel caps concurrency. Ordinary rework uses that task's existing agent, at most two rounds; an explicit replacement after settled-agent capability evidence follows *Targeted replanning* within the same total cap. **MUST NOT** implement inline, batch tasks, or reuse agents across tasks. Delegation unavailable → stop and report.
- **Draft-only:** PR stays draft; **MUST NOT** merge or mark ready (`gh pr ready`). The user controls readiness.
- **Pointer handoff:** save reusable spec, task, and comment reads under `RUN_DIR` (`graph read` writes spec and task files) and refresh them before each launch that uses them. Pass paths, `OWNER/REPO#NUMBER` refs, and pinned Git ranges; workers read commit history from their worktree. **MUST NOT** inline bodies, comments, or logs into prompts. Agents return `failed` with the missing path or ref; restore the input before rework.
- **Worktree isolation:** **MUST** follow [worktrees.md](./references/worktrees.md) for every worktree create, write, and task worktree removal; never reset or discard existing work.

## Load and follow skills

For every call to the `github` or `git` skill, load and follow its skill content in full and the selected tactic or route procedure. Read required resources before acting. Reuse complete content already loaded for the same revision. Agent bodies carry their own standalone calls.

## Subagent launch contract

**Only this skill launches agents**, including background launches and rework, and keeps scheduling, integration, publication, and task closure. Agent bodies and references return control here; they never create subagents.

- **Roots:** resolve `AGENTS_ROOT=<skill base directory>/agents` and `REFERENCES_ROOT=<skill base directory>/references` as absolute paths before changing into a worktree; never from caller CWD.
- **Agent files:** each opens with its orchestrator-only *Launch* section (agent type, model, refs, rework, placeholders, validation); the agent body starts at its *Reference loading* heading. Validate that every manifest file and the selected agent file are readable; missing or unreadable → stop and report the exact path. Fill every body placeholder and send only the body, never the *Launch* section. Resolve `codey` through the runtime roster, not `AGENTS_ROOT`.
- **References:** attach `referencesRoot`, `referenceManifest`, and the launch's `refs` as absolute `requiredReferences` to every launch, including `codey` and the fallback. Pass pointers only per *Pointer handoff*.
- **Tools:** launch every `general-purpose` agent (planner, chore, implementer fallback, and their rework) with all available tools; never narrow its toolset. Supply model settings at launch, never in agent frontmatter. For `codey`, apply *Worker authority* as runtime restrictions where supported; record any control the runtime cannot scope to the worker.
- **Worker authority:** no agent gains scheduling, publishing, closure, merging, or cross-task authority. Instruct every implementer and chore launch, including rework: write only in the selected workspace, its Git metadata needed for the authorized local commit, and approved test scratch; keep handoff files read-only; stage and commit only in commit mode; amend only when explicitly authorized; no other Git mutation, GitHub access, publication, or delegation. Enforce through post-run Git-state checks.

`referenceManifest` lists every `.md` file under `REFERENCES_ROOT`, keyed by its relative path without `.md`: `breakdown` → `REFERENCES_ROOT/breakdown.md`, `github` → `REFERENCES_ROOT/github.md`.

**Agent:** line legend: `refs` = `requiredReferences` (manifest keys; pass only the listed files, never a whole folder); run style defaults to foreground, one fresh agent; `rework` names who reworks and the round cap.

## Workflow

Load each linked reference when its step reaches it, never ahead, and read it to end of file; a partial read counts as not loaded. A cited heading (*X*) resolves only within files already loaded. Every launch follows *Subagent launch contract*.

1. **Prepare input.** Load [github.md](./references/github.md). Detect input type, then prepare input. Validate `mode` and `MAX_PARALLEL` before creating any branch or worktree or writing to the tracker. Check runtime capabilities (delegation, background execution for parallel) before tracker writes; agent models are checked when their agent file loads.
   → A: Plan file or inline description → load [breakdown.md](./references/breakdown.md); run *Prepare Plan*. Continue as B with its read-back spec, retaining its pinned base and branch.
   → B: GitHub spec issue → `GH_TOOL spec preflight --spec URL --mode MODE` with any supplied worker cap.
   - New run without a base pinned by A: *invoke the `git` skill, tactic `Branches`, to name the integration branch* from the read-back spec's work intent and summary. Verify ref availability in the source repository; repeat preflight with `--pin-base --integration-branch H`; require matching routing, spec title, and checkout.
   - Explicit resume: use the recorded branch and run path; load [publication.md](./references/publication.md#resume-publication) and reconcile per *Resume publication* before any new write or launch.
   - Use the returned roots, routing, initiative, and run directory, then `GH_TOOL graph read`. Existing sub-issues → reuse that graph; launch the planner in `analyze` mode (read-only; **MUST NOT** create tasks). Zero sub-issues → load [breakdown.md](./references/breakdown.md) if not loaded; run *Breakdown Initiative* with planner `breakdown` mode.
   → Unsupported or ambiguous input: ask for valid input; stop.

   Launch planner → **MUST** load [planner.md](./agents/planner.md) and follow its *Launch planner*.

2. **Refresh the graph.** Re-run `GH_TOOL graph read --spec REF --out RUN_DIR` after the planner completes. Run *Effective graph* before validation or selection. Done when `RUN_DIR` holds the native graph, spec, tasks, comments, blockers, and parents, plus `effective-graph.json`.

3. **Validate the graph.** Reject cycles (name them) before implementation writes. Apply *Completion evidence* to closed and resumed tasks and to internal or external blockers; refresh the effective frontier. Mark unresolved tasks and their affected chains blocked or deferred with the exact scope or dependency gap; continue independent eligible work. Record every task in the run-local map. Show the *Graph report* after Breakdown Initiative and in parallel mode. Done when every task has a recorded status.

4. **Bound scope.** Explore implementation scope and test seams as needed; save shared notes under `NOTES_DIR` and pass pointers. Combine the effective graph with planner footprints, conflicts, and model recommendations; a planner conflict without `kind` is `file` only when evidence names a path, otherwise `soft`. Done when every runnable task has bounded scope and an implementer validated per *Implementer model routing*.

5. **Implement tasks.**
   - Create the integration branch and worktree per [Integration setup](./references/worktrees.md#integration-setup), or reuse the verified resume worktree.
   - Load [publication.md](./references/publication.md) if not loaded; initialize or reconcile the publication checkpoint before the first worker launch. Both modes publish through *Task publication*.
   - Load **only** the selected mode reference:
     → C: Sequential → run [Sequential Implementation](./references/sequential.md#sequential-implementation).
     → D: Parallel → run [Parallel Implementation](./references/parallel.md#parallel-implementation); isolate tasks per [Task worktrees](./references/worktrees.md#task-worktrees).

   Launch implementer → **MUST** load [implementer.md](./agents/implementer.md) if not loaded and follow its *Launch implementer* for each task the mode reference delegates.
   Integrate verified commits per the mode reference and publish them via *Task publication*.

6. **Frontier check.** Refresh `graph read` and recompute *Effective graph* after each verified publication or no-change result and before selection. Revalidate *Completion evidence* and check *Targeted replanning* triggers when source or tracker evidence changes.
   → No task eligible, workers in flight: wait for a result.
   → Unresolved tasks remain, no worker can progress: report each exact blocker and write a `blocked` handoff without chore; preserve work and any draft PR.
   → Graph nonempty, every in-scope task verified on `BASE_COMMIT`, nothing unresolved, no changes needed: write an `already-satisfied` handoff and go to step 9 without chore or PR operations. A zero-task graph is incomplete.
   → Verified draft PR with integrated changes: continue to step 7.

7. **Launch chore.** **MUST** load [chore.md](./agents/chore.md) and follow its *Launch chore*. Done when the chore result (one `chore:` commit, or none needed) is pushed to `INTEGRATION_BRANCH`, the remote head equals `HEAD`, and the worktree is clean.

8. **Hand off.** Run *Publication verification*, refresh spec/task pointers, and write [Implementation handoff](./references/publication.md#implementation-handoff). Preserve the integration worktree, branch, draft PR, and run/evidence directories; keep the spec open. Publication failure or unresolved tasks → `blocked`; never report ready from a PR URL alone. Done when the handoff matches read-back remote state.

9. **Report** per *Output*: `ready` → implementation complete, verification and review pending; `already-satisfied` → pinned SHA and evidence; `blocked` → partial implementation and blockers. Done when every *Completion criteria* item is met or reported.

## Output

- Breakdown Initiative or parallel mode → first: *Graph report*.
- Spec URL, created tasks, planner model/effort; PR URL/state.
- Per task: chosen/actual implementer model/effort, replacement reasons, attempts/rework, validation outcomes and gotchas by agent/attempt, integrated commit, evidence, closure or blocker; skipped `hitl` tasks and dependants.
- Chore commits and model/effort; skipped infrastructure checks; preserved worktree status; *Implementation handoff* path and status.
- No runnable tasks: report graph and blockers, or the verified `already-satisfied` outcome.
- Incomplete: name missing evidence, partial GitHub writes, and preserved work; distinguish unverified state from read-back success.

## Completion criteria

- `already-satisfied`: every in-scope task has evidence at the pinned base and no work is unresolved; observed tracker state and evidence pointers reported.
- Runs with changes: each integrated task has exactly one commit backed by its implementer's verified local task commit, an evidence comment, and read-back `completed` closure in its owning repository. No skipped `hitl` task was implemented, commented on, closed, or counted as implemented coverage.
- Runs with changes: source repository/base match routing; PR title prefix and first body line carry the bracketed `INITIATIVE_ID`; every implemented task is covered; PR is draft; pending/failed checks reported accurately.
- Runs with changes: chore result and actual model/effort recorded; valid chore changes committed and pushed. A failed or missing result is a handoff blocker, not “none needed.”
- Handoff pointers readable and refreshed; branch, worktree, and run/evidence directories preserved; spec open and referenced without a closing keyword. No app verifier or code review ran here.
- No reference-loading failure ignored; subagents received pointers, not inlined task data; user work intact.
- Completeness sweep, last: re-read the request; map every spec requirement/task to code, tests, docs, configuration, and relevant failure/compatibility evidence. Resolve gaps or report explicit deferrals before declaring completion.

## Completion evidence

- Tracker closure alone proves nothing; a closed issue may be cancelled or duplicate. For a task with a recorded verified implementation, match the SHA and evidence to the qualified task and confirm with `git merge-base --is-ancestor` that it is an ancestor of `BASE_COMMIT` or the validated integration tip. Reconcile any pending publication before counting a current-run commit as done. Without a reliable implementation SHA, prove the required behavior with acceptance checks on the pinned base or validated integration tip. Record the exact checked SHA and evidence pointers.
- Supply only qualified refs with this evidence as `--done`, including verified external blockers; never bypass an unresolved external blocker. Keep cancelled/duplicate issues and open HITL tasks unresolved until tracker evidence changes. Closed HITL blockers require verified evidence in the base. Track unverified closed tasks without delegating them; continue independent eligible work.
- Parallel no-change: compare the worker's starting SHA with the current validated integration tip; rerun affected acceptance checks on the current tip when intervening changes could affect them. Insufficient or stale evidence → withhold completion and report the exact gap.

## Targeted replanning

Reanalyze only evidence-invalidated dependencies, contracts, footprints, verification seams, scope boundaries, or model capability assumptions; routine commits never trigger it.

1. Pause affected launches; let in-flight agents settle, preserve work and reservations, and validate their results against updated prerequisites before integration.
2. Save evidence, affected unfinished refs, approved scope, integration tip, prior planner path, and completed/in-flight state under `NOTES_DIR`. Run *Launch planner* in read-only `analyze` mode with `{{analysisContext}}` pointing there and source/base pointers at that tip.
3. Merge affected recommendations into the full persisted planner envelope; retain unaffected entries and valid inferred edges; remove an inferred edge only with explicit invalidating evidence. Rerun *Effective graph*, conflicts, coverage, model validation, and HITL propagation before resuming.
4. Preserve task identities, native blockers, completed work, and approved scope; task rewrites, new scope, or unknown external blockers require explicit resolution. A cycle or unresolved gap blocks affected work.
5. Capability still insufficient → block the task. Launch a fresh `mai-code-2`/high replacement only with settled-agent evidence, the planner's validated reason, preserved work pointers, and the remaining original rework budget. Keep its original `@prevHead`; never replace a running agent, discard changes to obtain a clean checkout, or restart the rework count.

Done when every affected unfinished task has validated prerequisites and a feasible verification contract.

## Effective graph

Persist the completed planner envelope, then run `GH_TOOL graph frontier --graph RUN_DIR/graph.json --planner RUN_DIR/planner.json --out RUN_DIR/effective-graph.json --done REF…` (omit `--done` when none). The tool unions native and inferred blockers, validates spec identity, full task coverage, blocker identities, and acyclicity, and recomputes readiness and transitive HITL deferral. Keep `graph.json` as the native snapshot; use `effective-graph.json` for selection, validation, reports, and handoff. **MUST NOT** replace inferred edges with a later native refresh, even if simpler. Rationale: read-only analysis cannot publish those edges. Missing, stale, or invalid planner coverage → stop affected launches and reanalyze; never fall back to native-only readiness.

## Graph report

Table of task, blocked by (`none` = explicit root), paths, conflicts with kind (`file`/`soft`) and a per-task conflict count; then ready frontier, critical path, deferred tasks with reason. List every node, including deferred tasks' blocker edges. Then spec artifact count (length of `graph.spec.artifacts`) or `artifacts_note`, and design sketch coverage from the planner notes when a sketch exists.

## Gotchas

- A task commit is not complete until the cumulative integration result passes relevant checks.
