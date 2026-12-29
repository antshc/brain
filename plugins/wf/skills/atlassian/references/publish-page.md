# Publish page

Read [Conversion guards](conversion-guards.md) for lint policy, fidelity checks, supported exceptions, and read-back manifests.

Publish local Markdown to a Confluence page in one command: extract → convert → attach → substitute → publish, always over REST. `<atl> confluence content create|update` with a Markdown body (the default) runs this pipeline (`publish-page run`): only `atl.py`'s Markdown → ADF conversion carries `<details>`, panels, status, TOC, wide tables, inline-comment anchors, and diagrams intact.

## Contents

- Prerequisites
- Inputs
- Steps
- Edit a fetched page
- Table widths
- Inline comments
- Diagram renderer
- Diagram ids
- Rules
- Degraded mode
- Other subcommands
- Completion criteria

## Prerequisites

- Diagram present → **MUST** have `mmdc` on PATH: `npm install -g @mermaid-js/mermaid-cli`; verify `mmdc --version`. Headless Chrome libs (Ubuntu 24.04; older releases drop `t64`): `sudo apt-get update && sudo apt-get install -y libnspr4 libnss3 libatk1.0-0t64 libatk-bridge2.0-0t64 libcups2t64 libdrm2 libxkbcommon0 libxcomposite1 libxdamage1 libxfixes3 libxrandr2 libgbm1 libasound2t64`. Diagram-free source → no `mmdc`.
- **MUST NOT** print, log, quote, or publish `site`, `email`, `apiToken` in page content, tool args, or output. `run` reads `.atlassian.json.user` itself; never pass credentials as CLI args.

## Inputs

- **mdPath** — required; local Markdown path.
- **pageId** — optional; update that page instead of creating.
- **spaceId** — optional; numeric Confluence space id, resolved in Step 1.
- **parentId** — optional `--parent-id` for `run`; create directly under that page in the resolved space. Update verifies the existing parent before writing; a mismatch blocks rather than moving the page.
- **title** — optional; defaults to the first `#` heading. Update writes the title too → a differing heading **renames** the page; pass the existing title to keep it. A leading level-1 heading is never published in the body; Confluence shows the title itself (Fetch page re-adds `# <title>`).

## Steps

**1 — Resolve target.** `pageId` → update, `--page-id`. Else create, `--space-id` from the first hit: supplied `spaceId` → Preflight `defaultSpaceId` (report) → `<atl> confluence space list --limit <limit>`: one → use, report; several → ask, never choose silently. Space key instead of numeric id (e.g. `ZIC`, `~<accountId>`) → `<atl> confluence space list --keys <key> -o json --output-file space.json` → `data[0].id`; REST v2 create rejects keys.

**2 — Run.**

```bash
<atl> confluence content create --content-type page --space-id <spaceId> [--parent-id <parentId>] [--title "<title>"] --body-file <mdPath> --ack-body-formats -y
<atl> confluence content update <pageId> --body-file <mdPath> [--title "<title>"] [--parent-id <parentId>]
<atl> publish-page run --md-path <mdPath> --page-id <pageId> --title "<title>" --verify
```

Use `--body-file`, so relative image paths resolve and the manifest survives for Step 3. **MUST NOT** pass `--format html` or `--edits*`; they bypass the pipeline. `--snapshot-token`, `--ack-body-formats`, and `-y` are accepted and ignored; `--draft`, `--content-width`, `--minor-edit`, `--version-message` → exit 2. `--assets-dir` is passed on; `--out` or `--mermaid-bg` need the underlying `<atl> publish-page run --md-path <mdPath> (--page-id <pageId> | --space-id <spaceId>) ...`.

