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

1. **Ground.** Read the brief, repository instructions, target and neighbouring files. Inventory existing behavior, callers, reusable capabilities and constraints. Resolve name, platform and placement. Ask only blocking questions; record remaining assumptions. When invoked only for authoring rules, return applicable rules to the caller without independent edits. Findings-only requests return findings without edits. **Done when:** scope and constraints are known.
2. **Sketch.** Draft the smallest structure, metadata, triggers, workflow, constraints, outputs and file map. For skills choose Simple, Routed or Probes from Skills (Examples). For agents apply Agents. **Checkpoint:** only on explicit request, present sketch and wait for approval; corrections revise the sketch. Otherwise continue. **Done when:** sketch covers requirements and material assumptions.
3. **Craft.** Render the sketch directly in the caller; preserve untouched behavior, update affected callers and register new plugins like siblings. **Done when:** sketch and files agree.
4. **Shrink.** Run the procedure below on changed documents. **Done when:** checks pass or blockers are reported.

## Shrink

Inventory behavior; consolidate equivalent instructions. Remove filler, rules evident from minimal examples, engineering practices models reliably follow by default, and overly defensive rules; retain constraints justified by risk or explicit requirements. Replace prescriptive steps with outcome-oriented guidance unless the procedure is essential. Preserve essential meaning, literals, paths, commands, metadata and failure policies. Prefer the actual rule first; add rationale only when it changes behavior. Run applicable checks; flag uncertain preservation rather than silently deleting it.

## Output

Changed paths, material decisions, assumptions, before → after word counts, checks and blockers. Findings-only → findings or "No findings.".
