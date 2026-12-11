# Shipping

## Code comments

Retain comments that explain hidden reasons. Remove phase narration from run-owned code, scripts, and tests before review. Use assertions and logs for behavior.

## Prepare a direct branch

Before Bug fix edits, *Invoke the `github` skill (Repository) to verify the destination*, then *invoke the `git` skill (Branches) to prepare the branch.* Pin the target and verify local/remote availability. Create from that target, using a fresh worktree for unrelated checkout changes. Reuse a resumed PR's recorded branch.

## Commit

*Invoke the `git` skill (Draft commit) to draft and commit authorized, verified paths.* Keep commits small and ordered. Amend only when the change belongs in the last commit and repo policy permits it.

## Opening a PR

For direct shipping. Feature verifies Implement's draft during Post-implementation.

1. *Invoke the `github` skill (Pull requests, Draft PR) to draft title and body.* Supply initiative ID, verified head/base, rationale, changes, and checks. Resolve missing initiative ID before publication.
2. *Invoke the `github` skill (Pull requests) to open the draft* with explicit head/base. Read back metadata and pushed head.
3. Requested review → run [Automated review](automated-review.md) from the source checkout through its proof summary. If explicitly requested, use the Human review handoff in [Review](../playbooks/review.md) with those results.
4. Show the PR URL. Monitor checks when requested.
