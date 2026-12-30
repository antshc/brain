# .NET code conventions

- MUST keep the touched project's dependency direction.
- `.editorconfig` is build-enforced. Rules here that are stricter still apply.
- Required contract compatibility overrides naming and signature rules.
- MUST dispose resources the code owns, not injected ones.
- MUST prefer deep modules; no speculative features.

## Language level

- MUST stay within the language version and target framework the repository pins (`Directory.Build.props`, project files).
- MUST follow the project's namespace style and `using` placement.
- MUST NOT add `?` to reference types unless the file or project enables nullable.
- MUST NOT introduce language features the codebase does not already use (for example primary constructors, `required` members, collection expressions, global usings).
- SHOULD write `new Foo()`, not target-typed `new()`.
- SHOULD compare with `== null` / `!= null`, unless the file uses `is null`.

## Naming

| Scope | Style | Example |
|-------|-------|---------|
| Private field | `m_camelCase` | `m_orderRepository` |
| Private static field | `s_camelCase` | `s_priceCache` |
| Private or protected constant | `c_camelCase` | `c_maxCartItems` |
| Protected readonly field | `PascalCase` | `CheckoutUrl` |
| Parameter | `camelCase` | `customerId` |
| Test method | `Method_Condition_Result` | `GetOrder_WhenMissing_ReturnsNull` |

- MUST name a service after its full type without `I`, its mock with a `Mock` suffix: `m_orderRepository`, `m_orderRepositoryMock`, never `m_repository`. Exceptions: `m_logger`, `m_sut`.
- MUST keep one name for one value across a call chain.
- MUST name lambda parameters with 1–3 letters of what they hold (`o => o.Total`), never `x`.

## Code

- MUST mark never-reassigned fields `readonly`.
- MUST use `var` only when the right side shows the type, never for built-in types.
- MUST use block bodies, never `=>` methods.
- MUST keep private helpers as instance methods.
- MUST check lazy sequences for emptiness with `.Any()`.
- MUST check every declaration of a `partial` type you change.

## Formatting

- MUST use 4 spaces, Allman braces (even for one line), one blank line between members, attributes on their own line, spaces around operators.
- MUST give new files the line endings and BOM of neighbouring files (check `.gitattributes`/`.editorconfig`), as real bytes, not literal `\r\n`.
- MUST NOT leave trailing whitespace, double blank lines or a blank line before `}`.
- MUST NOT add or remove a BOM on an existing file.

## Line wrapping

The build does not check wrapping.

- MUST keep new lines within 120 characters.
- MUST wrap a long list after `(`: one item per line, indented 4 spaces, none on the opening line, `)` after the last.
- MUST wrap a long chain before each `.`, a long expression before the operator.
- MUST wrap an initializer in Allman braces, one member per line.
- SHOULD keep a statement on one line when it fits.
- MAY move a nested call to the next line to make it fit.

## Async

- MUST take `CancellationToken cancellationToken` in an async method when a caller can supply one, place it last and pass it on; do not change callers only to add it.
- MUST await each task after `Task.WhenAll` to read its result.
- MUST NOT use `.Result`, `.Wait()` or `async void` (event handlers excepted, with a full `try/catch`).
- MUST NOT add `ConfigureAwait`.
- SHOULD NOT give a new token parameter `= default`.

## Error handling

- MUST handle exceptions at boundaries: HTTP handlers, background workers, entry points.
- MUST rethrow with `throw;`.
- SHOULD exclude cancellation from a broad catch: `catch (Exception e) when (e is not OperationCanceledException)`.
- MUST log or rethrow caught exceptions.
- MUST NOT add `try/catch` for impossible cases.
- MUST keep in a `try` only the calls its `catch` describes.
- SHOULD catch specific types, not `Exception`, unless rethrowing.

## Comments

- MUST NOT add XML docs (unless asked), comments restating code, or short rationale comments.
- MUST comment only non-obvious behavior or side effects elsewhere in the system.
- MUST keep decisions and tradeoffs in the issue tracker or design docs, not comments.
- MUST update or remove comments the change makes inaccurate.

## Production code only

Applies to added production code, not tests. Neighbouring code that breaks a MUST or MUST NOT here is legacy, not a local convention: do not copy it.

### Types

- MUST put each top-level type in its own file.
- MUST reuse the role suffix of neighbouring types (for example `Manager`, `Repository`, `Facade`, `Model` for API models).
- MUST NOT add an `Async` suffix, unless the implemented or neighbouring interface already uses it.
- SHOULD order members: constants, fields, constructors, public, private.
- SHOULD use a positional `record` for a new immutable value or result, a `class` for behavior.
- SHOULD make new implementations `internal`, and `sealed` when not designed for inheritance.

### DI and mapping

- MUST register services where and how the project already does (composition root or modules).
- MUST register one shared instance when several interfaces share it.
- MUST map across layers with the project's existing mapping mechanism; no new mapping library.

### Logging

- MUST inject `ILogger<T>` as `m_logger`.
- MUST use a constant message template with PascalCase placeholders, arguments in placeholder order: `LogWarning("Customer not found for order {OrderId}.", orderId)`.
- MUST pass a caught exception as the first argument: `LogError(e, "Payment failed for order {OrderId}.", orderId)`.
- MUST NOT interpolate or concatenate log messages, use positional `{0}`, or log `e.Message` in place of `e`.

### Exception types

- MUST throw a specific BCL or domain exception.
- MUST convert third-party SDK errors into domain exceptions inside their adapter.
- MUST take user-facing messages from resource files when the project has them.
- MUST NOT throw `Exception` or `ApplicationException`.

### Collections and expressions

- MUST return an empty collection, not `null`.
- MUST materialize a lazy sequence once before enumerating it twice.
- MUST pass `StringComparison.Ordinal` or `OrdinalIgnoreCase` when comparing identifiers or keys.
- MUST use `CultureInfo.InvariantCulture` to format or parse persisted and wire values.
- SHOULD return `IReadOnlyCollection<T>`, `IReadOnlyList<T>` or `IReadOnlyDictionary<TKey, TValue>`, not `List<T>` or `Dictionary<TKey, TValue>`; keep `IEnumerable<T>` for lazy sequences.
- SHOULD map values with a switch expression ending in `_ => throw new ArgumentOutOfRangeException(nameof(value), value, "...")`.
- SHOULD use LINQ method syntax and string interpolation (outside log calls and resource formats).

## Verify

- MUST run a filtered `dotnet test` covering changed projects, friend assemblies and build variants, else `dotnet build` on them. Find test projects by project references.
- MUST run `dotnet format --verify-no-changes --include <changed files>` once, after the last edit.
- MUST NOT run `dotnet format` in write mode on files the change did not touch.
- MUST reread added comments and line wrapping before finishing.
