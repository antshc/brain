# Kickstart React

Bootstraps or aligns a React TypeScript single-page application for medium-to-large projects with a separate backend API. Uses a feature-first architecture adapted from Bulletproof React, with repository-local tooling for developers and coding agents.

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

## Installation

```sh
gh skill install antshc/brain engineering/kickstart-react --agent github-copilot --scope user -f
```

Open Copilot in the target repository and invoke `/kickstart-react`. Specify the frontend directory if the repository has multiple applications.

The skill uses the [reference project structure](references/project-structure.md), configures [tooling and verification](references/toolchain.md), and merges a [frontend AGENTS.md](templates/AGENTS.md). CI integration is optional.

## Commands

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

## Upstream references

- [Bulletproof React repository](https://github.com/alan2207/bulletproof-react): architectural reference.
- [Original React Vite example](https://github.com/alan2207/bulletproof-react/tree/master/apps/react-vite): working application template.
- [Original project structure](https://github.com/alan2207/bulletproof-react/blob/master/docs/project-structure.md): feature organization and dependency direction.
- [TanStack Router starter](https://tanstack.com/router/latest/docs/quick-start): scaffold for new applications.
- [TanStack Router repository](https://github.com/TanStack/router): upstream starter and router implementation.

This skill adapts the architecture rather than copying the example application's dependency versions, UI, authentication, or backend.
