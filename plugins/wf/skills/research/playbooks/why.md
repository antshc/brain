# Why

Find historical rationale in authors' records, not inferred intent from implementation.

## Workflow

1. Anchor: spawn one `why` agent through the shared recipe using Source control. Collect target files/lines, symbols, introduction and later commits, PRs/discussion and linked work-item IDs. Start with supplied PR/commit. Anchor depth (code, commit and PR context only) → return anchor and stop; full depth default.
2. Investigate: one `why` agent per triggered source; parallelize independent sources. Pass anchor, source-specific instructions and scoped question. Evaluate Additional leads until all triggered sources return evidence or blockers.
3. For Jira/Confluence, *Use `preflight-atlassian` skill: resolve credentialed launcher and site* once. Missing launcher/site/token → inaccessible with prerequisite; no credential inspection, login or identity switching.
4. Synthesize evidence preserving confidence, quotes and contradictions; deciding gap → bounded follow-up in owning source. Deliver report.

| Source | Trigger |
|---|---|
| Source control | Always |
| Jira | Linked key/URL or work-item question |
| Confluence | Linked page or design/ADR/HLD question |

## Investigator brief

Question, Frame, anchor (files, symbols, commits, PRs, work items), assigned source, task and relevant source instructions. One source per worker; cross-source references become Additional leads.

Read deciding records including comments, revisions and follow-ups. Record searches (including empty), quotations with precise location, author/date, dates and later superseding decisions. Distinguish access denial, search errors, truncation and empty results. Keep conflicting evidence together. A diff shows mechanics, not motivation.

| Confidence | Meaning |
|---|---|
| Direct | Author explicitly states rationale |
| Supported | Multiple indirect sources converge |
| Inferred | Evidence-based reasoning; show chain, hedge |
| Speculative | Plausible but weak evidence |
| Unknown | Searched without answer |

Return inline: source, searches, tiered findings (quote, citation, author/date, relevance, alternative readings), contradictions, gaps and Additional leads.

## Source control

*Use `git` skill: trace file and line history.* Follow renames, text search, blame to introduction, co-changes and named work items. *Use `github` skill: read pull requests and review threads.* Inspect relevant comments, TODOs, ADRs, motivating test cases and release notes; for defensive code look for incident fixes, reversions and reapplications.

## Jira and Confluence

*Use `atlassian` skill: search and read work records* with supplied launcher/site. Start from known links/IDs; vary searches using PRs, symbols, feature and domain terms.

- Jira: work items, parents, linked items, comment and change history; cite key/URL and decision location.
- Confluence: designs, ADRs/HLDs, alternatives, revision and comment history; cite page/section and motivation.

## Report

Question; code in question; Direct/Supported findings; Inferred findings and competing hypotheses; unknowns; source coverage (including not searched, empty and inaccessible; reasons; note Slack, observability, error tracking and analytics as not searched); confidence summary. When preceding a change include Preserve / Change / Avoid / Risk constraints.
