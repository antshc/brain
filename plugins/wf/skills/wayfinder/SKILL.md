---
name: wayfinder
description: >-
  Chart or resume a GitHub discovery map with a living HLD or research document. Alternate human questions, research, experiments and challenge verification. Use for 'wayfinder hld', 'wayfinder research', 'chart a map' or 'resume a map'.
---

# Wayfinder

Chart a GitHub discovery map and maintain one living document. Resolve uncertainty through human choices and evidence; implementation and publication require separate authorization. Wayfinder owns orchestration, tracker state and local integration.

## Contents

- Mode
- Session and document
- Interview phases
- Small effort
- The Map
- Topic Types
- Work item approval
- Tracker operations
- Fog of war
- Helper execution
- Research routing
- Prototype approval
- Automatic runs
- Work through the map
- Output

## Mode

`/wayfinder hld <idea>` or `/wayfinder research <question>` starts a map; otherwise ask for the mode. `/wayfinder <map URL or number> [topic number]` resumes the persisted mode. Recover legacy mode from verified document type/path; ambiguous or conflicting explicit mode → ask. Persist mode in session, ownership record and map. Read exactly one mode reference in full:

| Mode | Reference |
|---|---|
| `hld` | [HLD](references/hld.md) |
| `research` | [Research](references/research.md) |

Read [Topic types](references/topic-types.md) and [Living document](references/living-document.md) in full before use. For material risks, read and apply Design's shared Risk verification reference (`design/references/risk-verification.md` relative to the WF skills directory), not Design execution. The mode governs interviews, topic eligibility, authoring, standalone continuation and completion.

*Use `sharpen` skill: sharpen the supplied request.* *Use `principles` skill: apply matching principles before each phase.*

## Session and document

Capture absolute harness root, repository, invocation worktree, dirty state, `@sessionBaseBranch` and starting SHA before interviews or worktree switches. Preserve the session base. Restore persisted identity and phase on resume; re-interview only changed scope/new human choices. Existing maps skip initial charting and Small effort.

After Interview phases and Small effort confirm a mapped effort, resolve detached HEAD and **Prepare a document worktree** from the session base. Derive branch summary from destination. Persist branch, mode and ownership outside disposable worktrees. Seed the document through mode authoring and **Commit the document** before topic evidence dispatch.

*Use `git` skill: create branches and manage owned worktrees.* Wayfinder supplies prefixes:

| Work | Prefix |
|---|---|
| Living document / Contract design Options | `wayfinder/<slug>` |
| Research topic | `research/<slug>` |
| Experiment topic | `prototype/<slug>` |

Use Git skill conventions for slug normalization, collision authorization and verified resumes; preserve standalone conventions. Pin results to current integration HEAD, not session base. Independent runs may share a base; dependent runs wait for integrated prerequisites. Experiment and Prototype use owned result worktrees; Challenge creates one per adversary; Research may use a pinned checkout with isolated outputs.

**Synchronize the document** after every integrated result, human answer/session/pause, experiment review, Contract design phase and resume. Before mapped setup, persist interview state instead. Apply Living document reconciliation through mode authoring; **Commit the document** and record synchronized result/integrated/document SHAs and pending steps. Serialize integration/document writes, not evidence runs. Pending prototypes update progress/fog only.

Resume from verified local refs, ancestry, artifacts and approval identities. Missing local state blocks affected recovery. Resume pending integration or synchronization rather than duplicating runs/merges. Preserve legacy PR history; adopt verified evidence locally and record the transition. Keep candidate and reproduction state until approval, integration, synchronization and all consumers finish.

## Interview phases

Use the mode interview; ask one ready question at a time, wait for the user's answer, and persist phase, coverage, answers, dependencies, pending lookups and next question.

1. **Destination:** Confirm outcome, scope, exclusions and completion boundary with the user.
2. **Frontier:** Separately cover major in-scope areas breadth-first before deeper threads. Map precise questions, criteria, blockers and coarse fog instead of resolving every downstream question. Hold questions awaiting lookups; ask independent ready questions. User confirms sufficient shared understanding; apply mode closure.
3. **Return:** Apply Small effort before infrastructure creation. For mapped efforts, prepare the document, then propose map and topics through Work item approval. Run Automatic runs after approved issues and blocker links are verified.

