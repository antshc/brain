---
name: polish
description: >-
  Write, draft, rephrase, tighten or edit prose: messages, guides, PR text,
  user stories, task descriptions, bug reports, specs and docs.
  Use for 'write a user story', 'draft a task', 'write a bug report',
  'rephrase this text', 'unslop this' or 'write the spec'.
  MUST load for any PR description, body, title, bullets, TL;DR, commit body,
  or review comment, including 'fix', 'validate' or 'check the PR description'.
  Use route `github` before writing or judging that text.
  Auto-load only for requested prose authoring or editing.
  Not for code implementation, tests or workflow execution; explicit authoring calls allowed.
  Design decisions → `design`; ADRs → `architecture-records`.
argument-hint: "tighten · guide|steps|findings|github|message · story|task|bug · spec|hld|toi|research|bottom-line|root-cause|doc [draft|update|normalize]"
---

# Polish

First matching route wins. Resolve resources from this skill directory. Read selected files fully, in order. Reuse resources already read in this session.

1. Explicit route → honor it. Unknown → report it and list routes by family. `unslop` → `tighten`. Bare `/polish normalize` → `spec normalize`.
2. Reply → continue active route unless redirected. Internal prose hand-offs keep the artifact active.
3. Tighten-only request → `tighten`.
4. Redirects → follow the matching rule below.
5. Named artifact → its route. Report from evidence → `research`. Existing report prose → `findings`. Work item → `task`. Page structure, template or sections → `doc`. Existing page prose → `guide`, procedures → `steps`.
6. Other text → match Prose routes. Ambiguous artifact → ask and wait. Unclear supplied text → `tighten`, state assumption.

Combined requests → dependency order, then request order. Finish each route before selecting the next.

## Shared rules

Read [Ambiguity](styles/ambiguity-global-english.md) once per authoring invocation, including normalize. Apply only to editable prose. Keep exact code, commands, names, quotations, output, citations, markers, subject, and caller structure. Use plain, precise terms and real identifiers. Define named patterns on first use. Preserve meaning, evidence, uncertainty, and tone. Keep natural sentences.

## Prose routes

|Route|Text|Read before Tighten|
|---|---|---|
| `guide` | README, RFC, guide, explanation, spec or HLD prose | [Diátaxis](styles/modes-diataxis.md) for whole documents, [Sentences](styles/sentences-google.md), [Rhythm](styles/rhythm.md) |
| `steps` | Procedures, runbooks, reproduction, troubleshooting | [Sentences](styles/sentences-google.md), [STE steps](styles/steps-ste.md) |
| `github` | PR title, body, bullets or TL;DR (write, fix or validate), commit body, review finding/reply | [Contributing](styles/contributing.md). Caller format wins except PR format owned by Contributing. |
| `findings` | Existing review, blast-radius, investigation or status prose | [Rhythm](styles/rhythm.md). Preserve proof status and risk judgments. |
| `message` | Chat, email, Jira or issue comment | [Communication](styles/communication.md) |
| `tighten` | Shorten text, remove AI tells | No route-specific reference. Return word counts before/after. |

Write or edit using the selected references, then run [Tighten](styles/tighten.md). Compare facts, scope, and confidence with input. Return text. For an edit, list fixes by reference heading. No fixes → "No changes."

## Artifact routes

Read [Artifact rules](references/artifacts.md). For `normalize`, read [Requirements](references/requirements.md) and stop after wording corrections. Skip route playbook, template, producers and Tighten.

For draft/update, read selected playbook, then its template and applicable extras. Routes with requirements wording also read Requirements.

|Route|Family|Select for|Playbook|Template and extras|
|---|---|---|---|---|
| `story` | Work item | One atomic user story | [Story](playbooks/story.md) | [Story template](templates/story-template.md) |
| `task` | Work item | One supplied implementation task | [Task](playbooks/task.md) | [Task template](templates/task-template.md) |
| `bug` | Work item | Observed defect | [Bug](playbooks/bug.md) | [Bug template](templates/bug-template.md) |
| `spec` | Document | Spec/PRD from supplied requirements and decisions | [Spec](playbooks/spec.md) | [Spec template](templates/spec-template.md) |
| `hld` | Document | HLD from evidence and resolved decisions | [HLD](playbooks/hld.md) | [HLD template](templates/hld-template.md), [Decisions](references/decisions.md) for decision bullets |
| `toi` | Document | Developed feature handoff | [TOI](playbooks/toi.md) | [TOI template](templates/toi-template.md) |
| `research` | Document | Report from supplied findings | [Research](playbooks/research.md) | [Research template](templates/research-template.md), [Bottom line](playbooks/bottom-line.md), [Reporting](styles/reporting.md) |
| `bottom-line` | Document | Standalone conclusion, finding or action | [Bottom line](playbooks/bottom-line.md) | Reporting |
| `root-cause` | Document | Confirmed diagnosis from supplied log and evidence | [Root cause](playbooks/root-cause.md) | [Root-cause template](templates/root-cause-template.md) |
| `doc` | Document | Standalone README/tutorial/how-to/reference/explanation or page structure | [Doc](playbooks/doc.md) | [Doc template](templates/doc-template.md) |

**Doc mode.** Specialized artifact routes first. Honor explicit tutorial, how-to, reference, or explanation, else infer from reader goal. Unknown explicit mode → report it and list modes. Ask when missing purpose/audience changes structure. README → entry page within selected mode. Replies continue active mode. Split substantial mixed purposes within scope only.

## Internal hand-offs

Artifact stays active. Run `guide` on page prose and `steps` on procedures/troubleshooting, using only the applicable passage. Read route references, run prose pipeline in-session. **MUST NOT** reload this skill or redirect back. Keep template, mode and protected text.

**Tighten pass.** Every artifact `draft` or `update` **MUST** apply `tighten` once per authored passage. Reuse passes from `guide`, `steps`, and prepared Bottom line bullets. Caller format, template and route voice govern. Keep evidence, citations and protected text exact.

## Producers

- Changed contracts in `story`, `task`, `spec`, `hld` or `toi` → *Use `doc-contracts` skill: write contract deltas.* Supply route kinds and facts. Missing facts → gap. Use producer output only.
- Required diagrams → *Use `doc-diagram` skill: create Mermaid diagrams.* Supply route view and source facts. Missing decision/evidence → gap.
- Confluence → *Use `atlassian` skill: map Markdown to Confluence.* Use Map Markdown for supported fence languages. Unsupported → `text`, name original language in preceding prose, preserve code. Keep `mermaid` fences for Publish page. Offline Map Markdown omits diagrams and attachments. Other destinations keep fence tags.

## Redirects

|Request|Action|
|---|---|
|Code or tests|Report out of scope.|
|Design decisions, breakdown or approval|*Use `design` skill: resolve decisions or tasks.* Then select route.|
|New investigation|*Use `research` skill: investigate and cite findings.* Then select route.|
|New diagnosis|*Use `diagnosing-bugs` skill: isolate the root cause.*|
|ADR, Concept or glossary term|*Use `architecture-records` skill: record decisions or concepts.* Then select route.|
|Product UI strings|Refer to product copy guidelines.|
