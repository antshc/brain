---
name: subagents
description: >-
  Select the model, reasoning effort and context tier for a named subagent role or ordered model panel. Use for 'which model for this role', 'pick the panel models'.
---

# Subagents

Resolve spawn settings for a role; the caller spawns the worker. The Role table below is the user's persistent model configuration. Explicit caller values take precedence. Unknown role and no explicit model → omit model and effort for harness defaults.

## Role rows

Format: `| Role | Value | Fallback | Context tier |`. **Value** and **Fallback** hold `<model> <effort>` entries; a panel lists entries in seat order, comma-separated. Pass the model as `model`, the effort as `reasoning_effort`, and a set tier (`default` | `long_context`) as `context_tier`; blank tier → omit it. `inherit-parent` or `auto` runs on the parent chat model: omit `model` and `reasoning_effort`; panel aliases still count as seats. Use **Fallback** when **Value** is empty or rejected. Edit **Value** to retune. Panel roles list seats in order; the caller supplies the seat count.

| Role | Value | Fallback | Context tier |
|---|---|---|---|
| architect runner | claude-sonnet-5.5 high | gpt-6.2-sol high | |
| prototype designers | claude-sonnet-5.5 high, gpt-6.2-sol high, mai-code-2 high | | |
| adversary | claude-sonnet-5.5 high | gpt-6.2-sol high | |
| whyy | claude-sonnet-5.5 high | gpt-6.2-sol high | |
| weby | gpt-6.2-sol low | claude-sonnet-5.5 high | |
| codebase | claude-sonnet-5.5 high | gpt-6.2-sol high | long_context |
| implementer | mai-code-2 high | claude-sonnet-5.5 high | |
| swarm chore | claude-sonnet-5.5 high | gpt-6.2-sol high | |
| code reviewer | claude-sonnet-5.5 high | gpt-6.2-sol high | |

Only the named skill spawns each role: `architect runner` (`design` architect), `prototype designers` (`prototype` code), `adversary` (`challenge-this`), `whyy`/`weby` (`research`), `swarm chore` (`swarm`), `code reviewer` (`review` code; Value and Fallback are peer families, not primary/backup). Resolve `codebase` for the registered lookup agent and `implementer` for both `codey` and the `swarm` fallback agent.

## Model selection

Use the configured model, effort, and context tier unless the caller specifies an override.

On rejection, try the configured fallback with the same context tier. Report fallback use or failure. If no pair is available, report a blocker; use parent defaults only when the caller permits it.

## Ordered panels

Choose the first N entries of the row's value. Use the fallback list when the value is absent. Fill missing seats with the last entry, or parent defaults when the list is empty, and report it. On rejection, try the configured fallback for that seat, then the closest supported version in the same model series at the configured effort. Drop and report the seat if none is available.
