# Why

Investigate the historical reason for a change, constraint or workaround. The code shows what happened; authors' records establish why.

## Investigation

Spawn a `why` agent through the shared recipe to anchor the question in files, symbols, introduction and later commits, PR discussion and linked work-item IDs. Start from any supplied PR or commit. Anchor depth (code, commit and PR context only) → return anchor; otherwise investigate history and triggered sources.

| Source | When |
|---|---|
| Git | Always |
| GitHub | Related PRs/issues |
| Jira | Linked key/URL or work-item question |
| Confluence | Linked page or design/ADR/HLD question |

Select tools and skills from source and context. Resolve Jira/Confluence access before dispatch; pass site and access context to workers. Missing access → report the prerequisite and continue other sources. Delegate independent sources in parallel; follow cross-source leads with the owning investigator.

## Worker brief

Investigate the question with supplied Frame, anchor and assigned source. Follow introductions, renames, blame, co-changes, linked records, comments, discussions, revisions and superseding decisions. Search by IDs, symbols and domain terms. For defensive changes, check incident fixes and reversions. Quote deciding statements with precise location, author and date; record empty searches, inaccessible sources, contradictions and additional leads.

Classify findings: Direct (author states rationale), Supported (convergent indirect evidence), Inferred (reasoned and hedged), Speculative (weak evidence), Unknown (no answer in checked sources).

Return inline: cited rationale, confidence, searches, competing explanations and gaps. Router synthesizes without strengthening confidence; report source coverage and unsearched sources, plus Preserve / Change / Avoid / Risk constraints when preceding a change. Apply Delivery.
