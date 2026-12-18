# IDesign Method

Decompose systems around areas of volatility rather than functional requirements alone. Isolate reasons for change behind cohesive service contracts.

- Client: entry points and interaction.
- Manager: use-case orchestration; coordinates engines and accessors.
- Engine: business rules, calculations and algorithms.
- Accessor: encapsulates resource access.
- Utility: domain-independent cross-cutting capabilities.

Keep orchestration, business policy and resource mechanics separate. Select this decomposition when independent areas of volatility justify service boundaries; do not impose every role on simple systems.

Source: [Righting Software](https://idesign.net/Books/Righting-Software).
