# wf plugin

Everyday workflow automation skills that carry an Initiative from an open-ended idea to agent-executable GitHub issues.

[Sketch](skills/sketch/SKILL.md) owns full code-shape orchestration (one `brainy` sketch screened for design gaps), implementation and accepted-package handoff. [Design](skills/design/SKILL.md) owns Spec, Task and Wayfinder operations through a shared [GitHub reference](skills/design/references/github.md). [The WF installer](install/install.md) sets up baseline labels, including a labels-only repair mode. Spec and task publishing can explicitly fall back to local Markdown, reporting offline or partial publication rather than GitHub success. [research](skills/research/SKILL.md) and [architecture-records](skills/architecture-records/SKILL.md) initialization remain local-document workflows. Other skills' Jira metadata and workflows are unchanged.

[Subagents](install/assets/subagents/SKILL.md) owns WF's model, reasoning effort, and context tier settings. Callers resolve settings before spawning workers, including the registered [`how` agent](agents/how.agent.md) and [`codey` agent](agents/codey.agent.md). Launches outside these workflows use host defaults unless the caller resolves and passes the role settings.

[research](skills/research/SKILL.md) is a router: Wayfinder (chart/resume research maps; `/research wayfinder <prompt-or-map-path>`), How (discovery, tracing, explanation; `how`), Why (git/PR history plus Jira/Confluence; `why`), and Web (official docs, first-party APIs, AWS/Azure; `web`). Route worker prompts are playbook sections only Research spawns; `how` is the registered agent. Workers write the answer; Research presents it with light edits. See [How request guide](docs/research-how-requests.md) for writing strong How requests. The registered [`how` agent](agents/how.agent.md) is read-only codebase exploration based on the VS Code Explore agent, plus deployable and multi-repo targeting, terminal search, and restored NuGet inspection; it returns cited verdicts inline; spawn it for pure lookups. The request is the only input; reports save to the session workspace with links, or to a location the request names.

[`/design grill`](skills/design/SKILL.md) owns session-ledger operations through its [track-ledger reference](skills/design/references/track-ledger.md), including ownership, resumable questions, and pending writes. It loads closing, verification, and external-source procedures on demand from its bundled references. To configure a `grill!` shortcut, point it to `/design grill`.

[Design v2](skills/designv2/SKILL.md) is available through `/designv2 grill`. Its local Librarian discovers governing docs. Research selects the route for fact lookups. The interview uses a dedicated session ledger.

Its interview asks one ready question at a time, with a recommendation phrased for "yes" to accept, then waits for the answer. Dependent questions wait for settled prerequisites. Wayfinder separates destination discovery from breadth-first frontier coverage. Inline recording and user-controlled closure remain unchanged.

[architecture-records](skills/architecture-records/SKILL.md) owns architecture records, rendering, initialization, and index mechanics. Routes are `define-concept`, `doctor`, `adr`, `building-block`, `deployment-view`, `term`, `concept-body`, `concept-record`, `decision-bullet`, `initialize`, and `index`. The index route takes `load`, `scan`, `trigger`, `ensure-section`, `sync-row`, or `sync-deployment`; row mutations use `rowAction`. The two render-only routes never save files or update indexes. Explicit routes take precedence; existing record mode inputs remain aliases, clear natural-language requests route automatically, and ambiguous requests prompt for the intended artifact. [`define-concept`](skills/architecture-records/README.md) owns Concept discovery and questioning; `doctor` checks ADRs, Concepts, building blocks, and indexes against evidence; recording settled knowledge does not repeat the interview. `/research wayfinder` charts research and hypothesis topics.

The [HLD route](skills/design/SKILL.md) renders slice decision bullets from its bundled decision reference, without invoking the recording skill.

[github](skills/github/SKILL.md) provides Git conventions and one CLI for Git and GitHub operations. [Review](skills/review/SKILL.md) routes PR code review, exploratory testing, comment follow-up, blast radius, test gaps, and human-led review through one skill. Use `/design review` to review a technical design for gaps and implementation readiness.

## Skill flow

