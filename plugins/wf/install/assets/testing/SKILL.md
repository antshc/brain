---
name: testing
description: >-
  Discover project test levels and seams, design or write tests, and run tests with evidence. Use for 'write tests', 'add a regression test', 'test design', 'which test seam', 'run the tests', 'test my change', 'verify my change', 'explore this change', or 'regression run', and before writing, selecting or running tests during implementation. Use diagnosing-bugs to root-cause a failure.
---

# testing

Discover the project's test levels, select effective seams for each behavior, and design, write or run tests as requested. Installed per repo; repo facts live in the repo, never here.

## Actions

*Load and follow the `principles` skill to apply `Test behavior, not implementation` to test selection, design and assertions; `Prove it works` when executing or verifying tests; `Explain the number` when measuring or comparing test results; `Fix root causes` when reproducing or diagnosing failures; `Make operations idempotent` when designing restartable test setup or cleanup; and `Build the lever` when nontrivial verification needs a rerunnable check.* Load conditional principles only when their triggers apply.

| Action | Trigger | Does |
|---|---|---|
| Design | designing tests, choosing the test seam or level, planning test coverage | Discover → Choose the type → Design tests; read-only |
| Write | adding, changing or fixing tests, regression tests, tests during implementation | Discover → Choose the type → Design tests → Write tests → Run → Report |
| Default | running, filtering or verifying tests, checking a change passes | Discover → Choose the type → Run → Report |
| Select | `select <claim>` or caller route `Select` | Discover + Choose the type read-only; return the selection |
| Explore | `explore <charter>` or caller route `Explore` | Discover → Choose the type (API first) → Exercise the charter → Report |
| Run selected | caller route `Run selected` + a selection | check it still applies (claim, target, suite, environment), run it, report; stale → Select again and return, never substitute |

Choose by requested outcome; combined requests follow Design → Write → Run as applicable. Honor an explicitly requested type, environment, suite, category or full scope. An integration request cannot become a unit or component substitute; a full suite cannot become a filtered subset. Blocked by policy, safety or prerequisites → report the unrun scope. Design, Select and Run selected never add tests, fix code, or run Challenge; Explore adds only throwaway tests; unknown behavior → return the missing observation and next check.

**Caller inputs:** claim/criteria and boundary; target revision and `@repoRoot`; supplied discovery; limits, output destination and cleanup owner. Preserve caller-owned runnable state until coordinator verification finishes.

## Discover (always first)

Reuse caller-supplied discovery for the same checkout/revision/environment; inspect only missing or stale facts.

1. Preserve caller-supplied `@repoRoot`; otherwise `git rev-parse --show-toplevel` from the session launch folder, not current CWD. **MUST NOT** re-resolve it inside a worktree or nested code repo.
2. Read repo agent instructions (`AGENTS.md`, `.github/copilot-instructions.md`, path-scoped instructions): code root, build root, safety rules.
3. Read the repo suites file next to this skill when present (e.g. `<repo>-suites.md`, `references/*-suites.md`). Otherwise scan root `*.md` and `docs/` for how to run unit, integration, component/functional and E2E tests and how to run the app locally; fall back to `README*`, test projects, build scripts, compose files, CI.
4. Scan repo and user skills that run tests, start the local stack, or run the cloud CLI against dev/test accounts. Record names; invoke by name later.
5. Build the `suites` table, one row per suite plus one `localInstance` row:

| Field | Meaning |
|---|---|
| `suite` | test project / scope |
| `type` | project-defined test level; map to the reference ladder where applicable |
| `seams` | available entry interfaces, substitution seams and dependency modes |
| `fixtures` | existing test locations, builders, fixtures and conventions |
| `environments` | variants and selector (env var, flag, config) |
| `runFrom` | working directory |
| `preflight` | readiness checks (docker, creds, artifacts) |
| `filter` | syntax for one test, ticket/trait, area, smoke |
| `run` | exact command per environment |
| `overrides` | where per-run settings live |
| `results` | summary / report location |
| `cloudAccount` | doc or skill naming the dev/test account profile and region |
| `localInstance` | doc or skill to start, health-check, drive, log and stop the app |
| `gotchas` | documented traps |

**Done when:** every field cited or `unknown` with files checked. Unknown `run` → read the test project and fixtures; never invent commands.

## Choose the type

Use the project's discovered test levels and ordering. The table is a reference ladder, not a required set of suites; map project-specific levels by scope and fidelity. Stop at the first sufficient supported level; Select may pick a higher ready seam when total time to deciding evidence (build, startup, repeats) is demonstrably lower, labelled measured or estimated. If no supported level can prove the claim, report the gap; do not silently invent a new layer.

