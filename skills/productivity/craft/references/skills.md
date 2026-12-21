# Skills

- One purpose; separate shared capabilities into skills. Use loops for repeat-until work, tactics for situational techniques, scripts for fragile deterministic work.
- Caller skills invoke capabilities; called skills own their internal procedures and rationale. Do not duplicate either in callers.
- Description: unique trigger phrases; redirect overlapping requests. User-only → `disable-model-invocation: true`, outcome only. Follow repository description lint constraints.
- Progressive disclosure: shared rules inline; branch-only material conditional. Link bundled resources directly from SKILL.md; read fully before use; no loading chains. Paths relative to skill root. Invoke other skills instead of reading their files. Files over 100 lines need contents; SKILL.md body under 300 lines.
- Prefer minimal examples over placeholders; delete rules evident from examples. Keep non-obvious rules visible by default; template-specific exceptions follow Syntax.
- Structured outputs use bulleted fields; distinguish incomplete and unverified results.
- Procedures: number steps only when order is deterministic and required. Use bullets or prose for unordered rules, conditional probes and independent sections.
- Completion checks: use the bold label `**Done when:**`, never a Markdown heading. Attach it to the phase, step or whole-result contract it proves; state one observable condition, or bullets when multiple result conditions are required. No test commands, test paths or test-only dependencies.
- Completeness: optional **Completeness sweep** for multi-part work with independently missable obligations. Run last, after all other checks. Reconstruct explicit and implied obligations, map each to implementation and applicable test, documentation, configuration, migration, failure, compatibility and security evidence; resolve gaps or record explicit deferrals. Omit for bounded work and never duplicate step or completion checks.
- Operational quirks: optional **Gotchas** only for undiscoverable tool, runtime or repository behavior. Keep ordinary workflow rules in their owning section.
- Subagent briefs: task, scope, inputs, constraints, output; absolute bundled paths; skill-capable worker for skill calls; no edits for read-only work. Use wf how for codebase lookup; never wrap worker-spawning skills; batch prove claims.

## Checks

Resolve links and placeholders; remove duplicated meaning and secrets; verify applicable repository checks and plugin registration.

Evaluation on request: baseline without skill, smallest fixing instruction, rerun; judge traces/artifacts. Test ~20 positive, near-miss and sibling prompts, repeated runs and held-out prompts; cover correctness, constraint compliance, recovery, efficiency and target models.

## Template

Use the smallest template that proves the contract. Replace every placeholder with output or remove it when optional.

```markdown
# {{skillName; sentence-case skill name}}

{{scope; required; purpose, scope and material boundary in 1-3 sentences}}

## {{executionHeading; required; Workflow, Routing, Probes or role-specific heading}}

## Output

{{outputContract; required; result shape, incomplete or blocked status, and failure information}}
```

### Required sections

- **Title**: sentence-case skill name; match the skill's folder name in meaning.
- **Scope**: one purpose, boundary and material exclusions in 1–3 sentences.
- **Execution shape**: one role-specific section for the procedure, routing or unordered probes; do not force the heading `Workflow`.
- **Output**: expected result shape, incomplete or blocked status, and required failure information.

### Optional sections

- **Inputs** or **Prerequisites**: required caller inputs, initial state, access or loaded dependencies; omit facts evident from the execution shape.
- **Routing** or **Conditional resources**: multiple modes, playbooks or branch-only material. Name the selector and load conditions.
- **Gotchas**: non-obvious tool, platform or repository quirks; omit obvious constraints already stated in the workflow.
- **Completeness sweep**: closing obligation-coverage pass for multi-part work with independently missable requirements; omit for bounded work.

## Examples

### Simple

```markdown
# Changelog

## Workflow

1. Read changes since the last release. **Done when:** the release range is known.
2. Group user-visible changes by type. **Done when:** every relevant change is covered.

## Output

Return grouped bullets; report missing release history.
```

#### Multi-phase variant

Use when requested or when an ordered workflow has distinct phase outcomes. Label phases `## Phase A: <verb phrase>`, restart step numbering in each phase, and end each phase with one observable `**Done when:**` check. Nest supporting actions as bullets under numbered steps. Copy the format, not Swarm's orchestration.

```markdown
## Phase A: Draft changelog

1. **Collect and group changes.**
   - Read changes since the last release.
   - Group by user-visible impact.

**Done when:** every relevant change appears once.
```

### Routed and conditional sections

- Use a compact applicability table when execution or section loading depends on a condition. Omit it for unconditional or dynamically selected probes.
- Each routed playbook defines inputs, procedure, failure behavior and output.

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
