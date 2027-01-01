# Design it twice

Your first design is rarely the best (Ousterhout). Before committing to an interface, state model or UI shape, build several **radically different** options and compare them. Adapted from mattpocock/skills `codebase-design` (MIT).

- Make options differ in structure, not detail: different entry points, information hierarchy, state owner or seam placement. Two options that differ only in names or colours count as one.
- Force divergence with one distinct constraint per option, e.g. minimal interface (1–3 entry points), maximal flexibility, trivial common case, ports & adapters around cross-seam dependencies.
- Generate options in isolation so one does not anchor the others.
- Ground every option in real caller usage, written before the shape.
- Compare by **depth** (leverage at the interface), **locality** (where change concentrates) and **seam placement**. End with an opinionated recommendation; propose a hybrid when parts combine well. Never hand back a neutral menu.
- Follow the caller's authority and requested workflow for the final choice. Reversible choices can proceed; decisions requiring approval remain with the human.

Apply Boundary discipline's contract-first guidance. Compare alternatives when a material choice exists; do not force multiple complete sketches when the workflow requests one design. For novel product/UI choices, investigate interaction and experience as well as logic.