| # | Type | Seam | Proves | Cannot prove | Typical form |
|---|---|---|---|---|---|
| 0 | unit | one class or collaborating classes; real in-process collaborators; doubles as needed | logic, branching, mapping | any real dependency behavior | `*.UnitTests` / `test_*.py` / `*.spec.ts`, filtered to exclude integration categories |
| 1 | integration — db | one accessor/repository vs local DB emulator or container | queries, persistence, serialization | provider behavior the emulator lacks | `*.IntegrationTests` vs DB emulator or Testcontainers |
| 2 | integration — cloud | one SDK/proxy adapter vs dev/test cloud account | IAM, quota, SDK errors, eventual consistency | cross-service flow | cloud proxy/client tests with dev-account settings |
| 3 | component — in-process | whole service via its public API; test project hosts it in-process with mocked dependencies or fake config | end-to-end flow inside the service | wire format, real dependency behavior | `WebApplicationFactory`-style host, mock platform selected by env var |
| 4 | component — out-of-process | same tests; dependencies out of process: WireMock-style HTTP fakes or dependencies in Docker containers, or real SDK calls | wire contracts, container wiring | real deployment config, cloud permissions | same suite with compose / Testcontainers / WireMock selector |
| 5 | component — real | same tests; provisions an instance from an image in the dev account, or targets an existing deployment | deployed behavior | UI | same suite with real-environment selector + image ID or deployment URL |
| 6 | e2e — API | separately started app driven via REST, no test framework | user-visible API behavior on a running app | UI | local stack start command or repo runtime skill + `curl` / HTTP files |
| 7 | e2e — GUI | same app driven via browser | UI-only behavior | — | repo browser-automation skill or scenario runner |

- A double or emulator cannot settle absent provider behavior; a real dependency proves only interactions exercised. Container use alone never decides the type.
- Component tests: assertions live in the test project; the framework owns and tears down its environment. Not e2e.
- Choose autonomously; ask only when the request is unintelligible or for Autonomy confirmations.
- No test shows the behavior → add or update one at the chosen seam reusing fixtures (Default only); it stays as the regression guard.

**Done when:** chosen type/rung + one-line reason per skipped lower rung written.

## Testing strategy

Apply when selecting, adding or updating tests. Honor explicit caller scope and the project's supported test levels.

- **Test Seams:** Enter through the public interface that owns the behavior. Keep internal collaborators real; substitute dependencies at the outermost practical seams.
- **FIRST:** Keep tests fast, independent, repeatable, self-validating and timely.

**Done when:** entry seam and dependency modes are justified by the claim.

## Design tests

Before writing tests, map each behavior to a discovered test level, entry seam, substitution seams and existing suite or fixture. Apply Testing strategy and `Test behavior, not implementation`. Identify gaps not covered by existing tests; avoid duplicating equivalent evidence across levels.

Return a concise mapping: behavior → level/suite → entry seam → dependency modes → scenarios and expected outcomes. Report missing seams or unsupported levels explicitly. Design stops here without edits or execution.

## Write tests

Implement the mapped scenarios using the selected suite's conventions and fixtures. Derive assertions from the contract. Do not introduce a new test layer or production seam without caller authorization; report blockers. Run and Report using the chosen scope unless the caller explicitly requests writing only.

**Done when:** each selected behavior has a test at its justified seam or a reported blocker, and execution evidence or unrun scope is reported.

## Explore

Run a charter (suspicion, expected behavior with source, boundary, limits) at the target revision to find defects, not to confirm a known claim.

1. Reuse caller discovery; else Discover. Choose the smallest sufficient seam, API or service first: public API of a component test, or a running app driven by `curl`/HTTP files or the repo runtime skill's API operations. GUI only when the risk is UI-only, no API reaches it, API and visible state may diverge, or the requirement states UI behavior; record the trigger.
2. When the `runtime` skill is installed, *load and follow it to operate the running product through feature maps, using Mode: Exploratory*; take setup, navigation and teardown from the nearest map. Start the app only through `localInstance`; stop what you started.
3. Run existing tests that cover the charter first; they establish only the conditions they exercise.
4. Exercise the expected behavior, then vary inputs, state, ordering, repetition, authorization, boundaries and failures within the charter, following observations until the stop rule.
5. No existing check captures or replays a suspicion → write the smallest throwaway test at the seam, reusing suite fixtures. Edit only the assigned worktree; no production edits, no commits. Save test copy or patch, command, output in the evidence folder.
6. Report per scenario: setup and dependency modes, steps, expected, actual, evidence path. Zero deviations still lists scenarios exercised and unexercised scope. Real cloud follows Cloud Safety and Autonomy.

