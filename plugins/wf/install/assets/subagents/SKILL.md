---
name: subagents
description: >-
  Select model, reasoning effort and context tier before spawning, launching, running or delegating to subagents, including parallel workers.
---

# Subagents

Select spawn settings; caller launches. Explicit caller settings win. Profile settings are the user's explicit requirement: pass them without asking.

| Profile | Agent names | Model | Fallback |
|---|---|---|---|
| lookup | how, why, web, explore | claude-haiku-5.5 high | mai-code-2 medium |
| coder | codey | mai-code-2 medium | claude-sonnet-5.5 medium |
| reasoner | brainy, adversary, reviewer, chorey | claude-sonnet-5.5 high | gpt-6.1-sol high |

- **Profile:** Select explicit profile, else match agent name. Unknown profile → report available profiles; unknown name without profile → harness model and effort defaults. Registered agent replacement uses the same profile.
- **Model:** Select Model; on rejection try Fallback. Peer diversity → equal probability per worker or objective. Different family/vendor → eligible model only. No eligible model → blocked unless caller permits parent defaults. `inherit-parent` or `auto` → omit model and effort. Report fallbacks and limitations.
- **Agent type:** Skill-capable `general-purpose` by default; harness default if unavailable.
- **Context tier:** `long_context` by default; preserve on fallback.
- **Agent name:** Concise, responsibility-based.
- **Title:** Task-specific, 3–7 words, action verb first, no agent name or profile prefix. Agent works one titled task, ticket or topic → use that title verbatim instead.
- **Spawn:** Pass agent name, agent type, title, `model`, `reasoning_effort`, `context_tier` when set; use harness-specific parameter names.