1. **Discovery loop** — [`/design wayfinder`](skills/design/SKILL.md) alternates human decisions with autonomous helpers. Confirm the destination, then interview breadth-first one question at a time. Check for a clear one-session effort before map/worktree setup. Root Not yet specified holds concerns too vague to frame as a topic; child issues own precise questions/risks and progress. Helpers use their own worker dispatch. Git skill worktrees isolate source sketches/mutating checks. Contract design retains 3+ interface options and individual rationales until user selection; only the chosen package and considered-option notes merge locally. Research evidence stays local; embedded Challenge has no dedicated tracking issue. Supported conclusions update `docs/ongoing/`; Open Questions belong to users during presentation. No automatic push/PR. Explicit `/design publish-hld` publishes the HLD page only, without evidence appendices, research subpages or report/sketch attachments. Smaller efforts can use `/design grill`, followed by a requested Spec or HLD handoff.
2. **Spec synthesis** — `/design spec` synthesizes a spec from resolved decisions or a Grill conversation; Wayfinder maintains HLD output directly; standalone Spec synthesis remains a separate requested handoff; a spec can feed `/design tasks` directly or go on into design synthesis.
3. **Design synthesis** — `/design hld` combines resolved Wayfinder decisions and one or more specs into an authoritative feature design, reconciling capabilities and merging stronger evidence into an existing design.
4. **Story breakdown** — `/factory-mode stories` ([Stories playbook](install/assets/factory-mode/playbooks/stories.md), installed per repo) accepts requirements, `/design spec` output, or `/design hld` output and assembles an approved ordered story list with numbered headings, dependencies, and Jira metadata; it runs [`polish`](skills/polish/SKILL.md) using the `story` route once per approved row. Use `/polish story` for a standalone User story.
5. **Story hardening** — `/design grill` interviews and sharpens each story, run once per story.
6. **Task breakdown** — `/design tasks` proposes implementation slices from a spec and creates GitHub sub-issues after approval.

```mermaid
%%{init: {'themeVariables': {'lineColor': '#8b949e'}}}%%
%% diagram-id: wf-idea-to-implementation-swimlane
swimlane-beta TB
  accTitle: Idea to implementation responsibility
  accDescr: Shows discovery choosing a simple or complex path, each producing a spec that swarm turns into an implementation.

  subgraph discovery [Discovery]
    idea([Idea])
    resolve[1 - Resolve unknowns<br/>/design wayfinder or /design grill]
    choosePath{2 - Choose path}
  end

  subgraph simple [Simple path - SMPL]
    sketchFirst{2a.1 - Sketch code first?}
    smplArchitect[2a.1a.1 - /sketch<br/>code sketch]
    smplToSpec[2a.2 - /design spec]
    smplSpec[(2a.3 - Spec)]
  end

  subgraph complex [Complex path - CMPLX]
    toZdesign[2b.1 - design hld<br/>synthesize or merge feature design]
    design[(2b.2 - Feature design)]
    toStories[2b.3 - factory-mode stories<br/>assemble design into stories]
    cmplxArchitect[2b.4 - /sketch<br/>for each story]
    cmplxToSpec[2b.5 - /design spec]
    cmplxSpec[(2b.6 - Spec)]
  end

  subgraph implementation [Implementation]
    implementSpec[3 - swarm<br/>parallel]
    done([Implementation])
  end

  idea --> resolve -->|no unknowns left| choosePath
  choosePath -->|simple| sketchFirst
  sketchFirst -->|no| smplToSpec
  sketchFirst -->|yes| smplArchitect --> smplToSpec
  smplToSpec --> smplSpec --> implementSpec
  choosePath -->|complex| toZdesign --> design --> toStories --> cmplxArchitect --> cmplxToSpec --> cmplxSpec --> implementSpec
  implementSpec --> done

  classDef default fill:#242424,stroke:#8b949e,color:#c9d1d9,stroke-width:1px
```

### Design and story breakdown

Resolves unknowns with `/design wayfinder` (maintains an HLD throughout discovery) or `/design grill` (one session, followed by requested `/design hld` synthesis), then breaks the design into User stories with `/factory-mode stories`.

