# Configuration values

- Read per-deployment or per-run values (intervals, limits, timeouts, retries, thresholds, overrides) through the project's injected configuration abstraction with a safe, tested production default. Do not use compile-time literals; exclude domain invariants, fixed protocol constants and test-only values.
- MUST NOT read configuration files directly or add a custom reader or provider interface over a single value.
- MUST fall back to the default when a configured interval or limit is not positive.
- MUST pass the typed domain default, not a string. Parse a string by hand only when an invalid value needs a non-throwing outcome (fail-closed authorization).
- Use the project's key naming, else `SCREAMING_SNAKE_CASE` with a unit suffix. Keep a key inline when read once in a class, declare a constant for repeated reads in that class, and use the owning module's shared key class across classes.
- For an optional result limit, use `min(requested, ceiling)` when supplied and `ceiling` otherwise; reject non-positive supplied limits at the API boundary.
- Run in-process integration tests with in-memory overrides, not settings files.
