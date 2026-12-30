# Python index

Load the matching style rows for every Python task. Read a conditional practice only when its `Load when` condition matches the task. Read every loaded file through EOF. Never mix with the .NET index.

Styles:

| Style | Load when | File |
|---|---|---|
| Python | writing, reviewing or simplifying `.py` files | [styles/python.md](styles/python.md) |

Architectural practices (DDD, rich domain models): favor them when multiple valid designs exist; load the rows whose `Load when` matches. Explicit project constraints win.

| Practice | Load when | File |
|---|---|---|
| Application orchestration | adding or changing a use-case workflow | [application-orchestration.md](application-orchestration.md) |
| External boundaries | adding or changing an external integration, representation or resource access | [../external-boundaries.md](../external-boundaries.md) |
| Design sketch | the task includes or references a design sketch or module map | [../design-sketch.md](../design-sketch.md) |
| Domain-centric architecture | organizing components | [domain-centric-architecture.md](domain-centric-architecture.md) |
| Rich domain models | assigning state and behavior | [rich-domain-models.md](rich-domain-models.md) |
| Aggregate boundaries | defining consistency boundaries | [aggregate-boundaries.md](aggregate-boundaries.md) |
| Value objects | modeling domain values | [value-objects.md](value-objects.md) |
| Semantic typing | defining domain types | [semantic-typing.md](semantic-typing.md) |
| Explicit state modeling | modeling lifecycles | [explicit-state-modeling.md](explicit-state-modeling.md) |
| Bounded contexts | defining domain boundaries | [bounded-contexts.md](bounded-contexts.md) |
| Domain services | assigning cross-object behavior | [domain-services.md](domain-services.md) |
| Domain events | communicating domain changes | [domain-events.md](domain-events.md) |
| Infrastructure independence | designing infrastructure boundaries | [infrastructure-independence.md](infrastructure-independence.md) |
