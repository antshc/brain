# Skills

- One purpose; shared capabilities → skills, repeat-until work → loops, situational techniques → tactics, fragile deterministic work → scripts.
- Description: unique trigger phrases; redirect overlapping requests. User-only → `disable-model-invocation: true`, outcome only. Follow repository description lint constraints.
- Progressive disclosure: shared rules inline; branch-only material conditional. Link bundled resources directly from SKILL.md; read fully before use; no loading chains. Paths relative to skill root. Invoke other skills instead of reading their files. SKILL.md body under 300 lines.
- Non-obvious rules inline when generally applicable; minimal supporting examples when they convey otherwise unclear behavior.
- Flexible structure: intent, decision criteria, constraints, independent rules and conditional guidance. Number steps only when sequence affects correctness.
- Completion checks: use the bold label `**Done when:**`, never a Markdown heading. Attach it to the phase, step or whole-result contract it proves; state one observable condition, or bullets when multiple result conditions are required. No test commands, test paths or test-only dependencies.
- **Completeness sweep** only for independently missable obligations: final obligation-to-evidence coverage, gaps or explicit deferrals. No duplicated checks.
- Subagent briefs: task, scope, inputs, constraints, output; absolute bundled paths; skill-capable worker for skill calls. Use wf how for codebase lookup; never wrap worker-spawning skills; batch prove claims.

## Checks

Resolve links and placeholders; remove duplicated meaning and secrets; verify applicable repository checks and plugin registration.

Evaluation on request: baseline without skill, smallest fixing instruction, rerun; judge traces/artifacts. Test ~20 positive, near-miss and sibling prompts, repeated runs and held-out prompts; cover correctness, constraint compliance, recovery, efficiency and target models.

## Structure

Default: sentence-case title matching the skill's purpose; shape the body around intent and material boundaries. Use prose, independent rules, conditional guidance or sections as needed. Define inputs, routes, constraints, gotchas and output contracts only where they convey non-inferable requirements. No mandatory body sections.

## Opt-in style templates and examples

Follow any other user-specified style directly.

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

1. Read changes since the last release. **Done when:** the release range is known.
2. Group user-visible changes by type. **Done when:** every relevant change is covered.

## Output

Return grouped bullets; report missing release history.
```

### Multi-phase variant

Label phases `## Phase A: <verb phrase>`, restart step numbering in each phase, and end each phase with one observable `**Done when:**` check. Nest supporting actions as bullets under numbered steps. Copy the format, not Swarm's orchestration.

```markdown
## Phase A: Draft changelog

1. **Collect and group changes.**
   - Read changes since the last release.
   - Group by user-visible impact.

**Done when:** every relevant change appears once.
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
