---
name: pr-stack
description: >-
  Split one pull request into a stack of safely mergeable draft PRs linked with gh stack, adding default-off feature toggles when needed. Use for /pr-stack, 'stack this PR', 'split this PR into a stack', or 'break the PR into sub PRs'.
---

# PR stack

Split one source PR into ordered draft layer PRs. Each merge layer merges into the base alone, on top of the layers below it, and leaves the base shippable. Keep the source PR open as the terminal aggregate node: retarget its base to the top merge layer, never merge or ready it, and let babysit close it after every merge layer merges. Never merge, mark ready, or force-push.

## Inputs and constraints

- **Input:** source PR URL. Optional: spec ref, toggle hint, `HARNESS_ROOT`, `SOURCE_ROOT`. Resolve the source checkout as the `swarm` skill does (`HARNESS_ROOT/workspace/<REPO>` or the harness repo itself).
- **Tools:** before entering any worktree, *Load and follow the `github` skill to open, link, and read a stack of PRs using the Stacks tactic* (plus Pull requests for snapshots, diffs, and PR bodies) and *Load and follow the `git` skill to name a branch, push a branch, draft a commit, and create a worktree*; they resolve `GH_TOOL` and `GIT_TOOL`.
- **Scratch files** (analysis, plan, handoff) go in the session workspace, never inside a worktree or the repository; they would land in a layer.
- **Source branch:** never rewrite it. Toggle wiring lands as new commits on top, pushed fast-forward only.
- **Layers:** merge layers use new branches named per the `git` skill Branches tactic (`<head>-NN-<slug>`). A layer is never rewritten after its PR opens; replan before opening PRs instead. The aggregate PR is not a merge layer and keeps the source head branch.

## Steps

1. **Snapshot.** `GH_TOOL pr snapshot PR --comments`: head/base names and SHAs, title, body, commits, linked spec and task refs. Then `GH_TOOL pr diff-split --pr PR --expected HEAD --base BASE`; `@diffDir/_manifest.tsv` is the only source of real paths. Record `BASE_COMMIT` = merge base of head and base.
2. **Analyze.** Treat commits and task refs as hints, not boundaries. Read the full diff and the code at `HEAD`: modules and folders, producer/consumer dependencies, shared contracts (API, schema, wire, config), tests and their subjects, generated files and lockfiles, and every user-visible surface (endpoint, UI, message, scheduled job). Read `GLOSSARY.md`, relevant Concepts and ADRs. Find the repository's existing toggle mechanism (tweak, configuration key, feature flag) and its default-off pattern; record `none` when absent. Save the analysis.
3. **Plan layers.** Write a layer plan, bottom first: `position`, `slug`, `title`, `paths` (whole files) and `hunks` (file + hunk ids for split files), `sourceCommits` (hints), `dependsOn`, `mergeSafety` (`reason`, `toggle` mechanism/name/default/hidden behavior or `none`, `enabledBy`), `verify` (build and test commands, toggle-off check).
   - **MUST** keep every layer safe to merge alone: build passes, existing tests pass, production behavior unchanged or complete.
   - Order: prefactoring and dark scaffolding → contracts and producers → behavior behind the toggle → enablement only when the spec asks; otherwise leave the toggle off and say so.
   - Tests travel with the code they prove; generated files and lockfiles with their producer; a hunk may move to a different layer than its commit.
   - Prefer the fewest cohesive, reviewable layers. Merge trivial layers when review overhead dominates. Never split only to shorten a PR.
   - A lower layer exposes incomplete user-visible behavior → plan toggle wiring with the existing mechanism, default off, one toggle per initiative; never invent a toggle framework. No mechanism → merge layers until each is safe.
   - One safe layer only → report that the PR is already the smallest safe unit and stop without writes.

   Show the plan as a table `# | Layer | Paths | Toggle | Safe because` and continue without waiting unless the caller asked for a checkpoint.
