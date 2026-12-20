# Plan: `doc-diagram-svg`

Add a sibling to `doc-diagram` that stores one editable `.drawio.svg` per diagram in Git. See the [Atlassian publishing plan](atlassian-drawio-svg.md) for Confluence integration.

## Add the skill

- Create `plugins/wf/skills/doc-diagram-svg/`. Document `/doc-diagram-svg` in the root and WF READMEs.
- Preserve all eight views: System Context, Container, Component, Deployment, Flowchart, Swimlane, Sequence, and Class. Carry over current and delta modes, evidence grounding, step numbering, and stable diagram IDs.
- Preserve the existing `doc-diagram` color styles for each view. Map fills, borders, labels, connector colors, and actor/external distinctions to native Draw.io styles. Check the exported SVG.

## Reuse the official Draw.io skill for Claude

- Copy `xml-essentials.md` and `xml-reference.md` verbatim. Adapt the upstream XML authoring, layout, and CLI guidance for Brain. [Upstream skill](https://github.com/jgraph/drawio-mcp/tree/main/plugins/claude-code/skills/drawio)
- Rewrite `find-shapes.js` as `find_shapes.py`, preserving shape lookup, library filters, and returned styles. Use Python for local helpers.
- Pin the upstream commit, retain the Apache 2.0 license and applicable notices, and mark the Python port as modified.

## Generate and store the SVG

1. Author native Draw.io XML with individually editable shapes, labels, and connectors.
2. Export a temporary `.drawio` file using Draw.io Desktop CLI:

   ```bash
   drawio --export --format svg --embed-diagram \
     --output diagram.drawio.svg diagram.drawio
   ```

3. Validate the embedded model and inspect the rendered layout before replacing the destination. Clean up temporary files and preserve the previous SVG if export or validation fails.
4. Save `<diagram-id>.drawio.svg` and reference it from Markdown with `![Diagram title](./<diagram-id>.drawio.svg)`.

## Verify

- Generate and reopen all eight views. Check editable cells and the original current and delta palettes.
- Reject invalid embedded XML or a missing Draw.io Desktop CLI. Verify Git contains only the editable SVG per diagram.
