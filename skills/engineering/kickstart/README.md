# Kickstart

Bootstrap or align a Python project, a React TypeScript application, a mixed monorepo, or a Behave end-to-end suite. The skill preserves existing compatible tools and uses repository-local quality gates.

## Installation

```sh
gh skill install antshc/brain engineering/kickstart --agent github-copilot --scope user -f
```

Open Copilot in the target repository and invoke `/kickstart` with an optional route and target directory.

| Invocation | Scope |
|---|---|
| `/kickstart python` | Python project or workspace member |
| `/kickstart react` | React TypeScript application |
| `/kickstart monorepo` | Multiple deployables, shared packages and workspace configuration |
| `/kickstart e2e` | Behave end-to-end suite, independent of the other routes |

The routes can bootstrap new projects or align existing ones. CI integration is optional.

## Python

| Style | Enforcement |
|---|---|
| Pythonic | Ruff naming, imports, annotations, formatting and code smells |
| Strong typing | BasedPyright strict typing, unsafe types and exhaustive variants |
| OOP | Coding instructions for composition, encapsulation and invariants; Ruff detects selected smells |
| DDD | Coding instructions for semantic primitives and value objects; Import Linter enforces declared dependency boundaries |
| Behavior | pytest-bdd for `.feature` specifications and allure-pytest for Allure results |

Poe the Poet provides one verification entry point. Use the existing package manager; uv is preferred for new projects.

Follow [Python setup](references/python.md). Python does not require Node.js for Markdown checks. Architecture checks require real dependency contracts.

### Python commands

| Check | Task |
|---|---|
| Style | `poe lint` |
| Formatting | `poe format` |
| Types | `poe types` |
| Architecture (optional) | `poe architecture` |
| All configured Python static checks | `poe check` |
| Markdown style and repository checks | `poe markdown` |
| Python and Markdown quality gates | `poe quality` |

`poe check` is the Python static quality gate. `poe markdown` is the separate Markdown gate. `poe quality` runs both and is the final project quality task. Poe sequences continue through every configured check and return the combined failure state. For uv projects prefix commands with `uv run`; otherwise run within the project's virtual environment. Formatting checks do not modify files. Tests remain separate.

PyMarkdown checks style. The repository checker verifies tracked Markdown's relative links and images, and requires compact table separator rows such as `|---|:---:|`. It ignores external URLs, fragments, code and runtime placeholders. If a target is generated, record the exact link and reason in `.github/scripts/markdown-link-exceptions.json`, keyed first by source file and then by link destination.

Emphasis uses asterisks (`*text*`), not underscores (`_text_`).

## React

| Responsibility | Default for new projects |
|---|---|
| Application | React, TypeScript, Vite, pnpm |
| Routing and server state | TanStack Router, TanStack Query |
| Code quality | Strict TypeScript, Oxlint, Oxfmt |
| Architecture | Dependency Cruiser |
| Tests | Vitest, React Testing Library, MSW, Playwright |
| Reporting | Allure adapters for Vitest and Playwright |
| Forms and validation | React Hook Form and Zod when needed |
| Client state | Zustand when needed |
| API contracts | Generated TypeScript client when OpenAPI is available |

Existing equivalent tools stay in place unless replacement is requested. The skill does not require a UI library or backend implementation.

Follow the [React structure](references/react-structure.md) and [toolchain](references/react-toolchain.md), then merge the [frontend AGENTS.md](templates/react/AGENTS.md).

### React commands

| Check | Default command |
|---|---|
| Development server | `pnpm dev` |
| Build | `pnpm build` |
| Lint | `pnpm lint` |
| Formatting check | `pnpm format:check` |
| Types | `pnpm typecheck` |
| Dependency boundaries | `pnpm architecture` |
| Static quality gate | `pnpm check` |
| Unit and component tests | `pnpm test` |
| End-to-end tests | `pnpm test:e2e` |

Commands use the project's package manager. Test execution is separate from the static gate. Formatting checks do not modify files.

## Monorepo

Follow the [monorepo structure](references/monorepo.md) and merge the [workspace AGENTS.md](templates/monorepo/AGENTS.md). Keep deployables under `src/`, Python-only shared code under `src/shared/`, and tests under `tests/<application>/<kind>/`. The frontend owns its code, tests, tooling and lockfile in `src/frontend/`, with app code in `src/frontend/src/` and tests in `src/frontend/tests/`. Use root Python metadata and a root quality entry point while preserving independent deployment packaging.

## E2E

A separate Behave test type in `tests/e2e/`, or `tests/system/e2e/` in a monorepo. One scenario runs through an API or a GUI adapter. It does not replace pytest-bdd or the React Playwright tests.

| Responsibility | Default |
|---|---|
| Runner and reporting | Behave, allure-behave |
| GUI and API | Playwright for Python, requests |
| Architecture | Features → steps → facade → adapters → page objects |

Follow the [E2E suite setup](references/e2e.md), then merge the [suite AGENTS.md](templates/e2e/AGENTS.md) for naming, test data and locator style.

## Upstream references

- [Bulletproof React repository](https://github.com/alan2207/bulletproof-react): architectural reference.
- [Original React Vite example](https://github.com/alan2207/bulletproof-react/tree/master/apps/react-vite): working application template.
- [Original project structure](https://github.com/alan2207/bulletproof-react/blob/master/docs/project-structure.md): feature organization and dependency direction.
- [TanStack Router starter](https://tanstack.com/router/latest/docs/quick-start): scaffold for new applications.
- [TanStack Router repository](https://github.com/TanStack/router): upstream starter and router implementation.
- [uv workspaces](https://docs.astral.sh/uv/concepts/projects/workspaces/)
- [pnpm workspaces](https://pnpm.io/workspaces)
- [Behave](https://behave.readthedocs.io/)
- [Allure Behave](https://allurereport.org/docs/behave/)
- [mhunkalo-pm/brain](https://github.com/mhunkalo-pm/brain): source of the E2E adapter architecture and writing rules.

This skill adapts the React architecture rather than copying the example application's dependency versions, UI, authentication, or backend.

Templates are merge inputs, not replacements for existing project configurations.
