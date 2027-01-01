# Incremental evolution

## Change scope

Applies to every language. An explicit task request overrides it.

- **MUST** change only what the requirement or a failing build or test needs.
- **MUST** refactor only when the change cannot be made correctly or tested without it, or would otherwise copy a business rule or case logic; when committing, commit it separately.
- **MUST NOT** reformat, rename, move, reorder or simplify existing code on the way. Preserve BOM, line endings, final newline and blank lines.
- **MUST** keep existing tests' names, order, setup and mocking style; edit only what the new behavior breaks.
- **MUST** remove what the change made unused; leave and report other dead code.
- **SHOULD** use a guard clause instead of wrapping existing code in a new block.

## Laziness protocol

- **Consolidate decisions.** Do not repeat the same choice in several places. Put it behind one source of truth and pass the result as a simple flag.
- **Minimize the diff.** Make the smallest change that solves the problem. Fewer lines beat "elegant" boilerplate.

## Subtract before you add

When evolving a system, remove complexity within the change scope first, then build. Default to subtraction.

Make simplification a continual investment. Leave the design slightly simpler and more capable behind the same or smaller surface than you found it.

- Sequence removal before construction
- Cut before you polish (get to the minimum before investing in quality)
- Design for observed usage, not speculative edge cases
- No speculative validators, parsers, or guards beyond what the spec demands
- Simplify prompts (remove redundant instructions, excessive templates)
- When a reference has no novel content, delete it rather than leaving a stub

## Redesign from first principles

When integrating a change that exposes a structural mismatch, don't bolt it onto the existing design. Redesign as if the requirement had been a foundational assumption from the start.

- Read all affected files and understand the current design
- Ask: "if we were writing this from scratch with this new requirement, what would we build?"
- Propagate the change through every reference: types, docs, examples, rationale sections
- Think about the whole redesign, then deliver it incrementally

This is the method for preserving option value when integrating changes into an existing design.

## Foundational sequencing

Scaffold first. Whatever helps every later phase (CI, tests, shared types) goes first, after removing dead code within the change scope. Keep commits small and single-purpose.

## Sequence work into verifiable units

Within the planned rewrites and migrations below, apply this at explicit phase boundaries.

Order work as small units that each end in a state you can check, and do not advance until the current one is green.

In a sweep, migration, or run of similar edits, each unit is a bracket: known-good state, one change, run the check, proceed. Separate structural and behavioral changes into verifiable units. Run the per-unit check even when a tool does the edits.

Deliver in the order that proves the work: the failing test first, then the fix. The subtraction before the reshape. The baseline before the treatment. Each commit lands on its own.

## Outcome-oriented execution

Optimize for the intended, verifiable end state rather than preserving smooth intermediate states.

**Why:** Keeping every intermediate step fully stable often creates temporary compatibility code that becomes long-lived debt. Converge on the target architecture and prove correctness at explicit verification boundaries.

**Core rule:**

- Prioritize end-state integrity over transitional stability
- Intermediate breakage is acceptable when it is planned, scoped, and reversible

**Guardrails:**

- Use this for planned rewrites and migrations with explicit phase boundaries
- Declare where temporary breakage is acceptable
- Keep high-signal checks for actively touched areas while migrating
- Require full static and runtime verification at plan completion
