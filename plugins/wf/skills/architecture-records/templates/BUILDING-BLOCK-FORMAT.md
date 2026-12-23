# {{buildingBlockName}}

<!-- Purpose/Responsibility: 1-3 sentences on what the building block is (container/process name, deployment type — e.g. feature module vs. independent service) and its core responsibility. -->

## Dependencies

<!-- Other Deployables or Shared dependencies this block calls or is called by, and the direction of each. -->

## Interfaces

**Optional:** {{contractSurfaceDescription}}. {{contractDocLink}} <!-- agent to fill in during design -->

## Tweaks/Configuration

**Optional:** {{tweaksDescription}}. {{tweaksDocLink}} <!-- agent to fill in during design -->

## Persisted data

**Optional:** {{persistedDataDescription}}. {{persistedDataDocLinks}} <!-- agent to fill in during design -->

## Source-folder structure

<!-- A tree of the building block's source folders with a one-line description per folder, paths relative to this block's `Location:` in its Deployables Summary. -->

### Layers (`{{location}}/` folder)

**Optional:** <!-- One subsection per layer when a single tree isn't enough; the number of layers varies (e.g. main application layer, platform integration layer, core layer). -->

## Container view

<!-- C4Container diagram scoped to this Deployable's internal containers. -->

## Component view

**Optional:** <!-- C4Component diagram, only when a Container view isn't enough to navigate the block. -->

## Flow view

**Optional:** <!-- Include only when the block's essential behavior is a lifecycle or process (transient resource, job, multi-step handoff) that a Container or Component view cannot show. *Use `doc-diagram` skill: create Mermaid flowchart, swimlane, or sequence diagrams*, using Flowchart, orientation `LR`, the Container view's component names, current mode, one diagram per block. Omit for long-running services whose structure the Container view already explains. -->

## Concepts

<!-- `Concept | Summary` index table, rows recorded through this skill's concept-record procedure — this block's own Crosscutting Concepts. Same row shape as ARCHITECTURE.md: human Summary plus trailing model-only `<!-- Trigger: …. Default: … -->` comment. -->

<!-- rows: 0 -->

| Concept | Summary |
|---------|---------|

## Architecture Decision Records

<!-- `Decision | Summary` index table, rows recorded through this skill's adr procedure — ADRs applying to this block only. Same row shape as ARCHITECTURE.md. An unlinked row (plain Decision title, no record) carries context, decision and rationale in 1-3 sentences, including scope, optional considered options and references. Keep technical details in their owning architecture documents. -->

<!-- rows: 0 -->

| Decision | Summary |
|----------|---------|

## Key features

**Optional:** <!-- 1-N bullet items, each a short named feature/capability with a one-line description. -->
