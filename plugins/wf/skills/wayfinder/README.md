# Wayfinder skill

| Request | Outcome |
|---|---|
| `/wayfinder hld <idea>` | Living HLD; Deep module design available |
| `/wayfinder research <question>` | Living research report |
| `/wayfinder <map URL>` | Resume GitHub map |

## Discovery

1. Grill destination and frontier; offer standalone continuation for a small effort.
2. Create Wayfinder branch/worktree and generate the Markdown review map.
3. Obtain map and topic approval; publish the GitHub map and native child issues.
4. Create and push the living document on the Wayfinder branch.
5. Dispatch ready evidence topics in parallel; Grill human decisions.
6. Reconcile manually merged evidence PRs with the document and tracker.

## Evidence

Research, Prototype and Deep module design are AFK. Each worker uses a separate branch/worktree, commits and pushes evidence, creates a PR targeting the Wayfinder branch and verifies checks. All module alternatives share one PR. Only the user merges PRs; independent topics continue while PRs await merge.

## State

| Location | Responsibility |
|---|---|
| GitHub map | Canonical destination, fog, decision index and pending state |
| GitHub topics | Questions, criteria, claims, blockers, evidence PRs, resolution |
| Wayfinder worktree | Temporary review map and living document |
| Result worktrees | Reports, runnable prototypes and retained probe patches |
| Ownership record | Worktree identities, approvals and recovery steps |

Example:

```text
docs/ongoing/142-journal-cache/
├── hld-142-journal-cache.md
├── map.md (review only, until publication)
├── research-143-cache-behavior.md
└── prototype-144-eviction/
```

Explicit `/design publish-hld` publishes the HLD page separately. Wayfinder does not implement the destination.

See [Skill](SKILL.md).
