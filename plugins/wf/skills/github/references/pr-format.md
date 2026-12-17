# Pull requests

## Draft

Use the supplied canonical initiative ID, such as a Jira key or a qualified GitHub issue reference. Report a missing ID. Use the same ID in both places.

Title example: `[PAY-42] fix(retry): cap retry delay`. The portion after the marker is a conventional commit subject.

Start the body with a standalone bracketed ID. Follow with decision bullets (omit if none), a collapsed Verification section and optional References. Apply `co-author` skill's GitHub text rules.

```md
[PAY-42]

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

1. Read the first nonblank body line. If it consists of a bracketed ID, use that ID. Otherwise accept the first standalone legacy ID in the body. Skip URLs, fenced and inline code, and IDs embedded in a word, path, or token.
2. Accept Jira-shaped keys case-insensitively and normalize them to uppercase for comparison and lookup. Accept bare GitHub issue numbers with `#` and qualified `owner/repo#number` refs. Keep other explicitly mapped legacy IDs for the caller to resolve.
3. If the title has a leading bracketed ID, compare it with the body ID and report a conflict on mismatch. A missing body ID remains a blocker even with a title marker.
4. Return the body ID or the precise problem. Tracker selection and work item lookup belong to the caller.
