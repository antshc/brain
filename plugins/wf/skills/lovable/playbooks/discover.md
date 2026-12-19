# Discovery and interview

## Start or resume

Inspect target repo instructions, existing frontend, package manager, architecture records, APIs and supplied requirements. Resolve exact target path before writes. Do not initialize unrelated architecture records.

Use host-provided session storage for a decision ledger and draft documents. Record session identity, repository and target path; resume only a matching session. If no persistent session storage exists, continue in conversation for the current session, report the limitation and do not claim resumability. Ask for a safe draft location before writing artifacts; never infer a home directory.

## Interview

1. Construct a dependency-ordered decision frontier covering users and jobs, screens/navigation, requirements, existing constraints, references, visual system, components, architecture, optional prototype and bootstrap scope. Mark each key as pending, blocked, assumed, decided or rejected; record evidence and dependencies.
2. Inspect code and primary sources before asking. Apply existing unambiguous requirements or conventions as evidence-backed assumptions; conflicting rules and user preferences require resolution. Unknown facts block only dependent choices.
3. Select one ready material question. Present stable ID, title, recommended answer, meaningful alternatives and reason. Phrase so yes accepts the current recommendation, then stop for the reply.

   Example:

   **Q3 - Layout:** Should conversation be primary, with a collapsible execution panel?

   - **A (Recommended):** Conversation with execution panel.
   - **B:** Dashboard with agent drawer.

   Recommend A when the user's primary task is conversation.

4. Record the actual answer, rejected options and rationale. Recompute affected dependencies; never convert an unanswered question into a decision. Continue through Design and Architect as their choices become ready.
5. Persist the frontier, evidence, current draft revisions, open blockers and next action after each answer. Use links to draft/ledger artifacts when available rather than repeating the entire history. On interruption, report unresolved items and resume point.

## Completion criteria

Users, tasks, screens and acceptance scenarios are known; remaining design and architecture choices are explicit frontier entries. Stop the interview only on user closure or approval of the complete package. Unresolved material choices block final approval.
