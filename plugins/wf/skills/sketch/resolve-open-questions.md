# Resolve open questions

Sketch runs this in Phase C, after screening the sketch.

Run identically in both modes, before any human answer. Spawn subagents in parallel for independent questions, risks and unknowns in `rationale.md`; resolve dependent ones in order. For each:

1. Clear it with evidence: documentation or code → *Use `research` skill: route `how`, `quick` depth, inline evidence* with model-optimized view, the bounded question and new evidence as in Phase A; design risk that could fail a requirement in normal use → `challenge` skill. Record any other design risk under `Tradeoffs accepted`, untested.
2. Record each answer in `rationale.md`; update the sketch.
3. Still open → list its options with evidence and mark the best one `(recommended)`: the approach existing code uses, else the simplest.
4. Decide: *Use `principles` skill: decide without blocking; `Never block on the human`.* Take each `(recommended)` option and record why. Hard-to-reverse choices (public API, stored data, wire or event names, security, behavior of existing features) are the exception: **MUST NOT** use question or input tools (e.g. `ask_user`), even if the harness prefers them; print a [Question batch](#question-batch) and wait for the human, in either mode.
   - Checkpoint mode: also print a sketch summary and wait, even with no such choice.
   - Autonomous mode: no such choice → proceed.
5. Fold the decisions into the sketch. If they change its shape, repeat Phase B's design-gap screen.

Whatever stays unresolved remains under `Open questions and risks`.

## Question batch

Any option can be recommended:

```markdown
❓ **Q1** - **<title>**: <question phrased so yes accepts the recommendation>

- **A** (Recommended) <option>
- **B** <option>
- **C** <option>

➡️ <recommended answer and reason>
```
