# Agents

## Rules

- Route reusable procedures to skills, universal rules to repository instructions, callable capabilities to tools/MCP, and security and scheduling to runtime controls.
- Agent body MUST NOT reference files directly; use skill-call syntax for skills and names for agents. Subagent prompt files follow Syntax *Subagent prompt file*.

## Template

Use the smallest template that proves the agent contract. Replace every placeholder with output or remove it when optional.

```markdown
# {{agentName; sentence-case agent name}}

{{scope; required; one responsibility, boundaries and material exclusions in 1-3 sentences}}

## {{executionHeading; required; Workflow, Strategy, Routing or role-specific heading}}

{{execution; required; ordered procedure, conditional routing or unordered rules}}

## Output

{{outputContract; required; result shape, incomplete or blocked status, and failure information}}
```

### Required sections

- **Title**: sentence-case agent name.
- **Scope**: one responsibility, boundary, edit or read-only status, and material exclusions.
- **Execution shape**: one role-specific section for the procedure, strategy or routing; do not force the heading `Workflow`.
- **Output**: expected result shape, evidence, incomplete or blocked status, and required failure information.

### Optional sections

- **Inputs**: required caller inputs, target, revision or initial state.
- **Rules** or **Constraints**: hard autonomy, safety, mutation, tool or delegation limits.
- **Tools**: callable capabilities unavailable through ordinary agent behavior; name the capability and the step that needs it.
- **Gotchas**: non-obvious platform, repository or runtime behavior, including ownership of confirmation, scheduling, credentials, cleanup or external side effects; omit ordinary constraints already stated in the execution shape.

## Example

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
