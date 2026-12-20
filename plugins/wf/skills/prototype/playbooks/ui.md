# UI Prototype

Generate **several radically different UI variations** on a single route of the existing app, switchable from a floating bottom bar. The user flips between variants in the browser, picks one (or steals bits from each), then throws the rest away.

If the question is about logic/state rather than what something looks like, use the Logic branch.

## When this is the right shape

- "What should this page look like?"
- "I want to see a few options for this dashboard before committing."
- "Try a different layout for the settings screen."
- Any time the user would otherwise spend a day picking between three vague mockups in their head.

## Two sub-shapes: strongly prefer sub-shape A

A UI prototype is much easier to judge when it's **butting up against the rest of the app**: real header, real sidebar, real data, real density. A throwaway route on its own is a vacuum: every variant looks fine in isolation. Default to sub-shape A whenever there's a plausible existing page to host the variants.

### Sub-shape A: adjustment to an existing page (preferred)

The route already exists. Variants are rendered **on the same route**, gated by a `?variant=` URL search param. The existing data fetching, params, and auth all stay. Only the rendering swaps.

If the prototype is for something that doesn't yet have a page but *would naturally live inside one* (a new section of the dashboard, a new card on the settings screen, a new step in an existing flow), it's still sub-shape A. Mount the variants inside the host page.

### Sub-shape B: a new page (last resort)

Only when the thing being prototyped genuinely has no existing page to live inside. Create a **throwaway route** following the project's routing convention, with `prototype` in the path or filename. Same `?variant=` pattern. Before committing to sub-shape B, sanity-check: is there really no existing page this could be embedded in?

## Process

### 1. State the question and pick N

Default to **3 variants**. More than 5 stops being radically different and starts being noise, so cap there. Write the plan in one line at the top of the switcher file:

> "Three variants of the settings page, switchable via `?variant=`, on the existing `/settings` route."

### 2. Generate radically different variants in parallel

*Use `subagents` skill: select `prototype designers` model panel* with one seat per variant. Spawn one skill-capable `prototype designer` agent per variant, general-purpose type, in parallel in one response, each with a fresh context window and writes limited to its own variant file. Parallel spawn unavailable → draft them sequentially and say so. Give each subagent:

- The page's purpose, the host route and the data it has access to.
- The project's existing components and styling system (TailwindCSS, shadcn, MUI, plain CSS, whatever); use what exists, add nothing new.
- Its exported component name, e.g. `VariantA`, and one distinct structural direction (e.g. sidebar-led, single-column feed, dense table) so the variants diverge.
- "Never load the `prototype` skill or spawn further subagents."

Variants must be **structurally different**: different layout, different information hierarchy, different primary affordance, not just different colours. Three slightly-tweaked card grids isn't a UI prototype, it's wallpaper. If two come back too similar, redo one with explicit "do not use a card grid" guidance.

### 3. Wire them together

Create a single switcher on the route:

```tsx
// pseudo-code, adapt to the project's framework
const variant = searchParams.get('variant') ?? 'A';
return (
  <>
    {variant === 'A' && <VariantA {...data} />}
    {variant === 'B' && <VariantB {...data} />}
    {variant === 'C' && <VariantC {...data} />}
    <PrototypeSwitcher variants={['A','B','C']} current={variant} />
  </>
);
```

Sub-shape A keeps all existing data fetching above the switcher; only the rendered subtree changes per variant.

### 4. Build the floating switcher

A small fixed-position bar at the bottom-centre of the screen:

- **Left arrow**: previous variant (wraps around).
- **Variant label**: current key and, if exported, its name, e.g. `B (Sidebar layout)`.
- **Right arrow**: next variant (wraps around).

Behaviour:

- Arrows update the URL search param with the framework's router (`router.replace`, `navigate`, …) so variants are shareable and reload-stable.
- `←` and `→` also cycle, except when an `<input>`, `<textarea>` or `[contenteditable]` is focused.
- Visually distinct from the page (high-contrast pill, subtle shadow).
- Hidden in production builds (`process.env.NODE_ENV !== 'production'` or equivalent).

Put the switcher in one shared component wherever shared UI lives in the project.

### 5. Run it and hand it over

Start the app with its existing dev command, open each `?variant=` URL, and capture a screenshot per variant. No browser available → give the URLs and say visuals are unchecked. Surface the URL and the variant keys, with your recommendation. The interesting feedback is usually **"I want the header from B with the sidebar from C"**, which is the actual design they want.

### 6. Capture the answer and clean up

Capture the answer (which variant and why). On a separate request, fold the winner into the real code; the full set of variants goes to the throwaway branch, not main:

- **Sub-shape A**: winner folds into the existing page; losing variants and the switcher leave main.
- **Sub-shape B**: winner becomes a real route; the throwaway route and the switcher leave main.

## Anti-patterns

- **Variants that differ only in colour or copy.** That's a tweak, not a prototype.
- **Sharing too much code between variants.** A shared `<Header>` is fine; a shared `<Layout>` defeats the point.
- **Wiring variants to real mutations.** Read-only is fine; mutations point at a stub.
- **New UI libraries.** Use the app's existing components and styling only.
- **Promoting the prototype directly to production.** Rewrite it properly when you fold it in.
