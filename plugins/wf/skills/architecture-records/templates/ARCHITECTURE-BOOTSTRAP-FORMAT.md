# ARCHITECTURE.md Bootstrap Format

Create only the required sections below. Omit optional Building blocks, Deployment View, Architecture Decision Records, and Crosscutting Concepts sections until **Ensure section exists** inserts them for established content.

```md
# {{systemName}} Overview

{{systemSummary}}

## Context

See [GLOSSARY.md](GLOSSARY.md) for the shared language.
```

- `{{systemSummary}}`: 1-3 sentences on the system, architectural style, and core technology stack, using only known facts.
- Link `docs/building-blocks/system-context.md` from `Context` only when the diagram document exists; do not create it during bootstrap.
- Keep structural detail and rules in their owning records; do not invent index rows or initialize lazy record directories.
- Documentation grows gradually: later rows may stay unlinked in this file until their content outgrows a row.
