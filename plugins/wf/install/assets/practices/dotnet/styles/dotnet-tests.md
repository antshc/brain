# .NET test rules

## Unit tests

- MUST test through public API (verify what, not how).
- MUST mock only system boundaries (external APIs, databases, time/randomness, file system).
- MUST use dependency injection for external dependencies.
- MUST use `// Arrange`, `// Act`, `// Assert` sections.
- MUST keep one logical assertion per test.
- MUST create the SUT in the test constructor via `new`.
- MUST use `MockBehavior.Strict` by default.
- MUST use behavior-oriented test names `MethodOrBehavior_Condition_ExpectedResult` (for example `Read_WhenNoData_ReturnsEmpty`), plain English, expected result last (`.editorconfig` `test_methods` naming rule for `*Tests.cs`/`*TestsBase.cs` enforces `PascalCase_With_Underscore` as a build error).
- MUST write a single-case test as a `[Fact]`; use `[Theory]`/`[InlineData]` only for two or more distinct cases.
- MUST NOT mock internal collaborators or classes you control.
- MUST NOT use switch expressions inside `Mock.Setup()` when `.ReturnsAsync()` is required; use switch statements or per-branch setup calls.
- MUST NOT use `if` in tests, except to reduce excessive duplication.
- MUST name reusable mock setup helpers with a `Setup` prefix and `Mock` suffix (`SetupConfigurationMock`).
- SHOULD use factory methods when setup varies.
- SHOULD wrap reusable mock setup in named helper methods.
- SHOULD use `Setup` + `ReturnsAsync` for happy paths.
- SHOULD use `SetupSequence` for varying call results.
- SHOULD use `ThrowsAsync` for failures.
- SHOULD use `Callback` for argument capture when needed.

## Integration and framework tests

- SHOULD extend an existing test when adding a new field assertion, instead of creating a new test.

## Fakes and test-data reuse

- MUST search for an existing fake/helper for the same domain type or purpose before adding a new one.
- MUST delegate new overloads to existing constructors/methods.
- MUST create a new fake/helper only when the domain contract or purpose is genuinely different.
- MUST NOT reorder existing constructor or method parameters when adding overloads.
- SHOULD extend existing fake/test-data helpers by adding overloads or optional/nullable parameters.

## Red flags (reject during review)

Each item is a review failure.

- MUST NOT mock internal collaborators.
- MUST NOT use `Times.Exactly(N)` call-count assertions.
- MUST NOT test private methods directly.
- MUST NOT verify behavior by internal DB/state inspection instead of public API.
- MUST NOT accept tests that break on refactor with no behavior change.
- MUST NOT accept a `[Theory]` with a single `[InlineData]` case.
- MUST NOT accept a leftover unused private/internal method.
