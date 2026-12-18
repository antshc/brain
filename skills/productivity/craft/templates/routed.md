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

<!-- @: Each playbook contains inputs, procedure with failure policy and Done when, output; link conditional resources here. -->
