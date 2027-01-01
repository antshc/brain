---
name: practices
description: >-
  Follow code/test styles and architectural practices for Python, C#/.NET, TypeScript and JavaScript. Use before writing, reviewing, refactoring or designing code, tests, boundaries, domain models, contracts and sketches or when cited. Not for principles → `principles`; test execution → `testing`.
---

# Practices

Indexed code and test style rules for this repository. **MUST** load and follow the matching styles before writing, reviewing or simplifying code or tests. **MUST** also follow the language's formatter and linter config listed in the Index; its `error`-severity rules are build-enforced.

When rules conflict, apply this order:

1. Direct user task instructions.
2. Existing project conventions: repository instructions and Concepts, then local conventions in touched files.
3. Loaded practices.

**MUST** apply styles to the code a change adds; statements it edits keep their naming and layout.

When a user correction names one instance, **MUST** fix every instance the change added, including same-named members in other projects.

For a new or changed boundary, **MUST** specify operations, inputs, outputs, semantics and failure behavior before implementing either side.

## Change scope

Applies to every language. An explicit task request overrides it.

- **MUST** change only what the requirement or a failing build or test needs.
- **MUST** refactor only when the change cannot be made correctly or tested without it, or would otherwise copy a business rule or case logic; when committing, commit it separately.
- **MUST NOT** reformat, rename, move, reorder or simplify existing code on the way. Preserve BOM, line endings, final newline and blank lines.
- **MUST** keep existing tests' names, order, setup and mocking style; edit only what the new behavior breaks.
- **MUST** remove what the change made unused; leave and report other dead code.
- **SHOULD** use a guard clause instead of wrapping existing code in a new block.

## Index

Select the entry matching the files being written, reviewed or designed. For an index entry, read the index file through EOF, then load its matching style rows. For a config entry, read and follow every listed config. Load matching conditional shared practices across all languages; load other conditional practices only when their `Load when` condition matches. Never mix the Python and .NET indexes.

| Language | Load when | Index or config |
|---|---|---|
| Python | writing, reviewing, simplifying or designing `.py` code, tests, modules, domain models or contracts | [python/index.md](python/index.md) |
| .NET | writing, reviewing, simplifying or designing `.cs` code, tests, modules, domain models or contracts | [dotnet/index.md](dotnet/index.md) |

TypeScript and JavaScript have no style file; follow their lint config:

| Style | Load when | File |
|---|---|---|
| TypeScript, JavaScript (frontend) | writing or reviewing `*.ts`, `*.tsx`, `*.js` | `.prettierrc`, `eslint.config.js`, `tsconfig*.json` |
| JavaScript (`.mjs` runtime tools) | writing or reviewing `*.mjs` | `eslint.config.mjs` |

## Conditional shared practices

| Practice | Load when | File |
|---|---|---|
| Change safety | renaming, moving or consolidating symbols; changing integration contracts, serialized models or consumed APIs; touching generated code or its inputs, or a build changes it; code with several runtimes, platforms or conditional configurations | [change-safety.md](change-safety.md) |
| Design sketch | task includes or references a design sketch or module map | [design-sketch.md](design-sketch.md) |

Adapted from Microsoft's [breaking changes](https://github.com/dotnet/skills/tree/main/plugins/dotnet/skills/dotnet-breaking-changes) and [C# refactoring](https://github.com/dotnet/skills/tree/main/plugins/dotnet/skills/csharp-refactoring) skills.
