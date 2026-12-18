# Skills

- One purpose; separate shared capabilities into skills. Use loops for repeat-until work, tactics for situational techniques, scripts for fragile deterministic work.
- Description: unique trigger phrases; redirect overlapping requests. User-only → `disable-model-invocation: true`, outcome only. Follow repository description lint constraints.
- Progressive disclosure: shared rules inline; branch-only material conditional. Link bundled resources directly from SKILL.md; read fully before use; no loading chains. Paths relative to skill root. Invoke other skills instead of reading their files. Files over 100 lines need contents; SKILL.md body under 300 lines.
- Prefer minimal examples over placeholders; delete rules evident from examples. Keep non-obvious rules visible by default; template-specific exceptions follow Syntax.
- Structured outputs use bulleted fields; distinguish incomplete and unverified results. Add completion criteria only when steps do not prove completion. No test commands, test paths or test-only dependencies.
- Multi-part work: map requirements to implementation, tests and documentation; resolve or defer gaps.
- Subagent briefs: task, scope, inputs, constraints, output; absolute bundled paths; skill-capable worker for skill calls; no edits for read-only work. Use wf how for codebase lookup; never wrap worker-spawning skills; batch prove claims.

## Checks

Resolve links and placeholders; remove duplicated meaning and secrets; verify applicable repository checks and plugin registration.

Evaluation on request: baseline without skill, smallest fixing instruction, rerun; judge traces/artifacts. Test ~20 positive, near-miss and sibling prompts, repeated runs and held-out prompts; cover correctness, constraint compliance, recovery, efficiency and target models.

## Examples

### Simple

```markdown
---
name: changelog
description: >-
  Summarize released changes. Use for 'write a changelog'.
---

# Changelog

## Workflow

1. Read changes since the last release. *Done when* the release range is known.
2. Group user-visible changes by type. *Done when* every relevant change is covered.

## Output

Return grouped bullets; report missing release history.
```

### Routed

- Each playbook defines inputs, procedure, failure behavior and output.

```markdown
---
name: release
description: >-
  Prepare or verify releases. Use for 'prepare release' or 'verify release'.
---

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
---
name: domain-language
description: >-
  Sharpen domain terminology. Use for 'refine domain terms'.
---

# Domain language

## Challenge terminology

Surface conflicting meanings; ask which is canonical.

## Probe boundaries

Invent concrete edge cases to expose ambiguous relationships.

## Capture decisions

Update the glossary as terms become clear.
```
