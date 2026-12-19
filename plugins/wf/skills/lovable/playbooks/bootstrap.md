# Bootstrap

## Preconditions

Confirm the session contains explicit approval of the current design/architecture revisions, target path, dependencies and bootstrap scope. Verify target state has not materially changed; if it has, return to Approve. Missing approval blocks all target writes.

## Procedure

1. Inspect target path and package manager. Preserve existing source and lockfile. New app: scaffold Vite React TypeScript using the current shadcn CLI or official Vite template; verify the exact command and options against current documentation and CLI help. Existing app: apply only agreed changes, never reinitialize or overwrite installed components blindly.
2. Install approved dependencies with the existing or agreed package manager; retain a lockfile. Use the chosen shadcn preset and primitive base. Inspect component registry additions and diffs before writing. Do not install optional packages merely because they appear in the React stack.
3. Map design tokens to theme CSS; configure aliases, strict TypeScript, lint and formatting. Create only used app/feature/shared modules. Integrate accepted prototype source selectively, preserving the approved component and theme decisions.
4. Compose the approved shell, initial routes and reusable components. Provide deterministic mock fixtures or the approved non-side-effecting adapter boundary. Keep live feature integration deferred; label mock data. Do not invent backend contracts or perform privileged actions.
5. Save the accepted design and architecture documents at the approved frontend paths, including approval evidence and any agreed changes. Write a project README with prerequisites, package manager commands, launch, quality checks, mock behavior and extension points.
6. Run the quality checklist against the result. Fix in-scope defects and repeat affected checks. Stop and seek renewed approval for material deviations; report remaining errors and unavailable tools.

## Completion criteria

The accepted design maps to actual tokens and components; the app starts, builds, typechecks and passes configured lint and relevant tests. Browser evidence covers the approved shell and key fixture scenarios. Report the exact commands, outcomes, paths and limitations. Do not claim completion when a required check is blocked.
