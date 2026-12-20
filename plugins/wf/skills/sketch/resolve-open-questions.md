# Resolve open questions

Sketch runs this in Phase C, after screening the sketch.

Run identically in both modes, before any human answer. Never call the ask-user tool. For each question, risk and unknown in `rationale.md`:

1. Clear it with evidence: docs → rerun `librarian` as in Phase A with the question and new evidence; code → `explore` subagent; design risk → `challenge` skill.
2. Record each answer in `rationale.md`; update the sketch.
3. Still open → list its options with evidence and mark the best one `(recommended)`.
4. Decide:
   - Checkpoint mode: print the open questions and risks with their options as plain text in your reply; wait for the human's next message.
   - Autonomous mode: take each `(recommended)` option and record why.
5. Fold the decisions into the sketch. If they change its shape, repeat Phase B's design-gap screen.

Whatever stays unresolved remains under `Open questions and risks`.
