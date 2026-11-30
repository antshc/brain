# Record Building Block

Record **one building block** — its responsibility, dependencies, interfaces, source layout, Concepts, and ADRs.

Inputs: `{{buildingBlockName}}`, `{{mermaidComponentName}}`, `{{summary}}` (purpose, responsibility, references to other resources; ≤ 500 characters with `Location:` when linked, ≤ 1000 unlinked), `{{location}}` (`workspace/<repo>[/subpath]` or an absolute path, plus its `origin` URL), `{{grillingContext}}`, `{{domainGlossary}}`.

No approval gate — record a building block as soon as it's identified.

## Sync the Deployables row — always

1. Apply **Generate trigger condition** for `{{triggerCondition}}`.
2. Use its **Ensure section exists** for the `Deployables` table under `Building blocks`.
3. Use its **Sync index row** with `{{rowAction}}` (`add`, `supersede`, `retire`) and `{{rowMetadata}}` = `{{buildingBlockName}}`, `{{mermaidComponentName}}`, and the `Summary` cell `{{summary}} Location:`{{location}}`— {{originUrl}} <!-- Trigger: {{triggerCondition}} -->`, plus a link to the full doc — the harness record below, or the repository's own documentation when it documents this block itself (no harness record in that case). Never edit the table directly.

## Write the full doc — unless the repository documents itself or the row suffices

In a simple project the Deployables row may stay unlinked while its Summary covers the block; write the record when content outgrows the row. Otherwise write `docs/building-blocks/{{slug}}.md` from `BUILDING-BLOCK-FORMAT.md` already selected and loaded by the router — one record per Deployable — unless `{{location}}`'s own repository already documents this block; in that case the Deployables row links to that doc instead, and this record is not written. Create `docs/building-blocks/` on the first such doc; do nothing if it exists.

Add the **Flow view** when the block's lifecycle or process is the point — e.g. a transient VM's/container's/sandbox's create → attach → run → detach → delete, a batch job's or pipeline's stages, a multi-step handoff — since a static C4 view shows it poorly. *Load and follow the `doc-diagram` skill to create Mermaid flowchart, swimlane, or sequence diagrams*.

## Redraw the system context — on add, supersede, or retire

*Load and follow the `doc-diagram` skill to create Mermaid architecture diagrams to show system structure in Mermaid System Context and Container diagrams* to redraw `docs/building-blocks/system-context.md`'s `C4Context` and solution-level `C4Container` diagrams whenever a Deployable is added, superseded, or retired. Apply **Ensure section exists** for `Context` linking `docs/building-blocks/system-context.md`.
