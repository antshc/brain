# Wayfinder topic types

Classify by what resolves the question:

| Type | Select when |
|---|---|
| Research | Facts or a bounded lookup clarify coarse fog |
| Experiment | User needs to react to a runnable prototype |
| Decision | Requirements, preferences or trade-offs need human choice |
| Contract design | New/significantly changed contract or inheritance abstraction; use instead of Decision |
| Task | Access/data/manual prerequisite blocks a decision |

Narrower discoveries become approved sub-issues of their parent. Task: agent executes authorized prerequisite work; otherwise hand the user a precise checklist. Record resulting facts needed by dependent topics.

## Contract design

Keep Options and Choice on the same issue.

### Options (AFK)

*Use `prototype` skill: build 3+ radically different runnable interface options with comparison and recommendation, route `code`.* Pass grounding, owned worktree and `docs/prototype/<initiative-slug>/<ticket-slug>/code/`. Each option has its own Markdown rationale and runnable caller usage. *Use `doc-diagram` skill: create Mermaid class diagrams in delta mode* for each contract's type relationships.

Validate packages; record paths/revision/worktree and option gists. Retain all candidates unmerged; release claim for Choice.

### Choice (HITL)

Present packages, rationales, diagrams, run output and recommendation through Grill. User selects option or agreed hybrid. Apply Contract selection before synchronization and closure.

## Contract selection

- Materialize the explicit choice. Ask about unresolved substantive hybrid choices.
- Prepare `code/selected/{rationale.md,src/}` with diagrams and `code/considered-options.md`: alternative seams/interfaces, trade-offs, actual rejection reasons; distinguish human choice from recommendation. Exclude rejected source trees.
- Follow Prototype approval; reuse Choice approval only for the concrete reviewed payload. If candidates were committed, *Use `git` skill: construct a clean selected-only result from pinned integration base.* Exclude rejected sources from incoming ancestry, not just final tree.
- Verify integration drift, synchronize document/tracker and close the same issue after approved integration. Retain candidates until review and reproduction consumers finish.

**Done when:** choice is recorded, integrated ancestry contains only selected artifacts and considered-option notes, and document/tracker are synchronized; otherwise retain exact pending step and worktree.

## Source

- [Wayfinder origin](https://github.com/mattpocock/skills/blob/main/skills/engineering/wayfinder/SKILL.md)
