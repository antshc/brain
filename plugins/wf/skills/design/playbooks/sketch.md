# Sketch

One canonical code-sketch procedure reused standalone, for Wayfinder and as Candidate context for Architect's runner. Usage first; types, signatures, module map, and rationale follow. No production code or source edits.

Read [Code-sketch contract](../references/sketch-contract.md) in full before starting. It owns output shape, local discipline and acceptance criteria; Principles owns indexed screening.

## Contexts

| Context | Inputs | Output location | Extra work |
|---|---|---|---|
| **Standalone** (`design sketch`) | Verbatim task/story/spec or resolved decisions; optional scope | `<artifact-root>/synthesis/` | Ground in code; one sketch; report and stop |
| **Wayfinder** | Topic question and supplied grounding, pinned worktree; runs in Wayfinder's session | Exact caller-assigned package root | Return package to Wayfinder for prototype approval before local integration |
| **Candidate** (Architect runner) | Task, supplied grounding/repo docs, isolated read-only working tree, selected principles, assigned package path | Exact caller-assigned path: `<artifact-root>/synthesis/` | Return to caller; no implementation or independent user handoff |

The artifact root is `<repo-root>/tmp/design-<slug>/` per `SKILL.md`. Explicit caller roots override temporary defaults. In every context the package contains `rationale.md`, `module-map.md`, and `sketch/` with language-native source files.

## Workflow

1. **Repository contract.** Read the architecture, relevant ADRs/Concepts, and glossary. Candidate context reuses the supplied files, reading any not already loaded. Record deviations as open questions.
2. **Ground.** Standalone: inspect affected entry points, callers, types, and boundary invariants. For wide lookups, spawn the wf plugin's `how` agent per lookup with the bounded question, target checkout/ref, thoroughness, and relevant grounding already loaded; it returns cited findings inline. Spawn it per the `research` skill's `how` spawn rule, including the model and effort from the `subagents` skill's `how` role. Blocked lookup → record it and continue independent work. Skip only for genuinely greenfield work. Wayfinder: use supplied grounding and send wide gaps to `how` the same way. Candidate (runs in the Architect runner): use supplied grounding, inspect only missing local evidence directly, and report wide gaps as unknowns; never load `research` or spawn subagents. Unreadable touched code → report 'Sketch incomplete'; never invent its shape.
3. **Usage.** Write quickstart and two or three concrete consumer call sites before designing the types. Explicitly state incompatible callers and invariants.
4. **Shape.** *Follow `principles` skill: selected principles matching the design.* Draft module map, types, signatures, and `not implemented` bodies. Confirm every call site resolves under the [Code-sketch contract](../references/sketch-contract.md).
5. **Screen.** *Follow `principles` skill: `Screen design red flags`.* Candidate and runner use the supplied selected principles independently. Correct every hit or record an unresolved question before returning.
6. **Rationale.** Use the shared rationale template, with concrete whole-shape alternatives and no placeholders. Candidate/Wayfinder: leave choice to caller. Standalone: omit synthesis decision.
7. **Finish.** Candidate/Wayfinder: return the assigned package to caller and stop; no commits, merges or cleanup of caller-owned worktrees. Standalone: report absolute artifact paths, usage excerpt, module map, and open questions, then stop.

## Follow-up

An explicit later request may start Architect with the completed standalone `synthesis/` package for review or implementation. Never silently invoke Architect or implement as part of `design sketch`.
