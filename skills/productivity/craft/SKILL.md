---
name: craft
description: >-
  Author or shrink skills, custom agents and agent-facing instructions.
  Use for 'define a skill', 'write a skill', 'create an agent',
  or 'shrink agent docs'.
  Not for human-facing prose → `polish`.
---

# Craft

Edit only requested agent-facing documents and their required integration points. Repository overrides win. Run in the caller agent; never delegate or break work into tasks.

## Routing

| Route | Select when |
|---|---|
| `author` | Create or modify skills, agents or instructions; default |
| `shrink` | Explicit compression request |

Honor explicit routes; unknown route → report available routes. Resume the active route on replies. Combined requests → Author, including Shrink. A repository stub invoking Craft is satisfied by this invocation; never recurse.

Read [Syntax](references/syntax.md) for all work; [Skills](references/skills.md) for skills; [Agents](references/agents.md) for custom agents. Read relevant rules fully before dependent work.

## Author

Ground instructions in the brief, repository conventions, existing behavior, callers and reusable capabilities. Resolve material assumptions; ask only blocking questions.

Shape the smallest instruction set that achieves the intended behavior. Use flexible structure by default. Explicit request for a built-in style (structured, simple, multi-phase, routed, probes, agent workflow) → read [Style templates and examples](references/styles.md). Other requested styles → follow directly.

Approval checkpoint only on explicit request. Rules-only or findings-only requests → return requested rules or findings without edits. Preserve unrelated behavior, update affected callers and register new plugins like siblings. Apply Shrink.

## Shrink

Rewrite freely; preserve intended behavior, non-obvious constraints, metadata, literals, paths, commands and failure policies.

Remove model-inferable knowledge, redundant meaning, filler, rules evident from examples, inferable completion checks and overprotective instructions. Replace procedural detail with outcomes, decision criteria, constraints and leading terms. Collapse unnecessary sections and abstractions; preserve resource contracts and progressive disclosure.

Retain ordered procedures only where sequence affects correctness. Rule first; rationale only when it changes behavior. Verify preservation and repository checks; report uncertain preservation.

## Output

Changed paths, material decisions, assumptions, before → after word counts, checks and blockers. Findings-only → findings or "No findings.".
