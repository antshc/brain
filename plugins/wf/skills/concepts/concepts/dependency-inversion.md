# Dependency Inversion

Define contracts around consumer needs rather than implementation capabilities. High-level policy depends on abstractions; infrastructure implements those contracts. Assemble concrete dependencies at the composition boundary.

Ports express required capabilities; adapters connect them to concrete systems. Dependency injection supplies implementations without coupling consumers to their construction. Introduce abstractions at meaningful boundaries, not mechanically for every component.
