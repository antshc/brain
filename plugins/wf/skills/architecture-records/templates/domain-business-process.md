# Domain business process — body template

One page covers one **Business Capability** — what the business can do. The capability is the record's title and the `{{slug}}` of its filename.

```md
# {{businessCapability}}

**Use when:** {{triggerWords}}

## Why

{{why; 2-3 sentences: the business outcome, and what goes wrong without these rules}}

## How it works

This is the intended behaviour; code that differs from it is listed under Traps.

{{idea; 1-2 sentences: who starts what}}

{{stateDiagram; optional: domain states as nodes, actions as edges}}

{{outcomeTable; columns Action, Result, When it cannot finish; add Allowed when if no diagram shows it}}

{{rules; short present-tense bullets: what is never allowed or never automatic, and what happens after a restart}}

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

Keep the headings and the fixed sentences verbatim. Omit `Forks`, `Blind spots` or `Traps` when empty; without `Traps`, end the first sentence of `How it works` at "behaviour". No Seed code yet → replace the Seed paragraph with `No seed yet: {{seedRole}}.`

One table row per action with its own actor, trigger and business outcome; a variation of the same action goes in its cells. State outcomes a stakeholder observes, in business terms and exact state names, not mechanisms.
