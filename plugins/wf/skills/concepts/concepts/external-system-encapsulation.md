# External System Encapsulation

Encapsulate external system access behind meaningful operations. Repositories hide queries and persistence mechanics; gateways hide transport, serialization and remote API details; messaging adapters hide delivery and wire formats. Consumers operate on typed models and data transfer objects, not infrastructure primitives.

Translate external representations and failures at the boundary. Keep resource-specific mechanics inside the adapter and business policy outside it. Prefer cohesive operations over generic wrappers that merely expose the underlying API.
