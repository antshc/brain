# Cloud prototype

Exercise the real provider API on isolated test resources. Prefer extending an existing integration test; otherwise use a throwaway console app.

## Workflow

1. Ground in real call path, pinned SDK packages and official provider docs; cite semantics, limits and consistency behavior.
2. *Use `testing` skill: select existing integration test for this interface.* Reuse fixtures, credentials and cleanup; missing test → smallest console app/script in repo language. Mirror exact operations, parameters and ordering with `path:line` citations; import no application code.
3. Read target/account/region/subscription/resource names from environment. Tag created resources `prototype-<slug>` using repo tagging convention. Verify active identity (`aws sts get-caller-identity`, `az account show`); pass target on each command. Show proposed resources and get explicit user confirmation before first create.
4. Execute and capture deciding inputs, responses and state. Poll long-running operations; bounded retries for eventual consistency.
5. With confirmation, clean created resources in dependency order; query tags, recheck eventual tag indexes and report leftovers.

## Constraints

- Never invoke, deploy to or modify real application instances/resources. Use tagged test analogs.
- Missing access → blocked; no CLI install, login, credential creation or permission widening.
- Cheapest settings, matching production only where question depends on them.
- Redact secrets, keys and tenant identifiers.

**Done when:** deciding observations and commands are captured, or blocker reported; cleanup verified or leftovers identified.
