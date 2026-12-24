# E2E suite

Configure a standalone Behave end-to-end suite that drives one scenario through an API or a GUI adapter. It is a separate test type: keep existing pytest, pytest-bdd, Vitest and Playwright Test suites and their tasks unchanged. It does not require the `python`, `react` or `monorepo` setup to run first.

## Location

| Repository | Suite root |
|---|---|
| Single application | `tests/e2e/` |
| Monorepo | `tests/system/e2e/` |

If the suite root already holds tests from another runner, such as a React project's Playwright Test specs, report the conflict and ask for a location. Do not move or replace them.

## Structure

```text
tests/e2e/
├── AGENTS.md
├── README.md
├── TEST_MATRIX.md
├── behave.ini
├── features/
│   ├── environment.py
│   ├── <area>.feature
│   └── steps/
├── framework/
│   ├── config/
│   ├── core/
│   ├── scenarios/
│   │   ├── driver.py
│   │   └── facade.py
│   ├── adapters/
│   │   ├── api_adapter.py
│   │   └── gui_adapter.py
│   ├── pages/
│   └── components/
├── test_data/
└── reports/
```

Create only what the selected adapters need: an API-only suite has no `core/`, `pages/` or `components/` and needs no Playwright; a GUI-only suite has no `api_adapter.py`.

## Layers

```text
features -> steps -> scenarios/facade -> driver port -> adapters
gui_adapter -> pages -> components          core: browser lifecycle
```

| Layer | Owns |
|---|---|
| `features/*.feature` | Scenarios in business language |
| `features/steps/` | Glue to the facade, assertions |
| `features/environment.py` | Adapter and browser lifecycle, skips, Allure labels and attachments |
| `framework/scenarios/driver.py` | `AppDriver` Protocol: `name`, `capabilities`, one method per action; `Unsupported` |
| `framework/scenarios/facade.py` | Facade that steps call; checks the capability before delegating |
| `framework/adapters/` | How an action runs: HTTP or browser |
| `framework/pages/`, `framework/components/` | Locators, actions and read-only values |
| `framework/core/` | Playwright start, stop and screenshots |
| `framework/config/` | Settings from `.env` |

Dependencies point down only. Steps and features never import an HTTP client, a `page` object or a locator. `environment.py` is the composition root that builds the adapter and passes it to the facade.

### Adapter selection

- Select with `-D mode=api|gui`, falling back to the `E2E_MODE` environment variable, then `gui`.
- Scenarios declare support with `@api`, `@gui` or both; an untagged scenario is GUI-only. Skip a scenario whose tags exclude the active mode, with the reason.
- Each adapter lists its `capabilities`. The facade raises `Unsupported` for a missing one. Do not turn it into a skip: a tagged adapter that lacks a capability is a failure.

## Dependencies

Install in a dedicated development dependency group with the existing package manager, preferring uv (`uv add --group e2e`), and retain the lockfile.

| Package | Purpose |
|---|---|
| `behave` | Runner and Gherkin |
| `allure-behave` | Allure results |
| `python-dotenv` | `.env` settings |
| `requests` | API adapter |
| `playwright` | GUI adapter; install browsers with `playwright install chromium` |

Optionally add `@playwright/cli` as a Node development dependency to discover locators, only when the repository already uses Node or the user accepts it.

## Configuration

`behave.ini` in the suite root:

```ini
[behave]
paths = features
format = allure_behave.formatter:AllureFormatter
outfiles = reports/allure-results
show_skipped = false
```

Keep environment settings in one frozen dataclass under `framework/config/`. Commit `.env.example` and git-ignore `.env`, `reports/`, `.playwright-cli/` and saved browser state such as `auth.json`.

| Variable | Default |
|---|---|
| `BASE_URL` | none, required for GUI |
| `API_URL` | none, required for API |
| `E2E_MODE` | `gui` |
| `BROWSER` | `chromium` |
| `HEADLESS` | `true` |
| `SLOW_MO_MS` | `0` |
| `TIMEOUT_MS` | `10000` |
| `APP_USERNAME`, `APP_PASSWORD` | empty; skip `@auth` scenarios while unset |

Set the Playwright base URL, default timeout and `data-testid` test id attribute in `framework/core/`.

## Commands

Run from the suite root so `framework` imports resolve. Expose the commands through existing task tooling, such as `poe e2e` with the suite root as working directory. Keep the task out of `poe check`, `poe quality` and unit test runs.

| Purpose | Command |
|---|---|
| Step wiring, no app needed | `behave --dry-run` |
| All scenarios | `behave` |
| Fast core set | `behave --tags=@smoke` |
| One area through one adapter | `behave features/<area>.feature -D mode=api` |
| Report | `allure serve reports/allure-results` |

Prefix with `uv run --group e2e` in uv projects.

## Setup

1. Resolve the suite root, the application under test, available adapters (API specification, web UI) and existing test tooling. Ask which adapters are needed when it cannot be inferred.
2. Install dependencies and write configuration, `.env.example` and ignore entries.
3. Create the framework layers for the selected adapters and one `@smoke` scenario against a real, observable behavior. Check API paths in the specification and inspect the page for locators; do not guess them.
4. Merge [suite agent instructions](../templates/e2e/AGENTS.md) into the suite root, and link it from the repository `AGENTS.md`.
5. Write `README.md` with layers and commands, and `TEST_MATRIX.md` with one row per case: id, case, test data, api, gui, feature file, notes.
6. Include the suite in configured Python lint, format and type checks. Where untyped Behave objects break strict typing, relax only the needed rules for `features/` and document why.
7. Run `behave --dry-run`, then the smoke scenario through each adapter. Report unreachable environments as unrun, not passed.
