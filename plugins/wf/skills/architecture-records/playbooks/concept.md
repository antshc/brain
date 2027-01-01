# Concept

Render or record **one shared approach** governing multiple building blocks. Use the selected route:

- `concept-body`: follow **Body** through **Quality gate**, then return the body and kind. MUST NOT write files, name records, sync indexes, invoke a recording skill, or switch routes.
- `concept-record`: follow the recording sections below; apply **Body** through **Quality gate** when rendering or revising. Reuse a compliant body supplied by the caller without rendering or interviewing again. Write the record and its index row in the same change.

All sections outside **Body** through **Quality gate** apply only to `concept-record`.

## Where the rule belongs

Runs first, before the Concept gate. Most rules that reach this skill belong somewhere else, and a rule filed in the wrong home is read at the wrong moment — a wording rule buried in a Concept fires during design and stays silent while the file is being written.

Split on **when the rule is needed**:

| The rule answers | Home | Written by |
|---|---|---|
| how a shared business process, implementation, or operational policy governs several building blocks | Concept, `docs/concepts/` | this skill — continue below |
| which approach was chosen and its structural decisions | Concept, `docs/concepts/` | this skill — continue below |
| why it was chosen, and the rejected alternatives | standalone ADR linking to the Concept, or feature design when it fails the ADR gate | return control to the router for **Select and load** with route `adr`; otherwise session ledger / feature design |
| how to word, name, format, or lay out the file being written | an instructions file under `.github/instructions/`, scoped by `applyTo` | edit that file directly |
| what a contested term means | glossary, `GLOSSARY.md` | return control to the router for **Select and load**, route `term` |
| which command, path, or version this one repo uses | the repo's own convention file or memory | edit that file directly |

Two tests settle most cases:

- **Is it reusable inside this system?** Reusable means the next implementer in this system's scope follows the same decided approach. It does not mean the text is portable to other systems — keep what makes it specific. A command, path, or setting alone → a convention file.
- **Is it needed while deciding, or while typing?** Deciding → a record. Typing → write-time guidance, which loads automatically through `applyTo` at the moment it applies.

A rule can be shared across the system *and* have a write-time counterpart. Record the rule once as a Concept, and let the instructions file carry only the wording, naming, or layout that follows from it.

## When to write a Concept

Write one only when all three are true:

1. **Crosscutting** — a business process, structural pattern, or operational policy applies to multiple building blocks or workflows, not just one feature.
2. **Reusable** — the next implementer in this system's scope follows the same decided approach.
3. **Consequential** — it guides a meaningful design or operational choice and can be checked against behavior, code, tests, or configuration.

If any of the three is missing, skip the Concept — route it by *Where the rule belongs* above.

## Extend or create

Runs before any write. A near-duplicate record is worse than a longer one: it splits a decision area across two files instead of sharpening one.

1. Apply **Scan and match** over the `Crosscutting Concepts` table with this rule's surface — its terms and the paths it governs.
2. A matched record's scope already covers this decision area → **extend it**: apply **Grounding** and **Body** through **Quality gate** for a body change and sharpen its `default` or `trigger` when needed. Resync its row via **Sync index row**. Stop here.
3. No match covers the area → **create** a new Concept.

## Lazy creation

Create `docs/concepts/` when the first Concept is ready — not before; do nothing if it exists.

## Record identity

A record is named `docs/concepts/{{kind}}-{{slug}}.md`. `{{kind}}` is the selected body template's kind — `dom`, `str`, or `ops` — so the directory listing groups the families; `{{slug}}` is the title in kebab-case. For `dom`, the title is the Business Capability the page covers, so the slug is that capability in kebab-case. Sharpen the slug when a name is already taken; the identity carries no counter, so nothing has to be renumbered.

A record carries no frontmatter — it opens directly with `# {{conceptTitle}}`.

## Grounding

Runs before Body. Give every rule a source and check it by that source:

| Rule source | Check | Record shows it as |
|---|---|---|
| **Implemented** — target code exists | *Use `subagents` skill: select `lookup` profile.* Spawn a built-in `explore` agent with the rule's bounded, read-only lookup and its output shape, `path:line` evidence. Blocked lookup → record it and continue independent rules. Code contradicts the rule → stop; ask the user which wins. | Rule backed by current evidence |
| **Decided** — target code does not exist yet | Decision comes from the user, the caller, or an ADR. Do not search for an implementation; do not mark it `not verified`. | Rule backed by the cited decision |
| **Ported** — rule comes from another project | Restate it in the target's stack and conventions; it then counts as Implemented or Decided. | Per the resulting source |

For ported content:

