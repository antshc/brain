# Delegation

## Throughput checkpoint

Before nontrivial work, record four todos and update at phase changes. Use `n/a: {{reason}}` where inapplicable.

- **Blockers** → list gates before dispatch.
- **Parallel work** → dispatch disjoint artifacts at parent level.
- **Shared state** → split first (**Separate before serializing shared state**). Serialize where invariants require it.
- **Decomposition** → give tightly coupled work to one owner after gates clear. If one worker suffices, say why.

## Dispatch workers

Factory mode owns orchestration. This chat owns calls to `research`, `challenge`, `design`, `swarm`, and `review` (`code`, `blast-radius`, `tests-gap`, `hitl`). Pass constraints and let those skills dispatch their own workers. Combine claims from multiple steps into one Challenge batch.

For independent execution calling none of those skills, *Use `subagents` skill: spawn `worker` agent to execute each independent task* with separate output paths.

Before a direct launch, read the [Worker contract](../worker.md) and resolve its absolute path before changing directories. Start with `Read <absolute worker contract path> in full before task actions.` Pass `workerContractPath`, goal, scope, paths, data shape, limits, and success criteria. Missing contract → report path and error and block launch. Review returned diffs and evidence.
