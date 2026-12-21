---
name: wayfinder
disable-model-invocation: true
description: >-
  Chart or resume a GitHub discovery map with a living HLD or research document. Alternate human questions with autonomous research and runnable prototypes. Use for 'wayfinder hld', 'wayfinder research', 'chart a map' or 'resume a map'.
---

# Wayfinder

Resolve decisions, not destination implementation. Wayfinder owns orchestration, tracker state and living document synthesis; evidence workers own their PRs. Only the user merges PRs.

## Modes

`/wayfinder hld <idea>` or `/wayfinder research <question>` charts a map; `/wayfinder <map URL or number> [topic number]` resumes it. Restore the persisted mode; ask on missing or conflicting mode. Read exactly one mode reference:

| Mode | Read |
|---|---|
| HLD | [HLD](references/hld.md) |
| Research | [Research](references/research.md) |

*Use `sharpen` skill: sharpen the supplied request.*

## Map

The GitHub map is canonical: one issue labelled `wayfinder:map`, with topics as native sub-issues (including narrower child topics). Refer to issues by linked titles. The map indexes decisions, rather than duplicating topic evidence or the live issue queue.

```markdown
## Destination
<outcome and completion boundary>

## Notes
<scope, constraints, standing preferences, skills>

## Document and branches
- Mode: <hld | research>
- Initiative: <id, slug, directory>
- Session base: <branch, SHA>
- Wayfinder branch: <branch, worktree, document path>
- Last synchronized: <document SHA, merged PRs>
- Pending: <proposals, root evidence PRs, synchronization>

## Decisions so far
- [<topic title>](link) — <conclusion>

## Not yet specified
<coarse unknowns, impact, what would make them precise>

## Out of scope
<excluded work and reason>
```

Draft review adds a Topics table (title, type, question, parent, blockers, criteria and output) and the proposed issue bodies. GitHub topics carry the precise question, unknown IDs, criteria, blockers, parent link and output destination. Add result and PR links on dispatch; record the supported answer in a resolution comment.

### Artifact locations

Use `docs/ongoing/<initiative-id>-<initiative-slug>/` in the assigned worktree. Explicit initiative ID wins; otherwise use the verified map issue number. Topic IDs are issue numbers. Existing maps retain verified paths.

| Artifact | Relative path |
|---|---|
| HLD | `hld-<initiative-id>-<initiative-slug>.md` |
| Research document | `research-<initiative-id>-<initiative-slug>.md` |
| Review map | `map.md` |
| Research report | `research-<topic-id>-<topic-slug>.md` |
| Multipart report | `research-<topic-id>-<topic-slug>-<part-slug>.md` |
| Prototype / Deep module design | `prototype-<topic-id>-<topic-slug>/` |

Supporting risk evidence stays under the owner's prototype directory, or `prototype-root-<slug>/` for root-owned work. Retain reports, runnable artifacts and probe patches, not production edits. Use exact absolute output paths. Keep recovery and worktree ownership records outside disposable worktrees.

## Ticket types

| Type | Label | Mode | Select when / helper |
|---|---|---|---|
| Research | `wayfinder:research` | AFK | Facts — *Use `research` skill: investigate technical questions.* For each request, explicitly request Human view and a saved report. |
| Prototype | `wayfinder:prototype` | AFK | Runnable behavior or feasibility — *Use `prototype` skill: run a prototype.* |
| Grilling | `wayfinder:grilling` | HITL | Human preferences or trade-offs — *Use `design` skill: resolve decisions through Grill.* |
| Task | `wayfinder:task` | AFK/HITL | Access, data or other prerequisites that unblock a decision. |
| Deep module design | `wayfinder:deep-module-design` | AFK | HLD only — runnable interface alternatives; follow HLD reference. |

Size each topic to one worker session. Task workers do authorized prerequisite work or return a checklist when human action is unavoidable. Supporting risk investigation uses Prototype on the existing topic or root, not a separate tracking issue.

## Fog of war

Ticket precise questions even when blocked; leave only unframeable in-scope concerns in Not yet specified. Preserve stable unknown IDs, provenance, impact and deciding criteria as fog graduates into approved topics. Keep unapproved precise proposals distinct from fog. Reopen invalidated results; retain partial evidence and limits.

Out of scope is not fog. Close mis-scoped topics with linked reasons under Out of scope, not Decisions so far. Revisit exclusions only when the destination changes.

## Chart the map

*Use `design` skill: resolve decisions through Grill.* Ask one ready question at a time; retain ledger, confirmed answers and phase boundaries.

1. Confirm destination, scope, exclusions and evidence needed. Separately explore the frontier breadth-first; frame precise questions, blockers and coarse fog.
2. **Small effort:** clear route, no coarse fog and fits one session → ask whether to continue standalone instead; wait before creating infrastructure.
3. Create the Wayfinder worktree. *Use `git` skill: create `wayfinder/<initiative-slug>` from the captured session base.* Capture harness root, repository and base SHA before switching worktrees.
4. Save the review draft as `map.md` inside the worktree (use a provisional `docs/ongoing/pending-<initiative-slug>/` directory if the ID is unknown). Present map and proposed topics inline and obtain explicit approval of the reviewed revisions. No GitHub writes before approval.
5. Publish the GitHub map, resolve initiative ID, create only approved topics and wire blockers after issue IDs are known. Remove the local review draft once its approved publication is verified; never commit it as a second canonical map.
6. Seed the selected living document, commit and push the Wayfinder branch so PRs can target it. Start approved frontier work.

*Use `github` skill: manage Wayfinder tracker operations.* Require approval for every new or materially changed topic; preserve unchanged approvals and pending proposals. Record reviewed revision, user decision and issue IDs; reconcile interrupted writes before retrying.

## Work through the map

Read the map and [Integration](references/integration.md) on resume or before evidence dispatch. Restore mode, ownership, worktree and pending state. Reconcile merged PRs before scheduling dependent work.

- **Frontier:** open, unclaimed topics with closed blockers and integrated prerequisite evidence. Claim before work; release unresolved topics when awaiting input or merge.
- **AFK:** *Use `subagents` skill: select `reasoner` profile for a skill-capable worker.* Dispatch independent topics in parallel, each with a dedicated worktree pinned to current Wayfinder HEAD. Research uses `research/<topic-slug>`; Prototype and Deep module design use `prototype/<topic-slug>`. Workers invoke the appropriate skill, commit, push, create a PR targeting the Wayfinder branch and verify checks. Only the user merges; do not merge locally, enable auto-merge or require a separate prototype approval.
- **HITL:** work the named or next ready Grilling topic with the user, using Design Grill; do not substitute the agent's preferences for the user's.
- **Reconcile:** synchronize confirmed answers, merged evidence, fog and pending state. Close a topic only once its deciding result is recorded and the document is synchronized. A recommendation is evidence, not an accepted human choice. Propose newly precise topics for approval; continue independent work while PRs await merge.

Report document path, supported conclusions, linked issues and PRs, next human choice and blockers. Finish when destination obligations, fog, topics, pending PRs and synchronization are accounted for. Explicit HLD publication remains separate; never implement the destination or merge into the original session base.
