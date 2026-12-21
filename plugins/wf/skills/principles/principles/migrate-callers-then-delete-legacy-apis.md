# Migrate Callers Then Delete Legacy APIs

Migrate coordinated consumers and remove obsolete entry points. Preserve compatibility adapters when independently upgraded consumers require compatibility.

When intentionally changing a contract, update its behavior tests. Delete tests that only protect pre-refactor implementation details.
