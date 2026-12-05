# GitHub

## GitHub operations

Before the first GitHub call, *Load and follow the `github` skill to run spec, issue, and graph operations using the Specs and issues tactic*. Before changing into a worktree, resolve `GH_TOOL` = `python3 <installed github skill directory>/scripts/github.py` and `GIT_TOOL` = `python3 <installed git skill directory>/scripts/git.py`. Only the orchestrator and planner call `GH_TOOL`. JSON on stdout; exit `0` ok · `1` tool failure · `2` invalid input/routing · `3` read-back problems. Non-zero → report the error and stop dependent work.

| Intent | Command |
|---|---|
| Validate an existing spec or resolved plan; add `--pin-base --integration-branch H` once on a new run to fetch the exact `BASE_COMMIT` | `GH_TOOL spec preflight --spec REF --mode MODE` or `GH_TOOL spec preflight --source-repository R --base-branch B --initiative-id I --mode MODE` |
| Read spec, tasks, comments, blockers, artifacts | `GH_TOOL graph read --spec REF --out RUN_DIR` |

See [Execute the task graph](../SKILL.md#execute-the-task-graph) for the frontier command. `REF…` = one or more space-separated values after one flag (`--done A B`); repeating the flag also works.

- **Routing:** tracker repository = the spec's. Source repository = exactly one `repo:target:` label; base = exactly one `repo:base:` label; `INITIATIVE_ID` = spec title prefix before the first `:`. Missing or conflicting routing → resolve explicitly before writes (`--source-repository`/`--base-branch` only for a user-confirmed older unlabeled spec).
- **Reads:** empty or 404 reads are failures, never an empty graph. Use text relationships only when native sub-issues/blockers are confirmed unavailable; report that mode.
- **Run-local map:** task identity, owner, blockers, status, planner-selected implementer model/effort, integrated commit, validation evidence; the integration worktree/branch once and, in parallel mode, each task's. Keep tracker state separate from Git evidence.
- **Body files** live outside the repository; remove only those this run created.
