# Post-swarm chore

## Run chore

Run only on the changes-complete path, after task publication and before handoff. The orchestrator owns all GitHub operations.

1. Read the existing draft PR using the github skill Pull requests tactic. Verify its repository, base, branch and head against the clean integration worktree and remote. Pin the combined PR diff and task evidence; use the PR merge base for review scope and retain BASE_COMMIT for task evidence.
2. Reconcile the chore checkpoint in publication.md before launching. If verified for the current PR head, skip. Otherwise record the starting head, PR identity and planned worker scopes before edits.
3. Inspect the combined diff. Use one fresh general-purpose subagent for a small PR; for a large PR partition by component, responsibility and test ownership, using multiple subagents. Investigate cross-component duplication separately when applicable. Assign disjoint write scopes; shared edits get one owner. Select model and effort with the subagents skill, role `swarm chore`. Pass the absolute path to this reference, assigned workspace, pinned PR range, spec/evidence pointers and allowed paths.
4. For one writer use the integration worktree in edit-only mode. For concurrent writers use separate managed worktrees from the pinned head, following the git skill Worktrees tactic; record ownership and starting SHA outside each worktree. Require workers to leave HEAD and index unchanged. Inspect actual edits, paths and verification evidence after settlement. The orchestrator alone commits verified worker changes and serializes integration; use the existing execution.md integration checks and preserve conflicts or failed work. Never publish partial cleanup.
5. Run affected cumulative builds and tests through the testing skill; revalidate affected task acceptance evidence at the final tree. No changes still require completed investigation evidence. On failure preserve work and report a blocked handoff.
6. Follow *Chore publication* in publication.md. Remove only verified recoverable clean worker worktrees through the git skill; preserve and report failures. No changes → skip commit and push.

## Worker brief

Simplify the integrated implementation without changing behavior.

### Objectives

- **Reuse:** consolidate duplication and reuse existing utilities, abstractions and libraries.
- **Simplicity:** remove unnecessary abstractions, indirection and complexity.
- **Consistency:** unify implementation decisions across tasks.
- **Efficiency:** eliminate redundant computation, allocations and I/O.
- **Cleanup:** remove obsolete code, redundant comments and temporary artifacts.
- **Tests:** eliminate redundant tests and parameterize equivalent scenarios (Theory, InlineData, MemberData, or framework equivalents). Preserve behavioral coverage, readability and test independence.

### Workflow

1. Verify the assigned absolute workspace and starting HEAD; inspect the assigned PR diff and relevant surrounding code.
2. Identify and apply behavior-preserving improvements within assigned scope.
3. Run affected builds and tests.
4. Report completed or failed status, changed paths, verification evidence and unresolved opportunities.

### Constraints

- Preserve behavior, contracts, requirements and test effectiveness. Load and apply relevant testing principles from the principles skill. Before consolidation or custom cleanup, *Load and follow the `principles` skill to apply `Reuse before reinventing`*. Prefer a semantically compatible project utility, standard or framework API, or referenced dependency; record a material candidate rejection in the result.
- Repository `coding` skill present (`.github/skills/coding`) → *Load and follow the `coding` skill to load the style rules for the languages and test kinds in the assigned scope*; cleanup must conform to them. Absent → use the repository's instruction files.
- Avoid unrelated refactoring. Prefer deletion and reuse over introducing abstractions.
- Defer risky architectural changes to code review.
- No staging, commits, branch changes, GitHub operations or delegation. Write only in the assigned workspace and approved test scratch. Cross-scope opportunity → report to orchestrator.
