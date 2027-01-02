# Brain

My agent skills and plugins for GitHub Copilot — workflow automation, autonomous coding crews, PR review, and documentation lookups.

```sh
copilot plugin marketplace add antshc/brain
```

## Installation

### Install a plugin and configure a repository

Open Copilot CLI from the target repository. Use a separate Brain checkout as the installer source.

```sh
copilot --add-dir="/path/to/brain/plugins" \
  -i 'Follow /path/to/brain/plugins/wf/install/install.md in this repository.'
```

Replace `wf` with `ms` to set up Azure CLI, which can run outside a repository. For Jira or Confluence setup, run `/atlassian install` after installing `wf@brain`. In an open Copilot session, use `/add-dir /path/to/brain/plugins` and ask Copilot to follow the matching installer by absolute path. Each installer checks the plugin version against the source checkout before setup.

### Install only the plugins

Pick the plugin bundles you need. Each block uninstalls any stale version first, then installs the current one.

### Workflow plugin (wf)

```sh
(copilot plugin uninstall wf@brain >/dev/null 2>&1 || true) && \
copilot plugin install wf@brain
```

<details>
<summary>Uninstall deprecated plugins</summary>

```sh
(copilot plugin uninstall review@brain >/dev/null 2>&1 || true) && \
(copilot plugin uninstall droid@brain >/dev/null 2>&1 || true) && \
(copilot plugin uninstall solution@brain >/dev/null 2>&1 || true) && \
(copilot plugin uninstall learn-aws@brain >/dev/null 2>&1 || true) && \
(copilot plugin uninstall aws-platform@brain >/dev/null 2>&1 || true) && \
(copilot plugin uninstall azure-platform@brain >/dev/null 2>&1 || true) && \
(copilot plugin uninstall skill@brain >/dev/null 2>&1 || true) && \
(copilot plugin uninstall crew@brain >/dev/null 2>&1 || true) && \
(copilot plugin uninstall ralph@brain >/dev/null 2>&1 || true) && \
(copilot plugin uninstall verify@brain >/dev/null 2>&1 || true)
```

</details>

### Microsoft platform plugin (ms)

```sh
(copilot plugin uninstall ms@brain >/dev/null 2>&1 || true) && \
copilot plugin install ms@brain
```

### AWS plugin (aws)

```sh
(copilot plugin uninstall aws-platform@brain >/dev/null 2>&1 || true) && \
(copilot plugin uninstall aws@brain >/dev/null 2>&1 || true) && \
copilot plugin install aws@brain
```

### Brain engineering skills

```sh
gh skill install antshc/brain engineering/be-terse --agent github-copilot --scope user -f
gh skill install antshc/brain engineering/copilot --agent github-copilot --scope user -f
gh skill install antshc/brain plugins/wf/install/assets/testing/SKILL.md --agent github-copilot --scope user -f
gh skill install antshc/brain engineering/render-mermaid-png --agent github-copilot --scope user -f
gh skill install antshc/brain engineering/remove-zone-identifiers --agent github-copilot --scope user -f
gh skill install antshc/brain engineering/architecture-drift --agent github-copilot --scope user -f
```

Existing user- or project-scoped installs named `testing-integrations` remain separate; migrate local customizations, then remove the old copy after installing `testing`.

Repo-level (run from the target repo; the WF installer offers it), then edit the copy to match the repo's conventions:

```sh
gh skill install antshc/brain plugins/wf/install/assets/factory-mode/SKILL.md --agent github-copilot --scope project
gh skill install antshc/brain plugins/wf/install/assets/runtime/SKILL.md --agent github-copilot --scope project
gh skill install antshc/brain plugins/wf/install/assets/practices/SKILL.md --agent github-copilot --scope project
```

### Kickstart

Install [kickstart](skills/engineering/kickstart/README.md) to bootstrap or align Python projects, React TypeScript frontends, and mixed monorepos. Python uses Ruff, BasedPyright, Poe the Poet, optional Import Linter, pytest-bdd, Allure and Python-native Markdown checks. React uses Vite, TanStack, Oxlint, Oxfmt, Dependency Cruiser and frontend testing with Allure. The monorepo route configures workspace layout, independent deployables and root quality gates. The independent e2e route configures a Behave and Playwright suite with API and GUI adapters.

```sh
gh skill install antshc/brain engineering/kickstart --agent github-copilot --scope user -f
```

Run `/kickstart python`, `/kickstart react`, `/kickstart monorepo` or `/kickstart e2e` from the target repository. Specify the target project when necessary.

