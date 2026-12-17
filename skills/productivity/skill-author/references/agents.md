# Agent rules

Custom coding agents (Copilot, Claude Code, Codex, Gemini CLI, Grok Build). Applies with wording.md.

## Contents

- Layer test
- Description and metadata
- Platforms
- Constraints and verification
- Coding agents
- Planner agents
- Skeleton
- Checklist

## Layer test

An agent defines **who**: one specialized role for recurring work needing distinct instructions, tools, or isolated context. Place everything else in its layer:

| Content | Layer |
|---|---|
| Rules for every task | Repository instructions (`AGENTS.md`, `copilot-instructions.md`) |
| Reusable procedure, long examples | Skill; the agent references it, never copies it |
| Callable capability | Tool / MCP |
| Trigger, order, retries, handoffs | Workflow |
| Security, invariants, pass/fail | Gate: permissions, hooks, sandbox, branch protection, CI |

**MUST NOT** enforce scheduling or security only in prompt text; report the runtime control needed.

## Description and metadata

- `[Capability]. Use when [trigger]. Do not use when [exclusion].` or `Use [sibling] for [territory].` Imperative, one observable outcome, user words; no "expert developer" or "helps with coding".
- No sibling description selects for the same request.
- `name`: lowercase, hyphenated (platform convention wins), role noun, matches file.
- **Tools least privilege:** explorers read/search; reviewers and verifiers read/search/execute, no edit; grant only tools a workflow step uses. Add model, effort, turns, or timeout only when the input names them. No credentials in files.

## Platforms

| Platform | Location | Format, fields |
|---|---|---|
| GitHub Copilot | `.github/agents/*.agent.md`, `plugins/<plugin>/agents/` | YAML + Markdown; `name`, `description`, `tools` (`read`, `search`, `edit`, `execute`), `model`, `target`; omitted `tools` = all |
| Claude Code | `.claude/agents/*.md` | YAML + Markdown; `name`, `description`, `tools: Read, Grep`, `model`, `skills`, `permissionMode`, `isolation` |
| OpenAI Codex | `.codex/agents/*.toml` | TOML; `name` (underscores), `description`, `developer_instructions`; inherits parent permissions |
| Gemini CLI | `.gemini/agents/*.md` | YAML + Markdown; `name`, `description`, `kind`, `tools` list, `model`, `max_turns`, `timeout_mins` |
| Grok Build | `.grok/agents/` | Verify fields in client docs |

Derive platform and folder from the target path or sibling agents. Multi-platform: one canonical body, thin per-client adapters holding metadata.

## Constraints and verification

- `MUST`/`MUST NOT` sparingly for invariants, with terse rationale when consequential; `SHOULD`, `MAY`, `IF … THEN`, `STOP`, `RETURN` for the rest. Prohibit plausible substitutions. Repeatedly ignored rule → shorten the file or use a hook, not emphasis.
- Name executable checks; require evidence (command, exit code, logs, artifact) and per-check status `passed | failed | unavailable | not run`; confirm intended tests actually ran.
- Select affected checks; broad suites belong to CI.

## Coding agents

- One ticket or plan slice per run; stop exploring once affected symbols, callers, contracts, conventions, test counterparts, and build boundary are known.
- Reuse existing models, utilities, fakes, layering; no speculative abstractions or unrelated cleanup.
- Test strategy by risk, not mandatory TDD:

| Change | Strategy |
|---|---|
| Bug, regression | Failing test first |
| Uncertain or critical logic | Test-first |
| Refactor, legacy code | Characterization tests first |
| Public API, serialization, boundary | Contract first plus integration check |
| Clear feature | Focused test-after with failure and boundary cases |
| Mechanical edit with coverage | Existing checks |

- Carry: MUST verify every changed behavior with observed evidence; MUST run integration tests when changed boundaries can break them; MUST NOT weaken a valid test to go green; MUST NOT skip required checks. RETURN changes, commands, per-check status, tests not run, risks.
- Keep verifier and reviewer agents independent of the implementer.

## Planner agents

Decompose a spec or plan into a machine-readable task graph for a scheduler. Tools: read, search only.

1. Inventory requirements and acceptance criteria; flag contradictions.
2. Map affected code at the base revision.
3. Put unstable shared contracts (API, schema, migration) in a prerequisite task.
4. Draft the fewest vertical slices, each with observable result, test seam, bounded write ownership; tests ship with each slice.
5. Add a blocker edge only when the consumer cannot build or verify without the producer; list write conflicts (shared files, DI, manifests, migrations) separately.
6. Validate: acyclic, every requirement mapped to a task and check, no overlapping write ownership among ready tasks.

- Size by coupling and feedback time, never by worker count; a sequential graph is valid.
- MUST ground paths and interfaces in the base revision; MUST preserve valid existing tickets when replanning; MUST NOT edit code, manage worktrees, or guess product decisions (return open questions).
- Output: per task id, title, behavior, scope, write paths, blockers, conflicts, checks, acceptance; plus failure shape. Reuse the repository's ticket schema when present.

## Skeleton

Frontmatter (platform fields); `# Role` (one sentence, one outcome); Invocation (use when / not when); Inputs; Scope (owns / does not own); Constraints; Tools and permissions; Workflow (steps with observable results); Verification; Completion and failure (done, blocked report, preserve unfinished work); Output (fields for the next actor). Merge sections for very small agents; keep Constraints and Output.

## Checklist

- Layer test passed; one responsibility; description exclusive.
- Least-privilege tools, each mapped to a step; runtime controls listed.
- Procedures referenced from skills; workflow short.
- Verification with evidence and per-check status; coding or planner rules applied when relevant.
- Completion, blocked behavior, and output contract defined; no secrets.
