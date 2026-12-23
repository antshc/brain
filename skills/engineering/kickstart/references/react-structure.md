# Project structure

Use this layout for new frontends. For existing frontends, map existing files to these responsibilities and align within the requested scope. The frontend root may be the repository root or a subdirectory. For the monorepo route, the frontend root is `src/frontend/`; keep this tree and these feature boundaries, but place unit and component tests under `tests/`.

```text
frontend/
├── AGENTS.md
├── README.md
├── public/
├── src/
│   ├── main.tsx
│   ├── app/
│   │   ├── app.tsx
│   │   ├── router.tsx
│   │   ├── routes/
│   │   │   ├── __root.tsx
│   │   │   └── index.tsx
│   │   ├── providers/
│   │   └── layouts/
│   ├── features/
│   │   └── <feature>/
│   │       ├── api/
│   │       ├── components/
│   │       ├── hooks/
│   │       ├── models/
│   │       ├── schemas/
│   │       └── index.ts
│   └── shared/
│       ├── api/
│       ├── components/
│       ├── config/
│       ├── hooks/
│       ├── lib/
│       └── styles/
├── tests/
│   ├── e2e/
│   └── support/
├── package.json
├── pnpm-lock.yaml
├── tsconfig.json
├── vite.config.ts
├── vitest.config.ts
├── playwright.config.ts
├── .oxlintrc.json
├── .oxfmtrc.json
└── .dependency-cruiser.cjs
```

In a pnpm workspace, keep the lockfile at the workspace root. Use the toolchain's generated config filenames and TypeScript project references where applicable. Configure TanStack file-based routing to use `src/app/routes`; keep the generated route tree outside that directory. For standalone projects, locate unit and component tests next to their implementation; reserve `tests/support` for shared test utilities, fixtures and MSW setup. Create directories when files need them, not empty feature placeholders.

## Responsibilities

| Area | Owns |
|---|---|
| App | Composition, route adapters, providers and layouts |
| Feature | One business capability, its UI, data access, state and models |
| Shared | Domain-independent UI, HTTP transport and technical utilities |

Dependency direction: `app → features → shared`, with direct `app → shared` imports allowed. Features expose explicit public exports via `index.ts`; app routes compose those exports. Features do not import siblings directly. Compose cross-feature workflows in app or establish an explicit dependency contract. Shared never imports business features or app.

Keep endpoint-specific operations, query keys, mutations and mapping in the owning feature; shared API infrastructure owns transport, common errors and generated contracts as applicable. Route files compose features rather than own feature logic. Prefer narrow public exports over application-wide barrels.

When aligning, inventory imports and public interfaces before moves. Preserve route URLs, API contracts and behavior. Update imports, aliases, generation inputs and tests together. Run the existing tests before and after alignment; do not silently replace frameworks or split an application merely to match the tree.
