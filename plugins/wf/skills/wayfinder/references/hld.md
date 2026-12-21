# HLD mode

Document: living HLD path from Artifact locations.

## Authoring

*Use `design` skill: produce a high-level feature design, route `hld`.* Explicitly retain risk verification, dispatch and integration ownership. Pass exact document path/worktree, `@evolvingDraft=true`, source identities, unknown/risk IDs, owners, integrated evidence, human decisions and presentation/diagram protections. Design invokes Polish HLD.

Preserve user Open Questions, including blank answers, and diagram approval gates. Migrate legacy agent-owned discovery rows to verified owners/fog; ask about ambiguous ownership. Link evidence without appendices. Explicit `design publish-hld` is separate.

## Contract design

Label: `wayfinder:contract-design`. New/significantly changed contract or inheritance abstraction → Contract design instead of Decision. Keep AFK Options and HITL Choice on the same issue; record candidate phase and user choice in Result.

Proposal: contract scope, option count, option root, owned worktree and Prototype approval. Branch prefix: `wayfinder/<slug>`.

### Options (AFK)

*Use `prototype` skill: build 3+ radically different runnable interface options with comparison and recommendation, route `code`.* Pass grounding, owned worktree and `code/` under the topic prototype directory from Artifact locations. Each option has its own Markdown rationale and runnable caller usage. *Use `doc-diagram` skill: create Mermaid class diagrams in delta mode* for each contract's type relationships.

Validate packages; record paths/revision/worktree and option gists. Retain all candidates unmerged; release claim for Choice.

### Choice (HITL)

Present packages, rationales, diagrams, run output and recommendation through Grill. User selects option or agreed hybrid. Apply Contract selection before synchronization and closure.

## Contract selection

- Materialize the explicit choice. Ask about unresolved substantive hybrid choices.
- Prepare `code/selected/{rationale.md,src/}` with diagrams and `code/considered-options.md`: alternative seams/interfaces, trade-offs, actual rejection reasons; distinguish human choice from recommendation. Exclude rejected source trees.
- Follow Prototype approval; reuse Choice approval only for the concrete reviewed payload. If candidates were committed, *Use `git` skill: construct a clean selected-only result from pinned integration base.* Exclude rejected sources from incoming ancestry, not just final tree.
- Verify integration drift, synchronize document/tracker and close the same issue after approved integration. Retain candidates until review and reproduction consumers finish.

**Done when:** choice is recorded, integrated ancestry contains only selected artifacts and considered-option notes, and document/tracker are synchronized; otherwise retain exact pending step and worktree.
