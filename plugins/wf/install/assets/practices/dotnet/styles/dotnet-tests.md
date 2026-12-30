# .NET test rules

- MUST NOT add boolean parameters to test methods, theory data or test helpers when an enum, a domain value, a collection or a separately named helper can express the case. Allowed: the boolean is the input of the contract under test.

## Unit tests

- MUST test through public API (verify what, not how).
- MUST isolate the SUT in a new test class: give every injected behaviour interface a strict mock, internal ones too; never build the SUT with a real collaborator. An existing class keeps its setup, but a dependency you add to it is a strict mock too. Data types and existing fakes stay real.
- MUST give the SUT `NullLogger<T>.Instance` (or a test-output logger when test output needs the logs); MUST NOT mock or capture loggers, or assert log messages.
- MUST test a collaborator's rules in its own tests; the consumer's tests stub each answer the SUT branches on, without re-implementing the rule in `Setup`.
- MUST use dependency injection for external dependencies.
- MUST use `// Arrange`, `// Act`, `// Assert` sections; in an existing class, follow its layout.
- MUST keep one logical assertion per test. Read each checked value into a named `actual...` local and assert it in its own statement; never pack values into an array, tuple, anonymous object or chained collection assertion.
- MUST NOT call `.Should()` after `?.`: a null value skips the assertion.
- MUST create the SUT in the test constructor via `new`.
- MUST pass exact argument values to `Setup` and `Verify`. Use `It.IsAny` only for a value the test cannot construct or reach.
- MUST verify only calls that are the outcome (commands), each with its own `Verify`; a strict mock does not fail on a missing call. MUST NOT verify reads: the asserted result proves them, and `VerifyAll()` checks every setup, reads included.
- MUST NOT add `Verify` for what a strict mock already fails on: an unexpected call, a wrong argument, or `Times.Never()`. Exception: a SUT that catches exceptions swallows strict-mock failures; there, `VerifyAll()` the expected calls and assert the observable outcome, `Times.Never` included.
- MUST NOT use `Times.Exactly(N)` call-count assertions.
- MUST NOT test private methods directly.
- MUST use behavior-oriented test names `MethodOrBehavior_Condition_ExpectedResult` (for example `Read_WhenNoData_ReturnsEmpty`), plain English, expected result last.
- MUST write a single-case test as a `[Fact]`; use `[Theory]`/`[InlineData]` only for two or more distinct cases.
- MUST NOT mock the SUT or data types.
- MUST NOT use switch expressions inside `Mock.Setup()` when `.ReturnsAsync()` is required; use switch statements or per-branch setup calls.
- MUST NOT use `if` in tests, except to reduce excessive duplication.
- MUST name helpers that arrange state with a `Setup` prefix (`SetupExistingOrder`), and reusable mock setup helpers also with a `Mock` suffix (`SetupConfigurationMock`).
- MUST arrange configuration values with a mock or existing stub of the configuration abstraction, or in-memory overrides (in-process hosts); no config files or config-writer helpers.
- MUST cover real config-file reload in exactly one test per mechanism; keep its directory, because the watcher outlives the test and fails on a missing file.

## Test idioms

- MUST use the project's test, mocking and assertion libraries, within their pinned versions.
- MUST assert exceptions by specific type: `Func<Task> act = ...; await act.Should().ThrowAsync<EntityNotFoundException>();`.
- MUST take time from a strict mock of the clock abstraction returning a fixed `static readonly` UTC `DateTime`.
- MUST await a completion signal or a condition-polling helper with a timeout for background work; no fixed sleeps.
- MUST NOT reach private fields through reflection.
- MUST NOT add `Skip` to silence a flaky test.
- SHOULD name the class `<Sut>Tests` or `<Sut>IntegrationTests`, the SUT field `m_sut` and mock fields `m_<name>Mock`.
- SHOULD write asserted values explicitly; keep random data generators for irrelevant data.
- SHOULD base mapping tests on the project's mapping test base.

## Integration and framework tests

- MUST tag a test needing containers, cloud services or a deployed environment with the project's integration category trait; the unit gate filters by trait, not by file or project name.
- SHOULD extend an existing test when adding a new field assertion, instead of creating a new test.

## Fakes and test-data reuse

- MUST search for an existing fake/helper for the same domain type or purpose before adding a new one.
- MUST delegate new overloads to existing constructors/methods.
- MUST create a new fake/helper only when the domain contract or purpose is genuinely different.
- MUST NOT reorder existing constructor or method parameters when adding overloads.
- SHOULD extend existing fake/test-data helpers by adding overloads or optional/nullable parameters.