Pipeline: strip `<!-- adf:ignore:start/end -->` spans; replace ```` ```mermaid ```` fences and standalone local image/file refs (as Fetch page writes them) with markers; convert Markdown to ADF; then:

- Diagrams/local attachments → ensure page (placeholder when creating), render, reuse unchanged fetched uploads by `fileId` + content hash, upload changed/new files, substitute markers at any depth (image → `mediaSingle`; other file → `mediaGroup`), publish.
- Local uploads persist `{pageId, files:{filename:{fileId,sha256}}}` under `<assetsDir>/upload-state.json`. A retry on the same page reuses matching bytes instead of adding another version.
- Neither → publish the converted ADF directly.

Exits non-zero naming the cause on: missing `cloudId`/`email`/`apiToken`; unresolved `adf:error` tag from a fetch (see [Conversion errors](conversion-guards.md#conversion-errors)); missing `mmdc` (diagram path) or `drawio` (`drawio` mode); unsupported/unusable `diagramRenderer`; missing `drawioExtensionKey`; duplicate `%% diagram-id`; leftover marker after substitution. All but the last fail before any page is touched. Fix and re-run; do not work around. A create that fails after the placeholder page exists names the new page id in the error → re-run with `--page-id <id>`, never a second create.

Outputs default to `<mdPath>.tmp/` (e.g. `docs/design.md.tmp/final-adf.json`); override with `--assets-dir`, `--out`.

Stdout JSON:

- `{"method":"rest","pageId":...,"title":...,"sizeBytes":...,"diagrams":N,"attachments":N,"uploadedAttachments":N,"reusedAttachments":N,"renderer":...,"adfPath":...}` → published. `attachments` counts referenced files; `uploadedAttachments` and `reusedAttachments` distinguish new uploads from reused file IDs.
- `tableWidthWarnings` (when present): the same width-preservation warnings printed on stderr. Report them; they can mean default widths or normalized sparse widths.
- Update only, comment guard keys (see Inline comments): `orphanedComments` `[{id,markerRef,selection}]`, `orphanNoticeCommentId`, `unknownCommentIds`, `partialCommentRemovals` `[{id,before,after}]`, `commentGuard` (`failed (<category>)`, `notice failed (<category>)`).

**3 — Verify.** With `--parent-id`, creation checks the parent belongs to the space and reads back the new page parent; update checks its existing parent before writing. Success includes `parentId`; post-create verification failure returns the created ID for recovery. Recheck hierarchy through Atlassian metadata when publishing a page collection.

`run --verify` performs this step automatically after an update. It derives the expected comment-anchor count from the source and reads `manifestPath`; `--verify-dir` defaults to `<assets-dir>/verify`. A failed verification leaves all artifacts and exits non-zero.

Re-fetch into a separate dir and assert:

```bash
<atl> publish-page verify --page-id <pageId> --expect-anchors <n> [--present <file>] [--absent <file>] --verify-dir <workingDir>/verify
```

`<n>` = expected `adf:comment id` span count in the published Markdown; `--present`/`--absent` = one phrase per line (edited / removed phrases). Prints each check `PASS|FAIL <name>`; exit 1 = failed check, 2 = re-fetch failed. Deletes nothing.

**4 — Report** page URL; for regular images, verify the expected `media` file ID is embedded at the intended location; for diagrams, verify the expected renderer shape and attachment set. Report uploaded/reused attachment counts plus `orphanedComments`, `unknownCommentIds`, and `partialCommentRemovals`.

## Edit a fetched page

Ordinary edits of an existing page without thread replies. Review-thread replies belong to the Address page comments tactic; never switch to it from here.

1. Fetch with the **Fetch page** tactic into `tmp/<pageId>/page.md`; copy it to `tmp/<pageId>/original.md`. Done when both exist.
2. Edit `page.md`. Text kept → keep its `adf:comment` span and id unchanged; the span moves with the text. Text removed on purpose → delete the span with it. Ambiguous intent → ask once, batched, before editing.
3. Compare anchors offline: `python3 <skillDir>/scripts/atl.py publish-page check-anchors --original tmp/<pageId>/original.md --md-path tmp/<pageId>/page.md` → `{"sharedIds","kept","removed","partialCommentRemovals"}`. Exit 1 → a shared id keeps only some spans: keep all spans for that id or remove all, then re-run. Done when exit 0 and `removed` lists only intended detachments.
4. Record `expected-anchors` (span count), `present.txt` (edited phrases), `absent.txt` (removed phrases) in `tmp/<pageId>/`.
5. Publish (Step 2) with the page id and the existing title. Publish posts at most one detached-comment notice.
6. Verify (Step 3) with those files and `--verify-dir tmp/<pageId>/verify`. Pass → delete `tmp/<pageId>/`. Fail → keep it, report the failing check name, stop.
7. Report kept, removed, and ambiguous comments, `orphanedComments`, and the verification result. Never resolve or reply to threads.

## Table widths

- Fetched `adf:table` markers carry explicit widths; keep them. Explicit Markdown layout, overall width, and column widths each override the corresponding live value. A stale column marker warns and uses defaults, not live columns; see [Table widths](map-markdown-adf.md#table-widths).
- On update, including plain Markdown and attachment/diagram paths, read the live ADF and page version together. Match header-first, unmerged tables one-to-one by heading/container context and ordered normalized headers, never position alone. For unmarked fields, retain matched layout, overall width, and compatible column widths; inferred Markdown widths do not override live widths. Unchanged sparse rows retain exact values; changed rows with consistent column widths are normalized with a warning.
- Missing, ambiguous, incompatible, or conflicting row-specific matches → stderr and `tableWidthWarnings`; affected widths use Markdown/default values. A non-auth snapshot read failure also warns and uses Markdown/default widths; 401/403 or unknown-auth API errors stop. A separate version-read failure still stops.
- Publish with the snapshot version; a conflict stops without retrying stale widths. Uploads performed before a conflict are not rolled back. The final ADF and verification manifest include the widths actually submitted.

## Inline comments

- A Confluence inline comment stays highlighted only while the published body keeps its anchor: `<!-- adf:comment id="<id>" -->text<!-- /adf:comment -->`.
- Body without the anchor → Confluence keeps the comment open but detached from any text. Never deleted.
- **MUST** keep anchors and ids unchanged when editing; delete one only when its text is removed on purpose. Keep or remove every span of a shared id together.
- Update: before publishing, `run` compares the live body's anchors with the new body's. Publish always proceeds.
- Open comments anchored now but missing after → one page (footer) comment: table of highlighted text, author, excerpt, link, anchor id, plus how to reattach (re-add the span, republish) or resolve.
- Already-detached comments are never re-reported, so republishing posts no duplicate notice.
- Anchor id matching no page comment → `unknownCommentIds`; Confluence ignores it. Fix the id or remove the span.
- Shared id kept on fewer blocks than live, but not zero → stderr `warning: comment anchor <id> spanned N blocks, now M; ...` and `partialCommentRemovals`. Publish proceeds.
- Create path → no guard. Guard read failure → publish proceeds, `commentGuard: "failed (<category>)"`.
- Markdown fetched without anchors (older fetch, or a `--native` twg Markdown export) → refetch with Fetch page before editing, else every comment detaches.

## Diagram renderer

`diagramRenderer` in `.atlassian.json.user`. Absent/empty → `png`.

| Value | Page output | Extra prerequisite | Status |
|---|---|---|---|
| `png` | Static image attached to the page | none beyond `mmdc` | Usable |
| `drawio` | Editable Confluence Draw.io diagram | Draw.io app, `drawio` CLI on PATH, `drawioExtensionKey` | Usable |
| `mermaid` | Live Confluence Mermaid macro | Confluence Mermaid app | Refused; macro shape not yet captured |

`mmdc` required for every value: renders `png`, validates source for others. Unknown or uncaptured value fails before any page is touched.

- **`drawioExtensionKey`** (`drawio` only): `<appId>/<envId>/static/drawio`; per site/install, no default. Find it in the raw ADF (REST v2 `body-format=atlas_doc_format`) of a page already holding a Draw.io diagram: the node's `attrs.extensionKey`.
- Per diagram `drawio` publishes a `.drawio` attachment, a `.drawio.png` preview, an app custom content record, and an ADF extension node. Republish finds the record by page + diagram name and bumps it.
- Draw.io's bundled Mermaid rejects some types (e.g. `swimlane-beta`). Failed or empty-canvas import → that diagram alone falls back to `png` with a stderr warning.
- Error `Could not create content with type ac:com.mxgraph.confluence.plugins.diagramly:drawio-diagram` → payload lacks the page space, not a missing app. Check the app via `/rest/api/content/<pageId>/child` → type in `_expandable`.
- **Draw.io CLI install** (`drawio --version` fails): `python3 <skillDir>/scripts/install_drawio.py [version] [--prefix ...] [--bindir ...]`. Installs to `~/.local/opt/drawio` + wrapper `~/.local/bin/drawio`; no root/FUSE; idempotent. No `DISPLAY` → wrapper uses `xvfb-run` (`apt-get install -y xvfb`).

## Diagram ids

`%% diagram-id: <id>` gives a mermaid fence stable identity: `[a-z0-9-]`, unique per file, after any `---` frontmatter or `%%{init: …}%%`, directly above the diagram-type line. Id = attachment filename + Draw.io record title → republish replaces in place despite reorders or heading edits. `run` strips the line before rendering.

- No id → `{index}-{nearest-heading-slug}` naming; reorder or heading rewording → next publish adds a duplicate.
- Ids are permanent: rename/delete orphans the attachment and record (`run` never deletes). Prune manually in Confluence.
- `png`/`drawio` also attach `{name}.source.mmd` (fence verbatim); Fetch page uses it to restore the mermaid block. `mermaid` mode skips it. Never read on publish.

## Rules

- Pass `manifestPath` from `run` to `verify --expected-manifest` alongside the existing anchor/phrase expectations. Keep the manifest and final ADF until verification passes.

- Never rephrase Markdown; the converter preserves source wording verbatim.
- Named `pageId` → update in place; create only when none named.
- Never choose a space silently.
- Out of scope: non-mermaid diagram formats, bulk publishing.
- Verify read-only (Step 3); **MUST NOT** re-run `run`/`publish-adf` with test content; it overwrites the real publish.
- **Order:** publish → verify into `<workingDir>/verify/` → only on pass delete working files. Working dir default `<mdPath>.tmp/`. Failed check → keep every file, report the failing check name.

## Degraded mode

- No Atlassian config or no token → nothing published; report missing `cloudId`/`email`/`apiToken`.
- Step 2 failure may leave uploads or a created placeholder; if the outcome is uncertain, read the page and attachments before retrying. `diagramRenderer=mermaid` → switch to `png` or `drawio` to publish now.
- Before retrying a media publish, keep the same assets directory and identical bytes; persisted upload state reuses matching `fileId` values.

## Other subcommands

`extract`, `render-attach`, `substitute-media`, `publish-adf`, `combine` = steps `run` chains; each invokable alone for ad-hoc use (`--help`). `replace-markers` = legacy top-level-only alias for `substitute-media`. `render-attach` supports `png` only.

## Completion criteria

- Live: REST v2 `GET <site>/wiki/api/v2/pages/<pageId>?body-format=atlas_doc_format`. `png` → `"type": "media"` count = diagram count; 2 attachments per diagram (`.png`, `.source.mmd`). `drawio` → `"type": "extension"` with `static/drawio`; 3 attachments per diagram.
- Regular image → embedded `media` node with the expected file ID, display width, layout, and intended parent block. Confluence-added natural width/height is transport metadata, not semantic display size.
- `publish-page verify` exits 0: anchor count, every edited phrase present, every removed phrase absent.
- Raw REST probes **MUST** use `<site>/wiki/...` (else 404 `No endpoint POST /rest/api/content`).
