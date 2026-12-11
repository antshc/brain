---
name: factory-mode
description: >-
  Run engineering tasks through a selected playbook with explicit scope and verification.
disable-model-invocation: true
---

# Factory mode

Installed by the [WF installer](https://github.com/antshc/brain/blob/main/plugins/wf/install/install.md). For updates, *Invoke the `sync-skill` skill to merge upstream changes while preserving repo-local edits.*

## Select a route

1. Honor explicit `help` before loading execution dependencies.
2. Resume an active route at its checkpoint or human-review prompt until the user responds or redirects.
3. Honor an explicit route, otherwise infer a clear match. An existing PR review uses `review`. Feature or Bug fix with requested human review keeps its primary route and uses the Human review handoff at its review phase.
4. No clear match → pass the original request as `help <request>` and wait.

## Routes

| Route | Task | Playbook |
|---|---|---|
| `help` | Explain usage or choose a route | [Help](help.md) |
| `bug-fix` | Reproduce, diagnose, and fix a defect | [Bug fix](playbooks/bug-fix.md) |
| `design` | Resolve design decisions before building | [Design](playbooks/design.md) |
| `stories` | Produce an approved, ordered story list | [Stories](playbooks/stories.md) |
| `feature` | Design, implement, and verify a feature | [Feature](playbooks/feature.md) |
| `review` | Triage an existing PR, review and prove claims, then hand off to the user | [Review](playbooks/review.md) |

## Load shared instructions

Read [Execution](references/execution.md) with the selected executable playbook. Apply scope, authority, and Principles. Copy workflow steps into the todo list before adding task-specific steps. Keep skipped steps and reasons.

Read bundled files in full relative to the installed skill before their step. Missing file → report path and block dependent work.

- **Evidence** → load [Evidence](references/evidence.md) for investigation or runnable uncertainty before treating a technical gap as a user decision.
- **Delegation** → load [Delegation](references/delegation.md) before nontrivial work or worker launches.
- **Shipping** → load [Shipping](references/shipping.md) before branch prep, commits, PR opening, or pre-review checks on run-owned code.
- **Post-implementation** → load [Post-implementation](references/post-implementation.md) after a complete Feature handoff.

## Load and follow skills

At each applicable call, resolve the installed skill by name and read and follow its full body, selected procedure, and required resources. Reuse complete content for the same revision. This applies to `sync-skill`, `sharpen`, `principles`, `design`, `prototype`, `research`, `challenge-this`, `testing`, `prototype-cloud-scenario`, `implement`, `git`, `github`, `review`, `write`, and `show-me-your-work`.
