# Toolchain and verification

## Bootstrap

For new applications use a supported Node LTS release compatible with the selected packages and pnpm. Run `npx @tanstack/cli create --router-only` from the appropriate parent directory, selecting TypeScript, Vite and file-based routing. Use the existing Git repository rather than creating a nested one. For alignment, retain existing compatible tooling and apply the reference structure without changing behavior or public contracts. Select compatible supported releases and retain the resulting lockfile. In a pnpm workspace use the root lockfile; do not create a nested workspace.

| Area | Configure |
|---|---|
| Routing | TanStack Router with type-safe route parameters and search parameters; generate the route tree before checks that consume it |
| Server state | TanStack Query and a shared QueryClient provider |
| TypeScript | Strict mode, no unchecked indexed access, explicit optional property semantics, no emit for type checks; preserve separate app and tooling tsconfigs |
| Lint | Oxlint with React, TypeScript, hooks, accessibility and applicable unsafe-type rules; enable type-aware lint when supported by the installed version |
| Format | Oxfmt; configure non-mutating checks and separate write commands |
| Architecture | Dependency Cruiser; merge the bundled rule template and configure actual TypeScript alias resolution |
| Tests | Vitest, React Testing Library, MSW for API-boundary mocks, Playwright for browser tests |
| Reporting | Allure Vitest and Allure Playwright adapters with separate results directories |

Install tools as project dependencies, not globally. Use the existing package manager and equivalent tools in established projects. Verify installed tool versions and CLI flags against their documentation; retain existing specialized lint rules when migration would remove coverage. Exclude generated routes, generated clients, dependency folders, distribution files and test-report output from formatting and lint as appropriate; retain type checking for generated contracts consumed by the application.

Add React Hook Form and Zod for forms or runtime validation, Zustand for genuinely shared client-only state, and an OpenAPI client generator when a backend specification exists. Generate contracts from the API specification rather than hand-editing generated types. Leave the UI library and authentication integration to project requirements.

## Commands

Merge scripts into `package.json` or existing task tooling. Use actual project paths and installed command variants. For the monorepo route, use the flat frontend source directories and centralized test roots instead of the standalone command paths below.

| Script | Example command |
|---|---|
| dev | `vite` |
| build | `tsc -b && vite build` |
| lint | `oxlint src tests` |
| format:check | `oxfmt --check` |
| format | `oxfmt --write` |
| typecheck | `tsc -b` with no-emit project configurations |
| architecture | `depcruise --config .dependency-cruiser.cjs src` |
| test | `vitest run` |
| test:e2e | `playwright test` |

Configure `check` to run lint, formatting, types and architecture using the project's package manager. Keep build and test commands separate. Configure routing generation as needed before standalone type checking, including on clean checkouts. Preserve existing scripts and equivalent verification coverage.

## Verification

- Install from the lockfile and run the quality commands, build and configured test suites.
- For a new SPA, create one minimal route with a component test and a Playwright smoke test. Verify it runs without a backend; introduce MSW handlers when an API contract exists.
- Verify architecture rules against permitted imports and a temporary prohibited import; remove the probe afterward.
- Verify Allure adapters emit results for their respective suites. Record unmet prerequisites, such as unavailable browsers, rather than reporting unrun tests as passing.
- For legacy adoption, report baseline violations and agree on a temporary advisory gate if full enforcement requires separate remediation.

## Documentation

- [Oxlint](https://oxc.rs/docs/guide/usage/linter)
- [Oxfmt](https://oxc.rs/docs/guide/usage/formatter/cli)
- [Dependency Cruiser](https://github.com/sverweij/dependency-cruiser)
- [TanStack Query](https://tanstack.com/query/latest/docs/framework/react/overview)
- [Allure Vitest](https://allurereport.org/docs/vitest/)
- [Allure Playwright](https://allurereport.org/docs/playwright/)