## Small effort

Clear route, no coarse fog and journey fits one session → ask whether to use the mode's standalone continuation or a tracked map; wait before creating branches/worktrees, document seeds or issues. Numerous precise questions or dependencies can still warrant a map. No automatic handoff or implementation.

## The Map

One GitHub issue labelled `wayfinder:map`; topics are native sub-issues of the map or narrower parent topic. Use linked issue titles throughout human-facing text. Query children for progress; map stores coarse fog and decision pointers, not the queue or detailed evidence.

### Map body

```markdown
## Destination
<outcome and completion boundary>

## Notes
<domain, standing preferences, skills>

## Document and branches
- Session base: <branch>; starting SHA: <sha>
- Mode: <hld | research>
- Document: <type>; <path>; integration branch: <branch>; HEAD: <sha>
- Worktree: <absolute path>; ownership record: <path outside worktrees>
- Last synchronized: <result commit>; integrated commit: <sha>; document commit: <sha>, or none
- Pending synchronization: <result refs and missing steps or none>
- Pending proposals: <draft paths/revisions and next action, or none>
- Root-owned verification: <run/status/evidence/next action, or none>

## Decisions so far
- [<closed topic title>](link) — <supported conclusion>

## Not yet specified
| ID | Unknown / risk and impact | State | Resolve when | Work / next action / owner | Outcome / evidence |
|---|---|---|---|---|---|
| <stable U1> | <coarse concern> | <Open / Investigating / Awaiting human / Blocked> | <missing framing> | <next action and owner> | <facts, limits, evidence> |

## Out of scope
```

### Topic body

Size topics to one 100K token agent session.

```markdown
## Question
<decision or investigation>

## Unknowns
<stable IDs, provenance, criteria and impact>

## Work
- Mode: AFK | HITL
- Helper: research | prototype | grill | none
- Supporting verification: challenge-this | none
- Scope/inputs: <context, evidence, limits>
- Done when: <deciding evidence or user choice>
- Output: <exact destinations>

## Blocked by
- [<blocker title>](link) — <required evidence or choice>

## Part of
<link to map>
```

Research adds `## Research scope` after Question. After dispatch, add `## Result`: branch/worktree, pinned integration base SHA, result/integrated/document commit SHAs, report paths, question/revision/environment, worker model/effort and pending steps. For gated prototypes also record review state, payload identity and approval revision; integration SHAs remain pending until approved. Contract design records Options/Choice state. Answer in resolution comment.

Challenge records run identity, scope, `verificationMethod=challenge-this`, actual method, worker/model, coverage, evidence, mitigation criteria and pending steps on existing owner/root run.

## Topic Types

Use Topic types and the mode reference; validate existing topic types on resume; incompatible topics block affected work until reconciled with the user.

| Topic | Label | Resolution |
|---|---|---|
| Research | `wayfinder:research` | AFK; integrated deciding evidence |
| Experiment | `wayfinder:experiment` | AFK runnable Prototype; HITL payload approval |
| Decision (HLD) | `wayfinder:grilling` | HITL Grill |
| Task (HLD) | `wayfinder:task` | Authorized prerequisite, not destination implementation |
| Contract design (HLD) | `wayfinder:contract-design` | AFK Options; HITL Choice on same issue |

Challenge is supporting verification, never its own topic. Human preferences, contract choice and risk acceptance require actual user answers.

## Work item approval

**MUST** get explicit approval before creating the map or any map child or sub-issue and before dispatching Research or other evidence work for it. Unchanged approved topics need no further dispatch approval; changed question/scope requires renewed approval. Root-owned Challenge is not a topic.

