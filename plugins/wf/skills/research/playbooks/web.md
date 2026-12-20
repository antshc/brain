# Web

Answer external technical questions from primary sources, including official API/SDK contracts and live provider facts.

## Workflow

1. Resolve product/spec/library version and provider context (services, operations, region, account/subscription), question vs implementation mode, and whether live values matter.
2. Spawn the `web` agent through shared recipe with Brief and relevant provider reference (AWS or Azure when named or inferred from workspace packages, IaC or config; one per provider when both; neither otherwise).
3. Code or restored SDK gaps → delegate bounded `how` Thorough lookup with checkout, package, version, member and claim; merge verified result or named gap. Reconcile conflicting citations or observations with bounded Web follow-up.
4. Deliver drafted report, preserving constraints and uncertainty.

## Brief

Question, Frame, target/version, requested framing, provider mode and reference path if relevant. Investigate decisive claims.

- Evidence precedence for applicable claim: live account result, API/SDK reference, restored package, service documentation, quota/availability docs, secondary leads. Read relevant deciding sections; pin version/date/region/API version. Cite URL/section, package@version/member, or exact live query and field.
- Label FACT (cited), LIMIT (constraint and impact), ASSUMPTION (rationale and verification), UNKNOWN (gap and next check). Preserve conflicts and both sources.
- Provider dimensions as relevant: resource/SKU, operation parameters and defaults, SDK, identity and permissions (action, role, plane, scope, conditions), network, quotas/availability, pagination, retries/throttling and failure semantics. Implementation mode verifies every sent parameter, version, allowed values, response and error.
- Resolve SDK from workspace manifests and lockfiles, including Directory.Packages.props, Directory.Build.props/targets, .csproj and restored assets; restored version wins. Missing contract/actual implementation → ready How lookup; official release notes/docs for version semantics outside package.
- Prefer installed official provider documentation tools; fallback to official site. Query live account only if deciding claim needs it (e.g. applied quota). Use provider CLI help to discover operation; record signed-in principal and explicitly pin account/region/subscription. Read-only queries or documented validation modes; no mutations or secrets in evidence. Missing CLI/sign-in/access → named UNKNOWN; continue from docs.

Return inline:

- Answer citing finding IDs.
- Findings: ID, type, claim, evidence; provider dimensions as needed.
- Assumptions/unknowns: finding and verification.
- Pending How lookups and sources checked.

**Done when:** cited facts/limits establish answer or remaining unknowns explain why it is partial.
