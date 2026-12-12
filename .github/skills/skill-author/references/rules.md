# Authoring rules

Rules for agent-facing documents: `SKILL.md` and bundled files, `*.agent.md`, instructions, `.crew/` conventions. Repository overrides win. Design-time composition guidance in this repository lives in `ARCHITECTURE.md`.

## Contents

- Wording
- Frontmatter and description
- Skill invocation syntax
- Composition
- Skeletons
- Disclosure and resources
- Steps and completion criteria
- Output contract
- Precision
- Subagents
- Syntax legend
- Evaluation
- Before finishing

## Wording

- **Rule first.** Action first; reason only when it changes interpretation or application.
- **Terse.** No filler; sacrifice grammar for concision. Assume a capable model: delete what it already knows. **No-op test:** delete any sentence that does not change default behavior.
- **Imperative, active.** Read, Run, Report; name the actor when not the agent.
- **Observable.** "Run affected tests and report results", not "make sure it works".
- **Consistent.** One term per concept; one meaning in one place; replace duplicates with pointers.
- **Positive.** State desired behavior; keep prohibitions for hard guardrails, paired with the desired behavior.
- **Normative.** **MUST**/**MUST NOT** for hard rules only; plain imperative for steps; **Prefer**/**SHOULD** for defaults.
- **Leading words.** Anchor behavior with a familiar word (*red*, *tight* loop, *relentless*); repeat the word, not its explanation. Weak words (*be thorough*) are no-ops.
- **Format.** One physical line per paragraph, bullet, or table cell. Cite sections by title without `#`. No time-sensitive facts unless dated.

| Weak | Precise |
|---|---|
| Consider running tests | Run the relevant tests |
| Handle missing dependencies | If the dependency is unavailable, report the blocker |
| Read documentation | Read `references/aws.md` when targeting AWS |
| Find the most important issue | Continue after the first finding |
| Always suggest improvements | Return "No findings." after a complete pass |
| Guess what changed | If the target cannot be inspected, report "incomplete" and the missing evidence |

## Frontmatter and description

- `name`: lowercase, hyphenated, ≤64 chars, matches folder; join an existing verb-prefix family.
- `disable-model-invocation: true` for user-invoked skills only: zero context load, unreachable by other skills; description is the What sentence only. Model-invoked when an agent must reach it unprompted or another skill invokes it.
- `description`: **what → when → [redirect]**, 60–300 chars (max 1024). What: imperative verb, concrete result. When: `Use for 'phrase', …` with 2–5 phrases users type, one per branch, strongest first. Redirect: ``Not for X → `skill`.`` per overlapping neighbor. Models undertrigger: name contexts, not only explicit requests ("Use whenever …, even if the user does not say X"). Omit process detail. Quoted triggers are unique across all skills; CI runs `.github/scripts/lint_skill_descriptions.py` over `plugins/wf/`.
- **YAML:** use `description: >-` (two-space indent). Never use in a description: em/en dash or ` - `/`--` as punctuation; `<` `>`; `:`; `#`; a leading YAML indicator (`- ? : [ ] { } , & * ! | > ' " % @` or backtick); tabs, line breaks, leading/trailing whitespace. Never use `:` inside a plain scalar.

## Skill invocation syntax

Italicize executable calls: a verb that fits the task (Use, Run, Apply, Load), the exact backticked skill identifier followed by `skill`, and a concrete task. Every form loads the skill per the Loading rule below. Items are named parts a skill indexes (principles, rules, checks). Pick the form by what the caller knows:

| Case | Form |
|---|---|
| Simple | *Use the `skill-name` skill to \<task\>.* |
| Route | *Run the `skill-name` skill, route `route-name`, to \<task\>.* Inferred: *…; select the applicable route.* |
| Named items | *Apply `Item A` and `Item B` from the `skill-name` skill to \<decision\>.* |
| Index match | *Apply every item from the `skill-name` skill whose trigger matches this task.* |
| Conditional items | *When a trigger below fires, apply the matching item from the `skill-name` skill.* Then a When → item table. |
| Worker | *In this worker context, load the `skill-name` skill and \<task\>*; parent loading does not count. |
| Distributed items | Declare once in **Load and follow skills** ("each `Apply` of a backticked item in a step loads it through the `skill-name` skill when the step starts"); then steps cite inline: "Apply `Item A`." |

