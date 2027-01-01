---
name: prototype
description: >-
  Build throwaway runnable prototypes for logic, data models, interface options, UI variants or cloud experiments. Use for 'prototype this', 'compare interface options', 'show me UI variants' or runnable feasibility questions. Source analysis → `research`.
---

# Prototype

Answer one question with runnable throwaway code. No production implementation.

## Routing

Honor explicit routes. Otherwise choose by question; ask if ambiguous, or infer from context and state assumption if user unavailable. Resume pending route on replies. Read selected playbook fully before use.

| Route | Question | Read |
|---|---|---|
| `logic` | Behavior, state transitions or data shape | [Logic](playbooks/logic.md) |
| `deep-module` | Interface, module depth or seam | [Deep module](playbooks/deep-module.md), [Deep modules](references/deep-modules.md) |
| `ui` | Visual layout or interaction | [UI](playbooks/ui.md) |
| `cloud` | AWS/Azure API behavior or integration | [Cloud](playbooks/cloud.md) |

Unknown route → list available routes. No suitable runnable experiment → report blocker. See [Examples](README.md).

## Shared workflow

*Use `principles` skill: apply `Behavioral verification` and, for Deep module/UI, `Design it twice`.*

- Use caller-owned worktree; otherwise *Use `git` skill: create owned worktree from current revision.* Mark prototype code; keep it near the relevant module/page unless caller assigns an output location.
- Keep scope minimal. Use in-memory state by default; persistence/cloud questions use isolated test resources. Skip production hardening, generalized abstractions and new test suites.
- Make the question and one run command visible. Surface relevant state changes; execute and capture output/screenshots before handoff. Blocked run → exact command and blocker.
- Present result, limits and recommendation where applicable; record actual user verdict if supplied. For caller-requested AFK execution, return the recommendation and evidence without waiting for a verdict. Caller owns commits, integration and cleanup when supplying worktree. Otherwise commit prototype on throwaway branch and link it on the implementation issue when available.

**Done when:** runnable evidence or precise blocker returned, verdict recorded or pending, and owned resources retained/cleaned. Production implementation requires separate request.
