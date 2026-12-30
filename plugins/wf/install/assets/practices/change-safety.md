# Change safety

Apply the sections that match the change.

## Semantic refactoring

Renaming, moving, extracting or consolidating symbols: prefer symbol-aware transformations. Inspect references resolved through reflection, serialization, configuration, dependency injection and native interop. Preserve observed runtime identities with aliases or metadata when renaming symbols.

## Contract compatibility

Changing integration boundaries, serialized models or independently consumed APIs: preserve existing inbound and outbound contracts unless the change explicitly requires their evolution, including payload and storage schemas, protocol semantics, identifiers, defaults and error behavior. Assess compatibility across independently deployed components; for library consumers, consider source and binary compatibility, including parameter names, type annotations and extension points.

## Generated code

Modify generation inputs and regenerate checked-in outputs from their authoritative source. Do not commit regenerated output when neither its inputs nor its generator changed.

## Build variants

Several supported runtimes, platforms or conditional configurations: inspect inactive conditional branches, preserve intentional differences and verify the affected configurations.
