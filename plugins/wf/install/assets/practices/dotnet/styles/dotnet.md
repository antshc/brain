# .NET code conventions

- Follow the repository's existing naming, formatting, project layout, and dependency direction; check neighboring code before editing.
- Keep changes inside the affected functional slice and follow the repository's project boundaries.
- Dispose resources whose lifetime the changed code owns, including async resources; leave injected dependencies to their owner.
- MUST prefer deep modules and avoid speculative features.
- SHOULD match existing style in the touched project (namespace style, using placement, class layout).

## Rule priority

1. Direct user task instructions.
2. Existing local project conventions in touched files.
3. This policy.

Required contract compatibility overrides naming and signature evolution rules.

Rule groups below are ordered MUST, MUST NOT, SHOULD, MAY.

## Style source of truth

- The repo's `.editorconfig` is the build-enforced source of truth for naming and formatting. Violations of its `error`-severity rules fail the build.
- MUST treat this policy as a summary of the `.editorconfig` rules most relevant to hand-written code, not a replacement; when in doubt, check `.editorconfig` directly.
- Where this policy is stricter than `.editorconfig` (noted inline), MUST follow this policy; it will not break the build but is still required.

## Naming

- MUST apply these naming styles (mirror `.editorconfig` `dotnet_naming_rule.*`):

| Scope | Style | Example |
|-------|-------|---------|
| Private fields | `m_camelCase` | `m_repository` |
| Private static fields | `s_camelCase` | `s_instance` |
| Private constants | `c_camelCase` | `c_maxRetries` |
| Protected constants | `c_camelCase` | `c_defaultTimeout` |
| Protected readonly fields | `PascalCase` | `BaseUrl` |
| Parameters | `camelCase` | `userId` |
| Test methods (`*Tests.cs`, `*TestsBase.cs`) | `PascalCase_With_Underscore` | `Read_WhenNoData_Empty` |

- MUST mark fields `readonly` when never reassigned outside the constructor (`IDE0044`).
- MUST use the same parameter/argument name for the same semantic value across an entire call chain.

## var usage

- MUST use `var` when the type is immediately apparent from the right-hand side (`csharp_style_var_when_type_is_apparent = true:error`).
- MUST NOT use `var` for built-in types (`csharp_style_var_for_built_in_types = false:error`).
- MUST NOT use `var` in other cases. `.editorconfig` only marks this a `suggestion`, so the build will not catch a violation; this policy is stricter and still applies.

## Collection emptiness

- MUST use `.Any()` to check emptiness of a computed/lazy `IEnumerable<T>`, not `.Count()`/materialization.

## Method form

- MUST use block bodies.
- MUST make private helper methods instance methods by default.
- MUST NOT use expression-bodied methods (`=>`), including single-line cases. `.editorconfig` allows single-line expression bodies (`when_on_single_line`) and will not flag them; this policy is stricter and still applies.
- MUST remove unused private/internal members and parameters unless needed for compatibility.
- Include all partial declarations when modifying a split type.

## Formatting

Enforced as build errors by `.editorconfig` (`IDE0055` plus the listed StyleCop diagnostics) where an `.editorconfig`/StyleCop is present.

- MUST use 4-space indentation.
- MUST keep the line endings and encoding (BOM or not) of neighboring files; check `.gitattributes`/`.editorconfig` when unsure.
- MUST always use braces, including single-line `if`/`else`/`for`/`while` bodies.
- MUST use Allman style (opening brace on its own line).
- MUST keep one blank line between adjacent elements (classes, methods, properties) (`SA1516`).
- MUST place attributes on their own line (`SA1134`).
- MUST keep spaces around operators (`a + b`) (`SA1003`).
- MUST NOT leave trailing whitespace (`SA1028`).
- MUST NOT add a blank line before closing braces (`SA1508`).
- MUST NOT add multiple consecutive blank lines (`SA1507`).

## CancellationToken

- MUST propagate `CancellationToken` through async call chains.
- MUST add `CancellationToken cancellationToken` to every async method.
- MUST pass `cancellationToken` to awaited calls that accept one.

## Error handling

- MUST handle exceptions at system boundaries (HTTP handlers, background workers, top-level entry points).
- MUST log or rethrow caught exceptions.
- MUST NOT swallow exceptions silently.
- MUST NOT add `try/catch` for scenarios that cannot happen.
- SHOULD catch specific exception types instead of `Exception`, unless immediately rethrowing.

## Documentation in code

- MUST NOT add XML doc comments unless explicitly requested.
- MUST NOT add inline comments that restate what code already says.
- MUST NOT add short comments for non-obvious rationale.

## Build and verify

- MUST build the smallest set of projects owning changed files and affected friend assemblies; find test projects by project references and coverage, not folder proximity.
- MUST prefer a filtered `dotnet test` when it covers the affected projects and required build variants, else `dotnet build` on the affected `.csproj` files.
- MUST run `dotnet format --verify-no-changes --include <changed files>` for formatting and style.

## Final checklist

Before finalizing changes:

1. MUST confirm touched files follow local style patterns.
2. MUST confirm async call chains propagate `CancellationToken`.
3. MUST confirm test changes follow public-API testing and strict mocking rules (`dotnet-tests.md`).
4. MUST confirm no duplicate fake/test-data helpers were introduced when extension was possible.
5. MUST confirm naming and formatting rules were applied.
