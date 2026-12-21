# .NET binary compatibility

- When extending a shipped method, retain its signature and add an overload with required new parameters. Check existing overload resolution.
- Account for constants and optional defaults embedded in compiled callers. Include generic constraints, nullability and trimming/AOT annotations in API checks.
- Evolve shipped interfaces through new interfaces or default implementations supported by every target.
- Use `[TypeForwardedTo]` for cross-assembly public type moves without renaming. Use `[Obsolete]` forwarding members for renamed shipped members where compatibility requires them.
- Treat internals exposed through `InternalsVisibleTo` to independently released assemblies as shipped contracts; preserve their grants and strong-name keys.
- When PublicApiAnalyzers is configured, keep `PublicAPI.Shipped.txt` intact; record additions in `PublicAPI.Unshipped.txt`. Use existing `ApiCompat` gates and run `dotnet pack` when `EnablePackageValidation` is enabled. Never rewrite a baseline or suppress a diagnostic to hide an unintended break.
