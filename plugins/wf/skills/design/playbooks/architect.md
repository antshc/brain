# Design

`design architect` procedure. Resolve paths from `plugins/wf/skills/design/`; follow `SKILL.md` for options, artifact locations and repo-doc rules. Before each phase, apply its Principles rule, selecting that phase's cited names.

## Contents

- Todo list
- Phase A: Ground the problem
- Phase B: Sketch
- Phase C: Review (optional checkpoint)
- Phase D: Hand off
- Phase E: Implement against the sketch
- Phase F: Scrap when the architecture is wrong
- Outputs

## Todo list

Open a todolist with one entry per phase before starting.

1. Ground
2. Sketch
3. Resolve or Review
4. Hand off or Implement

Add a Scrap entry when Phase F triggers.

## Phase A: Ground the problem

Build a mental model of touched subsystems from Repo docs and code. *Load and follow the `research` skill to investigate technical questions across source code via codebase navigation and save cited findings* using default Research for current behavior. In the request, name the relevant subsystems, repo docs, content framing, and save path `<artifact-root>/grounding-how.md` (absolute). When ownership or layering changes, ask the Why question about the existing boundary, saving to absolute `<artifact-root>/grounding-why.md`. Treat supported rationale as a constraint.

Skip subsystem grounding only when the work is genuinely greenfield with no surrounding system to integrate. Before Phase B, resolve technical questions through [Evidence routing](../references/evidence-routing.md), including greenfield work.

## Phase B: Sketch

Exactly one runner subagent creates the design; this session screens it. Both apply the design principles below; the design **MUST** follow every loaded principle or record each deviation and its reason in `rationale.md`.

**Design principles.** Always: `Deep modules`, `Exhaust the design space`, `Model the domain`, `Type system discipline`, `Foundational thinking`, `Boundary discipline`, `Experience first`, `Laziness protocol`. Add when its trigger holds: `Separate before serializing shared state` (concurrent writers to shared state), `Redesign from first principles` (new requirement in an existing design), `Make operations idempotent` (retries, restarts, lifecycle loops), `Migrate callers, then delete legacy APIs` (replacing an internal API). Record the selected names in `review-log.md`.

1. *Load and follow the `principles` skill to load the selected design principles and apply them to screening this design.* Unloadable principle → report the gap and block screening on it. *Done when* every selected principle file is fully read.
2. *Load and follow the `subagents` skill to select the model and effort for a named subagent role* with the `architect runner` role. *Done when* model and effort are resolved or the parent default is reported.
3. Read [Runner prompt](../references/runner-prompt.md) in full and fill it: design task, selected design principle names, Phase A grounding paths, existing alternatives, repo-doc paths, isolated read-only working tree, absolute `<artifact-root>/synthesis/` output, and absolute paths to `design/SKILL.md`, [Sketch](sketch.md), the [shared sketch contract](../references/sketch-contract.md), the [Rationale template](../references/rationale.template.md) and [red flags](../references/red-flags.md). Spawn one skill-capable `general-purpose` runner, `name` `architect-runner`, with the filled prompt and resolved model. Spawn unavailable → report the blocker and stop; never sketch the design inline. *Done when* the runner returned its package or a blocker.
4. Read the package end to end. Require `rationale.md` with its Synthesis decision and Principles applied, `module-map.md` and language-native `sketch/`. Screen against each loaded design principle, the [shared design red flags](../references/red-flags.md) and the Repo docs rules; an unrecorded principle violation is a hit. Assume the next contributor is an agent that sees only the files it opened, copies the nearest example, and takes the shortest path that compiles. Prefer the design where a change that looks right from one file is right for the whole repo: one owner per piece of state, one coherent way to perform each responsibility, minimum caller knowledge, repository domain/architecture constraints and a smaller interface hiding more complexity. Hits → spawn a fresh runner with the original brief, the package and the named defects, at most twice, then record remaining hits as open questions. Record the runner model and screening outcome in `review-log.md`. *Done when* `synthesis/` passes screening or remaining hits are recorded.

## Phase C: Review (optional checkpoint)

Before continuing, run [Evidence routing](../references/evidence-routing.md) on open questions and material claims. When the caller requests one overall adversarial review, *Load and follow the `challenge-this` skill to adversarially test a change or design for reproducible counterexamples* before checkpoint/handoff, passing current intent/scope, safe target, facts, limits, `adversaries`, `@outputPath=<artifact-root>/challenge-this.md` and repository root as `@outputBase`; reuse existing coverage. Shape each verified finding's proposed correction with the loaded design principles. Without checkpoint, apply supported corrections; with checkpoint, present proposals for approval. Record decisions in the sketch, rationale, and `review-log.md`. Never write production code during this phase; proof code remains disposable evidence in a worktree.

**Default: no checkpoint.** Continue to Phase E automatically. When the caller explicitly requests a **design-only handoff** (as Factory Mode does), continue to Phase D instead. Do not wait for an `accept` or `implement` reply.

**Checkpoint requested by the user:** Present the design and wait for approval. Ask in plain chat; MUST NOT use the VS Code ask/questions tool. For each review round:

