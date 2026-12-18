# Routed

## Rules

- Each playbook defines inputs, procedure, failure behavior and output.
- Link conditional resources directly from SKILL.md.

## Example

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
