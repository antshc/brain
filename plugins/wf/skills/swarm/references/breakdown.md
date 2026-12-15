<!-- Prompt XML and literal placeholders are intentional. -->
<!-- markdownlint-disable MD033 -->

# Breakdown

Orchestrator only. Spec synthesis and task breakdown reuse Design in `caller-auto` mode.

## Contents

- Prepare Plan
- Breakdown Initiative

## Prepare Plan

1. Resolve **target repository, target/base branch, and initiative ID** from the request. Ask only for missing values. **MUST NOT** silently substitute the repository default branch.
2. After validating execution options and runtime capabilities, *Load and follow the `git` skill to name the integration branch using the Branches tactic* from the plan intent and summary. Run `GH_TOOL spec preflight --source-repository R --base-branch B --initiative-id I --mode MODE --pin-base --integration-branch H` with any supplied worker cap; check local and remote ref availability in the resolved source repository before any tracker write. Preflight records `BASE_COMMIT`; retain it and the returned branch.
3. *Load and follow the `design` skill to synthesize a spec or PRD from decisions or an accepted sketch, using route `spec`* with `caller-auto`, the plan/description as source context, and the validated repository, base branch, and initiative ID. Receive the verified spec ref. Run `GH_TOOL spec preflight --spec REF --mode MODE` with the same execution options and `--integration-branch H`, without `--pin-base`, to bind the spec and run directory; require the same routing and checkout. Done when the remote spec matches the validated answers and the pinned base is retained.

## Breakdown Initiative

1. *Load and follow the `design` skill to break a spec into implementation tasks, using route `tasks`* with `caller-auto`, `GH_TOOL`, `SPEC_REF`, `RUN_DIR`, `SOURCE_ROOT`, `BASE_COMMIT`, and implementation details when present. Done when its *Result* is `completed`; `failed` → stop and report its reason and partial state.
2. Re-run `GH_TOOL graph read`; validate task bodies, artifact mappings, parents, and blockers against the *Result*. Return to *Prepare the run* for planner `analyze` with the verified native snapshot.
