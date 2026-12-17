# Structure

Frontmatter, composition, skeletons, and file layout of a skill. Design-time composition guidance in this repository lives in `ARCHITECTURE.md`.

## Frontmatter and description

- `name`: lowercase, hyphenated, ≤64 chars, matches folder; join an existing verb-prefix family.
- `disable-model-invocation: true` for user-invoked skills only: zero context load, unreachable by other skills; description is the What sentence only. Model-invoked when an agent must reach it unprompted or another skill invokes it.
- `description`: **what → when → [redirect]**, 60–300 chars (max 1024). What: imperative verb, concrete result. When: `Use for 'phrase', …` with 2–5 phrases users type, one per branch, strongest first. Redirect: ``Not for X → `skill`.`` per overlapping neighbor. Models undertrigger: name contexts, not only explicit requests ("Use whenever …, even if the user does not say X"). Omit process detail. Quoted triggers are unique across all skills; CI runs `.github/scripts/lint_skill_descriptions.py` over `plugins/wf/`.
- **YAML:** use `description: >-` (two-space indent). Never use in a description: em/en dash or ` - `/`--` as punctuation; `<` `>`; `:`; `#`; a leading YAML indicator (`- ? : [ ] { } , & * ! | > ' " % @` or backtick); tabs, line breaks, leading/trailing whitespace. Never use `:` inside a plain scalar.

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
