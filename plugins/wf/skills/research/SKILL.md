---
name: research
description: >-
  Investigate technical questions across code, documentation, packages and external evidence. Trace current behavior, historical rationale or provider contracts; save cited findings. Simple symbol lookups use built-in `explore`; falsifying a claim belongs to challenge.
---

# Research

Frame questions, delegate evidence gathering and deliver cited answers. For Concepts, *Use `architecture-records` skill: define concept* (route `define-concept`).

## Routing

| Route | Question | Playbook | Worker | Resources |
|---|---|---|---|---|
| How | How does the current system work? | [How](playbooks/how.md) | `how` | [Quick](references/quick.md) or [Thorough](references/thorough.md); [Lenses](references/lenses.md) for deep inspection |
| Why | Why was this built or changed? | [Why](playbooks/why.md) | `why` | Source-specific sections in playbook |
| Web | What do external sources establish? | [Web](playbooks/web.md) | `web` | [AWS](references/aws.md), [Azure](references/azure.md) for matching providers |

Simple codebase lookup without explicit route, explanation or report → bypass Research routes; use Spawning agents with built-in `explore` agent, bounded question, local checkout/ref and `path:line` evidence; return inline.

## Workflow

1. **Request.** Infer questions, route, depth, targets/refs, framing and destination from request text. Honor explicit route and depth, including `/research why` and `Route: How`; unknown route → available routes. Ask only if no factual question or conflicting destinations; otherwise state bounded scope. Separate independent questions; sequence dependencies.
2. **Frame.** Apply [Frame](references/frame.md) to each question. Caller resolves documentation and targets; workers inspect source. Preserve question, literals and requested report framing.
3. **Investigate.** Read selected playbook and applicable resources fully, from this skill’s directory. Delegate through Spawning agents. Resolve material gaps with bounded follow-ups; keep provider facts determining How inside its answer. Complete each independent report before moving to the next.
4. **Deliver.** Apply Delivery.

## Spawning agents

Only Research spawns route workers; callers invoke Research in their own session. Supply the selected playbook's worker brief, Frame, angle, checkout/ref, relevant prior evidence, applicable resource contents or absolute paths and requested framing.

**Before every subagent spawn**, *Use `subagents` skill: select model, effort and context tier* for the role (`how`, `why`, `web`, or `explore`). Follow its selection and fallback; pass resolved `model`, `reasoning_effort`, `context_tier` and task-specific title. Use role as name, not agent type. Route workers use skill-capable `general-purpose` (harness default if unavailable as type); standalone lookup uses built-in `explore`. Batch independent workers; sequence dependencies.

Include this boundary in each brief: read-only investigation; no nested workers or Research/Challenge invocation. Follow-ups receive original brief, prior evidence and exact gap. Spawn unavailable → blocked with consequence; continue independent work.

Large fan-out → *Use `principles` skill: bound evidence context; `Guard the context window`.* Material measurement → *Use `principles` skill: substantiate measurement; `Explain the number`.*

## Delivery

- **Internal How lookup** explicitly requesting inline evidence → cited Markdown verdict, status and gaps; no report, diagrams or Polish.
- Standalone How, Why, Web → one Markdown report per independent question; combine only on request. Default: `<session>/files/research/<question-slug>.md`, fallback `<repository root>/tmp/research/<question-slug>.md`. Explicit destination wins; relative to requester repository, folder gets question slug.
- Only the router writes reports, from worker evidence; synthesize How, preserve Why confidence and Web constraints. Distinguish documented, inferred and observed facts; cite material claims in place and reconcile contradictions or report both. Unavailable evidence → consequence and next check; empty result → sources checked.
- Before saving, *Use `polish` skill: write research report* (route `research`) with question, draft, sources, methods, environment, confidence, gaps, next steps and destination. Preserve route-specific sections and evidence. Render included Mermaid diagrams.

Return report links only, with route and complete/partial/blocked status (gap or blocker for incomplete reports); tell caller to read reports in full before using findings.
