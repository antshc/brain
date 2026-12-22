# Kickstart Python

Bootstraps Python projects with repository-local CLI quality tools for developers, coding agents and optional CI. Markdown checks run in Python; Node.js, npm, npx, IDE extensions and global linters are not used.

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

The skill merges configuration into `pyproject.toml` or existing authoritative files and installs development dependencies. Development dependencies include `pytest`, `pytest-xdist`, `pytest-bdd`, and `allure-pytest`; the skill does not create test or `.feature` files. It adds architecture checks only when a real boundary can be defined. It keeps equivalent Markdown checks already in use and installs any missing Python checks. GitHub Actions integration is optional and requires an explicit request.

## Commands

| Check | Task |
|---|---|
| Style | `poe lint` |
| Formatting | `poe format` |
| Types | `poe types` |
| Architecture (optional) | `poe architecture` |
| All configured Python static checks | `poe check` |
| Markdown style and repository checks | `poe markdown` |
| Python and Markdown quality gates | `poe quality` |

`poe check` is the Python static quality gate. `poe markdown` is the separate Markdown gate. `poe quality` runs both and is the final project quality task. Poe sequences continue through every configured check and return the combined failure state. For uv projects prefix commands with `uv run`; otherwise run within the project's virtual environment. Formatting checks do not modify files. Tests remain separate.

PyMarkdown checks style. The repository checker verifies tracked Markdown's relative links and images, and requires compact table separator rows such as `|---|:---:|`. It ignores external URLs, fragments, code and runtime placeholders. If a target is generated, record the exact link and reason in `.github/scripts/markdown-link-exceptions.json`, keyed first by source file and then by link destination.

Emphasis uses asterisks (`*text*`), not underscores (`_text_`).

Templates are merge inputs, not replacements for the project configuration. Static tools cannot prove domain invariants or enforce all OOP/DDD design decisions.
