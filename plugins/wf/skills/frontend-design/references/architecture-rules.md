# Architecture rules

Adapt feature-oriented boundaries from Bulletproof React and React's composition model. Use the repository's existing conventions first.

```text
frontend/
  DESIGN.md
  ARCHITECTURE.md
  README.md
  components.json
  src/
    app/
      routes/
      providers/
    features/
      conversations/
        api/
        components/
        hooks/
        types.ts
    components/
      ui/
      layouts/
      ai-elements/
    api/
    lib/
    styles/
    mocks/
  tests/
    e2e/
```

This is a candidate map, not a mandatory directory tree. Generate only modules with current responsibilities.

- App composes routes and providers; features own business UI, behavior and feature-specific contracts; shared UI owns styling and accessibility primitives. Shared modules never import features or app.
- Cross-feature workflows compose through app or a narrow public contract; avoid cyclic feature imports. Export only consumed feature surfaces.
- Keep transport and event mapping behind typed adapters; UI consumes domain-facing data and callbacks. Do not introduce repository/service layers without an actual boundary.
- Keep transient UI state local; URL state for navigable filters and routes; server state in the chosen query/runtime layer. Derive values instead of synchronizing duplicates.
- Choose one owner for conversation/stream state. Use a discriminated event/status model when appropriate; map actual backend events, handle disconnect, cancellation, retry and stale/duplicate events according to its contract.
- Authentication and authorization remain server-authoritative. No AWS credentials, model keys or privileged tool calls in browser code. Render Markdown safely, validate links, protect approval actions against duplicates and show confirmed results only.
- Prefer composition and semantic tokens; avoid large global providers, speculative abstractions and redundant libraries. Follow installed React best-practice guidance when available.