- Remove every source-stack detail (e.g. `npm run typecheck`, a JS-specific path, a tool the target does not use). Replace it with the target's equivalent, or lift it to the decision: "MUST run the project's configured verification commands before commit from the code not the prompt text."
- Rewrite source-project examples to match how the target implements the concept — its language, structure, and rules — not a syntax translation.
- Keep a source-project parameter (marker, prefix, signal, name) only when the target's code uses it or the user confirms the target chose it; otherwise use the target's own equivalent or drop it.

**Gate:** every rule has code or a decision behind it; no ported record keeps a source-stack detail.

## Body

Choose by the shared concern, not the component where it was found; return control to the router for **Resource map** to load only the selected template. Return the chosen row's **kind** with the body.

| Concern | Kind | Template |
|---|---|---|
| Business capabilities — the actions that deliver them, and how each ends | `dom` | `domain-business-process.md` already selected and loaded by the router |
| Architecture/design patterns (including codebase-specific patterns), domain rules, user-facing validation, transactions, persistence, caching, concurrency, integration | `str` | `structure-implementation.md` already selected and loaded by the router |
| Security, error handling, testing, configuration, migration, installation, logging, disaster recovery, domain safety, runtime safety or batch operations | `ops` | `structure-implementation.md` already selected and loaded by the router |

Keep one concept per page and aim for one page. Describe a shared approach that governs multiple building blocks; name the affected scope and the conditions under which it applies. If the subject crosses categories, select the template that explains its governing rule best; link related concepts instead of duplicating obligations. Show **how** it works with one representative scenario, code or test anchor where useful. Omit optional sections and inapplicable template prompts.

Every kind has the same `##` headings in order: `Why`, `How it works`, `Seed`, `Forks`, `Blind spots`, `Traps`.

Extending a record in an older format converts the whole record to the trail structure. Every existing explanation and obligation lands in a section; report anything dropped and why, never drop one silently. Recover explanation from the record's history when an earlier conversion dropped it. Repair index row anchors and links that pointed to removed headings. Do not convert records that are not being extended.

## Trail body

Applies to every kind. The record first explains the concept, then guides code exploration; the reader fills the gaps from code. Aim for at most 650 words, diagram source excluded. This budget replaces the one-page aim.

- **Why:** the force in this system that created the concept and what breaks without it.
- **How it works:** the intended design (`dom`: behaviour; `ops`: policy) as present-tense facts: the idea, boundaries and lifecycle, one fact per bullet. Use `never` for a boundary and `because` when the reason is not obvious; no `MUST` or `SHOULD` lists. Put decisions in `Forks` and non-code places in `Blind spots`, not here.
- **Exceptions:** an approved exception sits next to the statement it overrides; an unapproved difference is a Trap.
- **Explanation test:** a reader understands the concept from `Why` and `How it works` alone. Keep them even where code shows *what*, because code does not show why or which parts are intended.
- **Admission, `Seed` onwards:** keep a line only if an agent tracing the Seed would miss or misjudge it.
- **Stability:** keep a line only if a rename, move, or refactor would not change it; prefer role words to type names.
- **Banned:** paths, line numbers, method names, member lists, tunable values, code samples, commands, drift lists. Keep commands, procedures and growing inventories in a linked runbook or code.
- **Seed:** a living type whose references reach the slots the concept governs. Trace it and its registrations before writing; include that trace in the **Grounding** lookup.
- **Forks:** decisions the reader must make from the task; each answer names its consequence.
- **Blind spots:** governed slots the trace does not reach, such as non-code files, other branches, deliberate absences. Put operational consequences as an action ("flag it"), not a description.
- **Traps:** where the Seed or its neighbours differ from the intended design, or carry quirks not to copy. Name the quirk, not a list of offenders.
- **Diagrams:** optional, in `How it works` only, where flow, order, or handoffs read better drawn than told; `Forks` stays a table. A diagram replaces the text it expresses; boundaries, reasons, fixed sentences and links stay text. *Use `doc-diagram` skill: select the Mermaid diagram type that best represents the concept, then create it.*
- **Search tokens:** backticked text is literal and resolves in the codebase, or is a decided name.

## Record the house variant

- Name the general pattern in at most one sentence, with at most one link to an external reference. Do not explain it further.
- Every other paragraph or line states something this system decided: a bound, a trigger, a state store, a signal, a naming scheme, or an owner.
- **Test:** a sentence that could appear unchanged in a blog post about the pattern → cut it.

## Decisions, not parameters

`How it works` and `Forks` state each decision that shapes the design and leave out values that can change without changing it. Test each candidate: *would changing it require changing the design?*

- **Yes → decision, belongs in `How it works` or `Forks`.** E.g. the loop is driven by orchestrator code, not the prompt or a self-looping agent; code, not an agent signal, decides when to stop (spec has no actionable issues); one unit of work is one spec; attempts are bounded per spec by a persisted counter that resets when the spec's issues resolve; the agent is invoked through a skill command.
- **No → parameter, stays in code or config.** E.g. `max_executions = 3`, alias `yolo`, a log path, a commit prefix.

