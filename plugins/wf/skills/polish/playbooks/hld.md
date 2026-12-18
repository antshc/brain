# High-level design (HLD)

## Scope

Synthesize supplied decisions and evidence into one HLD. Default `docs/ongoing/{{initiativeSlug}}.md`; honor exact path/worktree. Return precise source conflicts to the owning Wayfinder topic/proposal; unframeable gaps → root Not yet specified. Standalone → inline gaps, no map. No interview or design choice. On requested legacy update, move the canonical HLD into `docs/ongoing/`, repair active links, preserve history, prevent duplicate copies. No bulk migration.

## Evolving draft

Wayfinder may supply `@evolvingDraft=true` with its exact document worktree/path. Apply Update behavior. Keep core headings/order and explicitly mark missing evidence/decisions Pending, including required diagrams/deltas not yet supportable; never fabricate them or mark unknown content not applicable. Return a draft with named gaps for the caller's commit; this does not establish readiness. All normal checks apply as evidence arrives and before declaring ready. Synthesis consumes results; Wayfinder owns evidence dispatch for its HLD. The caller supplies material-risk verification outcomes before final synthesis; direct authoring returns missing verification as a gap.

Keep source ranks and diagram approvals. Return blocked updates as named gaps.

## Inputs

Current-state context, specs, source glossary and architecture records, resolved decisions, verified risks, integrated evidence and existing HLD. Initiative slug → stable filesystem-safe kebab case. Requirement set → one Stakeholder requirement with Functional requirements, Business rules, Edge cases and Acceptance criteria. Spec → one or more Requirement sets. HLD → authoritative solution for one Initiative across Capabilities, Features and Functional slices. A slice is an independently testable, end-to-end behavior owned by one Deployable. Connect cross-deployable slices through their contracts.

## Ground and rank evidence

Treat existing content outside `Open Questions` as resolved unless marked draft, tentative, or assumed.

Let stronger evidence update weaker content. Preserve equal-authority conflicts and return them to the owning topic/proposal, coarse root fog or standalone caller without inventing a design decision. NEVER remove or weaken sourced or existing resolved content without stronger explicit evidence.

**Provenance stays out of the body.** Name/link ADRs, Concepts, Architecture and issues only in `Source Material` rows. Throughout the body, including appendices, restate their facts as plain, self-contained statements without attribution.

## Reconcile capabilities

Assign every sourced Requirement set to one Capability. Match by purpose and change boundary, not title. Merge only when purpose, actors, rules, permissions, lifecycle, failures, contracts, ownership, and rate of change remain shared. Otherwise split.

Render Requirements with the template table and row rules. Use Capability for reconciliation only.

Apply requirements rules to authored capabilities and behavioral requirements; preserve protected source text. Add design-discovered behavior only when supplied evidence supports it.

## Synthesize the solution

Open the HLD template this run. Keep core headings/order. Inapplicable core → `Not applicable — {{reason}}`. Current State → explicit request only. Apply optional diagram and artifact gates. Exclude research/prototype appendices.

- **Solution Overview.** Responsibilities, interfaces, ownership, cross-boundary flows, failures and test implications.
- **Use cases.** One bold-titled bullet per actor goal within a Feature. An interaction point alone is insufficient.
- **Building Block View.** arc42 deployable view for multiple components and teams, or explicit request. Titled expand in Solution Overview, no separate H2. *Use `doc-diagram` skill: create Mermaid architecture diagrams.* Current C4 Container Diagram. Bold block names and one responsibility bullet each.
- **Cross Deployable Flow.** Bold section only for multi-deployable flows. *Use `doc-diagram` skill: create Mermaid swimlane diagrams.* One lane per deployable, 1–5 major steps each.
- **Functional slices.** One or more complete H2 blocks. Unprefixed behavior title, one current sequence diagram, **Decisions**. *Use `doc-diagram` skill: show Mermaid call order.* Read Decisions before rendering one bullet per decision. Method detail belongs in Detailed Design. Preserve existing diagrams unless user approves modification, regeneration or deletion.
- **Checklists.** Follow template. Unknown applicability → retain subsection.

### Detailed Design

One complete artifact block per independently reviewable result, unique purpose title, evidence summary, optional link and artifact-specific content. No children if none apply.

**Contracts gate.** List touched API, Database, Resource, other and GUI surfaces before choosing blocks. Seed from supplied **Contracts touched**. Verify requirements, slices and code. Per kind, use authoritative producer output with `Legend:`, `#### header` and `<details>` for each surface. Empty inventory → no deltas. A spec delta is evidence only. Small/additive and GUI changes still require producer output.

Use this type order. Preserve source order unless the existing design has a stable order.

1. **Visuals.** Embed supplied repo image with relative path and useful alt text. Link other supplied visuals. State supported purpose. Keep GUI contract separate.
2. **Contracts.** API, GUI, database, resource, other in order. *Use `doc-contracts` skill: write contract deltas.* Apply **Assemble and write a contract delta** to non-GUI kinds, **Assemble and write a GUI delta** to GUI. Inline complete output. Verify delta prefixes `+`, `-`, `%`, `~`.
3. **Low-level diagrams.** Class or implementation Sequence → explicit request and evidence. Deployment View Delta → verified topology/hosting/node changes. *Use `doc-diagram` skill: create Mermaid delta views.* Inline complete output. Flowcharts only in Solution Overview.
4. **Prototype.** Supported observations and design consequences only. Keep proof/logs/patches/sketches local, indexed on owning issues.
5. **Research.** Supported findings and implementation consequences only. Keep local evidence links/inventories in owning issues or ignored Source Material.

