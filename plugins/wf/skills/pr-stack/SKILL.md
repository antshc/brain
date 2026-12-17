---
name: pr-stack
description: >-
  Split one pull request into a stack of safely mergeable draft PRs linked with gh stack, adding default-off feature toggles when needed. Use for /pr-stack, 'stack this PR', 'split this PR into a stack', or 'break the PR into sub PRs'.
---

# PR stack

Split one source PR into ordered draft layer PRs. Each merge layer merges alone into the base, on top of the layers below, and leaves the base shippable. The source PR stays open as the terminal aggregate node: base retargeted to the top merge layer, babysit closes it after the last merge. Never merge, mark ready, or force-push.

## Inputs and constraints

- **Input:** source PR URL. Optional: spec ref, toggle hint, `HARNESS_ROOT`, `SOURCE_ROOT`. Resolve the source checkout as the `swarm` skill does (`HARNESS_ROOT/workspace/<REPO>` or the harness repo).
- **Tools:** before entering any worktree, *Load and follow the `github` skill to open, link, and read a stack of PRs using the Stacks tactic* (plus Pull requests for snapshots, diffs, bodies) and *Load and follow the `git` skill to name a branch, push a branch, draft a commit, and create a worktree*; they resolve `GH_TOOL` and `GIT_TOOL`.
- **Scratch files** (analysis, plan, handoff) go in the session workspace, never in a worktree or repo.
- **Source branch:** never rewrite it. Toggle wiring lands as new commits on top, pushed fast-forward only.
- **Layers:** new branches named per the `git` skill Branches tactic (`<head>-NN-<slug>`). Never rewrite a layer after its PR opens; replan before. The aggregate PR is no merge layer and keeps the source head branch.

## Steps

1. **Snapshot.** `GH_TOOL pr snapshot PR --comments` (head/base names and SHAs, title, body, commits, spec and task refs), then `GH_TOOL pr diff-split --pr PR --expected HEAD --base BASE`; `@diffDir/_manifest.tsv` is the only source of real paths. `BASE_COMMIT` = merge base of head and base.
2. **Analyze.** Treat commits and task refs as hints, not boundaries. Read the full diff and code at `HEAD`: modules, producer/consumer dependencies, shared contracts (API, schema, wire, config), tests and subjects, generated files and lockfiles, user-visible surfaces (endpoint, UI, message, job). Read `GLOSSARY.md`, relevant Concepts and ADRs. Find the existing toggle mechanism (tweak, config key, feature flag) and default-off pattern; `none` when absent. Save the analysis.
3. **Plan layers.** Bottom first, per layer: `position`, `slug`, `title`, `paths` (whole files), `hunks` (file + hunk ids), `sourceCommits` (hints), `dependsOn`, `mergeSafety` (`reason`, `toggle` mechanism/name/default/hidden behavior or `none`, `enabledBy`), `verify` (build, test, toggle-off check).
   - **MUST** keep every layer safe to merge alone: build and existing tests pass, production behavior unchanged or complete.
   - Order: prefactoring and dark scaffolding → contracts and producers → behavior behind the toggle → enablement only when the spec asks; else leave the toggle off and say so.
   - Tests travel with the code they prove; generated files and lockfiles with their producer; a hunk may move to a different layer than its commit.
   - Fewest cohesive, reviewable layers; merge trivial ones. Never split only to shorten a PR.
   - Lower layer exposes incomplete user-visible behavior → toggle wiring with the existing mechanism, default off, one toggle per initiative; never invent a toggle framework. No mechanism → merge layers until each is safe.
   - One safe layer only → report the PR is already the smallest safe unit; stop without writes.

   Show the plan table `# | Layer | Paths | Toggle | Safe because` plus the chain diagram.

   ```text
   <base branch>
     <- #<PR number> <PR title>
     <- NEW <PR title>
     <- #634 <PR title>   (source PR, terminal aggregate)
   ```

