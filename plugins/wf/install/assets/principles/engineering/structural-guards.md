# Structural guards

Encode recurring mistakes in structure: type constraints, architecture boundaries, static checks, linting or behavioral tests. If the fix is structural, use the structural fix instead of repeating an instruction. If judgment is unavoidable, emphasize the instruction and give an example of its failure mode.

Build the smallest rerunnable script, codemod, generator or check when it reduces repeated work, risk or verification cost. Validate it on a representative unit first and make it safe to rerun. Prefer deterministic tools over delegation for mechanical work. When delegation is appropriate, provide the recipe, verification contract and scope. Commit reusable tooling when its value outlives the session; do not require a tool for straightforward edits.
