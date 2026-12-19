---
name: subagents
description: >-
  Select the model, reasoning effort and context tier for a named subagent role or ordered model panel. Use for 'which model for this role', 'pick the panel models'.
---

# Subagents

Resolve spawn settings for a role; the caller spawns the worker. The Role table below is the user's persistent model configuration. Explicit caller values take precedence. Unknown role and no explicit model → omit model and effort for harness defaults.

Supply a concise, task-specific title for every subagent spawn; use the harness title or description field (e.g. `Trace retry-limit origin`). Keep the role and agent type separate from the title.

## Role rows

Format: `| Role | Value | Fallback | Context tier |`. **Value** and **Fallback** hold `<model> <effort>` entries; a panel lists entries in seat order, comma-separated. Pass the model as `model`, the effort as `reasoning_effort`, and a set tier (`default` | `long_context`) as `context_tier`; blank tier → omit it. `inherit-parent` or `auto` runs on the parent chat model: omit `model` and `reasoning_effort`; panel aliases still count as seats. Use **Fallback** when **Value** is empty or rejected. Edit **Value** to retune. Panel roles list seats in order; the caller supplies the seat count.

| Role | Value | Fallback | Context tier |
|---|---|---|---|
| brainstorm | claude-sonnet-5.5 high | gpt-6.1-sol high | |
| prototype designers | claude-sonnet-5.5 medium, gpt-6.1-sol medium, mai-code-2 medium | claude-haiku-5.5 medium, gpt-6-luna medium, mai-code-2-flash medium | |
| adversary | claude-sonnet-5.5 high | gpt-6.1-sol high | |
| why | claude-haiku-5.5 high | mai-code-2 medium | |
| web | claude-haiku-5.5 high | mai-code-2 medium | |
| how | claude-haiku-5.5 high | mai-code-2 medium | long_context |
| implementer | mai-code-2 medium | claude-sonnet-5.5 medium | |
| swarm chore | claude-haiku-5.5 low | gpt-6-luna low | |
| code reviewer | claude-sonnet-5.5 high | gpt-6.1-sol high | |

Only the named skill spawns each role: `brainstorm` (`architect`), `prototype designers` (`prototype` code), `adversary` (`challenge`; `architect` passes the Value or Fallback entry whose model family differs from the `brainstorm` model), `why`/`web` (`research`), `swarm chore` (`swarm`), `code reviewer` (`review` code; Value and Fallback are peer families, not primary/backup). Resolve `how` for the registered lookup agent and `implementer` for both `codey` and the `swarm` fallback agent.

## Model selection

Use the configured model, effort, and context tier unless the caller specifies an override.

On rejection, try the configured fallback with the same context tier. Report fallback use or failure. If no pair is available, report a blocker; use parent defaults only when the caller permits it.

## Ordered panels

Choose the first N entries of the row's value. Use the fallback list when the value is absent. Fill missing seats with the last entry, or parent defaults when the list is empty, and report it. On rejection, try the configured fallback for that seat, then the closest supported version in the same model series at the configured effort. Drop and report the seat if none is available.
