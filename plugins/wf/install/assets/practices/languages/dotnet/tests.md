# .NET test rules

## Unit tests

- MUST use strict mocks for substituted behavioral interfaces.
- MUST give the SUT `NullLogger<T>.Instance` (or a test-output logger when test output needs the logs); MUST NOT mock or capture loggers, or assert log messages.
- MUST assert each checked value in its own statement, directly on the result (`actualReceipt.OrderId.Should().Be("order-1")`); MUST NOT copy it into a local first, or pack values into an array, tuple, anonymous object or chained collection assertion.
- MUST NOT call `.Should()` after `?.`: a null value skips the assertion.
- MUST create the SUT in the test constructor via `new`.
- MUST use `It.IsAny` only for a value the test cannot construct or reach.
- MUST verify only calls that are the outcome (commands), each with its own `Verify`; a strict mock does not fail on a missing call. MUST NOT verify reads: the asserted result proves them, and `VerifyAll()` checks every setup, reads included.
- MUST NOT add `Verify` for what a strict mock already fails on: an unexpected call or a wrong argument. Exception: a SUT that catches exceptions swallows strict-mock failures; there, `VerifyAll()` the expected calls and assert the observable outcome, `Times.Never` included.
- A strict mock does not fail on repeated expected calls. Use explicit `Verify` counts for contractual multiplicity and `Times.Never()` when a strict mock alone cannot prove absence.
- MUST use plain English test names `MethodOrBehavior_Condition_ExpectedResult` (for example `Read_WhenNoData_ReturnsEmpty`).
- MUST use `[Fact]` for standalone tests and `[Theory]`/`[InlineData]` for parameterized tests.
- MUST NOT use switch expressions inside `Mock.Setup()` when `.ReturnsAsync()` is required; use switch statements or per-branch setup calls.
- MUST configure mocks through `Setup*Mock` helper methods (`SetupExistingOrderMock`) reusable across tests. Pass the values to stub (inputs, result, `Task`) as arguments, so one helper serves success and failure cases. MUST NOT add boolean parameters or conditions to them.
- SHOULD take `params` when the number of stubbed items or sequential results varies between tests (`SetupClockMock(params DateTime[] times)`), so one helper serves one or many.
- MUST cover real config-file reload in exactly one test per mechanism; keep its directory, because the watcher outlives the test and fails on a missing file.

## Test idioms

- For async exceptions: `Func<Task> act = ...; await act.Should().ThrowAsync<EntityNotFoundException>();`.
- MUST take time from a strict mock of the clock abstraction returning a fixed `static readonly` UTC `DateTime`.
- SHOULD name the class `<Sut>Tests` or `<Sut>IntegrationTests`, the SUT field `m_sut` and mock fields `m_<name>Mock`.
- SHOULD base mapping tests on the project's mapping test base.

## Integration and framework tests

- MUST tag a test needing containers, cloud services or a deployed environment with the project's integration category trait; the unit gate filters by trait, not by file or project name.

## Fakes and test-data reuse

- MUST delegate new overloads to existing constructors/methods.
- MUST NOT reorder existing constructor or method parameters when adding overloads.
- SHOULD extend existing fake/test-data helpers by adding overloads or optional/nullable parameters.
