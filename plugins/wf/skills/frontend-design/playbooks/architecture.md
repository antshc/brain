# Frontend architecture

1. Inspect actual backend contracts, authentication, deployment boundary and existing frontend conventions. Establish whether the app is greenfield or an extension. Do not infer a transport protocol from the backend framework name.
2. Apply the React stack and architecture rules. For greenfield, recommend a Vite React TypeScript SPA with Tailwind and shadcn. Compare another shape only when constraints warrant it (SSR, monorepo, existing framework). Resolve material tradeoffs through the interview.
3. Derive a feature/module map from approved user tasks and a minimal app shell. Map responsibilities, state ownership, import direction, routing and adapter contracts. Define mock versus live behavior and a realistic example consumer flow.
4. Select only justified dependencies. Identify the existing or proposed package manager, registry preset, base library, version constraints and source. Inspect current official installation docs and CLI help before proposing commands; no installation yet.
5. Define bootstrap scope: target directory, generated files, initial routes and selected UI components, mock scenarios, tests and deferred production features. State any missing backend contract as a blocker for live integration, not for an explicitly mock-only foundation.
6. Render the draft using the architecture template. Check it against the design draft and repository constraints; return unresolved choices to the interview.

## Completion criteria

Module and state ownership, transport/authentication boundary, dependency selection, target and bootstrap scope are explicit; no unresolved material architecture decision remains. The draft stays proposed until Approve.
