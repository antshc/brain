# Review

Triage one PR, prove review and blast-radius claims, and hand off to the user. Run in this session.

## Workflow

1. **Set context.** Use [Review context](../references/automated-review.md#review-context). Ask and wait for a missing PR URL or checkout. Use its destination as `REVIEW_RUN_DIR`.
2. **Triage.** *Load and follow the `github` skill to read title, body, commits, diffstat, and paths at the pinned head, using Pull requests.* Read code only to classify the change. Save axes, blast-radius mode, and reasons for selections and omissions in `REVIEW_RUN_DIR/triage.md`. Show the decisions and proceed.

   | Signal in the change | Select |
   |---|---|
   | Changed runtime behavior, branching, data handling, or error paths | `bugs` |
   | Performance, security, reliability, concurrency, observability, or operability surface | `quality-attributes` |
   | Nontrivial new or restructured code | `code-smells` |
   | PR body names an initiative or work item | `initiative` |
   | Mechanical or wide change (rename, move, dependency bump, config, flag, schema, wire format, deletion) where line-level review adds little | blast radius `only`; no code axes |
   | Changed public or shared contract, persisted or wire format, or cross-module boundary, plus line-level logic | blast radius `after` |
   | Other code change | blast radius `decide-after` |
   | Docs-only, test-only, or comment-only change | no code axes; blast radius `none` |

3. **Review axes.** If selected, run [Automated review](../references/automated-review.md) with PR URL, checkout, destination `REVIEW_RUN_DIR`, `--axes <selected list>`, and `proof: deferred`. Reuse any saved pass for this handoff. Retain read-back claims in `REVIEW_RUN_DIR/claims.md`.
4. **Decide blast radius after code review.** Convert `decide-after` to `after` if a published mechanism may repeat at other consumers or evidence reaches a shared contract, persisted/wire format, configuration, or concurrency boundary. Otherwise use `none`. Append mode and reason to `triage.md`.
5. **Prove once with `challenge-this`.**
   - `only` or `after` → *Load and follow the `review` skill to assess downstream breakage, using route `blast-radius`.* Pass PR URL, pinned head/base, findings as known risks, and runnable **Caller claims** from `claims.md` for one `challenge-this` batch. Copy or link the local report as `REVIEW_RUN_DIR/blast-radius.md`. Keep blast-radius findings local.
   - `none` → use Automated review **Frame and prove published claims** for one runnable batch without deferral.
   - Resume **Classify proof** for code-review claims. Write only their thread dispositions.
6. **Prove gap sweep.** Map published comments, unposted findings, and blast-radius claims to reports, blockers, or non-runnable reasons. Batch runnable gaps and stale reports into one `challenge-this` batch as in Automated review **Frame and prove published claims**. Save under `REVIEW_RUN_DIR/proof`. Reuse current reports.
7. **Show artifacts.** Show clickable `triage.md` and blast-radius report links or skip reasons, and the proof summary with all claims, reviewed revision, and blockers. Publish no approval or review submission.
8. **Handoff.** Run Human review handoff until the user ends it or setup is blocked.

## Human review handoff

1. Show the proof summary and each clickable **Proof report** link or missing-report reason once per handoff.
2. After `challenge-this` cleanup, from the source repository, *Load and follow the `review` skill to start human-led review, using route `hitl`* of the PR URL. Let it capture current revision/discussion and apply its dirty-checkout gate. Label older proof with its original revision. Show its **Changes brief** link before asking for the first change or question. If setup or the brief fails, report why.
3. Keep the session active across replies. Let the user choose what to inspect and approve the exact text of every drafted comment before posting. On exit, resume the next authorized caller phase.
