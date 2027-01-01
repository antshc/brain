# Reuse Before Reinventing

Before writing new code, discover existing implementations. Prefer, in order:

1. Existing project utilities, helpers and extensions.
2. Standard library and framework APIs.
3. Already referenced packages (e.g. NuGet).
4. Established external packages when justified.
5. Custom implementation when existing solutions do not fit.

Verify semantic compatibility. Avoid duplicating functionality, introducing unnecessary dependencies or forcing inappropriate reuse.

Reuse behavior too: handle a concern the way existing code does, including edge cases it leaves alone, unless a requirement demands more.

Preserve canonical ownership and dependency direction when consolidating implementations.
