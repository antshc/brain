# Implementation handoff

Write data-only `RUN_DIR/implementation-handoff.json`; pass its absolute path, never internal scripts/references. Use `null` for unavailable scalar data and `[]` for no entries; missing required state makes `status` `blocked`. An `already-satisfied` handoff has null PR and pushed-head fields, no publication verification, and no chore.

| Field | Content |
|---|---|
| `status`, `blockers` | `ready` after integrated changes and verified publication/chore; `already-satisfied` for a verified zero-change run on base; otherwise `blocked` plus reasons. |
| `specRef`, `specUrl`, `sourceRepository`, `trackerRepository`, `prUrl` | Qualified spec identity and URLs; explicit source/tracker `owner/repo`. |
| `initiativeId`, `remote`, `integrationBranch`, `baseBranch`, `baseCommit`, `headCommit` | Validated routing, verified source remote, base SHA, final pushed SHA. |
| `harnessRoot`, `sourceRoot`, `worktreesRoot`, `worktreePath`, `runDir`, `evidenceRoot` | Absolute paths resolved once; roots outside the integration worktree. |
| `specFile`, `graphFile`, `plannerFile`, `modelOutcomesFile` | Refreshed absolute data pointers; `graphFile` is `effective-graph.json`. Keep the planner envelope, model outcomes, and spec/task titles, bodies, and comments. |
| `tickets` | Every graph task: qualified `ref`, `file`, integrated `commit` or null, `status` (`integrated`, `base-verified`, `no-change-verified`, `deferred`, `blocked`), `verifiedAt` exact evidence SHA or null, `evidence` pointers, `evidenceCommentId`, observed `closure` (`completed`, `open`, or `closed-other`); empty only with an explicit blocker. |
| `chore` | `status` (`verified`, `none-needed`, `failed`), `commits`, actual `model`, `effort`, validation `evidence` pointers (including skipped checks/errors). |
| `publication` | Read-back `verified` boolean, `draft` boolean, `checks` (`passed`, `pending`, `failed`, `absent`), metadata/coverage and posting failures in `problems`. |

```json
{"status":"ready","blockers":[],"specRef":"tracker/repo#1","specUrl":"https://github.com/tracker/repo/issues/1","sourceRepository":"owner/repo","trackerRepository":"tracker/repo","prUrl":"https://github.com/owner/repo/pull/2","initiativeId":"PAY-12","remote":"origin","integrationBranch":"feat/refunds","baseBranch":"main","baseCommit":"<base SHA>","headCommit":"<pushed SHA>","harnessRoot":"/harness","sourceRoot":"/harness/workspace/repo","worktreesRoot":"/harness/.worktrees/repo","worktreePath":"/harness/.worktrees/repo/refunds","runDir":"/harness/workspace/runs/PAY-12","evidenceRoot":"/harness/workspace/evidence","specFile":"/harness/workspace/runs/PAY-12/spec.json","graphFile":"/harness/workspace/runs/PAY-12/effective-graph.json","plannerFile":"/harness/workspace/runs/PAY-12/planner.json","modelOutcomesFile":"/harness/workspace/runs/PAY-12/model-outcomes.json","tickets":[{"ref":"tracker/repo#3","file":"/harness/workspace/runs/PAY-12/tickets/tracker_repo_3.json","commit":"<ticket SHA>","status":"integrated","verifiedAt":"<ticket SHA>","evidence":["/harness/workspace/runs/PAY-12/ticket-3.md"],"evidenceCommentId":123,"closure":"completed"}],"chore":{"status":"none-needed","commits":[],"model":"<actual model>","effort":"medium","evidence":["/harness/workspace/runs/PAY-12/chore.md"]},"publication":{"verified":true,"draft":true,"checks":"pending","problems":[]}}
```

Failure: same shape, `status: blocked`, concrete `blockers`, partial values preserved, unavailable values `null`; claim publication/closure only after read-back.
