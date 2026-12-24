# E2E test instructions

A scenario says what happens in the project's glossary terms; steps call the facade; API and GUI adapters say how. Keep app-specific facts (locator tables, routes, API paths, data rules) in this file.

## Architecture

- Call direction: features → steps → facade → adapters; the GUI adapter uses pages → components.
- Keep `requests`, `page` and locators out of steps and features. Keep assertions in steps, not in adapters, pages or components.
- Add an action in this order: port method with a one-line docstring, each adapter that can do it and its `capabilities`, facade method that checks the capability, then the step.
- Return what the user sees, such as labels. Map internal codes to labels in one table in the API adapter.

## Writing a test

1. Choose glossary words and add missing ones to the glossary in the same change.
2. Reserve the next free id: `grep -rhoE "@E2E-[0-9]+" features | sort -u`.
3. Write the `.feature` before any code.
4. Reuse existing steps and page objects before adding new ones.
5. Add or update the case row in `TEST_MATRIX.md`.
6. Run the scenario through every adapter it is tagged for. Report the id, adapters run and capability gaps.

## Features and steps

- One feature file per product area, `features/<area>.feature`; one scenario per case; shared preconditions in `Background`.
- Title a scenario with its subject and what it checks, leading with the key a reader can look up.
- Tag each scenario with a unique `@E2E-nnn` id, also published as an Allure label, and `@api`, `@gui` or both. Use `@smoke` for the fast core set and `@auth` when credentials are needed.
- Use business language: no "click", "POST", locators or status codes. Use a data table for expected values.
- Tags, adapter capabilities and `TEST_MATRIX.md` must agree.

## Test data

- Reuse existing data by exact name; create it only for a new case. Report missing prerequisites with the exact name needed.
- Build a shared base once and add case data on top.
- Assert relationships between derived values; pin a number only when the scenario pins its inputs.
- Mark records created by tests so their owner is recognizable. Do not delete data through unsupported routes.
- A debug reuse flag such as `-D reuse=1` may skip setup, but such a run is not evidence that setup works.
- Read secrets from `.env` through settings. Never print, hard-code or commit them.
- No fixed sleeps. Use `expect(...)` with a timeout or a polling loop with a deadline, and wait on the result of background work.

## Locators and page objects

Use the first locator that works; locators live only in `framework/pages/` and `framework/components/`:

1. Test id: `get_by_test_id("...")`.
2. Stable id or label: `get_by_label("...")`.
3. Role and accessible name: `get_by_role("button", name="...")`.
4. Static user-facing text that is part of the requirement: `get_by_text("...")`.

Never use CSS class chains, `nth-child`, positional XPath, `title` attributes or text containing dates, counts or amounts.

- One page class per screen. A component covers a repeated or shared widget, takes a root locator and searches inside it.
- Add a locator to the lowest layer that can own it.
- Scope to the row or container first, then locate its children.
- Page objects expose actions and read-only values. Label icon-only buttons by `aria-label`.

## Debugging

- Reproduce by running only the failing scenario; read the Allure failure screenshot.
- Inspect the real page instead of guessing from source. With Playwright CLI installed: `npx playwright-cli open <url>`, `snapshot`, `generate-locator <ref>`, `console error`, `requests`, then `close`.
- Treat recorded code as a hint and apply the locator priority before keeping it.