Example (conditional items): *When a trigger below fires, apply the matching principle from the `principles` skill.* `diagnosing` → `Fix root causes`; `before completion` → `Prove it works`.

**Repeated dependencies:** a **Load and follow skills** section names the dependency skills once: "For every call to the `a` or `b` skill, load and follow its skill content in full and the selected route procedure. Read required resources before acting. Reuse complete content already loaded for the same revision." Then use compact calls: *Invoke the `skill-name` skill, route `route-name`, to \<task\>.* Workers without that section in context get standalone calls.

- Item names are exact and backticked, as in the target's index. Re-evaluate index-match, conditional, and distributed items at phase changes. A missing item blocks only its dependent decision.
- Honor an explicit valid route; unknown route → report it and the available routes; never substitute.
- Loading means reading the full skill and selected route procedure through the runtime; names, descriptions, or summaries are not loading. Missing required content blocks dependent work; report it. Reload after context loss or file changes.
- **Placement:** call at the step that needs the skill, behind an observable condition ("Before completion, …"), never only in a preamble; that step's *Done when* includes the skill and selected route fully read.
- **Deterministic triggers:** a skill that must always apply gets a stronger trigger than its description: path-scoped instruction stub (`applyTo` → call), `AGENTS.md` rule, or runtime hook.
- **Rationale:** optional `(because …)` in plain text after the italicized call, applying to every form; one short clause only for a non-obvious skill or route choice, unusual constraint, or required evidence. It explains, never carries requirements: conditions go before the call, mandatory behavior in the call or adjacent constraints. Omit generic benefits.
- Human slash examples, descriptions, and citations keep natural form.

## Composition

Give each skill one phrase of purpose. Default to an inline Workflow; add structure only when needed.

| Need | Structure |
|---|---|
| One short procedure | **Workflow**: ordered steps; step 1 branches when cases differ ("**New?** → …; **Existing?** → …") |
| Repeat-until work (interview, review, validate → fix) | **Loop**: exit condition plus steps every pass runs |
| Situational techniques | **Tactics**: bold-lead lines with observable trigger, action, result; inline when short, `tactics/<name>.md` when bulky or shared |
| Related outcomes with distinct substantial procedures | **Routing** in `SKILL.md`; one `playbooks/<route>.md` per route |
| Output style matters | **Examples**: input → output pairs |
| Knowledge consulted on demand | **Reference** section or `references/` |
| Fillable output | `templates/` |
| Repeated or fragile deterministic work | `scripts/` (Python preferred) |
| Distinct trigger, or behavior several skills need | Separate skill; others invoke it, never restate it |

- **Routing:** `SKILL.md` owns selection and shared invariants; each route has a trigger, playbook, and output contract; state ambiguity, continuation, and combined-request order. Read only the selected playbook. Playbooks never add a second router.
- **Split by sequence** when later steps tempt rushing the current one; hiding steps works only across a real context boundary (handoff or subagent).
- **Templates** own rendering (structure, format); `SKILL.md` owns orchestration.
- Create only justified files and folders. Several same-kind playbooks MAY live in a plural kind folder (`modes/`, `kinds/`), each linked from `SKILL.md`.

## Skeletons

Include only sections that change behavior; order:

- **`SKILL.md`:** frontmatter; one-line scope and writable surface; Inputs (source, required/[optional], missing handling); Constraints; Routing | Workflow | Loop | Tactics | Reference; Examples; Output; Gotchas; Completion criteria.
- **Playbook:** `# Route`; Inputs; Procedure (steps with failure policy and *Done when*); Output; Completion criteria. Applies body Constraints without restating them.
- **Tactic:** `# Name`; Trigger (observable, consumers); Technique; Result (yield, failure policy, hand-back by action name).
- **Constraint line:** **MUST** \<rule\>. \<mechanism\>. Rationale: \<only when non-obvious\>. If \<blocker\>, \<failure policy\>.

## Disclosure and resources

