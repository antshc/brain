# Thorough

Cover every outcome-relevant branch and justify the stopping boundary. Use relevant lenses, not a fixed sequence.

## Documentation and targets

- Follow governing records, defaults, exceptions, invariants, ownership, layering, dependencies, shared resources and external contracts. Revisit as source reveals new terms and paths; inspect applicable OpenAPI, events, persisted schema and configuration.
- Pin requested ref to commit. Use working-tree search/LSP only when HEAD and in-scope files match it; otherwise `git grep` and `git show` at commit. For working-tree targets include local changes. Search every resolved in-scope checkout; report unresolved candidates.
- Classify deployables by independent production execution (process, container, function, job); scripts, charts, libraries and bundles belong to their executing unit. Cite deployment/startup proof. External managed service or observable outcome may terminate a trace; inaccessible source is a gap.

## Source and navigation

- Discover candidate paths with glob or semantic search, narrow with grep/rg and LSP definitions, references and call hierarchy. Search exact literals across source, configuration, IaC and docs with fixed-string matching. Trace callers, implementations and registrations, including factories, selectors, keyed DI, decorators and resilience policies.
- Before claiming absence, recheck all scoped worktree roots with `rg -uu` or pinned revision with `git grep`; check untracked/ignored files when relevant. Search errors or truncated results limit coverage. Cite deciding hits.
- Trace applicable failure, retry, concurrency, provider/fallback, async and consumer paths. Prove internal crossing with sender, receiver, compatible wire contract and shared binding; missing proof → unconfirmed. Stop irrelevant branches, record cycles as revisits.
- Test evidence proves its setup only. Identify real production selection and distinguish mocks, stubs, emulators and recorded responses.

## NuGet

For missing C# member/type after source recheck:

1. Resolve restored package/version and cache roots from `obj/project.assets.json` (libraries/packageFolders); fallback cache discovery via `dotnet nuget locals global-packages --list`, `NUGET_PACKAGES`, or user cache. Restored version wins; no guessed transitive versions.
2. Inspect `<cache>/<id>/<version>/lib/<tfm>/<Id>.xml` for T:/M:/P: member keys. XML proves API contract, not implementation.
3. For behavior/defaults/signatures absent there, inspect DLL with `ilspycmd -p -o '<cache>/<id>/<version>/decompiled/<tfm>' '<dll>'`. Reuse cached output. Search only resolved roots.
4. Return package ID@version, assembly/TFM, member and XML/decompiled provenance; missing restore/tools → gap.

Tool exception: install required per-user rg/ilspycmd from official sources without sudo; verify provided checksums. Decompile only inside NuGet cache.

## Runtime

When actual selection, binding, timing, provider, or value matters, separate static and observed evidence. Use authorized read-only checks on safe targets (logs, traces, existing tests, queries); capture command/query, environment, observations and correlation ID for chains. State-changing/instrumented probes belong to caller, only with authorization. Unavailable checks → claim, blocker, consequence and exact next check.

**Done when:** every in-scope trigger and branch has a cited outcome, justified stop or named gap; include checked consumers, handoff proof, terminal contracts, package provenance, runtime evidence and coverage exclusions as applicable.
