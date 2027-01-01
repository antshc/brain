# Flowchart Template

Official Mermaid flowchart syntax: https://mermaid.ai/open-source/syntax/flowchart.html

## Drawing rules

- Use Mermaid `flowchart` for a process flow, decision path, or component wiring.
- Show decision-relevant nodes and edges, not a full system topology.
- Use a swimlane diagram instead when ownership of steps matters.
- Use a sequence diagram instead when message order between participants matters.
- Ground current-state nodes and relationships in repository/code evidence. Do not invent behavior.
- Show only elements relevant to the requested scope.
- Prefer readable flow over exhaustive detail.
- Standardize on the shape vocabulary below. Avoid exotic Mermaid shapes unless the user explicitly asks for them.

## Standard node vocabulary

- `id(["Start"])` / `id(["End"])` — process start or end.
- `id["Process"]` — process/action/activity.
- `id{"Decision?"}` — decision with explicit branches.
- `id[["Subprocess"]]` — subprocess whose internal flow is intentionally hidden at this level.
- `id[("Data store")]` — persistent data store/repository/database.
- `id[/"Input / Output"/]` — input or output entering/leaving the process.

Use short, stable node IDs and descriptive labels. Never use `click` as a node ID; it is a reserved Mermaid interaction keyword.

## Step numbering

Apply `SKILL.md` Step numbering and Layout order. Prefix every process, decision, subprocess, data store, and I/O node label: `id["3a.1 - Reject order"]`, `id{"3 - Valid?"}`. Start/End and loop-back connector nodes stay unnumbered.

## Subprocess rules

- Use a **Process** when the step is fully represented in the current diagram.
- Use a **Subprocess** when the step has a meaningful child flow that is intentionally hidden to keep the parent diagram at one abstraction level.
- Do not use a subprocess merely because implementation spans multiple methods, classes, or files.
- If subprocess internals are relevant, create a separate diagram named after the subprocess and expand only that child flow there.
- Keep the subprocess label stable between parent and child diagrams so the drill-down relationship is obvious.

## Grouping

- Do not group a `TD` flowchart with `subgraph`. Steps or nodes grouped by owner, location or module → use a Swimlane Diagram, one lane per group.

## Relationships

- `-->` — normal directed flow, connecting steps inside one process.
- `-- text -->` — directed flow with a condition or handoff label.
- `-.text.->` — deprecated, exceptional, or non-primary path, and a separately initiated follow-up step; label it with the initiating actor.
- Keep independently triggered processes joined by a dotted, actor-labelled edge — a solid edge between them claims automatic execution that nothing performs.
- Show an enabling or blocking state as its own node wherever it gates another process.
- Relationship direction must match the actual process or data-flow direction.
- Label decisions and non-obvious handoffs with meaningful text.
- Define any non-obvious edge notation in one sentence below the diagram.
- Open the diagram with `flowchart {{orientation}}` — `TD` unless the caller named `LR`, which suits a wide pipeline.

## Current-mode styling

Use the repo dark palette.

```text
lineColor: #8b949e
fill: #242424
stroke: #8b949e
text: #c9d1d9
```

Keep this initialization and default class definition in current mode:

```mermaid
%%{init: {'themeVariables': {'lineColor': '#8b949e'}}}%%
classDef default fill:#242424,stroke:#8b949e,color:#c9d1d9,stroke-width:1px
```

## Delta-mode styling

Apply only when `SKILL.md` selects **delta mode**.

- Added node: `:::added` with `classDef added stroke:#4a7a5a,stroke-width:1px`.
- Removed node: `:::removed` with `classDef removed stroke:#8a4a4a,stroke-width:1px`.
- There is no class-diagram-style `memberChanged` equivalent. For a materially changed node, either style it as added when the replacement is what matters, or leave it base-styled and describe the change in prose.
- Show changed nodes/edges plus the minimum unchanged context needed to connect them.
- Omit unchanged nodes not needed to understand the delta.
- Do not apply delta styling in current mode.

## Mermaid constraints and gotchas

- A `subgraph` can group existing nodes and can itself be an edge target.
- Mermaid parsing can report a reserved-ID error on a later edge instead of the offending node declaration; avoid `click` as an ID.
- Keep the caller's `{{orientation}}`; pick on readability only when the caller named none.
- Delete unused placeholders and example nodes from the final diagram.

## Output template

Replace all placeholders with real behavior. Add or remove nodes and relationships to match the actual scope.

```mermaid
%%{init: {'themeVariables': {'lineColor': '#8b949e'}}}%%
%% diagram-id: {{diagramId}}
flowchart {{orientation}}
    start(["Start"])
    input[/"1 - {{input}}"/]
    process["2 - {{process}}"]
    decision{"3 - {{decision}}?"}
    subprocess[["4 - {{subprocess}}"]]
    store[("5 - {{dataStore}}")]
    output[/"6 - {{output}}"/]
    branchStep["3a.1 - {{branchStep}}"]
    endNode(["End"])

    start --> input --> process --> decision
    decision -- {{yesOutcome}} --> subprocess --> store --> output --> endNode
    decision -- {{noOutcome}} --> branchStep --> endNode

    classDef default fill:#242424,stroke:#8b949e,color:#c9d1d9,stroke-width:1px
```
