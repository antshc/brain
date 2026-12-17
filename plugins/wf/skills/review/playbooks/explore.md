# Explore

Run the changed behavior to find defects reading cannot show. Findings are local evidence; this route never posts, fixes code, or edits tracked files.

## Inputs

- A PR URL, or a pinned `REVIEW_HEAD`/`REVIEW_BASE` with the source checkout. Resolve an existing checkout from explicit `SOURCE_ROOT`, caller checkout, or harness workspace; ask if absent/ambiguous; **MUST NOT** clone as fallback. Missing pin: *Load and follow the `github` skill to read pull requests and review evidence* using Pull requests, Diff, Code setup; continue only with a pinned head/base. Explore the pinned revision, never live checkout state.
- Optional from the caller: `REQUIREMENTS` (identity, source, description, comments), `PR_CLAIMS`, review findings and unverified candidates as suspicions, destination folder, limits (environments, shared resources, safety), objectives to skip.
- No `REQUIREMENTS` → run the `code` playbook's *Resolve the requirements gate* read-only. A failed gate is not an error: explore with derived expectations.

## Workflow

1. **Decide.** Explore when the change reaches runtime behavior: code, config, schema, wire or contract. Skip docs-only, test-only, comment-only and purely mechanical changes (rename, move, dependency bump): write `explore.md` with `skipped` and the reason, return. Done when run or skip is recorded.
2. **Set context.** Requirements known → they are the oracle; expected behavior cites the requirement ID. Absent → mark each expectation `derived` from PR title/body, `PR_CLAIMS`, diff, changed docs and existing tests; a derived deviation is an observation, a defect only when it contradicts a stated claim, documented contract or existing test. Add caller findings and `VERIFICATION_GAP` as suspicions; skip those a published-claim proof already decides. Done when each suspicion has a source.
3. **Discover seams.** *Load and follow the `testing` skill to discover test levels and seams, using route `Select`* for the changed paths. Repo has the `runtime` skill installed → *load and follow it to operate the running product, navigate GUIs and APIs, and prove outcomes through feature maps, using Discover and Mode: Exploratory*; map changed paths to user-reachable features and API operations; no map covers a path → record the gap, use the nearest map for setup/navigation only. Save `<destination>/discovery.md`: suites, seams, features, dependency modes, preflight, unavailable options. Unknown run command → blocked scope, never invented. Done when `discovery.md` exists.
4. **Frame charters.** One charter per risky behavior, at most 8 per batch; merge charters sharing a mechanism. Prioritize requirement gaps, changed wiring and contracts, failure paths, state transitions, unexercised conditions. Done when every charter has expected behavior with a source and a seam.

   | Field | Content |
   |---|---|
   | `id` | `X-<n>` |
   | `suspicion` | what may be wrong and why, cited to diff, requirement or finding |
   | `expected` | behavior and source: requirement ID, claim, contract, or `derived` |
   | `seam` | chosen entry seam and dependency modes |
   | `variations` | inputs, state, ordering, repetition, authorization, boundary values, failure injection, mixed version |
   | `stop` | refute, reproduce, or variation budget reached |
   | `limits` | resources owned, safety, throwaway edits allowed |

5. **Choose the seam per charter.**
   - API first: the smallest sufficient service, component or public API seam, then the running app through its API. Enter through the interface owning the behavior; keep internal collaborators real.
   - GUI only when the risk is UI-only (rendering, client validation, navigation, state shown to the user), no API reaches it, API and visible state may diverge, or the requirement states UI behavior. Record the trigger in the charter.
   - Real cloud or shared resources follow the testing skill's Cloud Safety and the caller's limits; default to local or mocked environments.
6. **Run.** *Load and follow the `challenge-this` skill to try to break a change, design, or claim, one adversary per target in its own worktree, and keep only what a rerun reproduces.* Run it in this session, once. Targets = charters: intent = charter, criteria = expected vs suspicion, known facts = `discovery.md`, revision = pinned head with the source checkout, limits = throwaway tests allowed in the charter worktree, no production edits, no commits; `@outputBase` = `<destination>/charters`. Method skills: *Load and follow the `testing` skill to explore the charter, using route `Explore`*, plus the `runtime` skill's feature maps for setup, navigation and teardown when the repo has one; they replace default test selection. Pass step 5's seam rules in the charter. Targets sharing a mutable resource run serially. Done when every report is read in full.
7. **Reconcile.** `confirmed` = suspicion reproduced as a deviation from `expected`; `refuted` = a deciding run showed expected behavior; `inconclusive` or `blocked` leave scope unexercised. A passing charter still reports scenarios, variations and dependency modes exercised, for those conditions only. Throwaway tests are evidence, never part of the source checkout: confirm `git status --porcelain` is clean in the source checkout and no owned runtime resource remains. Done when every charter has a verdict and cleanup state.
8. **Report.** Write `<destination>/explore.md`: context source (requirements or derived), skipped reason if any, charters with verdict, deviations (requirement or claim, repro command, replayable test path, evidence path), scenarios exercised, unexercised scope and blockers, Coverage from `challenge-this`, reviewed head/base. Return that path, the deviation list and the blocked scope.

## Gotchas

- Run in the caller's session; `challenge-this` owns its worktrees, never create them here.
- Passing existing tests prove only the conditions they exercise; zero findings is no counterexample within Coverage, never approval.
- An API write never proves a GUI path.

## Completion criteria

- `explore.md` exists with a verdict or skip reason for every charter and requirement or claim in scope.
- Every deviation has a rerunnable command and a saved replay copy.
- The source checkout has no tracked or untracked changes from this run.
