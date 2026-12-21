# Kickstart Python

Bootstraps Python projects with repository-local CLI quality tools for developers, coding agents and CI. Mandatory Markdown checks run in Python; no Node.js, IDE extensions or global linters required.

| Style | Enforcement |
|---|---|
| Pythonic | Ruff naming, imports, annotations, formatting and code smells |
| Strong typing | BasedPyright strict typing, unsafe types and exhaustive variants |
| OOP | Coding instructions for composition, encapsulation and invariants; Ruff detects selected smells |
| DDD | Coding instructions for semantic primitives and value objects; Import Linter enforces declared dependency boundaries |
| Behavior | pytest-bdd for `.feature` specifications and allure-pytest for Allure results |

Poe the Poet provides one verification entry point. Use the existing package manager; uv is preferred for new projects.

## Installation

```sh
gh skill install antshc/brain engineering/kickstart-python --agent github-copilot --scope user -f
```

Open Copilot in the target repository and invoke `/kickstart-python`.

The skill merges configuration into `pyproject.toml` or existing authoritative files, installs development dependencies, and configures existing CI. Development dependencies include `pytest`, `pytest-bdd`, and `allure-pytest`; the skill does not create test or `.feature` files. It adds architecture checks only when a real boundary can be defined. It keeps equivalent Markdown checks already in use and installs any missing checks.

## Commands

| Check | Task |
|---|---|
| Style | `poe lint` |
| Formatting | `poe format` |
| Types | `poe types` |
| Architecture (optional) | `poe architecture` |
| All configured Python static checks | `poe check` |
| Markdown style and repository checks | `poe markdown` |

For uv projects prefix commands with `uv run`; otherwise run within the project's virtual environment. Formatting checks do not modify files. Tests remain separate.

PyMarkdown checks style. The repository checker verifies tracked Markdown's relative links and images, and requires compact table separator rows such as `|---|:---:|`. It ignores external URLs, fragments, code and runtime placeholders. If a target is generated, record the exact link and reason in `.github/scripts/markdown-link-exceptions.json`, keyed first by source file and then by link destination.

Templates are merge inputs, not replacements for the project configuration. Static tools cannot prove domain invariants or enforce all OOP/DDD design decisions.
