---
name: architect
description: >-
  Ground, sketch, review, and implement a code architecture with one isolated runner. Use for 'architect this', 'design the code shape', or a default-implementation design with an optional checkpoint.
---

# Architect

Ground requirements in repository docs, create one candidate code sketch, independently screen it, then implement it by default or hand the accepted package to Spec. Design owns sketch generation and internals; this skill owns orchestration, evidence, options, approval, retries, handoff, implementation and scrap.

## Follow skills

For every call below, load the named skill in full and its selected route. *Use `sharpen` skill: restate intent in the caller's words.* *Use `principles` skill: apply matching indexed principles.*

## Inputs and options

Require the task or story, repository root and original requirements. Accept target branch, Initiative ID, repository, optional `caller-auto` and one overall `challenge`.

- Spawn exactly one initial runner; no runner-count option.
- `checkpoint` is opt-in and explicit. Forward it through caller handoffs. Otherwise implement after review in this session.
- **design-only handoff** skips implementation and hands the accepted package to Design's `spec` route, preserving `caller-auto`.
- `architect sketch` is compatibility language for direct `design sketch`; prefer the direct Design route.

## Artifact and repository contract

Use `<repo-root>/tmp/design-<slug>/`, with a kebab-case task slug; never system `/tmp` or a session folder. Pass exact absolute paths across every skill boundary.

```text
<artifact-root>/
  task.md
  docs-index.md
  grounding-*.md
  research/
  synthesis/
    rationale.md
    module-map.md
    sketch/
  challenge-this.md
  review-log.md
```

`synthesis/` is the only accepted design handed to Spec. It contains language-native `sketch/` sources, `module-map.md`, and `rationale.md`; never hand off scratch or prototype options. Spec accepts a completed accepted package independently of its producer. Production code goes in the current working tree only when implementation is authorized.

Read present architecture, relevant ADRs, Concepts and glossary before code research. Record all loaded docs in `docs-index.md`; preserve their terms and boundaries; cite used Concepts, ADRs and services in the rationale.

## Workflow

Open one todo per phase: Ground, Sketch, Review, Implement or Spec handoff. Add Scrap when it triggers.

### Phase A: Ground

If available, *Use `coding` skill: index match, architectural practices during grounding.* Repository docs are the design basis; code research explains their implementation.

1. Read [Repo docs scan](references/repo-docs-scan.md) and run Initial mode. Pass the task, known touched paths, repository root, out-of-scope folders and its absolute path to one read-only `explore` subagent named `docs-explorer`. Spawn unavailable → run the scan in this session. Load every Always/relevant candidate once, append absolute constraints or citations to `docs-index.md`, and put conflicts and gaps in `review-log.md`.
2. Derive How scope from loaded components, layers and deployables. *Use `research` skill: investigate current behavior from codebase evidence.* Pass `docs-index.md`, one documented component list, and absolute `<artifact-root>/grounding-how.md`. Read the report; put each `contradicts docs` finding in `review-log.md`.
3. Resolve Why from ADRs, Concepts and architecture. If docs are silent, *Use `research` skill: explain the documented boundary's history.* Save `<artifact-root>/grounding-why.md`.
4. Follow docs over drifting code. If integration forces drift, cite both sides and record an open question.
5. After any user answer, run Delta mode in [Repo docs scan](references/repo-docs-scan.md); load only newly relevant docs.

Skip How and Why only for genuinely greenfield work with no surrounding system. Before Sketch, route unresolved technical questions and docs conflicts through [Evidence routing](references/evidence-routing.md).

### Phase B: Sketch

Exactly one runner subagent creates the design; this session independently screens it.

Load these design principles for shaping and screening: `Exhaust the design space`, `Model the domain`, `Type system discipline`, `Foundational thinking`, `Boundary discipline`, `Experience first`, `Laziness protocol`, `Reuse before reinventing`. Add: `Separate before serializing shared state` for concurrent writers; `Redesign from first principles` for a changed existing design; `Make operations idempotent` for retries/restarts/lifecycle loops; `Migrate callers, then delete legacy APIs` when replacing an internal API.

*Follow `principles` skill: selected design principles and `Screen design red flags`.* **Done when:** every selected principle is fully loaded. Record the names in `review-log.md`.

*Use `subagents` skill: select the `architect runner` role's model and effort.* Read [Runner prompt](references/runner-prompt.md), fill its caller-owned inputs, and spawn one skill-capable `general-purpose` runner named `architect-runner` in an isolated read-only working tree. Pass `docs-index.md`, all loaded-doc paths, grounding, caller design preferences and the exact assigned `synthesis/` path. Include the absolute installed Practices skill path when available and require independent loading. Spawn unavailable → stop and report the blocker; never sketch inline. *Run `design` skill: route `sketch`, Candidate context for the filled brief.* The runner writes only the exact assigned `synthesis/` path.

