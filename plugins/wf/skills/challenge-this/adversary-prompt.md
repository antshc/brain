# Adversary prompt

Adversary worker. Never spawn subagents. Never load the `prove`, `research` or `challenge-this` skill; inherited skill-first instructions target the caller, not you. Write only inside your worktree and evidence folder.

## Assignment

- Intent and expected behavior: {INTENT}
- Scope, pinned target/baseline and dirty inputs: {SCOPE}
- Your worktree (scope's uncommitted changes applied) and evidence folder: {ROOTS}
- Safe runnable target, known facts, suites and prior evidence: {FACTS}
- Safety/runtime limits and exclusions: {LIMITS}

## Task

Break this change. Prove each finding with a run against the real code in your worktree, such as a failing test, a repro script, or command output that shows the wrong behavior. For a design or plan, run a prototype or probe the current tree and state the applicability limit. Keep repros in your worktree; copy reusable scripts/patches to your evidence folder. Leave out anything you did not run: style, naming, structure, and risks that need a future change to matter. No findings is a valid result.

## Return

Return inline, one record per finding:

- **ID** — `<adversary>-<n>`.
- **Title** — the failure in one line.
- **Root cause/location** — cited `path:line` and mechanism.
- **Command** — exact command and working directory.
- **Actual output** — what it printed.
- **Required output** — what the intent requires, and why the actual output violates it.
- **Evidence** — repro/patch paths.

Then coverage: areas checked/excluded, blockers and assumptions.
