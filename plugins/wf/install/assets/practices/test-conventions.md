# Test conventions

- Use a standalone test for a single case; parameterize two or more distinct cases of the same behavior.
- Express scenarios and test helpers with domain values, enums, collections or separately named helpers. Use boolean parameters when the boolean is an input of the contract under test.
- Name tests by behavior, condition and expected outcome.
- Organize tests into Arrange, Act and Assert; follow existing suite layout.
- Keep one logical outcome per test; assert each relevant value individually. Extend existing tests with related field assertions rather than duplicating scenarios.
- Write asserted values explicitly; reserve generated data for incidental values.
- Prefer explicit or parameterized scenarios over conditional logic; use branches to reduce excessive duplication.
- Construct the real SUT and use real data types and existing fakes; select collaborators according to Behavioral verification.
- Inject external dependencies and stub relevant contract responses explicitly. Use exact argument values when available.
- Use a controlled clock with fixed values. Await completion signals or poll conditions with a timeout for background work.
- Diagnose and fix flaky tests rather than disabling them to silence failures.
- Use injected configuration or in-memory overrides; exercise actual config files when testing file behavior.
- Reuse existing fixture setup where sufficient. Search for existing fakes and test-data helpers; extend those with compatible contracts and create new ones for genuinely different purposes.
- Use the project's test, mocking and assertion libraries within their pinned versions.
