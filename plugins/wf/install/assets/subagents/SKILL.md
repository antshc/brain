---
name: subagents
description: >-
  Resolve subagent model, reasoning effort and context tier. Use when asked to run subagents, select a subagent role or panel, or choose model settings.
---

# Subagents

Resolve spawn settings for a named role. The caller spawns the worker. Explicit caller values take precedence. Unknown role → omit model and effort for harness defaults.

Supply a concise, task-specific title for every subagent spawn in the harness title or description field. Keep title, role and agent type separate.

## Role rows

Format: `| Role | Value | Fallback | Context tier |`.
**Value** and **Fallback** hold `<model> <effort>` entries. Panels list comma-separated entries in seat order.
Pass `model`, `reasoning_effort`, and `context_tier` (`default` | `long_context`) only when set. Blank tier → omit. `inherit-parent` or `auto` → omit model and effort.

| Role | Value | Fallback | Context tier |
|---|---|---|---|
| brainstorm | claude-sonnet-5.5 high | gpt-6.1-sol high | |
| prototype designers | claude-sonnet-5.5 medium, gpt-6.1-sol medium, mai-code-2 medium | claude-haiku-5.5 medium, gpt-6-luna medium, mai-code-2-flash medium | |
| adversary | claude-sonnet-5.5 high | gpt-6.1-sol high | |
| why | claude-haiku-5.5 high | mai-code-2 medium | |
| web | claude-haiku-5.5 high | mai-code-2 medium | |
| how | claude-haiku-5.5 high | mai-code-2 medium | long_context |
| codey | mai-code-2 medium | claude-sonnet-5.5 medium | |
| swarm chore | claude-haiku-5.5 low | gpt-6-luna low | |
| code reviewer | claude-sonnet-5.5 high | gpt-6.1-sol high | |

Use `codey` for the `codey` agent. Use the same role for the `general-purpose` swarm fallback.

## Selection

Use configured value, effort and tier. On rejection, try fallback with the same tier.
For panels, select the first N value entries. Fill missing seats from the last entry or parent defaults. Rejected seats use fallback or the nearest supported version in the same series.
Report fallback use, dropped seats or blockers. No pair available → report blocker; use parent defaults only when the caller permits it.
