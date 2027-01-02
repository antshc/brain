<!-- Prompt XML and literal placeholders are intentional. -->

# Install WF

Follow this file only on explicit request in Copilot CLI. Resolve the target with `git rev-parse --show-toplevel` and assets from this file's absolute path. Stop if the target is outside a Git repository.

Sets up the environment for wf's engineering workflows: **single repo** (docs + codebase together) or **wrapping/harness repo** (multi-root workspace; reporoot tracks docs/decisions, codebase in a separate git-ignored `workspace/` repo).

**Labels-only mode:** follow **4. Set up GitHub labels** in the tracker repository; skip plugin installation and every other setup step, then report the label check results.

## 1. Confirm topology

Ask the user:

- **Single repo** — docs and codebase together. No harness split.
- **Wrapping (harness) repo** — reporoot tracks docs/decisions only; codebase in a separate repo nested under `workspace/` (git-ignored).

## Install the Copilot plugin

1. Check `copilot plugin marketplace list --json`. If `brain` is absent, run `copilot plugin marketplace add antshc/brain`. Use the existing Brain marketplace when it points to that repository or to this installer checkout for local testing. Stop on a source conflict.
2. Check `copilot plugin list --json`. Install a missing plugin with `copilot plugin install wf@brain`. Local marketplaces can show uninstalled entries as disabled with `source: live`. For these entries, check only the matching `enabledPlugins` key in Copilot settings. An absent key permits the initial install; an explicit `false` is disabled. Recheck that `wf` is enabled from `brain` and that its version matches [plugin.json](../plugin.json). Report policy blocks, disabled installs, version mismatches, and failed commands before writing target files. Leave upgrades and enablement of existing installs to the user.

Check that `architecture-records` and `github` are available before writing target files; load each owning skill at its action below. If it is missing after installation, ask the user to run `/restart` and say “Resume the WF installer for <target> in <topology> mode.”

## Configure the selected topology

- **Single repo** → copilot instructions in `.github/copilot-instructions.md`. No `workspace/` split.
- **Wrapping repo** → preserve existing harness tooling. Require the source checkout under `workspace/`; if missing, ask the user to clone it there before continuing. Put copilot instructions in the reporoot's `.github/copilot-instructions.md`. If `workspace/` isn't git-ignored:

  ```bash
  echo "workspace/" >> .gitignore
  git status --short   # confirm the harness ignores the nested source
  ```

  Resolve `{{codeRepoName}}`/`{{codeRepoSlug}}` from the nested repo (e.g. `git -C workspace/{{codeRepoName}} remote get-url origin`).

- **Both** → git worktrees live in `.worktrees/<repo-name>/<name>` at the reporoot. `git check-ignore -q .worktrees/` fails → `echo "/.worktrees/" >> .gitignore`.

## 2. Seed the copilot instructions

Seed content: [copilot-instructions.template.md](./copilot-instructions.template.md) (safety/targeting, navigation, subagents).

- Create `.github/copilot-instructions.md` if missing. If present, append only missing sections — no duplicate headings, no overwriting unrelated content.
- Resolve every `{{placeholder}}` (e.g. `{{boardRepoName}}`, `{{codeRepoName}}`, `{{codeRepoSlug}}`) before writing — never leave a raw `{{...}}`. For a single repo, replace section 1's `workspace/` bullets and table with the repo's name and origin; keep the search scope, build artifact and origin check rules.

## 3. Bootstrap the docs

*Use `architecture-records` skill: initialize missing docs* with route `initialize` at the docs root (reporoot for a wrapping repo). Read its entire `SKILL.md`, selected route playbook, and required or triggered resources before acting. Pass the confirmed topology and system/glossary context; preserve existing files. Continue after both files are confirmed present; otherwise report the bootstrap blocker.

## 4. Set up GitHub labels

Follow [github.md](./github.md) **Setup labels**. Done when all nine baseline labels exist in the tracker repository.

## 5. Install factory-mode

Ask the user whether to install the `factory-mode` skill at repo level; it holds the repo-level workflow instructions and playbooks. Yes → run from the reporoot:

```bash
gh skill install antshc/brain plugins/wf/install/assets/factory-mode/SKILL.md --agent github-copilot --scope project
```

Already installed → skip; never overwrite (no `-f`), the repo copy carries user edits. Then tell the user to edit the installed `SKILL.md` and playbooks to align with the repo's conventions (layering, patterns, build/verify commands), and to run `/sync-skill` to pull upstream improvements later.

## 6. Install runtime

Repo ships a runnable product (app, service, CLI with a GUI or API) → ask the user whether to install the `runtime` skill at repo level. Yes → run from the reporoot:

```bash
gh skill install antshc/brain plugins/wf/install/assets/runtime/SKILL.md --agent github-copilot --scope project
```

Already installed → skip; never overwrite (no `-f`). Tell the user to add a runtime facts file (`<repo>-runtime.md`) and `features/` maps beside it (start commands, safety rules, feature obligations), and to run `/sync-skill` for upstream improvements.

## 7. Install practices

Install the project-scoped `practices` skill; WF design, implementation, review and verification callers depend on it. If the user declines, report that dependent workflows will be unavailable.

- Already installed → preserve local files and edits; do not overwrite (no `-f`). Configure missing component scopes.
- Existing project `principles` or `coding` → propose a migration to `practices`, retaining intentional architecture and styles. Obtain approval before replacing the old skill or merging with an existing `practices` copy. Update local invocations and upstream paths, then remove the superseded skill only after checking the new copy.
- Otherwise run from the reporoot:

```bash
gh skill install antshc/brain plugins/wf/install/assets/practices/SKILL.md --agent github-copilot --scope project
```

Configure `SKILL.md` component scopes with the user, using actual repository-relative paths (including `workspace/` in wrapping repos). Select .NET IDesign, .NET anemic or Python DDD only where appropriate. Remove unused language and architecture profile files and their index rows; keep engineering principles and shared test conventions. Preserve repository-specific differences directly in the installed files: edit the matching rule in place, replacing the upstream rule it conflicts with; a topic with no upstream file gets its own file and index row. **MUST NOT** create an `overrides/` folder. Move existing style instructions into those files with a pointer from their original location. Use `/sync-skill` for upstream updates without overwriting local customization.

**Migrating existing style files** (`principles`, `coding`, an older `practices` or its `overrides/`) takes two commits, so history follows each file. Migration approval covers both; do not push.

1. `git mv` each existing file to its matching new path, content unchanged. Commit.
2. Write the upstream content, apply repository differences directly in those files, delete superseded files, and update links and invocations. Commit.

## Completion criteria

- Topology confirmed; `workspace/` split (if any) set up.
- Copilot instructions seeded in `.github/copilot-instructions.md`, placeholders resolved, no duplicate sections.
- `ARCHITECTURE.md` and `GLOSSARY.md` exist.
- All nine GitHub baseline labels exist; labels-only mode requires only this condition.
- User asked about `factory-mode`; if accepted, it is installed at project scope.
- User asked about `runtime` when the repo ships a runnable product; if accepted, it is installed at project scope.
- Project-scoped `practices` installed and configured, or the user's decline and resulting workflow blockers reported.

Report plugin status, created, merged and skipped files, label check results, and missing prerequisites. Leave target changes uncommitted, apart from the two migration commits.
