# Resolve open questions

Sketch runs this in Phase C, before the default human checkpoint.

Run before any human answer. Never call the ask-user tool. Resolve questions,
risks, and unknowns in `rationale.md` directly; handle dependent ones in
order. For each:

1. Clear it with evidence. Inspect the repository and governing docs directly
   for the bounded question and relevant paths. Record cited findings inline.
2. Record each answer in `rationale.md`; update the sketch.
3. Still open → list its options with evidence and mark the best one
   `(recommended)`.
4. Decide:
   - Checkpoint mode (default): print the open questions and risks with their
     options as plain text in your reply; wait for the human's next message.
   - Autonomous mode (explicit opt-in): take each `(recommended)` option and
     record why.
5. Fold the decisions into the sketch. If they change its shape, return to Phase
   B and revise it.

Whatever stays unresolved remains under `Open questions and risks`.
