# Procedure and output

Steps, completion criteria, output contracts, and subagent briefs.

## Steps and completion criteria

- End every step with a checkable *Done when*, exhaustive where omissions matter ("every modified model accounted for").
- `## Completion criteria`: observable conditions on files, output, or state; omit when step conditions prove the result; never repeat checks across sections. Never name it Verification, Validation, Testing, or Acceptance criteria.
- No test commands, test paths, or test-only dependencies in a skill.
- **Completeness sweep** (multi-part work only): run last; re-read the request; map every obligation through Requirement → Implementation → Test → Documentation; resolve, ask, or defer explicitly before declaring done.

## Output contract

State artifacts, format, order, location, plus: **No result** ("No findings." after a complete pass), **Incomplete** (what is missing; never guess), **Unverified** (marked separately). Structured responses: bulleted field list, no table; add an example only when the list is not enough. Format:

- `status`: `ok` | `blocked`
- `id`, `url`
- `items[]`: each `name`, `tip`; empty when none

## Subagents

Brief subagents in prose: task, scope, inputs, constraints, expected output; pass paths, not copied content, and absolute paths to bundled files. A brief needing a skill names a skill-capable agent (`general-purpose`); forbid edits for read-only work. Codebase lookups use the wf `how` agent unwrapped. Never wrap a worker-spawning skill (`research`, `prove`, `challenge-this`) in a subagent; batch claims into one `prove` call.
