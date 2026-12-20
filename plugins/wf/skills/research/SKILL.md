---
name: research
description: >-
  Investigate technical questions across code, documentation, packages and external evidence. Trace current behavior, historical rationale or provider contracts; return cited evidence or human-readable reports. Simple symbol lookups use built-in `explore`; falsifying a claim belongs to challenge.
---

# Research

Frame questions, delegate evidence gathering and deliver cited answers.

## Routing

| Route | Question | Playbook | Role | Resources |
|---|---|---|---|---|
| How | How does the current system work? | [How](playbooks/how.md) | `how` | [Thorough](references/thorough.md) and [Lenses](references/lenses.md) for deep inspection only |
| Why | Why was this built or changed? | [Why](playbooks/why.md) | `why` | Source-specific sections in playbook |
| Web | What do external sources establish? | [Web](playbooks/web.md) | `web` | [Cloud](references/cloud.md) for AWS or Azure |

Simple codebase lookup outside an explicit Research request, without explicit route, audience, explanation or report → bypass Research routes; use Spawning agents with built-in `explore` agent, bounded question, local checkout/ref and `path:line` evidence; return inline.

## Workflow

1. **Request.** Infer questions, route, depth, targets/refs, framing, audience and destination from request text. Honor explicit route and depth, including `/research why` and `Route: How`; unknown route → available routes. Ask only if no factual question or conflicting destinations; otherwise state bounded scope. Separate independent questions; sequence dependencies.
2. **Frame.** Apply [Frame](references/frame.md) to each question. Caller resolves documentation and targets; workers inspect source. Preserve question, literals and requested report framing.
3. **Investigate.** Read selected playbook and applicable resources fully, from this skill’s directory. Delegate through Spawning agents. Resolve material gaps with bounded follow-ups; keep provider facts determining How inside its answer. Complete each independent answer before moving to the next.
4. **Deliver.** Apply Delivery.

## Spawning agents

Only Research spawns route workers; callers invoke Research in their own session. Supply the selected playbook's worker brief, Frame, angle, checkout/ref, relevant prior evidence, applicable resource contents or absolute paths and requested framing.

**Before every subagent spawn**, *Use `subagents` skill: select model, effort and context tier* for the role (`how`, `why`, `web`, or `explore`). Follow its selection and fallback; pass resolved `model`, `reasoning_effort`, `context_tier` and task-specific title. Use role as name, not agent type. How Quick uses built-in `explore` agent with the `how` role. How Thorough, Why and Web use skill-capable `general-purpose` (harness default if unavailable as type); standalone lookup uses built-in `explore` with the `explore` role. Batch independent workers; sequence dependencies.

Include this boundary in each brief: read-only investigation; no nested workers or Research/Challenge invocation. Follow-ups receive original brief, prior evidence and exact gap. Spawn unavailable → blocked with consequence; continue independent work.

Large fan-out → *Use `principles` skill: bound evidence context; `Guard the context window`.* Material measurement → *Use `principles` skill: substantiate measurement; `Explain the number`.*

## Delivery

| View | Select when |
|---|---|
| Human | User explicitly invokes Research; caller or user asks for human view |
| Model-optimized | Other agent/skill callers, including Design Grill and Sketch |

Honor an explicit audience request. Otherwise infer from caller; direct user requests default Human. Audience is independent of route, depth and destination.

Both views preserve cited material claims, confidence, documented vs observed vs inferred evidence, contradictions, gaps and next checks. Only the router writes reports, from worker evidence.

- **Model-optimized:** choose the most useful concise output format for the caller. Return inline evidence unless saving is requested; honor the requested destination.
- **Human:** read [Human view](references/human.md) only for this view.
