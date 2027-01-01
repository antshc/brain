<!-- Literal placeholders are intentional. -->

# Copilot Instructions

## 1. Safety and repository targeting

- Search scope: NEVER run `find /` or any filesystem-wide search (`grep -r /`, `rg` on `/`). The broadest allowed scope is the user home directory (`~`); prefer the repo or a specific subfolder.

- Reporoot is `{{boardRepoName}}` (origin `{{boardRepoSlug}}`): documentation/context. Architecture documentation is indexed by `ARCHITECTURE.md`; domain terms live in `GLOSSARY.md`.
- `workspace/{{codeRepoName}}` is a separate, git-ignored checkout (origin `{{codeRepoSlug}}`) containing application code. Create its worktrees only under the reporoot's git-ignored `.worktrees/{{codeRepoName}}/`.
- Code changes only in `workspace/{{codeRepoName}}`; no code elsewhere in reporoot.
- Docs commits/PRs allowed in `{{boardRepoName}}`. Never commit build artifacts.
- Before the first code `git`/`gh` action in a session (incl. `git worktree add`), MUST run `git remote get-url origin` and confirm it matches the target below; on mismatch stop and `cd` to the right repo.

| Action | Run from / target |
|---|---|
| Code build, test, package, `git` (worktree, commit, push), `gh pr` | inside `workspace/{{codeRepoName}}` or `--repo {{codeRepoSlug}}` |
| Docs `git commit`/`push`/`gh pr create`; `gh issue`, `gh api` | reporoot or `--repo {{boardRepoSlug}}` |

## 2. Navigation

Prefer ripgrep (`rg`) for text and file search over `grep`/`find`; exclude {{excludedFolders; build output and artifact folders}}.

## 3. Subagents

When spawning subagents under the `subagents` skill, I require its profile's model, reasoning effort and context tier (or its fallback). Pass them without asking.
