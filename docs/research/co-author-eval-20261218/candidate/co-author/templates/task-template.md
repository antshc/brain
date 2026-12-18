<!-- Prompt XML and literal placeholders are intentional. -->
<!-- markdownlint-disable MD033 -->

# Implementation task template

Render applicable sections. Omit Parent Spec for standalone tasks.

<issue-template>
## Parent Spec

# {{specIssueNumber}}

## What to build

<what-to-build-rule>
- State outcome, exclusions and behavior context. Implementer owns code discovery.
- Describe end-to-end behavior across touched layers, or full move/reference updates with unchanged logic.
- Exact paths for structural relocation only.
- Inline only decision-bearing prototype snippets and identify their source.
</what-to-build-rule>

## Acceptance criteria

<acceptance-criteria-rule>
- Each criterion is a single, self-contained pass/fail check, verifiable without reading code or the spec.
- `When {{action}}, then {{observableOutcome}}` or `If {{condition}}, then {{expectedOutcome}}`. Structural checks: locations, references and unchanged behavior.
- Use spec/glossary terms. Functional criteria stay solution agnostic. Structural criteria may name exact paths, namespaces, symbols and project references.
- State exact outcomes.
- One criterion per applicable Business Rule, Edge Case or relevant error. No separate sections.
</acceptance-criteria-rule>

- [ ] Acceptance criteria 1
- [ ] Acceptance criteria 2
- [ ] Acceptance criteria 3

## Requirements addressed

<requirements-addressed-rule>
- One bullet per addressed item: number and verbatim text.
- Omit a subsection if the spec has none of that kind, or none apply to this slice.
</requirements-addressed-rule>

**Functional Requirements:**

- {{number}}. {{verbatimSpecText}}
...

**Business Rule:**

- {{number}}. {{verbatimSpecText}}
...

**Edge cases:**

- {{number}}. {{verbatimSpecText}}
...

## Related Spec Artifacts

<related-spec-artifacts-rule>
- Omit this section when the spec has no artifacts relevant to this slice.
- Bounded excerpt or exact binary location/description, canonical source/anchor and available revision, requirement/criterion relationship.
- Repeat shared pieces in related tasks. Keep readable links and embeds. No invented image excerpts.
- Design sketch artifacts: fence the exact excerpt and name path, artifact and URL. Use with Module map.
</related-spec-artifacts-rule>

- {{artifactPiece}} ([{{sourceAnchor}}]({{canonicalSource}}), {{revision}}): {{requirementOrCriterionRelationship}}

## Module map

<!-- Omit when the parent spec or design has no module map. Include only this task's rows. -->

<details>
<summary>Module map</summary>

<module-map-rule>
- One table per nonempty group: prefactor, production, tests, configuration, deleted, docs. Bold group label with colon.
- Columns: Change (`new`, `modify`, `delete`, `unchanged`), Target path (repository-relative), Sketch (sketch file, `same`, or `—`), Responsibility (one terse sentence).
- Keep the blank line after `<summary>` and before `</details>` so the tables render.
</module-map-rule>

**{{group}}:**

| Change | Target path | Sketch | Responsibility |
|---|---|---|---|
| {{change}} | `{{targetPath}}` | {{sketchFile}} | {{responsibility}} |

</details>

## Implementation Decisions

<implementation-decisions-rule>
- Producer contracts/tasks, compatibility and assumptions. Mark unverified assumptions.
- Use short technical statements and implementation-oriented language.
- Avoid file paths or code snippets except exact structural relocation constraints.
</implementation-decisions-rule>

- {{implementationDecision1}}
- {{implementationDecision2}}

## Merge safety
<!-- @: omit unless the caller supplies merge-safety decisions for stacked delivery -->

<merge-safety-rule>
- State why base stays shippable alone: build and tests pass, behavior unchanged or complete.
- Toggle mechanism, exact name, default and hidden behavior, or `none`.
- Name the task that enables or removes the toggle, or `this task`.
- Add an acceptance criterion and Verify check proving default-off behavior equals pre-change behavior.
</merge-safety-rule>

- **Safe to merge alone because:** {{reason}}
- **Toggle:** {{mechanism}} `{{name}}` default `{{default}}` hides {{hiddenBehavior|or none}}
- **Enabled by:** {{taskRefOrThisTask}}

## Relevant Concepts

<relevant-concepts-rule>
- Mandatory whenever at least one Concept or ADR applies to this slice.
- One self-contained bullet per constraining Concept/ADR. Link optional.
- No specific file paths or code snippets (they become outdated quickly).
</relevant-concepts-rule>

- {{ruleSummaryAsItAppliesToThisSlice}} ([{{conceptTitle}}](docs/concepts/{{kind}}-{{slug}}.md))
- {{ruleSummaryAsItAppliesToThisSlice}} ([{{decisionTitle}}](docs/adr/{{slug}}.md))

If a summary above isn't enough to implement its rule, open the linked record for full detail before implementing.

## Contracts Delta
<!-- Omit this section entirely if this slice touches no API, Database, Resource, or GUI contract. -->

Inline authoritative Contracts producer output verbatim, one block per kind.

## Affected layers & modules

<details>
<summary>Affected layers & modules</summary>

<affected-layers-rule>
- Name touched/relocated layers and constraining Cross-Module Dependency Rules.
- Prefer supplied or verified Concept/ADR. Fall back to structural sections of `ARCHITECTURE.md`.
- For a building block, use architecture Deployables and `docs/building-blocks/{{slug}}.md` layering rules.
</affected-layers-rule>

- {{layerOrModuleName}}: {{crossModuleDependencyRule}}

</details>

## Verify section

List tests to add, update, and run for this task.

- Required. Apply any testing Concept listed above. Include integration/REST automation commands.
- Functional: verify external behavior. Structural: verify paths/references and regression/API coverage; add tests only for gaps.
- Criterion → command/action, prerequisites, expected result and evidence. Name affected modules/prior art. Report gaps, use verified commands only.
- Default to existing API integration tests for API behavior; add focused contract, concurrency, retry, or boundary checks where the API seam cannot adequately expose the risk. For structural work, include deterministic location/reference checks and existing regression tests.

</issue-template>
