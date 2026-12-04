# Code Prototype

Several **radically different, runnable** interfaces for one module, built in parallel by subagents, so the user can read real caller code against each and pick a seam. Your first design is unlikely to be the best (Design It Twice, Ousterhout). Use the Deep modules vocabulary exactly: **module**, **interface**, **depth**, **seam**, **adapter**, **leverage**, **locality**.

## When this is the right shape

- "What should the interface for this module be?"
- "This cluster is shallow; show me ways to deepen it."
- "Where should the seam go between X and Y?"
- "Challenge this broke this contract; what should replace it?"

If the question is about behaviour of one state model, use the Logic branch.

## Process

### 1. Frame the problem space

Write `problem.md` at the top of the prototype folder, for the user:

- The module, its real callers (`path:line`) and the question.
- The constraints any new interface must satisfy. A broken contract from Challenge this → its command, output and broken intent are hard constraints.
- Each dependency and its category per Deep modules *Dependency categories*.
- A rough illustrative code sketch that makes the constraints concrete; not a proposal.

Show it to the user, then immediately proceed. The user reads and thinks while the subagents work.

### 2. Spawn subagents

*Load and follow the `subagents` skill to resolve a `prototype designers` model panel of 3 seats, 4 when cross-seam dependencies exist, using route `Ordered panels`.* Spawn one skill-capable `general-purpose` subagent per seat, in parallel in one response, each with a fresh context window, its seat's model and effort, and writes limited to its own `option-<n>/` folder. Parallel spawn unavailable → run the briefs sequentially and say so.

Give each subagent a separate technical brief: the `problem.md` path, file paths and coupling details, dependency categories, what sits behind the seam, the absolute paths of the Deep modules reference and the repository glossary, its output folder, and one design constraint:

- Subagent 1: "Minimize the interface: aim for 1–3 entry points max. Maximise leverage per entry point."
- Subagent 2: "Maximise flexibility: support many use cases and extension."
- Subagent 3: "Optimise for the most common caller: make the default case trivial."
- Subagent 4 (if applicable): "Design around ports & adapters for cross-seam dependencies."

Tell each subagent: produce a **radically different** interface; never load the `prototype` skill or spawn further subagents; work in the repository's language; and produce, in `option-<n>/`:

1. `src/` with the **caller usage first** (2–3 real call sites as a runnable driver), then the interface (types, entry points, invariants, ordering and error modes as doc comments), then the smallest in-memory implementation that makes the driver run. Remote or external dependencies get in-memory adapters per their category. No tests, no hardening.
2. One run command (.NET console app `dotnet run --project <dir>`, a script, or the project's runner), executed, with the output captured.
3. `rationale.md`: interface, usage, what the implementation hides behind the seam, dependency strategy and adapters, trade-offs (where leverage is high, where it's thin), run command and captured output.

### 3. Check the options

Rerun each option's command yourself; drop any option whose output differs from what it reported. Two options with the same shape → respawn one with an explicit "do not use the shared shape" constraint.

### 4. Present and compare

Present options sequentially so the user can absorb each one, then write `comparison.md` comparing them in prose by **depth** (leverage at the interface), **locality** (where change concentrates) and **seam placement**, citing run output. A broken contract → also rerun its failing command against the recommended option when a safe target exists.

Then give your own recommendation: which design is strongest and why. If elements from different designs would combine well, propose a hybrid. Be opinionated: the user wants a strong read, not a menu.

### 5. Capture the answer and the prototype

Record the user's pick (or hybrid) and why in `comparison.md`. The chosen interface becomes the target for the real module on a separate request; all options ride along to the throwaway branch.

## Anti-patterns

- **Options that differ only in names.** Real options disagree about entry points, state owner or seam placement.
- **Interface without callers.** Usage comes first; an interface no driver exercises is a guess.
- **One adapter seams.** A port with a single adapter is a hypothetical seam; justify a second adapter or drop the port.
- **Shipping the option code.** It was written under prototype constraints; rewrite it properly when folding in.
