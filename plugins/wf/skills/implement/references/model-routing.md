# Implementer model routing

Every task uses `mai-code-2` with **high** reasoning. Verify runtime support for this pair before any agent launch and pass it to the planner as the candidate for every task. Before each implementer launch, require `tickets[].implementer` to equal `mai-code-2`/high and preserve it for rework. Missing, malformed, or unavailable selection → stop and report. Capability-mismatch evidence → [Targeted replanning](./replanning.md); never substitute another model or change a running agent.

Record every attempt's actual model/effort, selection or replacement reason, rework, and validation outcome in `RUN_DIR/model-outcomes.json`; record time/cost only when observed.
