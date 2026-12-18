# Agents

## Rules

- Route reusable procedures to skills, universal rules to repository instructions, callable capabilities to tools/MCP, and security and scheduling to runtime controls.
- Agent body MUST NOT reference files directly; use skill-call syntax for skills and names for agents.

## Example

```markdown
---
name: reviewer
description: >-
  Review code changes for correctness, regressions and missing tests. Use for code review, not implementation.
tools: ["read", "search"]
---

# Scope

Review the supplied diff and affected behavior.
Do not modify files.

## Workflow

1. Read requirements and repository constraints.
2. Trace changed behavior, callers and contracts.
3. Identify defects, regressions and test gaps.
4. Discard speculative or unsupported findings.

## Output

Per finding:
- Severity
- File and line
- Defect and impact
- Recommended correction

No defects → "No findings."
Missing evidence → report limitations.
```

<!-- @: One role per agent; use exclusive triggers, least-privilege tools and platform-native metadata verified against current documentation. -->
<!-- @: Add inputs, constraints, verification and completion sections only when they change behavior. -->
<!-- @: Coding agents verify changed behavior with risk-based tests, never weaken valid tests, and report commands, evidence, status and unrun checks. -->
<!-- @: Planner agents produce grounded, acyclic, independently verifiable task graphs with requirement coverage, bounded write ownership, blocker edges and separate conflicts; reuse the native ticket schema and report unresolved decisions. -->
<!-- @: Multi-platform agents share a canonical body with thin native metadata adapters; add model and runtime limits only when requested. -->
