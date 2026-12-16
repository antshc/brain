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
| architect runner | claude-opus-5.5 medium | gpt-6.2-sol medium | |
| prototype designers | claude-opus-5.5 medium, gpt-6.2-sol high, mai-code-2 high | claude-sonnet-5.5 high, gpt-6.2-sol high, mai-code-2 high | |
| adversary | claude-opus-5.5 medium | gpt-6.2-sol medium | |
| whyy | claude-sonnet-5.5 high | gpt-6.2-sol high | |
| weby | gpt-6.2-sol low | claude-sonnet-5.5 high | |
| codebase | mai-code-2 high | claude-sonnet-5.5 high | long_context |
| swarm implementer | mai-code-2 high | claude-sonnet-5.5 high | |
| swarm chore | claude-sonnet-5.5 high | gpt-6.2-sol high | |
| code reviewer | claude-sonnet-5.5 high | gpt-6.2-sol high | |

Only the named skill spawns each role: `architect runner` (`design` architect), `prototype designers` (`prototype` code), `adversary` (`challenge-this`), `whyy`/`weby` (`research`), `swarm implementer` (`swarm`, only for the `general-purpose` fallback), `swarm chore` (`swarm`), `code reviewer` (`review` code; Value and Fallback are two peer families, not primary/backup). Any caller spawning the registered `codebase` agent resolves its row; the runtime ignores that agent's frontmatter `model`.

## Model selection

Start with the row's value or fallback and adjust reasoning effort to the job. Raise one step for the hardest work, lower one for judgment and two or more for routine work. Keep the model family and use its nearest supported effort. Pass the configured context tier unchanged.

If the adjusted model or effort is rejected, retry the row's original value if still valid and report the change. If rejected again, use the row's fallback. Skip models already rejected as invalid. Without a fallback, use the closest valid model of that family from the tool's error or omit model and effort for the parent defaults. Report fallback use and any remaining blocker.

## Ordered panels

Choose the first N entries of the row's value. Use the fallback list when the value is absent. Fill missing seats with the last entry, or parent defaults when the list is empty, and report it. On rejection, try the fallback entry of that model family, then the closest valid model of the same family from the tool error. Drop and report the seat if none is available. Families use the `claude-*`, `gpt-*`, and `mai-*` prefixes. Keep fallbacks within the requested seats.
