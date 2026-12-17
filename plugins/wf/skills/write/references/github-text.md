# GitHub text: PR descriptions, commit messages, and review comments

The caller's format reference owns structure, required sections, subjects, and markers. This file owns prose only.

## Shared rules

- Write in the present tense and active voice. Name who does what: "the retry loop caps the delay", not "the delay is capped".
- Put symbols, paths, flags, and commands in code font.
- Write a briefing a reviewer can read in under a minute.
- Link swarm logs, SHA lists, and metric tables. Do not paste them.
- Put code, commands, and output in fenced code blocks. Write real paths and symbol names.
- Make every count or tree claim true at the commit that lands it, and include the command that regenerates it.

## PR description

- Use terse bullets: hard-to-reverse change, because rationale; or change, causing a non-obvious side effect outside functional scope.
- Omit user stories, routine changes and obvious explanations.
- Omit decision bullets entirely when no hard-to-reverse changes or non-obvious side effects qualify.
- Verification: select 3–7 most critical feature-scoped results when available. Use test kind, human-readable scenario and observed result; exclude unrelated regression tests. Report failures and gaps; never invent results. Link evidence using the last 1–2 path elements as labels.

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
