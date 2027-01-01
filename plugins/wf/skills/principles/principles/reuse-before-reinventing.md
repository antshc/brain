# Reuse Before Reinventing

Before writing new code, discover existing implementations. Prefer, in order:

1. Existing project utilities, helpers and extensions.
2. Standard library and framework APIs.
3. Already referenced packages (e.g. NuGet).
4. Established external packages when justified.
5. Custom implementation when existing solutions do not fit.

Verify semantic compatibility. Avoid duplicating functionality, introducing unnecessary dependencies or forcing inappropriate reuse.

Reuse behavior too: handle a concern the way existing code does, including edge cases it leaves alone, unless a requirement demands more.

Business rules and case logic (conditions, mappings, fallbacks) have one owner, even where existing code copies them. Change would copy them → extract the smallest shared member, move every copy to it and keep each caller's behavior. Move touches security or a public contract → offer it to the human. **MUST NOT** accept a copy silently.

Preserve canonical ownership and dependency direction when consolidating implementations.
