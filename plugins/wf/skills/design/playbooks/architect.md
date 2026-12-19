# Design

`design architect` procedure. Resolve paths from `plugins/wf/skills/design/`; follow `SKILL.md` for options, artifact locations and repo-doc rules. Before each phase, apply its Principles rule, selecting that phase's cited names.

## Contents

- Todo list
- Phase A: Ground the problem
- Phase B: Sketch
- Phase C: Review (optional checkpoint)
- Spec handoff
- Phase D: Implement against the sketch
- Phase E: Scrap when the architecture is wrong
- Outputs

## Todo list

Open a todolist with one entry per phase before starting.

1. Ground
2. Sketch
3. Resolve or Review
4. Implement or Spec handoff

Add a Scrap entry when Phase E triggers.

## Phase A: Ground the problem

If installed, *Use `practices` skill: apply architectural practices during grounding*; re-evaluate selection as scope changes. If absent, continue with repository docs.

Repo docs are the design basis; code research fills in how the documented architecture is realized. Build the mental model from docs first, then code.

1. **Docs.** Read [Repo docs scan](../references/repo-docs-scan.md) in full and follow it in Initial mode. Spawn one `explore` subagent, `name` `docs-explorer`, to find candidate docs (architecture, glossary, deployment, contributor rules, relevant ADRs, Concepts, services under `docs/building-blocks/`, subsystem docs); pass the task, known touched paths, repository root, out-of-scope folders from repository instructions and the absolute path of `repo-docs-scan.md`. Spawn unavailable → find in this session. Load the returned Always and relevant docs in this session once and write absolute `<artifact-root>/docs-index.md`. The index lists what is already in context; never reload an indexed doc, open a cited source `path:line` only to check a specific constraint. Runs for greenfield work too. *Done when* `docs-index.md` has a row with a status for every candidate and conflicts and gaps are in `review-log.md`.
2. **How.** Derive the research scope from the loaded docs: the documented components, layers and deployables the task touches, named with glossary terms. *Load and follow the `research` skill to investigate technical questions across source code via codebase navigation and save cited findings* using default Research for current behavior. In the request, pass the absolute `docs-index.md` path; list each documented component to trace with its documented responsibility, boundaries and deployment constraints; require findings organized per documented component, each marked `matches docs`, `contradicts docs` (cite both sides) or `undocumented`; save path absolute `<artifact-root>/grounding-how.md`. *Done when* the report is read and each `contradicts docs` finding is appended to open questions in `review-log.md`.
3. **Why.** When ownership or layering changes, answer the Why question about the existing boundary from the loaded ADRs, Concepts and architecture docs first. Docs silent → ask Research the Why question, saving to absolute `<artifact-root>/grounding-why.md`. Treat documented or supported rationale as a constraint.

**Docs vs code drift.** The design follows the documented architecture, not drifting code: never copy a `contradicts docs` pattern into the sketch. Drift the task cannot avoid (the design must integrate with it) → follow code, cite both sides, and record an open question.

**After user answers.** Each time the user answers a question (checkpoint corrections or ask replies, an answered evidence-routing question), run the Repo docs scan's Delta scan: `explore` returns only docs absent from `docs-index.md` that the answer brings in scope (new Concepts, ADRs, services), load those, append index rows and apply their constraints. Never reload indexed docs.

Skip How and Why only when the work is genuinely greenfield with no surrounding system to integrate. Before Phase B, resolve technical questions and docs conflicts through [Evidence routing](../references/evidence-routing.md), including greenfield work.

## Phase B: Sketch

Exactly one runner subagent creates the design; this session screens it. Both apply the design principles below; the design **MUST** follow every loaded principle or record each deviation and its reason in `rationale.md`. The design **MUST** be derived from the docs listed `loaded` in `docs-index.md`: every module, type and seam is placed in a documented component and layer, named with glossary terms, fits a documented deployable and reuses applicable Concepts, ADR decisions and services. Elements without a documented home are explicit decisions in the rationale's Docs basis. The rationale **MUST** reference each Concept, ADR and service doc the design used.

**Design principles.** Always: `Exhaust the design space`, `Model the domain`, `Type system discipline`, `Foundational thinking`, `Boundary discipline`, `Experience first`, `Laziness protocol`, `Reuse before reinventing`. Add when its trigger holds: `Separate before serializing shared state` (concurrent writers to shared state), `Redesign from first principles` (new requirement in an existing design), `Make operations idempotent` (retries, restarts, lifecycle loops), `Migrate callers, then delete legacy APIs` (replacing an internal API). Record the selected names in `review-log.md`.

