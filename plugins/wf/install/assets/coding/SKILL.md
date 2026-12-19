---
name: coding
description: >-
  Load only the repository code and test style rules a change needs, from an indexed list with repo overrides. Use before writing, reviewing or simplifying Python or C# code or tests, when a task includes a design sketch or module map, for build, test and format commands, or when a step cites `coding`. Not for design principles → `principles`; running tests → `testing`.
---

# Coding

Indexed code and test style rules, installed per repository because repositories differ. Baseline rules live in `styles/`; repo-specific differences live in `overrides/` and win on conflict.

## Load

1. **MUST** read this entire `SKILL.md` through EOF before selection. Continue truncated reads; descriptions, summaries and the Index alone do not count.
2. Set `@needed` to every style the caller names, plus each Index row whose **Load when** matches the languages and kinds of files being written, reviewed or simplified. Done when `@needed` is listed by name.
3. Resolve every path against this skill's installation folder, never caller CWD. **MUST** read each selected `styles/` file through EOF, then its `overrides/<same file name>` when that file exists. **MUST NOT** load unmatched rows.
4. An override rule wins over the baseline rule it contradicts; an override adds rules the baseline lacks. Both lose to a direct user instruction and, where the file says so, to neighboring code.
5. Apply the loaded rules at write, review and cleanup time. Re-evaluate `@needed` when the touched files change language or kind.

Unknown style, unreadable file or missing skill → report the exact gap; block dependent decisions and continue independent work. **MUST NOT** substitute memory, summaries or partial reads. Fresh workers load for themselves; reuse completed reads only while their full content stays available and unchanged.

## Index

| Style | Load when | File |
|---|---|---|
| Python | writing, reviewing or simplifying `.py` files | [styles/python.md](styles/python.md) |
| .NET | writing, reviewing or simplifying `.cs` files; choosing .NET build, test or format commands | [styles/dotnet.md](styles/dotnet.md) |
| .NET tests | adding, changing or reviewing C# tests, fakes or test data | [styles/dotnet-tests.md](styles/dotnet-tests.md) |
| .NET API contracts | C# changing serialized types, REST controllers or response models | [styles/dotnet-api-contracts.md](styles/dotnet-api-contracts.md) |
| Design sketch | the task includes or references a design sketch or module map | [styles/design-sketch.md](styles/design-sketch.md) |

## Repo overrides

Installed copies add `overrides/<style file name>.md` beside the matching `styles/` file for repo facts: `.editorconfig` path, line-ending and encoding recipe, package architecture, and rules that deliberately differ from the baseline. Keep each override to differences only; never copy baseline rules into it. Add a row to the Index for a new stack and put its rules in `styles/`.

Upstream updates: *Load and follow the `sync-skill` skill to merge upstream changes while preserving repo-local edits.*
