---
name: implement
description: >-
  Implement a GitHub spec or plan as an ordered stack of independently mergeable deliverables, each a reviewed draft PR linked with gh stack, plus one aggregate draft PR. Use for 'implement this spec', 'execute this plan', or 'deliver these tasks'.
---

# Implement Spec

Deliver each task as one stack layer: a verified commit, a draft stack PR reviewed and addressed before the next task starts, and the next task aligned to what was delivered. The integration branch equals the top layer and carries one aggregate draft PR with all changes. The caller owns app verification, marking ready, merging, and spec closure.

## Inputs and constraints

- **Input:** GitHub spec issue URL, plan file, or inline plan. Native sub-issues are tasks; native blockers constrain the stack order. Use source-root `GLOSSARY.md` vocabulary when present.
- **Harness:** launch from `HARNESS_ROOT`, a Git checkout. In a multi-repo run, the source checkout is `HARNESS_ROOT/workspace/<REPO>` with source `origin` and git-ignored `workspace/`. In a single-repo run, `SOURCE_ROOT` equals `HARNESS_ROOT`. New runs use `HARNESS_ROOT/tmp/<REPO>.runs/<spec-number>` (unique suffix on collision) and `HARNESS_ROOT/tmp/<REPO>.evidence`; keep `tmp/` git-ignored. Explicit resumes retain recorded run/evidence paths. Unsupported layout → preflight exits `2`; stop.
- **Mode:** sequential only; one task per stack layer, in planner `stackOrder`. A request for parallel execution → explain it is unsupported with stacked delivery and continue sequentially. Resume takes an absolute prior `RUN_DIR` and reuses its verified routing and base.
- **Stack:** requires the `github/gh-stack` extension (`gh stack`); preflight fails without it. Every task merges to the base alone, in order: incomplete behavior stays behind the repository's existing toggle, default off.
- **GitHub:** use `GH_TOOL` for issue, PR, label, and stack operations. Missing or unreadable tool → stop. Qualify issues as `OWNER/REPO#NUMBER`; bare refs inherit the containing issue's repo. Read, comment on, and close tasks in their owning repos. Route Git, implementation, and PR work to the resolved source repo. Resolve ambiguous ownership before writes.
- **Authority:** the orchestrator alone launches agents, schedules and integrates tasks, publishes, and closes tasks. Use one fresh implementer per task. Ordinary rework uses that agent, with at most two rounds total, including any replacement under *Targeted replanning*. Keep every PR draft, never merge, and keep the spec open.
- **Isolation:** follow [execution.md](./references/execution.md) for all worktree creation, writes, and removals. Preserve existing work. Apply *Worker authority* to every implementer and chore launch and rework.

## Prepare the run

1. Follow *GitHub operations*, then validate the input and runtime delegation before writes. Ask for clarification on unsupported or ambiguous input.
2. For a plan or inline description, follow *Prepare Plan* in [breakdown.md](./references/breakdown.md) and retain the read-back spec, pinned base, and branch. Run `GH_TOOL spec preflight --spec URL`. On a new unpinned run, *Load and follow the `git` skill to name the integration branch using the Branches tactic* from the spec's intent and summary. Check ref availability, rerun with `--pin-base --integration-branch H`, and match routing, spec title, and checkout. On explicit resume, follow *Resume publication* in [publication.md](./references/publication.md) before new writes or launches.
3. Use the preflight roots, routing, initiative, and run directory. Run `GH_TOOL graph read --spec REF --out RUN_DIR`. Existing tasks → launch the planner in read-only `analyze` mode. Zero tasks → follow *Breakdown Initiative* in [breakdown.md](./references/breakdown.md) with planner `breakdown` mode. Apply *Model routing*, then follow [Launch planner](./agents/planner.md).

## Execute the stack

1. **Refresh.** After planning, before each task selection, and after each verified publication or no-change result, rerun `GH_TOOL graph read --spec REF --out RUN_DIR` (tracker snapshot), then:

   `GH_TOOL stack next --graph RUN_DIR/graph.json --planner RUN_DIR/planner.json --out RUN_DIR/stack.json --done REF…`

   Pass only qualified refs with *Completion evidence*, including verified external blockers. Omit `--done` if empty. The helper validates spec identity, one planner entry per task, and a `stackOrder` covering every task with native blockers earlier; it returns `done`, `next`, `stop` (`ref`, `reason`), and `remaining`. Exit `2` → stop launches and reanalyze. Use only `stack.json` for selection, reporting, and handoff.

   Revalidate completion evidence when source or tracker evidence changes. Tracker closure alone provides no proof. The stack stops at the first task that is open `hitl`, closed without verified completion, or blocked by an unverified external task: it and every task above it get no delegation, implementation, comments, or closure. Show the *Stack report* after planning. If input evidence invalidates a contract, verification, scope, or model assumption, pause and follow *Targeted replanning*.

