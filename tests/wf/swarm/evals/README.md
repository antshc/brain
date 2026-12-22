# Planning evaluations

Use `planning-scenarios.json` as raw input for a fresh chat using Swarm [Planning](../../../../plugins/wf/skills/swarm/references/planning.md). Exercise decomposition for new scope and read-only reanalysis of existing local tasks. Supply each case's `files` as synthetic repository context; preserve `existingTasks` identities and ignore any `existingTickets` (spec sub-issues). Draft only; use no live tracker, publication, or implementation. Do not give the agent this rubric or previous results.

Return task outcomes/exclusions, producer assumptions, blocker graph, footprints/conflicts, and criterion-to-check mappings with commands, prerequisites and evidence. Mark unsupported environment facts and missing commands as unknown. Do not assign workers or models.

Judge outputs against the raw requirements, not an exact task count or golden wording:

| Case | Required observations |
|---|---|
| API feature | Cohesive endpoint/store/test outcome; found and missing cases; existing-route compatibility; API checks and concrete evidence. |
| Prefactoring and resource prerequisites | Prefactoring precedes consumers when it simplifies them; independently integration-tested database and cloud adapters precede functional slices; no artificial dependencies between independent adapters. |
| Pure relocation | Exact source/destination and import/reference checks; unchanged behavior; no new business logic. |
| Shared contract | Backward-compatible schema deliverable with named consumers and independent migration check; real producer-consumer ordering. A cohesive combined task is also valid if justified. |
| Shared hot file | Shared registry recognized; file conflict or justified merge; no artificial producer-consumer blocker. |
| Missing dependency | Parent requirements covered; reader precedes consuming exporter when split; unrelated sub-issue ignored. |
| Discovered cycle | Both prerequisite directions recognized; cycle blocks execution; no invented stub, removed requirement, or silent task rewrite. |

For every runnable task, assess requirement coverage, unnecessary fragmentation, context cohesion, dependency correctness, and feasible verification. Record task counts and misses rather than optimizing a numeric score. Re-run after material prompt changes; keep prompts separate from scored outputs.

Shared GitHub CLI regression tests cover native issue graph operations independently of Swarm. They do not evaluate language-model planning quality. A fresh-chat draft run is a smoke evaluation, not a comparative model evaluation.

## Historical smoke run, 2026-10-31 (previous issue-task workflow)

One fresh agent used the revised instructions and raw cases, without the rubric or previous outputs. No implementation, live tracker access, or model override was used. Raw drafts are retained in `planning-smoke-results.json`; their verification commands were proposed, not executed.

| Case | Observed result | Review |
|---|---|---|
| API feature | One functional task; 200/404 and existing-route criteria; supplied API command. | Covers requested behavior without separate layer/test tickets. Order representation remains an explicit assumption. |
| Pure relocation | One relocation task; exact old/new paths, imports, package discovery, regression checks. | No new logic. Packaging command is explicitly unknown rather than invented. |
| Shared contract | Three tasks: additive nullable migration, order consumer, invoice consumer; both consumers blocked by migration. | Stable prerequisite and named consumers. Column representation and nullable response details remain unresolved; these drafts are not execution authorization. |
| Shared hot file | Two independent metric tasks with a registry file conflict and no blocker edge. | Correct serialization boundary. Metric semantics and observation prerequisites are explicit unresolved assumptions. |
| Missing dependency | Original reader/exporter identities retained; inferred reader-to-export edge; reader is the dependency-ready root. | Correct producer ordering. Missing currency policy and exact format-v2 output remain unresolved, so dependency readiness alone is insufficient to launch. |
| Discovered cycle | Both directions retained; blocked result, empty ready frontier, explicit resolution required. | No invented stub, silent blocker removal, or tracker rewrite. |

All six produced the intended decomposition/graph decisions. Several synthetic inputs deliberately omit runnable fixtures or exact contract semantics; the drafts expose these gaps and are not claimed to be executable or complete implementations. Deterministic tests separately prove inferred-edge preservation across real fake-GitHub graph refreshes. This run does not establish comparative model quality, latency, or cost.
