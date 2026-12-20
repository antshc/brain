# Grill Design

Own the interview and session design state: when to look up, log, ask, or write. Delegate mechanics through the skill contracts below; apply their procedures without restating them.

## Caller dispatch

Standalone and Wayfinder interviews use the same Document discovery and Fact lookup contracts. Wayfinder runs Grill in its own session, retains control, records each actual user answer, and synchronizes root fog and the HLD.

## Scope

Produce **questions** and **records**. Writable surface: `GLOSSARY.md`, `ARCHITECTURE.md`, `docs/adr/**`, `docs/concepts/**`, `docs/building-blocks/**`, and the session ledger. Research owns its session reports. Source code, tests, configuration, and scaffolding **MUST remain read-only** throughout the grill.

**Concepts are consumed, not discovered.** Match, open, and apply existing Concepts; repair wrong defaults, drifted keys, and missing trigger clauses during closing. MUST NOT author or offer new Concepts, or count rule occurrences to discover them. Rules with no existing owner stay in the ledger.

**ADRs are recorded, not offered.** An explicit user answer passing the loaded `adr` route's gate authorizes its same-turn write. A user reversal rewrites that ADR in place through the same route, preserving the previous decision as a rejected option.

**Only the user ends the grill.** The grill MUST end only on a user request or confirmation, not a finished record, empty frontier, or clean sweep. When the tree appears resolved, report it, ask to close, and wait.

**Implementation is a handoff.** When the user asks to build, including a one-line fix, announce closing and run the closing sweep before handing off.

## Session start

If installed, *Follow `coding` skill: all architectural practices in the target language's index, before interviewing.* (because the architecture mandates them); **MUST** apply every one in full, never skip one. Use architectural practices to shape recommendations, not to bypass the Decision states gates. If absent, continue with repository records.

1. **Claim state** — load [track-ledger.md](../references/track-ledger.md) before ledger access. Resolve session storage and ownership using its protocol; restore the frontier, answers, pending writes, and blockers. An unknown owner starts fresh without overwriting the old ledger.
2. **Check docs** — existence-check `ARCHITECTURE.md` and `GLOSSARY.md`. If either is missing, *Use `architecture-records` skill: initialize missing docs* with route `initialize` at the same docs root. Proceed only when both exist; otherwise apply *Gotchas*.
3. **Seed the surface** — extract terms and concrete paths from the request. Run Document discovery for the initial scope. On resume, reuse verified findings and discover only new scope or refresh evidence that is missing or stale.
4. **Interview** — restore or construct the dependency tree and its ready questions. Apply Decision states, persist the ledger, and print the pre-question status.

## Skill contracts

For every `architecture-records` call in this playbook, read its entire `SKILL.md`, selected route playbook, and required or triggered resources before checking gates or acting. Reuse complete content at the same revision; partial reads, names, and announcements do not count as loading. Pass the established docs root, target, route/action, and settled context; record returned evidence or a blocker before continuing dependent work.

| Operation | Invocation and inputs | Required result |
|---|---|---|
| Fact lookup | *Use `research` skill: investigate this factual question and return a cited report.* Invoke it in the current session for each independent question, including code lookups. Supply the scoped question, known docs evidence, targets and checkout/ref. Research selects the route. Sequence dependent questions. | Read each returned report in full. Record its link, deciding evidence and completion status. A failed or inconclusive lookup stays a fact gap. |
| Index operations | *Use `architecture-records` skill: load, match, or sync architecture indexes.* Librarian uses `load` and `scan` for discovery. Grill uses `sync-row` for authorized changes and supplies `rowAction`. | Source and per-table coverage, checked clauses and rationale, confirmed sync, or explicit errors. |
| Record | *Use `architecture-records` skill: record ADRs, Concepts, and glossary terms.* Select route `term`, `adr`, or `concept-record`; pass the resolved term/decision, governing scope, source evidence, and existing record/owning index when known. Apply its gate before writing; recording settled content adds no discovery interview. | Gate result, written path, and required index/pointer result, an explicit blocker, or an ADR scope question — ask it next; keep the write pending until answered. |

Integrate lookup evidence into the frontier and touched surface; integrate record/index results into the ledger. Mark a record written only after the returned result confirms its persistence and required sync.

## Document discovery

