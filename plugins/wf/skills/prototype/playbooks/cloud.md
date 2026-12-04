# Cloud

Route procedure for "how should our code drive this AWS or Azure interface?": exercise the real provider API the way the code would, on isolated test resources, and show what comes back. Two shapes; prefer the first.

## Workflow

1. **Ground.** Find the code path that will call the cloud interface and the SDK packages and versions the codebase already uses (`*.csproj`, `Directory.Packages.props`, `package.json`, `pyproject.toml`). Verify each operation's semantics, defaults, limits and consistency behaviour against official provider documentation (AWS docs for AWS, Microsoft Learn for Azure) and cite the URLs. *Done when* every operation has its SDK call and doc URL.
2. **Existing test?** *Load and follow the `testing` skill to find, read-only, an existing integration test that already reaches this cloud interface, using route `Select`.* Found → prototype by driving or minimally extending that test in the owned worktree (new case, changed inputs, extra output), reusing its fixtures, credentials setup and cleanup. Not found or selection unavailable → record why and build a console app. *Done when* the shape is chosen with its reason.
3. **Console app.** Write one throwaway console app in the repository's language using the discovered SDK packages pinned to the codebase versions: .NET → console app project (`dotnet new console`, `dotnet add package Id --version Version`), run with `dotnet run --project <dir>`; Python/Node → one script. Mirror the code's exact operations, parameters and ordering; cite the mirrored `path:line` beside each call. Read every account, region, subscription and resource name from environment variables, never literals. Tag every created resource with the codebase's tagging key and value `prototype-<slug>`. Print each request's deciding inputs and the full response/state. Import nothing from the application. *Done when* it builds.
4. **Preflight.** Verify the active identity and target explicitly (`aws sts get-caller-identity`, `az account show`) and pass region/account/subscription on every command. Show the resources the run will create and get explicit user confirmation before the first create. *Done when* identity is verified and the user confirmed.
5. **Run.** Execute the test or app; poll long-running operations before reading results; retry briefly for eventually consistent reads (IAM/RBAC, tags). Capture output. *Done when* output answers the question or the blocker is recorded.
6. **Cleanup.** With confirmation, delete every created resource in the provider's dependency order, then query by tag to confirm no leftovers; re-query once when tag indexes lag. *Done when* the leftover query is empty or leftovers are reported.

## Constraints

- **MUST NOT** run, invoke, deploy to or modify the real application instance or any of its resources, even when the request names real IDs; build tagged test analogs instead.
- **MUST NOT** install CLIs, log in, create credentials or widen permissions for the prototype; missing access → blocked.
- Smallest, cheapest settings except those the question depends on, which match production exactly.
- Redact secrets, keys and tenant identifiers from output and files.
