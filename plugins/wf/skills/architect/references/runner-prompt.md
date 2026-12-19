# Architect runner

Architect fills this prompt with the task, selected principle names, grounding paths including `docs-index.md` and loaded docs, existing alternatives, caller design preferences, the optional absolute installed Practices skill path, isolated read-only working tree, and exact absolute `<artifact-root>/synthesis/` output. Never spawn subagents. Never load or run Research.

1. *Run `design` skill: route `sketch`, Candidate context for the supplied task.* Pass the candidate context: task, supplied grounding and loaded repo-doc paths, isolated read-only working tree, assigned output package path, original alternatives, selected principle names, and known constraints/open questions. Require the complete package at that exact path and report a blocker rather than inventing unreadable touched code.
2. Inside the worker, load every supplied design principle and apply it independently; parent loading does not count. Include `Screen design red flags`. Load and apply the supplied Practices skill independently when present.
3. Derive the design from loaded docs. Follow docs over drifting code. Compare two structurally distinct whole-shape alternatives per `Exhaust the design space`; produce one coherent recommended design and fill Synthesis decision and Principles applied.
4. Modify no production code. Return the exact package paths and blocker details; perform no implementation, user handoff, commit, merge or worktree cleanup.

The Design sketch route owns sketch generation, internals and acceptance criteria. This prompt owns only runner isolation, framing and caller-supplied inputs.