Cite the decision, not the value: "the loop runs in orchestrator code, never in the prompt", "attempts per spec are bounded by a configurable counter persisted across runs" — never "stops after 3 iterations".

## Variants

State only chosen approaches. A variant actually in use is a `Forks` row, its question the selection condition. An option not chosen belongs in an ADR, which links to the Concept; never write "the strategy is replaceable".

## Naming

- **Allowed:** class, interface, and type names that carry a rule or seed a search (e.g. `IssueFilter`, `ExecutionLog`, `AIAgent`); governed contract names (e.g. skill command `/ralph:dev`).
- **Not allowed:** file paths, directories, modules or namespaces, line numbers; method and function names — name the class and describe the behavior.
- **Links:** never link a skill, instruction file or KB; name skill guidance in prose, because it loads when needed.
- **Greenfield:** name a class only when a decision fixed that name; otherwise describe its role ("the actionable-issue filter") and add the name once the code exists.

## Terminology

Use the project glossary's terms and the exact state, status, and operation names the contracts or source use. A name alone never establishes behavior — read what it does.

## Evidence

A Concept states settled behavior. Resolve open questions, alternatives, and recommendations before writing, and keep a codebase observation out of the normative rules until a decision makes it policy.

Verify every Implemented claim against current contracts, source, and tests; a Decided rule (target code does not exist yet; decision from the user, caller, or an ADR) needs no implementation check. Write `not verified` rather than claiming an implementation is absent — an absence claim is earned only by searching the complete owning repository, and it goes stale the moment someone adds the thing.

## Quality gate

- Every `How it works` bullet and table row is one checkable statement, shared across the governed scope.
- `Why` names the problem in this system, not the problem in general.
- The record is understood from `Why` and `How it works` alone.
- Every such statement relies on at least one decision of this system (bound, trigger, state store, signal, naming scheme, owner) or a governed name.
- Every such statement, `Forks` row, and `Blind spots` bullet has supporting implementation evidence, reads `not verified`, or is Decided for code that does not exist yet.
- No such statement states a tunable value; no unchosen option or variant without a selection condition remains.
- The Seed was traced, or reads `No seed yet`; every backticked search token resolves in the codebase or is a decided name.
- A diagram duplicates no text and passes the `doc-diagram` checks.
- A converted record loses no explanation or obligation silently.
- No file path, directory, namespace, line number, or method name appears in the body.
- A `dom` page covers one business capability; each action has its own trigger and business outcome, named by a term that survives a refactor.
- Process, state, and operation names match project terminology exactly.
- Unverified coverage reads `not verified`; nothing claims an absence the search did not establish.
- No placeholder, open question, contradictory transition, or speculative claim remains.

## Authoring the index row

A Concept governing multiple building blocks is indexed in `ARCHITECTURE.md`'s `Crosscutting Concepts` table — the row below. A Concept that applies to exactly one Building block is indexed in that block's own `Concepts` table inside its `docs/building-blocks/{{slug}}.md` record instead (or its repository's own Crosscutting Concepts when that repository documents itself) — same authoring rules, different table; never both.

The `ARCHITECTURE.md` row (or the block's row) is authored directly by this skill, not projected from the record — the record carries nothing to project.

1. `title` is the `#` heading text, used as the record-name column linked to the record path.
2. Author `summary` — 1-3 human-readable sentences (≤ 300 characters linked, ≤ 1000 unlinked) describing what the Concept covers and the design information it holds; links only to other resources, never to the record itself. Trigger and Default stay in the hidden comment.
3. Use the already-loaded index defaults contract and author `default` under its contract. A caller-supplied, user-confirmed `default` (from `architecture-records`, route `define-concept`) is used verbatim after the contract check; report a mismatch rather than silently rewriting it.
4. Derive the Trigger condition: Apply **Generate trigger condition**, passing the rendered body as `{{recordContent}}` and the authored default as `{{rowValues}}`. Confirm every clause's applicability is discoverable.
5. Apply **Ensure section exists** for `Crosscutting Concepts`, then its **Sync index row** with `{{rowMetadata}}` = `title` and the `Summary` cell `{{summary}} <!-- Trigger: {{triggerCondition}}. Default: {{default}} -->` — never edit the table in `ARCHITECTURE.md` directly.

Superseding or retiring a Concept applies the marker to its index row via the same **Sync index row** call; the record itself carries no status field.

## Approval gate

- **Explicit direct request** ("record a Concept for X") — approval is already given; draft and write immediately.
- **Invoked by `architecture-records`, route `define-concept`** — its questioning confirmation settled the concept. Write immediately without a second prompt.
- **Invoked by `/design grill`** — the caller already owns the decision to record, whether it came from the user's answer or from the caller's own assumption. Write immediately; never stop to offer, confirm, or defer. The user reviews the result in `git diff`.