```mermaid
%%{init: {'themeVariables': {'lineColor': '#8b949e'}}}%%
%% diagram-id: wf-design-to-stories-swimlane
swimlane-beta TB
  accTitle: Design and story breakdown responsibility
  accDescr: Shows unknowns resolved by /design wayfinder or /design grill, a feature design synthesized by design hld, and the design broken down into User stories by the factory-mode Stories playbook.

  subgraph discovery [Discovery]
    idea([Idea])
    effortSize{1 - Fits one session?}
    wayfinder[1a.1 - /design wayfinder<br/>maintain HLD and resolve topics]
    grillDesign[1b.1 - /design grill<br/>interview in one session]
  end

  subgraph design [Design]
    toZdesign[2 - design hld<br/>synthesize or merge feature design]
    designDoc[(3 - Feature design)]
  end

  subgraph breakdown [Story breakdown]
    toStories[4 - factory-mode stories<br/>assemble ordered story list]
    draftStory[[5 - write story<br/>once per approved row]]
    stories[/6 - User stories/]
    done([Stories ready])
  end

  idea --> effortSize
  effortSize -->|no| wayfinder -->|no unknowns left| toZdesign
  effortSize -->|yes| grillDesign -->|no unknowns left| toZdesign
  toZdesign --> designDoc -->|design| toStories --> draftStory --> stories --> done

  classDef default fill:#242424,stroke:#8b949e,color:#c9d1d9,stroke-width:1px
```

### Story to implementation

Starts from one existing User story: `/sharpen sharpen` hardens it, `/sketch` sketches the code and hands it to `/design spec`, then `/swarm` implements it.

```mermaid
%%{init: {'themeVariables': {'lineColor': '#8b949e'}}}%%
%% diagram-id: wf-story-to-implementation-swimlane
swimlane-beta TB
  accTitle: Story to implementation responsibility
  accDescr: Shows one User story sharpened, sketched by the sketch skill, turned into a spec, and implemented by swarm.

  subgraph story [Story hardening]
    userStory([User story])
    sharpen[1 - sharpen]
  end

  subgraph design [Design]
    sketchSkill[2 - /sketch<br/>code sketch and handoff]
    toSpec[3 - /design spec]
    spec[(4 - Spec)]
  end

  subgraph implementation [Implementation]
    implementSpec[5 - swarm]
    done([Implementation])
  end

  userStory --> sharpen -->|sharpened story| sketchSkill --> toSpec --> spec -->|spec| implementSpec --> done

  classDef default fill:#242424,stroke:#8b949e,color:#c9d1d9,stroke-width:1px
```

### Story to direct implementation

Starts from one existing User story with no spec: `/sharpen sharpen` hardens it, `/sketch` sketches the code, and its default path builds against the accepted sketch in the current branch. It commits the scaffold first, then fills in code, surfacing every deviation from the sketch. If the same friction keeps coming back, it scraps the sketch and re-runs the design. Taking the sketch to `/design spec` at the checkpoint creates the spec and follows Story to implementation.

```mermaid
%%{init: {'themeVariables': {'lineColor': '#8b949e'}}}%%
%% diagram-id: wf-story-to-direct-implementation-swimlane
swimlane-beta TB
  accTitle: Story to direct implementation responsibility
  accDescr: Shows one User story sharpened, sketched, reviewed and implemented by the sketch skill against the accepted sketch, with scrap and redesign on repeated friction.

  subgraph story [Story hardening]
    userStory([User story])
    sharpen[1 - sharpen]
  end

  subgraph design [Design]
    sketch[2 - /sketch<br/>ground and sketch]
    review{3 - optional checkpoint<br/>reply?}
    specFlow([Story to implementation flow])
  end

  subgraph implementation [Implementation]
    scaffold[4 - /sketch implement<br/>scaffold commit]
    fillIn[5 - Fill in code against sketch<br/>surface deviations]
    friction{6 - Repeated friction?}
    done([Implementation])
    scrap[6a.1 - Scrap sketch<br/>re-ground and subtract]
    loopBack([Next iteration - back to step 2])
  end

  userStory --> sharpen -->|sharpened story| sketch --> review
  review -->|accept| scaffold --> fillIn --> friction
  friction -->|no| done
  review -->|handoff| specFlow
  friction -->|yes| scrap --> loopBack

  classDef default fill:#242424,stroke:#8b949e,color:#c9d1d9,stroke-width:1px
```

