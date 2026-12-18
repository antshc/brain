# Story

## Purpose

Draft one atomic, testable user story advancing one Functional slice owned by one Deployable.

## Inputs

Optional Initiative tag; required Deployable kind (`[FE]` or `[BE]`), Feature, Functional slice, Stakeholder requirement, addressed Functional requirements, Business rules, Edge cases, error conditions and Acceptance criteria. Derive omitted fields from the standalone requirement in context; preserve supplied source fields verbatim. Use `GLOSSARY.md` and `ARCHITECTURE.md` when available.

An Initiative tag is SCREAMING_SNAKE_CASE. A Functional slice is one deployable-local end-to-end behavior.

## Required resources

Read the router's Story template and local requirements resources. For `normalize`, apply Requirements rules and return without full-template rendering.

## Workflow

1. **Assemble.** Render the Title and addressed requirements from the template; keep scope within one slice. Done when required fields and verbatim sources are accounted for.
2. **Derive criteria.** Write pass/fail checks QA can verify without reading code: `{{outcome}} when {{condition}}` or `If {{condition}}, {{outcome}}`. Cover only obligations the source states or directly implies; fold rules, edge cases and errors into criteria. Done when each obligation maps to exactly one criterion.
3. **Compress.** Apply Concision. Done when every Concision rule holds.
4. **Normalize.** Apply requirements rules to authored Title, Requirements and criteria. Preserve supplied Feature, Functional slice, Stakeholder requirement and Functional requirements verbatim; report source conflicts separately. Done when each criterion implies concrete code changes, belongs to the slice and can be tested by QA.
5. **Contracts.** For changed contracts, invoke the router's Contracts producer per touched kind; put its output in Technical notes. Done when every changed kind passes its producer's completion criteria.

## Concision

Write for a PO reading in under a minute: plain words, each fact once.

- **Requirements:** fewest bullets stating what must change.
- **Criteria:** fewest that cover every obligation, one sentence each, under ~20 words, never restating Requirements. Merge criteria sharing subject and outcome (`cannot create, update or delete X, Y, Z`); drop paraphrases, positive/negative mirrors and consequences of another criterion.
- **Lead with what varies.** Each criterion stays self-contained and opens with the behavior or entity under test; the actor, access or condition follows. Never open bullets with a shared phrase (`The system`, `The service`, `Only users with`, `Users can`). Example: `Starting or stopping a Failover Test requires test-failover access.` not `Only users with test-failover access can start or stop a Failover Test.`
- **Implementation Decisions:** only decisions the criteria do not imply.
- No filler, rationale or background unless it changes what QA tests.

## Update behavior

Preserve unaffected content, source wording and existing decisions. Derive only missing fields or authorized changes; return unresolved source conflicts.

## Completion criteria

- Title uses the exact template format; optional Initiative tag immediately precedes Deployable kind.
- One slice and one owning Deployable; every addressed requirement appears.
- Every criterion is observable, exact and covers its source obligations; no leaked implementation remains outside protected source text.
- Concision holds: no repeated fact, mirrored criterion or shared opening phrase.
- Technical appendices follow template conditions; required contract deltas are complete.

## Output

Return one template body without wrapper prose. The `**Title:**` line is the work item summary; publishers send only the lines below it as the description. Report source conflicts to the caller separately.