**Done when:** every charter variation is exercised, blocked with a reason, or out of scope, and each deviation has a rerunnable command.

## Select output

Per item: status (`selected | no suitable test | blocked`), type/rung, entry seam, suite/test or scenario, exact command + working directory, filter (`none` for full suite), environment, prerequisites, cited source, speed rationale, dependency modes (real / mocked / faked / emulated / unknown) and limits, target identity, reusable discovery. Multi-item → `selected` only if all are. Select makes no changes, installs, provisioning or cleanup.

## Run

Unit, integration, component:

1. **Locate** the test or requested suite and its dependencies' modes. **Done when:** cited or blocked.
2. **Preflight** per `suites.preflight`; real cloud → Cloud Safety 1–3. **Done when:** checks OK.
3. **Filter.** Selected filter or explicit scope; else narrowest: one test → ticket/trait → area. Exclude cleanup categories unless requested and authorized. **Done when:** filter written.
4. **Run** `suites.run` from `suites.runFrom` with the environment selector; slow or cloud → background + monitor. **Done when:** process exited.
5. **Read summary:** total / passed / failed / skipped, failing names + first assertion/exception, results path. Zero collected ≠ proof. **Done when:** numbers reported.
6. **Tear down** owned containers; cloud → Cloud Safety 5. **Done when:** none left or retention + owner reported.

E2E: resolve `localInstance` (skill by name), preflight, start and poll health until green, exercise REST first and GUI only when UI-only or requested, capture an artifact per claim (response, screenshot, log line, record), stop owned stack.

## Strategies

Optional; change how the chosen type runs, never which type.

- **reproduce** — pin test + first error line; get red at the chosen seam; flaky → run N (5–10) times, vary one factor; 2–3 hypotheses, eliminate with runtime evidence (product vs test bug); contested cross-boundary fix → *Load and follow the `challenge` skill to adversarially test a change or design for reproducible counterexamples*; fix, then green with the same command, filter and run count; run the area filter once for neighbors. No fix without red.
- **regression** — scope from changed paths (repo source → test map if documented) or requested area; optional baseline on base branch or last CI; run types bottom-up (unit → integration → component → e2e), cloud/real only when in scope; classify each failure new / known / flaky; report delta vs baseline. Do not fix inside; new failures → reproduce.

## Autonomy

- Just run: local unit, integration and component tests (emulator, container, WireMock, in-process), local app, read-only cloud calls.
- Just run: self-cleaning cloud SDK/proxy integration tests on the verified dev/test account with a narrow filter, excluding `CleanUp` categories. Still do Cloud Safety 1–2 and 4–5.
- **MUST** confirm first: other real-cloud test runs, cloud writes outside that narrow exception, cleanup deletes, `sudo`. One go/no-go on the chosen run (account, region, command, cost); no rung or scope questions.
- Long runs → extended timeout or monitored background; never assume completion from silence.

## Cloud Safety

1. **Resolve account** via `suites.cloudAccount` skill/doc; never guess a profile. **Done when:** identity call returns the expected account.
2. **Preflight** creds, image/artifact IDs, accounts files, deployment URL, env vars. **Done when:** every input present.
3. **Confirm** account, region, command, cost/duration, resources touched — except read-only calls and the narrow integration-cloud exception. **Done when:** confirmed or exception applies.
4. **Run long**; record start time and run identifiers (tags, name prefixes). **Done when:** process exited.
5. **Clean up**: list run-created resources; leftovers → show, confirm, delete, or repo cleanup suite on request. Shared deployment → remove only test data, if documented. **Done when:** leftovers `none` or reported with IDs.

## Report

- Type/rung + strategy, environment, filter, command (cited source); reason per skipped rung.
- Entry seam, dependency modes and interactions actually exercised.
- Test runs: total / passed / failed / skipped, failing names + first error, results path. E2E: evidence paths or quotes, stack state.
- Cloud: account + leftovers or `none`.
- Blocked or incomplete: missing evidence, prerequisites, every unrun part of the scope; never claim success. Exit code alone, environment startup or appliance creation is not completion.

## Gotchas

- Scoped search empty ≠ absent; re-scan unscoped within `@repoRoot` before reporting a suite missing.
- `git rev-parse` inside a worktree or nested repo hides launch-folder docs and skills; keep the launch-folder `@repoRoot`.
- `sudo` resets env (accounts files, selectors); use the normal user, or `sudo -E`.
- Per-run config files and script args beat defaults read in source.
- Scripts that `cd` relative to `$0` break via relative path; call by absolute path.
