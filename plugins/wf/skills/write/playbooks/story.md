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
2. **Derive criteria.** Write single, self-contained pass/fail checks, verifiable without reading code. Use `{{outcome}} when {{condition}}` for behaviors; `If {{condition}}, {{outcome}}` for invariants and edge cases. Write criteria only for obligations the source states or directly implies; fold rules, edge cases and errors into criteria without separate sections. Done when each source obligation maps to exactly one observable criterion.
3. **Compress.** Apply Concision. Done when no obligation is stated twice across Requirements, criteria and Technical notes.
4. **Normalize.** Apply requirements rules to authored Title, Requirements and criteria. Preserve supplied Feature, Functional slice, Stakeholder requirement and Functional requirements verbatim; report source conflicts separately. Done when each criterion implies concrete code changes, belongs to the slice and can be tested by QA.
5. **Contracts.** For changed contracts, invoke the router's Contracts producer per touched kind; put its output in Technical notes. Done when every changed kind passes its producer's completion criteria.

## Concision

Write for a PO reading in under a minute: minimal text, plain words, one fact once.

- **Requirements:** what must change, 1–3 bullets unless source supplies more; never restated by criteria.
- **Criteria:** proof the change works, typically 3–6, each one sentence under ~20 words. One distinct obligation per criterion; merge criteria sharing subject and outcome (e.g. one "cannot create, update or delete X, Y, Z" instead of one per verb or entity).
- Drop criteria that are paraphrases, positive/negative mirrors, or consequences of another criterion.
- Name the actor once, in the Title or first requirement. Start every other bullet with the behavior or outcome, without a subject prefix (`The system`, `The service`, `The <actor>`).
- **Implementation Decisions:** only decisions the criteria do not already imply; never restate requirements.
- No filler, rationale or background unless it changes what QA tests.

## Update behavior

Preserve unaffected content, source wording and existing decisions. Derive only missing fields or authorized changes; return unresolved source conflicts.

## Completion criteria

- Title uses the exact template format; optional Initiative tag immediately precedes Deployable kind.
- One slice and one owning Deployable; every addressed requirement appears.
- Every criterion is observable, exact and covers its source obligations; no leaked implementation remains outside protected source text.
- Concision holds: no obligation repeated across sections; no paraphrased or mirrored criteria; no repeated subject prefixes.
- Technical appendices follow template conditions; required contract deltas are complete.

## Output

Return one template body without wrapper prose. Report source conflicts to the caller separately.
