# .NET index

Load the matching style rows and the `Always-load practices` table for every C# task. Read a conditional practice only when its `Load when` condition matches the task. Read every loaded file through EOF. Never mix with the Python index.

Styles:

| Style | Load when | File |
|---|---|---|
| .NET | writing, reviewing or simplifying `.cs` files | [styles/dotnet.md](styles/dotnet.md), `.editorconfig` |
| .NET tests | adding, changing or reviewing C# tests, fakes or test data | [styles/dotnet-tests.md](styles/dotnet-tests.md) |
| .NET API contracts | C# changing serialized types, REST controllers or response models | [styles/dotnet-api-contracts.md](styles/dotnet-api-contracts.md) |

Always-load practices:

| Practice | File |
|---|---|
| Contract-first design | [../contract-first-design.md](../contract-first-design.md) |
| Composition over inheritance | [../composition-over-inheritance.md](../composition-over-inheritance.md) |
| Application orchestration | [../application-orchestration.md](../application-orchestration.md) |
| Anti-corruption layer | [../anti-corruption-layer.md](../anti-corruption-layer.md) |
| Resource access encapsulation | [../resource-access-encapsulation.md](../resource-access-encapsulation.md) |

Conditional .NET practices:

| Practice | Load when | File |
|---|---|---|
| Binary compatibility | changing shipped or externally consumed symbols, public API baselines or friend assembly contracts | [binary-compatibility.md](binary-compatibility.md) |

Architectural practices (anemic, data-behavior separation): favor them when multiple valid designs exist; load every row; `Load when` names where each applies. Explicit project constraints win.

| Practice | Load when | File |
|---|---|---|
| Design sketch | the task includes or references a design sketch or module map | [../design-sketch.md](../design-sketch.md) |
| Data-behavior separation | assigning domain data and behavior | [data-behavior-separation.md](data-behavior-separation.md) |
| IDesign method | decomposing responsibilities around volatility | [idesign.md](idesign.md) |
| Modular architecture | defining module boundaries | [modular-architecture.md](modular-architecture.md) |
| Policy-mechanism separation | separating decisions from execution | [policy-mechanism-separation.md](policy-mechanism-separation.md) |
