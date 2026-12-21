---
name: sharpen
description: >-
  Restate a prompt in the agent's own words, then deepen the task without
  expanding its scope. Use when the user says "in your own words" or "sharpen".
  Return only the rewritten prompt. `polish` owns general prose editing.
argument-hint: "[prompt]"
---

# Sharpen

Restate the user's goal and problem first, then sharpen the task. Do not print the restatement separately.

## Workflow

1. Restate internally what you think the user's goals are and what problem they are trying to solve. Do not print this restatement.
2. Make the task deeper, not bigger. Determine:
   1. What a top professional in this field would do that the user is not asking for.
   2. The rawest material they would start from instead of what has already been digested.
   3. The specific methods and tools they would use.
   4. What, other than you or the user, would show the result is right.
3. Rewrite the prompt to ask for exactly that. Ask the agent to prototype choices an experiment can settle and recommend an option based on what it observes. Leave product or preference choices no experiment can settle for the user to make.

## Output

Return only the rewritten prompt.
