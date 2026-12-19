# Design system and components

1. Search for task-specific reference screens with Inspo and public catalogs from the tool catalog. Retrieve desktop/mobile examples and design-system evidence when available. Choose two or three distinct relevant directions; prefer application screens over landing pages. If external tools fail, use supplied screenshots, public blocks and existing UI; record missing evidence.
2. Compare layout, navigation, typography, density, visual hierarchy, accessibility and suitability for the actual user task. Present source links and screenshots when available. Adapt patterns; do not copy branding, assets or unlicensed code. Resolve visual direction through the interview.
3. Use installed UI/UX Pro Max guidance when available to suggest tokens and UX rules; reconcile with chosen references and project requirements. Define semantic CSS variables, type scale, spacing, radius, icon set, themes and contrast. Reuse an existing design system unless a change is approved.
4. Search installed components, then official shadcn components and blocks, then approved external registries. Inspect registry source, license, primitive compatibility and dependencies. Map each screen and interaction to actual component names and sources; specify custom components only for gaps. Select AI patterns when the product requires them, not by default.
5. Specify desktop/mobile layouts, focus and keyboard behavior, loading, empty, error, success and permissions states. For agent interfaces include observable run/tool activity, citations, cancellation, retry and approval/rejection where relevant. Never expose hidden reasoning, raw secrets or untrusted HTML.
6. Render the draft using the design template. Track proposed versus accepted decisions; update the interview frontier and return to it for unresolved choices.

## Completion criteria

Every in-scope screen has a layout, source-backed component map, responsive and interaction states; tokens map to the intended theme. References, tradeoffs, missing evidence and decisions are reviewable. The draft stays proposed until the workflow's Approve step.
