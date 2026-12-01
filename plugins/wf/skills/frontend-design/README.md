# Frontend design with Copilot

Use one skill to research references, agree on a design system and component library, optionally prototype, then bootstrap a working React frontend. It is not a hosted design generator.

## Install

Install or update the Brain workflow plugin using Copilot CLI:

```bash
copilot plugin marketplace add antshc/brain
copilot plugin uninstall wf@brain
copilot plugin install wf@brain
```

Skip uninstall when not installed. In VS Code, use the installed plugin if supported or copy this entire skill directory into the target repository's `.github/skills/frontend-design/`. Open the target repository, not Brain, for the design session.

Optional reference and browser tools: merge these servers into the target workspace's `.vscode/mcp.json`, or configure your Copilot CLI's MCP settings using its MCP management commands.

```json
{
  "servers": {
    "inspo": {
      "type": "http",
      "url": "https://inspomcp.dev/api/mcp"
    },
    "playwright": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    }
  }
}
```

Inspect source and permissions, pin reviewed versions for teams, and enable only tools you trust. Use an isolated browser profile and public-only design search terms. See the [tool catalog](references/tools.md) for optional design guidance, component sources and React skills. Follow upstream installation instructions when adding them; the workflow works without optional skills.

## Use

In Copilot Chat or CLI:

```text
/frontend-design

Target: workspace/service-desk/frontend

Design and bootstrap an IT service desk agent UI.
Users ask IT questions, inspect cited answers,
approve proposed issue creation and track results.
```

Answer one question at a time. Review reference screens, proposed tokens, component mapping and architecture. Accept or skip the suggested prototype. The agent must present the complete package and obtain explicit approval before it scaffolds the target app.

Example final authorization: "I approve these design and architecture drafts and the proposed bootstrap scope. Bootstrap the frontend at the stated target path."

For an existing app, point to its directory and specify which design changes are in scope. To stop after design, request design only. Resume an interrupted session with its saved design/decision context.

## Defaults

React, TypeScript, Vite, Tailwind and shadcn/ui. The [React stack](references/react-stack.md) lists conditional libraries; [architecture rules](references/architecture-rules.md) describe feature boundaries. The agent selects only necessary dependencies and preserves an existing app's conventions.

Explore [Inspo](https://inspomcp.dev/), [shadcn blocks](https://ui.shadcn.com/blocks), [shadcn create](https://ui.shadcn.com/create) and [AI Elements](https://ui.shadcn.com/docs/ai-elements) before making visual choices. The [shadcn Vite setup](https://ui.shadcn.com/docs/installation/vite) and [CLI reference](https://ui.shadcn.com/docs/cli) document the current scaffolding commands.

## Result

The approved target contains DESIGN.md, ARCHITECTURE.md, README.md, selected components, theme, app shell and a minimal feature-oriented foundation with mock scenarios and tests. The generated README identifies actual launch/check commands. For a standard npm-based Vite app, these commonly include:

```bash
npm ci
npm run dev
npm run build
npm run lint
```

Use the actual generated scripts and package manager. The [quality checklist](references/quality-checklist.md) defines required evidence. Production backend feature integration belongs to a subsequent development task.
