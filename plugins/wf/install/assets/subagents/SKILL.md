---
name: subagents
description: >-
  Select model, reasoning effort and context tier before spawning, launching, running or delegating to subagents, including parallel workers.
---

# Subagents

Resolve settings before every spawn; caller launches. Explicit caller settings win. Default agent type: skill-capable `general-purpose` or harness default if unavailable.

| Profile | Default agent names | Value | Fallback |
|---|---|---|---|
| lookup | how, why, web, explore | claude-haiku-5.5 high | mai-code-2 medium |
| coder | codey | mai-code-2 medium | claude-sonnet-5.5 medium |
| reasoner | brainy, adversary, reviewer, chorey | claude-sonnet-5.5 high | gpt-6.1-sol high |

- Select an explicit profile for any agent name, else match default name. Unknown profile → report available profiles; unknown agent without profile → harness model and effort defaults.
- Use the same profile for a registered agent and its default-type replacement.
- On rejection try fallback. Requested peer diversity → either model with equal probability per worker or objective. Required different family/vendor → select eligible entry only.
- All agents default to `long_context`. Preserve tier on fallback.
- No eligible pair → blocked; parent defaults only when caller permits. Report fallbacks and limitations.

At spawn, pass agent name, type, title, `model`, `reasoning_effort`, `context_tier` (`default` or `long_context`) when set, using harness-specific parameter names; `inherit-parent` or `auto` → omit model and effort. Use concise responsibility-based names. Supply a task-specific title for every subagent spawn: 3–7 words, action verb first, no agent name or profile prefix. Keep title, name and agent type separate.
