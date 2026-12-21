# Python quality

Installs repository-local CLI quality tools for developers, coding agents and CI. No IDE extensions or global linters required.

| Style | Enforcement |
|---|---|
| Pythonic | Ruff naming, imports, annotations, formatting and code smells |
| Strong typing | BasedPyright strict typing, unsafe types and exhaustive variants |
| OOP | Coding instructions for composition, encapsulation and invariants; Ruff detects selected smells |
| DDD | Coding instructions for semantic primitives and value objects; Import Linter enforces declared dependency boundaries |

Poe the Poet provides one verification entry point. Use the existing package manager; uv is preferred for new projects.

## Installation

```sh
gh skill install antshc/brain engineering/python-quality --agent github-copilot --scope user -f
```

Open Copilot in the target repository and invoke `/python-quality`.

The skill merges configuration into `pyproject.toml` or existing authoritative files, installs development dependencies, and configures existing CI. Architecture checks are installed only when a real boundary can be defined.

## Commands

| Check | Task |
|---|---|
| Style | `poe lint` |
| Formatting | `poe format` |
| Types | `poe types` |
| Architecture (optional) | `poe architecture` |
| All configured static checks | `poe check` |

For uv projects prefix commands with `uv run`; otherwise run within the project's virtual environment. Formatting checks do not modify files. Tests remain separate.

Templates are merge inputs, not replacements for the project configuration. Static tools cannot prove domain invariants or enforce all OOP/DDD design decisions.
