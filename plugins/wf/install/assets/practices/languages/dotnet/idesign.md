# IDesign

Group code into layers by how likely it is to change, most volatile logic apart from stable resources. Each layer hides substantial behavior behind a small interface. Introduce a role only where a responsibility warrants it. Explicit project constraints win.

## Layers

| Role | Owns | May call |
|---|---|---|
| Client: controller, hosted service | entry point | Facade, Manager |
| Facade, optional | presentational joins of views from several modules | Manager |
| `*Manager`, most volatile | use-case orchestration | `*Engine`, `*Accessor` |
| `*Engine` | reusable, stateless business rules and algorithms | `*Engine`, `*Accessor` |
| `*Accessor` | access to external resources; wraps SDKs and clients behind project abstractions | `*Repository`, resource |
| `*Repository`, optional | data access over a database | resource |
| Resource, least volatile | database, files, cloud SDK, REST, queue | — |

## Rules

- MUST keep dependencies pointing downward, as listed in **May call**. Utility, framework and core libraries are callable from every layer.
- MUST give each class one layer and its role suffix; utilities are exempt. Classify by responsibility; existing suffixes may mislead.
- MUST put a new business rule in an `*Engine`.
- MUST keep a `*Manager` to orchestrating the use case.
- MUST reach a repository or other resource from a Manager through an `*Accessor`.
- MUST NOT call one Manager directly from another; use a published interface, such as a queued operation.
- MUST keep controllers and hosted services free of business logic. Exception to **May call**: a reporting or telemetry job that only reads state and runs no use case may read Accessors and Engines.
- MUST keep business logic out of a Facade.
- MUST consume a layer through its `.Abstractions` interfaces. Exception: module registration and composition roots reference implementations to bind them.
- Existing upward or implementation references are not precedent, even when they compile and pass tests.

## Data and behavior

Models hold state; services own behavior and state transitions. A model may expose methods over its own data (derived values, copies, simple marks). Prefer immutable models; allow setters on a record that a service fills across the steps of one operation.

## Choose the role

Settle before writing code, from task and code evidence, and record the answer with the work. Unsettled → ask or report; never guess.

| Question | Yes | No |
|---|---|---|
| Accesses an external resource? | `*Accessor`; database access through a `*Repository` beneath it, if the project uses them | next row |
| Reusable, stateless business rule or algorithm? | `*Engine` | `*Manager`, the default for use-case orchestration |
| View joins several modules' Managers? | Facade | Client calls the Manager |

## Place code

1. Pick the layer.
2. Reuse an existing project in that layer that has the needed dependencies and that every consumer can reference.
3. Only if none fits, add a project; state why in the PR and add it to every solution that builds its consumers.

- Check direction and target of each new `ProjectReference`; tracing types misses it.
- Mirror an existing use-case slice: find every reference to its Manager and sibling types, including registrations; fill each matching slot or state why not.

## Shared REST code

Applies to REST code shared by several deployable services. MUST use existing shared homes, not a new shared web project.

| Home | Owns | Never references |
|---|---|---|
| REST abstractions | contracts: error models, serialization contracts | ASP.NET Core, cloud SDKs |
| REST plumbing | ASP.NET Core exception and model converters, OpenAPI selectors | hosting-specific libraries, feature modules |
| Framework | ASP.NET Core authentication and authorization, including policy names | feature modules |

A service opts in explicitly to service-specific behavior held in a shared project.
