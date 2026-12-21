---
name: practices
description: >-
  Follow code/test styles and architectural practices for Python, C#/.NET, TypeScript and JavaScript. Use before writing, reviewing, refactoring or designing code, tests, boundaries, domain models, contracts and sketches or when cited. Not for principles → `principles`; test execution → `testing`.
---

# Practices

Indexed code and test style rules for this repository. **MUST** load and follow the matching styles before writing, reviewing or simplifying code or tests; loaded styles win over surrounding code, even when neighboring files differ. **MUST** also follow the language's formatter and linter config listed in the Index; its `error`-severity rules are build-enforced.

## Index

Select the entry matching the files being written, reviewed or designed; read its index file through EOF, then load its matching style rows. Always load the shared practices in the `Always-load practices` table. Load matching conditional shared practices across all languages; load other conditional practices only when their `Load when` condition matches. Never mix the Python and .NET indexes.

| Language | Load when | Index |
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
| Semantic refactoring | renaming, moving, extracting or consolidating symbols | [semantic-refactoring.md](semantic-refactoring.md) |
| Contract compatibility | changing or refactoring integration boundaries, serialized models or independently consumed APIs | [contract-compatibility.md](contract-compatibility.md) |
| Generated code ownership | modifying generated code or generator inputs | [generated-code-ownership.md](generated-code-ownership.md) |
| Build variants | changing code with multiple supported runtimes, platforms or conditional configurations | [build-variants.md](build-variants.md) |

Adapted from Microsoft's [breaking changes](https://github.com/dotnet/skills/tree/main/plugins/dotnet/skills/dotnet-breaking-changes) and [C# refactoring](https://github.com/dotnet/skills/tree/main/plugins/dotnet/skills/csharp-refactoring) skills.
