# Syntax

- Use YAML folded scalar `description: >-` for skill frontmatter; indent the description by two spaces.
- Rule first; imperative, active, observable, terse. Sacrifice grammar for concision. Use sentence fragments. Omit filler, implied words and repeated context. Preserve meaning, facts and uncertainty.
- Select the shortest clear wording. Select leading words once; repeat them consistently. One term per concept; one owner per rule.
- Prefer positive instructions; MUST/MUST NOT for hard constraints only. Name actor when not caller.
- Name agents in the format `` `agent name` agent `` for spawn, run, spin-up, leg-up and launch instructions. Omit platform namespaces and placement words.
- Critical constraints: mechanism, failure policy (stop, named fallback or partial result), rationale only when non-obvious. Set freedom by risk.
- One physical line per paragraph, bullet or table cell. Use exact heading titles. Gotchas only for undiscoverable quirks.

| Syntax | Meaning |
|---|---|
| **bold** | Required rule, label, warning |
| *italic* | Skill call |
| `**Done when:**` | Correct bold-label form for an observable completion check; never a Markdown heading |
| `@camelCase` | Agent-resolved value |
| `{{camelCase}}` | Placeholder; optional hint after pipe |
| `[optional]` | Optional input |
| `a \| b` | Allowed values |
| `literal` | Fixed value, path, command |
| `$snake_case`, `$UPPER_CASE`, `${UPPER}` | Shell variables |

- Templates use `{{camelCase|hint}}` placeholders for required fill guidance and optional omission decisions. Replace every placeholder in rendered output; remove optional placeholders with no value. Use one-sentence HTML comments only for hidden structural or rendering directives.

## Output format

- **Audience:** agent → agent, no human reader → JSON under `Output`. Human reader → Markdown table under `Reply`.
- **Output section:** Match the heading level to the document. Name the format and delivery: inline or saved with path returned. Name the file only if required. Bullet each shape or condition.
- **Single line:** In the producing step or section, write `Return <type> only:` plus the shape in backticks and semicolon-separated conditions. No new heading.

For Markdown tables, list columns in order after `Columns:` as one backticked CSV line, e.g. `a,b,c`; then one bullet per column needing allowed values, content or conditions. For JSON, return one raw object without fences or prose. Specify types, allowed values, and blocked or incomplete results. Use dotted paths, `[]` for arrays, `?` for omission, and `| null` for nullability. Name shapes only as needed; whitespace is unrestricted.

```markdown
## Output

Return JSON only:
- `{ status("complete" | "blocked"), user: { items({ name(string) }[]) }, reason?(string) }`.
- `user.items` is `[]` if none.
- `reason` is required when `status` is `blocked`, omitted otherwise.
```

Return JSON only: `{ status("complete" | "blocked"), user: { items({ name(string) }[]) }, reason?(string) }`; `user.items` is `[]` if none; `reason` is required when `status` is `blocked`, omitted otherwise.

## Skill calls

Italicize executable calls: a verb that fits (Use, Run, Follow), `skill-name` skill, and 3–5 context words taken from the skill's description (its trigger terms) to strengthen triggering. No "load and follow" boilerplate, no copied description. Every form loads the skill per the Loading rule below. Items are named parts a skill indexes (principles, rules, checks). When the skill holds such a list, name every required item in the call; item names extend the call beyond the 3–5 words. Pick the form by what the caller knows:

| Case | Form |
|---|---|
| Whole skill | *Use `skill-name` skill: \<3–5 context words\>.* |
| Route | *Run `skill-name` skill: route `route-name`, \<3–5 words\>.* Inferred: omit route. |
| Items | *Follow `skill-name` skill: `Item A`, `Item B`.* Index match: \<3–5 words\> replace the names. Conditional: add a When → item table. |
| Distributed | Declare once in **Follow skills**; steps cite `Item A`, loaded via `skill-name` skill at step start. |

Example (conditional): *Follow `principles` skill: `Fix root causes`, `Prove it works`.* `diagnosing` → `Fix root causes`; `before completion` → `Prove it works`.

**Repeated dependencies:** a **Follow skills** section names the dependency skills once: "For every call to the `a` or `b` skill, load and follow its skill content in full and the selected route procedure. Read required resources before acting. Reuse complete content already loaded for the same revision." Then use compact calls: *Run `skill-name` skill: route `route-name`, \<3–5 words\>.* Workers without that section in context get standalone calls.

- Item names are exact and backticked, as in the target's index. Re-evaluate index-match, conditional, and distributed items at phase changes. A missing item blocks only its dependent decision.
- Honor an explicit valid route; unknown route → report it and the available routes; never substitute.
- Loading means reading the full skill and selected route procedure through the runtime; names, descriptions, or summaries are not loading. Missing required content blocks dependent work; report it. Reload after context loss or file changes.
- **Placement:** call at the step that needs the skill, behind an observable condition ("Before completion, …"), never only in a preamble; that step's `**Done when:**` includes the skill and selected route fully read.
- **Caller boundary:** invoke the capability and pass caller-owned inputs, conditions and output needs. Never copy the called skill's internal workflow, rationale, resources, state or failure mechanics into the caller.
- **Deterministic triggers:** a skill that must always apply gets a stronger trigger than its description: path-scoped instruction stub (`applyTo` → call), `AGENTS.md` rule, or runtime hook.
- **Rationale:** caller-side only; optional `(because …)` after the italicized call. State one non-obvious reason for choosing the skill or route. Never carry called-skill requirements or internal rationale. Put conditions before the call and caller-owned constraints beside it. Omit generic benefits.
- Human slash examples, descriptions, and citations keep natural form.
- Skills are instruction documents, not programming languages. Do not invent control-flow syntax, pseudo-code, function signatures or hidden state machines.
