# Root-cause template

<!-- Evidence tables intentionally use HTML details. -->

Every mechanism claim MUST cite re-checkable evidence via an Evidence row ID. Omit unsupported claims or mark Unknown. Preserve canonical URLs.

## Business language

**Summary of issue**, **Impact**, **Root cause & mechanism**, and **Why this fails:** MUST use business language: describe what the user or system does and sees, not how the code is built.

- **Allowed:** business terms; affected cloud resources (queue, bucket, table, function); public contracts (REST endpoint names, event names); page names; user-visible page elements (button, field, tab, message) and how the user reaches them.
- **MUST NOT:** class, method, or variable names; file paths or `path:line`; internal component, module, or service-class names.
- Code-level references belong in Evidence, Ruled out, and Known gap / tracking. Artifact locators and Prevention evidence fields may use exact paths.

## Writing style

- Short plain sentences, one fact each; present tense for system behavior; no hedging or filler.
- Open with the concrete setup, then what the user sees vs what the system does.
- Name pages, tabs, wizards, states, and fields exactly as the product shows them; bold them in bullets.
- Bold the deciding qualifier in a contrast (**no**, **some**, **only**).
- Put REST endpoints and contract names in backticks.
- Lead sub-blocks with a bold sentence label ending in `.` (`**Current system behaviour.**`, `**Assessment.**`), not extra headings.
- List per-surface rules or per-layer changes as bullets: `- **Surface:** behavior.`
- State timing and cadence as numbers (`every 5 minutes`).
- End Summary of issue with a one-line bold verdict: **regression**, **bug**, **works as designed**, or **feature request**.

## Template

```markdown
<!-- @: terse; every claim traces to checked hypotheses or current-run evidence; no placeholder left unresolved -->
# {{title; symptom + affected feature or page, one line, business language}}

## Summary of issue

{{summary; setup, what was reported vs what actually happened; business language; fewest sentences needed}}

**Current system behaviour.** {{context; one line of context for the rules below}}
- **{{surface; page, tab, or state}}:** {{when it shows what; bold deciding qualifier}}

<!-- @: Assessment states whether reported expectation matches design and, if not, what each layer would need -->
**Assessment.** {{assessment; design vs reported expectation in 1-2 sentences}}
- **{{layer; Backend, Frontend, …}}:** {{needed change}}

This reads as a **{{verdict; regression, bug, works as designed, feature request}}**{{contrast; optional, starting with ", not a "}}.

## Impact

{{impact; affected users/roles/tenants, pages, REST endpoints, cloud resources; triggering conditions; volume (users, requests, records) and frequency; business consequence (wrong data, blocked action, financial, SLA/SLO breach); what is not affected; since when; unsupported facts `Unknown`; business language; cite Evidence row ids; fewest sentences needed}}

## Root cause & mechanism

{{rootCause; confirmed hypothesis and setup facts the mechanism depends on; business language; 1-2 sentences}}

**Why this fails:**

<!-- @: one item per mechanism-chain link, cause first; business language; cite Evidence row ids -->
1. **{{label; short mechanism name}}:** {{one line}} ({{E1, E2}})

## Evidence

<details>
<summary>Evidence table</summary>

| Id | Check | Finding | Source / Reference |
|---|---|---|---|
| E1 | {{what was checked}} | {{actual observed fact}} | {{[name:line](path#Lline), `command` → signal, `archive!entryPath:line`, `image` + quoted text, or [title](canonicalUrl)}} |

</details>

## Ruled out

<!-- @: one line per falsified hypothesis; omit section if none -->
- **{{hypothesis}}** — {{observed fact that falsified it}} ({{evidence}})

## Artifacts

<!-- @: one row per analysis input artifact; omit section if none supplied -->
| Artifact | Type | Used for |
|---|---|---|
| {{name or path; archive entries as archive!entryPath}} | {{artifactType; screenshot \| log archive \| log \| HAR \| dump \| recording}} | {{what it showed or proved; cite Evidence row ids; `not relevant` if unused}} |

## Known gap / tracking

<!-- @: omit section if unsupported -->
{{work item reference, TODO path:line, or upstream issue URL}}

## Prevention

<!-- @: omit section if unsupported -->
- **Same fault elsewhere:** {{path:line list or `none found`; cite Evidence row ids}}
- **Signal:** {{cheap always-on log, metric, assertion, or error message that would have shown the deciding fact}}
```

## Redact

Replace secrets with `[REDACTED]`. Quote only signal lines.
