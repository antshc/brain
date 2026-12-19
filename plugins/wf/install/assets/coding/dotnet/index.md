# .NET index

Load the matching style and practice rows for C# files and designs; read each file through EOF. Never mix with the Python index.

Styles:

| Style | Load when | File |
|---|---|---|
| .NET | writing, reviewing or simplifying `.cs` files | [styles/dotnet.md](styles/dotnet.md), `.editorconfig` |
| .NET tests | adding, changing or reviewing C# tests, fakes or test data | [styles/dotnet-tests.md](styles/dotnet-tests.md) |
| .NET API contracts | C# changing serialized types, REST controllers or response models | [styles/dotnet-api-contracts.md](styles/dotnet-api-contracts.md) |

Architectural practices (anemic, data-behavior separation): favor them when multiple valid designs exist; load matching rows when working on component responsibilities, module boundaries, domain models or contracts. Explicit project constraints win.

| Practice | Load when | File |
|---|---|---|
| Contract-first design | defining component interactions | [../practices/contract-first-design.md](../practices/contract-first-design.md) |
| Composition over inheritance | combining business operations or designing reusable components | [../practices/composition-over-inheritance.md](../practices/composition-over-inheritance.md) |
| Application orchestration | coordinating use cases or workflows | [../practices/application-orchestration.md](../practices/application-orchestration.md) |
| Anti-corruption layer | integrating external systems | [../practices/anti-corruption-layer.md](../practices/anti-corruption-layer.md) |
| Resource access encapsulation | designing resource access | [../practices/resource-access-encapsulation.md](../practices/resource-access-encapsulation.md) |
| Design sketch | the task includes or references a design sketch or module map | [../practices/design-sketch.md](../practices/design-sketch.md) |
| Data-behavior separation | assigning domain data and behavior | [practices/data-behavior-separation.md](practices/data-behavior-separation.md) |
| IDesign method | decomposing responsibilities around volatility | [practices/idesign.md](practices/idesign.md) |
| Modular architecture | defining module boundaries | [practices/modular-architecture.md](practices/modular-architecture.md) |
| Policy-mechanism separation | separating decisions from execution | [practices/policy-mechanism-separation.md](practices/policy-mechanism-separation.md) |
