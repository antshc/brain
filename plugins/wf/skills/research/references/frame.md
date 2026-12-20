# Frame

Build reusable question context at the caller; refresh deciding evidence when revision or working tree changes.

## Resolve

- Use supplied docs root and source checkout, even outside Git. Otherwise resolve launch root with `git rev-parse --show-toplevel`; use it only as default target.
- Read relevant `GLOSSARY.md` terms, `ARCHITECTURE.md` ownership/deployables, `DEPLOYMENT.md` checkout/binding hints and pertinent README, Swagger and configuration tweaks. Preserve doc revision separately from source revision, including dirty content identity where known.
- Resolve named targets/refs from explicit paths, supplied docs Deployables table, then target-owner index; launch mappings fill gaps. Match name or Trigger; resolve Summary Location relative to index directory (`workspace/<repo>[/subpath]`) or absolute path. Origin is metadata, not permission to fetch. Include Shared dependency ownership and Terminal infrastructure boundaries.
- Missing index/row → pass known local checkout and target for startup/deployment discovery. Missing or ambiguous checkout/ref → unresolved with reason; continue other targets. Named worktree → use its Git root and source within it.
- Rephrase informal terms against glossary, preserving original words, symbols, literals and quotations; include one-line definitions and citations. Reuse matching evidence on follow-up; check worktree changes first.

## Brief context

Pass relevant fields to every worker; omit empty fields.

```text
Question: original and glossary-aligned question
Terms: term — meaning (GLOSSARY.md:line)
Route: selected route and reason
Targets: name → absolute checkout @ ref; unresolved targets and reasons
Docs: root @ revision; dirty identity if known
Contracts: cited facts, matched deployable rows, shared owners and boundaries
Prior evidence: cited findings or caller ledger context
```
