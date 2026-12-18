# Story

One atomic, testable story for one Functional slice and Deployable. Inputs: optional SCREAMING_SNAKE_CASE Initiative tag, `[FE]` or `[BE]`, Feature, slice, Stakeholder/Functional requirements, rules, edge cases, errors and criteria. Derive missing fields only from supported context. Use `GLOSSARY.md` and `ARCHITECTURE.md` when available.

1. **Render.** Use exact title format. Initiative immediately before Deployable kind. Render supplied Feature and Functional slice verbatim as separate fields immediately after Title; keep supplied requirements verbatim. Return source conflicts separately.
2. **Criteria.** One observable QA check per source obligation, including rules, edges and errors. Use `{{outcome}} when {{condition}}` or `If {{condition}}, {{outcome}}`. Apply Requirements to authored title, requirements and criteria. Checks imply a concrete change in this slice.
3. **Concision.** PO reads in under a minute. State each fact once. Fewest requirements and criteria that cover scope. One sentence per criterion, about 20 words max. Merge shared outcomes and remove mirror/redundant checks. Lead with behavior or entity, then actor/access/condition. Example: `Starting or stopping a Failover Test requires test-failover access.` Keep decisions/background only when they affect implementation or QA beyond criteria.
4. **Contracts.** Inline authoritative producer deltas for changed kinds in Technical notes. Follow optional appendix rules.
5. **Update.** Preserve unaffected content, sources and existing decisions. Fill missing fields or authorized changes only.

Return one template body without wrapper. `**Title:**` is tracker summary; body starts below.