Read the Librarian prompt registered in the router. *Use `subagents` skill: select model, effort and context tier for the `how` role.* Spawn one skill-capable `general-purpose` worker with `librarian` as its name and a task-specific title. Pass the prompt, its inputs, and the resolved settings. If spawning is unavailable, run the same read-only procedure inline.

Pass the topic, absolute docs root and target checkout/ref, newly surfaced terms and paths, same-session document history and index coverage, and any evidence to refresh. Request discovery at session start and when the touched surface grows. When previously opened policy is needed after context loss or a revision change, request a targeted refresh. Closing may request row inventory. Keep an affected lookup or policy decision pending if discovery is incomplete.

Grill alone writes the ledger. Persist opened documents, index coverage, and matched or checked rows returned by Librarian. A link candidate, a checked trigger, or an index-only read does not prove a linked body was opened. Promote checked rows to discovery candidates when new surface may match them.

## Interview

Grill the design until the user confirms shared understanding. Maintain the full **decision tree** and **frontier** internally: every unresolved question whose prerequisites are settled. Hold questions with pending prerequisites.

Before selecting the next question, look up facts available from the environment and apply *Decision states*: a checklist-backed Feature Assumption leaves the frontier. Select one ready question with its stable ID, descriptive title, and recommended answer with reasoning. Phrase it so **"yes" accepts its recommendation**; allow disagreement or another choice without treating silence as approval.

Before **every question**, including fact-gap, term, ADR-scope, and close questions, persist state and show scoped Concept/ADR index coverage, opened Deployable/Concept/ADR counts, and a clickable ledger link. Example: `Index: Concepts 42/42, ADRs uninspected. Opened records: Deployables 2, Concepts 7, ADRs 0. [Assumptions and feature decisions](<ledger-location>)`. Show counts per inspected source where known. Label failed or partial reads incomplete and mark tables outside the inspected scope uninspected. Reuse confirmed coverage and deduplicated body-read counts. Link the persisted ledger instead of repeating assumptions or decisions. Missing storage follows the ledger protocol.

**MUST ask one question at a time in ordinary conversation; MUST NOT use question/input tools.** Keep the current format:

```markdown
❓ **Q1** - **<title>**: <question phrased so yes accepts the recommendation>

- **A** (Recommended) <option>
- **B** <option>
- **C** <option>

➡️ <recommended answer and reason>
```

After every answer, record it and perform required inline writes; run *Every turn*, re-check *Tactics* triggers and affected decision keys. When the answer changes evidence or dependencies, rebuild assumptions and the frontier before selecting the next question. Withdraw obsolete questions, defer blocked ones, and preserve stable IDs. Unanswered questions remain pending, never implicitly accepted. Newly unblocked dependents become eligible immediately; do not wait for other frontier questions to be answered.

Use Fact lookup to obtain environmental facts rather than asking the user to research them. Running lookups are unsettled prerequisites: hold their dependent questions and select one other ready question without waiting. If a lookup fails or stays inconclusive, follow *Gotchas* rather than inventing a fact. Index loading, lookups, and ledger/record writes still use their required tools.

Before ending each turn, persist frontier changes, answers, evidence, blockers, and next action. During an active interview, end on the next question or explicit request to close; after a write, name the affected branches and return to questioning. If only running prerequisites remain, persist and report the wait without claiming the tree is resolved. An empty frontier is resolved only when no blocked prerequisites or unanswered questions remain.

At closure, report every Feature Decision, ADR decision, and Feature Assumption: one bullet each, 1–3 sentences explaining what and why, tagged `[decided]` or `[assumed]`. Include model-authored Concept repairs as assumptions. This report adds no approval gate; identify pending writes explicitly instead of implying everything is on disk. `git diff` is the record review surface.

## Decision states

Evaluate each independently answerable **decision key**; use the record's key when supplied, otherwise name the choice being settled. All four checks pass → Feature Assumption; any miss → keep only that key unresolved.

