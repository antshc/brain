# UI prototype

Compare structurally different UI variants on one route, using existing app components and styling.

## Host

Prefer an existing page or plausible host section. Retain data fetching, parameters and auth; switch only rendering. Use a throwaway route named `prototype` only when no host fits. Mutations use stubs.

## Variants

Default 3, cap 5. State question, host and variant count in switcher file. *Use `subagents` skill: select `reasoner` profile.* Spawn one `brainy` agent per variant in parallel; separate output files and structural directions (layout, hierarchy, primary affordance). Pass purpose, route, data, existing components/style and export name. No nested agents or Prototype invocation; parallel unavailable → run sequentially and report.

Redo near-identical variants. Share primitives, not the layout under comparison.

## Switcher

- `?variant=` URL parameter, default first option; preserve existing route behavior.
- Shared floating bottom-center bar: previous/current label/next; wrap around, update URL through router; keyboard arrows except in editable fields.
- Visually distinct; hide in production builds.

Run existing dev command, open each variant URL, capture screenshot and present links/keys with recommendation. Browser unavailable → URLs and unchecked visuals. Record actual choice or hybrid; winner may enter real code only on separate request, without switcher or rejected variants.

**Done when:** options are distinguishable, switchable and reviewable or exact visual blocker reported.
