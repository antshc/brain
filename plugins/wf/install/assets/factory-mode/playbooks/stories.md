# Stories

Turn raw requirements, `/design spec` output, or feature design into an approved, ordered list of atomic, testable User stories.

- **Initiative tag** → optional SCREAMING_SNAKE_CASE grouping label.
- **Deployable kind** → owning Deployable prefix, `[FE]` or `[BE]`.
- **Functional slice** → one Deployable's end-to-end behavior, independently testable through observable inputs and outputs. A cross-deployable flow connects slices through contracts.

## Workflow

1. **Normalize input** → retain supplied fields verbatim and derive only missing structure. Identify Features by user-meaningful behavior and Functional slices by Deployable responsibility. Trace each requirement to every implementing slice. Attach applicable rules, edge cases, errors, acceptance criteria, Implementation Decisions, Contracts Delta, tags, IDs, and dependencies to the relevant rows or their source context.
2. **Propose breakdown** → use Proposed Breakdown Format. Give FE and BE separate rows. Propose one or more stories per slice. Split only by distinct testable outcomes, never by technical layer alone. Each story advances exactly one slice. Revise requested rows or metadata and wait for explicit approval of the table before drafting.
3. **Number and link** → number in approved table order. Retain Jira ID and Epic ID or use `TBD`. Use only approved in-batch dependencies, formatted as `(Story {{n}}, {{jiraId; TBD}})`, or `None`.
4. **Draft each body** → *Run `polish` skill: route `story`, write a user story*, exactly once per approved row. Pass the row and applicable source context. Check the route's Completion criteria. Require the `**Title:**` line with the row's optional Initiative tag, Deployable kind, and verbatim Stakeholder requirement in the route's required order.
5. **Assemble list** → emit Output Format. Verify one heading, Jira-sync metadata block, and body per row, with source requirements, rules, edge cases, errors, and criteria traceable. Keep Jira-sync metadata only in the wrapper.

## Proposed Breakdown Format

| Story | Deployable kind | Initiative tag | Feature | Functional slice | Stakeholder requirement | Functional requirements addressed | Business rules | Edge cases and error conditions | Source Acceptance criteria | Jira ID | Epic ID | Depends on |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| {{n}} | {{deployableKind; [FE] or [BE]}} | {{[initiativeTag]; optional, in brackets}} | {{feature}} | {{functionalSlice}} | {{stakeholderRequirement; verbatim}} | {{functionalRequirements; verbatim references or statements}} | {{businessRules; verbatim or None}} | {{edgeCasesAndErrors; verbatim or None}} | {{sourceAcceptanceCriteria; verbatim or None}} | {{jiraId; supplied or TBD}} | {{epicId; supplied or TBD}} | {{dependencies; approved in-batch rows or None}} |

## Output Format

This is the sole composed story-list template. Emit one block per approved row in table order, separated by one blank line. Add no wrapper prose, summary section, or cross-story index.

```text
## Story {{n}} — {{deployableKind; [FE] or [BE]}} {{initiativeTag; optional, in brackets followed by one space}}{{stakeholderRequirement; verbatim Stakeholder requirement}}

**Jira ID:** {{jiraId; supplied or TBD}}
**Epic ID:** {{epicId; supplied or TBD}}
**Blocked by:** {{blockedBy; comma-separated (Story n, Jira ID) entries; use TBD for missing IDs or None for no dependencies}}

{{draftStoryBody; complete output from the row's single **Story** run, beginning with `**Title:**`}}
```
