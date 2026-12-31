# Style templates and examples

Use only the explicitly requested style. Follow other user-specified styles directly.

## Skills

### Structured

```markdown
# {{skillName; sentence-case skill name}}

{{scope; required; purpose, scope and material boundary in 1-3 sentences}}

## {{executionHeading; required; Workflow, Routing, Probes or role-specific heading}}

{{execution; required; style-specific guidance}}

## Output

{{outputContract; required; result shape, incomplete or blocked status, and failure information}}
```

### Simple

```markdown
# Changelog

## Workflow

1. Read changes since the last release.
2. Group user-visible changes by type.

## Output

Return grouped bullets; report missing release history.
```

### Multi-phase variant

Label phases `## Phase A: <verb phrase>`, restart step numbering in each phase. Nest supporting actions as bullets under numbered steps. Copy the format, not Swarm's orchestration.

```markdown
## Phase A: Draft changelog

1. **Collect and group changes.**
   - Read changes since the last release.
   - Group by user-visible impact.
```

### Routed and conditional sections

- Use a compact applicability table when execution or section loading depends on a condition. Omit it for unconditional or dynamically selected probes.
- Each routed playbook states its non-inferable inputs, intent, constraints, failure behavior and output needs.

```markdown
# Release

| Route | Select when | Read fully |
|---|---|---|
| prepare | Draft release notes | [Prepare](playbooks/prepare.md) |
| verify | Check release readiness | [Verify](playbooks/verify.md) |

Honor explicit routes; resume pending routes on replies. Unknown or ambiguous → ask. Both requested → prepare, then verify.
```

### Probes

- Apply relevant techniques as the session evolves; no fixed sequence or selection table.

```markdown

# Domain language

## Challenge terminology

Surface conflicting meanings; ask which is canonical.

## Boundaries

Invent concrete edge cases to expose ambiguous relationships.

## Capture decisions

Update the glossary as terms become clear.
```

## Agents

### Structured or workflow style

```markdown
# {{agentName; sentence-case agent name}}

{{scope; required; one responsibility, boundaries and material exclusions in 1-3 sentences}}

## {{executionHeading; required; Workflow, Strategy, Routing or role-specific heading}}

{{execution; required; ordered procedure, conditional routing or unordered rules}}

## Output

{{outputContract; required; result shape, incomplete or blocked status, and failure information}}
```

#### Example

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
