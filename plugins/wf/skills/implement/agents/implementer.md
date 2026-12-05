# Launch implementer

Orchestrator only. Use this contract to launch and validate.

**MUST** invoke `codey` to implement and verify code for each task in its assigned worktree; select its exact runtime identifier from the installed agent roster as the agent type. Runtime cannot resolve the named agent → load [implementer-fallback.md](./implementer-fallback.md), fill its placeholders, and launch `general-purpose` with that body. A failed or invalid result goes through rework, not fallback.

**Agent:** refs none · validated per-task preferred model/effort per [model routing](../references/model-routing.md) · dispatch and rework per [Execute the task graph](../SKILL.md#execute-the-task-graph) and [authority](../SKILL.md#inputs-and-constraints).

- **Brief.** Select and validate the workspace, branch or caller-managed rebase state, HEAD, and index. Instruct the worker to enter and verify the absolute assigned worktree before repository work; set it as the runtime working directory where supported. Ask the worker to implement the assigned task and return the workflow task JSON result. Capture the integration HEAD at launch as `historyTip`; record the worker's starting HEAD and index separately. Keep `@prevHead` as the original task start; track a rebased task base separately.

| Handoff field | Sequential | Parallel |
|---|---|---|
| `worktreePath` | `WORKTREE_PATH` | `TICKET_WORKTREE(key)` |
| `ticketRef` | `OWNER/REPO#NUMBER` | same |
| `ticketFile` | the task’s `file` from the effective graph | same |
| `baseCommit` | `BASE_COMMIT` | same |
| `historyTip` | captured integration HEAD | same |
| `specArtifactsDir` | `RUN_DIR/artifacts` | same |

- **Commit authority.** *Load and follow the `git` skill to get the WF task subject and body requirements using the Commits tactic*. Explicitly ask the worker to commit in both modes using them. Allow one new local task commit when none exists. For rework on an identified unpublished task commit, authorize amendment of that exact SHA only. During a caller-managed rebase conflict, request edit-only mode; staging and rebase continuation stay with the orchestrator.
- **Validate.** Check the actual Git state before accepting a result:
  - Commit mode: `result.commit` equals `HEAD`, the branch is as expected, the worktree is clean, and there is exactly one task commit directly above its recorded base. Check its subject; inspect its full diff against the task and `result.files`.
  - `result.commit` is null: require a verified no-change result, the starting HEAD, and a clean worktree; apply [Completion evidence](../references/completion-evidence.md).
  - Edit-only rework: original HEAD, branch or rebase state, and index intact; inspect the edits.
  - Always: evidence gate on `result.verification` — every material requirement has a passing check on the final tree or observed proof of existing behavior; a substitute check counts only if it passes and exercises the same material risk; skipped infrastructure checks carry their errors. Uncovered requirement or code-caused failure → rework; thin evidence → run cheap confirmations before accepting.
  - Always: capture `result.gotchas`, including on failures; require an array of observed reusable findings (empty is valid); attribute each to task, agent, and attempt.
  - Unexpected Git state or unrelated staged changes → preserve them, block the task, and never publish it. In the integration worktree, stop the run before another launch or push and return a blocked handoff with the preserved state.
→ Evidence invalidates planning assumptions or model capability: run [Targeted replanning](../references/replanning.md) before ordinary rework; preserve the original `@prevHead` and work pointers.
→ Other invalid JSON, `failed`, missing evidence, or out-of-scope edits: rework; recheck after each round.
→ Still invalid after the rework cap: preserve branch/worktree, report the blocker, and stop advancing that task; an unverified commit in the integration worktree stops the run the same way.
→ Verified result: return to [Execute the task graph](../SKILL.md#execute-the-task-graph) for integration/publication or recording no-change evidence.
