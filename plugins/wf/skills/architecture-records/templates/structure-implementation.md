# Structure implementation — body template

```md
# {{conceptTitle; verb + thing the reader is about to build or change}}

**Use when:** {{triggerWords}}
**At stake:** {{silentFailure; what still compiles and passes tests when done wrong}}

## Seed

`{{seedType}}`: {{seedRole; lets a reader find a substitute after a rename}}. Search every reference to it and its sibling types, and where each is registered. Each hit is a slot: fill it or say why not.

## Forks

Answer each in the design, with code evidence, before coding.

| Question | Yes | No |
|---|---|---|
| {{forkQuestion; only the task can answer it}} | {{yesConsequence}} | {{noConsequence}} |

## Rules

- {{rule; MUST or NEVER about the new code, not only the existing code it calls}}

## Blind spots

- {{missedSlot; what the Seed trace cannot reach}}; search `{{searchToken}}`

## Traps

- {{trap; where the Seed or its neighbours mislead}}

## Done when

- {{doneCheck; observable}}
```

Keep the headings and the two fixed instructions verbatim. Omit `Forks`, `Blind spots` or `Traps` when empty. No Seed code yet → replace the Seed paragraph with `No seed yet: {{seedRole}}.`
