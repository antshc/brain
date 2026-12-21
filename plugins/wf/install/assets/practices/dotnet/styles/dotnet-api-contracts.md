# .NET API and serialization contracts

## Serialization

- MUST add new fields on `[JsonConstructor]` types as trailing constructor parameters with safe defaults (for example `= null`) and matching init/get-only properties.
- MUST preserve backward deserialization for legacy serialized blobs that do not contain new fields.
- Preserve shipped constructor signatures as overloads; explicitly select the deserialization constructor.

## REST API query parameters

- MUST validate optional numeric/paging query parameters (`top`, `limit`) at the controller boundary and return `400 Bad Request` for out-of-range values (for example `<= 0`), rather than silently ignoring them and returning `200` with a default/full result.
- MUST cap any user-supplied result-count parameter with a configuration-tweak ceiling (see the repo's operational-parameters Concept under `docs/concepts/`); the request value may only narrow the ceiling, never exceed it.

## Response model collections

- MUST default collection-typed response-model properties to an empty collection, never `null`.
