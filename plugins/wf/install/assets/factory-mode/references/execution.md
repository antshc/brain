# Execution

## Start

State the goal, problem, and smallest expected change up front and carry the goal into worker briefs, PR `## Why`, and the reply. Skip restatement for fully specified one-line edits. If evidence rules out the change, show why and stop.

Vague or layered request within a route → *Load and follow the `sharpen` skill to clarify the task, using route `sharpen`.* Broken skill → report the blocker, continue independent work, and fix the skill separately.

## Principles

*Load and follow the `principles` skill to apply the playbook's named principles and matching index entries.* Reassess at phase changes. Fresh workers load applicable principles. Missing dependency → report and block the dependent decision.

## Design preferences

Use the smallest change. Apply YAGNI, reuse suitable models and utilities, and follow repo iDesign layering, implementation patterns, and local overrides. Name the data shape and its organizing structure before coding.

- Function boundary → *Load and follow the `design` skill to sketch types, signatures, and module boundaries, using route `architect`.*
- Interface, seam, or testability choice → *Load and follow the `prototype` skill to compare radically different runnable interfaces and recommend one, using route `code`.*
- Unresolved or contested design → use the [Design playbook](../playbooks/design.md) if the current route lacks a design loop.

## Autonomy

Repo policy, user scope, and approval gates govern writes. Proceed with covered reversible choices and report defaults. Pause for missing authority, including for shared force-pushes, deploys, deletion, merges, and messages to people.

## Reply

Lead with outcome and impact. Name the principles that shaped decisions and how. Link verified artifacts and the full PR URL. Run available checks and cite evidence or label uncertainty.

*Load and follow the `co-author` skill to tighten the reply while preserving playbook outputs, prompts, and verbatim evidence, using route `tighten`.*