Consume supplied visuals, research and prototypes. Do not generate or investigate missing evidence. Return gaps to the owning Wayfinder topic/proposal, root fog or standalone caller. Use caller-supplied material-risk verification; record actual results and residual uncertainty on owning issue/root. Missing verification blocks readiness.

## Update behavior

For an existing HLD or evolving draft only, merge section by section.

**Design delta.** Compare incoming evidence with the pre-merge design and derive every new or changed design obligation. An obligation may add or change a capability, Feature, Use case, requirement, behavior, decision, constraint, diagram, implementation artifact, or source contribution.

**Coverage map.** Before editing, map each design-delta obligation to the affected Requirements, Problem Statement and Goals, glossary, assumptions or scope, Solution Overview, Use cases, functional slices, testing, rollout, checklists, implementation artifacts, and source rows. Mark a surface unaffected only when the obligation does not change it. Keep the map transient; do not write it into the design.

- Preserve untouched content, user questions and slice boundaries. Extend affected sections in place. Diagram changes require approval.
- Append a complete functional-slice H2 block when an obligation introduces a distinct behavior. Extend an existing slice only when the behavior, owning Deployable, contracts, and test seams remain coherent; otherwise add a new slice.
- Append a complete `Detailed Design` artifact H2 block when an obligation introduces an independently reviewable artifact.
- Preserve existing artifact blocks; update a block matching the same artifact and purpose instead of duplicating it, and remove or supersede one only when stronger evidence supports the change.
- Merge new nonconflicting obligations once. Require stronger evidence to change resolved claims. Update matching rows.
- **Idempotency.** Reprocessing the same evidence leaves section count, requirement rows, functional slices, artifact blocks, and source rows unchanged.
- NEVER regenerate an existing design wholesale.

Maintain `Source Material`:

- Use the canonical identifier in `Source`.
- Set `Kind` to `Spec`, `GitHub issue`, `Wayfinder map`, `Wayfinder decision`, `Wayfinder evidence`, or `Grill conversation`.
- Record every consumed research or prototype source. Use `Wayfinder evidence` only when the source is Wayfinder evidence; otherwise select the existing source kind that matches its provenance.
- Keep `Contribution` as a cumulative summary of still-valid consumed evidence.
- Update an existing canonical source row on re-run. Do not duplicate it.
- Add one row for each consumed Wayfinder map and closed child issue.
- Merge later grill sessions into the same canonical row. Preserve prior confirmed outcomes unless current equal-or-stronger evidence explicitly supersedes them. Remove superseded text; deduplicate retained text.
- Do not invent sources for legacy content.
- Keep the section wrapped in `<!-- adf:ignore:start -->`/`<!-- adf:ignore:end -->` — it is repo-internal provenance, not Confluence-reader content.

### Protected presentation and evidence

Leave Open Questions empty on creation; preserve user entries verbatim, including blank answers. Return precise questions/risks to their owning topic/proposal; only unframeable concerns belong in the caller's root Not yet specified. Do not populate presentation questions with agent discovery gaps.

Consume only supported integrated results and explicit human decisions. Approval-gated prototype conclusions remain Pending until approved integration; Contract Options additionally require the caller's Choice and selected-only integration. Challenge this evidence follows the caller's automatic integration policy. Authoring never grants integration authority.

Remove legacy research/proof/sketch appendices only after the caller confirms evidence inventories are retained locally/on their owning issues. Repair appendix references and return required metadata repairs to the caller. Move unambiguously agent-owned legacy presentation questions to their precise owner or coarse fog only through the caller; preserve user entries and report ambiguous ownership.

Return document identity, supported changes and gaps for caller-owned commit/tracker synchronization. Readiness requires supported core content and resolved design obligations; presentation questions alone do not determine readiness.

## Completion criteria

- Map every source obligation to its capability, solution element, test decision and relevant diagram/evidence. Verify template sections, Use cases, slice and artifact blocks, checklist coverage and optional-section gates.
- Verify API scenarios against deltas or requirements and schema fields/enums against the contract. Verify GUI scenarios against delta rows or requirements and component/field names against GUI source.
- Verify risks on the owning issue/root or standalone return: mitigation, actual verification method/result, reproduction, residual scope/blocker, next action. Planned checks do not prove readiness. Keep user Open Questions verbatim.
- Compare updates against the old design. Restore unsupported loss. Reapply inputs mentally: no repeated requirements, slices, artifacts or sources.
- Verify provenance placement, evidence exclusions, diagram approvals, image paths/alt text, and artifact links/order. Strip instructions and placeholders. Preserve importer markers.

## Confluence structure

Keep `<!-- adf:toc -->`, `<!-- adf:wide-table -->` and `<!-- adf:ignore:start -->` / `<!-- adf:ignore:end -->` verbatim. Wrap Requirements and each Mermaid fence in one meaningful expand. Reuse the enclosing expand. Evidence reports/sketches remain local and issue-indexed. Keep Source Material publication-excluded.

## Output

Write the result at the authorized path, or return the body when saving is not authorized. Return changed sections, source conflicts and missing evidence separately. Call it a draft while root design obligations are unresolved/partial/conflicting, core content is pending or readiness checks are unmet. User presentation questions alone do not determine readiness.
