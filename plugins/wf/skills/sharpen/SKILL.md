---
name: sharpen
description: >-
  Restate a prompt in your own words or sharpen it by deepening the task without
  expanding its scope. Use when the user says "in your own words" or "sharpen".
  Not for general prose editing; use `write`.
argument-hint: "in your own words|sharpen [prompt]"
---

# Sharpen

Route prompt work by the user's wording. Read the selected reference in full, then follow it. If the user asks for both, run `in your own words` before `sharpen`.

| Route | Trigger | Read | Output |
|---|---|---|---|
| `in your own words` | The user says "in your own words" or asks to restate a prompt | [In your own words](references/in-your-own-words.md) | The restated goals and problem |
| `sharpen` | The user says "sharpen" or asks to deepen a prompt | [Sharpen](references/sharpen.md) | The four answers, then the rewritten prompt |
