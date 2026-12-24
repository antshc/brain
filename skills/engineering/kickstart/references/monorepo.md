# Monorepo structure

Keep deployables under one `src/` directory and tests under one `tests/` directory, grouped by application then test kind. The frontend is self-contained: app code in `src/frontend/src/`, tests in `src/frontend/tests/`. Adapt this example for a React frontend, Python API, Python-based Bedrock agent and Lambda functions. Include only requested or existing components.

```text
repository/
├── src/
│   ├── frontend/
│   │   ├── src/
│   │   │   ├── app/
│   │   │   ├── features/
│   │   │   ├── shared/
│   │   │   └── main.tsx
│   │   ├── tests/
│   │   │   ├── unit/
│   │   │   ├── component/
│   │   │   └── e2e/
│   │   ├── AGENTS.md
│   │   ├── package.json
│   │   └── pnpm-lock.yaml
│   ├── api/
│   │   ├── features/
│   │   ├── domain/
│   │   └── infrastructure/
│   ├── agent/
│   │   ├── workflows/
│   │   ├── tools/
│   │   ├── models/
│   │   └── infrastructure/
│   ├── functions/
│   │   ├── event_processor/
│   │   └── task_trigger/
│   └── shared/
├── tests/
│   ├── api/
│   │   ├── unit/
│   │   ├── component/
│   │   └── integration/
│   ├── agent/
│   │   ├── unit/
│   │   ├── component/
│   │   └── integration/
│   ├── functions/
│   │   ├── unit/
│   │   └── integration/
│   ├── shared/
│   │   └── unit/
│   └── system/
│       ├── integration/
│       └── e2e/
├── contracts/
├── terraform/
├── tools/
├── docs/
├── .github/
├── AGENTS.md
├── README.md
├── compose.yaml
├── pyproject.toml
└── uv.lock
```

Keep frontend assets, entry points, TypeScript, Vite, test runner and lint configuration in `src/frontend/`. Keep app code in its `src/` and tests in its `tests/`. Use component-level `AGENTS.md` and deployment artifacts where needed.

## Boundaries

| Area | Owns |
|---|---|
| `src/frontend/` | Self-contained React app, its shared UI, hooks, utilities and tests |
| `src/api/` | API entry points, features, domain and infrastructure |
| `src/agent/` | Agent workflows, tools, models and infrastructure |
| `src/functions/` | Independently packaged Lambda handlers |
| `src/shared/` | Reusable Python code only |
| `contracts/` | OpenAPI and event schemas, generator inputs |
| `terraform/` | Cloud resource provisioning |
| `tools/` | Repository development and automation tooling; not deployed |
| `tests/` | Python and cross-deployable tests grouped by application and kind |
| `docs/` | Architecture, deployables, decisions and project concepts |

Python deployables may depend on `src/shared/`; shared code never depends on deployables. Do not import another deployable's internals. Communicate across deployables through explicit APIs, messages or events. Keep frontend code independent of Python shared code.

## Tests

| Kind | Scope |
|---|---|
| Unit | Isolated business logic |
| Component | Application behavior with mocked external integrations |
| Integration | Real infrastructure or external integration boundaries |
| E2E | Complete user or business workflows |

Place frontend tests in `src/frontend/tests/<kind>/` and other application tests in `tests/<application>/<kind>/`. Use `tests/system/` for workflows involving multiple deployables. A requested [Behave suite](e2e.md) lives in `tests/system/e2e/`; it is separate from `src/frontend/tests/e2e/`. Keep fixtures and support utilities under the relevant application or test kind. Configure test discovery, import resolution and lint paths for this layout.

## Tooling

- Prefer one root uv project and lockfile for compatible Python deployables. Configure package discovery from `src/` and include only intended Python packages. Scope Python quality checks and tests to Python directories. Use per-deployable packaging or workspace members when independent dependency requirements need them; verify each deployment artifact contains only its required runtime dependencies. Separate incompatible projects rather than forcing a shared lock.
- Keep pnpm manifest, dependencies, lockfile and tooling in `src/frontend/`. A single frontend needs no root pnpm workspace. Retain an existing workspace when other Node projects require it.
- Apply matching language setup with monorepo paths taking precedence over the standalone layouts. Configure frontend routing from `src/app/routes/`, source aliases from `src/`, and Dependency Cruiser paths for `src/app/`, `src/features/` and `src/shared/`. Configure Vitest, Playwright and TypeScript to discover and resolve tests in `tests/` from the frontend root.
- Expose a root quality command that runs Python and frontend static gates and repository-level Markdown checks once. Keep test kinds and applications separately addressable; combine Allure results without overwriting per-suite outputs.
- Maintain root and deployable-level agent instructions; adapt frontend instructions to `src/frontend/tests/`. Document the real runtime entry points, packaging, build, local startup and deployment commands. Add Docker Compose, LocalStack or Terraform configuration only for requested infrastructure or local integration needs.

For a new monorepo initialize requested project metadata, then run matching language setup. The tree is a reference, not a requirement to create empty folders. For alignment, inventory deployables and dependencies first, preserve runtime behavior and deployment entry points, update affected references and verify each selected component. Do not deploy cloud resources or introduce a new application framework without a requirement.
