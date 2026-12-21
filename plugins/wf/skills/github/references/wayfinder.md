# Wayfinder operations

Wayfinder owns scope, approvals, scheduling and document synthesis. GitHub owns verified tracker and PR operations; Git owns branch, worktree and commit mechanics.

## Tracker

Resolve the tracker repository from the harness root using Git Repository. Qualify refs and requests. Missing labels → ask for WF installer labels-only. Reconcile partial operations before retry.

| Intent | Operation |
|---|---|
| Create map | After approved worktree review draft, create `wayfinder:map` issue and return verified number. |
| Create topic | Create approved issue, link native parent, verify edge and resolve ID-derived paths. |
| Wire blockers | After issue IDs exist, record linked Blocked by entries; verify links. |
| Find frontier | Recursively list open children; check assignees and body-listed blockers. Inaccessible blockers are not ready. |
| Claim/release | Assign or unassign current user; verify sole claimant before dispatch. |
| Record result | Update topic with branch, PR, findings, coverage, pending steps; preserve concurrent edits. |
| Resolve | After document synchronization, post verified resolution comment, close topic and index linked title on map. |

*Use `github` skill: manage issues using Issues.* Read latest bodies before writes; reuse verified identities for retries. Scope exclusions belong in Out of scope, not Decisions so far. Root-owned investigations record results on the map. Do not create issues from unapproved review content.

## Branches and PRs

*Use `git` skill: create owned worktrees and manage branches.* The dedicated Wayfinder branch starts at the captured session base before map publication; push it after approval and document setup. Evidence branches start from current Wayfinder HEAD and target the remote Wayfinder branch.

*Use `github` skill: publish and inspect pull requests, then verify checks.* Record exact PR head/base, URL, status and merged commit. Reuse an existing verified PR on resume. Only the user merges PRs. Do not enable auto-merge or perform local integration of open PRs.

After a confirmed merge, return merged commit and artifact state to Wayfinder for document reconciliation. A closed-unmerged PR remains pending. Preserve existing local edits and branches; worktree cleanup requires recoverable evidence and completed consumers. Never merge into the session base.
