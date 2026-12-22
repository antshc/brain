# Repository instructions

## Boundaries

- Organize independently deployable applications under `apps/` and Lambda functions under `functions/`. Keep runtime entry points, dependencies, tests and deployment artifacts with their owners.
- Place reusable libraries in `packages/`; declare workspace dependencies explicitly. Do not import another deployable's internals. Integrate through API and event contracts owned under `contracts/`.
- Place Terraform configuration in `infrastructure/`; keep cloud resource provisioning separate from application code.
- Follow the nearest component-level agent instructions for language, framework and architecture conventions.

## Workspace

- Maintain root uv and pnpm workspace configuration and shared lockfiles where those workspaces apply. Keep member manifests and dependencies scoped to each component. Build and package deployables independently.
- Keep component tests near their implementation or in component test directories. Put cross-component integration and end-to-end tests under root `tests/`.
- Preserve external contracts and regenerate derived clients or models from their source specifications.

## Verification

- Run the documented root quality gate and the affected components' build and test commands. Report failed or unrun checks. Run cross-component tests for changed integration boundaries.
- Keep architecture and deployment documentation aligned with changes to deployables and their relationships.
