# How

Route procedure for current-system research: frame → discover → trace → verify → explain → deliver. Spawns a `general-purpose` worker with role `how` for evidence; writes the explanation itself.

## Conditional resources

Read the shared explorer prompt and exactly one depth prompt in full. Load triggered resources only.

| Trigger | Resource |
|---|---|
| Every How run | `how/explorer-prompt.md` |
| Focused grounding or lookup | `how/quick.md` |
| Thorough inspection | `how/thorough.md`, `how/inspection.md` |
| Saved report, at Explain | `how/report.md` |
| Thorough behavior checks | `how/behavior.md` |
| Thorough cross-deployable flow | `how/flow.md` |
| Thorough data checks | `how/data.md` |

## Workflow

1. **Frame.** Start from the router's Frame: rephrased question, glossary terms, resolved targets, and Deployables/boundaries. Preserve the original question, targets/refs, framing, start, outcome, and requested destination. Infer a bounded interpretation when possible; state it so the requester can redirect. *Done when* the question and observable outcome are explicit.
2. **Select depth.** Explicit `quick` or `thorough` wins. Otherwise choose `quick` for a focused pass or `thorough` for cross-boundary, complex or explicit inspection. Quick uses one bounded pass per question and returns named gaps; never silently escalate. Thorough uses the remaining workflow and triggered lenses.
3. **Quick path.** For Quick, spawn `how` once with the filled shared prompt and Quick; return its evidence inline when requested, otherwise proceed to Explain and Present. Skip Thorough-only checks.
4. **Discover.** When topology or ownership is unknown, spawn `how` with a bounded discovery angle in the Explorer prompt and Thorough: deployables, functional slices, triggers, candidate paths, boundaries. A known narrow target combines discovery and tracing in one pass. *Done when* relevant owners and candidate paths are cited or unresolved.
5. **Plan evidence.** Select Behavior for a deployable's contribution, Flow for cross-deployable handoffs, Data for storage/ownership semantics, or focused checks for an isolated call. Mix only outcome-relevant checks into the same answer. Split independent angles only when useful; sequence dependent checks after discovery. *Done when* each angle has bounded scope, proof checks, and a `how` brief.
6. **Trace.** Fill the Explorer prompt with question, angle, targets/refs, depth, and applicable checks; pass it and Thorough as the `how` worker's task, asking for the Evidence return and preserving requested framing as report context. Spawn independent angles in one parallel batch. Follow executing paths, selected providers, data, failures, and handoffs; deepen into restored package implementation when decisive. *Done when* relevant branches have cited outcomes, justified stops, or named gaps.
7. **Verify.** Apply Inspection evidence and runtime checks. Reconcile conflicts; send material source gaps to a fresh `how` as bounded follow-ups with the exact question/check. When cloud semantics or live values determine the answer, obtain inline evidence by running the Web route for that part. If blocked, retain claim, consequence, blocker, and exact next check. *Done when* every deciding claim has evidence or an explicit limitation.
8. **Explain.** Inline lookup → return cited evidence and status without report synthesis. Saved report → apply How report to the evidence with any loaded lens's Presentation guidance (Thorough Flow across two or more deployables → `how/flow.md` Presentation) and the requested framing. Thorough material gaps return to Verify; Quick reports gaps. *Done when* the draft explains the mechanism without inventing evidence.
9. **Present.** Check the draft against How report checks and render every Mermaid block; Thorough gaps return to Verify; Quick reports gaps. Apply Delivery. *Done when* the report pointer is returned with its status.

## Evidence rules

Pass the router's Frame with every `how` task. The caller owns docs framing and scope. The `how` worker uses shared documentation and evidence rules plus the selected depth only. Repository evidence comes only from local checkouts; report missing checkouts/refs as blockers, without remote lookup, clone, or fetch. The router owns splitting; require neither multiple workers nor fixed models. Apply the stop rule for the selected search depth.

## Completion criteria

- Thorough: each in-scope trigger/branch reaches a cited outcome, a justified stopping boundary, or a gap with consequence and exact next check.
- Saved report: one explanation integrates deciding Behavior, Flow, Data, and provider findings; static possibilities remain distinct from runtime observations. Each explanation follows How report.

For Thorough, sweep the original question and requested branches against the evidence. Resolve omissions or report them explicitly; do not claim complete inspection with unaccounted scope.
