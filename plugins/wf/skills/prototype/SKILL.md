---
name: prototype
description: >-
  Build runnable artifacts to answer design and feasibility questions: logic drivers, interface options, UI variants, cloud experiments or scoped risk verification. Use for /prototype, 'prototype this', 'compare interface options', 'show me UI variants', 'verify a risk'. Adversarial review → `challenge`; source analysis → `research`.
---

# Prototype

A prototype is **throwaway code that answers a question**. The question decides the shape.

## Pick a branch

Identify which question is being answered, using the user's prompt, the surrounding code, or by asking if the user is around. Read only the selected playbook in full before acting.

- **"Does this logic / state model feel right?"** → [Logic](playbooks/logic.md), route `logic`. A single shareable HTML file (free-play buttons plus tabbed guided walkthroughs) that pushes the state machine through cases that are hard to reason about on paper, and that a non-developer can drive.
- **"What should this module's interface be?"** → [Code](playbooks/code.md), route `code`. Several radically different runnable interface options for a deep module, built in parallel by subagents, compared by depth, locality and seam placement. Read [Deep modules](references/deep-modules.md) in full first; only this branch uses it.
- **"What should this look like?"** → [UI](playbooks/ui.md), route `ui`. Several radically different UI variations on a single existing route, built in parallel by subagents, switchable via a URL search param and a floating bottom bar.
- **"How should our code drive this AWS or Azure interface?"** → [Cloud](playbooks/cloud.md), route `cloud`. An existing integration cloud test driven further, or a throwaway console app on isolated test resources.
- **"Can this scoped risk or mitigation be reproduced?"** → [Verify](playbooks/verify.md), route `verify`. Run existing tests or a minimal probe; retain independently reproduced observations and limits.

The branches produce very different artifacts, so getting this wrong wastes the whole prototype. If the question is genuinely ambiguous and the user isn't reachable, default to whichever branch better matches the surrounding code (a backend module → logic or code; a page or component → UI; a cloud SDK call → cloud) and state the assumption at the top of the prototype. Replies to a pending prototype continue its branch. Example requests: [Examples](README.md).

Before building, *Use `principles` skill: load `Design it twice` for Code and UI, and `Prove it works` for every branch, and apply them.*

## Rules that apply to all branches

1. **Throwaway from day one, and clearly marked as such.** Locate the prototype code close to where it will actually be used (next to the module or page it's prototyping for) so context is obvious, but name it so a casual reader can see it's a prototype, not production. For throwaway UI routes, obey whatever routing convention the project already uses; don't invent a new top-level structure. Work in a caller-supplied worktree; otherwise *Use `git` skill: create one owned worktree from the current revision, using route `Worktrees`.* (because it keeps the main working tree clean.)
2. **Trivial to run.** A UI prototype starts from one command in the project's task runner: `pnpm <name>`, `python <path>`, `dotnet run --project <dir>`, etc. A logic demo is a single HTML file the user double-clicks. Either way, no thinking required to start it.
3. **No persistence by default.** State lives in memory. Persistence is the thing the prototype is *checking*, not something it should depend on. If the question explicitly involves a database or cloud resource, hit a scratch DB, local file or tagged test resource with a clear "PROTOTYPE, wipe me" name.
4. **Skip the polish.** No test suites, error handling beyond runnable scope or abstractions. Verify may use existing tests or focused probes. The point is to learn something fast.
5. **Surface the state.** After every action (logic, code, cloud) or on every variant switch (UI), print or render the full relevant state so the user can see what changed.
6. **Run it before handing over.** Execute the prototype yourself and capture output or screenshots; an unrun prototype is not done. Run blocked → report the blocker and the exact command.
7. **Capture it when done.** Fold any validated decision into the real code only on a separate request, then capture the prototype itself as a **primary source**: commit it to a throwaway branch, out of main, and leave a context pointer to that branch on the implementation issue. Capture the answer too (the verdict and the question it settled) in the issue or a commit. The main branch keeps only the validated decision. A caller that owns the worktree (Wayfinder) owns commits and merges instead.

## Completion criteria

- The prototype states its question and run command at the top, and was executed with captured output.
- Code and UI show structurally different options and an opinionated recommendation; the user's pick, not the recommendation, is recorded as the answer.
- Nothing landed on main; every owned worktree, branch and cloud resource has a cleanup or retention outcome.