- **Direct policy** (`direct-policy`) — at least one opened Concept or ADR directly settles the key through its default, normative rule, or decision. A reference, analogy, recommendation, or code observation alone fails.
- **Established applicability** (`applicability`) — evidence establishes the governing scope and branch conditions. Apply a settled exception when its condition holds; unknown conditions require fact lookup, then a fact-gap question if unresolved. MUST NOT widen scope from similarity or treat an unknown exception as absent.
- **Unambiguous answer** (`agreement`) — applicable clauses agree, govern different keys, or have an explicit recorded override. Multiple records and documented alternatives do not fail by themselves; unresolved competing answers do. MUST NOT invent precedence from specificity, record type, or recency. A default may select among genuine alternatives; an open menu without a selection rule fails.
- **No explicit contradiction** (`contradiction`) — the current user choice and available evidence do not contradict the applicable policy. Surface a user-policy conflict for explicit resolution; MUST NOT replace an explicit answer with a default or use a default to bypass known drift.

Rationale: reuse settled policy per choice; overlapping records need not mean ambiguity. Keep covered keys assumed while uncovered keys remain in the frontier. Existing single-sentence defaults remain usable under these checks. A default applies only when the design is silent on that key.

| State | Resolved by | Home and write timing |
|---|---|---|
| Feature Assumption | model, checklist passed | Ledger only; applicable records already cover the key. |
| ADR decision | user, ADR gate passed | Ledger + ADR, same turn; the answer authorizes the write. |
| Feature Decision | user, ADR gate failed, not a term | Ledger only, whether feature-scoped or reusable. |
| Rejected option | user | Ledger only. |

Every decision question **MUST** get a gate-miss line per unresolved key that turn, identifying the failed gate(s) and relevant source anchors; preserve it alongside the resulting state:

| Outcome | Ledger entries |
|---|---|
| Feature Decision | Gate miss + decided by user; no policy uses `direct-policy`, source `none`. |
| ADR decision | Gate miss + recorded path, or pending write until persistence succeeds. |
| Feature Assumption | Assumed with key, applied condition, and governing source anchors; no gate miss. |

Log state changes that turn. When the user corrects an assumption, replace it with a correction line if based on a Concept default; otherwise remove the stale assumption, retaining the correction and new answer in the frontier history. Surface ADR corrections for explicit user resolution through `adr` route.

Unknown applicability alone creates a fact-gap prerequisite, not a policy decision or gate-miss line; re-evaluate its decision key after the fact is established. Fact-gap questions, term clarifications, and close/authorization requests are not failed decision-checklist gates; record their kind and answer in the frontier instead. Documentation wording, synonyms, and section placement are authoring choices, not decisions.

## Context economy

- Communicate primarily through **context pointers**: linked record paths/anchors, code locations, source URLs, and ledger question/decision IDs.
- Do not duplicate information already available through those pointers. In questions, reports, lookup briefs, and handoffs, link the source and state only the new question, decision, change, or uncertainty; keep required recommendations and decision summaries concise.
- Use Fact lookup to verify implementation facts, including known code locations. Use Document discovery for documentation and policy.
- Re-fetch an artifact when first needed or when its required evidence is no longer available in context. Prefer reuse after a confirmed write; re-read when verification or a detected change requires it, not on a schedule.
- Authority: `GLOSSARY.md` / `ARCHITECTURE.md` / ADR / Concept > code > external sources. Surface unresolved conflicts, including conflicts within the same rank; apply only explicit recorded overrides, otherwise ask rather than silently choosing an authority.

## Every turn

Run in order after every user answer or new fact, before the next question; each step no-ops when it has nothing new.

**Discover docs** — append newly surfaced terms and verbatim repo-relative paths from answers or Research findings. Run Document discovery for the new surface and targeted refreshes. Reuse still-current evidence if nothing changed.

**Apply policy** — use cited mandates, prohibitions, open choices and defaults, grouped by decision key. Keep their scope, selection conditions and exceptions. A trigger match identifies a candidate. Apply the Decision states gates before assuming the policy decides the key. An unresolved coverage gap blocks assumptions that depend on that scope.

**Classify conflicts** — re-evaluate already-opened records after every answer/new fact; use in-context evidence, reloading only missing details.

- Violation → cite the rule or ADR rejected option; present the conflict, not an equally valid alternative.
- Supersession → identify the outdated rule; repair a Concept during closing, or rewrite a user-reversed ADR inline.
- Out of scope → explain why the record does not apply.

**Record inline** — resolve terms and architectural decisions in the turn answered, before the next question:

- Explicitly resolved term → use the record contract's `term` route.
- Explicitly resolved decision → load `adr` route and check its gate; pass → write; miss → Feature Decision in the ledger.
- Model resolution → Feature Assumption in the ledger, not an ADR.

