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

- Title: `[initiative ID] <conventional commit subject>`.
- Body: `TL;DR: [initiative ID]`.
- Initiative ID: canonical, matching title/body; omit if unavailable; required for managed initiatives.
- Start with zero bullets, a valid result. Add one only for a fact that a reviewer who has read the whole diff still would not know: non-obvious effects, backward-compatibility breaks, facts outside the diff (missing dependencies, unwired code, global side effects, unverified assumptions), or a decision's rejected option or constraint.
- Omit scope, requirements, task lists, "add X" summaries, routine changes, behavior the code states plainly, "unchanged" claims, and obvious explanations. A reason does not save a restated change.
- Before publishing, name each bullet's source beyond the diff: caller, config, base branch, runtime, rollout or ticket. No source → delete the bullet.
- Open each bullet with who or what is affected (client, operator, data, rollout) and give the consequence. Do not open with a change verb such as Add, Register, Keep or Replace.
- In bullets, link only files outside the diff.
- Check every bullet against the diff. Check every write path before claiming "only X changes", and name global side effects.
- Check the base branch for anything the change references but the diff lacks, and say where it lands.
- Verification: 3–7 critical feature-scoped results when available; test kind, scenario, observed result. Report failures/gaps; no invented results. Evidence labels: last 1–2 path elements.

Example:

```md
TL;DR: [PAY-42]

- Older mobile clients report HTTP 409 as a failed payment, so release the client fix first.
- A rollback leaves the idempotency key column in the database. Drop it by hand.
- The production chart does not set `PAYMENT_KEY_TTL_HOURS`, so keys expire after the 24-hour default. ([values.yaml](deploy/values.yaml))

<details>
<summary>Verification</summary>

- Integration: payment retry — passed.
- AWS mock: payment recovery — passed.
- Lifecycle: upgrade — failed.

</details>
```

No bullet for the new key store, the duplicate check or the added tests: the diff shows them.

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
