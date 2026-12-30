# .NET API and serialization contracts

## Controllers

- MUST follow the layer rules of the project's architecture.
- MUST keep controllers thin: binding, validation, authorization, claims and status codes, with no business logic. A controller may call a use-case service directly, including simple request/response mapping; orchestration belongs in that service.
- Add a facade to compose a view from several modules' services or to keep response mapping and audit logging out of the controller. A facade holds no business logic.

## Enums

- MUST expose an API-model enum (`<Name>Model`), not the domain enum.
- MUST map matching domain and model enums by name, `Enum.Parse<T>(value.ToString())`, inline or in the existing mapping module; no `switch` translators or unchecked `TryParse`.
- MUST rely on the globally registered string enum converter; no per-enum or per-property converters.

## Serialization

- MUST reuse the serialization practice the project already applies to comparable types (construction, migration, legacy shapes); search for it before adding a new one.
- MUST prefer one public constructor whose parameters match the serialized properties.
- Add new serialized fields as trailing constructor parameters with safe defaults (for example `= null`) and matching init/get-only properties.
- MUST preserve backward deserialization for legacy serialized blobs that do not contain new fields.
- Preserve shipped constructor signatures as overloads.

## REST API query parameters

- MUST validate optional numeric/paging query parameters (`top`, `limit`) at the controller boundary and return `400 Bad Request` for out-of-range values (for example `<= 0`), rather than silently ignoring them and returning `200` with a default/full result.
- MUST cap any user-supplied result-count parameter with a configured ceiling; the request value may only narrow the ceiling, never exceed it.

## Response model collections

- MUST default collection-typed response-model properties to an empty collection, never `null`.
