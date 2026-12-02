# Quality checklist

Record each applicable check as pass, fail, blocked or not applicable, with evidence and reason. Run against mock fixtures unless explicit authorization covers live behavior.

- Build, TypeScript strict checks, configured lint and formatting; relevant unit and component tests.
- Browser launch on loopback; inspect representative desktop and narrow/mobile viewports (for example 1440 and 390 CSS pixels). Capture screenshots, compare with accepted design and check console errors.
- Primary journeys and applicable loading, empty, error, success and permission states; agent streaming, tool status, sources, cancel, retry and approval/rejection where required.
- Keyboard navigation, focus, accessible names, contrast, overflow, reduced motion and responsive layout; automated accessibility checks supplement rather than replace inspection.
- No credentials or raw sensitive tool data; safe Markdown/links; mock versus live behavior clearly identified.
- Dependency and lockfile changes match accepted scope; no unrelated files, duplicated component systems or empty architectural layers.
- Persist launch instructions and evidence paths. Fix confirmed in-scope defects and rerun affected checks; report any required checks that cannot run.
