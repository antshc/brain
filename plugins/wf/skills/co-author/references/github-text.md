# GitHub text: PR descriptions, commit messages, and review comments

This file owns PR format and GitHub prose. Other caller formats own structure, subjects and markers.

## Shared rules

- Write in the present tense and active voice. Name who does what: "the retry loop caps the delay", not "the delay is capped".
- Put symbols, paths, flags, and commands in code font.
- Write a briefing a reviewer can read in under a minute.
- Link swarm logs, SHA lists, and metric tables. Do not paste them.
- Put code, commands, and output in fenced code blocks. Write real paths and symbol names.
- Make every count or tree claim true at the commit that lands it, and include the command that regenerates it.

## Pull requests

### Draft

Use a canonical initiative ID when available, such as a Jira key or qualified GitHub issue reference. Use the same ID in title and body; omit it from both when unavailable. Managed initiative workflows still require their ID.

Title example: `[PAY-42] fix(retry): cap retry delay`. The portion after the marker is a conventional commit subject.

Start with `TL;DR: [initiative ID]` or `TL;DR:` when no ID is available. Use the template below.

- Include: TL;DR of hard-to-reverse decisions or non-obvious effects.
- Omit: user story scope, requirements, routine changes and obvious explanations.
- Verification: select 3–7 most critical feature-scoped results when available. Use test kind, human-readable scenario and observed result; exclude unrelated regression tests. Report failures and gaps; never invent results. Link evidence using the last 1–2 path elements as labels.

Template (omit initiative ID if unavailable, decision bullets if none qualify, and References if unused; file links use repository-relative paths):

```md
TL;DR: [initiative ID]

- <change>, because <rationale>. ([filename](path), [filename](path))
- <change>, causing <effect>. ([filename](path))

<details>
<summary>Verification</summary>

- <test kind>: <scenario> — <result>.

</details>

## References

<references>
```

Example (illustrative paths):

```md
TL;DR: [PAY-42]

- Persist payment idempotency keys, because retries must survive restarts. ([PaymentStore.cs](src/PaymentStore.cs), [RetryHandler.cs](src/RetryHandler.cs))
- Reject duplicate requests, causing older clients to receive HTTP 409. ([PaymentApi.cs](src/PaymentApi.cs))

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

### Read initiative

1. Read the first nonblank body line. Read the optional bracketed ID after `TL;DR:`. Accept a standalone bracketed ID for legacy PRs. Otherwise accept the first standalone legacy ID in the body. Skip URLs, fenced and inline code, and IDs embedded in a word, path, or token.
2. Accept Jira-shaped keys case-insensitively and normalize them to uppercase for comparison and lookup. Accept bare GitHub issue numbers with `#` and qualified `owner/repo#number` refs. Keep other explicitly mapped legacy IDs for the caller to resolve.
3. If the title has a leading bracketed ID, compare it with the body ID and report a conflict on mismatch. A title marker without a matching body ID is a conflict. An unmarked PR may omit the ID; initiative-scoped operations require it.
4. Return the body ID, absence, or the precise conflict. Tracker selection and work item lookup belong to the caller.

## Commit message body

- Leave the subject unchanged. Edit only the body and preserve footers.
- Explain why the change was made. The diff already shows what changed.

## Review comment

- Keep the comment short and peer to peer. The caller's review-comment format owns tone, structure, and hidden metadata.
- State the concern and its concrete effect before any suggestion.

## Worked example

Before:

> Configuration of the proto import ratchet budget script parameters is performed via budget.json. Note that it's important to remember that running with --write, which updates the committed budget to reflect the current count, should only be done when lowering it. If exceeded, CI fails.

After:

> `budget.mjs` reads the committed budget from `budget.json` and counts the files that import protos. If the count exceeds the budget, CI fails. Run `budget.mjs --write` only to lower the budget.
