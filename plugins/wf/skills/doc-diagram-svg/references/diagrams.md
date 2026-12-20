# Diagram rules

## Architecture

- **System Context:** show the system as a single unit, its actors, and external
  systems. Current only. For delta, use Container for deployable changes or
  Component for changes within one deployable.
- **Container:** show solution-level deployables and dependencies. Group artifacts
  that ship and run together. Use ownership boundaries and label real dependency
  direction and protocol when relevant.
- **Component:** show one deployable boundary and architecturally meaningful
  responsibilities inside it. Keep method-level details out.
- **Deployment:** group deployed units within the nodes that actually host them.
  Show relevant runtime environments, nesting, and infrastructure relationships.
- In delta mode label behavior changes that the topology cannot show.

## Behavior

- **Flowchart:** show decisions, branching, and flow from start to exit. Use
  top-down unless the caller asks for left-to-right.
- **Swimlane:** use one lane per owner at the same responsibility level. Show
  ownership changes with cross-lane connectors and label meaningful handoffs.
- **Sequence:** use lifelines and editable message connectors in chronological
  order. Show significant returns, activation, and failure branches.
- Flowchart and swimlane: use exactly one start and no cycles. Represent retries
  with a terminal connector labeled with the step they return to. Keep separate
  uses of the same store as separate nodes. Check that endpoints and numbered
  steps progress in the chosen reading direction.
- Number steps in their labels: `1 - Start processing`, `2 - Check policy`,
  `2a.1 - Reject`, `2b.1 - Retry`. Nested branches use `2a.1b.1`; a merge
  resumes main numbering. Number messages in sequence diagrams. Leave
  start/end terminals, lane names, participants, notes, and condition labels
  unnumbered. Keep removed steps numbered in delta diagrams.
- Sequence deltas preserve the base palette and use callouts or the message
  prefixes `NEW:`, `CHANGED:`, and `REMOVED:`.

## Code

- **Class:** show relevant responsibilities, fields, methods, and typed
  relationships. Distinguish inheritance, interface realization, dependency,
  composition, and aggregation by connector style. In delta mode limit the view
  to changed classes, members, and relationships plus necessary context.

## Palette

Use explicit Draw.io cell styles. Set `adaptiveColors="none"` for this palette
and choose a dark page background so labels stay readable in the SVG.

| Elements | Native Draw.io styles |
|---|---|
| Architecture nodes and sequence participants, notes, and activations | `fillColor=#2a2a2a` |
| External architecture nodes | `fillColor=#1a1a1a` |
| Actors in System Context and Container | `strokeColor=#4a5a8a` |
| Flowchart and swimlane nodes, class boxes | `fillColor=#242424` |
| Standard outlines, lifelines, and connectors | `strokeColor=#8b949e` |
| Text, including connector labels | `fontColor=#c9d1d9` |
| Added elements in delta views, except Sequence | `strokeColor=#4a7a5a` |
| Removed elements in delta views, except Sequence | `strokeColor=#8a4a4a` |
| Modified elements and unchanged context | `strokeColor=#8b949e` |
| Class with changed members | `strokeColor=#8b949e;dashed=1;dashPattern=5 5` |

For architecture deltas, apply the same stroke colors to affected relationships.
Use delta marks only for delta views.
