# Wayfinder skill

| Request | Outcome |
|---|---|
| `/wayfinder hld <idea>` | Living HLD; Design Grill and Design HLD authoring |
| `/wayfinder research <question>` | Living research report; direct questions and Polish Research authoring |
| `/wayfinder <map URL>` | Resume persisted mode |

Both modes alternate human decisions and autonomous evidence. GitHub tracks discovery; one local document reflects supported conclusions. Research mode allows Research and Experiment topics; HLD also allows Decision, Task and Contract design. Neither implements or publishes automatically.

## HLD mode flow

### Alternating loop

```mermaid
%% diagram-id: design-wayfinder-to-confluence-flow
flowchart TD
    start(["Living HLD"])
    setup["1 - Confirm destination"]
    breadth["1a - Separate breadth-first interview; one question at a time"]
    small{"1b - Clear one-session effort with no coarse fog?"}
    handoff(["Ask continuation; wait before setup"])
    mapped["1c - Set up mapped HLD and approved issues"]
    grill[["2 - Human decisions through Grill"]]
    fog["3 - Update root Not yet specified fog"]
    helpers[["4 - Fog solving"]]
    sync["5 - Reconcile progress and supported HLD conclusions"]
    next{"6 - Next ready work?"}
    technical(["Next iteration - back to step 4"])
    human(["Next iteration - back to step 2"])
    blocked(["Pause with blocker and next action"])
    ready["6d.1 - Report design readiness"]
    publish[["6d.2 - Publish HLD page only"]]
    finish(["Confluence HLD"])

    start --> setup --> breadth --> small
    small -- "Yes" --> handoff
    small -- "No" --> mapped --> grill --> fog --> helpers --> sync --> next
    next -- "Technical unknown" --> technical
    next -- "Human choice" --> human
    next -- "Prerequisite missing" --> blocked
    next -- "Scope covered" --> ready
    ready -. "User requests publication" .-> publish
    publish --> finish

    classDef default fill:#242424,stroke:#8b949e,color:#c9d1d9,stroke-width:1px
```

Destination confirmation is followed by a separate breadth-first interview. Clear one-session efforts may continue standalone, by user choice. Mapped efforts save proposed issue drafts and request explicit approval before issue creation or evidence dispatch.

### Fog solving

```mermaid
%% diagram-id: design-wayfinder-fog-solving-flow
flowchart TD
    start(["Fog solving"])
    read["1 - Read unknowns, risks and linked issue progress"]
    select["2 - Select cheapest sufficient helper and bounded question"]
    work["3 - Propose work; user approves work items, or root-owned verification run"]
    spawn[["4 - Run helper skill in Wayfinder session"]]
    verify["5 - Verify findings, artifacts and coverage"]
    outcome{"6 - Evidence and required approval ready?"}
    clear["6a.1 - Record outcome in Decisions so far"]
    update["6a.2 - Update supported HLD conclusions"]
    waitApproval(["Await user approval; retain prototype worktree"])
    remain["6c.1 - Update precise owner or coarse fog and next action"]
    repeat(["Next iteration - back to step 2"])
    finish(["Return to Wayfinder"])

    start --> read --> select --> work --> spawn --> verify --> outcome
    outcome -- "Yes; integrate eligible result" --> clear --> update --> finish
    outcome -- "Prototype approval pending" --> waitApproval
    outcome -- "More investigation needed" --> remain --> repeat

    classDef default fill:#242424,stroke:#8b949e,color:#c9d1d9,stroke-width:1px
```

Precise questions belong to topics or pending proposals; only unframeable concerns remain in root fog. Research and Challenge integrate sufficient evidence automatically; Experiment and Contract payloads wait for explicit approval of the reviewed revision. Challenge verifies on an existing owner/root, never its own topic.

### Contract design

```mermaid
%% diagram-id: design-wayfinder-contract-choice-flow
flowchart TD
    start(["Contract design"])
    options[["1 - Prototype code route options"]]
    retain["2 - Retain 3+ options and individual rationales in worktree"]
    present["3 - Present option packages, comparison and recommendation"]
    choice{"4 - User selects option or agreed hybrid?"}
    wait(["Await user; retain worktree, no merge"])
    payload["4a.1 - Prepare selected package and considered-option notes"]
    merge["4a.2 - Verify and merge selected-only result locally"]
    sync["4a.3 - Synchronize HLD and root; close issue"]
    finish(["Return to Wayfinder"])

    start --> options --> retain --> present --> choice
    choice -- "Selected" --> payload --> merge --> sync --> finish
    choice -- "Pending" --> wait

    classDef default fill:#242424,stroke:#8b949e,color:#c9d1d9,stroke-width:1px
```

Prepare 3+ runnable alternatives with individual rationales; retain candidates until human Choice. Only approved selected artifacts and considered-option notes enter integration history.

## Responsibilities

| Owner | Responsibility |
|---|---|
| User | Scope, preferences, work item/prototype approval, contract choice, risk acceptance and publication |
| Wayfinder | Fog, scheduling, claims, dispatch, integration, synchronization and recovery |
| Research | Cited facts and limits |
| Challenge | Reproducible verification and tested coverage |
| Prototype | Runnable alternatives and experiment evidence |
| Grill / direct interview | Human choices and session state |
| Mode authoring | Supported living document conclusions |
| Git / GitHub | Verified worktrees, commits, merges and tracker operations |

Wayfinder invokes helpers in its own session; helpers own their worker dispatch. Prototype candidates remain in owned worktrees through review. Evidence is local until explicitly published.

## State

| Location | Records |
|---|---|
| Root issue | Destination, document identity, coarse fog, decision index and pending state |
| Child issues | Precise questions/risks, criteria, blockers, claims, results and resolution comments |
| `docs/research/`, `docs/prototype/` | Local reports and runnable proof evidence |
| `docs/ongoing/<initiative-slug>.md` | Living HLD; user Open Questions preserved |
| `docs/ongoing/<initiative-slug>-research.md` | Living research report |

Explicit `/design publish-hld` publishes only the HLD page; evidence remains local.

See [Skill](SKILL.md), [HLD mode](references/hld.md), [Research mode](references/research.md).
