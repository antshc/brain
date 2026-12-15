<!-- Prompt XML and literal placeholders are intentional. -->
<!-- markdownlint-disable MD033 -->

# Breakdown

Orchestrator only. Design owns spec synthesis, task breakdown, and graph analysis. Run these routes inline.

## Contents

- Prepare Plan
- Breakdown Initiative
- Analyze the graph

## Prepare Plan

1. Resolve **target repository, target/base branch, and initiative ID** from the request. Ask only for missing values. **MUST NOT** silently substitute the repository default branch.
2. After validating execution options and runtime capabilities, *Load and follow the `git` skill to name the integration branch using the Branches tactic* from the plan intent and summary. Run `GH_TOOL spec preflight --source-repository R --base-branch B --initiative-id I --mode MODE --pin-base --integration-branch H` with any supplied worker cap; check local and remote ref availability in the resolved source repository before any tracker write. Preflight records `BASE_COMMIT`; retain it and the returned branch.
3. *Load and follow the `design` skill to synthesize a spec or PRD from decisions or an accepted sketch, using route `spec`* with `caller-auto`, the plan/description as source context, and the validated repository, base branch, and initiative ID. Receive the verified spec ref. Run `GH_TOOL spec preflight --spec REF --mode MODE` with the same execution options and `--integration-branch H`, without `--pin-base`, to bind the spec and run directory; require the same routing and checkout. Done when the remote spec matches the validated answers and the pinned base is retained.

## Breakdown Initiative

1. *Load and follow the `design` skill to break a spec into implementation tasks, using route `tasks`* with `caller-auto`, `GH_TOOL`, `SPEC_REF`, `RUN_DIR`, `SOURCE_ROOT`, `BASE_COMMIT`, and implementation details when present. Done when its *Result* is `completed`; `failed` → stop and report its reason and partial state.
2. Re-run `GH_TOOL graph read`; validate task bodies, artifact mappings, parents, and blockers against the result. Done when the verified native snapshot is available to *Analyze the graph*.

## Analyze the graph

1. Require the verified native snapshot and pinned `BASE_COMMIT` or reconciled resume baseline. Set `NOTES_DIR` to `RUN_DIR/notes` outside the repo. For targeted reanalysis, pass the recorded integration tip, its read-only checkout, and the saved evidence pointer instead.
2. *Load and follow the `design` skill to analyze existing implementation tasks and their blocker graph, using route `tasks` in read-only `analyze` mode*. Pass `GH_TOOL`, `SPEC_REF`, `HARNESS_ROOT`, `SOURCE_ROOT`, `BASE_COMMIT` (or targeted tip), `RUN_DIR`, `NOTES_DIR`, optional implementation details, and verified completion evidence. Do not launch a separate worker or authorize tracker writes.
3. Match the completed result's spec, coverage and blockers to the native graph. Save it as `RUN_DIR/planner.json`; for targeted reanalysis, merge validated recommendations per *Targeted replanning* before replacing it. Failed or incomplete reads, malformed results, mismatched identities or incomplete coverage → stop affected launches and report the exact gap. Done when the validated envelope is ready for *Execute the task graph*.
