# Code-sketch contract

Canonical code-shape instructions for `design sketch`, Wayfinder and Candidate context. Standalone, Wayfinder and Candidate use this same procedure.

## Output contract

- Write a README-style consumer usage first, with two or three realistic call sites showing imports, calls, and results. Reconcile types to the usage, never the opposite. Unable to write credible usage → open question.
- Write real source files under the assigned `sketch/`, in the touched modules' primary language (or the task's language for greenfield). Never place all code in one Markdown file.
- Small changes use one source file; larger ones use a file per module or concern. `module-map.md` names each new, modified, or deleted real repo-relative target path, mapped to its sketch file, responsibility, owned state, public surface, and docs basis: the documented component, layer or rule (`path:line`) that places it there, or `undocumented` with the decision recorded in the rationale's Docs basis.
- Every public type/function has a doc comment describing intent and invariants. Bodies raise the language's idiomatic `not implemented` error. Pseudocode comments describe tricky logic only; no working production code.
- Use [Rationale template](rationale.template.md) for `rationale.md`: problem, docs basis, usage, shape, tradeoffs, whole-shape alternatives, open questions, next step. Candidate context additionally records its synthesis decision and selected-principles application; standalone outputs omit that section.
- *Follow `principles` skill: `Screen design red flags`.* Revise every hit or record an unresolved question.

## Discipline

Apply the shared Principles rule from Design before shaping code. Reject at least one concrete whole-shape alternative, judged by interface depth.

Local sketch checks (not indexed principles):

- **One source of truth:** derive rather than synchronize duplicated state or lists.
- **Agent reader:** a future agent reads few files and copies the nearest example. Make the locally obvious change safe for the whole repository; hide internals and provide one supported operation path.

## Acceptance

- Every usage call site resolves against the types and signatures.
- A reader traces input to output through signatures without executable bodies.
- Rationale has no unfilled placeholders; all red flags were screened.
- No production code was changed by the sketch procedure.
