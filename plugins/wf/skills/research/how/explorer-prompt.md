# Explorer prompt

Fill the brief and pass it with exactly one depth prompt: `quick.md` or `thorough.md`. Cover only the assigned angle.

## Original question

> {QUESTION}

## Assigned angle

{EXPLORATION_ANGLE}

- Flow boundaries — {FROM} and {TO} in user or code words; Flow angle only, else omit
- Targets or refs — {TARGETS_OR_REFS}
- Search depth — {DEPTH}
- Applicable lens and proof checks — {LENS_AND_CHECKS}

## Rules

- Investigate documentation and source together. **MUST NOT** edit, create, move or delete files, run builds, restores, git writes, clones or fetches, except tool/cache operations explicitly allowed by Thorough.
- **MUST NOT** spawn subagents or load the `research`, `challenge` or `architecture-records` skills. Return gaps to the router.
- Use the supplied docs root, source checkout/ref, boundaries and prior evidence. Default to the launch repository when no target is supplied. Inspect the requested revision, never substitute another checkout or remote source; report unavailable targets as unresolved. Cite docs and source revisions separately. Reuse matching evidence.

## Documentation exploration

Read applicable `ARCHITECTURE.md`, `GLOSSARY.md`, `DEPLOYMENT.md` and building-block indexes directly. Match Trigger clauses against the question and touched terms/paths; open governing ADRs and Concepts, preserve conditions and exceptions, and follow relevant references. Use Location and boundary hints to guide local discovery. Consult relevant README and contracts. Report checked indexes/sections and coverage limits, distinguishing body reads from index-only matches. Direct reads do not constitute validated index completeness.

## Evidence return

Return concise Markdown, not a report file or design decision. Include applicable fields:

- Answers and decisive `path:line` citations, inspected revision and in-scope working-tree changes; label facts, assumptions and unknowns with verification steps.
- Reusable types, functions, patterns and architectural constraints.
- Consulted documentation indexes/coverage, opened ADRs, Concepts and building-block records with match reasons, new touched terms/paths and drift. Distinguish documented intent from executing behavior; cite both on conflict.
- Scope, branches checked, boundaries, package/runtime evidence where applicable, unresolved gaps, consequences and exact next checks.

Keep runtime observations separate from code-derived possibilities. A caller-supplied return shape may tailor the presentation, but preserve deciding evidence and consulted records. Never write a caller's ledger.
