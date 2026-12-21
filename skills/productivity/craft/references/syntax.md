# Syntax

- Use YAML folded scalar `description: >-` for skill frontmatter; indent the description by two spaces.
- Rule first; imperative, active, observable, terse. Sacrifice grammar for concision. Use sentence fragments. Omit filler, implied words and repeated context. Preserve meaning, facts and uncertainty.
- Select the shortest clear wording. Select leading words once; repeat them consistently. Consolidate equivalent instructions; one term per concept, one owner per rule.
- Omit engineering practices models reliably follow by default. Remove overly defensive rules.
- Guide reasoning through goals, decision criteria and constraints. Leave execution details to the model unless correctness requires a specific procedure.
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
| `{{camelCase; guidance}}` | Placeholder with optional fill guidance |
| `[optional]` | Optional input |
| `a \| b` | Allowed values |
| `literal` | Fixed value, path, command |
| `$snake_case`, `$UPPER_CASE`, `${UPPER}` | Shell variables |

- Templates use `{{camelCase; guidance}}` placeholders for required fill guidance and optional omission decisions. Replace every placeholder in rendered output; remove optional placeholders with no value. Use one-sentence HTML comments only for hidden structural or rendering directives.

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

Italicize executable calls: *Use `skill-name` skill: \<3–5 context words\>.* Choose a fitting verb (Use, Run, Follow) and describe the requested work in prose using trigger terms from the skill's description. Let the skill select its procedure; omit internal procedure labels, copied descriptions and "load and follow" boilerplate.

- **Items:** Append only specifically required indexed items (principles, rules, checks) after a semicolon, using exact backticked names. Extend the call prose to load any additional indexed items that match the request. Put conditional items in a When → item table; reassess matches when the task or phase changes.
- **Repeated calls:** Declare shared invocation and grounding prose once in **Grounding and Reassessment**. Each dependent step references that entry by skill name and adds only its specific task, instruction or item names. Give workers without the declaration standalone calls.

**Example:** In **Grounding and Reassessment**, declare *Read invoked `principles` skill and selected references through EOF before dependent work. Load applicable repository instructions and index entries for principles, practices, concepts, code style, and testing. Reassess when the task, phase, or touched language changes.* At diagnosis: "From `principles` in **Grounding and Reassessment**, use `Fix root causes`." Before completion: "From `principles` in **Grounding and Reassessment**, use `Prove it works`."

- **User choice:** Honor a valid procedure explicitly requested by the user. Report unknown choices and available options; never substitute.
- **Loading:** Load the full skill through the runtime. Read its applicable procedure, selected items and required resources before acting. Names, descriptions and summaries do not count. Reuse complete content from the same revision; reload after context loss or file changes. Report missing content; block only dependent work.
- **Placement:** Invoke at the start of the dependent step, inline or by reference, not in a preamble. Put observable conditions before the call or reference; the step's `**Done when:**` confirms required content was read.
- **Caller boundary:** invoke the capability and pass caller-owned inputs, conditions and output needs. Never copy the called skill's internal workflow, rationale, resources, state or failure mechanics into the caller.
- **Subagent prompt file:** a subagent prompt kept as a separate file in the skill is self-contained. No links or section names into the skill's other files; the orchestrator passes needed files as pointers under `Inputs`. Reach other skills by skill call, never by file.
- **Deterministic triggers:** a skill that must always apply gets a stronger trigger than its description: path-scoped instruction stub (`applyTo` → call), `AGENTS.md` rule, or runtime hook.
- **Rationale:** caller-side only; optional `(because …)` after the italicized call. State one non-obvious reason for the choice, not called-skill requirements, internal rationale or generic benefits. Keep caller-owned constraints beside the call.
- Human slash examples, descriptions, and citations keep natural form.
- Skills are instruction documents, not programming languages. Do not invent control-flow syntax, pseudo-code, function signatures or hidden state machines.
