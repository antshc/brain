# Map Markdown

Read [Conversion guards](conversion-guards.md) for lint policy, fidelity checks, supported exceptions, and read-back manifests.

Markdown <-> Atlassian Document Format conversion and the ADF-only detection gate. Offline: packaged lint config only, no credentials, network, or `atlassian-python-api`; runs before Preflight is needed. Fetch and publish commands use the same converter in-process.

## Contents

- Markdown to ADF
- ADF to Markdown
- Detect ADF-only constructs
- Preserved verbatim
- Supported structure
- Supported marks
- Table validation
- Table widths
- Gotchas

## Markdown to ADF

```bash
python3 <skillDir>/scripts/atl.py map-markdown md-to-adf < input.md > output.json
```

Stdin Markdown → stdout one ADF document (`{"version": 1, "type": "doc", "content": [...]}`).

## ADF to Markdown

```bash
python3 <skillDir>/scripts/atl.py map-markdown adf-to-md < input.json > output.md
```

Stdin one ADF document → stdout Markdown. A Draw.io macro (`extension`) becomes a `<!-- adf:diagram ... -->` placeholder naming the diagram. A bare `extension` whose `extensionKey` is `toc` (Confluence's table-of-contents macro, standalone or alongside other content — not just as an `expand`'s sole child) becomes `<!-- adf:toc -->`. A bare `extension` whose `extensionKey` is `children` (Confluence's child pages macro) becomes `<!-- adf:children -->`, with each `macroParams` entry written as an attribute (`<!-- adf:children depth="2" -->`). An `inlineCard` (a Confluence smart link that is often a page link) becomes a visible Markdown link wrapped in `<!-- adf:inline-card -->` / `<!-- /adf:inline-card -->`; the paired marker restores the `inlineCard` through `md-to-adf` instead of normalizing it to an ordinary link. The wrapped link uses `attrs.url` as both label and destination; an empty URL or a label different from the URL is rejected. A `create-from-template` `inlineExtension` (a Confluence page-creation button) or an `anchor` `inlineExtension` (a Confluence heading bookmark) is ignored because it has no Markdown equivalent. A `media`/`mediaSingle`/`mediaGroup` node (a `mediaGroup` can hold more than one file) becomes a neutral `<!-- adf:attachment ... -->` placeholder per file — it could be a diagram, a plain image, or an arbitrary attached file; classifying and resolving it is the Fetch page tactic's job for a Confluence page (matching by `media-id`) and the Fetch work tactic's job for a Jira issue (matching by filename via `alt`), not this converter's. When the source `media` node carries both `width` and `height` (an image attached through the Confluence/Jira UI, never a generic-file `mediaGroup` node), the placeholder also carries `width="<w>" height="<h>"` so the caller can pass that reported size along. A `mediaSingle` parent adds its display size as `display-width="<n>"` (pixels) or `display-width="<n>%"` (percentage), and `layout="<layout>"` when not `center`. Every other unrecognized node type still raises `NotImplementedError`. Every subprocess rejection (a `ValueError` or `NotImplementedError`) is reported on stderr as `error: <reason>` with a non-zero exit and no Python traceback — the CLI is the one place that ever needs to see the raw exception.

## Detect ADF-only constructs

```bash
python3 <skillDir>/scripts/atl.py map-markdown detect-adf-only < input.md > report.json
```

Stdin Markdown → stdout `{"adfOnly": <bool>, "constructs": [{"kind": ..., "line": <1-based>}]}`, listing every construct marked **ADF-only** in Supported structure, in source order. Kinds are `breakout`, `children`, `expand`, `inlineCard`, `inlineComment`, `panel`, `status`, `tableLayout`, `toc`, `wideTable`. Markers inside a fenced code block are literal text and go unreported.

Exits `0` whether or not anything is found — branch on `adfOnly`, not the exit code. `adfOnly: false` means the source is plain CommonMark that a Markdown-accepting writer (e.g. twg `--description-format markdown`) carries intact; `adfOnly: true` means only the ADF from `md-to-adf` carries it.

## Preserved verbatim

Source wording is never summarized or corrected. Unsupported or lossy constructs are rejected or explicitly reported; only supported structure and marks are translated.

## Supported structure

Rows marked **ADF-only** have no Markdown equivalent on the Atlassian side — `detect-adf-only` reports them so a caller knows Markdown alone will not carry the document.

| Markdown | ADF |
|---|---|
| Paragraph | `paragraph` |
| Heading (`#`–`######`) | `heading` (`attrs.level`) |
| Bullet list (`-`, `*`, `+`) | `bulletList` / `listItem` |
| Ordered list | `orderedList` / `listItem` |
| Blockquote (`>`) | `blockquote` |
| `> [!INFO]` / `[!NOTE]` / `[!WARNING]` / `[!SUCCESS]` / `[!ERROR]` blockquote | `panel` (`attrs.panelType`) — **ADF-only** |
| Fenced code block | `codeBlock` (`attrs.language` when recognized; Confluence stores `bash` as `shell`, read back as `bash`; `text` and `plaintext` compare equal) |
| Table | `table` / `tableRow` / `tableHeader` / `tableCell` |
| Horizontal rule (`---`) | `rule` |
| `<details><summary>` | `expand` (`attrs.title`) — **ADF-only** |
| `<!-- adf:toc -->` | `expand` + `toc` extension (`md-to-adf`); a bare `toc` extension, standalone or alongside other content in an `expand`, also converts back (`adf-to-md`) — **ADF-only** |
| `<!-- adf:wide-table -->` | `table.attrs.layout: "wide"` — **ADF-only** |
| `<!-- adf:table [layout="<layout>"] [width="<px>"] [colwidths="<json>"] -->` before a table | `table.attrs.layout` / `table.attrs.width` and cell `attrs.colwidth`; see Table widths — **ADF-only** |
| `<!-- adf:breakout mode="<wide\|full-width>" [width="<px>"] -->` on the line before `<details>` or a code fence | `breakout` mark on that `expand`/`codeBlock`; rejected before any other block — **ADF-only** |
| `<!-- adf:children [<param>="<value>" ...] -->` | `extension` (child pages macro, params in `macroParams`) — **ADF-only** |
| `<!-- adf:diagram drawio="<name>" -->` | `extension` (Draw.io macro) — **ADF-only, `adf-to-md` direction only** |
| `<!-- adf:attachment media-id="<id>" alt="<alt>" [width="<w>" height="<h>"] [display-width="<n>[%]"] [layout="<layout>"] -->` | `mediaSingle`/`media`/`mediaGroup` (one placeholder per file) — **ADF-only, `adf-to-md` direction only**. Fetch page resolves regular files into local links plus a `media-size` metadata line carrying `media-id` and `sha256` for reuse. |
| `<!-- adf:inline-card -->[<url>](<url>)<!-- /adf:inline-card -->` | `inlineCard` (Confluence smart link, including page links) — **ADF-only** |
| `<!-- adf:error id="<id>" node="<type>" -->⚠️ **Conversion error <id>:** <reason>` | Any node Fetch page / Fetch work could not convert; `md-to-adf` rejects it — see [Conversion errors](conversion-guards.md#conversion-errors). The offline `adf-to-md` CLI stays strict and never writes it |

A list item's soft-wrapped continuation lines fold into its paragraph, joined by a single space. `- first line` followed by `continues here` is one `listItem`, not a list plus a stray paragraph:

```json
{"type": "bulletList", "content": [
  {"type": "listItem", "content": [
    {"type": "paragraph", "content": [{"type": "text", "text": "first line continues here"}]}]}]}
```

Marks spanning the join survive, so `- lead **bold` + `spanning** tail` yields one `strong` span reading `bold spanning`. A deeper-indented marker still nests, and any block start — heading, table, fence, rule, blockquote, `</details>`, or a Confluence marker comment — ends the list instead of folding into it.

ADF forbids a `table` inside a `listItem`, so a table indented under a list item at any depth (directly or after a blank line, optionally preceded by `<!-- adf:wide-table -->`) moves to a sibling right after the whole outermost list; the list stays one unbroken block. No pointer text is added — the source should say where the table is (e.g. "in the table below"). An ordered list starting at any number other than `1` carries that number as `attrs.order`.

Inside a table cell, `<br>` maps to an ADF `hardBreak` and converts back to `<br>`. This preserves multi-line cell content, including separate bullet-glyph lines such as `• first<br>• second`, through publish and fetch.

## Supported marks

`**strong**`, `*em*`, `` `code` ``, `[link](href)`, `~~strike~~`.

Marks nest and combine onto one text node, innermost first: `**[label](href)**` carries `link` **and** `strong`. A partly marked label splits into several nodes that all keep the outer mark. Both directions agree — `adf-to-md` re-wraps a combined node in the same order. A code span's content is literal, so nothing nests inside it. **A code span inside a link label (`` [`Foo.Bar`](href) ``) is unsupported:** Markdown lint rejects it on publish, and `adf-to-md` renders such linked text as a plain link with the warning `code inside link omitted` (Confluence does not store the combination reliably).

`<emoji>[text]` maps to the inline `status` node — **ADF-only**. The emoji gives the color and renders as a colored dot in any Markdown viewer: `⚪` neutral, `🟣` purple, `🔵` blue, `🔴` red, `🟡` yellow, `🟢` green (e.g. `🔵[In Progress]`). `adf-to-md` writes this form; a status with a color outside the six falls back to `[STATUS:text|color]`.

Legacy `[STATUS:text|color]` (`color` defaults to `neutral`) is still read by `md-to-adf` and `detect-adf-only`, and comes back from a fetch in the emoji form. An emoji directly followed by `[text](url)` stays an emoji plus a link.

`<!-- adf:comment id="<id>" -->text<!-- /adf:comment -->` maps to an `annotation` mark (`annotationType: inlineComment`, `id`) on every text node in the span — **ADF-only**. It anchors a Confluence inline comment; keep it, with its id unchanged, around the text the comment belongs to, or the comment is orphaned on publish.

- Pairs nest and may wrap or sit inside other marks; inside a code span the tag is literal.
- An unterminated open tag or a stray close tag is rejected with `error:`.
- `adf-to-md` emits one pair per run of nodes sharing the id; a `hardBreak` splits the run. Other annotation types are dropped.

## Table validation

Every table's rows must resolve to one consistent column count once `colspan`/`rowspan` are applied. A mismatched table is rejected — non-zero exit, `error:` on stderr naming the table — with no partial output.

## Table widths

For unmerged tables with a first header row, `adf-to-md` records existing overall and cell widths in the preceding `adf:table` marker. Keep it when editing. For example, `<!-- adf:table width="960" colwidths="[[155],[355]]" -->` sets the overall width and both column widths in pixels. An emitted `header-hash` guards column identity; do not remove or edit it accidentally.

`colwidths` is a JSON array, one entry per column: `[155]` is an ADF width array, `null` means absent, `{}` means an explicitly null ADF `colwidth`, and `[]` is an empty array. When cells differ by row, `cell-widths` stores a row-by-column matrix instead, with a `rows-hash`. Both width fields together, duplicate attributes, malformed JSON, invalid numbers, and invalid hashes are rejected. Manually supplied widths without a hash are positional.

Changed headers or incompatible row-specific widths → stderr warning and default column widths. When only rows change and their recorded widths agree per column, widths are applied to all rows with a warning that sparse values were normalized. Unchanged sparse widths round-trip exactly, including absent/null values. Merged and headerless tables retain the existing lossy-export limitations.

For distinct rows, removing inline-comment anchors does not change their width identities. Otherwise-identical rows retain anchor identities to avoid guessing.

## Gotchas

- `adf-to-md` stdin **MUST** be one JSON object (`{"type":"doc",...}`), not a JSON-encoded string. Parse REST `atlas_doc_format.value` / `body` strings with `json.loads` before conversion; non-object input → `error: ADF body must be a parsed JSON object`, exit 1.
