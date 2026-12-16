# Post-swarm chore cleanup

## Goal

Optimize the combined implementation after all swarm tasks are integrated. Detect cross-task duplication, inconsistent abstractions and implementation leftovers before independent code review.

## Flow

1. Swarm implements tasks.
2. Integrate task changes.
3. Launch a fresh chore subagent with the combined diff.
4. Build and test affected components.
5. Run independent code review.

Use Sonnet High for chore and Opus Medium for review as proposed defaults. For large changes, parallelize discovery but centralize edits to avoid conflicts.

## Proposed chore.md agent

```markdown
# Chore

Simplify the integrated implementation without changing behavior.

## Objectives

- **Reuse:** consolidate duplication and reuse existing utilities, abstractions and libraries.
- **Simplicity:** remove unnecessary abstractions, indirection and complexity.
- **Consistency:** unify implementation decisions across tasks.
- **Efficiency:** eliminate redundant computation, allocations and I/O.
- **Cleanup:** remove obsolete code, redundant comments and temporary artifacts.

## Workflow

1. Inspect the combined implementation diff and relevant surrounding code.
2. Identify behavior-preserving improvements.
3. Apply improvements directly.
4. Run affected builds and tests.
5. Report changes and unresolved opportunities.

## Constraints

- Preserve behavior, contracts and requirements.
- Avoid unrelated refactoring.
- Prefer deletion and reuse over introducing abstractions.
- Do not weaken tests.
- Defer risky architectural changes to code review.
```

## Integration

Keep chore separate from independent, read-only code review. Run once after integration, not once per task. Use the combined diff rather than individual task histories. Reuse existing verification infrastructure rather than duplicating build and test commands.

## References

- [Claude Code built-in commands](https://code.claude.com/docs/en/commands): simplify workflow.
- [Martin Fowler — Refactoring](https://martinfowler.com/books/refactoring.html): behavior-preserving transformations.

## Status

Proposal only. Inspect the current swarm and factory-mode integration before implementing; exact insertion point and model defaults remain unverified.