- Save complete untracked Markdown drafts under `<document-worktree>/tmp/wayfinder/<initiative-slug>/proposals/<batch-id>/r<revision>/`: `map.md` and unique numbered topic files. Include `Draft — unapproved`, proposal key/revision, title, labels, parent, blockers and rendered body. For Experiment include claim, criteria and report path; Contract design includes contract scope, option count and option root. Both identify owned worktree and Prototype approval gate. Use proposal keys for unpublished links.
- Use collision-safe batch IDs. Record paths/revisions in ownership record and Pending proposals. Present one bullet per draft, map first, title linked to verified file (ChatGPT: `[Title](sandbox:/absolute/path/file.md)`), with type/mode summary. Ask to approve all/selected titles or edit/add/drop/merge. Opening links, destination confirmation and silence are not approval.
- Retain prior revisions; present changed drafts with fresh links. Keep partial approvals tied to their exact revisions. Publish only approved content, substituting verified parent/blocker links for proposal keys and recording the mapping. Create parents before children; wire blockers in a second pass.
- Keep uncreated precise work in Pending proposals, including dropped proposals with unresolved questions unless explicitly excluded. Continue approved independent work. On resume verify retained draft identity; clean owned drafts only after verified publication/links or explicit discard.

## Tracker operations

*Use `github` skill: manage Wayfinder issues and local integration.* Apply its Wayfinder operations before tracker writes, worktree setup, commits and integration. GitHub is the sole backlog backend.

- **Create the map**: only after Work item approval. Create issue with map body and label.
- **Create a topic**: only after Work item approval. Create Wayfinder sub-issue with `parentIssueNumber` = map.
- **Create a sub-issue**: only after Work item approval. Create Wayfinder sub-issue with `parentIssueNumber` = narrower parent topic.
- **Claim / Release a topic**: assign before work; unassign when unresolved session ends or awaiting prototype approval/Choice.
- **Find the frontier**: recursively list open child topics; select unassigned topics whose Blocked by issues are confirmed closed. Body links are the dependency source of truth; require integrated prerequisites for execution.
- **Resolve a topic**: Synchronize the document, comment verified answer, close issue; index linked title in Decisions so far. Partial evidence, unaccepted human choices and pending approval stay open.