1. *Load and follow the `principles` skill to load the selected design principles and apply them to screening this design.* Unloadable principle → report the gap and block screening on it. *Done when* every selected principle file is fully read.
2. *Load and follow the `subagents` skill to select the model and effort for a named subagent role* with the `architect runner` role. *Done when* model and effort are resolved or the parent default is reported.
3. Read [Runner prompt](../references/runner-prompt.md) in full and fill it: design task, selected design principle names, Phase A grounding paths including `docs-index.md`, existing alternatives, the paths `docs-index.md` marks `loaded`, isolated read-only working tree, absolute `<artifact-root>/synthesis/` output, and absolute paths to `design/SKILL.md`, [Sketch](sketch.md), the [shared sketch contract](../references/sketch-contract.md), the [Rationale template](../references/rationale.template.md) and [red flags](../references/red-flags.md). Include the absolute installed practices skill path when available and require the runner to load and follow it independently. Screen the package and subsequent corrections against applicable architectural practices. Spawn one skill-capable `general-purpose` runner, `name` `architect-runner`, with the filled prompt and resolved model. Spawn unavailable → report the blocker and stop; never sketch the design inline. *Done when* the runner returned its package or a blocker.
4. Read the package end to end. Require `rationale.md` with its Docs basis (naming every Concept, ADR and service doc used by path and title), Synthesis decision and Principles applied, `module-map.md` with a docs basis per entry, and language-native `sketch/`. For every proposed helper, abstraction, module, model, adapter or dependency, require a compatible existing candidate or the closest candidate and its semantic incompatibility. Screen against each loaded design principle, the [shared design red flags](../references/red-flags.md) and every constraint in the docs `docs-index.md` marks `loaded`; an unrecorded principle violation, docs-constraint deviation, copied `contradicts docs` pattern, module-map entry without docs basis or used Concept, ADR or service missing from the Docs basis is a hit. Names must use glossary terms; seams must respect documented boundaries and deployables. Assume the next contributor is an agent that sees only the files it opened, copies the nearest example, and takes the shortest path that compiles. Prefer the design where a change that looks right from one file is right for the whole repo: one owner per piece of state, one coherent way to perform each responsibility, minimum caller knowledge, repository domain/architecture constraints and a smaller interface hiding more complexity. Hits → spawn a fresh runner with the original brief, the package and the named defects, at most twice, then record remaining hits as open questions. Record the runner model and screening outcome in `review-log.md`. *Done when* `synthesis/` passes screening or remaining hits are recorded.

## Phase C: Review (optional checkpoint)

Before continuing, run [Evidence routing](../references/evidence-routing.md) on open questions and material claims. When the caller requests one overall adversarial review, *Load and follow the `challenge` skill to adversarially test a change or design for reproducible counterexamples* before checkpoint/handoff, passing current intent/scope, safe target, facts, limits, `@outputPath=<artifact-root>/challenge-this.md` and repository root as `@outputBase`; reuse existing coverage. Shape each verified finding's proposed correction with the loaded design principles. Without checkpoint, apply supported corrections; with checkpoint, present proposals for approval. Record decisions in the sketch, rationale, and `review-log.md`. Challenge newly discovered material risks. For a design-only handoff, show absolute paths to the sketch, module map, rationale, and challenge report after review and before any checkpoint, including when no checkpoint is requested. Never write production code during this phase; proof code remains disposable evidence in a worktree.

**Default: no checkpoint.** Continue to Phase D automatically. When the caller explicitly requests a **design-only handoff** (as Factory Mode does), run *Spec handoff* instead. Do not wait for an `accept` or `handoff` reply.

**Checkpoint requested by the user:** Present the design and wait for approval. Ask in plain chat; MUST NOT use the VS Code ask/questions tool. For each review round:

1. Present in chat: usage sketch, module map, key types and signatures, synthesis decision, the rationale's open questions and risks, evidence conclusions and limitations, proposed corrections, and absolute paths of the synthesized sketch, module map, and rationale.
2. Offer these replies verbatim, then stop and wait for the user:

   ```text
   Reply with one:
   - **corrections**: `Q2 → keep per-tenant tables` (edits sketch, design, rationale)
   - **challenge**: `risk 1; intent: ...; target: DynamoDB Local` (an adversary tries to break it)
   - **ask**: `why does X own Y?` (grounds the answer, then corrections)
   - **accept**: no corrections; continue to implementation in this working tree
   - **handoff**: create the spec from this sketch instead of implementing
   ```