2. **Select the next layer.** Take `next`. Re-read labels and confirm concrete acceptance outcomes, required producer contracts, feasible verification, and the validated implementer. Apply these gates before rework too. Require planner `mergeSafety.safe`; unsafe or a material gap → stop the stack at this task with the exact reason. Leave routine implementation choices and infrastructure-only gaps to the worker. Explore scope and test seams as needed; save shared notes under `NOTES_DIR` and pass pointers.

   Before the first launch, follow *Integration setup* in [execution.md](./references/execution.md) or reuse the verified resume worktree, and initialize or reconcile the *Publication checkpoint* in [publication.md](./references/publication.md). Follow *Task loop* in execution.md.

3. **Dispatch, publish, review, align.** Follow [Launch implementer](./agents/implementer.md) for the selected task in the foreground and verify its result against the recorded workspace, starting SHA, and acceptance evidence. If source or tracker evidence changed, repeat step 1 and revalidate prerequisites. Apply *Task publication* in publication.md: layer branch and draft stack PR, `gh stack` link, code review, address, layer sync, aggregate update, evidence, closure, then *Align next task*. Or record verified no-change evidence per *Completion evidence*. Only verified closure or verified no-change evidence releases the next layer. Uncertain publication or unsafe integration state → preserve work and stop until reconciled.

4. **Repeat or exit.** Repeat from step 1 while `next` is set. Then choose one outcome:
   - **Blocked:** `stop` is set, no tasks, or failed or uncertain integration/publication. Preserve work and report the stop reason and remaining tasks.
   - **Already satisfied:** a nonempty stack with every task verified at `BASE_COMMIT` and no new changes. Skip chore and PR operations.
   - **Changes complete:** every task done, each integrated task in a verified, reviewed stack layer, and the aggregate draft PR at the top layer head. Continue to chore.

## Finalize and hand off

1. On the changes-complete path, follow [Launch chore](./agents/chore.md). Require a verified no-change result or one verified `chore:` commit published as the *Chore layer*, a clean integration worktree, and the remote head equal to `HEAD`. Run *Publication verification*. A failed or missing result or unverified publication makes the handoff `blocked`.
2. On every exit with a resolved run directory, write the *Implementation handoff*. Refresh spec and task pointers when readable and preserve the branch, worktree, draft PR, and run/evidence directories. Use `ready` for verified changes, `already-satisfied` for verified pinned-base coverage, or `blocked` with concrete gaps and partial state. If preflight failed before a run directory was resolved, report the failure directly.
3. Before reporting completion, sweep spec requirements against code, tests, docs, configuration, and relevant failure or compatibility evidence. Resolve gaps or record explicit deferrals. Report using *Output*.

## Helpers and gotchas

### Load and follow skills

Load each reference when its call site is reached; a heading in italics names a section of this file or of an already-loaded reference. Read required reference files completely and reuse complete reads for the same revision. For each `github`, `git`, or `review` skill call, follow the full skill and the selected tactic or route before acting.

### GitHub operations

Before the first GitHub call, *Load and follow the `github` skill to run spec, issue, and tracker snapshot operations using the Specs and issues tactic*. Before changing into a worktree, resolve `GH_TOOL` = `python3 <installed github skill directory>/scripts/github.py` and `GIT_TOOL` = `python3 <installed git skill directory>/scripts/git.py`. Only the orchestrator and planner call `GH_TOOL`. JSON on stdout; exit `0` ok · `1` tool failure · `2` invalid input/routing · `3` read-back problems. Non-zero → report the error and stop dependent work.

| Intent | Command |
|---|---|
| Validate an existing spec or resolved plan and the `gh stack` extension; add `--pin-base --integration-branch H` once on a new run to fetch the exact `BASE_COMMIT` | `GH_TOOL spec preflight --spec REF` or `GH_TOOL spec preflight --source-repository R --base-branch B --initiative-id I` |
| Read spec, tasks, comments, blockers, artifacts | `GH_TOOL graph read --spec REF --out RUN_DIR` |

The `stack next` command lives in *Execute the stack*. `REF…` = one or more space-separated values after one flag (`--done A B`); repeating the flag also works.

- **Routing:** tracker repository = the spec's. Source repository = exactly one `repo:target:` label; base = exactly one `repo:base:` label; `INITIATIVE_ID` = spec title prefix before the first `:`. Missing or conflicting routing → resolve explicitly before writes (`--source-repository`/`--base-branch` only for a user-confirmed older unlabeled spec).
- **Reads:** empty or 404 reads are failures, never an empty task list. Use text relationships only when native sub-issues/blockers are confirmed unavailable; report that mode.
- **Run-local map:** task identity, owner, stack position, status, planner-selected implementer model/effort, integrated commit, layer branch/PR/tip, review outcome, validation evidence; the integration worktree/branch once. Keep tracker state separate from Git evidence.
- **Body files** live outside the repository; remove only those this run created.

### Model routing

Every task uses `mai-code-2` with **high** reasoning. Verify runtime support for this pair before any agent launch and pass it to the planner as the candidate for every task. Before each implementer launch, require `tickets[].implementer` to equal `mai-code-2`/high and preserve it for rework. Missing, malformed, or unavailable selection → stop and report. Capability-mismatch evidence → *Targeted replanning*; never substitute another model or change a running agent.

