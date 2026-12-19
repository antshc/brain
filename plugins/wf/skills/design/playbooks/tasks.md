<!-- Prompt XML and literal placeholders are intentional. -->
<!-- markdownlint-disable MD033 -->

# Tasks

Break a Spec into tracer-bullet tasks, each declaring the tasks that block it; publish them to GitHub as sub-issues of the Spec after the user approves the breakdown.

## Inputs

- `{{specIssueNumber}}` — parent Spec issue; required online.
- `[implementationDetails]` — inline text or file path (e.g. `plan.md`); replaces the spec body as slicing source.
- `offline {{localSpecPath}}` — explicit offline mode; needs local spec content plus Initiative/source-repository metadata.

Use [Task operations](../references/github.md#task-operations) for GitHub operations and offline saves.

## Constraints

- **Approval guard:** **MUST NOT** create, label, link, or save tasks (GitHub issues or `docs/tickets/` files) until the user explicitly approves the current breakdown in step 4. Silence, partial feedback, corrections and ambiguous replies are not approval. Any slice change after approval needs re-presentation and re-approval. Before approval, only read and draft.
- **MUST NOT** close or modify the parent Spec issue.
- **Source precedence:** spec (or implementation details) for behavior; matched Concepts/ADRs for patterns and policies; code for current state. Conflict → surface it in step 4; never pick a side silently.
- **Label guard:** every task carries `hitl`, whatever its type. **MUST NOT** create or apply `afk` or any label encoding HITL/AFK. The user removes `hitl` to release a reviewed task for execution.
- Offline publishing only when explicitly requested or after a reported GitHub/tool/authentication failure. **MUST NOT** report offline or partial output as GitHub success.

## Workflow

### 1. Gather context

Reject an explicit `auto` argument as unsupported.

- Resolve `{{trackerRepository}}` once from the docs/harness root (current repository for single-repo work) through *Use `git` skill: run verified Git mechanics* using Repository. It is the tracker, not the source repository.
- Fetch the spec with [Read spec](../references/github.md#read-spec): title, body, comments. Slicing source = that, or `[implementationDetails]` when supplied. A **Design sketch** decision → also [Read design sketch](../references/github.md#read-design-sketch).
- Offline → follow [Offline task publishing](../references/github.md#offline-task-publishing); skip GitHub lookups.
- `{{repoLabel}}` = the spec's single `repo:target:<owner>/<name>` label (offline: metadata).

Missing input or routing ambiguity → ask the user. **MUST NOT** invent values.

**Done when:** slicing source, `{{specIssueNumber}}`, `{{repoLabel}}` and `{{trackerRepository}}` are known.

### 2. Explore the codebase

Explore affected code: current behavior, module boundaries, dependencies, shared files, verification seams. Use `GLOSSARY.md` vocabulary in titles and bodies. Read the `Architecture Decision Records` and `Crosscutting Concepts` indexes in `ARCHITECTURE.md`; open relevant records. Tasks **MUST** conform to Concepts and reference ADRs.

Find prefactoring that makes the change easy: "Make the change easy, then make the easy change."

**Done when:** Concepts/ADRs, prefactor candidates and source conflicts are known.

### 3. Draft vertical slices

Break the work into **tracer-bullet** tasks.

<vertical-slice-rules>

- Each slice cuts a narrow but COMPLETE path through every layer (schema, API, UI, tests): vertical, NOT a horizontal slice of one layer.
- A completed slice is demoable or verifiable on its own.
- Each slice fits a single fresh context window.
- Prefactoring goes first.
- Overlapping writes: merge slices or give the shared edit to one. Shared paths alone are not a blocker edge.

</vertical-slice-rules>

Give each task its **blocking edges**: tasks that must complete before it starts; none → starts immediately. Build an acyclic **blocker graph** (edge from blocker to dependent) over stable slice IDs. Reject cycles and missing blocker nodes; include roots.

Order the tasks as one **implementation sequence**: a topological order of the blocker graph, blockers before dependants; ties by prefactoring first, then spec requirement order. Swarm implements published tasks one at a time, lowest issue number first, so the sequence is the execution order.

**Wide refactors are the exception to vertical slicing.** One mechanical change (rename a column, retype a shared symbol) whose blast radius spans the codebase cannot land green as a slice. Sequence it as expand–contract: first add the new form beside the old; then migrate call sites in batches sized by blast radius, each a task blocked by the expand; finally delete the old form in a task blocked by every batch. When batches cannot stay green alone, let them share an integration branch that all block a final integrate-and-verify task.

Type each task `HITL` (needs a human: architectural decision, design review) or `AFK` (implementable without humans). Prefer AFK.

Design sketch: files group by module; target paths come from `module-map.md` (else sketch paths are intended locations). Follow its module boundaries; scaffolding first. Every sketch file maps to a task; unmapped → uncovered in step 4. Conflict with a Requirement, Concept/ADR or code → Requirement wins, then Concepts/ADRs; surface it and record `Sketch deviation: {{what}} — {{chosen}} because {{reason}}` in the task's Implementation Decisions.

**Done when:** every Functional Requirement, Business Rule and Edge Case maps to a task or is flagged uncovered.

### 4. Quiz the user

Present a numbered list in implementation sequence order; per task:

- **Title**: short, descriptive.
- **Type**: HITL | AFK.
- **Blocked by**: tasks that gate it.
- **What it delivers**: the end-to-end behavior it makes work.
- **Requirements covered**: spec numbers.

Then the blocker graph as `Slice | Blocked by` (`none` for roots), uncovered requirements and sketch files, source conflicts.

Ask in conversation (**MUST NOT** use question/input tools):

- Does the granularity feel right (too coarse / too fine)?
- Does each task depend only on tasks that genuinely gate it? Are overlapping writes handled without artificial edges?
- Should any tasks be merged or split?
- Are HITL/AFK types correct?

Correction → apply, recompute the blocker graph, print the full breakdown and graph, end the turn. **MUST NOT** publish in the same turn as a correction.

**Done when:** the user explicitly approves the current breakdown.

### 5. Publish

Confirm the approval guard holds for the current breakdown; else return to step 4. Write each body in the *Issue body* format below.

- **Offline:** save approved bodies and the symbolic blocker graph via [Offline task publishing](../references/github.md#offline-task-publishing).
- **Online**, strictly one issue at a time in implementation sequence order, so issue numbers ascend with the sequence (blockers first):
  1. [Reconcile reruns](../references/github.md#reconcile-reruns); reuse matched children, create only missing ones in sequence order. Existing children whose numbers contradict the sequence cannot be renumbered; report them.
  2. Per missing slice, in sequence order, **Create sub-issue**: parent `{{specIssueNumber}}`, label `hitl,{{repoLabel}}`. Never create issues concurrently.
  3. When every task exists, **Link blocking** per slice with blockers (`issueNumber` = slice, `blockedBy` = blockers' issue numbers); link only missing edges.

Failures: label not found → [Task labels](../references/github.md#task-labels), retry once. After a reported GitHub/tool/authentication failure, stop dependent operations and preserve known issue numbers, completed/pending links and drafts via Offline task publishing.

**Done when:** every approved task is a child of the Spec with `hitl` and `{{repoLabel}}`, every approved edge is a native link confirmed by reread, new issue numbers ascend with the implementation sequence, and the parent Spec is unchanged. Report `Task | Blocked by` in sequence order with fully qualified issue identities, `none` for roots. Offline or partial → report local paths and unpublished status; no invented issue numbers.

## Issue body

Self-contained for an implementing agent. Omit sections that do not apply.

<issue-template>

- **Parent:** spec title and qualified ref.
- **What to build:** the end-to-end behavior this task makes work, from the user's perspective; exclusions. Structural work: moves and reference updates, logic unchanged.
- **Acceptance criteria:** `- [ ]` one pass/fail check each, `When X, then Y` or `If X, then Y`; one per addressed Business Rule, Edge Case, error. Glossary terms.
- **Requirements addressed:** number and verbatim spec text.
- **Implementation decisions:** decisions, producer contracts, assumptions (unverified marked), sketch deviations.
- **Concepts/ADRs:** each constraining rule as it applies here, with its record link.

</issue-template>

Avoid specific file paths and code snippets: they go stale. Exception: a prototype snippet that encodes a decision more precisely than prose (state machine, schema, type shape); inline the decision-rich part and note its source.
