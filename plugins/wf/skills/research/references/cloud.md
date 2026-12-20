# Cloud

- Prefer AWS Knowledge/documentation MCP and Azure MCP or Microsoft Learn MCP for primary-source research. Otherwise use official provider documentation.
- For live evidence, prefer available read-only provider MCP tools or AWS/Azure CLI. Discover CLI operations via help; identify principal and pin account/subscription, profile and region. No mutations or secrets; documented dry-run/what-if allowed. Distinguish default, applied, hard and adjustable quotas; unavailable access → explicit gap.
- **AWS:** verify regional availability, Service Quotas and SDK contracts (`AWSSDK.*`, `AWS.Logger.*`). IAM simulation may omit SCPs/resource policies; report coverage.
- **Azure:** pin REST `api-version`; raw ARM GET only. Distinguish control/data plane permissions and inherited roles. If Microsoft.Quota is unregistered, use service-specific usage. Verify SDK contracts (`Azure.*`, `Microsoft.Azure.*`).
