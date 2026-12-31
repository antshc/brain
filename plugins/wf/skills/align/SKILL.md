---
name: align
description: >-
  Align an ordered document with authoritative sources
  one item at a time.
disable-model-invocation: true
---

# Align

Align the document against user-designated authoritative sources.

- **Scope:** Default to the whole document. Preserve item order, format and unrelated content.
- **Isolation:** Review one item at a time. Resolve ambiguity, discrepancies and missing evidence before advancing.
- **Evidence:** Distinguish requirements from observed behavior and prototypes.
- **Editing:** Apply supported changes only. For substantial rewriting or requested prose improvements, *Use `polish` skill: tighten current item prose.*
- **Progress:** Record each item's decisions, edits and sync outcome. Include unchanged and skipped items. Pause on blockers; resume from the recorded position.

## Tracker synchronization

Sync existing linked records only when requested.

**MUST** obtain explicit approval per write after local edits, showing record ID, changed fields and proposed values.

Require renewed approval if live values or proposed changes differ from those approved. Use version preconditions where supported.

Verify changes and preserved metadata against live state. Resolve uncertain writes before retrying. Pause on unavailable verification.

## Interaction

**MUST** ask one question at a time in conversation, without question tools. Wait for an explicit answer.

Phrase questions so "yes" accepts the recommendation.

```markdown
❓ **Q1** - **{{title}}**: {{question}}

- **A** (Recommended) {{option}}
- **B** {{option}}

➡️ {{recommendation and reason}}
```

Omit inapplicable options; allow alternative answers.
