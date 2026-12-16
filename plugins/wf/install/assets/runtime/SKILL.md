---
name: runtime
description: >-
  Operate the repo's running product: start and stop environments, navigate GUIs and APIs, arrange state, and prove outcomes through feature maps. Use for 'start the stack', 'smoke', 'verify', 'arrange state', 'navigate to', 'explore the running app', or 'regression run on the app'. Use testing for automated test suites.
---

# runtime

Run the product the repo ships and prove outcomes on it. Installed per repo: discover the repo's own commands, feature maps and guardrails; repo facts live in the repo, never here.

## Actions

*Load and follow the `principles` skill to apply `Prove it works` to every outcome and `Make operations idempotent` to arrange, teardown and resume.* Load conditional principles only when their triggers apply.

| Action | Trigger | Does |
|---|---|---|
| Help | `help` or no task | list actions; run nothing |
| Environment | start, stop, inspect, deploy, configure an environment | Discover → run the repo's documented command → verify readiness |
| Navigate | open a page, sign in, find an API endpoint | Discover → reach the destination; record live-discovered handles |
| Verify | verify, smoke or prove a running-product outcome | Discover → select feature-map obligations → Map-driven loop |
| Scenario | given/arrange/try/expect prose | Discover → Scenario |
| Regression | previously passed, ensure no regression | Scenario with Mode: Regression |
| Exploratory | explore, edge cases, discover behavior | Scenario with Mode: Exploratory |

Choose by requested outcome; several intents run in table order.

**Caller inputs:** goal and boundary; target revision and `@repoRoot`; target environment; limits, evidence destination, cleanup owner; supplied discovery. Preserve caller-owned runnable state until the caller finishes verification.

## Discover (always first)

Reuse caller-supplied discovery for the same checkout and environment; inspect only missing or stale facts.

1. Preserve caller-supplied `@repoRoot`; else `git rev-parse --show-toplevel` from the session launch folder. **MUST NOT** re-resolve inside a worktree or nested code repo.
2. Read repo agent instructions (`AGENTS.md`, `.github/copilot-instructions.md`, path-scoped instructions): code root, safety rules.
3. Read repo runtime facts next to this skill when present (`<repo>-runtime.md`, `references/*`, `features/`, `navigate.md`). Else scan `README*`, `docs/`, scripts, compose files, product CLIs (`<cli> --help`) and CI for how to start, drive and stop the app.
4. Build the `runtime` table. Cite each field or mark `unknown` with files checked:

| Field | Meaning |
|---|---|
| `environments` | local, mocked, shared, cloud; per environment: start, readiness check, status, logs, stop, cost and authority |
| `drive` | GUI, API and CLI entry points and how each is invoked |
| `arrange` | commands that create and tear down state, ownership record format |
| `featureMaps` | location and index of feature maps, command that selects one obligation |
| `navigation` | destinations, sign-in identities, deep links |
| `evidence` | where run evidence is saved |
| `safety` | production or customer authority, secrets handling, confirmation rules |
| `gotchas` | documented traps |

**Done when:** every field is cited or `unknown`. Unknown start command → read scripts and docs; never invent commands.

## Guardrails

- Decide without asking: resolve target, environment and ownership from the request, recorded run state and read-only discovery. Run read-only checks freely; run test and dev mutations and record ownership.
- Ask only for a hard blocker: conflicting supplied values, unresolvable production or customer authority, destructive ownership not granted, or a secret not obtainable privately.
- Never infer production or customer authority. Stop or delete only resources this run created, by exact ID; never broaden cleanup by name or prefix.
- Keep passwords, tokens and keys out of arguments, reports and committed files.
- Start long-running environments through the repo's detach or async contract; poll readiness, never assume it.
- GUI proof uses the GUI; an API write never proves a GUI path, an arrange step never proves the Act.

## Feature maps

A feature map is the repo's source of truth for one user outcome and its proofs.

