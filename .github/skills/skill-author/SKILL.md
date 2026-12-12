---
name: skill-author
description: >-
  Author agent-facing documents and custom coding agents. Use for 'define a skill', 'write a skill', 'review agent instructions', or 'shrink agent docs'.
---

# Skill Author

Write, review, or shrink agent-facing documents (`SKILL.md` and bundled files, `*.agent.md`, instructions, conventions). Writable surface: the requested documents, target skill folder, or target agent file.

## Routing

Honor an explicit mode; else pick the first matching row. Replies to an active mode's prompt resume it. Unknown mode → report it and the modes. Resolve paths from this skill's base directory.

| Mode | Route when | Read in full first | Runs in |
|---|---|---|---|
| Grill | Skill idea to define or design; skill request too vague to write | [grill.md](playbooks/grill.md), [rules.md](references/rules.md) | this session, then Write |
| Agent | Write or rewrite a custom agent (`*.agent.md`, `agents/` file, planner) | [rules.md](references/rules.md), [agents.md](references/agents.md) | this session |
| Shrink | Explicit request to shrink, tighten, compress, or condense | [shrink.md](playbooks/shrink.md) | fresh subagent |
| Write | Everything else: new skill, change to a skill or agent-facing doc, review, authoring rules for an ongoing task | [rules.md](references/rules.md) | this session |

Combined request → run modes in dependency order, each complete before the next. A repository stub invoking this skill is satisfied by this invocation; never invoke it recursively. Independent repository overrides win.

## Write

1. **Scope.** **Review?** → findings only, no edits. **Ongoing task needs rules?** → apply rules.md within the caller's scope and return. **Existing skill?** → inventory every rule, step, route, pointer, and output; change only sections the request touches. **New skill?** → derive target folder from the brief or layout (`plugins/<plugin>/skills/<name>/`, `skills/<area>/<name>/`, `.github/skills/<name>/`); check name collisions and neighbouring skills to invoke instead. *Done when* case, target, and name are set.
2. **Compose.** Pick blocks, routes, and files per Composition in rules.md; fill sections per Skeletons. Ground every fact in input or environment; record gaps as assumptions. *Done when* every block and file has a reason.
3. **Write.** Apply rules.md. New plugin → register it like its siblings. *Done when* Before finishing in rules.md passes and, for existing skills, every inventory item is preserved or deliberately changed.
4. **Shrink (new skill only).** Run Shrink on the produced files. *Done when* Shrink returns.

## Agent

Apply agents.md: Layer test first (other layer → stop, recommend it); for rewrites inventory first; then write per Skeleton and walk Checklist. One responsibility; multiple → stop and propose a split.

## Shrink

**MUST** delegate shrink.md to a fresh subagent with its absolute path, the target paths, and the user input verbatim. No subagents → report the blocker.

## Report

Mode, paths, then: Write → blocks and reasons, assumptions, inventory changes, shrink deltas, flagged items; Review → findings or "No findings."; Agent → name, platform, tools with the step needing each, runtime controls, assumptions; Shrink → deltas, flagged items; Grill ended early → the brief.
