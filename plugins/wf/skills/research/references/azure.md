# Azure

- Microsoft Learn tools or official site for service docs, REST/ARM references, RBAC, quotas and networking; pin REST `api-version`.
- Azure SDK (`Azure.*`, `Microsoft.Azure.*`): official samples/API reference, restored package for unresolved member behavior.
- Azure CLI: signed-in tenant, subscription, principal; explicitly pin subscription. Use service-specific usage/limits, role assignments (including inherited), definitions, provider APIs/regions, SKU availability and what-if validation. Raw ARM GET with pinned API version.
- Distinguish control plane actions from data actions. Generic quota lookups require Microsoft.Quota registration; fallback to service usage and record gap.