- Sections: sub-features, how to get to it (user view), driving it (commands per interface), gotchas.
- Every independently verifiable outcome has one globally unique ID; steps are tagged with the IDs they prove; proofs are named observable results.
- Keep GUI and API steps distinct. Name product commands, never selectors, source modules or raw routes.
- Missing map for a changed path → record the gap; use the nearest map for navigation and setup only; never invent a PASS.

## Map-driven loop

1. **Select.** Select each obligation by ID with the repo's selection command; preserve preconditions, steps, proofs and evidence paths. Select before provisioning.
2. **Prepare.** Satisfy preconditions; record owned resource IDs in one ownership record.
3. **Drive.** Execute each tagged step once unless it is a proven retry-safe observation. Prefer semantic product actions; snapshot a GUI before locating elements.
4. **Prove.** Save each named proof under the evidence path. Correlate visible state with a same-run API, task or infrastructure read-back.
5. **Clean up.** Delete only exact recorded IDs. Cleanup failure is FAIL.
6. **Report.** One line per obligation: PASS, FAIL or INCOMPLETE, with evidence, command, result, gap. No observation never yields PASS.

## Scenario

1. **Select maps.** Parse prose into Arrange, Act and Assert; select every matching obligation before mutating. Compose maps by obligation.
2. **Arrange.** Prefer the repo's arrange command with one ownership record; else the map-named fallback, recording every created ID before the next mutation.
3. **Act.** Execute the map's semantic step in the required mode (GUI or API) as the arranged identity.
4. **Assert.** Evaluate only named proofs and the stated expectation. A response without the declared proof cannot become PASS; keep exact status, error and IDs.
5. **Mode: Regression.** Treat expected behavior from the map, prior PASS evidence or a supplied baseline as immutable. Run the smallest steps covering the affected obligation, then the nearest changed variant. A behavior change is PASS only when the new expectation is explicit.
6. **Mode: Exploratory.** Start from the nearest map for navigation and setup; bound one question, its variants and a stop rule before mutating. Capture each observation without inventing PASS; report `OBSERVED`, unexpected behavior, reproducible evidence, map gap.
7. **Contain and tear down.** An Act that creates resources adds their exact IDs to ownership immediately. Tear down with the arrange teardown or exact fallback cleanup; confirm absence.
8. **Report.** Per obligation PASS, FAIL or INCOMPLETE; exploratory runs add observations. Include baseline and observed, evidence, exact IDs, cleanup state.

## Resume and failure

- Persist selected IDs, evidence paths, target URLs, operation IDs, owned resource IDs, cleanup state, next pending step.
- On resume observe current state first; keep verified evidence, run only pending or divergent steps. Never replay an uncertain mutation.
- Unreachable path or missing command → INCOMPLETE with attempted command and exact gap. Assertion, operation or cleanup failure → FAIL with evidence. Two repairs without new evidence → stop with the failed step and artifacts.

## Improve

After a user-requested run, re-read evidence and friction (workaround, retry, guessed value, wrong doc fact, missing precondition). Fix the owning repo artifact (feature map, runtime facts file, tool help) when the fix is local and reversible; else report it. No friction → record `improve: no change`. Product defects are reported only. Never put run IDs, addresses or one-off values in a fix; leave changes uncommitted.

## Gotchas

- A command receipt is not a feature proof.
- Scoped search empty ≠ absent; re-scan unscoped within `@repoRoot` before reporting a command or map missing.
- `git rev-parse` inside a worktree or nested repo hides launch-folder docs; keep the launch-folder `@repoRoot`.
- Environments started by this run are stopped by this run; retained resources keep costing, so report their exact IDs.

## Completion criteria

- Every requested obligation has PASS, FAIL or INCOMPLETE with evidence and exact gaps.
- Every run-owned resource is cleaned by exact ID or its retained state is explicit.
- Required GUI or API evidence exists in the requested mode.
- Observed friction has an owning fix or a report.
