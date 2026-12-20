---
name: doc-diagram-svg
description: >-
  Create or revise editable Draw.io SVG architecture, deployment, flowchart,
  swimlane, sequence, and class diagrams. Use when the request names Draw.io,
  diagrams.net, editable SVG, or a .drawio.svg diagram file.
argument-hint: "[diagram type] [current | delta] [scope]"
---

# Document an Editable Diagram

1. **Select the view.** Honor the caller's view or infer it from the table. Ask
   if scope leaves two materially different views. Default to current mode.
   Use delta for changes and show only affected elements and the minimum context.
2. **Draft one page of native cells.** Read the selected view and palette in
   [diagram rules](references/diagrams.md). Ground elements, ownership, and
   connections in source or caller evidence. Read
   [XML essentials](references/xml-essentials.md) for native cells and
   [XML reference](references/xml-reference.md) when using advanced shapes,
   groups, or tables. Use [shape lookup](references/tooling.md#shape-lookup)
   when a library icon is needed.
3. **Export and inspect.** Reuse the kebab-case diagram ID in the filename
   when redrawing. Keep the source `.drawio` in a temporary directory.
   Run the exporter per [tooling](references/tooling.md), inspecting the
   staged SVG for readable labels, flow order, routing, and the original
   palette before replacing the destination. Open it in Draw.io to verify
   individual shapes and connectors can be edited. Store only
   `<diagram-id>.drawio.svg` and reference it from Markdown as
   `![Diagram title](./<diagram-id>.drawio.svg)`.

| View | Select for |
|---|---|
| System Context | One system, actors, external integrations |
| Container | Deployables and dependencies |
| Component | Responsibilities inside one deployable |
| Deployment | Hosting topology and runtime placement |
| Flowchart | Process, branching, or wiring |
| Swimlane | Ownership and handoffs |
| Sequence | Call order, responses, and interactions |
| Class | Types, interfaces, members, and relationships |
