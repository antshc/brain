# Publish work

Create or update a Jira **Work item** with a Markdown description. `<atl> jira workitem create|update` with a Markdown description (the default) is routed to REST v3 + ADF: only `atl.py`'s Markdown → ADF conversion carries `<details>`, panels, status lozenges, TOC, and wide tables intact. Repeated publishes (one per story, wrapper call, or batch row) reuse the same Preflight result and run this tactic once per item.

## Inputs

Infer from context; ask only when required input is missing.

- **summary** — required; terse one-line title.
- **issueType** — required for create; e.g. `Story`, `Task`, `Bug`, `Epic`.
- **description** — required for create; Markdown body, verbatim; never the summary or field metadata (see Rules).
- **workItemKey** — optional; named → update, never create.
- **projectKey** — optional; resolved in Step 4.
- **parent** — optional parent/epic key.
- **additionalFields** — only explicitly supplied labels, priority, components, custom fields, as a Jira REST `fields` object.
- **attachments** — optional local file paths.

## Steps

**1 — Re-read source.** Description from a file → read it again now, even if already read this session; else a mid-session edit is missed and stale content published.

**2 — Detect ADF-only constructs** on the re-read source as-is, before composing or re-levelling anything: `python3 <skillDir>/scripts/atl.py map-markdown detect-adf-only < <source.md>` → `constructs` for Step 6.

**3 — Prepare.** Mirror the source (see Rules) into `<source>.tmp/description.md` (gitignored via `*.tmp`), dropping metadata per Rules. `additionalFields` supplied → write `<source>.tmp/fields.json`.

**4 — Update or create.**

`workItemKey` named → **update**; pass `--summary` only when changed:

```bash
<atl> jira workitem update --id <workItemKey> --description-file <description.md> [--summary "<summary>"] [--fields-json <fields.json>] [--attach <path> ...]
```

Else → **create**:

1. `projectKey`: supplied → use. Else Preflight `defaultProjectKey` if non-empty. Else `<atl> jira space query --action create --limit 25`: one → use, report as resolved; several → ask, never choose silently.
2. Run:

```bash
<atl> jira workitem create --space <projectKey> --type "<issueType>" --summary "<summary>" --description-file <description.md> [--parent <KEY>] [--fields-json <fields.json>] [--attach <path> ...]
```

`--description-file` and `--attach` are `atl.py` extensions; `--description "<markdown>"` also works inline. **MUST NOT** pass `--description-format html|plain`; it bypasses the ADF conversion. Other twg flags (`--labels`, `--priority`, `--status`, ...) run on twg after the description publishes; stdout then gains `followUp` `{command, exitCode}`. Caller already holds ADF → `<atl> publish-work create|update ... --adf <description.json>` (same flags as `--help`).

Stdout `{"key":..., "url":..., "attached":[...], "attachFailed":[{"file","error"}]}` (attachment keys only with `--attach`).

| Failure | Meaning | Do |
|---|---|---|
| `error: Jira rejected the request: <message>` | Jira refused; nothing created or changed | Required-field error → `<atl> jira workitem field create-metadata --space <projectKey> --type "<issueType>"`, ask for the missing values, re-run |
| `error: Jira request outcome unknown (...)` | Connection dropped or timed out; the item may exist | **MUST NOT** re-run `create`. Search `<atl> jira workitem query --jql 'project = <projectKey> AND summary ~ "<summary>" AND created >= -1d'`; found → continue with `update --id`; not found → report and ask before creating |
| `error: Markdown conversion failed: <reason>` | Source rejected before any call | Fix the Markdown, re-run |
| `... unresolved conversion error <id> (adf:error)` | Fetched content that could not be converted is still tagged | Resolve per [Conversion errors](conversion-guards.md#conversion-errors), re-run |
| `error: <KEY> was published but the remaining twg fields failed` | Item exists with its description; the extra twg flags did not apply | Keep the key; run the printed `jira workitem update --id <KEY> ...` retry through `<atl>` |
| `attachFailed` entries | Item exists; those files did not attach | Keep the `key`; retry only them: `<atl> publish-work update --key <key> --attach <path> ...` (fields untouched) |

**5 — Report** `key` and `url`; `attached` filenames; each `attachFailed` file with its error. Never fail the call for an attachment; never drop a created key from the report.

**6 — Verify live issue.** Only when Step 2 found constructs: `<atl> publish-work read-adf --key <key> --out <source>.tmp/live.json`; confirm each construct is its ADF node (`expand`, `panel`, `status`) and combined marks merged, not literal `` ` ``. Missing → fix `description.md`, re-run Step 4 as update. Read-only: **MUST NOT** re-run `create`/`update` with probe or placeholder content; it overwrites the real publish.

## Comment with pages and attachments

`<atl> jira workitem comment create|update ... --body-format markdown [--page <url|id> ...] [--attach <path> ...]` (see [Jira rich content](twg/jira/rich-content.md)) runs `<atl> publish-work comment --key <KEY> [--comment-id <id>] (--markdown <comment.md> | --adf <comment.json>) [--page <url|id> ...] [--attach <path> ...]`. Unlike description attachments, a page or file that fails stops the command before the comment is posted. Exit `1` with `outcome unknown` → read the comments before retrying; a retry can post a duplicate.

## Rules

- **Do not rephrase.** Preserve wording, structure, tables, code, quotes verbatim; only encoding changes.
- **Body only.** Description excludes title and field metadata: drop a leading `# ...` or `**Title:**` line restating the summary, a Fetch work header (`# <key> — <summary>`, `**Status:** · **Type:** · **Assignee:**`), and Fetch work `## Attachments` / `## Comments` sections. Status, type, assignee, priority, severity, parent, sprint, labels, components, versions go only through `--summary`, `--parent`, `--fields-json`, or twg flags.
- **Mirror source headings**: exact text, level, order. Add none (e.g. `### Story` wrapper, `<summary>` promoted to heading).
- **Keep ADF-only constructs whole**: never flatten `<details>`, panels, lozenges into headings or paragraphs. Source of truth: Step 2's `constructs`; do not re-derive.
- One physical line per bullet or paragraph.
- Never invent fields, assignees, priorities, labels, components, custom-field values; `--fields-json`/`--parent` only from supplied values.
- Confirm with key and `url`; do not repeat the description.

## Degraded mode

No Atlassian config → Preflight asks for `site`; Step 4 project lookup resolves `projectKey` (ask when ambiguous). No token → nothing published; report missing `apiToken`.

## Gotchas

- Echoed key proves acceptance, not rendering; Step 6 reads the live issue.
- REST v3 rejects a Markdown `description`; the Markdown path always sends ADF.