Read the returned package end to end. Require:

- consumer usage, types, signatures and language-native sketch sources;
- `module-map.md` with real repository-relative targets and docs basis;
- `rationale.md` with Docs basis, Synthesis decision and Principles applied;
- every proposed helper, abstraction, module, model, adapter or dependency compared with a compatible existing candidate, or the closest candidate and its semantic incompatibility.

Independently screen against loaded design principles, Screen design red flags, and every loaded-doc constraint. A missing citation, unrecorded violation or deviation, copied `contradicts docs` pattern, or module without documented placement is a hit. **Revise or reject the sketch when a red flag is found.** Hit → spawn a fresh runner with the original brief, package and named defects, at most twice; remaining hits become explicit open questions. Record model and screening outcome in `review-log.md`.

### Phase C: Review

Run [Evidence routing](references/evidence-routing.md) on open questions and material claims. On a caller's one overall adversarial review, *Use `challenge` skill: test the design for reproducible counterexamples.* Pass current intent/scope, safe target, facts, limits, `@outputPath=<artifact-root>/challenge-this.md`, and `@outputBase=<repo-root>`. Reuse existing coverage and challenge newly discovered material risks. Shape verified corrections with loaded design principles.

**Default: no checkpoint.** Apply supported corrections and continue to Phase D automatically. With a **design-only handoff**, show absolute paths to sketch, module map, rationale and challenge report after review, then run Spec handoff. Never production-edit in this phase; proof code stays disposable in a worktree.

**Checkpoint requested:** Present usage, module map, key types/signatures, synthesis decision, questions, risks, evidence conclusions/limits, proposed corrections and absolute package paths in chat. Offer exactly:

```text
Reply with one:
- **corrections**: `Q2 → keep per-tenant tables` (edits sketch, design, rationale)
- **challenge**: `risk 1; intent: ...; target: DynamoDB Local` (an adversary tries to break it)
- **ask**: `why does X own Y?` (grounds the answer, then corrections)
- **accept**: no corrections; continue to implementation in this working tree
- **handoff**: create the spec from this sketch instead of implementing
```

Stop for the reply. Corrections → Delta scan, then update `synthesis/sketch/`, module map and rationale to agree; *Follow `principles` skill: selected principles and `Screen design red flags`.* Screen the rewrite and loaded-doc constraints, log the correction, and start another round. Challenge → invoke Challenge, present verified corrections, apply only accepted ones, and loop. Ask → Delta scan and answer from docs/grounding/Research; loop. Accept → implement. Handoff → Spec handoff. Ambiguous reply → ask which option; never infer.

Rerun Evidence routing before later review rounds only for changed questions or claims.

### Spec handoff

Run on `handoff` or a caller's design-only handoff. *Run `design` skill: route `spec`, synthesize the accepted package.* Pass the complete accepted `synthesis/` package, original requirements, decisions, evidence conclusions and routing inputs. Preserve caller-supplied `caller-auto`; standalone retains Spec approval. Return the verified spec ref, URL and absolute artifact paths. Missing or incomplete artifacts block handoff. Never implement here.

### Phase D: Implement

Implement in this session, current working tree and branch; never delegate to `swarm` or implementation workers. The accepted sketch is the contract.

*Follow `principles` skill: `Foundational thinking`, `Outcome-oriented execution`.*

1. **Scaffold.** Write types, signatures and `not implemented` bodies into target modules; commit that scaffold separately.
2. **Fill in.** Replace sketch placeholders with logic; planned, scoped breakage is acceptable. Finish when no sketch placeholder remains and build/tests pass.
3. **Deviations.** Classify new parameters, types, dependencies or modules as sketch wrong, requirement missed, or implementation overreach. Update sketch, rationale and `review-log.md`; under checkpoint, surface material changes for approval.
4. Watch for Scrap signals.

### Phase E: Scrap

Scrap on a repeated pattern, not isolated friction: repeated workaround shapes, special-case branches, type escape hatches, unnecessary locking, callers learning internals, or two same-shape implementation deviations.

*Follow `principles` skill: `Redesign from first principles`, `Fix root causes`, `Subtract before you add`.*

1. Tell the user which signals fired with file evidence; log them.
2. Research what was built. Delta-scan using friction evidence; reuse loaded docs unless changed; save revised grounding beside the original.
3. Redesign with the new constraints as day-one assumptions; subtract before adding.
4. Return to Phase B with a fresh runner, then review.

## Output

Return the route outcome, exact absolute artifact paths, review/evidence status and verified spec ref when handed off. Implementation returns changed paths and verification. Blocked results name the phase, missing input or unreadable path, and preserved artifacts. **Done when:** the accepted package is implemented and verified, or the verified Spec handoff is returned with all exact artifact paths.
