# GitHub

The orchestrator loads this file in step 1. Chore reads it only for *Fetch PR diff*; *GitHub operations* applies to the orchestrator and planner.

## GitHub operations

Before the first GitHub call, *invoke the `github` skill, tactic `Specs and issues`, for spec, issue, and graph mechanics.* Before changing into a worktree, resolve `GH_TOOL` = `python3 <installed github skill directory>/scripts/github.py` and `GIT_TOOL` = `python3 <installed git skill directory>/scripts/git.py`. Only the orchestrator and planner call `GH_TOOL`. JSON on stdout; exit `0` ok · `1` tool failure · `2` invalid input/routing · `3` read-back problems. Non-zero → report the error and stop dependent work.

| Intent | Command |
|---|---|
| Validate an existing spec or resolved plan; add `--pin-base --integration-branch H` once on a new run to fetch the exact `BASE_COMMIT` | `GH_TOOL spec preflight --spec REF --mode MODE` or `GH_TOOL spec preflight --source-repository R --base-branch B --initiative-id I --mode MODE` |
| Read spec, tasks, comments, blockers, artifacts | `GH_TOOL graph read --spec REF --out RUN_DIR` |

Every other command lives with its procedure: *Effective graph* (frontier), breakdown.md (spec creation, task writes), publication.md (checkpoint, evidence, closure, PR, handoff), *Fetch PR diff* (diff split). `REF…` = one or more space-separated values after one flag (`--done A B`); repeating the flag also works.

- **Routing:** tracker repository = the spec's. Source repository = exactly one `repo:target:` label; base = exactly one `repo:base:` label; `INITIATIVE_ID` = spec title prefix before the first `:`. Missing or conflicting routing → resolve explicitly before writes (`--source-repository`/`--base-branch` only for a user-confirmed older unlabeled spec).
- **Reads:** empty or 404 reads are failures, never an empty graph. Use text relationships only when native sub-issues/blockers are confirmed unavailable; report that mode.
- **Run-local map:** task identity, owner, blockers, status, planner-selected implementer model/effort, integrated commit, validation evidence; the integration worktree/branch once and, in parallel mode, each task's. Keep tracker state separate from Git evidence.
- **Body files** live outside the repository; remove only those this run created.

## Fetch PR diff

Split the current PR diff into per-file diffs for the chore subagent. Run fresh before each launch; the diff changes after every push.

### Fetch the diff per file

*Invoke the `github` skill, tactic `Pull requests` (Chore acquisition), to snapshot and split the PR diff.* Read `GH_TOOL pr snapshot REF` immediately before acquisition; bind HEAD and BASE to the returned SHAs.

```bash
GH_TOOL pr diff-split --pr "{{pullRequestUrl}}" --expected HEAD --base BASE
```

It writes to a fresh temp directory outside `HARNESS_ROOT`, `SOURCE_ROOT`, and `WORKTREE_PATH` (the worktree must stay clean for subagent commits) and prints JSON `{"diff_dir", "manifest", "files"}`. Non-zero exit (provider diff failure, empty diff) → stop that phase and report; never run the subagent without a diff.

### Return to caller

- `@diffDir` — `diff_dir`; pass it as `{{diffDir}}`.
- `@diffDir/_manifest.tsv` — `REAL_PATH<TAB>SANITIZED_FILENAME`; the only source of real repo-relative paths. Never reconstruct a path from a diff filename.
- Remove `@diffDir` after the subagent returns.
