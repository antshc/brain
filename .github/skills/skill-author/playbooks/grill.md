# Grill

Own the interview and the skill brief; write nothing until handoff.

## Interview

Walk the tree in order; skip a question the input or environment answers. Look up before asking: existing plugins and skills, naming families, collisions, neighbouring skills, repository instructions. Ask one question at a time so "yes" accepts the recommendation:

```markdown
❓ **Q<n>** - **<title>**: <question>

- **A** (Recommended) <option>
- **B** <option>

➡️ <recommended answer and reason>
```

Record each answer in the brief; rebuild later questions when an answer changes earlier ones. Unanswered questions stay open.

| # | Topic | Recommend by |
|---|---|---|
| 1 | **Purpose**: one phrase | More than one phrase → propose a split |
| 2 | **Invocation**: model or user; callers | Model if an agent or skill must reach it; else user |
| 3 | **Triggers**: 2–5 user phrases | One per branch; collapse synonyms |
| 4 | **Inputs**: source, required, missing handling | Derive from environment over asking |
| 5 | **Output**: artifacts, format, location, no-result, incomplete | Explicit outcome per edge case |
| 6 | **Composition**: blocks, routes, tactics, resources | Per Composition in structure.md |
| 7 | **Steps**: with completion conditions | Checkable *Done when* per step |
| 8 | **Constraints**: MUST/MUST NOT, failure policy | Fail closed for mandatory mechanisms |
| 9 | **Gotchas**: external quirks | Only what is not findable by looking |
| 10 | **Placement**: plugin or folder, name | Existing plugin and verb-prefix family first |

## Brief

```markdown
# Skill brief: {{name}}

- Purpose: {{one phrase}}
- Target: {{folder}}; new plugin: {{yes|no}}
- Invocation: {{model|user}}; callers: {{callers}}
- Triggers: {{phrases}}
- Inputs: {{name, source, required|optional, missing handling}}
- Output: {{artifacts}}; no result: {{outcome}}; incomplete: {{outcome}}
- Composition: {{blocks, routes, tactics, resources with reasons}}
- Steps: {{outline with completion conditions}}
- Constraints: {{rule, failure policy}}
- Gotchas: {{items|none}}
- Assumptions and open items: {{items|none}}
```

## Handoff

Print the filled brief; every field holds a value, `none`, or an assumption. Only the user confirms or ends the interview. Confirmed → save to the session workspace (or print) and run Write as a new skill with the brief. Ended early → report the brief.
