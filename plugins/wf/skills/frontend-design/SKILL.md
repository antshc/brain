---
name: frontend-design
description: >-
  Design a React GUI, select a design system and reusable components, then bootstrap the approved frontend architecture. Use for 'design my GUI', 'bootstrap React frontend', or 'create a frontend design system'.
---

# Frontend design

One interactive workflow from requirements to a verified frontend foundation. Subsequent business feature implementation is outside scope.

## Inputs

- Target repository and frontend path, requirements or linked spec, existing UI and architecture constraints.
- Inspect the target and its instructions before asking for missing inputs. Preserve accepted project conventions; propose migration only when needed.

## Constraints

- MUST keep application source, configuration and dependencies read-only until final bootstrap approval. Only session design artifacts and a separately approved isolated prototype are writable beforehand.
- MUST ask one decision question at a time; provide a recommendation, alternatives and rationale. Resolve discoverable facts through evidence, not questions.
- MUST NOT interpret prototype consent, partial answers, silence, or passing checks as bootstrap approval. Obtain explicit approval of the current complete design package, target and bootstrap scope. Material changes invalidate that approval.
- Never deploy, push, create tracker items, connect live tools or expose credentials as part of this workflow.

## Workflow

1. **Discover.** Read and follow [Discovery and interview](playbooks/discover.md). Restore the session or start a new one; establish users, tasks, constraints, screens and a decision frontier.
2. **Design.** Read [Design system](playbooks/design-system.md), [tool catalog](references/tools.md) and [design template](templates/design.template.md) before selecting visual references, tokens or components. Work through the interview as decisions become ready. Done when the draft covers required screens and interactions.
3. **Architect.** Read [Architecture](playbooks/architecture.md), [React stack](references/react-stack.md), [architecture rules](references/architecture-rules.md) and [architecture template](templates/architecture.template.md). Resolve dependency and boundary decisions through the same interview. Done when the architecture and bootstrap scope are specified.
4. **Prototype.** Offer a prototype or recommend skipping it with rationale. Only when the user explicitly accepts the proposed prototype scope and location, read [Prototype](playbooks/prototype.md) and [quality checklist](references/quality-checklist.md) and execute. Return to Design or Architect for changed choices. A skipped prototype is a valid outcome.
5. **Approve.** Reconcile every decision and unresolved dependency. Present links to the current complete design and architecture drafts, chosen component sources, prototype evidence or skip decision, target path, exact bootstrap scope, proposed dependencies and assumptions. Ask whether to approve this package and bootstrap. Stop until affirmative approval; preserve the approved revision and target in session state.
6. **Bootstrap.** Only after Approve, read [Bootstrap](playbooks/bootstrap.md) and the quality checklist. Use the approved package as the input; implement and validate the frontend foundation. If material changes are needed, return to Approve.

## Continuation

Resume the current phase and pending question on replies. Recompute affected decisions after corrections; earlier decisions remain unless contradicted. If a user supplies an approved design from outside the session, inspect it against the required artifacts and confirm missing or changed scope before bootstrap. A design-only request ends after delivering the agreed design documents; it does not authorize scaffolding.

## Output

- Accepted `DESIGN.md` and `ARCHITECTURE.md` in the target frontend, plus a project README and working scaffold when bootstrap is approved.
- Report actual dependencies, launch command, validation evidence, unresolved blockers and any deviations. Report an incomplete foundation when required checks cannot run or fail.
