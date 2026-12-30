# .NET index

Load the matching style rows for every C# task. Read a conditional practice only when its `Load when` condition matches the task. Read every loaded file through EOF. Never mix with the Python index.

Styles:

| Style | Load when | File |
|---|---|---|
| .NET | writing, reviewing or simplifying `.cs` files | [styles/dotnet.md](styles/dotnet.md), `.editorconfig` |
| .NET tests | adding, changing or reviewing C# tests, fakes or test data | [styles/dotnet-tests.md](styles/dotnet-tests.md) |
| .NET API contracts | C# changing serialized types, API enums, REST controllers, facades or response models | [styles/dotnet-api-contracts.md](styles/dotnet-api-contracts.md) |
| Configuration values | reading, adding or changing configuration values, sources or settings files, or caller-limited result ceilings | [styles/configuration-tweaks.md](styles/configuration-tweaks.md) |

Conditional .NET practices:

| Practice | Load when | File |
|---|---|---|
| Binary compatibility | changing shipped or externally consumed symbols, public API baselines or friend assembly contracts | [binary-compatibility.md](binary-compatibility.md) |

Architectural practices (anemic, data-behavior separation): favor them when multiple valid designs exist; load the rows whose `Load when` matches. Explicit project constraints win.

| Practice | Load when | File |
|---|---|---|
| Architecture | adding any new type, or moving a responsibility between types | [architecture.md](architecture.md) |
| External boundaries | adding or changing an external integration, representation or resource access | [../external-boundaries.md](../external-boundaries.md) |
| Design sketch | the task includes or references a design sketch or module map | [../design-sketch.md](../design-sketch.md) |
