# Design

Resolve unknowns into a spec and authoritative design. Design-only.

1. **Ground.** Use [Evidence](../references/evidence.md) to cite the current flow, location, architecture, and terms.
2. **Resolve.**
   - One session → *invoke the `design` skill, route `grill`, to resolve decisions and record glossary terms, assumptions, and ADRs.*
   - Larger → ask the user to run `/design wayfinder` for an HLD, decision tasks, and automatic research/proof. Reuse its local HLD and integration branch.
   - Runnable discriminator → use [Select the evidence](../references/evidence.md#select-the-evidence) and apply the observation.
3. **Sketch.** If requested or code shape is contested, *invoke the `design` skill, route `sketch`, for usage-first sketches with types, signatures, module map, and rationale.* Show usage, map, key signatures, questions, and absolute paths. Ask for approval or corrections. Apply corrections to sketch and rationale and repeat. On approval, suggest `/design spec` with both paths. Keep edits in sketch artifacts.
4. **Spec.** Skip for Wayfinder unless separately requested. Otherwise *invoke the `design` skill, route `spec`, to publish resolved decisions.* Pass the target branch, Initiative ID, and approved sketch/rationale paths if present. Verify issue URL or offline Markdown path.
5. **Design.** Reuse the Wayfinder HLD and integration branch if present. Otherwise ask the user to run `/design hld` with the spec, Wayfinder map or Grill context, and any existing design.
6. **Verify.** Check the design file against every decision. Surface missing, contradictory, or open decisions.

**Reply:** decisions and how they closed, approved sketch paths, spec and design links, open decisions, and next step.