4. **Toggle wiring.** Only when the plan adds toggles. *Load and follow the `git` skill to create a worktree using the Worktrees tactic* on the source head branch at `HEAD`. Add the toggle wiring, default off, and a check proving default-off behavior equals pre-change behavior; run the affected build and tests; commit using the `git` skill Commits tactic; `GIT_TOOL branch push --checkout WT --repo R --remote origin --name HEAD_BRANCH --expected NEW --previous HEAD`. Re-run step 1 for the new head and remap the plan; the wiring joins the layer that first exposes the behavior. Remove the worktree.
5. **Build layers.** For each layer bottom first: create an owned worktree on a new layer branch from the previous layer tip (`BASE_COMMIT` for layer 1). Bring in its whole files with `git checkout HEAD -- <paths>` (deletions with `git rm`) and its split hunks with `git apply` of the selected hunks. Commit with a subject naming the layer. Run the layer's `verify` commands on that tip. Unsafe or failing → move hunks or merge with a neighbor, update the plan, and rebuild from the first affected layer (at most two replans; then merge the remaining layers into one). Push with `GIT_TOOL branch push --checkout WT --repo R --remote origin --name LAYER --expected TIP --previous ABSENT --set-upstream`.
6. **Prove equivalence.** `git diff --quiet TOP_TIP HEAD` (tree equality) must pass. Any difference → stop; report the exact paths; open no layer PRs.
7. **Open PRs.** For each merge layer bottom first, draft PR metadata with the Pull requests tactic: title per PR format, body = layer summary, Merge safety (reason, toggle, enabled by), verification evidence, `Stack: <k>/<n>`, the source PR URL, and a standalone last line `<!-- implement:aggregate SOURCE_PR_URL -->`. `GH_TOOL pr open --repo R --head LAYER --base BELOW_OR_BASE --expected TIP --title T --body-file F --draft`. Re-read the source PR and require its state and head to be unchanged before retargeting. Run `gh pr edit SOURCE_PR --repo R --base TOP_LAYER`; read back the source PR and require `base = TOP_LAYER`, `head = HEAD`, and `state = open`. Then `GH_TOOL stack link --repo R --checkout SOURCE_ROOT --base BASE --prs LAYER_NUMBERS… SOURCE_PR_NUMBER` and `GH_TOOL stack read --pr SOURCE_PR --trunk BASE`; the chain must end with the source PR and otherwise equal the merge-layer plan. `linked: false` → warning; `problems` → stop.
8. **Mark the aggregate.** `GH_TOOL pr upsert-comment SOURCE_PR --marker '<!-- pr-stack:layers -->' --body-file F` listing the merge layer PRs bottom first, toggles, and that the source PR is the terminal aggregate node: it is never merged, and babysit closes it after the last merge layer. Read it back. Keep the source PR draft state unchanged.
9. **Clean up and report.** Remove run-owned worktrees with the `git` skill Worktrees tactic; keep every branch and PR. Report the layer table with PR URLs, toggles added, verification per layer, tree equality, link status, aggregate comment URL, and any replans.

## Output

Write `stack-handoff.json`: `status` (`stacked`, `single-layer`, `blocked`), `sourcePr`, `baseBranch`, `baseCommit`, `headCommit`, `aggregatePosition` (`null` for `single-layer`, otherwise the terminal native-stack position), `layers[]` for merge layers only, bottom first (`position`, `branch`, `prNumber`, `prUrl`, `tip`, `toggle`, `verify` evidence), `toggles[]`, `linked`, `linkError`, `aggregateCommentUrl`, `blockers[]`. Return its absolute path.

## Gotchas

- `gh stack link` has no `--repo` flag; the Stacks tactic runs it inside `SOURCE_ROOT`.
- A forked chain or a bottom PR not targeting the base exits 2; fix the plan, never the published branches.
- A terminal aggregate has the top layer as its base. It belongs to the native stack object for linkage/readability, but not to the merge-layer sequence.
- Layer PRs above the bottom and the terminal aggregate show `draft-gated` checks until babysit readies each merge layer in turn; babysit never readies or merges the aggregate.
