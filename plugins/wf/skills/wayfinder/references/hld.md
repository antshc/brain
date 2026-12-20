# HLD mode

Document: `docs/ongoing/<initiative-slug>.md`. Eligible topics: Research, Experiment, Decision, Task and Contract design.

## Interview

*Use `design` skill: resolve decisions and record glossary terms, assumptions and ADRs, using route `grill`.* Read the Grill playbook and required resources fully. Pass scoped question, phase boundaries, session state and caller-owned handoff. Apply Wayfinder's destination and frontier phase boundaries, one question at a time, then Grill's closing sweep at each confirmed phase boundary. Preserve Grill's ledger, coverage, inline records and real user answers. Return control here after each session/pause; never independently hand off or publish.

Small effort: ask whether to continue standalone Grill, requested HLD/Spec, or the tracked map. No automatic handoff.

## Authoring

*Use `design` skill: produce a high-level feature design, route `hld`.* Explicitly retain risk verification, dispatch and integration ownership; pass exact document worktree/path, `@evolvingDraft=true`, source identities, stable unknown/risk IDs, canonical owners, integrated evidence, explicit human decisions and presentation/diagram protections. Design invokes Polish HLD for draft or update. Wayfinder owns persistence, integration and synchronization. Preserve user Open Questions including blank answers, and existing diagram approval gates. Return authoring gaps to Wayfinder. In legacy HLDs migrate only unambiguously agent-owned discovery rows to their owner/fog before removing them; ask when ownership is ambiguous.

Completion: supported design covers destination obligations, with precise gaps and risks disclosed; no HLD evidence appendix. Explicit `design publish-hld` is a separate handoff.

## Additional topic types

**Contract test** — new contract, inheritance abstraction or significant contract change → Contract design, not Decision.

- **Decision** (HITL): Conversation. The default case. Always use the Grill playbook to resolve the Wayfinder Decision topic through an interview. Resolving one may surface decisions narrower than the question itself — child-scoped to it rather than independent frontier items; record those as sub-issues of the Decision topic (see Tracker operations) via GitHub's native sub-issue relationship, not a fresh body-text field.
- **Task** (HITL or AFK): Prerequisite manual work that must happen before a decision can be made — nothing to decide, prototype, or research, but the discussion is blocked until it's done. Signing up for a service so its API can be judged, provisioning access, moving data so its shape can be seen. This is the one type that does rather than decides — and it earns its place by unblocking a decision, not by delivering the destination. The agent drives it alone where it can (AFK); otherwise it hands the human a precise checklist (HITL). Tasks resolve when the work is done; the answer records what was done and any resulting facts (credentials location, new URLs, row counts) later topics depend on.
- **Contract design** (AFK → HITL): Choosing the shape of a contract from radically different designed options. Use instead of Decision when the question introduces a new contract or interface, an abstraction built on inheritance (base class, interface hierarchy, polymorphic substitution), or a significant change to an existing contract (breaking signature, invariants, error modes, ordering, or seam placement). Two phases, never collapsed into one:
  1. **Options (AFK)** — per Helper execution, *Use `prototype` skill: build 3+ radically different runnable interface options with a comparison and recommendation, using route `code`*, passing caller grounding, owned result worktree and exact option root `docs/prototype/<initiative-slug>/<ticket-slug>/code/`. Each option is a package with its own Markdown rationale and runnable caller usage. For each option, *Use `doc-diagram` skill: create Mermaid class diagrams* in delta mode for contract type relationships. Validate every package; record candidate paths/revision/worktree and one-line option gists on the topic; release the claim. Retain owned worktree; **do not merge Options**. Done when the user can review all options and the same topic awaits Choice.
  2. **Choice (HITL)** — present option packages, rationales, diagrams, run output and recommendation through Grill; user chooses an option or agreed hybrid. Run Contract selection before synchronization and closure. Done when only selected artifacts and considered-option notes are integrated and the user decision is recorded.

## Contract selection

1. Read the explicit user choice and retained candidate worktree/revision. An unanswered recommendation is not consent. Materialize a selected hybrid; ask only for unresolved substantive choices. Done when the final contract matches the user's selection.
2. Prepare `code/selected/{rationale.md,src/}` with selected contract diagrams and `code/considered-options.md`. Notes summarize other interfaces/seams, trade-offs and actual rejection reasons, distinguishing user choice from agent recommendation. Keep candidate source trees outside the payload. Done when chosen shape and considered alternatives are reviewable.
3. Apply Prototype approval to the final selected payload, reusing explicit Choice approval only when it covers that concrete revision. Use **Integrate a result** only after approval. If candidates were already committed, construct a clean selected-only result from the pinned integration base: *Use `git` skill: run verified Git mechanics for branch creation, commit and worktree lifecycle*; merging deletions would still bring rejected sources through ancestry. Preserve candidate worktree until verification. Revalidate integration drift; return materially changed choices to the user. Done when incoming diff/ancestry contains selected artifacts and notes only.
4. Synchronize supported HLD conclusions, root fog/decision index and topic Result. Comment verified choice/evidence, close the issue, then clean owned candidate resources after consumers finish. Failure retains exact pending step and worktree. Done when choice, integration and tracker completion are separately confirmed.
