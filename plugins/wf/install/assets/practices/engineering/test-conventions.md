# Test conventions

- Parameterize two or more cases of the same behavior.
- Group repeated mock setups into a setup helper and reuse it across tests; shape its parameters for clean calls.
- No boolean parameters or conditions in setup helpers or tests; pass the value itself or add a named helper instead. An `if` is fine when it removes significant duplication, mostly in integration, component and e2e tests: for example, when one test wraps another's flow, or to avoid repeating a complex infrastructure setup.
- Mark test sections with `Arrange`, `Act`, `Assert` comments (`Act & Assert` when one statement does both); in an existing suite, follow its layout.
- Assert each relevant value individually.
- Extract asserts shared by multiple tests into reusable assert helpers.
- Several expected values → pass one expected object, built by a named factory taking only scenario-relevant values (`RejectedReceipt("pear")`); the assert helper still asserts each field individually.
- Minimize the engineer's reader load: scenario, action and outcome obvious at a glance; show values that matter, hide incidental detail.
- Add related field assertions to the existing test; never duplicate its scenario.
- Stub calls with exact argument values, not wildcards, when known.
- Search for fixtures, fakes and test-data helpers first; extend compatible ones, create new ones only for a different purpose.
