---
name: kickstart-python
description: >-
  Bootstrap a Python project with repository-local linting, formatting, strict typing, optional architecture checks, pytest-bdd with Allure, and Python-based Markdown checks.
disable-model-invocation: true
---

# Kickstart Python

1. Resolve the target Git repository. Discover Python version, package manager, source roots and existing quality commands. Detect existing CI only when the caller requests CI integration. Report missing Python project metadata as a blocker.
2. Reuse existing equivalent tools and dependency groups. Prefer uv for new projects; otherwise preserve the package manager. Install missing Ruff, BasedPyright, Poe the Poet, pytest, pytest-xdist, pytest-bdd and allure-pytest as development dependencies, not globally. `pytest-bdd` supports `.feature` behavior specifications; `allure-pytest` publishes pytest results in Allure format. Install Import Linter only for confirmed architecture contracts. For uv, use `uv add --dev` and commit the generated lockfile with the project configuration.
3. Merge [quality settings](templates/pyproject.toml) into the authoritative configuration. Replace every source-root placeholder with discovered, repository-relative roots; support multiple roots when required. Preserve unrelated settings and deliberate repository overrides; report conflicts before replacing rules. Exclude generated, vendored and archived files from commands and type checking.
4. For layered repositories, render [architecture contract](templates/import-linter.toml) into the project configuration using real importable package names and intended dependency direction. Remove unresolved placeholders; omit the contract and task if no boundary is established. Add `architecture = "lint-imports"` to Poe tasks and include it in `check`.
5. Expose one Python static quality gate through existing task tooling or `poe check`. Use Poe sequences with `ignore_fail = "return_non_zero"` so every configured check runs. GitHub Actions integration is optional; add or modify a workflow only when explicitly requested. Run the individual checks and the gate; separate pre-existing failures from installation failures. For legacy adoption, document an explicit temporary advisory gate rather than suppressing diagnostics. Do not reformat or refactor unrelated code.
6. Keep existing equivalent Markdown style and local-link checks. When either is missing, merge the relevant settings and tasks from [Markdown configuration](templates/markdown.toml). For style, add `pymarkdownlnt>=0.9.41,<0.10` as a development dependency. For local links and compact table separators, add `markdown-it-py>=3,<5` as a development dependency and copy [the checker](templates/check-markdown.py) to `.github/scripts/check-markdown.py`. Use a Python 3.10+ tooling environment; do not raise the project's minimum runtime version. Scope style scanning to maintained Markdown and preserve existing exclusions and link exceptions. Do not add Node.js, npm, npx, or package manifests for Markdown linting.
7. Expose both Markdown checks through existing task tooling or `poe markdown`, separately from the Python gate. Add the `poe quality` task from [Markdown configuration](templates/markdown.toml) to run `poe check` and `poe markdown` as the final quality gate. Use the existing command for any retained check. Run individual checks, `poe markdown` and `poe quality`. Verify the Markdown gate rejects a style violation and a broken local link, and passes after both are corrected. Do not fetch external link destinations. CI remains unchanged unless explicitly requested.
8. Document installed tools, coding styles, commands, scope, optional GitHub Actions status and any advisory checks in the target README. Repeat installation without duplicating settings, dependencies or CI jobs.

**Done when:** Commands run in the project environment, configuration is valid, existing settings survive and violations or blockers are reported. Leave changes uncommitted unless requested.

## Reply

Return Markdown inline: installed/reused tools, changed files, commands, verification results and blockers.
