# Monorepo structure

Organize by deployable, not by language. Use this example for a React frontend, Python API, Python-based Bedrock agent runtime and Lambda functions. Adapt names and include only requested or existing components.

```text
repository/
├── AGENTS.md
├── README.md
├── apps/
│   ├── frontend/
│   │   ├── AGENTS.md
│   │   ├── src/
│   │   │   ├── app/
│   │   │   ├── features/
│   │   │   └── shared/
│   │   ├── tests/
│   │   ├── package.json
│   │   └── Dockerfile
│   ├── api/
│   │   ├── AGENTS.md
│   │   ├── src/api/
│   │   │   ├── features/
│   │   │   ├── domain/
│   │   │   └── infrastructure/
│   │   ├── tests/
│   │   ├── pyproject.toml
│   │   └── Dockerfile
│   └── agent/
│       ├── AGENTS.md
│       ├── src/agent/
│       │   ├── workflows/
│       │   ├── tools/
│       │   ├── models/
│       │   └── infrastructure/
│       ├── tests/
│       ├── pyproject.toml
│       └── Dockerfile
├── functions/
│   ├── AGENTS.md
│   ├── event-processor/
│   │   ├── src/event_processor/
│   │   ├── tests/
│   │   └── pyproject.toml
│   └── task-trigger/
│       ├── src/task_trigger/
│       ├── tests/
│       └── pyproject.toml
├── packages/
│   ├── python-common/
│   │   ├── src/
│   │   └── pyproject.toml
│   └── typescript-common/
│       ├── src/
│       └── package.json
├── contracts/
│   ├── openapi/
│   └── events/
├── infrastructure/
│   └── terraform/
│       ├── modules/
│       └── environments/
│           ├── dev/
│           └── prod/
├── tests/
│   ├── integration/
│   └── e2e/
├── docs/
│   ├── architecture.md
│   ├── deployment.md
│   ├── concepts/
│   └── adr/
├── .github/workflows/
├── compose.yaml
├── package.json
├── pnpm-workspace.yaml
├── pnpm-lock.yaml
├── pyproject.toml
└── uv.lock
```

## Boundaries

| Area | Owns |
|---|---|
| Apps | Independent application entry points, domain logic and deployment artifacts |
| Functions | Independently packaged Lambda handlers |
| Packages | Shared libraries with explicit consumer dependencies |
| Contracts | Versioned OpenAPI and event schemas, generator inputs |
| Infrastructure | Terraform modules and environment composition |
| Tests | Cross-deployable integration and end-to-end scenarios |
| Docs | Architecture, deployables, decisions and project concepts |

Application and function modules depend on shared packages, not another deployable's internals. Communicate across deployables through explicit APIs, messages or events. Keep Terraform resource definitions separate from runtime implementation. Share only established reusable capabilities; avoid catch-all common packages.

## Workspace configuration

- Prefer uv workspaces for compatible Python apps, functions and libraries: root workspace metadata and one `uv.lock`; each member has its own `pyproject.toml`, unique package name and declared dependencies. Register only real Python project directories. Separate projects with incompatible runtime or dependency requirements instead of forcing a shared lock.
- Prefer pnpm workspaces for JavaScript and TypeScript members: root workspace metadata and `pnpm-lock.yaml`; each member owns its manifest. Register only real Node projects.
- Apply Python and React setup to selected members. Keep language-specific lint, type, architecture and test commands scoped to their real source roots; configure Markdown once at root when Python tooling is present.
- Expose a root quality command that runs every selected member's static gate and repository-level Markdown checks. Retain the existing task runner or choose a lightweight root task runner. Keep unit, component, integration and e2e execution separately addressable; combine Allure results without overwriting per-suite outputs.
- Maintain root and deployable-level agent instructions; use the frontend template for the React member. Python API, AgentCore and Lambda instructions describe their actual framework, packaging boundaries, runtime entry points and tests.
- Keep deployment artifacts per deployable and document local startup, build and deployment commands. Add Docker Compose, LocalStack or Terraform configuration only for requested infrastructure or local integration needs.

For a new monorepo initialize requested project metadata and workspaces, then run matching language setup. The tree is a reference, not a requirement to create empty folders. For alignment, inventory current deployables and dependencies first, preserve runtime behavior, build and deployment entry points, update affected references and verify each selected component. Do not deploy cloud resources or introduce a new application framework without a requirement.
