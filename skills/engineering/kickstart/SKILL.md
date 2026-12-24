---
name: kickstart
description: >-
  Bootstrap or align Python projects, React TypeScript frontends, mixed monorepos and Behave e2e suites with feature modules, workspace layout, strict typing, repository-local quality gates, tests and agent conventions.
disable-model-invocation: true
---

# Kickstart

Bootstrap or align a repository's structure, tooling and agent instructions. Keep each deployable independently buildable.

## Routing

| Route | Select when | Read fully |
|---|---|---|
| `python` | Python project or selected Python workspace member | [Python setup](references/python.md) |
| `react` | React TypeScript frontend | [React structure](references/react-structure.md), [React toolchain](references/react-toolchain.md) |
| `monorepo` | Multiple independently deployable applications in one repository | [Monorepo structure](references/monorepo.md), plus the matching language references above |
| `e2e` | Behave end-to-end suite with API and GUI adapters, on its own or added to any project | [E2E suite](references/e2e.md) |

The `e2e` route is independent: run only its steps, and select it only when a Behave or end-to-end suite is requested. Other routes do not add it.

Honor the requested route; otherwise infer from the target and scope. Ask only when the target or route is ambiguous.

## Workflow

1. Resolve the Git repository, target directories, existing metadata, runtime versions, package managers, source roots, conventions and verification commands. Select the route and load matching references.
2. Bootstrap requested new projects or align existing components within scope. Reuse compatible tooling, preserve public contracts and deliberate overrides, and report conflicts before replacing rules. For legacy alignment, record baseline failures before moving code or changing tools.
3. Configure the selected toolchain using the matching merge inputs below. Install dependencies locally and retain the generated lockfiles. Scope checks to maintained sources; keep generated and vendored outputs out of lint and formatting.
4. Merge agent instructions at the applicable project or workspace root. Adapt paths, conventions and commands; preserve unrelated instructions.
5. Document the resulting structure, tools, commands, upstream references and exceptions in the target README. Add CI integration only when requested. Run configured checks, builds and applicable tests; distinguish existing failures from new failures. Repeat invocation without duplicating configuration or dependencies.

| Route | Merge inputs |
|---|---|
| Python | [Quality](templates/python/pyproject.toml), [architecture](templates/python/import-linter.toml) when boundaries are defined, [Markdown](templates/python/markdown.toml) and [checker](templates/python/check-markdown.py) |
| React | [Dependency rules](templates/react/dependency-cruiser.cjs), [frontend agent instructions](templates/react/AGENTS.md) |
| Monorepo | [Workspace agent instructions](templates/monorepo/AGENTS.md), matching language templates |
| E2E | [Suite agent instructions](templates/e2e/AGENTS.md) |

**Done when:** Structure, configurations, commands and documentation agree; configured checks run and violations or blockers are reported. Leave target changes uncommitted unless requested.

## Reply

Return Markdown inline: selected route, bootstrapped or aligned structure, installed and retained tools, changed files, commands, verification results and blockers.
