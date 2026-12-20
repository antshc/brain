# Risk verification

Record precise material risks and their criteria/evidence against stable IDs. Name trigger, failure and impact; do not invent unrelated hypothetical risks. Return unresolved discovery to the caller. Preserve HLD Open Questions as user presentation content; no agent risks there.

## Select the strategy

Choose the cheapest sufficient evidence for the actual failure boundary; record why it is sufficient. Reuse verified execution evidence only for matching claim, revision, dependencies and environment.

| Risk uncertainty | Action |
|---|---|
| Behavior or mitigation claims, unknowns, design blind spots, interacting assumptions, or ways a mitigation could fail | *Use `challenge` skill: adversarially test a design and report reproducible counterexamples*. Supply scoped design/mitigation, intent, pinned target/baseline, runnable boundary, prior evidence, limits, exact output path/base and retention/cleanup ownership. |
| Missing facts needed to frame a runnable claim | *Use `research` skill: investigate technical questions and return cited findings* first; label source-based/inferred conclusions, not observed proof. |
| No safe runnable target, access, prerequisite or human decision | Keep risk unresolved; state the exact blocker and next check/decision owner. Continue independent risks. |

Read the selected skill body, applicable procedure and required resources fully before execution; let it own method selection, worker dispatch and independent reproduction. Run it in the caller's session; do not wrap it in a subagent. Prefer existing tests/commands over new probes; a faster mock or simulation is sufficient only if it exercises the risk's actual mechanism. Reuse unchanged evidence rather than repeating runs.

## Execute and reconcile

1. Frame risk and mitigation separately: risk failure condition, proposed mitigation, deciding observation and limits. Use the selection table. Challenge is supporting verification of a scoped risk or whole document. Record `verificationMethod=challenge-this` with the result. Standalone HLD performs this bounded verification before final synthesis. Done when each material risk has a selected method or precise blocker.
2. Retain reports/logs/patches at exact caller-owned destinations. Default report convention: `docs/prototype/<initiative-slug>/<risk-slug>/`. Isolate code changes or tests in an owned checkout; honor caller-provided artifact destinations, retention and cleanup ownership. Use revision/attempt-specific report names when another run could overwrite earlier risk/mitigation evidence. Keep report and rerun prerequisites through all verification consumers; standalone HLD preserves final artifacts outside disposable checkouts before cleanup. Done when independent reproduction is recorded or explicitly blocked.
3. Use only verified, eligible evidence; exclude pending approval-gated findings from conclusions. Use eligible reproduced findings to propose/adjust the mitigation in the living document; evidence skills do not implement fixes. A demonstrated failure confirms the risk, not its mitigation. Where a candidate mitigation is executable, verify it separately against the original failure case and state both target identities. Newly changed assumptions invalidate only affected evidence. Production implementation, human trade-off acceptance and existing diagram approval gates retain their authorization rules. Done when the mitigation's supported scope and unverified parts are explicit.
4. Return the outcome using Outcome rendering below; link retained local evidence rather than copying reports. Keep reproduced-but-unmitigated, partial, blocked or conflicting results explicit with their limits and next action. `No verified findings` or a passing scoped check never proves universal safety. Record user acceptance of residual risk only when explicitly given. Done when every risk has a supported outcome or precise reason unproved.

## Outcome rendering

Keep the owning entry compact; detailed commands, output and reproduction live in the linked local report. Every risk outcome states:

- **Outcome:** risk reproduced, mitigation verified for stated conditions, not reproduced within tested coverage, or inconclusive; preserve existing Pending/Partial/Conflict prefixes where unresolved.
- **Mitigation:** proposed measure and verified versus unverified parts; human acceptance when explicitly recorded.
- **Method:** Challenge and the actual test/command/probe, why selected, target revision/environment, expected versus observed result, independent rerun outcome and local report evidence link. Reused evidence says reused; source-based/inferred evidence never claims a run.
- **Residual/blocker:** remaining risk/coverage, or exact reason unproved and next check/decision owner. A planned check is not completed proof.

Example shape: `Partial — Mitigation: per-object lock; Method: Challenge, existing concurrency test (real lock boundary), revision/environment, expected/observed outcome, independent rerun; Evidence: local report; Residual: restart behavior unproved because restart harness unavailable; next: run recovery check when available.` Replace framing with actual evidence, never copy fictional results.
