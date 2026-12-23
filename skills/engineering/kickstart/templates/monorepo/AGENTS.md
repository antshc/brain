# Repository instructions

## Boundaries

- Keep deployables in `src/frontend/`, `src/api/`, `src/agent/` and `src/functions/`. Preserve independent runtime entry points and deployment artifacts.
- Keep `src/shared/` Python-only. Python deployables may depend on shared code; shared code never depends on deployables. Keep all frontend code, dependencies and tooling in `src/frontend/`, including frontend-specific shared code.
- Integrate deployables through APIs and event contracts under `contracts/`; do not import another deployable's internals.
- Keep Terraform provisioning in `terraform/`. Follow the nearest component-level agent instructions.

## Workspace

- Maintain root Python metadata and lockfile where compatible. Configure independent deployment packaging and declare dependencies explicitly.
- Keep the single frontend's package manifest and lockfile in `src/frontend/`. Do not introduce a root pnpm workspace for a single frontend.
- Keep frontend app code in `src/frontend/src/` and its tests in `src/frontend/tests/<kind>/`. Place other application tests in `tests/<application>/<kind>/`; use `tests/system/` for cross-deployable integration and end-to-end workflows.
- Preserve external contracts and regenerate derived clients or models from their source specifications.

## Verification

- Run the documented root quality gate and the affected components' build and test commands. Report failed or unrun checks. Run cross-component tests for changed integration boundaries.
- Keep architecture and deployment documentation aligned with changes to deployables and their relationships.
