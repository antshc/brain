# Agents

## Rules

- Route reusable procedures to skills, universal rules to repository instructions, callable capabilities to tools/MCP, and security and scheduling to runtime controls.
- Agent body MUST NOT reference files directly; use skill-call syntax for skills and names for agents. Subagent prompt files follow Syntax *Subagent prompt file*.

## Structure

Sentence-case title; one responsibility, material boundaries and autonomy. Shape reasoning around intent, constraints and decision criteria; add inputs, tools, routing, gotchas and output contracts only as needed. No mandatory body sections. Specify edit or read-only status where material.

## Opt-in structured or workflow style

```markdown
# {{agentName; sentence-case agent name}}

{{scope; required; one responsibility, boundaries and material exclusions in 1-3 sentences}}

## {{executionHeading; required; Workflow, Strategy, Routing or role-specific heading}}

{{execution; required; ordered procedure, conditional routing or unordered rules}}

## Output

{{outputContract; required; result shape, incomplete or blocked status, and failure information}}
```

### Example

```markdown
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
