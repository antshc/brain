# Change safety

Apply the sections that match the change.

## Semantic refactoring

Renaming, moving, extracting or consolidating symbols: prefer symbol-aware transformations. Inspect references resolved through reflection, serialization, configuration, dependency injection and native interop. Preserve observed runtime identities with aliases or metadata when renaming symbols.

## Generated code

Modify generation inputs and regenerate checked-in outputs from their authoritative source. Do not commit regenerated output when neither its inputs nor its generator changed.

## Build variants

Several supported runtimes, platforms or conditional configurations: inspect inactive conditional branches, preserve intentional differences and verify the affected configurations.
