# Design skill

One discoverable entry point for code architecture, decision interviews, high-level designs, specifications and tasks.

## Flows

### Architecture first

Best fit for a user story or task with clear requirements and no unresolved product or domain questions. Example: implement a functional slice from controller through application logic to the database, with behavior and contracts already defined.

```mermaid
%% diagram-id: design-architecture-to-implementation-flow
flowchart TD
    start(["Architecture first"])
    sketchSkill[["1 - /sketch"]]
    spec[["2 - /design spec"]]
    implement[["3 - /swarm"]]
    finish(["Implementation and draft PR"])

    start --> sketchSkill
    sketchSkill -. "Checkpoint" .-> spec
    spec -. "User requests implementation from spec URL" .-> implement
    implement --> finish

    classDef default fill:#242424,stroke:#8b949e,color:#c9d1d9,stroke-width:1px
```

### Interview first

```mermaid
%% diagram-id: design-interview-to-implementation-flow
flowchart TD
    start(["Interview first"])
    grill[["1 - /design grill"]]
    sketchChoice{"2 - Code sketch needed?"}
    sketch[["2a.1 - /sketch"]]
    spec[["3 - /design spec"]]
    ticketChoice{"4 - Create tasks first?"}
    tickets[["4a.1 - /design tasks"]]
    implement[["5 - /swarm"]]
    finish(["Implementation and draft PR"])

    start --> grill
    grill -. "User chooses next route" .-> sketchChoice
    sketchChoice -. "Yes; user requests sketch" .-> sketch
    sketch -. "User requests spec from accepted sketch" .-> spec
    spec -. "User chooses implementation handoff" .-> ticketChoice
    ticketChoice -. "Yes; user requests tasks" .-> tickets
    tickets -. "User requests implementation" .-> implement
    implement --> finish
    sketchChoice -. "No; user requests spec from decisions" .-> spec
    ticketChoice -. "No; user requests implementation" .-> implement

    classDef default fill:#242424,stroke:#8b949e,color:#c9d1d9,stroke-width:1px
```

Sketch and Tasks are optional. Task publication follows approval of the breakdown. Implement (`/swarm`) receives the spec URL and breaks it down locally; published tasks are for human or tracker-driven work.

For tracked, multi-session discovery use the standalone Wayfinder skill (`/wayfinder hld`).

## Routes

| Request | Route | Outcome |
|---|---|---|
| `/design hld` | `hld` | Authoritative high-level feature design, synthesized or merged in `docs/ongoing/` |
| `/design grill` / `/design spec` / `/design tasks` | Corresponding route | Decisions, spec or approved task breakdown |
| `/design publish-hld` | `publish-hld` | Confluence HLD page only; evidence remains local |
| `/design review` | `review` | Design-gap assessment |

Spec accepts a `synthesis/{sketch/,module-map.md,rationale.md}` package from the [`sketch` skill](../sketch/SKILL.md).

See [Skill router](SKILL.md). Code-shape orchestration lives in [Sketch](../sketch/SKILL.md); `design hld` owns authoritative feature-design documents.

Use `/prototype` for a runnable artifact the user approves and `/challenge <scope>` for reproduced findings on risks and unknowns. Use Challenge for standalone design risk verification; Wayfinder owns its own discovery queue.

## Artifact authoring ownership

Design prepares decisions and evidence; `polish` owns Spec/HLD templates and rendering. The `spec` and `hld` routes invoke the corresponding authoring routes. Tasks writes its own issue bodies. Wayfinder invokes the HLD route for its living design and owns map approvals, worktrees and integration. Design retains standalone risk verification and publication.