The [Python coding style](plugins/wf/install/assets/practices/languages/python/code.md) supplies OOP, domain modeling and type-safety instructions; it does not install tooling.

#### Brain Python checks

Brain keeps its existing [Markdown workflow](.github/workflows/markdown.yml).

From the Brain root, reuse `.venv` or create it with Python 3.14 to match CI:

```sh
if [ ! -x .venv/bin/python ]; then
  uv venv --python 3.14
fi
uv pip install --python .venv/bin/python -e '.[dev]'
. .venv/bin/activate
poe quality
```

If you use the [Conda environment](environment.yml), activate `brain-agent` and use `python3 -m pip install -e '.[dev]'` instead of the `uv` setup.

Run `poe lint`, `poe format`, `poe types`, or `poe architecture` to check one Python area. Style, formatting, and typing cover `tools/src`. The import contract checks that the GitHub domain does not depend on infrastructure or features. `poe check` runs all four, `poe markdown` runs PyMarkdown style and repository checks, and `poe quality` runs both gates. CI requires the quality gate and unit tests to pass.

### Brain productivity skills

```sh
gh skill install antshc/brain productivity/craft --agent github-copilot --scope user -f
gh skill install antshc/brain productivity/doc-flow --agent github-copilot --scope user -f
```

### dotnet skill (external)

```sh
copilot plugin list
copilot plugin marketplace add dotnet/skills
copilot plugin install dotnet@dotnet-agent-skills
```

### JetBrains skills (external)

Installs the `slides` skill (PPTX deck authoring) into the user space (`~/.copilot/skills/`) for GitHub Copilot.

```sh
gh skill install JetBrains/skills slides --agent github-copilot --scope user -f
```

### mattpocock skills (external)

**Productivity:**

```sh
gh skill install mattpocock/skills skills/productivity/writing-great-skills --agent github-copilot --scope user -f && \
gh skill install mattpocock/skills skills/productivity/handoff --agent github-copilot --scope user -f && \
gh skill install mattpocock/skills skills/productivity/teach --agent github-copilot --scope user -f

gh skill install github/awesome-copilot skills/mini-context-graph --agent universal --scope user -f
```

**Engineering:**

```sh
gh skill install mattpocock/skills skills/engineering/codebase-design --agent github-copilot --scope user -f

```

```sh
gh skill search writing-great-skills --owner mattpocock
```

## Reference

Plugins bundle related skills and agents. Follow a link to read a skill's full `SKILL.md`.

### wf

Agent: [Codey](plugins/wf/agents/codey.agent.md) implements requested coding tasks. Codey triggers on implement requests; `swarm` delegates its tasks to `codey`, with a `general-purpose` fallback.

- [diagnosing-bugs](plugins/wf/skills/diagnosing-bugs/SKILL.md): diagnose hard bugs or performance regressions, and fix them when explicitly requested.

Common everyday workflow automation skills. Expected to be useful to all developers.