3. Act on the reply:
   - **Corrections** → run the Delta scan from Phase A (*After user answers*) on the correction text, then apply it directly. Rewrite `synthesis/sketch/` in place under the [shared sketch contract](../references/sketch-contract.md), then update `synthesis/module-map.md` and `synthesis/rationale.md` (usage sketch, affected sections, Docs basis references for any newly loaded Concept, ADR or service, synthesis decision, alternatives, open questions) so all three agree. Screen the rewrite against the loaded design principles, [red flags](../references/red-flags.md) and the constraints of the docs `docs-index.md` marks `loaded`; surface hits as questions. Append the correction and resulting changes to `review-log.md` in the artifact root. Start the next round.
   - **Challenge** → *Load and follow the `challenge` skill to adversarially test a change or design for reproducible counterexamples* on the current sketch, using the Phase C handoff. Shape each verified finding's correction with the loaded design principles. Present findings as proposed corrections; apply only those the user accepts, as above. Start the next round.
   - **Ask** → run the Delta scan on the question, answer from the loaded docs and Phase A grounding, using Phase A’s default Research or **Why** call when needed, with a distinct grounding output for the new question; present the answer, then start the next round.
   - **Accept** → go to Phase D.
   - **Handoff** → run *Spec handoff*.

Before each subsequent checkpoint review round, rerun [Evidence routing](../references/evidence-routing.md) only for changed questions or claims. Ambiguous reply → ask which of the five it is; never treat it as accept or handoff.

## Spec handoff

Run on a **handoff** reply or a caller's design-only handoff, after review. *Load and follow the `design` skill to synthesize a spec from an accepted sketch, using route `spec`* with the complete accepted `synthesis/` package, original requirements, resolved decisions, evidence conclusions and routing inputs (target branch, Initiative ID, repository). Pass the caller's `caller-auto` when supplied; standalone keeps Spec's approval gate. Spec bundles and attaches the sketch artifacts. Show and return the verified spec ref, URL and absolute artifact paths. Never implement code here. Missing or incomplete artifacts block handoff.

## Phase D: Implement against the sketch

Implement in this session, in the current working tree and branch; never delegate to `swarm` or implementation workers. The synthesized sketch is the contract. *Load and follow the `principles` skill to load `Foundational thinking` and `Outcome-oriented execution` and apply them to implementation.*

1. Scaffold: write the accepted sketch's types, signatures, and `not implemented` bodies into their target modules; commit as its own commit, per `Foundational thinking`. Done when the scaffold commit exists.
2. Fill in: replace `not implemented` bodies with code and pseudocode with logic. Planned, scoped breakage during fill-in is fine, per `Outcome-oriented execution`. Done when no `not implemented` body from the sketch remains and the repo's build and tests pass.
3. Deviations: when code needs something the sketch didn't anticipate (new parameter, type, dependency, module), classify it: sketch wrong, requirement missed, or implementation overreaching. Make evidence-backed corrections, update the sketch, synthesized design, and rationale, and append to `review-log.md`; with checkpoint, surface material changes for approval. Do not silently change user requirements or exceed authorized scope.
4. Watch for Phase E tells throughout; on a pattern, go to Phase E: a gap the sketch cannot absorb means re-sketching, not patching.

## Phase E: Scrap when the architecture is wrong

If implementation keeps producing friction the sketch can't absorb, throw the sketch out. *Load and follow the `principles` skill to load `Redesign from first principles`, `Fix root causes` and `Subtract before you add` and apply them to the scrap decision and redesign.* Don't bolt fixes onto a wrong design, per `Redesign from first principles` and `Fix root causes`.

The signal is a pattern, not single instances. Tells:

- Same shape of workaround repeating across unrelated code.
- Multiple unrelated edge cases each needing special-case branches.
- Types needing escape hatches (`any`, casts, optional fields always set in practice) to compile.
- The "we need a lock" reflex when the sketch said the state wasn't shared.
- Callers needing the abstraction's internal rules to use it.
- Two or more independent Phase D deviations of the same shape.

Use judgment. A few edge cases don't condemn an architecture. Complexity in the data is not complexity in the design.

When you scrap:

1. Tell the user which tells fired, with file evidence; append to `review-log.md`.
2. Use Phase A’s default Research call over what was built. Run the Repo docs scan's Delta scan with the friction evidence; reuse every `loaded` doc in `docs-index.md` unless it changed since Phase A (reload only that doc), adding rows only for new docs. Save revised grounding beside the original and pass it into the new Phase B.
3. Redesign as if the new constraints had been day-one assumptions, per `Redesign from first principles`.
4. Subtract before adding, per `Subtract before you add`. The new sketch is smaller than the old one before it grows.
5. Return to Phase B with the new constraints and a fresh runner, then run Phase C review.

## Outputs

The caller's usage is written first and the type sketch derived from it. Files follow the artifact contract in `design/SKILL.md`: `synthesis/sketch/` source files (one file for small changes), `synthesis/module-map.md`, and `synthesis/rationale.md` shaped by the [shared template](../references/rationale.template.md), including usage and the synthesis decision. Sketch, synthesized design, and rationale reflect every correction and Phase D deviation; `review-log.md` records each decision. Phase D produces a scaffold commit, then working code filling it in the current branch.
