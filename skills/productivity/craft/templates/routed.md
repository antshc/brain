---
name: {{name}}
description: >-
  {{outcome}}. Use for '{{trigger A}}' or '{{trigger B}}'.
---

# {{title}}

{{shared scope and constraints}}

## Routing

| Route | Select when | Read fully |
|---|---|---|
| `{{routeA}}` | {{trigger}} | [{{playbook A}}]({{path A}}) |
| `{{routeB}}` | {{trigger}} | [{{playbook B}}]({{path B}}) |

Honor explicit route; resume active route on replies; unknown → report choices. {{ambiguity and combined order}}

<!-- @: For indexed rules, replace Route with Item, Select when with Apply when, and omit route-specific continuation; keep short rules inline under named headings. -->
<!-- @: Each playbook contains inputs, procedure with failure policy and Done when, output; link longer rules and conditional resources here. -->
