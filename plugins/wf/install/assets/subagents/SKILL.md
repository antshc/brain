---
name: subagents
description: >-
  Select model, reasoning effort and context tier for subagents. Use before spawning, launching, running or delegating to agents, including parallel workers and model panels.
---

# Subagents

Resolve spawn settings before every launch. Caller spawns the worker. Explicit caller settings take precedence. Keep agent name, agent type and task-specific title or description separate.

## Profiles

| Profile | Default agent names | Value | Fallback |
|---|---|---|---|
| lookup | how, why, web, explore | claude-haiku-5.5 high | mai-code-2 medium |
| coder | codey | mai-code-2 medium | claude-sonnet-5.5 medium |
| reasoner | brainy, planner, adversary, code reviewer, chore | claude-sonnet-5.5 high | gpt-6.1-sol high |

Select an explicit profile for any agent name, otherwise match the default agent name. Unknown profile → report available profiles; unknown agent without profile → omit model and effort for harness defaults. Use the same profile for a registered agent and its general-purpose replacement.

## Ordered panels

| Panel | Value | Fallback |
|---|---|---|
| prototype designers | claude-sonnet-5.5 medium, gpt-6.1-sol medium, mai-code-2 medium | claude-haiku-5.5 medium, gpt-6-luna medium, mai-code-2-flash medium |

Select the first N entries in seat order; fill missing seats from the last entry or parent defaults. Rejected seats use the corresponding fallback or nearest supported version in the same series.

## Selection

- Value and Fallback entries specify model and effort. On rejection try fallback. When peer diversity is requested, choose either with equal probability per independent worker or objective. When a different model family or vendor is required, select an eligible entry; never silently reuse the excluded family or vendor.
- Agent name `how` → `long_context`. Other agents omit context tier unless caller specifies it. Preserve tier on fallback.
- No eligible pair → report blocker; use parent defaults only when caller permits. Report fallback, dropped seats and limitations.

## Output

Pass selected `model`, `reasoning_effort`, `context_tier` (`default` or `long_context`) when set; `inherit-parent` or `auto` → omit model and effort. Supply a concise, task-specific title for every subagent spawn.
