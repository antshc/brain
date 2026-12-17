## Skill execution

When invoking a skill, load and follow its skill content in full; read the selected route procedure fully before acting, then required or conditionally triggered resources fully before their dependent steps. Resolve paths from that skill's base directory. Continue truncated reads to EOF; descriptions, summaries and partial reads do not count as loaded. Reuse complete content already available for the same revision; reload after context loss or changes. Apply this to skill-capable workers. Missing content blocks dependent work; report it and continue independent work. Resolve external/generated skills and their current descriptions from the installed roster before rendering a call; never invent missing instructions.

A caller's **Load and follow skills** section may name dependencies once and govern compact calls to their routes. Load each dependency when called; a declaration alone triggers no execution. Independent prompts and workers need their own loading contract or a full standalone call. In every executable skill call, put the literal word `skill` immediately after the backticked skill name (e.g. `skill-name` skill). Authoring forms and optional `(because …)` rationale guidance belong to the `skill-author` skill; [agent-facing document instructions](instructions/agent-skills.instructions.md) invoke it for matching files.

# Excluded Folders

**Never scan, read, or edit `_backup/`, `docs/kbs`, `_in-progress/`.** Treat them as out of scope for all tasks.

## Plugin Marketplace

All plugins are registered in `.github/plugin/marketplace.json`. **When adding, renaming, or deleting a plugin under `plugins/`, always update `marketplace.json` to match.**

## Python CLI

Use `python3` — `python` is not available in this environment.

## Python coding

### Module Sync (pre-commit hook)

`modules/` contains Python code shared **across plugins**. The pre-commit hook (`./githooks/pre-commit`) syncs each module into the plugin/skill that consumes it using `rsync`. Paths in the hook are relative to the repo root. Example: `tools/src/modules/github/` → `plugins/ralph/skills/fix/github/`.

- **Edit source in `tools/src/modules/<module>/`** — NEVER EDIT the copy inside `plugins/`.
- Import paths inside a skill use relative imports matching the synced destination folder name.
- Add new module→destination mappings to `.githooks/pre-commit`.

### Skill-owned Python

A skill may own its own Python code inside its own folder; its tests live under `tests/<plugin>/<skill>/` — see [Skill-Owned Code](../docs/concepts/structure-skill-owned-code.md).

- Code with **one** consumer lives in the skill that uses it; no module, no sync mapping.
- Code shared by several skills in **one** plugin is owned by exactly one of them; siblings invoke that skill rather than importing across skill folders.
- Promote to `tools/src/modules/` only once a **second plugin** needs the same code.

### General Python Guidelines

- Each module has a single, clearly named responsibility — do not merge concerns.
- All GitHub I/O goes through `infrastructure/` adapters; never call GitHub APIs directly over HTTP.
- Prefer `subprocess.run(..., check=True)` — let errors bubble, no silent failures.
- Use `pathlib.Path` for all file system operations.
- Edit shared code in `tools/src/modules/` only; the pre-commit hook propagates changes to plugins.

### Tests

- Tests for `tools/src/` live in `tools/tests/unit/` and `tools/tests/integration/`, mirroring `tools/src/`.
- Tests for skill-owned Python live in `tests/<plugin>/<skill>/` (no `skills/` segment). Run each folder separately — skills share module and test basenames: `python3 -m pytest tests/wf/atlassian`, or all via `python3 .github/scripts/run-python-tests.py` (`--unit-only` skips integration tests, as CI does).
- Every test under `tools/tests/` is traceable to a scenario in `TEST_PLAN.md`:
  - Test class docstring → Feature name (e.g., `"Feature: Comment Label Detection"`).
  - Test method name → Scenario name in snake_case; add `# Scenario: ...` comment below the def.
  - Keep both sides in sync when changing a test or scenario.
- Run all tests: `python3 -m pytest tools/` from repo root.
- Run a specific file: `python3 -m pytest tools/tests/unit/domain/thread_label_test.py -v`.

## Domain modeling (wf plugin)

Single repo — docs and codebase live together, no `workspace/` split.

### Authoritative sources

- **Domain glossary:** `GLOSSARY.md` — domain terminology and concepts.
- **Architecture:** `ARCHITECTURE.md` — ADR/Concept indexes, high-level source structure.

### Ticket tracker

Tickets live as GitHub issues in this repo (`gh issue` commands). Follow the [WF installer](../plugins/wf/install/install.md) in labels-only mode to create missing labels. Each backlog skill bundles its own GitHub reference.
