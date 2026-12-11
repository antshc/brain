# Shipping

## Code comments

Retain comments that explain hidden reasons. Remove phase narration from run-owned code, scripts, and tests before review. Use assertions and logs for behavior.

## Prepare a direct branch

Before Bug fix edits, *Load and follow the `github` skill to verify the destination, using Repository*, then *Load and follow the `git` skill to prepare the branch, using Branches.* Pin the target and verify local/remote availability. Create from that target, using a fresh worktree for unrelated checkout changes. Reuse a resumed PR's recorded branch.

## Commit

*Load and follow the `git` skill to draft and commit authorized, verified paths, using Draft commit.* Keep commits small and ordered. Amend only when the change belongs in the last commit and repo policy permits it.

## Opening a PR

For direct shipping. Feature verifies Implement's draft during Post-implementation.

1. *Load and follow the `github` skill to draft title and body, using Pull requests, Draft PR.* Supply initiative ID, verified head/base, rationale, changes, and checks. Resolve missing initiative ID before publication.
2. *Load and follow the `github` skill to open the draft, using Pull requests* with explicit head/base. Read back metadata and pushed head.
3. Requested review → run [Automated review](automated-review.md) from the source checkout through its proof summary. If explicitly requested, use the Human review handoff in [Review](../playbooks/review.md) with those results.
4. Show the PR URL. Monitor checks when requested.
