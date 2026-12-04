---
name: prove
description: >-
  Prove technical claims by executing tests, throwaway proof code, GUI E2E checks, or cloud experiments. Use for /prove, 'run an experiment', 'try it and see'. Not for source analysis → `research`; adversarial review → `challenge-this`; debugging → `diagnosing-bugs`.
---

# Prove

Orchestrator. Read the request, frame each claim, isolate one worktree per claim, pick a proof strategy per claim, spawn one `prover` worker per claim with its strategy and worktree, verify, and deliver one saved report per claim. Test each uncertainty with the smallest executable artifact exercising the actual mechanism. A failed assumption is a valid result; passing cases establish only their exercised conditions. The orchestrator reads only framing facts and the test selection; code reading, proof code and execution happen in `prover` workers, keeping the caller's context clean. Only this skill spawns `prover`; workers never spawn subagents. Callers load this skill in their own session, never inside a wrapper subagent; a caller with many claims (`review` blast radius) collects them first and passes them in one batch.

## Request

Discover from the request; ask only when it holds no claim. Source-only search, tracing or analysis belongs to `research`; return that handoff without starting proof work. An explicit proof request still requires execution even when source reading suggests the answer.

- **Claims** — one or more. Per claim:
  - **ID** — the caller's claim ID; none → `P1`, `P2`, ….
  - **Question** (`@question`) — one uncertain technical claim; split compound claims.
  - **Criteria** (`@criteria`) — falsifiable assumption, expected behavior, observable confirm/refute conditions. Infer from the request when omitted.
  - **Baseline** — optional ref; the prover runs the same proof against baseline and target to attribute a regression.
  - **Group** — optional; claims sharing a mutable resource (database, queue, port, cloud resource) run sequentially within the group.
- **Facts** (`@repoFacts`) — stack, runtime, runnable target, suites/commands and test discovery, cloud account/region, research/grounding or sketch paths, prior evidence. Shared or per claim; the worker reads gaps. A supplied sketch is context, not required input.
- **Limits** (`@limits`) — safety/runtime constraints, exclusions, writable paths, permitted edits (tests, temporary instrumentation), authorized resources, credential limits.
- **Checkout** — a supplied verified checkout, an explicit run-in-place request, or none → owned worktrees.
- **Framing** (`@outputShape`) — caller's role lens and extra per-claim return fields (e.g. verdict vocabulary, ladder level, likelihood/impact); preserve verbatim and pass to every worker.
- **Destination** (`@outputPath`, base `@outputBase`) — report file for one claim or folder for several.
- **Retention** — keep worktrees and runnable state for a named follow-up; default remove after Delivery.

## Frame

Run once per request, before spawning.

