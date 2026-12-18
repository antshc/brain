---
name: {{name}}
description: >-
  {{outcome}}. Use for '{{trigger}}'.
---

# {{title}}

{{scope}}

Apply explicitly requested sections and those matching the current task; re-evaluate when context changes.

| Section | Apply when |
|---|---|
| {{section A}} | {{condition A}} |
| {{section B}} | {{condition B}} |

## {{section A}}

- {{rule}}

## {{section B}}

- {{rule}}

<!-- @: No fixed sequence; apply all matching sections, skip unrelated rules, and read linked sections fully before use. -->
