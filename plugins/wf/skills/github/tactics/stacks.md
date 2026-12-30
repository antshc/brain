# Stacks

Stacked PRs are a linear chain: the bottom PR targets the trunk, and each next PR targets the head branch of the PR below. The base chain is authoritative; the native GitHub stack object is a view over it. Requires the `github/gh-stack` extension: run `stack preflight` once before the first stack operation; failure → stop all stack operations and report the install hint.

| Operation | CLI |
|---|---|
| Check the extension | `stack preflight`; missing → exit 1 with the install hint |
| Open one layer | `pr open --repo R --head LAYER --base BELOW_OR_TRUNK --expected SHA --title T --body-file F --draft` |
| Retarget a PR | `gh pr edit REF --repo R --base BRANCH`, no wrapper; read the PR back and require the new base, unchanged head and open state |
| Link layers natively | `stack link --repo R --checkout ROOT --base TRUNK --prs N…` bottom first; runs `gh stack link` inside `ROOT` (no `--repo` flag exists), then reads the chain back |
| Read the chain | `stack read --pr REF [--trunk B]`; returns `layers` bottom first, `trunk`, and `current` (first open layer) |

- `stack link` is additive and never removes PRs. `linked: false` with `linkError` means the native stack object is unavailable while the base chain is verified; report it as a warning. `problems` (exit 3) means the chain differs from the expected order; stop.
- A forked chain (two open PRs on one head) or a bottom PR not targeting the trunk exits 2.
- Layer pushes and merges stay with the caller and the `git` skill. Use `gh-stack` for cascading rebases; do not manually rebase every subsequent branch.

### Other useful commands

Run these in the stack checkout.

| Command | Purpose |
|---|---|
| `gh stack rebase` | Pull and cascading-rebase the entire stack |
| `gh stack rebase --upstack` | Rebase the current branch and its descendants |
| `gh stack rebase --downstack` | Rebase branches from the trunk through the current branch |
| `gh stack rebase --continue` | Continue after resolving conflicts |
| `gh stack rebase --abort` | Restore all branches to their pre-rebase state |
| `gh stack sync --prune` | Fetch, reconcile, cascade-rebase, push, sync PR state, and delete local branches for merged PRs |

`gh stack sync` pushes rebased branches atomically with `--force-with-lease`. Never replace this with a manual force-push. If `sync` detects a conflict, it restores the original branches; use `gh stack rebase` to resolve conflicts interactively, then continue. Preserve unrelated work and stop/report unresolved conflicts rather than discarding them.
