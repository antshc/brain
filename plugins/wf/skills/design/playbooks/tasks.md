<!-- Prompt XML and literal placeholders are intentional. -->
<!-- markdownlint-disable MD033 -->

# Tasks

Turn one Spec into a user-approved, ordered stack of self-contained implementation tasks linked to that Spec. Each task merges into the base on its own, bottom first.

## Inputs

- `{{specIssueNumber}}` — parent Spec issue; required online.
- `[implementationDetails]` — inline text or file path (e.g. `plan.md`, `/memories/session/plan.md`); replaces the spec body as slicing source.
- `offline {{localSpecPath}}` — explicit offline mode; needs local spec content plus Initiative/source-repository metadata.

Load [Task operations](../references/github.md#task-operations) before any GitHub read/write or offline save.

## Constraints

- **Approval guard:** **MUST NOT** create, label, link, or save tasks (GitHub issues or `docs/tickets/` files) until the user explicitly approves the current breakdown in step 4. Silence, partial feedback, corrections, and ambiguous replies are not approval. Any slice change after approval needs re-presentation and re-approval. Before approval, only read and draft. Rationale: published tasks create tracker state the user must clean up.
- **MUST NOT** close or modify the parent Spec issue.
- **Source precedence:** spec (or supplied implementation details) is authoritative for behavior and requirements; matched Concepts/ADRs for implementation patterns and policies; code for current state. On conflict, surface it in step 4; do not silently pick a side.
- **Label guard:** every created task **MUST** carry `hitl`, whatever its HITL/AFK type. **MUST NOT** create or apply an `afk` label or any label encoding HITL/AFK type. Rationale: `implement` skips `hitl` tasks; the user removes `hitl` to release a reviewed task for execution.
- Use offline publishing only when explicitly requested or after a reported GitHub/tool/authentication failure. **MUST NOT** report offline or partial output as GitHub success.

## Workflow

### 1. Resolve inputs

Reject an explicit `auto` argument as unsupported before any publication; do not treat it as approval.

Determine mode:

- **Online, spec only:** resolve the tracker repository once from the docs/harness root (current repository for single-repo work) through *Load and follow the `git` skill to run verified Git mechanics* using Repository → `{{trackerRepository}}` (tracker, not the source repository). Fetch via [Read spec](../references/github.md#read-spec); slicing source = issue title, body, and comments. Spec body has a **Design sketch** decision → also run [Read design sketch](../references/github.md#read-design-sketch).
- **Online, spec + implementation details:** resolve `{{trackerRepository}}` and read the spec as above; slicing source = implementation details (read file paths; use inline text directly).
- **Explicit offline:** follow [Offline task publishing](../references/github.md#offline-task-publishing); use the supplied local spec and metadata; skip all GitHub lookups.

Set `{{repoLabel}}` to the spec's single `repo:target:<owner>/<name>` label (offline: from metadata). Missing `{{specIssueNumber}}` online, missing offline spec/metadata, or zero/several routing labels → ask the user; **MUST NOT** invent values.

*Done when* slicing source, `{{specIssueNumber}}`, `{{repoLabel}}`, and (online) `{{trackerRepository}}` are known.

### 2. Explore code and records

- Explore affected code until you can name current behavior, module/folder boundaries, dependencies, shared files, integration layers, and verification seams. For restructuring, inspect project references, namespace/path conventions, build configuration, and existing regression tests. Reuse exploration already done this session.
- Use `GLOSSARY.md` vocabulary for task titles and bodies.
- Read the `Architecture Decision Records` and `Crosscutting Concepts` indexes in `ARCHITECTURE.md`; open each record relevant to the changed area.
  - **Concepts** (shared domain behavior, implementation patterns, operational policies such as layering, validation, persistence, testing) — slices and their acceptance/testing decisions **MUST** conform.
  - **ADRs** (localized decisions) — respect and reference them in task bodies.
- Find prefactoring that makes the change easy: "Make the change easy, then make the easy change."
- Find the repository's existing toggle mechanism (tweak, configuration key, feature flag) and its default-off pattern.

*Done when* matched Concepts/ADRs, prefactor candidates, the toggle mechanism (or its absence), and source conflicts are listed.

### 3. Select strategy and draft tasks

Choose task boundaries using the plan/spec and the inspected codebase:

<task-decomposition-rules>

- **Functional:** Prefer one complete business capability across touched layers. For small API services with existing API integration tests, keep endpoint, domain, persistence/integration, and tests in a cohesive functional slice. In larger systems prefer cohesive end-to-end vertical slices. Allow technical prerequisites only with named consumers, a stable deliverable, and independent verification.
- **Structural:** Group file/folder moves, renames, namespace and project relocation, and required reference updates by independently movable structural unit. Preserve business behavior and public contracts; do not introduce unrelated logic changes.
- **Behavior-preserving refactoring:** Group work by coherent implementation boundary and regression coverage; preserve externally observable behavior.
- **Mixed:** Put truly necessary structural or prefactoring prerequisites first.
- **Merge safety:** every task merges into the base alone, on top of the tasks below it, and leaves it shippable: builds, existing tests pass, production behavior unchanged or complete. Hide incomplete user-visible behavior behind the repository's existing toggle, default off; reuse one toggle per initiative. A task that cannot be safe alone merges with its neighbor.
- Size by cohesion, context load, integration risk, stable contracts, and reviewability as one PR—not estimated duration. Merge trivial work when review overhead dominates. Split at independently mergeable, stable-contract boundaries. Never split solely to shorten runtime.
- Give each task an included outcome, exclusions, producer contracts/assumptions, and acceptance-to-check evidence mapping. Prefer existing API integration tests for API behavior; supplement with focused contract, concurrency, retry, or boundary checks where needed. Structural work uses deterministic location/reference checks and existing regression tests.
- Type each task `HITL` (needs human interaction, e.g. architectural decision or design review) or `AFK` (implementable and mergeable without humans). Prefer AFK.
- Overlapping writes: merge the tasks or move the shared edit into the lower one.

</task-decomposition-rules>

The `implement` planner selects implementer models; do not encode model preferences in task bodies.

Order the tasks into one linear **stack**, bottom first: prefactoring and dark scaffolding, then behavior behind the toggle, then the task that enables or removes the toggle when the spec asks for it. Producers come before consumers. Each task is blocked by its predecessor only. Use stable slice IDs before publication, then map them to issue identities.

*Done when* every spec Functional Requirement, Business Rule, and Edge Case maps to at least one task or is flagged as uncovered.

**Design sketch (only when read in step 1):**

- Sketch files are grouped by module or concern; target repo paths come from `module-map.md` (new, modified, deleted files with their sketch file). Without a module map, sketch paths are intended target locations.
- Follow the sketch's module boundaries for task ownership; prefactoring and scaffolding the sketch defines come first.
- Every sketch file (not `module-map.md`) maps to at least one task; list unmapped files in step 4 as uncovered.
- Sketch conflicts with a Requirement, Concept/ADR, or current code → Requirement wins, then Concepts/ADRs; surface the conflict in step 4 and record `Sketch deviation: {{what}} — {{chosen}} because {{reason}}` in that task's Implementation Decisions. Never drop a sketch type, signature, or boundary silently.
- No sketch → none of this applies; omit **Related Spec Artifacts** from tasks.

### 4. Review the breakdown with the user

Present a numbered list; per task show:

- **Title**: short descriptive name
- **Type**: HITL | AFK
- **Position**: stack position, bottom = 1
- **Merge safety**: why it is safe alone; toggle mechanism/name/default or `none`; enabling task
- **Outcome and exclusions**: bounded deliverable and out-of-scope work
- **Producer contracts/assumptions**: required inputs and unresolved evidence
- **Verification seam**: criteria-to-check mapping, commands/prerequisites, expected evidence
- **Functional Requirements covered**: spec requirement numbers addressed (full verbatim text is copied into each task in step 5)

Then print the stack as a table `# | Slice | Toggle` bottom first; list uncovered requirements and source conflicts.

Ask in ordinary conversation; **MUST NOT** use question/input tools:

- Does the granularity feel right (too coarse / too fine)?
- Does every producer sit below its consumers? Is each task safe to merge alone, with the right toggle?
- Should any slices be merged or split?
- Are HITL/AFK types correct?

**On correction:** apply it, recompute the order, print the full updated breakdown and stack table, then end the turn awaiting approval. **MUST NOT** publish in the same turn as a correction.

*Done when* the user explicitly approves the current breakdown.

### 5. Publish tasks

Before any write, confirm the approval guard holds for the current breakdown; otherwise return to step 4.

*Load and follow the `write` skill to write and update implementation tasks, using route `task`*, once per approved slice. Supply parent Spec, approved scope/exclusions, verbatim requirements, merge-safety decisions, decisions, Concepts/ADRs, affected layers, sketch/artifact excerpts and criteria-to-check mapping. Require complete bodies and return authoring gaps before publication; numbers alone never replace source text. Decomposition, approval, labels and native links remain here.

Branch on mode:

- **Offline:** save approved bodies and the stack order via [Offline task publishing](../references/github.md#offline-task-publishing); skip GitHub steps below.
- **Online:**
  1. Run [Reconcile reruns](../references/github.md#reconcile-reruns); reuse matched children, create only missing ones.
  2. Per missing slice, run **Create sub-issue** with `parentIssueNumber` = `{{specIssueNumber}}` and label `hitl,{{repoLabel}}` (per **Label guard**).
  3. After every task exists, run **Link blocking** for each slice above the bottom: `issueNumber` = slice, `blockedBy` = its predecessor's issue number; link only missing edges.

**Failures:**

- Label not found → follow [Labels](../references/github.md#task-labels), then retry the failed operation once.
- Other GitHub/tool/authentication failure → stop dependent operations, report the failed operation, and preserve known issue numbers, completed/pending links, and remaining drafts via [Offline task publishing](../references/github.md#offline-task-publishing).

## Completion criteria

- **Online:** every approved task has exactly one child issue under `{{specIssueNumber}}` labeled `hitl` and `{{repoLabel}}`, no `afk` label; each body contains every template section (Contracts Delta only when a contract is touched; Related Spec Artifacts only when a sketch was read); each task above the bottom is natively blocked by its predecessor, confirmed by reread; parent Spec unchanged. Report the final stack as `# | Task | Toggle` bottom first, with fully qualified issue identities.
- **Offline or partial:** report local paths and unpublished/partially published status; no invented GitHub issue numbers.
