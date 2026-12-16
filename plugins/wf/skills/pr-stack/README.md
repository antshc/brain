# PR stack skill

Splits one PR into safely mergeable stacked draft PRs linked with `gh stack`; the source PR becomes the terminal aggregate node and is never merged.

## Flow

```text
Flow: PR Stack

1. Read PR → diff, commits, task refs, spec, toggle mechanism
2. Analyze → modules, dependencies, contracts, user-visible behavior
3. Plan layers → safe-to-merge-alone units, producer before consumer
   → incomplete behavior exposed: add toggle (default off)
   → no toggle mechanism: merge layers
4. Toggle wiring needed → commit on PR head, push fast-forward
5. For each layer bottom first:
   → build branch from previous layer (whole files, split hunks)
   → verify build, tests, toggle off → unsafe: back to 3
   → push
6. Verify top tree = PR head tree
7. Open draft merge-layer PRs → retarget aggregate onto the top layer → append aggregate to `gh stack`
8. Mark PR as terminal aggregate → report merge layers, toggles
9. End
```
