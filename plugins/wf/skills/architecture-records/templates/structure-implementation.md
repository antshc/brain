# Structure implementation — body template

```md
# {{conceptTitle; verb + thing the reader is about to build or change}}

**Use when:** {{triggerWords}}

## Why

{{why; 2-3 sentences: what in this system forced the concept, what breaks without it}}

## How it works

This is the intended design; code that differs from it is listed under Traps.

{{idea; 1-2 sentences}}

{{flowOrParts; optional diagram or Part and Owns table}}

{{boundariesAndLifecycle; short present-tense bullets, grouped under lead-ins such as "Boundaries:" and "Over its life:"}}

## Seed

`{{seedType}}`: {{seedRole; lets a reader find a substitute after a rename}}. Search every reference to it and its sibling types, and where each is registered. Each hit is a slot: fill it or say why not.

## Forks

Settle each before writing code, from the task and code evidence. Record the answer with your work; if neither settles it, ask or report it instead of guessing.

| Question | Yes | No |
|---|---|---|
| {{forkQuestion; only the task can answer it}} | {{yesConsequence}} | {{noConsequence}} |

## Blind spots

- {{missedSlot; what the Seed trace cannot reach}}; search `{{searchToken}}`

## Traps

- {{trap; where the Seed or its neighbours mislead}}
```

Keep the headings and the fixed sentences verbatim. Omit `Forks`, `Blind spots` or `Traps` when empty; without `Traps`, end the first sentence of `How it works` at "design". No Seed code yet → replace the Seed paragraph with `No seed yet: {{seedRole}}.`
