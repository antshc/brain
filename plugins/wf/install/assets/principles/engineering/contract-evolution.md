# Contract evolution

Preserve existing inbound and outbound integration contracts unless the change explicitly requires evolution: payloads, persisted schemas, protocol semantics, identifiers, defaults and error behavior. Assess independently deployed consumers and source/binary compatibility, including parameter names, annotations and extension points.

Migrate coordinated callers to the canonical API, then remove obsolete entry points and tests that only protect old implementation details. Keep compatibility adapters when independently upgraded consumers require them. Test the new contract and backward compatibility where required. Apply matching language-specific compatibility instructions.
