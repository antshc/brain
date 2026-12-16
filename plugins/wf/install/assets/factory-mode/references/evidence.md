# Evidence

## Select the evidence

- Behavior, code location, rationale, or read-only investigation → Research.
- Observable uncertainty reading cannot settle → run *Challenge this* with the deciding observation as criteria; apply the result.
- Competing designs → use the owning design loop or [Design playbook](../playbooks/design.md). Ask about preferences only if evidence cannot decide and the route permits it. Use the question tool with a recommended default.

## Challenge this

*Load and follow the `challenge-this` skill to try to break a change, design, or claim, one adversary per target in its own worktree, and keep only what a rerun reproduces.* Run it in this session. Pass:

- **Targets:** one per claim, risk, hypothesis, or design; each with an ID, explicit intent, and confirm/refute criteria. Merge targets sharing a mechanism first. At most 8 targets per batch; the rest go in the next batch.
- **Revision:** source checkout and pinned SHA, dirty inputs to replay, optional baseline ref. It creates and removes its own worktrees; create none for it.
- **Method:** optional adversary skills, each with route and purpose, e.g. `testing` route `Select` for claim proof; none → run the real code directly.
- **Limits:** allowed edits (proof artifacts only unless the caller says otherwise), safety limits, and every shared mutable resource (cloud account, stack, named resource) so targets touching it run serially.
- **Output:** `@outputPath`/`@outputBase` under the caller's run folder, default `<repo-root>/tmp/factory-mode-<task-slug>/challenge-this/`. No worktree retention unless the caller needs it.

Intent is always explicit; unclear intent → `inconclusive`, never ask the user. Read every report in full. Verdicts: `confirmed`, `refuted`, `inconclusive`, `blocked`. No findings means no counterexample within its Coverage, never approval; report Coverage with every result.

## Research

*Load and follow the `research` skill to save cited findings.* Follow its default routing, including How for current behavior/lookups, Why for rationale, and Web for outside evidence such as AWS/Azure.

Pass the original request verbatim and a separate grounded question naming the repo or external target, subsystem or symbol, exact unknown, and expected evidence. Preserve output and framing. Research owns sources, specialists, and delegation.

Name each report's absolute path and base. Honor the user's destination or use `<repo-root>/tmp/factory-mode-<task-slug>/research/<question-slug>.md`. Apply findings or report the evidence gap.
