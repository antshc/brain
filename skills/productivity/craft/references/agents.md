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