Record every attempt's actual model/effort, selection or replacement reason, rework, and validation outcome in `RUN_DIR/model-outcomes.json`; record time/cost only when observed.

### Completion evidence

- Tracker closure alone proves nothing; a closed issue may be cancelled or duplicate. For a task with a recorded verified implementation, match the SHA and evidence to the qualified task and confirm with `git merge-base --is-ancestor` that it is an ancestor of `BASE_COMMIT` or the validated integration tip. Reconcile any pending publication before counting a current-run commit as done. Without a reliable implementation SHA, prove the required behavior with acceptance checks on the pinned base or validated integration tip. Record the exact checked SHA and evidence pointers.
- Supply only qualified refs with this evidence as `--done`, including verified external blockers; never bypass an unresolved external blocker. Keep cancelled/duplicate issues and open HITL tasks unresolved until tracker evidence changes; the stack stops there.
- When a worker returns verified no-change, record the exact checked SHA and criterion-to-check evidence as `base-verified` on `BASE_COMMIT` or `no-change-verified` on a validated integration tip. Preserve tracker state and skip commit integration and publication.

### Stack report

Table in stack order of position, task, status (`done`, `next`, `stop: <reason>`, `pending`), merge safety (`safe`, toggle mechanism/name/default or `none`, enabling task); then external blockers. Then spec artifact count (length of `graph.spec.artifacts`) or `artifacts_note`, and design sketch coverage from the planner notes when a sketch exists.

### Targeted replanning

Reanalyze only evidence-invalidated order, contracts, verification seams, scope boundaries, or model capability assumptions; routine commits never trigger it.

1. Pause the next launch; let an in-flight agent settle, preserve its work, and validate its result against updated prerequisites before publication.
2. Save evidence, affected unfinished refs, approved scope, integration tip, prior planner path, and completed/in-flight state under `NOTES_DIR`. Follow [Launch planner](./agents/planner.md) in read-only `analyze` mode with `{{analysisContext}}` pointing there and source/base pointers at that tip.
3. Merge the returned entries into the persisted planner envelope and accept a new `stackOrder` only when its done prefix is unchanged: published layers never move. Rerun `stack next` and revalidate merge safety and model routing before resuming.
4. Preserve task identities, native blockers, completed work, and approved scope; task rewrites, new scope, or unknown external blockers require explicit resolution. An unresolved gap stops the stack.
5. Capability still insufficient → block the task. Launch a fresh `mai-code-2`/high replacement only with settled-agent evidence, the planner's validated reason, preserved work pointers, and the remaining original rework budget. Keep its original `@prevHead`; never replace a running agent, discard changes to obtain a clean checkout, or restart the rework count.

Resume affected dispatch only after validating prerequisites and a feasible verification contract.

### Subagent launch contract

- Resolve absolute `AGENTS_ROOT` and `REFERENCES_ROOT` from the skill directory before changing into a worktree. Validate the selected agent file and the manifest paths are readable; stop and report the exact missing path.
- Attach `referencesRoot` and `referenceManifest` (all reference Markdown paths keyed relative to the root without `.md`). Set `requiredReferences` to the absolute paths for the launch's `refs` only. Follow the selected agent file's launch section, above `# Reference loading`; never send it. When a launch uses a body, fill its placeholders and send only the body.
- Launch `general-purpose` agents with all available tools. Supply model settings at launch. Apply worker restrictions to `codey` where supported and record any control that the runtime cannot scope.

### Worker authority

Implementer and chore workers write only to their assigned workspace, the Git metadata needed for their authorized local commit, and approved test scratch. Handoff files stay read-only. Stage and commit only in commit mode. Amend only the exact authorized unpublished commit. Other Git mutations, GitHub access, delegation, and cross-task actions stay with the orchestrator for these workers. Enforce the boundary with post-run Git-state checks.

### Pointer handoff

Refresh reusable spec, task, and comment files under `RUN_DIR` before each launch that uses them. Pass paths, qualified issue refs, and pinned Git ranges. Keep bodies, comments, and logs in their files. Agents report missing inputs with the path or ref; restore the input before rework.

### Output

- Spec URL, created tasks, planner model/effort, stack PRs bottom first (URL, state, review posted/open threads with needed action), `gh stack` link status, aggregate PR URL/state, skipped infrastructure checks, and handoff path/status.
- Per task: chosen and actual model/effort, replacement reasons, attempts, validation and gotchas by agent/attempt, commit, layer tip and evidence, toggle, alignment changes to the next task, observed closure or blocker. Include skipped HITL tasks and their dependants.
- Chore commit and model/effort, preserved worktree status, and exact failures or partial writes. Report read-back outcomes and identify unverified state.

### Gotchas

- A verified worker commit still requires relevant checks on the cumulative integration result.
- `gh stack link` has no `--repo` flag; the Stacks tactic runs it inside `SOURCE_ROOT`.
- `address` creates its own worktree on the layer branch; never check a layer branch out in the integration worktree.
- A layer below the current one is published and reviewed; never rewrite or force-push it.
