# Fetch page

Read [Conversion guards](conversion-guards.md) for lint policy, fidelity checks, supported exceptions, and read-back manifests.

Return a Confluence **Page** as Markdown from a page ID, tiny ID, URL, or selected search hit. `<atl> confluence content get` defaults to Markdown and is routed to REST v2: it reads the real ADF body, attachments, and comments, and `atl.py` converts ADF back to Markdown verbatim. twg's own Markdown export (`--native`) drops ADF-only constructs and comment anchors. Use for every page body read.

## Contents

- Steps
- Attachments
- Attachment modes
- Comments
- Degraded mode

## Steps

1. **Parse input.** `<page>` := the page URL, numeric ID, search-hit ID, or tiny link `https://<site>/wiki/x/<tiny_id>` (bare tiny ID → that URL), passed as-is. `<atl>` extracts the id and site from page URLs and resolves tiny links itself.
2. **Fetch and assemble.**

   ```bash
   <atl> confluence content get <page> --output-file page.md [--site <site>] [--assets-dir <dir>] [--attachments auto|skip|required] [--comments auto|skip]
   <atl> fetch-page <page-id-or-url> --md-path page.md [--site <site>] [--attachments auto|skip|required]
   ```

   `--format html`, `--detail` other than `full`, or `-o json` leave the Markdown path; omit them. `--section`, `--draft`, or several pages → exit 2 naming the flag. One page per command.

   Fetches title + ADF over REST v2 (`body-format=atlas_doc_format`), converts to Markdown (Draw.io, TOC, smart links, media → placeholders/links), caches attachments, resolves placeholders; writes `# <title>\n\n<body>`. Assets default to `page.md.assets/`.
   - Supported header-first, unmerged tables retain overall and cell widths in `adf:table` markers; keep the markers when editing. See [Table widths](map-markdown-adf.md#table-widths).
   - Content that cannot be converted → `page.md` still written with `adf:error` tags, exit 0, stderr warning; see [Conversion errors](conversion-guards.md#conversion-errors). Lossy-export warnings are tagged the same way.
   - REST failure → `Page fetch failed: <category>`, no `page.md`; category = exception class + HTTP status, plus a hint for 404 (`check site URL and page id; wrong API base?`) and 401/403 (`check email/apiToken`).
3. **Return** `page.md` unchanged. stderr names tagged conversion errors → tell the user which ids/nodes failed; read `## Conversion errors` when the task needs the lost content.

Non-zero exit → report stderr; **MUST NOT** run `wc`/`cat` on the missing `page.md` or retry with edited ADF.

## Attachments

**Detection:** offline recursive scan of raw ADF; no match → no attachment call regardless of mode. Matches:

- `media` with `attrs.type == "file"`;
- `media` with `attrs.alt` ending `.png|.jpg|.jpeg|.gif|.svg|.webp|.bmp`;
- `extension` with `attrs.extensionKey` containing `drawio`.

**Caching:** on match, list attachment metadata once and download only files referenced by body `media` IDs plus required Mermaid source sidecars. Stage downloaded files in a sibling dir, then atomically replace the assets dir; failure never leaves a partial cache or damages a prior one. TLS verification always on.

**Placeholder resolution:**

1. `{stem}.source.mmd` sidecar attached → verbatim ```` ```mermaid ```` fence only, no image (Publish page re-renders).
2. Image, no sidecar → `![<alt or filename>](page.md.assets/<file>)`.
3. Other file → `[<filename>](page.md.assets/<file>)`.
4. Rules 2 and 3 append `<!-- media-size: [width=<w> height=<h>] [display-width=<n>[%]] [layout=<layout>] media-id=<fileId> sha256=<digest> page-id=<pageId> -->`. Publish page reuses an unchanged attachment only on the same page.

Links percent-encoded, relative to `page.md`'s dir. Publish page reuses rule 2/3 references when local bytes still match the digest; changed bytes are uploaded.

Classify each placeholder independently as Draw.io diagram, generated diagram, image, or file. Never label a regular image or file as a diagram. Resolve successful references even when another download fails.

If the legacy attachment list returns 410, retry through `GET /api/v2/pages/<pageId>/attachments`. If a legacy attachment download link returns 410, retry once by attachment ID through `/rest/api/content/<attachmentId>/download`. Do not retry other statuses unless the owning failure policy says so.

## Attachment modes

- **`auto`** (default) — retrieve. A listing/cache failure degrades every unresolved placeholder. A download failure degrades only that attachment with a type-specific `adf:diagram`, `adf:image`, or `adf:file` note; successful references still resolve. Notes carry a safe error category only, never exception text or signed URLs.
- **`skip`** — no attachment REST call; note `attachment retrieval skipped (--attachments skip)`.
- **`required`** — any download/list/cache failure or unresolved placeholder → non-zero exit, `Attachment retrieval failed: <filename>: <category>` on stderr, no `page.md`.

## Comments

- Body inline comments arrive as `<!-- adf:comment id="<id>" -->text<!-- /adf:comment -->` spans; they keep comments attached when Publish page republishes.
- **`--comments auto`** (default): appends `## Comments` inside `<!-- adf:ignore:start/end -->`: each inline/footer thread with author, date, plain-text body, replies, Confluence link; inline threads say whether their id is anchored in the body.
- Shared anchor: one comment over several blocks (e.g. two bullets) fetches as the same id on each → `## Comments` notes `id X spans N blocks; edit or remove all together`.
- REST failure → note with safe category only, e.g. `comment retrieval failed (ConnectionError)`; `page.md` still written.
- **`--comments skip`** — no lookup.
- Read-only: fetching never resolves, replies to, or edits comments.

## Degraded mode

- Diagram published before sidecars existed → note naming missing `{name}.source.mmd`; republish with Publish page, then refetch.
- Markdown body path unavailable or failing for a non-auth reason → `<atl> confluence content get <id-or-url> --native --detail full --format md -o json --output-file page.json`; warn the user it is lossy (diagrams, media, attachments, comments may be missing). Auth or policy denial → stop and report; no fallback.
