# Quality-attributes review

Follow the shared contract; return `AXIS: quality-attributes`. Review every assigned file and relevant surrounding change for non-defect quality concerns. Concrete incorrect behavior belongs to `bugs`; design smells belong to `code-smells`.

## Inspection

- Testability: specific changed high-risk behavior lacks an effective verification seam or scenario with a stated expected result. Missing tests alone are not a bug. Tests for changed error, authorization or API contracts that assert only the status code leave the body and schema unprotected; suggest asserting the raw body or a snapshot. When the repository already runs mutation testing (for example Stryker.NET), surviving mutants on changed lines are evidence of weak assertions.
- Operability: changed behavior impairs diagnosis, observability, or recovery procedures with a demonstrated operational cost.
- Capacity: evidenced resource/scaling concerns without a demonstrated behavioral regression; state the workload and evidence, not hypothetical optimization.

Inspect implementation, usage, configuration and relevant tests. Discover introduced or materially worsened quality concerns. Validate actionable costs and classify evidence-backed potential risks under the shared contract; omit preferences from PR comments. For an already reported defect, include its test scenario in that finding rather than duplicating it here.

## Finding content

Supply evidenced quality impact, applicable conditions, symbols/path, and the smallest improvement to the shared conversation draft. Frame it as a suggestion, not a proven bug. Use the shared coverage and finding contract without a finding limit.
