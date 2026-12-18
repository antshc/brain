---
name: pr-stack
description: >-
  Split one pull request into a stack of safely mergeable draft PRs linked with gh stack, adding default-off feature toggles when needed. Use for /pr-stack, 'stack this PR', 'split this PR into a stack', or 'break the PR into sub PRs'.
---

# PR stack

Split one source PR into ordered draft layer PRs. Each merge layer merges alone on top of the layers below and leaves the base shippable. The source PR stays open as the terminal aggregate: base retargeted to the top layer, never merged. Never merge, mark ready, or force-push.

## Inputs and constraints

- **Input:** source PR URL. Optional: spec ref, toggle hint.
- **Tools:** before entering any worktree, *Run `github` skill: routes Stacks, Pull requests, open and link PRs.* *Run `git` skill: routes Branches, Commits, Worktrees, push.*
- **Scratch files** go in the session workspace, never in a worktree.
- **Source branch:** never rewrite it. Toggle wiring lands as new commits, fast-forward only.
- **Layers:** branches `<head>-NN-<slug>`. Never rewrite a layer after its PR opens; replan before. The aggregate keeps the source head branch and is no merge layer.

## Steps

1. **Snapshot.** Snapshot the PR with comments, then diff-split at the expected head (the manifest is the only source of real paths). Record the merge base.
2. **Analyze.** Treat commits and task refs as hints, not boundaries. Read the full diff and the source head code, glossary, relevant Concepts and ADRs. Find the existing toggle mechanism and default-off pattern; `none` when absent. Save the analysis.
3. **Plan layers.** Bottom first, per layer: `position`, `slug`, `title`, `paths`, `hunks` (file + hunk ids), `sourceCommits`, `dependsOn`, `mergeSafety` (`reason`, `toggle` or `none`, `enabledBy`), `verify` (build, test, toggle-off check).
   - **MUST** keep every layer safe to merge alone: build and tests pass, behavior unchanged or complete.
   - Order: scaffolding → contracts and producers → behavior behind the toggle → enablement only when the spec asks.
   - Tests and generated files travel with their code; a hunk may move to a different layer than its commit.
   - Fewest cohesive layers; merge trivial ones.
   - Incomplete user-visible behavior in a lower layer → toggle via the existing mechanism, default off, one per initiative; never invent a toggle framework. No mechanism → merge layers until each is safe.
   - One safe layer only → report it and stop without writes.

   Show the plan table `# | Layer | Paths | Toggle | Safe because` plus the chain diagram.

   ```text
   <base branch>
     <- #<PR number> <PR title>
     <- NEW <PR title>
     <- #634 <PR title>   (source PR, terminal aggregate)
   ```

4. **Toggle wiring.** Only when the plan adds toggles. In a worktree on the source head: add wiring, default off, plus a check that default-off equals pre-change behavior; run affected build and tests; commit; push fast-forward. Re-run step 1, remap the plan (wiring joins the layer that first exposes the behavior). Remove the worktree.
5. **Build layers.** Bottom first, owned worktree on a new branch from the previous tip (the merge base for layer 1). Take whole files from the source head, split hunks via `git apply`. Commit, run `verify`, push with upstream. Unsafe or failing → move hunks or merge with a neighbor, replan, rebuild from the first affected layer (max two replans, then merge the rest into one).
6. **Prove equivalence.** Tree equality (*Run `git` skill: route Branches, tree equality.*) of the top layer tip and the source head must pass. Otherwise stop, report exact paths, open no PRs.
7. **Open PRs.** Per layer, bottom first, as a draft on the layer below (or base). Body: summary, Merge safety, verification, `Stack: <k>/<n>`, source PR URL, last line `<!-- implement:aggregate SOURCE_PR_URL -->`. Require the source PR state and head unchanged, retarget its base to the top layer (Stacks tactic), link natively, read the chain back; it must end with the source PR and otherwise equal the plan. `linked: false` → warning; `problems` → stop.
8. **Mark the aggregate.** Upsert a source PR comment, marker `<!-- pr-stack:layers -->`: layer PRs bottom first, toggles, source PR is the terminal aggregate, never merged. Keep its draft state.
9. **Clean up and report.** Remove worktrees; keep branches and PRs. Report layers with PR URLs, toggles, verification, tree equality, link status, comment URL, replans.

## Output

Write `stack-handoff.json`; return its absolute path.

- `status`: `stacked` | `single-layer` | `blocked`
- `sourcePr`, `baseBranch`, `baseCommit`, `headCommit`
- `aggregatePosition`: terminal native-stack position; `null` for `single-layer`
- `layers[]`: merge layers, bottom first; each `position`, `branch`, `prNumber`, `prUrl`, `tip`, `toggle`, `verify`
- `toggles[]`: toggles added
- `linked`, `linkError`: native link result
- `aggregateCommentUrl`
- `blockers[]`: reasons; empty unless `blocked`

## Gotchas

- A forked chain or a bottom PR not targeting the base exits 2; fix the plan, never published branches.
- Layer PRs above the bottom and the aggregate show `draft-gated` checks until each layer is readied in turn.
