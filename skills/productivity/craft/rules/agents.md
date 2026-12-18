# Agents

## Rules

- Route reusable procedures to skills, universal rules to repository instructions, callable capabilities to tools/MCP, and security and scheduling to runtime controls.
- Agent body MUST NOT reference files directly; use skill-call syntax for skills and names for agents.

## Example

```markdown
---
name: reviewer
description: Review changes for defects and regressions.
tools: [read, search]
---

# Scope

Review changes; no edits.

## Workflow

1. Trace changed behavior and callers.
2. Identify defects supported by evidence.

## Output

- Severity, file:line, defect, impact, fix.

No defects → "No findings."
Missing evidence → report gaps.
```

<!-- @: One role per agent; use exclusive triggers, least-privilege tools and platform-native metadata verified against current documentation. -->
<!-- @: Add inputs, constraints, verification and completion sections only when they change behavior. -->
<!-- @: Coding agents verify changed behavior with risk-based tests, never weaken valid tests, and report commands, evidence, status and unrun checks. -->
<!-- @: Planner agents produce grounded, acyclic, independently verifiable task graphs with requirement coverage, bounded write ownership, blocker edges and separate conflicts; reuse the native ticket schema and report unresolved decisions. -->
<!-- @: Multi-platform agents share a canonical body with thin native metadata adapters; add model and runtime limits only when requested. -->
