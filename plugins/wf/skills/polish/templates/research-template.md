# Research template

Place the bottom line first, before any method or evidence. Insert the Bottom line procedure's returned bullets. Fill this structure; omit an empty optional section. Preserve supplied route-specific explanations, evidence tables, diagrams, source coverage and confidence as additional sections before References; never discard material evidence to fit the scaffold.

```markdown
# [Research] {{topic; question or change, with subjects in parentheses}}

## Bottom line

{{bottomLine; insert the Bottom line procedure's returned bullets unchanged}}

## What we did

- **{{subject}}:** {{methodAndResult; what we checked, where (test, staging, production), how (code review, automated test, manual check, cloud command line), and what it showed; 1-5 sentences, plain language}} {{skipped; optional; "Did not check …" for scope left out on purpose}} **{{outcome; Confirmed \| Not confirmed \| Blocked}}**

## Open questions / decisions
<!-- @: optional; questions a person must answer, not tasks -->
- {{question}}

## Remaining work
<!-- @: required; research left to finish, incl. every unproven claim and what would confirm it; ideally none -->
- {{workItem; imperative, one goal; name the concrete target — claim, test, component — with exact names and values (versions, time-outs)}}
- No remaining work. {{conclusion; use only when nothing is left; one sentence on why the research is complete}}

## Next steps
<!-- @: required; ordered next moves after this research: decisions, handoffs, follow-up work -->
1. {{step; imperative; owner or handoff target when known}}

## References
<!-- @: required; link every research outcome page (test report, evidence page, sub-research file) behind a bullet in What we did, then other sources -->
- [{{title; research outcome page or source name}}]({{link; URL, or repo-relative path for local pages}})
```

## Example

- **Export latency.** Checked staging. Production latency **Not confirmed**.

## Related terms

In common industry practice they are different layers, though in this document they overlap.

| Term | Industry meaning | Reader |
|---|---|---|
| Bottom line (BLUF / executive summary) | The conclusion and recommendation, placed first and short | Decision-maker |
| Research outcome / findings / results | What the investigation found, with supporting evidence and detail | Peer or engineer |
| Action items | Concrete tasks, each with an owner, due date, and status | Doers |
| Next steps | The high-level sequence of what happens after the research | Everyone |
