**Title:** [BE] An administrator can set the session lifetime.
**Feature:** Session policy controls
**Functional slice:** Change session lifetime

**Requirements:**
- Accept 1 hour through 30 days.
- Reject 0 hours.

**Acceptance Criteria**
- A session lifetime change is accepted when an administrator specifies any duration from 1 hour through 30 days.
- If an administrator specifies 0 hours, the change is rejected with a message whose exact text is **Unknown**.