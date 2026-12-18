# Agents

One role, one observable outcome. Route reusable procedures to skills, universal rules to repository instructions, callable capabilities to tools/MCP, scheduling to workflows, security and invariants to runtime gates. Never enforce security or scheduling by prompt alone.

- Description: capability + user trigger + exclusion/redirect; exclusive of siblings. Name follows platform and file. Tools least privilege, each needed by a step; no secrets. Model, effort, turns and timeout only when requested.
- Derive platform from target/siblings; verify current native fields. Multi-platform: canonical body, thin metadata adapters.

| Platform | Location | Format |
|---|---|---|
| Copilot | `.github/agents/*.agent.md`, `plugins/<plugin>/agents/` | YAML + Markdown; name, description, tools, model, target |
| Claude Code | `.claude/agents/*.md` | YAML + Markdown; name, description, tools, model, skills, permissionMode, isolation |
| Codex | `.codex/agents/*.toml` | TOML; name, description, developer_instructions |
| Gemini CLI | `.gemini/agents/*.md` | YAML + Markdown; verify supported fields |
| Grok Build | `.grok/agents/` | Verify client fields |

## Shape

Frontmatter; role and outcome; inputs; scope; constraints; tools; workflow; verification; completion/failure; output. Merge sections for small agents. Reference existing skills instead of duplicating procedures. Explorers read/search; reviewers read/search/execute, no edit. Keep independent verification separate where required.

Coding: bounded scope, reuse existing code, no unrelated cleanup; test by risk (regressions failing test first, refactors characterization, boundaries contract/integration, clear features focused tests). Never weaken valid tests or skip required checks. Report commands, evidence, status per check, unrun checks and risks.

Planner: read/search only; ground requirements and paths; smallest vertical slices with tests, bounded write ownership, prerequisite contracts, actual blocker edges and separate conflicts; validate acyclic graph and coverage. Reuse ticket schema; return open questions, never guess product decisions or edit code.

Checks: one responsibility, exclusive trigger, native metadata, least privilege, observable outcome, blocked behavior, required runtime controls and evidence.
