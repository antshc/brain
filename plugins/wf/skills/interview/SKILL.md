---
name: interview
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
---

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Resolve questions autonomously using previous answers, available evidence, and reasonable reversible defaults. Distinguish confirmed decisions from assumptions. Ask the user only when no reliable answer can be established or conflicting options have material or hard-to-reverse consequences.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask *now* without guessing at answers you haven't heard yet. Ask the whole unresolved frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```text
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a *later* round, not this one.

Reassess unanswered questions against new answers and evidence. Resolve those with established answers or reasonable reversible defaults, withdraw obsolete questions, and retain unresolved decisions. Never interpret silence as agreement.

Finding *facts* is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself. Continue with independent questions while investigations run.

Clarify ambiguous language and explore concrete scenarios to expose decision boundaries.

The session is done when the frontier is empty: every branch of the design tree visited, every fact looked up, nothing left silently assumed. Present the decisions and assumptions. Do not act on them until the user confirms you have reached a shared understanding.
