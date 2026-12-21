# Deep module prototype

Compare radically different runnable interfaces for one module. Use Deep modules vocabulary and constraints.

## Frame

Write `problem.md`: module/question, real callers (`path:line`), contract constraints, classified dependencies, rough illustrative sketch (not a proposal). If addressing a reproduced failure, include original command/output and violated contract. Present framing, then proceed.

## Options

*Use `subagents` skill: select `reasoner` profile.* Spawn 3 `brainy` agents (4 with cross-seam dependencies) in parallel, each with its own `option-<n>/` and distinct design constraint:

- Minimal interface, 1–3 entry points, maximum leverage.
- Flexible interface for varied use cases.
- Optimize the common caller.
- Ports/adapters for cross-seam dependencies, when applicable.

Parallel unavailable → run briefs sequentially and report. Pass problem, source/coupling, dependencies, seam, absolute Deep modules and glossary paths, output folder and constraint. Workers use repository language; no nested agents or Prototype invocation.

Each option:

- `src/`: 2–3 real runnable caller usages first; interface/types, documented invariants, ordering and failures; minimal in-memory implementation/adapters.
- `rationale.md`: interface, hidden complexity, dependency strategy, trade-offs, run command and output.

Rerun each option; drop unreproduced results and replace duplicate shapes with materially different designs.

## Compare

Present options sequentially. Write `comparison.md` comparing depth, locality and seam placement with run evidence. For an original reproduced failure, rerun its command against the recommended option when safe. Recommend one or a justified hybrid; capture user's selection and reason, or pending choice.

**Done when:** distinct runnable options, individual rationales and comparison are reviewable; no production implementation.
