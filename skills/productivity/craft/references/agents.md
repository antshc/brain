# Agents

## Rules

- Route reusable procedures to skills, universal rules to repository instructions, callable capabilities to tools/MCP, and security and scheduling to runtime controls.
- Agent body MUST NOT reference files directly; use skill-call syntax for skills and names for agents. Subagent prompt files follow Syntax *Subagent prompt file*.

## Structure

Sentence-case title; one responsibility, material boundaries and autonomy. Shape reasoning around intent, constraints and decision criteria; add inputs, tools, routing, gotchas and output contracts only as needed. No mandatory body sections. Specify edit or read-only status where material.
