---
name: align
description: >-
  Align an ordered document with authoritative sources one item at a time.
disable-model-invocation: true
---

# Align

## Inputs

- Document and scope: use the named document and item range; default to the whole document in its existing order. Ask for the missing choice if either is ambiguous.
- Sources: use user-provided authoritative sources. Resolve missing, inaccessible, or disputed required sources in the current item.
- [Resume point]: resume from the current item and recorded outcomes; otherwise start at the first in-scope item.

## Constraints

- **MUST** keep one item active, preserve order, and leave all other text and metadata untouched. Pause on unresolved items; advance only after recording an outcome.
- **MUST** get explicit approval for each tracker write after the local draft. Show record ID, exact changed fields, and exact proposed values. Approval of local edits, prior items, or sync in general does not authorize a write. Get fresh approval if proposed values or reviewed tracker state change.

## Workflow

1. List item IDs or headings in order without reviewing later items. Confirm the current item and boundary; ask if either is ambiguous. *Done when* order and current boundary are known.
2. Run Item review in order. Stop on user request or a blocker. *Done when* all in-scope items have outcomes or you report the current item and resume point.

## Item review

On a user-directed skip, stop work on the item and record the skip and any changes already made.

1. Compare the item with relevant source passages. Treat prototypes and observed behavior as evidence of what exists, not requirements unless the user or a designated source says so. Resolve source-settled issues; use Questions for material gaps or conflicts. *Done when* all material issues are resolved or the user skips the item.
2. Apply only supported changes in place; preserve item format, unrelated content, and metadata. For requested prose help or substantial rewriting, *Load and follow the `co-author` skill to tighten and edit the current item's prose within these limits.* If unavailable, report the blocker and pause. Inspect the diff; undo only your out-of-scope edits before continuing. *Done when* the local diff contains only intended changes or no change is needed.
3. If sync is requested and the item has an existing linked record, read its live values and compare with the local draft. If values differ, request approval under Constraints and wait; leave the record untouched on refusal. Recheck the approved baseline immediately before writing; use a version precondition if supported and send only approved fields. Read back the live record; verify approved values and unchanged affected metadata. If the record, scoped update, or verification is unavailable, report the blocker and pause. Do not claim unverified sync or retry an uncertain write before checking live state. *Done when* sync is verified, unnecessary, not requested, explicitly declined, or skipped.
4. Record item ID or heading, source-backed and user decisions, and local and sync outcomes, including for skipped and unchanged items. *Done when* the running record contains the outcome; then advance.

## Questions

**MUST ask one question at a time in ordinary conversation; MUST NOT use question/input tools.** Use this format for clarification, decisions, and approvals. Give each question a stable ID and descriptive title. Phrase it so **"yes" accepts the recommendation**; allow disagreement or another choice. Wait for the answer; silence is not approval.

```markdown
❓ **Q1** - **<title>**: <question phrased so yes accepts the recommendation>

- **A** (Recommended) <option>
- **B** <option>
- **C** <option>

➡️ <recommended answer and reason>
```

Omit options that do not apply. If the host requires a question tool, report the conflict and pause.

## Output

- Return a concise, ordered per-item record in the conversation. Distinguish edited, unchanged, and skipped items; report tracker sync separately.
- No result: say "No in-scope items" or, after review, "No changes needed"; include applicable unchanged and skipped outcomes.
- Incomplete: report current item, missing evidence, decision, or verification, saved changes, and resume point. Label unverified sync as unverified, not completed.
