# Plan: `doc-diagram-svg`

Add a sibling to `doc-diagram` that stores one editable `.drawio.svg` per diagram in Git and publishes a native, editable Draw.io macro in Confluence.

## Part 1 — `doc-diagram-svg`

### Add the skill

- Create `plugins/wf/skills/doc-diagram-svg/`. Document `/doc-diagram-svg` in the root and WF READMEs.
- Preserve all eight views: System Context, Container, Component, Deployment, Flowchart, Swimlane, Sequence, and Class. Carry over current and delta modes, evidence grounding, step numbering, and stable diagram IDs.
- Preserve the existing `doc-diagram` color styles for each view. Map fills, borders, labels, connector colors, and actor/external distinctions to native Draw.io styles. Check the exported SVG.

### Reuse the official Draw.io skill for Claude

- Copy `xml-essentials.md` and `xml-reference.md` verbatim. Adapt the upstream XML authoring, layout, and CLI guidance for Brain. [Upstream skill](https://github.com/jgraph/drawio-mcp/tree/main/plugins/claude-code/skills/drawio)
- Rewrite `find-shapes.js` as `find_shapes.py`, preserving shape lookup, library filters, and returned styles. Use Python for local helpers.
- Pin the upstream commit, retain the Apache 2.0 license and applicable notices, and mark the Python port as modified.

### Generate and store the SVG

1. Author native Draw.io XML with individually editable shapes, labels, and connectors.
2. Export a temporary `.drawio` file using Draw.io Desktop CLI:

   ```bash
   drawio --export --format svg --embed-diagram \
     --output diagram.drawio.svg diagram.drawio
   ```

3. Validate the embedded model and inspect the rendered layout before replacing the destination. Clean up temporary files and preserve the previous SVG if export or validation fails.
4. Save `<diagram-id>.drawio.svg` and reference it from Markdown with `![Diagram title](./<diagram-id>.drawio.svg)`.

### Verify

- Generate and reopen all eight views. Check editable cells and the original current and delta palettes.
- Reject invalid embedded XML or a missing Draw.io Desktop CLI. Verify Git contains only the editable SVG per diagram.

## Part 2 — Atlassian publishing

Use the editable SVG and Markdown reference from Part 1 as the publishing input.

### Publish native Draw.io macros

- In `diagramRenderer: drawio` mode, recognize standalone `.drawio.svg` references. Validate the embedded model and stable ID, and check Draw.io Desktop CLI and the site-specific `drawioExtensionKey` before writing to Confluence.
- Extract the `.drawio` model, render the `.drawio.png` preview with Draw.io Desktop CLI, and reuse the existing custom content and ADF extension pipeline. Use the SVG filename stem as the stable macro ID. Fail if the editable macro cannot be created. [Publish page](../../plugins/wf/skills/atlassian/references/publish-page.md)
- Preserve current diagram publishing. Keep existing Mermaid renderer selection, validation, stable IDs, attachments, fallbacks, and fetch round-trips. Preserve SVG attachment behavior in other modes. Support Mermaid fences and editable SVGs on the same page. Require `mmdc` only when Mermaid fences are present.

### Fetch Confluence edits

- Store the original SVG alongside Confluence's `.drawio` model and `.drawio.png` preview so Fetch page can identify SVG-backed macros.
- Rebuild the local SVG from the current Confluence Draw.io model and restore its Markdown reference. Edits made in Confluence must survive the next publish. [Fetch page](../../plugins/wf/skills/atlassian/references/fetch-page.md)

### Verify

- Publish, fetch, and republish Mermaid-only, SVG-only, and mixed pages. Confirm existing Mermaid behavior and that SVG-only publishing works without `mmdc`.
- Edit a shape and connector in Confluence, fetch, then republish. Confirm both edits survive and the same macro remains editable without duplication.
- Check the macro preview against the original current and delta palettes. Test invalid embedded XML, duplicate IDs, and missing CLI or macro configuration.

**Storage decision:** Git keeps one SVG per diagram. Confluence keeps that SVG for round-trip identification, plus the model and preview required by its macro.
