<!-- Prompt XML and literal placeholders are intentional. -->
<!-- markdownlint-disable MD033 -->

# Specification template

<spec-template>

## Problem Statement

<!-- Writing style: terse, concise, non-technical -->

The problem that the user is facing, from the user's perspective.

## Solution

<!-- Writing style: terse, concise, non-technical -->

The solution to the problem, from the user's perspective.

## Requirements

<!-- Writing style: non-technical, solution agnostic -->

Repeat the `### {{n}}. {{stakeholderRequirement}}` heading and details block per Requirement set.

<!-- @: every item opens with its behavior or condition, never a shared lead-in phrase; one obligation each; fewest items covering every obligation -->

Never open an item with a lead-in repeated across items: `The system must`, `The system shall`, `The system should`, `The system will`, `The system can`, `The application`, `The service`, `It must`, `Must`, `Shall`, `Should`, `Ensure that`, `Make sure that`, `Verify that`, `Users can`, `The user can`, `There should be`. Drop the lead-in and start with the behavior verb or the condition.

### {{n}}. {{stakeholderRequirement}}

<details>
<summary>{{n}}. {{stakeholderRequirement}}</summary>

**Functional Requirements:**

What the system must do — concrete, testable, externally visible behavior. Avoid implementation detail. Write each as an imperative behavior opening with its verb (`Retain`, `Allow`, `Reject`), without a lead-in phrase.

A complete, numbered list of functional requirements. Each functional requirement should be in the format of:

{{n}}. {{behavior}} when {{condition}}.

<functional-requirement-example>
1. *Retain deleted files for 30 days before permanent deletion.*
2. *Allow administrators to restore a deleted file to its original location.*
</functional-requirement-example>

This list of Functional requirements should cover all relevant behavior in this Requirement set.

**Business Rules:**

<!-- Omit if no business rules exist for this Requirement set. -->

Invariants that must always hold, independent of any single user action. Open with the condition; state the invariant as a fact, without a lead-in phrase. Each rule should be in the format of:

{{n}}. If {{condition}}, {{invariant}}.

**Edge Cases:**

<!-- Omit if no edge cases exist for this Requirement set. -->

Boundary conditions and their expected handling. Open with the boundary condition; state the handling as the outcome, without a lead-in phrase. Each edge case should be in the format of:

{{n}}. {{boundaryCondition}} → {{expectedHandling}}.

</details>

## Implementation Decisions

<!-- The first bullet names the Design sketch artifact; when no accepted design package exists, describe the modules in prose instead. -->

A list of implementation decisions that were made. This can include:

- if this spec has the **Design sketch** artifact  mention it existence
- The modules that will be built/modified:
- The interfaces of those modules that will be modified
- Architectural decisions and Concepts
- Technical clarifications from the developer
- Specific interactions

MUST NOT include specific file paths or code snippets. They may end up being outdated very quickly. Target paths belong in the **Design sketch** artifact.

Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it within the relevant decision and note briefly that it came from a prototype. Trim to the decision-rich parts — not a working demo, just the important bits.

## Contracts Delta

<!-- Omit only when the Contracts gate listed no kinds. -->

*Use `doc-contracts` skill: write an API, database, resource, or GUI contract delta as a terse diff* once per touched kind (API, Database, Resource, other, GUI); inline its output verbatim, one block per kind, ordered API → Database → Resource → other → GUI.

## Testing Decisions

A bullet list of agreed testing decisions: relevant test categories, observable seams, reusable coverage described by behavior, and known gaps. Omit test-file paths, fixed test-method names, and all skill references.

## Out of Scope

A description of the things that are out of scope for this spec.

## Further Notes

Any further notes about the Initiative.

</spec-template>
