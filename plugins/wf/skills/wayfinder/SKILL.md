---
name: wayfinder
description: >-
  Chart or resume a GitHub discovery map with a living HLD or research document. Alternate human questions, research, experiments and challenge verification. Use for 'wayfinder hld', 'wayfinder research', 'chart a map' or 'resume a map'.
---

# Wayfinder

Chart a GitHub discovery map and maintain one living document. Implementation requires separate authorization. Root fog holds unframeable concerns; topics own precise questions and risks. Helpers return control here.

## Mode

Select only on explicit request. `/wayfinder hld <idea>` or `/wayfinder research <question>` starts a map; otherwise ask which document the user wants. `/wayfinder <map URL or number>` resumes the persisted mode. Recover legacy mode from the verified document type/path; ambiguous or conflicting explicit mode → ask, never silently change formats. Persist mode in the map and ownership record, including before map creation. Read exactly one mode reference in full and apply it throughout:

| Mode | Reference |
|---|---|
| `hld` | [HLD](references/hld.md) |
| `research` | [Research](references/research.md) |

Read [Topic types](references/topic-types.md) and [Living document](references/living-document.md) in full before use. For material risks, read the Design skill's Risk verification reference (`design/references/risk-verification.md`, relative to the WF skills directory) in full (shared risk procedure only, not Design execution). The selected mode controls interviews, eligible topics, authoring, small-effort handoff and completion.

*Use `sharpen` skill: sharpen the supplied request while retaining its intent.* *Use `principles` skill: apply matching principles before each phase.*

## Contents

- Refer by name
- Session and document
- Interview phases
- The Map
- The map body
- Topics
- Topic Types
- Work item approval
- Helper execution
- Prototype approval
- Research routing
- Fog of war
- Out of scope
- Tracker operations
- Invocation
- Chart the map
- Small effort
- Automatic runs
- Work through the map
- Completion criteria
- Gotchas

## Refer by name

Every map and topic is an issue, so it has a name — its title. In everything the human reads — narration, the map's Decisions-so-far — refer to it by that name, never by a bare id, number, or slug. A wall of `#42, #43, #44` is illegible; names read at a glance. The id and URL don't vanish — a name wraps its link — but they ride inside the name, never stand in for it.

## Session and document

Existing maps resume as mapped efforts: restore the current interview phase, skip initial charting and Small effort, and recover only missing verified document infrastructure. Re-interview changed scope/new human choices only.

1. Before interviews or worktree switches, capture absolute harness root, repository, invocation worktree, dirty state, `@sessionBaseBranch` and its SHA. This is the branch the user started from, not necessarily `main`; leave it unchanged. Persist interview phase/frontier using the selected mode's state contract. On resume, use persisted identities. Done when the local base and repository are verified without creating map infrastructure.
2. Run Chart the map through destination interview, separate breadth-first frontier interview and small-effort decision before creating a branch, worktree, document seed or issue. Done when the user selected a mapped effort or a standalone continuation.
3. For a mapped effort, resolve detached HEAD and **Prepare a document worktree** from the captured base. Derive its summary from the confirmed destination; persist branch and ownership outside disposable worktrees. Seed the selected mode's document via its authoring handoff and **Commit the document** before map-topic evidence dispatch. Done when integration branch, worktree and seed commit are verified.

Wayfinder owns branch prefixes; *Use `git` skill: run verified Git mechanics for branch naming, creation and worktree lifecycle* using Branches and Worktrees with the selected prefix and summary. Preserve Git's slug normalization, removed initiative/topic IDs, worker ordinals, collision authorization and verified resumes. Explicit caller prefixes override its default feat/fix choice; standalone Research/Prototype conventions stay unchanged.

| Work | Prefix |
|---|---|
| Living document | `wayfinder/<slug>` |
| Research topic | `research/<slug>` |
| Experiment topic | `prototype/<slug>` |
| Contract design Options | `wayfinder/<slug>` |

