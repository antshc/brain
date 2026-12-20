# Human view

Synthesize explanation and applicable visuals, preserving route-specific confidence, constraints and evidence. *Use `polish` skill: write research report* (route `research`) with question, draft, sources, methods, environment, confidence, gaps, next steps and destination. Render included Mermaid diagrams. Save by default; explicit inline request → return the report inline.

## How explanation

Lead with Answer, then How it works from trigger to outcome, introducing domain terms where needed. Integrate behavior, handoffs, persistence, provider selection, failure and package evidence at the deciding step. Add locations, edge cases, runtime observations and unknowns only when useful. Write for a senior engineer new to the area, not as annotated source.

Cite each material claim with filename links and visible line ranges, e.g. `[orders.py](../../src/orders.py#L42):L42-54`; inline uses absolute links; permalinks pin revision. Resolve relative links from report location.

Choose prose/table when clearer; diagram only if it improves explanation. *Use `doc-diagram` skill: create architecture or behavior diagram.* Ownership/topology → container or swimlane; cross-deployable flow → swimlane with one lane per deployable and labeled contracts; temporal ordering → sequence; selection/failure → flowchart; data shape → table/class. Show confirmed edges and labeled gaps.

## Saved reports

One Markdown file per independent question; combine only on request. Default: `<session>/files/research/<question-slug>.md`, fallback `<repository root>/tmp/research/<question-slug>.md`. Explicit destination wins; relative to requester repository, folder gets question slug. Return report links only with route and complete/partial/blocked status and gap/blocker for incomplete reports; read reports in full before using findings.