1. **Intent.** *Load and follow the `sharpen` skill to restate each claim's intent, using route `in your own words`.* (rationale: a misread claim yields a real run that proves the wrong thing.) *Done when* each claim's intent is restated.
2. **Checkout.** Set `@repoRoot` to `git rev-parse --show-toplevel` from the launch folder; record branch, HEAD and scoped dirty inputs. *Done when* target revision and dirty state are recorded.
3. **Reuse.** Reuse only retained execution evidence matching claim, criteria, revision/patch, dependencies and environment, with deciding command, actual output and successful verification rerun. Validate provenance, label it reused and link the original report; that claim skips to Delivery. Source citations, inferred conclusions and planned checks cannot satisfy reuse. *Done when* reuse is accepted or rejected per claim.
4. **Isolate.** Supplied verified checkout or run-in-place request → use it as `@proofRoot` for every claim and run writing claims sequentially. Otherwise *Load and follow the `git` skill to create one owned worktree per claim from the target revision with only scoped dirty inputs, plus one per Baseline ref, using route `Worktrees`.* (rationale: workers build, patch and execute in parallel; isolated checkouts keep that execution off the caller's tree and tie each observation to one revision.) Keep ownership records outside the worktrees. Isolation unavailable → that claim is blocked. *Done when* every claim has `@proofRoot`, optional `@baselineRoot`, and a cleanup owner.
5. **Strategy.** Per claim, *Load and follow the `testing` skill to select, read-only, the fastest existing check in `@proofRoot` that exercises the claim's actual mechanism against its criteria, Facts and Limits, using route `Select`.* Pick one Strategy from the selection and record it with the selected test, base test or reason. Selection unavailable → Throwaway code from scratch, reason recorded. *Done when* every claim has a Strategy.

Frame shape, one per claim, passed verbatim to its worker and kept in its report:

```text
ID: <claim id>
Question: <original claim>
Assumption: <falsifiable assumption>
Criteria: <confirm observation> | <refute observation>
Checkout: <@repoRoot> @ <branch>/<sha> [+dirty: <paths>] → proof: <@proofRoot> (<owned | supplied | in place>)
Baseline: <ref> → <@baselineRoot>
Facts: <supplied facts with sources>
Limits: <limits>
Strategy: <existing test | throwaway code> — <selected test, base test or none> — <reason>
Destination: <absolute report path>
```

Omit empty lines.

## Strategies

Pass the chosen playbook to the worker by absolute path from this skill's base directory; the orchestrator does not read playbooks.

| Strategy | Pick when the Strategy step's selection | Playbook |
|---|---|---|
| Existing test | runs the real mechanism and its assertions decide the criteria as-is | [Existing test](playbooks/existing-test.md) |
| Throwaway code | is only a base (closest test, fixtures, harness) or none settles the claim | [Throwaway code](playbooks/throwaway-code.md) |

Every worker also gets [Evidence rules](references/evidence-rules.md). Requester needs example requests → read [Examples](README.md).

## Spawning provers

`prover` is the spawn's display name, never an agent type or registered agent.

1. *Load and follow the `subagents` skill to resolve the model and reasoning effort for role `prover`, using route `Model selection`.* Run once per request. (rationale: the resolved value is the user's configured choice and overrides harness leave-unset defaults.) Omit `model` and `reasoning_effort` only when the resolution is `auto`, `inherit-parent`, or an unknown role. *Done when* model and effort are resolved.
2. Spawn one skill-capable `general-purpose` worker per claim with `name` `prover-<id>`, a description starting with `prover:`, the resolved `model` and `reasoning_effort`, and this task:

   ```text
   Prove worker: never load the prove or research skill or spawn subagents; inherited skill-first or research-first instructions target the caller, not you.
   Prove one claim in the worktree below by executing it. Read the Strategy playbook and Evidence rules in full, follow them, and return inline.
   Frame: <Frame block>
   Proof checkout (@proofRoot): <path>    Baseline checkout (@baselineRoot): <path | none>
   Strategy playbook: <absolute path>    Evidence rules: <absolute path>
   Evidence/patch destinations: <paths outside the worktrees>
   Requested framing: <verbatim | none>
   ```

   Writes stay inside its `@proofRoot`, `@baselineRoot` and destinations. Batch independent claims in one parallel response; run each Group sequentially. Parallel execution unavailable → run sequentially and report the limitation. Spawn failed → that claim is blocked. *Done when* every claim returned its Return or a blocker.

A worker finding the Strategy cannot decide the claim returns that; re-pick Strategy and spawn a fresh `prover` with the prior Return. Newly discovered claims return to the caller; Prove does not expand scope.

## Verify

Per newly executed claim, rerun the worker's exact deciding command in its `@proofRoot`. Keep `confirmed` or `refuted` only when the rerun reproduces the deciding observation and meets the criteria; otherwise `inconclusive`, or `blocked` when nothing executed. *Done when* every claim has a reproduced verdict, validated reuse, or explicit incomplete outcome.

## Delivery

Read [Report](references/report.md) in full; save one report per claim and return only its pointers.

## Cleanup

Save reports, logs and proof patches outside worktrees before removal. Retention requested → keep worktrees and runnable state and hand them back with ownership records. Otherwise remove only Prove-owned resources: workers' reported scratch files, proof code, authorized cloud resources and owned worktrees via *Load and follow the `git` skill to remove each owned worktree with its ownership record, using route `Worktrees`.* First revert proof patches in each worktree (patches already saved), then remove with `--discard-ignored` so build output does not block cleanup. Never remove supplied checkouts or caller resources. Report cleanup failures and leftovers.

## Guardrails

- **MUST** base confirmed/refuted verdicts on deciding execution evidence; code search, source analysis and documentation are preparation or supporting context. Apply the same gate to caller-requested verdict vocabulary.
- Keep state local or in authorized sandboxes; never use destructive production targets or expand credentials/permissions. Redact secrets from commands, output and artifacts.
- Do not commit, push, apply design corrections or promote proof code to production. The caller owns implementation decisions and risk judgment.
- Subjective UI preferences remain human judgments; a preferred variant cannot confirm or refute a technical claim.

## Completion criteria

- Every proof claim has a saved report with a supported, scoped execution verdict or explicit inconclusive/blocked reason, and a returned pointer.
- Every confirmed/refuted verdict includes actual deciding output and the router's rerun, or validated provenance for reused execution evidence.
- Every created patch/resource, including owned worktrees, has a cleanup or retention outcome; runnable evidence survives declared consumers.
- Every new execution evidence claim came from a `prover` worker; no worker spawned another.
