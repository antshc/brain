# Execution

## Start

State the goal, problem, and smallest expected change up front and carry the goal into worker briefs, PR `## Why`, and the reply. Skip restatement for fully specified one-line edits. If evidence rules out the change, show why and stop.

Vague or layered request within a route → *Use `sharpen` skill: clarify and deepen the task without expanding scope.* Broken skill → report the blocker, continue independent work, and fix the skill separately.

## Principles

*Use `principles` skill: apply the playbook's named principles and matching architecture profiles and language conventions.* Reassess at phase changes. Fresh workers load applicable principles. Missing dependency → report and block the dependent decision.

## Design preferences

Follow the project's configured architecture, implementation patterns and local overrides.

- Function boundary → *Use `sketch` skill: ground, sketch and screen types, signatures and module boundaries.*
- Interface, seam, or testability choice → *Use `prototype` skill: compare radically different runnable interfaces and recommend one, using route `deep-module`.*
- Unresolved or contested design → use the [Design playbook](../playbooks/design.md) if the current route lacks a design loop.

## Autonomy

Repo policy, user scope, and approval gates govern writes. The human supervises asynchronously. Make reasonable decisions, proceed, and let the human course-correct after the fact. Since code changes are reversible and reviewable, a wrong decision usually costs less than blocking.

- Proceed, then present. Do the work, show the result. Don't ask "should I do X?" for covered reversible choices. Do X, explain why.
- Make the system self-healing. When you notice a problem within scope, log it and fix it in the next round.
- Irreversible actions (force-push, delete production data, send external messages) still require confirmation. Pause for missing authority, including deploys and merges.
- Reversible actions (write code, edit notes, split tasks) should proceed without blocking when authorized.
- Product direction comes from the human. Execution should not block.

## Reply

Lead with outcome and impact. Name the principles that shaped decisions and how. Link verified artifacts and the full PR URL. Run available checks and cite evidence or label uncertainty.

*Run `polish` skill: route `tighten`, tighten reply prose.* Preserve playbook outputs, prompts, and verbatim evidence.