Existing Concept repairs belong to closing; other reusable rules remain ledger-only. Apply *Gotchas* when a write is blocked. Question sequencing does not delay authorized inline writes.

## Tactics

Re-check each tactic's trigger after every user answer or new fact. A later answer can invalidate an earlier interpretation.

**Glossary conflict** — when the user's term clashes with `GLOSSARY.md`, cite the definition and ask which meaning applies.

**Fuzzy language** — when a term is vague or overloaded, propose a precise canonical term and resolve it with the user.

**Concrete scenarios** — when a domain relationship, boundary, or invariant is asserted as fact, invent edge cases that expose its limits.

**Code cross-reference** — when the user states how something works, use Fact lookup to check user-facing, application, integration, and persistence boundaries: validation, constraints, models, schemas, contracts, relationships, and logic. Surface contradictions with both the claim/record anchor and code `path:line` or symbol evidence. A contradiction against a Concept/ADR is Drift; log both sources. Missing proof → label `unverified`, retain the fact gap, and avoid presenting it as an established contradiction.

**Rationale probe** — when the user or a record asks why existing code, a constraint or a workaround exists, or a decision would remove it, send the rationale question through Fact lookup before proposing the change. Report Why confidence as returned; low confidence or missing sources stay a fact gap.

**External fact check** — when a decision depends on a provider limit, service behavior, public spec or third-party API, send the external fact through Fact lookup. Rank findings per the Authority rule; a conflict with a record or code becomes a question, never a silent override.

**Verification scope** — when the design changes behavior, persistence, or an integration boundary, load [tactics-verification.md](../references/tactics-verification.md) and apply the coverage-category check.

**External source** — when seeded from an explicit external link or reference, load [tactics-external-source.md](../references/tactics-external-source.md); track and reconcile it throughout the session.

## Gotchas

- Required skill/tool unavailable or operation failed → report the operation, target, and error; block only dependent work. Retry a classified transient error at most twice. Missing skills, invalid inputs, and inconclusive evidence require resolution, not repeated identical calls.
- Bootstrap failure → keep existing files, report partial creation, and block index-dependent assumptions and record writes until both docs exist. Continue only independent questioning.
- Lookup failure/inconclusive result → ask for the missing fact, labelled **fact gap**. Record user-supplied evidence as such; conflicting or unverified facts remain blocked. An unknown fact is not a design decision.
- Incomplete structured index coverage → ask Librarian to retry the affected source through the index contract. Keep its missing or failed coverage explicit.
- Index failure → keep affected matching or synchronization incomplete. Block dependent assumptions and retain partial writes as pending sync.
- Record failure/unavailable → persist the answer, intended route/target, and blocker as `pending write`. If the ADR gate was unavailable, mark classification pending rather than assuming a Feature Decision. Resume the owning procedure after recovery; check existing state first to avoid duplicate records.
- Missing session storage → apply the ledger's storage failure protocol; do not substitute an arbitrary repository file.

## Closing sweep

When the user asks to close, confirms closure, or requests implementation, load [closing-sweep.md](../references/closing-sweep.md). Complete its reconciliation, repairs, and trigger refinement before handoff. If the user resumes questioning, persist outstanding work and return to the interview.

After the sweep, pass the saved context to the [Spec playbook](./spec.md) for a requested spec handoff. For a requested authoritative feature design, continue through the [HLD playbook](./hld.md) with the saved context. If a handoff was requested and its output is unclear, return the saved context and ask which output the user wants.

## Completion criteria

- The user ended the grill; the sweep accounts for every question, decision, gap, and triggered tactic.
- Each `asked`, `corrected`, or `drift` line is repaired/resolved with evidence, or explicitly reported open with a blocker and next action.
- Required records and indexes are confirmed written, or individually reported pending; source code, tests, configuration, and scaffolding remain unchanged.
- The persisted ledger and handoff identify decisions, assumptions, evidence, unanswered questions, verification scope, blockers, and next action. Report closure as incomplete when storage, writes, or checks remain blocked.

When called by Wayfinder, return confirmed answers and remaining questions after each session or pause for automatic document synchronization. Keep control with Wayfinder; do not independently publish the HLD or bypass the closing sweep when resolving the session. Ordinary requested handoffs remain unchanged.
