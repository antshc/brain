---
name: python-quality
description: >-
  Install and configure repository-local Python linting, formatting, strict typing and architecture checks.
disable-model-invocation: true
---

# Python quality

1. Resolve the target Git repository. Discover Python version, package manager, source roots, existing quality commands, configurations and CI.
2. Reuse existing equivalent tools and dependency groups. Prefer uv for new projects; otherwise preserve the package manager. Install missing Ruff, BasedPyright and Poe the Poet as development dependencies, not globally. Install Import Linter only for confirmed architecture contracts. For uv, use `uv add --dev` and commit the generated lockfile with the project configuration.
3. Merge [quality settings](templates/pyproject.toml) into the authoritative configuration. Preserve unrelated settings and deliberate repository overrides; report conflicts before replacing rules. Scope commands and type checking to actual source roots, excluding generated, vendored and archived files.
4. For layered repositories, render [architecture contract](templates/import-linter.toml) into the project configuration using real importable package names and intended dependency direction. Remove unresolved placeholders; omit the contract and task if no boundary is established. Add `architecture = "lint-imports"` to Poe tasks and include it in `check`.
5. Expose one static quality gate through existing task tooling or `poe check`. Integrate it into existing CI. Run the individual checks and the gate; separate pre-existing failures from installation failures. For legacy adoption, document an explicit temporary advisory gate rather than suppressing diagnostics. Do not reformat or refactor unrelated code.
6. Document installed tools, coding styles, commands, scope and any advisory checks in the target README. Repeat installation without duplicating settings or dependencies.

**Done when:** Commands run in the project environment, configuration is valid, existing settings survive and violations or blockers are reported. Leave changes uncommitted unless requested.

## Reply

Return Markdown inline: installed/reused tools, changed files, commands, verification results and blockers.
