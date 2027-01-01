# Contract evolution

## Contract compatibility

Changing integration boundaries, serialized models or independently consumed APIs: preserve existing inbound and outbound contracts unless the change explicitly requires their evolution, including payload and storage schemas, protocol semantics, identifiers, defaults and error behavior. Assess compatibility across independently deployed components; for library consumers, consider source and binary compatibility, including parameter names, type annotations and extension points.

## Migrate callers then delete legacy APIs

- Migrate coordinated consumers and remove obsolete entry points. Preserve compatibility adapters when independently upgraded consumers require compatibility.
- Update tests to assert the new contract, and delete tests that only protect pre-refactor implementation details

**When removal applies:**

- No external users depend on backward compatibility
- The project can absorb coordinated breaking changes
- The new API is part of a simplification or refactor initiative
