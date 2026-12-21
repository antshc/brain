---
name: practices
description: >-
  Follow code/test styles and architectural practices for Python, TypeScript and JavaScript. Use before writing, reviewing, refactoring or designing code, tests, boundaries, domain models, contracts and sketches or when cited. Not for principles → `principles`; test execution → `testing`.
---

# Practices

Indexed code and test style rules for this repository. **MUST** load and follow matching styles before writing, reviewing or simplifying code or tests.

## Index

Read the matching index through EOF, then load every matching style and architectural practice.

| Language | Load when | Index |
|---|---|---|
| Python | writing, reviewing, simplifying or designing `.py` code, tests, modules, domain models or contracts | [python/index.md](python/index.md) |

TypeScript and JavaScript have no style file; follow their lint config:

| Style | Load when | File |
|---|---|---|
| TypeScript, JavaScript (frontend) | writing or reviewing `*.ts`, `*.tsx`, `*.js` | `package.json`, `tsconfig*.json`, Prettier and ESLint config |
| JavaScript (`.mjs` runtime tools) | writing or reviewing `*.mjs` | `eslint.config.mjs` |