- [lovable](plugins/wf/skills/lovable/README.md): Lovable frontend design, reference-driven design system, component selection, optional prototype and approved React bootstrap.
- [sketch](plugins/wf/skills/sketch/SKILL.md): ground the request in repo docs, sketch types and module boundaries with one `brainy` agent, fill its design gaps, then implement it.
- [interview](plugins/wf/skills/interview/SKILL.md): autonomous, dependency-driven questioning for shared understanding.
- [idea](plugins/wf/skills/idea/SKILL.md): clarify and capture business intent before design.
- [design](plugins/wf/skills/design/SKILL.md): `grill` for decision interviews, `spec` for GitHub or offline specs, `tasks` for approved implementation breakdowns, and `review` for technical design review.
- [wayfinder](plugins/wf/skills/wayfinder/SKILL.md): chart or resume a GitHub discovery map with a living HLD or research document.
- [factory-mode Stories playbook](plugins/wf/install/assets/factory-mode/playbooks/stories.md): turn requirements, `/design spec` output, or feature design into an approved ordered story list, with numbered headings, dependencies, Jira metadata, and one `write story` run per row. Requires repo-level `factory-mode` installation.
- [polish](plugins/wf/skills/polish/SKILL.md): one writing skill with three route families. Prose routes tighten any text and remove AI tells, and refine guides, steps, findings, GitHub text and messages. Work item routes write stories, implementation tasks and bug reports. Document routes write specifications, HLDs, TOI documents, research reports, bottom lines, root-cause reports and docs pages. Owns the templates and requirements wording.
- [github](plugins/wf/skills/github/SKILL.md): route Git conventions, branches, commits, owned worktrees, specs, issues, PRs, review discussions, and checks. Ask it to split a PR into mergeable draft layers; the source PR becomes the aggregate. Install WF for Factory Mode's GitHub routes.
- [swarm](plugins/wf/skills/swarm/SKILL.md): break a spec or plan into tasks through `design tasks` and integrate them sequentially or through parallel worktrees into one draft PR; hand off app verification, review, and stacking to the caller.
- [doc-diagram](plugins/wf/skills/doc-diagram/SKILL.md): document architecture, behavior, or code structure as Mermaid diagrams and deltas.
- [doc-contracts](plugins/wf/skills/doc-contracts/SKILL.md): document contract deltas.
- [suggest](plugins/wf/skills/suggest/SKILL.md): propose improvements, options, or ideas with reasoning; never apply without approval.
- [prototype](plugins/wf/skills/prototype/SKILL.md): build throwaway runnable prototypes that answer a design question: `logic` state-model driver, `deep-module` 3+ runnable interface options with recommendation (Design it twice principle, bundled Deep modules reference), `ui` variants behind `?variant=`, `cloud` console app or extended integration test on tagged AWS/Azure test resources.
- [challenge](plugins/wf/skills/challenge/SKILL.md): one adversary per change, design or claim tries to break it in its own worktree; keeps only what a rerun reproduces.
- [Research How](plugins/wf/skills/research/playbooks/how.md): read-only documentation and code investigation; Quick uses built-in Explore with the How model and effort; Thorough uses general-purpose for deep verification.
- [research](plugins/wf/skills/research/SKILL.md): investigate a question against primary sources and save cited findings to the session workspace; inspects a system as-built along the behavior, flow, or data axis, cited to `file:line`, with diagrams; answers external questions, including AWS and Azure implementation constraints (APIs, SDK, IAM/RBAC, networking, quotas, retries, failures), from official docs, first-party APIs, and read-only CLI. Evidence routes are How, Why, and Web; route workers (`how`, `why`, `web`) take prompts from playbook sections. The built-in `explore` agent handles standalone code lookups, with results returned inline. Internal callers default to model-optimized inline evidence in a caller-appropriate format; explicit user Research and Wayfinder use Human reports, saved to the session workspace or named location.
- [subagents](plugins/wf/install/assets/subagents/SKILL.md): select model settings from reusable capability profiles.
- [architecture-records](plugins/wf/skills/architecture-records/SKILL.md): define Concepts through evidence and questioning; diagnose documentation drift with `doctor`; record settled ADRs, Concepts, Deployables, topology, and glossary terms; render bodies or bullets without saving; initialize missing docs and load, match, or sync architecture indexes. Select a route; index requests also select an action.
- [review](plugins/wf/skills/review/SKILL.md): use `code` for PR findings (the orchestrator selects review objectives and runs parallel subagents per objective), `address` for existing threads, `blast-radius` for downstream risk, `tests-gap` for regression coverage, or `hitl` for human-led PR review.
- [break-it](plugins/wf/skills/break-it/README.md): autonomously explore a system, feature or PR using risk-driven charters, feature maps and reproducible evidence.
- [WF installer](plugins/wf/install/install.md): one-time repo setup for GitHub issue labels and doc layout, and offers repo-level `factory-mode` and `runtime` installs, plus project-scoped `practices`; labels-only mode repairs missing labels. Backlog skills bundle their own GitHub guidance; research and docs initialization remain local, and other skills retain their Jira workflows.

#### Atlassian

- [ATL installer](plugins/wf/skills/atlassian/references/install.md) (`/atlassian install`): first-run setup for a repo's Atlassian config, optionally generating `pub-<issue-type>` skills.
- [preflight-atlassian](plugins/wf/skills/atlassian/assets/preflight-atlassian/preflight-atlassian.SKILL.template.md): template copied by the ATL installer into `.github/skills/preflight-atlassian/`; resolves Atlassian connection facts before any Jira/Confluence operation, and owns locating/parsing the repo's Atlassian config file.
- [atlassian](plugins/wf/skills/atlassian/SKILL.md): one entry point for Jira and Confluence: fetch or publish a work item or page, address page review comments (targeted in-place edits plus a reply per thread), convert Markdown to/from ADF, and search or operate through twg. `/atlassian help` lists every tactic and command. Its `scripts/atl.py` CLI (`fetch-work`, `publish-work`, `fetch-page`, `publish-page`, `map-markdown`) runs from any working directory.

