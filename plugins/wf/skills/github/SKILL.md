---
name: github
description: >-
  Run GitHub mechanics for repositories, specs, issues, pull requests, review threads, and checks. Use for 'publish a spec', 'fetch a PR', 'stack this PR', 'post a reply', or 'inspect checks'. For any PR description, body, bullets, or TL;DR, first *Run `polish` skill: route `github`, write, fix, validate PR description, PR body, PR bullets, TL;DR, PR title.* Branches, commits and worktrees belong to `git`.
---

# GitHub

Select one operation below. Load its tactic only, then follow any reference it selects. Reselect when the next operation changes. The caller supplies authority, target, and expected state, and owns workflow order, integration, approvals, and cleanup decisions.

| Intent | Tactic |
|---|---|
| Read/search GitHub repository metadata or pinned evidence | [Repository](tactics/repository.md) |
| Coordinate caller-owned Wayfinder tracker, local document/result worktrees and integration | [Wayfinder operations](references/wayfinder.md) |
| Read or change issues, labels, assignees, or relationships | [Issues](tactics/issues.md) |
| Publish a spec or issue, read a graph, or handle issue artifacts | [Specs and issues](tactics/specs-and-issues.md) |
| Write, fix, or validate a PR description, body, bullets, TL;DR, or title. First: *Run `polish` skill: route `github`, write, fix, validate PR description, PR body, PR bullets, TL;DR, PR title.* | [Pull requests](tactics/pull-requests.md) |
| Read PR metadata, publish a PR, get a diff, or post a conversation comment | [Pull requests](tactics/pull-requests.md) |
| Draft or finalize a review comment, inspect discussion, post, reply, or resolve | [Reviews](tactics/reviews.md) |
| Split one pull request into independently mergeable draft layers | [Stack a PR](tactics/stack-pr.md), [Stacks](tactics/stacks.md), [Pull requests](tactics/pull-requests.md), [Split a PR diff](references/fetch-diff.md#split-a-pr-diff) |
| Open, link, or read a stack of PRs | [Stacks](tactics/stacks.md) |
| Verify checks at a pinned head | [Checks](tactics/checks.md) |

For CLI operations, resolve `GH_TOOL` as `python3 <installed github skill directory>/scripts/github.py` before changing CWD. Use subcommand `--help` for flags and [CLI contract](references/cli-contract.md) when interpreting errors or adapting outputs. For remote operations, follow [Transports](references/transports.md). Explicit offline mode skips remote calls.
