# Logic prototype

Deliver one self-contained HTML demo for a non-developer to exercise business logic, transitions or data shape.

- State the question visibly. Put domain logic in a pure, portable `<script>` module independent of DOM: reducer, state machine, pure transformations or state-owning class, whichever fits.
- Inline HTML/CSS/JS; no framework, bundler or server. Use domain-language labels and restrained visual styling.
- Show full current state as labeled fields, not raw JSON; highlight what changed after each action. Provide free-play buttons plus tabbed guided scenarios; each walkthrough resets to a known initial state and its step buttons execute real actions. Cover happy path, tricky edge case and illegal action.
- Open in browser and run every walkthrough; capture end states and hand over the file. Revise actions/scenarios on feedback.

**Done when:** demo opens directly, scenarios execute and captured state is reviewable; report blocked browser execution.