**Synchronize the document** only after mapped-effort setup; before then persist interview state. Synchronize after every integrated result, human answer/session/pause, experiment review, Contract design phase (HLD only), and resume. Pending approval-gated prototypes update fog/progress only; their consequences enter the document after explicit approval and verified integration. Read the latest local integration-branch document and apply Living document reconciliation through the selected mode's authoring handoff, then **Commit the document**. Serialize writes, not whole evidence runs. Record last synchronized topic/result commit and pending updates on the map. Done when supported consequences appear in affected sections and the document commit is verified locally.

Research results use `docs/research/<initiative-slug>/`; proof reports and retained evidence use `docs/prototype/<initiative-slug>/`. Select exact filenames before dispatch; pass the assigned absolute worktree root as output base.

Use owned result worktrees for Experiment and Prototype. Challenge creates one worktree per adversary from the pinned integration HEAD; Research may reuse a pinned checkout with isolated outputs. All result worktrees start from a pinned current integration HEAD, not the session base. Independent runs may share that base; dependent runs require prerequisite integration first. Producers never commit or push; Wayfinder owns commit, local merge and cleanup. Keep ownership/state outside disposable worktrees. Preserve runnable proof state through reproduction, user approval and requested review. Prototype approval governs approval-gated payloads at all paths, including explicitly assigned custom destinations; changing a destination does not bypass the gate.

Resume locally: verify refs, ancestry and artifact files before reuse. Missing local state blocks recovery; do not fabricate a remote link or regenerate a guessed result. Legacy maps retain existing PR history untouched; adopt verified content into local integration mode and record the transition without updating, closing or replacing their PRs.

## Interview phases

Wayfinder owns interview phase and breadth-first selection. Apply the selected mode's interview procedure:

1. Destination: settle outcome, scope, exclusions and completion boundary; ask one ready question, wait, record the answer. User confirmation ends this phase, then starts the separate frontier interview.
2. Frontier: cover major in-scope areas before deepening a single thread. Ask one ready question at a time; recompute dependencies after each answer. Hold questions awaiting lookups and ask an independent ready question. Persist phase, coverage, answers, dependencies and next question. User confirmation of sufficient shared understanding ends this phase; downstream questions remain mapped work.
3. Return: finish the mode's interview closure and apply Small effort before branch/worktree, document seed or issue creation. Existing maps restore the phase and ask only changed scope/new human choices.

## The Map

The map is a single issue on this repo's GitHub tracker, labelled `wayfinder:map`. Its topics are native sub-issues of the map — see **Tracker operations** and Wayfinder operations in the GitHub skill for map, child, blocking, and frontier operations.

The map owns fog and a concise decision index. Query child issues for progress; keep detailed commands/artifacts in issue Results and local files. Document questions follow the selected mode's presentation rules.

### The map body

The whole map at low resolution, loaded once per session. Open topics are not listed — they are open child issues, found by query.

```markdown
## Destination

<what reaching the end of this map looks like — the outcome and decisions
this document must support. One or two lines; every session orients to it
before choosing a topic.>

## Notes

<domain; skills every session should consult; standing preferences for this
effort>

## Document and branches

- Session base: <branch>; starting SHA: <sha>
- Mode: <hld | research>
- Document: <HLD or Research>; <path>; integration branch: <local branch>; HEAD: <sha>
- Worktree: <absolute path>; ownership record: <path outside worktrees>
- Last synchronized: <result commit>; integrated commit: <sha>; document commit: <sha>, or none
- Pending synchronization: <result refs and missing steps or none>
- Pending proposals: <review draft paths/revisions and next action, or none>
- Root-owned verification: <run/status/evidence/next action, or none>

## Decisions so far

<!-- the index — one line per closed topic: enough to judge relevance, then zoom
the link for the detail the topic holds -->

- [<closed topic title>](link) — <one-line gist of the answer>

## Not yet specified

| ID | Unknown / risk and impact | State | Resolve when | Work / next action / owner | Outcome / evidence |
|---|---|---|---|---|---|
| <stable U1> | <in-scope concern too vague to frame as a topic> | <Open / Investigating / Awaiting human / Blocked> | <criterion or missing framing> | <related context; missing framing; next action; owner> | <supported facts, limits and local evidence paths> |

## Out of scope

<!-- see "Out of scope": work ruled beyond the destination; closed, never graduates -->
```

