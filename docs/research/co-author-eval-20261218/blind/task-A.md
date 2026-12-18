# Move `RetryPolicy.cs` to Core

## What to build

Move `RetryPolicy.cs` from `src/Api` to `src/Core`. Update the project references required by the relocation. Do not change retry behavior or policy logic.

## Acceptance criteria

- [ ] When `dotnet test` runs from the repository root, all projects compile with `RetryPolicy.cs` in `src/Core` and the updated project references.
- [ ] When the existing retry tests run, all tests pass without changes to retry behavior, including the retry delay upper bound.

## Requirements addressed

**Functional Requirements:**

- 2.1. The retry delay has an upper bound.

## Implementation Decisions

- Relocate `RetryPolicy.cs` without changing its logic.
- Remove obsolete project references and add the references required for existing consumers to use the Core project.

## Affected layers & modules

<details>
<summary>Affected layers & modules</summary>

- `src/Api`: No longer owns `RetryPolicy.cs`.
- `src/Core`: Owns `RetryPolicy.cs` after the relocation.
- Project references: Preserve existing dependency behavior after the relocation.

</details>

## Verify section

- **Criteria:** All acceptance criteria.
- **Command:** Run `dotnet test` from the repository root.
- **Prerequisites:** None supplied.
- **Expected result:** All existing tests pass.