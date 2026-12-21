# Wayfinder topic types

Classify by what resolves the question:

| Type | Label | Select when / resolution |
|---|---|---|
| Research | `wayfinder:research` | Facts or bounded lookup clarify fog → AFK integrated deciding evidence |
| Experiment | `wayfinder:experiment` | Runnable prototype for user reaction → AFK generation, HITL payload approval |
| Decision | `wayfinder:grilling` | Human requirements/preferences/trade-offs → HITL Grill |
| Task | `wayfinder:task` | Access/data/manual prerequisite → authorized work, never destination implementation |

Apply additional types only from the selected mode reference. Result branch prefixes: Research `research/<slug>`, Experiment `prototype/<slug>`.

Experiment: include claim, deciding criteria, report path, owned worktree and Prototype approval in proposal. Default output `docs/prototype/<initiative-slug>/<ticket-slug>/`.

Narrower discoveries become approved sub-issues of their parent. Task: agent executes authorized prerequisite work; otherwise hand the user a precise checklist. Record resulting facts needed by dependent topics.

## Source

- [Wayfinder origin](https://github.com/mattpocock/skills/blob/main/skills/engineering/wayfinder/SKILL.md)