### Topics

Each topic is a sub-issue of the map (or of the topic it's narrower than); its issue number is its identity. Its body is the question, sized to one 100K token agent session:

```markdown
## Question

<the decision or investigation this topic resolves>

## Unknowns

<stable unknown/risk IDs, provenance and precise criteria/impact now owned here; no live root fog row required; or whole-document discovery scope>

## Work

- Mode: AFK | HITL
- Helper: research | prototype | grill | none
- Supporting verification: challenge-this | none
- Scope/inputs: <design, source, prior findings, limits>
- Done when: <deciding evidence or deliverable; Contract design requires user choice>
- Output: <exact caller-owned destinations>

## Blocked by

<!-- One linked topic title per blocker, followed by the finding or decision needed. Empty if none. -->

## Part of

<link to the map>
```

For research topics, add `## Research scope` after `## Question` (see Research routing). After dispatch, persist a `## Result` section with local branch/worktree, pinned integration base SHA, result/integrated/document commit SHAs, exact report paths, question/revision/environment identity, actual worker model/effort and pending work. Approval-gated prototype results additionally record review state, exact payload paths/content identity and approval decision/revision; integrated/document-result SHAs stay pending until approved integration. Contract design also records candidate phase and user choice. Keep the answer in the resolution comment.

Experiment topics use Prototype. Challenge is supporting verification on the current issue or a root-owned run, never its own tracking issue. Persist run identity, scope, `verificationMethod=challenge-this`, actual method, worker/model, evidence, pending integration and risk/mitigation criteria on that existing owner; use Risk verification. Return precise unresolved results to their existing topic/proposal/run; keep only unframeable concerns in root fog. Index reports on root/child issues and synchronize eligible findings automatically after integration.

Each topic carries its tracker label: Research → `wayfinder:research`; Experiment → `wayfinder:experiment`; Decision → `wayfinder:grilling`; Task → `wayfinder:task`; Contract design → `wayfinder:contract-design` (see Topic Types). Preserve these label names; create only the types allowed in the selected mode.

A session claims a topic by assigning it to itself, first, before any work, so concurrent sessions skip it. That assignee is the claim: an open, unassigned topic is unclaimed.

Record Research and applicable Contract design prerequisites for experiments in `## Blocked by`, including the evidence or choice each experiment needs. Blocking keeps the `## Blocked by` body convention above as its source of truth; unlike implementation topics, Wayfinder decisions do not require native dependency links. A topic is unblocked when every topic named in its `Blocked by` section is closed; the frontier is the open, unblocked, unclaimed children — the edge of the known. An unreadable blocker is not confirmed closed.

The answer isn't part of the body — it's recorded as a resolution comment on close (see Work through the map). Record artifact paths and local SHAs on the issue; they require the local checkout until separately published. Never invent remote URLs for unpushed evidence.

## Topic Types

Use [Topic types](references/topic-types.md) and the selected mode reference. Research and Experiment are shared; additional types are HLD-only.

Every topic is either HITL — human in the loop, worked with a human who speaks for themselves — or AFK, driven by the agent alone. A HITL topic only resolves through that live exchange; the agent never stands in for the human's side of it.

- **Research** (AFK): Gather primary-source evidence a decision depends on. Per Helper execution, *Use `research` skill: investigate technical questions across source code, docs, packages and external evidence and return cited findings* with Research routing inputs.
- **Experiment** (AFK generation; HITL approval): Raise the fidelity of the discussion by making a cheap, rough, concrete artifact for the user to react to. Per Helper execution, *Use `prototype` skill: build and run a throwaway prototype answering the topic's question; select the applicable route.* Supply question, owned result worktree and exact artifact root. Read its question, run command and captured output; an unrun prototype cannot resolve an Experiment. Retain artifacts locally and index paths/SHAs on the owning issue. Use when "what should this look or behave like" is the key question. The user's verdict, not the recommendation, enters Prototype approval before integration and resolution. Risks and unknowns the prototype surfaces follow Risk verification.

## Work item approval

**MUST** get user approval before creating the map or any map child or sub-issue and before dispatching Research or other evidence work for it. Applies on chart, follow-ups, sub-issues, changed proposals after every result/answer and on resume.

1. Save the proposed batch before requesting approval: one `map.md` on chart, one unique numbered Markdown file per child/sub-issue (for example `01-blob-read-behavior.md`) under `<document-worktree>/tmp/wayfinder/<initiative-slug>/proposals/<batch-id>/r<revision>/`. Use collision-safe batch IDs; keep drafts untracked and out of document/result commits. Each file contains `Draft — unapproved`, stable proposal key/revision, title, labels, parent, blockers and the full rendered issue body. Preserve Mode, Helper, Question, Unknown IDs and Research scope where applicable. Prototype topics add: Experiment → claim, deciding criteria, report path; Contract design → contract scope, option count, option root; each → owned worktree and Prototype approval before integration. Use stable proposal keys for unpublished parents/blockers, never invented issue numbers or URLs. Record paths/revisions and pending state in the ownership record outside disposable worktrees. Done when every proposal has a complete readable file.
2. Present one bullet per proposal, map first, with its title linked to the actual Markdown file and a short type/mode summary. Use host-supported clickable file links; ChatGPT uses `[Title](sandbox:/absolute/path/file.md)`. Verify files exist and link targets match; report write/link failures and repair before requesting approval. Ask the user to approve all or selected titles, edit, add, drop or merge. Opening links is not approval. Done when the user answered against the linked revision.
3. Apply edits and reclassify using the selected mode on changed questions. Write changed proposals into a new revision directory; retain previous revisions and re-present changed titles with fresh links for approval. Keep unchanged approvals tied to their original files; leave unapproved items pending on partial approval. Done when each proposal is approved, pending or dropped with its exact revision recorded.
4. Create only approved topics via **Create a topic** / **Create a sub-issue**, using the approved title, labels and body. Record approved revision/content identity before creation; substitute only verified parent/blocker issue links for proposal keys, recording that mapping. Substantive changes require fresh approval. Uncreated precise proposals stay in retained drafts and Pending proposals with their next action; approval delay or dropping a proposal does not make its question fog. Explicit discard retains an unresolved question/owner in pending state unless the user excludes it; only then move it to Out of scope. Retain pending drafts across pauses, publication failures and reconciliation; on resume verify the same files/content before use, reporting missing or changed drafts instead of assuming approval. Clean only owned drafts after their publication and links are verified or explicit discard; preserve unrelated files and pending proposals. Done when approved tracker writes are verified and remaining drafts retain their next action.

Silence, destination approval or approval of an earlier batch is not work item approval. Reusing an existing open topic unchanged needs no new approval; changing its question or scope does. Root-owned Challenge runs are not topics. While approval is pending, continue only already-approved independent work.

## Helper execution

Run each helper in the Wayfinder session with its default dispatch. **MUST NOT** wrap a helper in a subagent. Skip the `sketch` skill.

| Helper | Run | Workers |
|---|---|---|
| Research | *Use `research` skill: investigate technical questions across source code, docs, packages and external evidence and return cited findings* with Research routing inputs | Research-owned |
| Challenge | Per Risk verification, *Use `challenge` skill: adversarially test a design and report reproducible counterexamples* | Challenge-owned |
| Prototype | *Use `prototype` skill: build and run a throwaway prototype for the user to approve; select the applicable route.* For HLD Contract design use route `code`. | Prototype-owned designers |
| Human interview | Follow the mode reference (HLD: Grill; Research: direct questioning) | No wrapper worker |

Supply question/scope, pinned checkout/revision, unknown IDs, existing owner, prerequisites, limits, exact outputs and cleanup ownership. Run helpers sequentially. Dependent work waits for integrated prerequisites. Record returned artifacts, findings, coverage, actual worker type/model and new unknowns on the issue/root Result. Wayfinder owns commits/integration. Required worker unavailable → record the blocked request on the owner; continue independent work.

Ask one question at a time and record the user's actual answer. No agent speaks for the user or chooses subjective trade-offs. Follow the selected mode's closure procedure. Done when each run has an accountable owner/result or named blocker.

## Prototype approval

Apply to Experiment and Contract design payloads. Research and Challenge evidence integrate automatically, regardless of report destination. Challenge requires no approval, including when its verification changes code or runs tests: isolate those actions in an owned result worktree, independently reproduce findings, retain reports/proof patches and restore production-source edits, then Integrate a result and Synchronize the document. Update the owning topic/root run, coarse root fog and supported document conclusions automatically; precise residual risks remain on their owner. Challenge does not authorize production fixes or human risk acceptance. Separately requested prototype work retains the gate. Generation and independent verification remain AFK. Prototype lifecycle: generated → verified → awaiting approval → approved → integrated.

1. Validate the result in its owned worktree. Retain reports, patches and runnable reproduction state there; restore production-source edits before preparing the incoming payload. Persist worktree/branch, pinned base, exact payload inventory/content identity, evidence/limits and review state on the existing issue/root run. Done when the concrete reviewed revision is recoverable without integration.
2. Present the result, limits and exact payload for explicit user approval; release the claim and keep the issue open with status Awaiting human. Contract Options await Choice; follow Contract selection for the selected payload. Keep pending prototype artifacts out of integration commits/merges and their conclusions out of the document. Continue independent work; dependent runs requiring integrated artifacts wait. Done when the user can review the retained prototype and its pending step is recorded.
3. Record approval against that payload identity. Passing checks, silence, recommendations, partial feedback and approval of a plan are not prototype approval. An explicit Contract Choice approving the concrete selected package satisfies this gate once; a not-yet-reviewed hybrid requires review. Changes/rejection retain the worktree and exact next action; revisions require fresh approval. Done when approval covers the current payload or the result remains awaiting human input.
4. Verify approval, payload identity and integration drift before Integrate a result; material payload/contract changes require renewed approval. Then synchronize document/tracker and resolve only when evidence and completion criteria also pass. Clean owned worktrees only after verified integration, synchronization and all reproduction/review consumers finish. Done when approved artifacts and their consequences are verified locally, or the exact pending step/worktree is retained.

On resume, recover the same pending worktree and approval identity; do not regenerate unchanged results or treat an unclaimed issue as permission to rerun. Missing local state blocks recovery. Approved results resume integration; already merged results resume reconciliation/tracker writes without duplicate merges. Conflicts retain worktrees; reproduce changed mechanisms and renew approval for material payload changes. Preserve legacy integrated evidence without rewriting history.

## Research routing

Automatically select the relevant scope for factual gaps. Codebase lookups → *Use `research` skill: route `how`, infer depth and return cited evidence* with relevant grounding; mechanism and inspection questions use How; external primary-source facts, including cloud provider facts, use Web. Historical intent uses Research Why. Missing external checkouts block system evidence; use Web when public documentation suffices.

| Option | Route | Scope |
|---|---|---|
| Why | `why` | Historical intent, code and change rationale |
| Web | `web` | Public primary sources, such as specifications, official docs, first-party APIs; for AWS/Azure, the provider, service, and whether live values matter |
| Current system | `how` | Repository or deployable being mapped and inspection axis |
| External system | `how` | Named external repository or deployable and inspection axis. If only public docs suffice, use Web. |

For a How question, choose `Behavior` for one deployable, `Flow` for handoffs across deployables, `Data` for a data boundary, or `focused` for an isolated call or package API. This axis sets the primary lens. The question sets the depth, with an explicit inspection requesting full coverage.

Record one bullet per research part in `## Research scope`: route, target (if known for Web), system axis (for How), and the part's question when the topic spans multiple parts. For a cloud provider question on Web, include the provider, service, and need for live values.

For every research dispatch, explicitly request Human view and a saved report (including focused lookups), then read returned reports in full. Write one request holding the topic's Question, its Research scope bullets, content framing, and an exact absolute save path per part under the topic worktree: preserve an explicit topic destination; otherwise `docs/research/<initiative-slug>/<ticket-slug>.md` for one part or `docs/research/<initiative-slug>/<ticket-slug>-<part-slug>.md` for separate parts. Wayfinder owns this convention. For older topics infer and persist scope before dispatch.

## Fog of war

Not yet specified holds only in-scope concerns too vague to frame as a topic. Test sharpness, not answerability: a precise question belongs in a typed topic even when blocked, partial, conflicting or awaiting proof approval. Keep decided work in Decisions so far and excluded work in Out of scope; apply the mode's document question protections.

Assign stable initiative-local IDs; retain consequence, missing framing, next action/owner and evidence pointers. As a concern becomes precise, transfer its ID, provenance, criteria, risk trigger/failure/impact, mitigation and verification limits to its owning topic through Work item approval. Remove the graduated portion only after the approved topic and links are verified, or its exact draft and Pending proposals state are durable. Keep genuinely coarse remainder with predecessor links. Pending approval is a workflow state, not fog.

After each answer/result/resume, choose the cheapest useful next helper: Research for facts, Challenge for risks, unknowns and blind spots, Prototype for shapes the user approves, the selected mode's interview for human choices. A bounded precise research question may clarify a larger coarse area; topic that question and retain only the unspecified remainder in fog. Challenge stays embedded on an existing owner or root-owned verification run, never its own tracking issue; concrete run status belongs in Result/Root-owned verification, not coarse fog.

Keep inconclusive or unmitigated precise work open on its owner with limits and next action. Reopen the same owning question/ID when new evidence invalidates a result; do not return it to fog merely because it is unresolved. Persist supported outcomes in topic resolution and a Decisions so far pointer. Never repeat unchanged inconclusive runs; change prerequisites, evidence or method. Completion checks include open topics, pending proposals, human choices, root-owned runs, coarse fog and synchronization; empty fog alone is not completion.

## Out of scope

Fog only ever gathers toward the destination. The destination fixes the scope, so work beyond it is out of scope — it isn't fog, and it doesn't belong in Not yet specified. It gets its own Out of scope section on the map: work you've consciously ruled out of this effort. Scope, not sharpness, lands it here.

Out-of-scope work never graduates — the frontier stops at the destination — so it returns only if the destination is redrawn, and then as a fresh effort, not a resumption.

Ruling something out of scope is a scoping act, not a step on the route. When a topic that already exists turns out to sit past the destination — mis-scoped in while charting, or exposed by a resolution — close it (a closed topic is unambiguously off the frontier) and leave one line in the Out of scope section: the gist plus why it's out of scope, linking the closed topic. It stays out of Decisions so far, which records the route actually walked — a scope boundary isn't a step on it.

## Tracker operations

*Use `github` skill: run GitHub platform mechanics for issues, topics and repositories* using Wayfinder operations. Read its shared resource fully before tracker writes, worktree setup, commits or integration. Keep GitHub-specific commands in the reference; do not configure another backlog backend.

- **Create the map**: only after Work item approval. **Create issue** with label `wayfinder:map` and the map body template above.
- **Create a topic**: only after Work item approval. **Create Wayfinder sub-issue** with `parentIssueNumber` = the map, label `wayfinder:<type>`, body = Question + Unknowns + Work + Research scope (research only) + Blocked by + Part of; Result is added on dispatch.
- **Create a sub-issue**: only after Work item approval. **Create Wayfinder sub-issue** with `parentIssueNumber` = the topic it's narrower than, label `wayfinder:<type>`, body = Question + Unknowns + Work + Research scope (research only) + Blocked by + Part of; Result is added on dispatch. Use when a resolution surfaces a decision that's child-scoped to the topic just worked, not a fresh frontier item.
- **Claim a topic**: **Assign issue**.
- **Release a topic**: **Unassign issue**. Use when a session ends without resolving, including prototypes awaiting approval and Contract Options awaiting Choice.
- **Find the frontier**: **List sub-issues** of the map, then of every open child recursively; keep open topics with a `wayfinder:<type>` label, and drop any that's assigned, or whose `Blocked by` section names a still-open topic.
- **Resolve a topic**: **Synchronize the document**, **Comment on issue** with the verified answer, then **Close issue**. Human-choice topics need the recorded user decision; factual questions need sufficient evidence; approval-gated prototype work additionally needs Prototype approval and verified integration.
- **Read the map / a topic**: **Read issue**. **Read a topic's sub-issues**: **List sub-issues**.

**Label not found** (`wayfinder:map`, `wayfinder:research`, `wayfinder:experiment`, `wayfinder:grilling`, `wayfinder:task`, or `wayfinder:contract-design` missing): ask the user to follow the [WF installer](https://github.com/antshc/brain/blob/main/plugins/wf/install/install.md) in labels-only mode, then retry.

## Invocation

Supply a scoped idea and mode to chart a map, or a map issue number or URL and an optional topic number to resume. Verify that every existing topic type is valid for the recovered mode; incompatible topics block affected work until reconciled with the user. Handle one human decision at a time. Use **Automatic runs** for parallel artifact work. After any mode-specific interview or helper, resume Wayfinder.

### Chart the map

1. Capture session identity per Session and document. Use the selected mode's interview to name the destination: settle outcome, scope, exclusions and completion boundary, then get user confirmation. Ask one question at a time and wait for its answer. Done when the destination is confirmed; this does not approve topics.
2. Start a separate breadth-first frontier interview using the selected mode. Cover major in-scope areas before deepening one thread; ask exactly one ready question, wait, then recompute dependencies. Identify precise decisions, blocked questions, coarse fog and first useful steps. The interview maps work rather than resolving every downstream decision; user confirmation of sufficient shared understanding ends this phase, with the mode's closure procedure. Done when breadth, dependencies and remaining work are explicit.
3. Apply Small effort before infrastructure creation. If mapped, finish Session and document setup, then propose the map and currently specifiable topics, typing each by the selected mode. Run Work item approval with saved Markdown drafts and clickable bullets; create approved issues, verify native child links, then wire blockers in a second pass. Done when integration state and approved tracker state are verified.
4. Run **Automatic runs** on approved topics without a further dispatch confirmation gate. Done when ready factual work is resolved or blocked and the next human decision is presented.

### Small effort

If the route is clear, no coarse fog remains and the whole journey fits one session, stop before branch/worktree, document seed or issue creation. Present the bounded outcome and ask one continuation question: the selected mode's standalone continuation or explicitly tracked map. Wait for the choice; no automatic implementation or handoff. Many precise questions or substantial dependencies still warrant a map even with empty fog. Reuse existing deliverable authorization after the chosen continuation. Existing maps resume normally; retain their documents/worktrees rather than collapsing or deleting them.

### Automatic runs

1. Reconcile Not yet specified and existing child issues on initial creation, each result/answer and resume. Reuse sufficient evidence for matching question/scope/revision/dependencies/environment; reuse existing topics or propose precise work of the allowed topic types through Work item approval. Keep coarse fog without fabricated detail. Done when every actionable gap has approved work, a pending approval or a named blocker.
2. Select Research routing for facts, Challenge for a risk or unknown, Prototype for contract options or a shape the user approves. Material risks use Risk verification; Challenge can cover a bounded design or the whole document without its own topic. Human preferences/contract choice/risk acceptance remain human. Done when the next observation or required input is explicit.
3. Claim ready open/unclaimed approved issue phases; require blockers closed and prerequisites integrated/accessibly pinned. For root-owned Challenge persist run identity instead. Use Helper execution. For approval-gated prototypes, *Use `git` skill: run verified Git mechanics for worktree lifecycle* to prepare owned result worktrees; Challenge creates its own adversary worktrees from the pinned HEAD; Research may use a verified pinned checkout with separate outputs. Skip existing runs awaiting approval instead of redispatching them. Done when each eligible run has its scoped environment or precise blocker.
4. Run each helper per Helper execution with question/framing, prior evidence, original harness root, revision/environment/limits, ownership and exact destinations. Research uses Research routing inputs. Experiment prototypes use `docs/prototype/<initiative-slug>/<ticket-slug>/`; Challenge uses `docs/prototype/<initiative-slug>/<owner-or-root-run>/challenge-this/<run>/report.md`. HLD Contract Options use the HLD mode reference. Pass absolute output base and preserve valid explicit destinations. Done when helpers return supported results or explicit gaps.
5. Validate citations, contract options and independent empirical reproductions. Approval-gated prototype outputs: follow Prototype approval, retaining the worktree without integration until approval; Contract Options retain Choice on the same topic. Research and Challenge outputs: **Integrate a result**, then **Synchronize the document** automatically; update root fog and supported document conclusions without an approval pause. Retain proof probes as patches, never production changes. Done when pending approval state or approved local result ancestry/artifacts/document commit is verified.
6. Complete factual topics only with deciding evidence and synchronized conclusions; approval-gated prototype topics also require recorded approval and verified integration. Partial/inconclusive work stays open/blocked; experiments needing human judgment stay open. Embedded Challenge completion does not close its owner or resolve unmitigated risks. Update fog and create/reuse actual follow-up work; continue newly ready independent work. Done when remaining work needs human input, prerequisites or a scope decision.

### Work through the map

1. Read the map and persisted document/base/integration-branch/worktree/commit identities. Verify local state and pending approval identity; resume approved prototype integration, automatic Research/Challenge integration or pending synchronization before selecting new work. Keep unapproved prototypes awaiting human review. Legacy maps lacking these fields require Session and document setup; resolve the original base before creating branches. Done when the canonical worktree/document/integration branch are recovered, not duplicated.
2. Run Automatic runs for eligible questions without waiting for a queue request. Then choose the named human topic or next human frontier topic; claim it before work. Done when supporting factual gaps are resolved or explicitly blocked.
3. Use the selected mode's interview or Prototype approval for the human phase; HLD additionally supports Contract Choice. Synchronize confirmed outcomes even on pause; complete the mode's closure procedure before declaring a session resolved. Done when user decisions are recorded or pending.
4. Resolve completed topics, append a context pointer to Decisions so far, and graduate newly precise fog into approved work or durable pending proposals through Fog of war; preserve criteria and blockers on its owner. Re-scope invalidated topics; out-of-scope closures belong in Out of scope, never Decisions so far. Synchronize and rerun Automatic runs for new in-scope factual questions. Done when the next frontier reflects current evidence.

Expect concurrent tracker edits. Re-read before writes and preserve other sessions' contributions.

## Completion criteria

- The living document reflects supported integrated results and confirmed sessions; precise partial/conflicting questions remain on open topics, pending proposals or root-owned runs; only unframeable concerns remain in root Not yet specified. Apply mode-specific question protections. Reprocessing the same result creates no duplicate rows, sections, sources, topics or merges.
- Verified evidence is retained locally and indexed by root/child issues; Experiment prototypes merge only after explicit approval of their current payload. Challenge evidence integrates and updates root fog/document automatically, with code changes/tests isolated in an owned worktree. Contract design merges selected artifacts only after user choice. The living document contains conclusions and links, not copied evidence reports. Report its HEAD, paths, open choices and blocked integration/synchronization.
- No automatic push, PR creation, PR merge/close or merge into the session base. Confluence publishing requires explicit `design publish-hld`; it grants no GitHub publication authority.
- Last, re-read the destination and requested scope; map every obligation to document content, evidence or an explicit remaining blocker. Apply the selected mode's completion criteria; report missing coverage.

## Gotchas

- Resume legacy maps by verified identity. Reconcile legacy root rows and separate registers with existing topics: transfer precise questions/risks to verified owners, preserving IDs, criteria, evidence and history before removing duplicate rows; retain coarse remainder only. Missing/ambiguous owners block affected migration, never justify dropped evidence or duplicate topics; keep Contract design identity and Options/Choice state. Do not rewrite existing candidate history; identify legacy integrated alternatives as superseded.
- Preserve prior Challenge history. Pending verification belongs to the current issue/root; reconcile any legacy wrapper before retiring it, never create another wrapper.
- Missing local refs/worktrees block recovery; retain candidates across Choice pauses. Never invent remote artifact links or delete the sole evidence copy. Expect concurrent edits: reread root/issue before writes and preserve others' contributions.
