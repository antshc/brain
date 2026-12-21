---
name: practices
description: >-
  Follow code/test styles and architectural practices for Python, TypeScript and JavaScript. Use before writing, reviewing, refactoring or designing code, tests, boundaries, domain models, contracts and sketches or when cited. Not for principles → `principles`; test execution → `testing`.
---

# Practices

Indexed code and test style rules for this repository. **MUST** load and follow matching styles before writing, reviewing or simplifying code or tests.

## Index

Read the matching index through EOF, then load every matching style and architectural practice. Load matching conditional shared practices across all languages.

| Language | Load when | Index |
|---|---|---|
| Python | writing, reviewing, simplifying or designing `.py` code, tests, modules, domain models or contracts | [python/index.md](python/index.md) |

TypeScript and JavaScript have no style file; follow their lint config:

| Style | Load when | File |
|---|---|---|
| TypeScript, JavaScript (frontend) | writing or reviewing `*.ts`, `*.tsx`, `*.js` | `package.json`, `tsconfig*.json`, Prettier and ESLint config |
| JavaScript (`.mjs` runtime tools) | writing or reviewing `*.mjs` | `eslint.config.mjs` |

## Conditional shared practices

| Practice | Load when | File |
|---|---|---|
| Semantic refactoring | renaming, moving, extracting or consolidating symbols | [semantic-refactoring.md](semantic-refactoring.md) |
| Contract compatibility | changing or refactoring integration boundaries, serialized models or independently consumed APIs | [contract-compatibility.md](contract-compatibility.md) |
| Generated code ownership | modifying generated code or generator inputs | [generated-code-ownership.md](generated-code-ownership.md) |
| Build variants | changing code with multiple supported runtimes, platforms or conditional configurations | [build-variants.md](build-variants.md) |

Adapted from Microsoft's [breaking changes](https://github.com/dotnet/skills/tree/main/plugins/dotnet/skills/dotnet-breaking-changes) and [C# refactoring](https://github.com/dotnet/skills/tree/main/plugins/dotnet/skills/csharp-refactoring) skills.