- **Progressive disclosure:** inline shared material; put branch-only material in files behind conditional pointers: "Read `references/aws.md` when targeting AWS".
- **One level deep:** `SKILL.md` links every playbook, tactic, and reference directly with its loading condition; bundled files never load another file (cite headings of already-loaded files instead).
- **Read fully:** read required files in full before dependent work; continue truncated reads to EOF; never preview with `head` or partial ranges.
- Files over 100 lines start with `## Contents` listing every heading.
- **Skill-local:** bundle required files inside the skill; never read or execute another skill's files; invoke the owner instead.
- Paths resolve from the skill base directory, written relative to it (`references/x.md`).
- Hand back by action and exact heading ("Return control for *Frontier check*"), never by file or step number.
- `SKILL.md` body under 300 lines; co-locate a concept's definition, rules, and caveats.
- Record only what the environment cannot show (`package.json`, layout, `--help`): conventions, reasons, gotchas.

## Steps and completion criteria

- End every step with a checkable *Done when*, exhaustive where omissions matter ("every modified model accounted for").
- `## Completion criteria`: observable conditions on files, output, or state; omit when step conditions prove the result; never repeat checks across sections. Never name it Verification, Validation, Testing, or Acceptance criteria.
- No test commands, test paths, or test-only dependencies in a skill.
- **Completeness sweep** (multi-part work only): run last; re-read the request; map every obligation through Requirement → Implementation → Test → Documentation; resolve, ask, or defer explicitly before declaring done.

## Output contract

State artifacts, format, order, location, plus: **No result** ("No findings." after a complete pass), **Incomplete** (what is missing; never guess), **Unverified** (marked separately). Structured responses: field table (meaning, allowed values, empty case), one compact example with every field once, then the failure shape.

## Precision

- Critical rule → constraint, mechanism, rationale if non-obvious, failure behavior; prohibit plausible substitutions explicitly.
- **Failure policy** per critical step: **fail closed** (mandatory mechanism: stop, report), **controlled fallback** (name the alternative), **graceful degradation** (finish independent parts; never claim full success).
- **Degrees of freedom** by risk: exploration and design high (objective, criteria); implementation and testing medium (contracts, required checks); migration and destructive operations low (exact sequence, authorization, safeguards).
- **Gotchas** section only for external tool, API, or platform quirks the agent cannot discover.

## Subagents

Brief subagents in prose: task, scope, inputs, constraints, expected output; pass paths, not copied content, and absolute paths to bundled files. A brief needing a skill names a skill-capable agent (`general-purpose`); forbid edits for read-only work. Codebase lookups use the wf `codebase` agent unwrapped. Never wrap a worker-spawning skill (`research`, `prove`, `challenge-this`) in a subagent; batch claims into one `prove` call.

## Syntax legend

| Syntax | Meaning |
|---|---|
| **bold** | Required rule, label, warning |
| *italic* | Skill invocation |
| `@camelCase` / `set @x to …` | Agent-resolved value / runtime assignment |
| `{{camelCase}}` / `{{x\|hint}}` | Placeholder / placeholder with field guidance |
| `<!-- @: … -->` | Hidden one-line template directive |
| `[optional]` | Optional input |
| `a \| b` | Allowed values |
| `` `literal` `` | Fixed command, path, value |
| `$snake_case` / `$UPPER_SNAKE_CASE` / `${UPPER}` | Shell local / environment / braced variable |

## Evaluation

Evaluation first: run representative tasks without the skill, find the failure, write the smallest fixing instruction, rerun. Judge traces and artifacts, not wording. Test triggers with ~20 prompts (positives, near-miss negatives, sibling requests), several runs each; revise the description against held-out prompts. Also cover correctness, constraint compliance under temptation, recovery, efficiency, and every target model.

## Before finishing

- Frontmatter valid; `name` matches folder; description passes Frontmatter and description.
- `SKILL.md` body under 300 lines; no placeholder or `<!-- @: -->` directive left in a produced skill.
- Every link resolves inside its skill; every conditional file has a direct `SKILL.md` link and loading condition; no loading chains.
- Every route has trigger, procedure, output contract, and selection policy; every tactic has trigger, consumer, result; only justified blocks and files.
- Calls follow Skill invocation syntax; every critical step has a failure policy; every step has *Done when*.
- No duplicate meaning, test commands, or secrets; new plugin registered.
