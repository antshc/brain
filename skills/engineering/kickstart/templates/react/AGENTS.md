# Frontend instructions

## Architecture

- Organize business code under `src/features/<feature>`. Keep the feature's API operations, UI, hooks, models and validation together.
- Compose features in `src/app`. Keep route adapters thin and app initialization in providers.
- Keep `src/shared` domain-independent. Promote code to shared when multiple features need the same stable capability.
- Dependencies flow from app to features to shared. Do not import sibling features directly or import app from a feature or shared. Import a feature from app through its explicit public `index.ts` exports; use local imports inside a feature.
- Preserve route URLs and external API contracts. Keep generated route trees and API clients owned by their generators.

## TypeScript and React

- Use strict TypeScript and explicit domain types at boundaries. Narrow unknown values; avoid unsafe casts, non-null assertions and `any`.
- Use TanStack Query for remote state and typed route search parameters for URL state. Prefer component-local state for local behavior; introduce a client store only for shared client state.
- Encapsulate HTTP and persistence details behind typed operations. Keep query keys and invalidation with the owning feature. Validate untrusted data at integration boundaries.
- Follow project lint and formatter configurations, including React hooks and accessibility rules.

## Verification

- Follow the project's test layout; co-locate unit and component tests in standalone projects and use the repository's centralized test directories in monorepos. Use React Testing Library for observable UI behavior, MSW at HTTP seams, and Playwright for browser workflows.
- Run `pnpm check`, relevant `pnpm test` and `pnpm test:e2e` suites, and `pnpm build` for build-impacting changes. Report failed or unrun checks.
