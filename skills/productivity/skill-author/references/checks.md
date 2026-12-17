# Checks

## Before finishing

- Frontmatter valid; `name` matches folder; description passes the loaded Frontmatter and description rules.
- `SKILL.md` body under 300 lines; no placeholder or `<!-- @: -->` directive left in a produced skill.
- Every link resolves inside its skill; every conditional file has a direct `SKILL.md` link and loading condition; no loading chains.
- Every route has trigger, procedure, output contract, and selection policy; every tactic has trigger, consumer, result; only justified blocks and files.
- Calls follow the loaded Skill invocation syntax; every critical step has a failure policy; every step has *Done when*.
- No duplicate meaning, test commands, or secrets; new plugin registered.

## Evaluation

Evaluation first: run representative tasks without the skill, find the failure, write the smallest fixing instruction, rerun. Judge traces and artifacts, not wording. Test triggers with ~20 prompts (positives, near-miss negatives, sibling requests), several runs each; revise the description against held-out prompts. Also cover correctness, constraint compliance under temptation, recovery, efficiency, and every target model.
