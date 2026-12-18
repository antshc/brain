# Pull requests

## Draft

Use a canonical initiative ID when available, such as a Jira key or qualified GitHub issue reference. Use the same ID in title and body; omit it from both when unavailable. Managed initiative workflows still require their ID.

Title example: `[PAY-42] fix(retry): cap retry delay`. The portion after the marker is a conventional commit subject.

Start with `TL;DR: [ID]` or `TL;DR:` when no ID is available. Follow with decision bullets (omit if none), a collapsed Verification section and optional References. *Run `co-author` skill: route `github`, edit PR text.*

```md
TL;DR: [PAY-42]

- Persist payment idempotency keys, because retries must survive restarts.
- Reject duplicate requests, causing older clients to receive HTTP 409.

<details>
<summary>Verification</summary>

- Integration: payment retry — passed.
- AWS mock: payment recovery — passed.
- Lifecycle: upgrade — failed.

</details>

## References

Refs owner/repo#42
```

References use plain links or qualified refs, without issue-closing keywords.

Preserve user-authored text on managed updates. The caller verifies the head and base and owns publication and tracker state.

## Read initiative

1. Read the first nonblank body line. Read the optional bracketed ID after `TL;DR:`. Accept a standalone bracketed ID for legacy PRs. Otherwise accept the first standalone legacy ID in the body. Skip URLs, fenced and inline code, and IDs embedded in a word, path, or token.
2. Accept Jira-shaped keys case-insensitively and normalize them to uppercase for comparison and lookup. Accept bare GitHub issue numbers with `#` and qualified `owner/repo#number` refs. Keep other explicitly mapped legacy IDs for the caller to resolve.
3. If the title has a leading bracketed ID, compare it with the body ID and report a conflict on mismatch. A title marker without a matching body ID is a conflict. An unmarked PR may omit the ID; initiative-scoped operations require it.
4. Return the body ID, absence, or the precise conflict. Tracker selection and work item lookup belong to the caller.
