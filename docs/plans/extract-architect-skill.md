# Extract Architect skill

## Goal

Separate Architect orchestration from Design procedures. Move design red flags to Principles as Screen design red flags; retain rationale as part of the sketch contract. Preserve existing behavior.

## Dependencies

```mermaid
flowchart TD
    F[Factory Mode] --> A[Architect skill]
    A -->|sketch route via runner| D[Design skill]
    A -->|spec route| D
    A -->|Independent screening| P[Principles skill]
    A --> R[Research skill]
    A --> C[Challenge this skill]
    D --> S[Sketch playbook]
    S --> K[Sketch contract]
    K --> T[Rationale template]
    S -->|Screen design red flags| P
    P --> G[Screen design red flags]
```

## Target structure

```text
plugins/wf/skills/
├── architect/
│   ├── SKILL.md
│   └── references/
│       ├── runner-prompt.md
│       ├── repo-docs-scan.md
│       └── evidence-routing.md
├── design/
│   ├── SKILL.md
│   ├── playbooks/
│   │   ├── sketch.md
│   │   └── spec.md
│   └── references/
│       ├── sketch-contract.md
│       └── rationale.template.md
└── principles/
    ├── SKILL.md
    └── principles/
        └── screen-design-red-flags.md
```

Unlisted files and routes remain unchanged.

## Skill contracts

| Caller | Callee | Inputs | Outputs |
|---|---|---|---|
| Factory Mode | Architect | Requirements, routing inputs, design-only handoff, caller-auto, optional checkpoint | Verified spec ref and artifact paths |
| Architect runner | Design, route `sketch` | Candidate context, task, grounding, docs index, selected principles, isolated checkout, assigned output path | Rationale, module map, language-native sketch files or blocker |
| Architect screening | Principles | Screen design red flags, selected design principles | Applied screening criteria |
| Architect handoff | Design, route `spec` | Accepted synthesis package, requirements, decisions, evidence, routing inputs, caller-auto if supplied | Verified spec ref and artifact paths |
| Design sketch | Principles | Screen design red flags and applicable principles | Applied sketch criteria |

Design owns its internal resources. Architect does not read Design's playbooks, templates or reference files directly. Design does not invoke Architect; an explicit subsequent user request may start Architect with a completed standalone sketch.

## Implementation

- [ ] Move Architect playbook into `architect/SKILL.md`; relocate Architect-specific options, orchestration, docs scan, runner prompt, and evidence routing. Check other consumers before moving shared references.
- [ ] Preserve Ground, Sketch, Review, Spec handoff, Implement and Scrap phases; default implementation, opt-in checkpoint, one initial runner, bounded fresh-runner retries, docs drift handling, and parent-owned screening.
- [ ] Replace runner's direct reads of Design internals with the Design skill, route `sketch`, candidate context. Preserve worker isolation, no nested subagents or Research, and independent principle loading.
- [ ] Define candidate sketch inputs and outputs in Design. Preserve standalone and Wayfinder contexts. Keep sketch contract and rationale template internal; retain candidate-specific synthesis decision and principles-applied output where required.
- [ ] Move `design/references/red-flags.md` to `principles/principles/screen-design-red-flags.md`. Rename the principle heading to `Screen design red flags`. Remove sketch-specific wording and workflow-specific instructions from the principle body; move Architect-specific screening and sketch instructions to `architect/SKILL.md`. Keep only `Screen designs and code sketches for these red flags.` as the opening instruction in the principle; do not repeat it in Architect. Keep `Revise or reject the sketch when a red flag is found.` in Architect; preserve its screening-before-completion obligation in the existing workflow without repeating the principle's opening instruction. The principle otherwise contains only reusable red flags and their corrective guidance, independent of any skill, route or artifact. Preserve the existing Design sketch route's self-screening obligation separately. Preserve all eight checks: shallow module, information leakage, temporal decomposition, pass-through method, split ownership, two ways to do one task, importable internals, hand-synced list.
- [ ] Index Screen design red flags in Principles: load when creating or reviewing code shape, module boundaries or interfaces. Replace direct red-flags file reads with Principles skill calls in sketch generation, Architect screening and correction rounds. Remove redundant references; defer consolidation with other principles.
- [ ] Keep existing `tmp/design-<slug>/` and `synthesis/` artifact contract; pass exact paths across skill boundaries. Spec accepts the completed, accepted package independently of its producer. Preserve approval and caller-auto semantics.
- [ ] Remove Architect route, options and trigger wording from Design. Update explicit sketch routing, follow-up instructions, conditional resources and shared rules. Preserve standalone Sketch, Wayfinder, Grill, HLD, Publish HLD, Spec, Tasks and Review.
- [ ] Update Factory Mode feature and execution references, Subagents role ownership, README diagrams, skill discovery/installation metadata if required, tests and other active callers. Ignore `_backup/` and `_in-progress/`.

## Verification

- No stale `design architect` invocations or links to moved files in active repository content.
- No direct Architect reads of Design internal resources, or Design-to-Architect skill calls.
- All eight red flags preserved under Screen design red flags; its body contains no sketch-specific workflow instructions and starts with `Screen designs and code sketches for these red flags.`; Architect owns the remaining relocated instructions without duplicating that sentence. Both sketch and independent Architect screening load it through Principles.
- Candidate, standalone and Wayfinder sketch behavior preserved; accepted artifact package and Spec publication contract unchanged.
- Verify default implementation, checkpoint, design-only handoff, caller-auto, runner failure and retry, correction and scrap paths.
- Run relevant skill tests, repository consistency, Markdown lint and installer/discovery checks.

## Scope decisions

No new Design screening route. Keep rationale template with Sketch. Preserve behavior rather than redesigning orchestration or consolidating principles in this change.