## Skills

[Coding](install/assets/coding/SKILL.md) is installed at project scope and loads code style rules and architectural practices on demand.

[Lovable](skills/lovable/README.md) provides one interactive workflow for reference-driven React design, component and architecture selection, optional prototypes and approved bootstrap.

| Task | Entry |
|---|---|
| Architecture, behavior, or code diagrams | `/doc-diagram <diagram type>` with optional current or delta mode |
| Check architecture currency | `/architecture-records route: doctor` |
| Define a Concept | `/architecture-records route: define-concept` |
| Initialize docs | `/architecture-records route: initialize` |
| Story, bug report, or TOI | `/polish story`, `/polish bug`, `/polish toi` |
| Lovable frontend design and React bootstrap | `/lovable` |
| High-level feature design | `/design hld` |
| Split one PR into draft layers | [GitHub: Stack a PR](skills/github/SKILL.md) |
| Jira work items, Confluence pages, and Atlassian setup | [`/atlassian`](skills/atlassian/SKILL.md) and `/atlassian install` |
| Deepen a task prompt | `/sharpen sharpen` |
| Restate your ask in the agent's own words | `/sharpen in your own words` |

Diagram examples: [architecture](skills/doc-diagram/examples/architecture.md), [behavior](skills/doc-diagram/examples/behavior.md), and [code](skills/doc-diagram/examples/code.md).

| Group | Skills |
|---|---|
| Discovery and research | `architecture-records` (`define-concept`), `prototype`, `challenge`, agent `how`, `research` (route roles `why`, `web`; spawns `how`) |
| Design and backlog | `sketch`; `design` (`grill`, `hld`, `publish-hld`, `spec`, `tasks`, `wayfinder`, `review`); `factory-mode` Stories playbook (repo-level) |
| Documentation and drafting | `doc-contracts`, `doc-diagram`, `polish`, `sharpen`, `architecture-records`, `suggest` |
| Implementation and tooling | `diagnosing-bugs`, `github`, `swarm`, `principles`, `show-me-your-work`, `subagents` |

Research Wayfinder confirms the destination, then interviews breadth-first one question at a time directly in session, without Decision topics. Clear one-session efforts can choose standalone research before map/worktree setup. Mapped efforts keep coarse fog in the GitHub root, precise questions/risks in explicitly approved sub-issues, and uncreated proposals in retained drafts/pending state. It maintains `docs/ongoing/<slug>-research.md` on `wayfinder/<slug>`, gathers reports in owned `research/<slug>` worktrees, and retains experiment prototypes in `prototype/<slug>` until exact-payload approval. Evidence routes retain their standalone delivery defaults. Results and the Bottom line update incrementally; no automatic push, PR, base merge or Confluence publication.

## Artifact authoring

[`polish`](skills/polish/SKILL.md) owns prose, work item and document routes; its prose routes are `tighten` (alias `unslop`), `guide`, `steps`, `findings`, `github` and `message`. Its work item routes are `story`, `task` and `bug`; its document routes are `spec`, `hld`, `toi`, `research`, `bottom-line`, `root-cause` and `doc`. Users type `/polish <route> [draft|update|normalize]`; callers name the route. The separate [`sharpen`](skills/sharpen/SKILL.md) skill has `in your own words` and `sharpen` routes for prompt work, triggered by "in your own words" and "sharpen". `doc` selects a tutorial, how-to, reference or explanation template block, with conditional sections and optional troubleshooting. It applies the `guide` route to page prose and the `steps` route to procedural blocks in the same session, without reloading the skill. Research report rendering reuses the bottom-line procedure internally. Research and Diagnosing Bugs retain investigation and confirmation; the document writer consumes supplied evidence. `polish` owns the templates and requirements instructions, including normalization. Design and Implement supply decisions, task scope and evidence, then invoke the authoring route. They retain workflow approvals, dependencies, integration and publishing. GitHub issues and Jira work items are destinations for the same artifact types.
