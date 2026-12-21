# Deep modules

Deep module route design vocabulary: maximize caller leverage and maintainer locality through small interfaces hiding substantial behavior. Adapted from mattpocock/skills `codebase-design` (MIT).

## Vocabulary

| Term | Meaning |
|---|---|
| Module | One interface plus implementation at any scale |
| Interface | Everything callers need: signatures, invariants, ordering, errors, configuration and performance |
| Implementation | Module body, independent of adapter role |
| Depth | Behavior available per unit of interface learned, not code-line ratio |
| Seam | Location of interface where behavior can vary without editing there |
| Adapter | Concrete implementation satisfying a seam |
| Port | Interface at cross-seam dependency |
| Leverage | Reuse of behavior across callers/tests |
| Locality | Concentration of changes, knowledge and verification |

Use these terms in comparisons; repo glossary names domain concepts.

## Design criteria

- Deletion test: deleting pass-through complexity makes it disappear; deleting useful modules moves complexity into callers.
- Reduce entry points and parameters; hide behavior and private seams behind interface.
- Callers/tests use the same interface. Prefer injected dependencies and returned results over hidden creation or mutation.
- Introduce ports only for justified variation (normally production + test adapters); single-adapter seams are hypothetical. Keep internally substituted dependencies behind the public interface.
- For later implementation, replace redundant old shallow-module tests with observable behavior tests at the deepened interface. Avoid internal-state assertions.

## Dependency categories

| Dependency | Design/test seam |
|---|---|
| In-process | Combine pure computation/state; no adapter |
| Local-substitutable | Use local stand-in; seam stays internal |
| Remote but owned | Port for cross-service boundary; in-memory test adapter; production transport adapter |
| True external | Inject port; mock adapter |

Compare options by depth, locality and seam placement. Reproduce relevant failed contracts through runnable callers before recommending replacement.
