# Skills

- One purpose; choose simple inline workflow, routed playbooks for distinct substantial outcomes, or indexed reference for reusable rules. Use loops for repeat-until work, tactics for situational techniques, scripts for fragile deterministic work, templates for rendering. Separate shared capabilities into skills.
- Frontmatter: lowercase hyphenated name matching folder, ≤64 chars. Description: imperative outcome → 2–5 unique user trigger phrases → redirect overlapping requests; 60–300 chars, max 1024. User-only → `disable-model-invocation: true`, what sentence only. Use YAML folded `description: >-`; avoid colon, hash, angle brackets, dash punctuation, tabs and leading YAML indicators.
- Inputs: source, required/optional, missing handling. Routes: trigger, procedure, output, ambiguity, continuation and combined order. Tactics: trigger, consumer, result. Critical steps end with observable *Done when* and failure policy.
- Progressive disclosure: shared rules inline; branch-only material conditional. Link every bundled resource directly from SKILL.md, read fully before use; no loading chains. Relative paths from skill root; invoke other skills rather than reading their files. Files over 100 lines need contents; SKILL.md body under 300 lines.
- Prefer minimal examples over templates when both suffice; delete rules evident from either. Use a one-line hidden directive only for extra rendering constraints.
- Output: artifacts, format, order, location; no-result, incomplete and unverified outcomes. Structured outputs use bulleted fields. Completion criteria only when steps do not prove completion; no duplicated checks, test commands, paths or test-only dependencies.
- Multi-part work: map every requirement to implementation, test and documentation; resolve or explicitly defer gaps. Subagent briefs (when authoring a skill that uses them): task, scope, inputs, constraints, output; absolute bundled paths; skill-capable worker for skill calls; no edits for read-only work. Use wf how for codebase lookup; never wrap worker-spawning skills; batch prove claims.

## Checks

Valid frontmatter, name and description; all links resolve; direct conditional pointers; justified files; route and output contracts; skill calls follow Syntax; no unresolved placeholders/directives in produced skills, duplicated meaning or secrets; plugin registration updated.

Evaluation on request: baseline without skill, smallest fixing instruction, rerun; judge traces/artifacts. Test ~20 positive, near-miss and sibling prompts, repeated runs and held-out prompts; cover correctness, constraint compliance, recovery, efficiency and target models.