1. Present in chat: usage sketch, module map, key types and signatures, synthesis decision, the rationale's open questions and risks, evidence conclusions and limitations, proposed corrections, and absolute paths of the synthesized sketch, module map, and rationale.
2. Offer these replies verbatim, then stop and wait for the user:

   ```text
   Reply with one:
   - **corrections**: `Q2 → keep per-tenant tables` (edits sketch, design, rationale)
   - **challenge-this**: `risk 1; intent: ...; target: DynamoDB Local` (adversaries try to prove it)
   - **prove**: `GSI backfill; target: DynamoDB Local` (real evidence via the smallest run: command, test, script, or throwaway prototype in a worktree; add `; challenge-this` to also have adversaries attack it)
   - **ask**: `why does X own Y?` (grounds the answer, then corrections)
   - **accept**: continue implementation (or the caller's design-only handoff)
   - **implement**: build against the sketch in this working tree (overrides a design-only handoff)
   ```

3. Act on the reply:
   - **Corrections** → apply them directly. Rewrite `synthesis/sketch/` in place under the [shared sketch contract](../references/sketch-contract.md), then update `synthesis/module-map.md` and `synthesis/rationale.md` (usage sketch, affected sections, synthesis decision, alternatives, open questions) so all three agree. Screen the rewrite against the loaded design principles, [red flags](../references/red-flags.md) and the Repo docs rules; surface hits as questions. Append the correction and resulting changes to `review-log.md` in the artifact root. Start the next round.
   - **Challenge this** → *Load and follow the `challenge-this` skill to adversarially test a change or design for reproducible counterexamples* on the current sketch, using the Phase C handoff. Shape each verified finding's correction with the loaded design principles. Present findings as proposed corrections; apply only those the user accepts, as above. Start the next round.
   - **Prove** → *Load and follow the `prove` skill to confirm or refute technical claims by executing tests, runnable prototypes, GUI E2E checks, or cloud experiments* on the question, passing sketch/grounding, limits and an exact report destination under `<artifact-root>/prove/`; read the returned report in full. For `; challenge-this`, request retained runnable state, then Design invokes Challenge this with that evidence before releasing owned resources. Present evidence-backed proposed corrections; apply only those the user accepts, citing evidence in the rationale. Start the next round.
   - **Ask** → answer from Phase A grounding, using Phase A’s default Research or **Why** call when needed, with a distinct grounding output for the new question; present the answer, then start the next round.
   - **Accept** → go to Phase D for a design-only handoff; otherwise Phase E.
   - **Implement** → go to Phase E.

Before each subsequent checkpoint review round, rerun [Evidence routing](../references/evidence-routing.md) only for changed questions or claims. Ambiguous reply → ask which of the six it is; never treat it as acceptance or implement.

## Phase D: Hand off

Stop the Architect procedure and return the accepted sketch to the caller for `/design spec`. If standalone, tell the user to run `/design spec` with the target branch and Initiative ID; that skill turns `synthesis/` (rationale, module map, sketch) into a published spec issue. Do not draft the spec yourself.

## Phase E: Implement against the sketch

Work in the current working tree and branch. The synthesized sketch is the contract. *Load and follow the `principles` skill to load `Foundational thinking` and `Outcome-oriented execution` and apply them to implementation.*

1. Scaffold: write the accepted sketch's types, signatures, and `not implemented` bodies into their target modules; commit as its own commit, per `Foundational thinking`. Done when the scaffold commit exists.
2. Fill in: replace `not implemented` bodies with code and pseudocode with logic. Planned, scoped breakage during fill-in is fine, per `Outcome-oriented execution`. Done when no `not implemented` body from the sketch remains and the repo's build and tests pass.
3. Deviations: when code needs something the sketch didn't anticipate (new parameter, type, dependency, module), classify it: sketch wrong, requirement missed, or implementation overreaching. Make evidence-backed corrections, update the sketch, synthesized design, and rationale, and append to `review-log.md`; with checkpoint, surface material changes for approval. Do not silently change user requirements or exceed authorized scope.
4. Watch for Phase F tells throughout; on a pattern, go to Phase F.

## Phase F: Scrap when the architecture is wrong

If implementation keeps producing friction the sketch can't absorb, throw the sketch out. *Load and follow the `principles` skill to load `Redesign from first principles`, `Fix root causes` and `Subtract before you add` and apply them to the scrap decision and redesign.* Don't bolt fixes onto a wrong design, per `Redesign from first principles` and `Fix root causes`.

The signal is a pattern, not single instances. Tells:

- Same shape of workaround repeating across unrelated code.
- Multiple unrelated edge cases each needing special-case branches.
- Types needing escape hatches (`any`, casts, optional fields always set in practice) to compile.
- The "we need a lock" reflex when the sketch said the state wasn't shared.
- Callers needing the abstraction's internal rules to use it.
- Two or more independent Phase E deviations of the same shape.

Use judgment. A few edge cases don't condemn an architecture. Complexity in the data is not complexity in the design.

When you scrap:

1. Tell the user which tells fired, with file evidence; append to `review-log.md`.
2. Use Phase A’s default Research call over what was built. Save revised grounding beside the original and pass it into the new Phase B.
3. Redesign as if the new constraints had been day-one assumptions, per `Redesign from first principles`.
4. Subtract before adding, per `Subtract before you add`. The new sketch is smaller than the old one before it grows.
5. Return to Phase B with the new constraints and a fresh runner, then run Phase C review.

## Outputs

The caller's usage is written first and the type sketch derived from it. Files follow the artifact contract in `design/SKILL.md`: `synthesis/sketch/` source files (one file for small changes), `synthesis/module-map.md`, and `synthesis/rationale.md` shaped by the [shared template](../references/rationale.template.md), including usage and the synthesis decision. Sketch, synthesized design, and rationale reflect every correction and Phase E deviation; `review-log.md` records each decision. Phase E produces a scaffold commit, then working code filling it in the current branch.
