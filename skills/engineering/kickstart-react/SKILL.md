---
name: kickstart-react
description: >-
  Bootstrap or align a React TypeScript SPA for long-term development with feature modules, Vite, TanStack, strict typing, repository-local quality gates, tests and agent conventions.
disable-model-invocation: true
---

# Kickstart React

Bootstrap a new React frontend or align an existing one. Keep the frontend independently buildable against a separate backend API.

## Workflow

1. Resolve the target Git repository and frontend root. Discover existing applications, Node version, package manager, architecture, configurations and commands. Ask which frontend to align only when the target is ambiguous.
2. Follow [project structure](references/project-structure.md). For a new frontend, scaffold the router-only TanStack SPA with TypeScript and Vite. For alignment, retain existing compatible tooling and move code toward the feature architecture without changing behavior or public contracts. Report incompatible architectural or tooling changes before replacing them.
3. Apply [toolchain and verification](references/toolchain.md). Install missing dependencies locally, merge configuration, retain the lockfile and expose quality and test commands. Adapt [dependency rules](templates/dependency-cruiser.cjs) to the actual source roots and aliases.
4. Merge [agent instructions](templates/AGENTS.md) into the target frontend's `AGENTS.md`; adapt paths and commands to the resulting project. Preserve unrelated instructions and align conflicting local practice references with the chosen tools.
5. Document the stack, structure, commands, upstream references and known exceptions in the target README. Add CI integration only when requested. Run individual checks, the aggregate gate and applicable tests; distinguish existing failures from changes introduced by alignment. Repeat invocation without duplicating configuration or dependencies.

**Done when:** The application builds, quality gates and applicable tests run, module boundaries are enforced, and the README and agent instructions match the installed project. Leave target changes uncommitted unless requested.

## Reply

Return Markdown inline: bootstrapped or aligned structure, installed and retained tools, changed files, commands, verification results and blockers.
