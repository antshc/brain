# TOI

## Purpose

TOI = engineering hands a developed feature to technical teams (Support, QA, Docs, Training, Field). Not formal training; those teams reuse it to build training, documentation, and labs. Reader did **not** build the feature.

## Inputs

- `feature` — feature or topic name. Required.
- [`jiraKey`] — epic key. Epic only; no user stories or bugs in Related content.
- [`sources`] — pasted Jira text, design doc, demo/recording links, owner name.
- [`outputPath`] — default `toi/{{featureSlug}}.md` under the current workspace root.

If `feature` is missing or matches more than one feature, ask the user with the ask_user tool before collecting evidence.

## Workflow

1. **Resolve.** Fix feature, scope and output path. Use the template heading order and header fields.
2. **Collect.** Local workspace and supplied sources only. Locate glossary, architecture, ADRs, concepts, service docs, API contracts and configuration at runtime. Supplied Jira/design → overview, motivation, scope, limits and owner. Glossary → terms. Architecture → rationale, flow and lifecycle. Service docs → API, components and settings. Track section → fact → source outside TOI; missing sources → gaps. No remote calls, PR scans, code changes or commits. Link only reachable URLs from supplied sources. Restate workspace docs without citing them.
3. **Explore.** *Use `subagents` skill: select `lookup` profile.* Spawn one built-in `explore` agent per target in one read-only batch: repo, GUI, pipelines, touched systems, packages with nonlocal symbols. Supply feature, keywords, sources and Exploration checklist. Get fact, file/symbol evidence and unknowns per row, or `n/a`. Blocked targets → record and continue.
4. **Reconcile.** Code governs behavior, keys, defaults, endpoints and labels; supplied Jira governs scope and motivation; ADRs govern rationale. Follow authority and log conflicts as open questions.
5. **Draft.** Keep first two intro lines and `<!-- adf:toc -->` after header table. Always keep Overview, Motivation, How does it work?, Limitations, Troubleshooting, FAQ / Open questions. Omit other sections only if inapplicable. Unknown → gap. List verified tweaks, defaults, restart needs and DEV contact. Apply Plain language.
6. **Verify.** Recheck keys/defaults/endpoints/labels against evidence. Render any diagram with `mmdc` if available. Strip hints and instructions. Check template and Completion criteria.

## Exploration checklist

| Item | Find | Target(s) and where |
|---|---|---|
| Deployables | user-visible deployables the feature touches (Storefront web app, Admin portal, CLI, Order service, Payment gateway, Identity provider) and their handoffs | current repository and other system components: architecture / system-context docs, service entry points |
| Scenarios | user-visible scenarios: trigger, visible result, failure result | current repository and GUI repository: controllers, GUI pages, tests; user-supplied acceptance criteria |
| GUI | per scenario: page name, element titles (buttons, menus, columns, fields, dialogs, messages) as shown to the user | GUI repository: page and component templates, localization strings |
| REST API | per scenario: operation name, `METHOD <host>/path`, path and query parameters, request body, response body, status codes; per field: type, required, default, possible values (enums, validation ranges), meaning; per service: Swagger UI route, operation tag and operationId | current repository: controllers, request/response models, API contracts; Swagger UI route prefix in service startup |
| Tweaks | real key, real default from the configuration read call, supported values, read once at startup vs per use (restart need) | current repository: configuration read call sites; configuration docs as leads |
| Artifacts | when the feature adds or changes an artifact (order export, invoice PDF, report, package): folder/file tree and meaning of each file | current repository: code that writes the artifact, tests with sample output |
| Behavior | permissions, fallback, cleanup jobs and intervals, upgrade handling, log messages, limits | current repository: source and tests; third-party packages: behavior outside local code |
| Delivery | how the feature ships and is installed or upgraded (packages, images, installers) | pipeline definitions |

## How does it work rules

- Open with trigger, user-visible deployables/handoffs and result. Keep internal classes, calls, retries, modules and stores out. Collapse internal work.
- Useful diagram only. *Use `doc-diagram` skill: create Mermaid swimlane diagrams.* Solution Responsibility, current mode, one lane per user-visible deployable and user. Single deployable may use Flowchart. Follow template for expand and summary.
- GUI → REST API → Other clients. Omit empty clients. One subsection per supported scenario. Start with user goal, action, result. State unavailable client scenarios. GUI page and exact element titles in bold, click order.
- REST: operation name, `METHOD <host>/path`, main status codes, smallest valid request/response JSON using real fields and realistic values. Keep required and scenario-relevant fields only. Use `<host>` placeholder, never real hosts.
- Per operation, keep operation and Swagger link outside one details block. Follow template labels, field tables and order; use `parent.child` for nested fields. Defaults and allowed values from source, absent → `—`.
- Swagger: verified owning service route, add `#/<tag>/<operationId>` only if verified. Unverified route → open question.
- Artifact change only → file/folder tree and one purpose line per file.

## Plain language

Apply ASD-STE100 across prose, tables, diagram labels, troubleshooting and FAQ. Active voice; system subject or action first. Present tense for behavior. Imperative steps. One idea per sentence, max 25 words or 20 for procedures; max 6 sentences per paragraph. One glossary term per concept. Expand abbreviations on first use. `must` requirement, `can` possibility; avoid vague modal wording. Keep high-level components, runtimes, libraries, protocols and services. Describe low-level paths, code, settings and logs by purpose.

**Exact-value exceptions:** tweak keys/defaults in Configuration; REST method/path, Swagger, JSON and field names; visible GUI names; artifact names/paths; verified diagnostic action/evidence blocks. Version names/IDs only for upgrades, except header release metadata.

## Gaps

When evidence for a needed fact is missing or conflicting, write it under FAQ / Open questions as `Open: <question> — owner: <name or team>`. Do not fill the related section with a guess. Report all gaps to the user.

## Update behavior

Update supported changes in place; preserve unaffected content and unresolved evidence gaps. Recheck facts against current source before changing them.

## Completion criteria

- File exists at `outputPath` with template headings in template order.
- Every statement traces to the evidence map, or is an open question.
- Every section follows Plain language; low-level identifiers appear only in Exceptions or verified troubleshooting action/evidence blocks.
- How does it work? has a brief description of how the feature works, an optional swimlane (or flowchart) at deployable level, and scenarios grouped by client section (GUI, REST API, Other clients), each with its own paragraph; REST API details wrapped in `<details>`; `<!-- adf:toc -->` present.
- No link or citation to a workspace Markdown file; no pull request used as a source.

## Output

Return the TOI path, evidence map summary, open questions and sources not reached.
