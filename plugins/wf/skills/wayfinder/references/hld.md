# HLD mode

Document: `docs/ongoing/<initiative-slug>.md`. Eligible topics: Research, Experiment, Decision, Task and Contract design.

## Interview

*Use `design` skill: resolve decisions and record glossary terms, assumptions and ADRs, using route `grill`.* Pass scoped question, Wayfinder phase boundaries, session state and caller-owned handoff. Apply Grill's closing sweep at each confirmed phase boundary; retain ledger, coverage, inline records and real answers. Return to Wayfinder after sessions/pauses.

Small effort: ask whether to continue standalone Grill, requested HLD/Spec or tracked map; wait for choice.

## Authoring

*Use `design` skill: produce a high-level feature design, route `hld`.* Explicitly retain risk verification, dispatch and integration ownership. Pass exact document path/worktree, `@evolvingDraft=true`, source identities, unknown/risk IDs, owners, integrated evidence, human decisions and presentation/diagram protections. Design invokes Polish HLD.

Preserve user Open Questions, including blank answers, and diagram approval gates. Migrate legacy agent-owned discovery rows to verified owners/fog; ask about ambiguous ownership. Return gaps to Wayfinder.

**Done when:** supported design covers destination obligations with precise gaps/risks disclosed. No evidence appendix. Explicit `design publish-hld` is separate.

## Additional topic types

- **Decision (HITL):** Grill resolves requirements, preferences and trade-offs. Narrower discoveries become approved sub-issues of the original topic.
- **Task (AFK/HITL):** Resolve access/data/manual prerequisites, not destination implementation. Agent executes authorized work; otherwise hand user a precise checklist. Record resulting facts needed by dependent topics.
- **Contract design (AFK → HITL):** New contract/interface, inheritance abstraction or significant contract change (signatures, invariants, errors, ordering, seams). Use instead of Decision. Keep Options and Choice on the same issue.

### Options (AFK)

*Use `prototype` skill: build 3+ radically different runnable interface options with comparison and recommendation, route `code`.* Pass grounding, owned worktree and `docs/prototype/<initiative-slug>/<ticket-slug>/code/`. Each option has its own Markdown rationale and runnable caller usage. *Use `doc-diagram` skill: create Mermaid class diagrams in delta mode* for each contract's type relationships.

Validate packages; record paths/revision/worktree and option gists. Retain all candidates unmerged; release claim for Choice.

### Choice (HITL)

Present packages, rationales, diagrams, run output and recommendation through Grill. User selects option or agreed hybrid. Apply Contract selection before synchronization and closure.

## Contract selection

- Materialize the explicit choice. Ask about unresolved substantive hybrid choices.
- Prepare `code/selected/{rationale.md,src/}` with diagrams and `code/considered-options.md`: alternative seams/interfaces, trade-offs, actual rejection reasons; distinguish human choice from recommendation. Exclude rejected source trees.
- Follow Prototype approval; reuse Choice approval only for the concrete reviewed payload. If candidates were committed, *Use `git` skill: construct a clean selected-only result from pinned integration base.* Exclude rejected sources from incoming ancestry, not just final tree.
- Verify integration drift, synchronize HLD/tracker and close the same issue after approved integration. Retain candidates until review and reproduction consumers finish.

**Done when:** choice is recorded, integrated ancestry contains only selected artifacts and considered-option notes, and HLD/tracker are synchronized; otherwise retain exact pending step and worktree.
