# Syntax

- Use YAML folded scalar `description: >-` for skill frontmatter; indent the description by two spaces.
- Rule first; imperative, active, observable, terse. Sacrifice grammar for concision; delete sentences that do not change behavior.
- One term per concept; one owner per rule. Prefer positive instructions; MUST/MUST NOT for hard constraints only. Name actor when not caller.
- Critical constraints: mechanism, failure policy (stop, named fallback or partial result), rationale only when non-obvious. Set freedom by risk.
- One physical line per paragraph, bullet or table cell. Use exact heading titles. Gotchas only for undiscoverable quirks.

| Syntax | Meaning |
|---|---|
| **bold** | Required rule, label, warning |
| *italic* | Skill call |
| `@camelCase` | Agent-resolved value |
| `{{camelCase}}` | Placeholder; optional hint after pipe |
| `[optional]` | Optional input |
| `a \| b` | Allowed values |
| `literal` | Fixed value, path, command |
| `$snake_case`, `$UPPER_CASE`, `${UPPER}` | Shell variables |

- Templates MAY use one-sentence HTML comments to clarify or override higher-level authoring rules when needed; otherwise keep rules visible.

## Conditional sections

Prefer a compact applicability table naming sections when rules load conditionally; omit it for unconditional or dynamically selected probes.

```markdown
| Section | Apply when |
|---|---|
| {{section A}} | {{condition A}} |
| {{section B}} | {{condition B}} |

## {{section A}}

{{rules}}
```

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
- **Placement:** call at the step that needs the skill, behind an observable condition ("Before completion, …"), never only in a preamble; that step's *Done when* includes the skill and selected route fully read.
- **Deterministic triggers:** a skill that must always apply gets a stronger trigger than its description: path-scoped instruction stub (`applyTo` → call), `AGENTS.md` rule, or runtime hook.
- **Rationale:** optional `(because …)` in plain text after the italicized call, applying to every form; one short clause only for a non-obvious skill or route choice, unusual constraint, or required evidence. It explains, never carries requirements: conditions go before the call, mandatory behavior in the call or adjacent constraints. Omit generic benefits.
- Human slash examples, descriptions, and citations keep natural form.
