# Plan: Publish editable Draw.io SVGs to Confluence

Use the editable SVG and Markdown reference from the [doc-diagram-svg plan](doc-diagram-svg.md) to publish a native, editable Draw.io macro in Confluence.

## Publish native Draw.io macros

- In `diagramRenderer: drawio` mode, recognize standalone `.drawio.svg` references. Validate the embedded model and stable ID, and check Draw.io Desktop CLI and the site-specific `drawioExtensionKey` before writing to Confluence.
- Extract the `.drawio` model, render the `.drawio.png` preview with Draw.io Desktop CLI, and reuse the existing custom content and ADF extension pipeline. Use the SVG filename stem as the stable macro ID. Fail if the editable macro cannot be created. [Publish page](../../plugins/wf/skills/atlassian/references/publish-page.md)
- Preserve current diagram publishing. Keep existing Mermaid renderer selection, validation, stable IDs, attachments, fallbacks, and fetch round-trips. Preserve SVG attachment behavior in other modes. Support Mermaid fences and editable SVGs on the same page. Require `mmdc` only when Mermaid fences are present.

## Fetch Confluence edits

- Store the original SVG alongside Confluence's `.drawio` model and `.drawio.png` preview so Fetch page can identify SVG-backed macros.
- Rebuild the local SVG from the current Confluence Draw.io model and restore its Markdown reference. Edits made in Confluence must survive the next publish. [Fetch page](../../plugins/wf/skills/atlassian/references/fetch-page.md)

## Verify

- Publish, fetch, and republish Mermaid-only, SVG-only, and mixed pages. Confirm existing Mermaid behavior and that SVG-only publishing works without `mmdc`.
- Edit a shape and connector in Confluence, fetch, then republish. Confirm both edits survive and the same macro remains editable without duplication.
- Check the macro preview against the original current and delta palettes. Test invalid embedded XML, duplicate IDs, and missing CLI or macro configuration.

**Storage decision:** Git keeps one SVG per diagram. Confluence keeps that SVG for round-trip identification, plus the model and preview required by its macro.