Missing Wayfinder labels → ask user to run [WF installer](https://github.com/antshc/brain/blob/main/plugins/wf/install/install.md) labels-only, then retry. Re-read before writes and preserve concurrent tracker edits.

## Fog of war

Classify by sharpness and scope, not answerability:

| State | Owner |
|---|---|
| In-scope but unframeable | Root Not yet specified |
| Precise, even blocked/conflicting/inconclusive | Typed topic, pending proposal or root verification run |
| Supported resolution | Owner resolution and Decisions so far |
| Excluded by destination | Out of scope |

Assign stable initiative-local IDs. Graduate precise work through Work item approval, transferring provenance, criteria, impact, risk trigger/failure, mitigation, limits and evidence. Remove graduated fog after verified owner links or durable pending proposal; retain coarse remainder with predecessor links. Reopen invalidated results on the same owner/ID. Legacy rows/registers migrate only with verified ownership, preserving history.

Close mis-scoped topics with linked reason in Out of scope, not Decisions so far. Exclusions return only under a redrawn destination as fresh effort.

## Helper execution

Run each helper in Wayfinder with default dispatch. **MUST NOT** wrap a helper in a subagent. Skip Sketch. Helpers return control to Wayfinder.

| Helper | Select when / call |
|---|---|
| Research | Facts — *Use `research` skill: investigate technical questions.* Apply Research routing. |
| Challenge | Risks or unknowns — *Use `challenge` skill: adversarially verify design.* Apply Risk verification. |
| Prototype | Runnable shape or contract options — *Use `prototype` skill: build runnable prototypes.* Contract design uses `code`. |
| Human interview | Human choices — follow mode reference; one question at a time. |

Choose cheapest useful evidence. Supply question/scope, harness root, pinned revision/environment, limits, unknown IDs, owner, prerequisites, absolute worktree root and exact outputs. Run helpers sequentially; use parallel artifact work within helper dispatch. Record actual worker type/model, findings, coverage, artifacts and blockers. Required worker unavailable → block owner; continue independent work.

Wayfinder owns exact destinations, commits, local merge and cleanup; producers never commit/push. Research and Challenge evidence integrate automatically. Validate citations and independently reproduce empirical findings; retain proof patches, not production edits. Challenge can target a bounded design or entire document; no approval gate even for isolated code changes/tests. It does not authorize fixes or human risk acceptance.

## Research routing

Select scope per factual question:

| Route | Question |
|---|---|
| `why` | Historical intent and change rationale |
| `web` | External primary sources; cloud provider/service and need for live values |
| `how` | Current or named external system inspection |

For How, select `Behavior` (one deployable), `Flow` (cross-deployable), `Data` (data boundary) or `focused` (isolated call/API). Infer depth from question; explicit inspection requests full coverage. Missing external checkout blocks system evidence; use Web if public docs suffice.

Record one Research scope bullet per part: route, target, How axis, question if multipart, cloud provider/service/live-values need if applicable. Infer and persist legacy scope before dispatch. For every dispatch, explicitly request Human view and a saved report; read reports fully. Pass question, scope, framing and exact absolute save paths under the assigned checkout. Preserve explicit destinations; otherwise `docs/research/<initiative-slug>/<ticket-slug>.md` or `<ticket-slug>-<part-slug>.md` for multipart.

## Prototype approval

Experiment and Contract design payloads: generated → verified → awaiting approval → approved → integrated. Gate applies regardless of custom destination; Research and Challenge evidence are automatic.

- Validate runnable result; retain reports, proof patches and reproduction state in owned worktree; restore production-source edits. Record exact payload inventory/content identity, pinned base, evidence/limits and review state.
- Present result, limits and exact payload; release claim and keep issue Awaiting human. Contract Options await Choice. Pending payloads and conclusions stay outside integration/document; independent work may continue.
- Require explicit approval of current payload. Passing checks, recommendation, silence, plan approval or partial feedback are insufficient. Choice approving concrete selected package counts once; unreviewed hybrids or material revisions require fresh approval.
- Before **Integrate a result**, verify approval, identity and integration drift. Synchronize document/tracker; resolve only with deciding evidence and required approval. Retain worktree on rejection, pause or conflict; recover same payload on resume, not regenerate. Missing state blocks affected recovery. Reproduce changed mechanisms and renew approval for material changes.

## Automatic runs

Reconcile fog and children after each answer/result/resume. Reuse matching evidence (question/scope/revision/dependencies/environment); propose newly precise work through Work item approval. Claim eligible frontier topics or persist root-owned Challenge run identity. Skip pending approvals. Invoke helpers with exact paths:

- Experiment: `docs/prototype/<initiative-slug>/<ticket-slug>/`.
- Challenge: `docs/prototype/<initiative-slug>/<owner-or-root-run>/challenge-this/<run>/report.md`.
- Contract Options: HLD mode reference.
- Research: Research routing.

Preserve valid explicit destinations. Validate results; apply Prototype approval or **Integrate a result** and **Synchronize the document** automatically for eligible evidence. Update owner and fog, resolve sufficient factual results, retain partial risks with limits/next action. Do not repeat unchanged inconclusive runs; change prerequisites, method or evidence. Continue newly ready approved independent work until input, prerequisites or scope decisions are needed.

## Work through the map

For existing maps, verify current document/base/integration/worktree identities and resume pending approvals, integration and synchronization before new work. Run Automatic runs; then claim the named or next ready human topic. Use mode interview, Prototype approval or HLD Contract Choice. Synchronize confirmed outcomes even on pause; apply mode closure. Reconcile fog and follow-up work, then repeat Automatic runs.

## Output

Report living document path and HEAD, supported conclusions, linked evidence, next human choice and precise blockers/pending steps. **Done when:** mode-specific destination obligations are covered by document/evidence or explicit blockers; open topics, coarse fog, pending proposals, human choices, root verification and synchronization are accounted for. Empty fog alone is not completion. Preserve mode-specific question protections; document conclusions link evidence rather than copying reports.

No automatic push, PR creation/merge/close or merge into session base. Preserve existing legacy PRs and evidence; never invent remote links for unpushed artifacts. Explicit `design publish-hld` publishes HLD only, not evidence, and grants no GitHub publication authority.