4. **Toggle wiring.** Only when the plan adds toggles. *Load and follow the `git` skill to create a worktree using the Worktrees tactic* on the source head branch at `HEAD`. Add wiring, default off, plus a check that default-off behavior equals pre-change behavior; run affected build and tests; commit per the `git` skill Commits tactic; `GIT_TOOL branch push --checkout WT --repo R --remote origin --name HEAD_BRANCH --expected NEW --previous HEAD`. Re-run step 1 for the new head, remap the plan (wiring joins the layer that first exposes the behavior). Remove the worktree.
5. **Build layers.** Per layer, bottom first: owned worktree on a new layer branch from the previous tip (`BASE_COMMIT` for layer 1). Whole files via `git checkout HEAD -- <paths>` (deletions `git rm`), split hunks via `git apply`. Commit with a subject naming the layer. Run its `verify` on the tip. Unsafe or failing → move hunks or merge with a neighbor, update the plan, rebuild from the first affected layer (max two replans; then merge the rest into one). Push: `GIT_TOOL branch push --checkout WT --repo R --remote origin --name LAYER --expected TIP --previous ABSENT --set-upstream`.
6. **Prove equivalence.** `git diff --quiet TOP_TIP HEAD` (tree equality) must pass. Any difference → stop, report exact paths, open no layer PRs.
7. **Open PRs.** Per merge layer, bottom first, draft metadata with the Pull requests tactic: title per PR format; body = layer summary, Merge safety (reason, toggle, enabled by), verification evidence, `Stack: <k>/<n>`, source PR URL, standalone last line `<!-- implement:aggregate SOURCE_PR_URL -->`. `GH_TOOL pr open --repo R --head LAYER --base BELOW_OR_BASE --expected TIP --title T --body-file F --draft`. Re-read the source PR; require state and head unchanged. `gh pr edit SOURCE_PR --repo R --base TOP_LAYER`; read back, require `base = TOP_LAYER`, `head = HEAD`, `state = open`. Then `GH_TOOL stack link --repo R --checkout SOURCE_ROOT --base BASE --prs LAYER_NUMBERS… SOURCE_PR_NUMBER` and `GH_TOOL stack read --pr SOURCE_PR --trunk BASE`; the chain must end with the source PR and otherwise equal the plan. `linked: false` → warning; `problems` → stop.
8. **Mark the aggregate.** `GH_TOOL pr upsert-comment SOURCE_PR --marker '<!-- pr-stack:layers -->' --body-file F` listing merge layer PRs bottom first, toggles, and that the source PR is the terminal aggregate: never merged, babysit closes it after the last merge layer. Read it back. Keep the source PR draft state.
9. **Clean up and report.** Remove run-owned worktrees (`git` skill Worktrees tactic); keep branches and PRs. Report layer table with PR URLs, toggles added, verification per layer, tree equality, link status, aggregate comment URL, replans.

## Output

Write `stack-handoff.json`: `status` (`stacked`, `single-layer`, `blocked`), `sourcePr`, `baseBranch`, `baseCommit`, `headCommit`, `aggregatePosition` (`null` for `single-layer`, else terminal native-stack position), `layers[]` merge layers only, bottom first (`position`, `branch`, `prNumber`, `prUrl`, `tip`, `toggle`, `verify` evidence), `toggles[]`, `linked`, `linkError`, `aggregateCommentUrl`, `blockers[]`. Return its absolute path.

## Gotchas

- `gh stack link` has no `--repo` flag; the Stacks tactic runs it inside `SOURCE_ROOT`.
- A forked chain or a bottom PR not targeting the base exits 2; fix the plan, never the published branches.
- The terminal aggregate (base = top layer) is in the native stack object for linkage, not in the merge-layer sequence.
- Layer PRs above the bottom and the aggregate show `draft-gated` checks until babysit readies each merge layer in turn; babysit never readies or merges the aggregate.