**Migration:** install or update `wf@brain` and remove any standalone `atlassian` copy. If you still use the retired plugin, run `copilot plugin uninstall atl@brain`. `fetch-work`, `publish-work`, `fetch-page`, `publish-page`, `map-markdown-adf`, `address-page-comments`, and `twg` are now tactics of the `atlassian` skill; old slash commands become requests to `/atlassian` (e.g. `/atlassian fetch PROJ-123`). `fix-confluence-comments` is retired: ordinary page edits use the Publish page tactic, review-thread replies the Address page comments tactic. `brief-daily` moved to the engineering skill [daily-briefing](skills/engineering/daily-briefing/SKILL.md). Scripts that called `plugins/atl/skills/<old-skill>/scripts/*.py` call `python3 plugins/wf/skills/atlassian/scripts/atl.py <command>` instead. Re-run `/atlassian install` to refresh `preflight-atlassian` and migrate generated `pub-*` wrappers.

### ms

Microsoft documentation, SDK reference, Azure CLI setup, authentication, and resource operation skills.

- [MS installer](plugins/ms/install/install.md) / [auth-principal](plugins/ms/skills/auth-principal/SKILL.md): install/configure Azure CLI and authorize with a service principal.
- [query-azure](plugins/ms/skills/query-azure/SKILL.md): discover, inspect, create, update, and delete Azure resources with `az`.
- [search-ms-docs](plugins/ms/skills/search-ms-docs/SKILL.md): query official Microsoft documentation.
- [search-ms-code-samples](plugins/ms/skills/search-ms-code-samples/SKILL.md): find working code samples and verify Microsoft SDK API signatures.

### aws

AWS documentation and SDK reference skills.

- [Cloud research](plugins/wf/skills/research/references/cloud.md): AWS and Azure documentation, SDK contracts and live evidence.

### productivity

- [craft](skills/productivity/craft/SKILL.md): Author skills and agents with a sketch-first workflow, or shrink instructions. Both run in the caller agent.
- [doc-flow](skills/productivity/doc-flow/SKILL.md): draft or revise a workflow as compact numbered pseudocode with named subflows.

### engineering

General-purpose skills not tied to a specific platform.

- [be-terse](skills/engineering/be-terse/SKILL.md): rephrase or tighten a selection into terse, agent-optimized text.
- [copilot](skills/engineering/copilot/SKILL.md): sketch types, signatures, and module structure before implementation without delegation, with embedded sharpening and a default human checkpoint.
- [testing](plugins/wf/install/assets/testing/SKILL.md): select the minimal seam (unit, integration, component, e2e) and run it with evidence, including reproduce and regression runs.
- [runtime](plugins/wf/install/assets/runtime/SKILL.md): repo-level skill to start and stop the repo's environments, navigate GUIs and APIs, arrange state, and prove outcomes through feature maps, including regression and exploratory modes. Discovers repo facts at run time; installed per repo by the WF installer.
- [practices](plugins/wf/install/assets/practices/SKILL.md): project-scoped engineering principles, architecture profiles and language conventions; configured per component by the WF installer.
- [render-mermaid-png](skills/engineering/render-mermaid-png/SKILL.md): render Mermaid diagrams as high-resolution PNGs.
- [ask-dev](skills/engineering/ask-dev/SKILL.md): answer a manual tester's question about a codebase in black-box terms.
- [to-spec](skills/engineering/to-spec/SKILL.md): turn the current conversation into a spec saved as Markdown in the session folder.
- [sync-skill](skills/productivity/sync-skill/SKILL.md): merge upstream skill improvements into a customized local copy.
- [remove-zone-identifiers](skills/engineering/remove-zone-identifiers/SKILL.md): delete Windows Zone.Identifier markers from the repo on any OS.
- [architecture-drift](skills/engineering/architecture-drift/SKILL.md): audit the codebase against `ARCHITECTURE.md` and SSRs; log or resolve drift. Docs-only.
- [daily-briefing](skills/engineering/daily-briefing/SKILL.md): report your blocked Jira items and unanswered or answered @mentions; read-only. Requires the `atlassian` skill and its installer-generated `preflight-atlassian` skill.
- [factory-mode](plugins/wf/install/assets/factory-mode/SKILL.md): repo-level engineering instructions; restate the goal, route to a playbook, delegate, and verify on the real artifact; its `review` route triages a PR, runs objective-based code review and blast radius, invokes break-it, proves claims, then hands off to human-led review; its `feature` Review phase invokes the same skill. Installed per repo by the WF installer and customized by its users.
