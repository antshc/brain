# Objective-driven code review

Replace generic review-rule catalogues with investigation objectives and evidence-based verification. Preserve repository-specific constraints and integration contracts.

## Proposed SKILL.md

```markdown
---
name: code-review
description: Detect material defects in code changes through independent investigation and evidence-based verification.
---

# Code Review

Challenge implementation decisions and underlying assumptions. Existing patterns are not proof of correctness.

## 1. Scope

- Discover requirements, constraints, architecture and changes.
- Identify affected behavior, components and contracts.

## 2. Review objectives

- **Correctness:** detect behavioral defects, broken invariants, regressions and missing requirements.
- **Design:** challenge responsibilities, abstractions, dependencies and complexity. Seek simpler solutions and reuse existing capabilities.
- **Reliability:** investigate failure modes, concurrency, resource management and performance.
- **Security:** investigate trust boundaries, permissions and sensitive data handling.
- **Testing:** identify missing behavioral coverage and tests that provide false confidence.

Apply relevant engineering principles and domain knowledge.

## 3. Investigate

- Assign applicable objectives to independent reviewers.
- Partition large changes to ensure complete coverage.
- Inspect every changed source file.
- Trace affected execution paths, callers and dependencies beyond the diff.
- Collect candidate findings without arbitrary limits.

## 4. Verify

Independently challenge each candidate:

- Establish triggering conditions, evidence and material impact.
- Reproduce behavioral defects where practical.
- Consider counterexamples, constraints and design trade-offs.
- Reject disproven, duplicate and purely stylistic findings.

## 5. Report

Order findings by severity. Include file:line, evidence, impact and suggested correction.

Classify findings as:

- **Verified:** conclusively demonstrated.
- **Evidence-backed:** supported by evidence but not conclusively demonstrated.
- **Unverified:** investigation blocked; explain why.

Report coverage, limitations and unresolved risks.

Do not modify code unless requested.
```

## Validation

Compare generic review, objective-driven review, and explicit rules plus objectives on the same PRs with the same model and effort. Measure valid findings, missed defects, false positives, unique design findings, token consumption and execution time. Add specific rules only for demonstrated recurring detection gaps.

The proposed approach is not yet benchmarked. Generic personas and fixed reviewer counts are intentionally omitted.
