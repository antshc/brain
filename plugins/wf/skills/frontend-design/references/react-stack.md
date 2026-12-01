# React stack

For greenfield standalone apps, propose React 19, strict TypeScript, Vite, Tailwind CSS 4 and shadcn/ui. Use current compatible versions and commit the resolved lockfile. Preserve existing choices unless the user approves migration.

| Responsibility | Default or conditional choice |
|---|---|
| Build | [Vite](https://vite.dev/) |
| Components | [shadcn/ui](https://ui.shadcn.com/), Base UI for new presets; preserve Radix or another existing base |
| Icons | [Lucide](https://lucide.dev/) |
| Routing | [React Router](https://reactrouter.com/) for multiple navigable screens |
| Server state | [TanStack Query](https://tanstack.com/query/latest) for cacheable request/response data |
| Forms and schemas | [React Hook Form](https://react-hook-form.com/), [Zod](https://zod.dev/) when validation warrants them |
| Tables and charts | [TanStack Table](https://tanstack.com/table/latest), [Recharts](https://recharts.org/) when needed |
| API fixtures | Typed in-memory adapter; [MSW](https://mswjs.io/) when HTTP interception adds value |
| Unit and component checks | [Vitest](https://vitest.dev/), [Testing Library](https://testing-library.com/) |
| Browser checks | [Playwright](https://playwright.dev/) |
| Static analysis | ESLint and Prettier; preserve existing tooling |

Add dependencies only for required behavior. Do not install this table wholesale.

For agent applications, choose task-oriented layouts. Use official shadcn [AI Elements](https://ui.shadcn.com/docs/ai-elements) for messages, composer, sources, tool traces and confirmations. These compositions are not a transport protocol. Prefer current native patterns over the deprecated AI SDK Elements registry; preserve existing wrappers during incremental changes. Use assistant-ui only when chat runtime features justify it; select a runtime matching the backend and avoid duplicate thread state.
