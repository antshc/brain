# Web

Investigate external facts against the primary sources that own them.

## Investigation

Spawn a `web` agent through the shared recipe with question, Frame, target/version and relevant provider reference (AWS or Azure when named or inferred from workspace; one per provider when both; neither otherwise). Include operations, region, account/subscription, question or implementation mode, and whether live values matter.

## Worker brief

- Follow claims to official documentation, specifications, source, API/SDK references, release notes or first-party live results. Use secondary sources only as leads; prefer applicable live/version-specific evidence over generic documentation.
- Cite each deciding claim in place with URL/section, package@version/member, or exact live query/field. Distinguish facts, limits, assumptions and unknowns; state impact and next check, preserve conflicting sources.
- Provider: check relevant operations, SDK, identity/permissions (plane, scope, conditions), network, quotas/availability, retries/throttling and errors. Implementation mode verifies every sent parameter, version, defaults, response and failure.
- Resolve package/version from workspace manifests and restored assets; ask router for Thorough How lookup when actual package implementation or local code is decisive. Include checkout, package, version, member and claim.
- Prefer official provider documentation tools. When deciding live values matter, use documented CLI read/validation operations only; discover via help, identify principal and pin account/region/subscription. No mutations or secrets. Distinguish applied from default quotas; unavailable access → explicit gap.

Return inline: answer, cited findings and limits, assumptions/unknowns with next checks, checked sources and pending How lookups. Router resolves pending lookups, reconciles conflicts and delivers report.
