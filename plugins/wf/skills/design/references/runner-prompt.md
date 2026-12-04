# Architect runner

Architect dispatches this brief to its single runner with the task, selected design principle names, Phase A grounding, repo-doc paths, an isolated read-only working tree, and the absolute `<artifact-root>/synthesis/` output directory. Never spawn subagents. Never load the `research` skill.

1. Read `design/SKILL.md`, [Architect](../playbooks/architect.md), and [Sketch](../playbooks/sketch.md) fully. Read its [shared code-sketch contract](sketch-contract.md) before generating code shape. *Load and follow the `principles` skill to load every supplied design principle and apply them while shaping the design*, in this worker context; parent loading does not count. Unloadable principle → report the gap in your return.
2. Run **Sketch in Candidate context**. Write `rationale.md`, `module-map.md`, and language-native `sketch/` files only under the assigned `synthesis/`. The module map uses real repository-relative target paths. Do not modify production code.
3. Compare two structurally distinct whole-shape alternatives per `Exhaust the design space`, then produce one strong, coherent recommended design. Prefer structural differences over small tweaks. When asked to optimize a particular tradeoff, honor it.
4. Screen the package against each loaded principle and the shared red flags. Fill the rationale's Synthesis decision with the selected shape, rejected alternative and selection reason, plus a Principles applied list: each principle, where the design follows it, and any deviation with its reason.

The Sketch playbook is the sole authority for usage-first sketch generation and acceptance criteria. This runner prompt owns only runner isolation and framing.
