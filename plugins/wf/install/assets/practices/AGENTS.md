# Architectural preferences

This skill captures project-specific architectural preferences that strengthen the model's decisions toward a preferred design when multiple valid alternatives exist.

## Instructions for models maintaining this skill

- Record architectural choices the project favors over other valid alternatives.
- Describe the preferred direction, not generic best practices the model already attempts to apply.
- Keep preferences technology-agnostic unless the project explicitly requires otherwise.
- Place shared preferences in `common/` and style-specific preferences in `anemic/` or `ddd/`.
- Preserve explicit project constraints; preferences guide decisions rather than impose universal rules.
