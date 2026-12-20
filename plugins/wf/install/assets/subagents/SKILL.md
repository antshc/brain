---
name: subagents
description: >-
  Spawn named subagents and panels; resolve agent type, model, reasoning effort and context tier. Use when asked to run subagents, delegate tasks, or choose model settings.
---

# Subagents

## Spawn

Invoke in the caller's session: resolve each named role and launch its brief with the caller's scope, permissions, count and sequencing. Explicit caller values take precedence.

Agent type `default` means skill-capable `general-purpose` (harness default when agent types are unsupported). Unknown roles use the default agent type and harness model settings.

For `codey`, use the default agent type with the same brief and settings only if the runtime confirms Codey is unavailable before the worker starts. Uncertain launch → reconcile before retrying. Failed, incomplete or invalid results → caller rework, not agent-type fallback.

Supply a concise, task-specific title for every subagent spawn in the harness title or description field. Pass the role as the display name unless the caller specifies an instance name; never use either as the agent type or substitute prompt text for the name. Report launch outcomes to the caller.

## Role rows

**Value** and **Fallback** hold `<model> <effort>` entries. `same as <role>` inherits that row's model, effort, fallback and context tier, not agent type. Panels list comma-separated entries in seat order.
Pass `model`, `reasoning_effort`, and `context_tier` (`default` | `long_context`) only when set. Blank tier → omit. `inherit-parent` or `auto` → omit model and effort.

| Role | Value | Fallback | Context tier | Agent type |
|---|---|---|---|---|
| brainy | claude-sonnet-5.5 high | gpt-6.1-sol high | | default |
| planner | same as brainy | | | default |
| prototype designers | claude-sonnet-5.5 medium, gpt-6.1-sol medium, mai-code-2 medium | claude-haiku-5.5 medium, gpt-6-luna medium, mai-code-2-flash medium | | default |
| adversary | claude-sonnet-5.5 high | gpt-6.1-sol high | | default |
| why | claude-haiku-5.5 high | mai-code-2 medium | | default |
| web | claude-haiku-5.5 high | mai-code-2 medium | | default |
| how | claude-haiku-5.5 high | mai-code-2 medium | long_context | how |
| librarian | same as how | | | default |
| codey | mai-code-2 medium | claude-sonnet-5.5 medium | | codey |
| swarm chore | claude-haiku-5.5 low | gpt-6-luna low | | default |
| code reviewer | claude-sonnet-5.5 high | gpt-6.1-sol high | | default |
| ui designer | inherit-parent | | | default |
| investigator | inherit-parent | | | default |
| worker | inherit-parent | | | default |

## Selection

Use configured value, effort and tier unless the caller selects another entry or distribution. On rejection, try fallback with the same tier.
For panels, select the first N value entries. Fill missing seats from the last entry or parent defaults. Rejected seats use fallback or the nearest supported version in the same series.
Report fallback use, dropped seats or blockers. No pair available → report blocker; use parent defaults only when the caller permits it.
