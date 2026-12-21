<!-- @: Select one mode block. Repeat subsections as needed. Strip unused sections and author hints. -->
<!-- @: Preserve caller structure and markers. Update requested scope only. -->
<!-- @: One H1 in standalone pages. Keep owner format for fragments. Use navigable headings. -->
<!-- @: Tag code fences. Number sequences. Use bullets or tables for facts. -->
<!-- @: Apply router Confluence fence mapping. Preserve code. -->
<!-- @: Prefer repo-relative links. Honor destination link/TOC rules. No literal GitHub TOC. -->
<!-- @: Report unknown facts separately. Keep applicable sections. -->
<!-- @: Place troubleshooting after main content/verification, before related docs. Use supported causes and conditional fixes. -->
<!-- @: Each case: symptom, checks, conditional resolution and success. Escalate via supplied path only. -->
<!-- @: Link extensive troubleshooting. New pages within scope only. -->

# {{title; Task or subject in sentence case}}

{{introduction; Required. Purpose, scope and intended result in 1–3 sentences.}}

<!-- @: OPTIONAL Audience; include when required expertise is unclear from the opening. -->

## Audience

{{audience; Required background.}}

<!-- @: OPTIONAL table of contents; include for long pages only when the renderer needs an inline TOC; use supported syntax. -->

<!-- @: OPTIONAL Prerequisites; include required access, versions, tools, prior knowledge or initial state before dependent actions. -->

## Prerequisites

- {{prerequisite; Actual dependency.}}

<!-- @: REQUIRED main content; select exactly one of the following four mode blocks and remove the others. -->

<!-- @: TUTORIAL block; show the learning result and guided walkthrough with observable checkpoints; link substantial explanation separately. -->

## {{learningTask; What the learner builds}}

{{learningResult; Concrete learning result.}}

1. {{guidedAction; Action and expected observable result.}}

<!-- @: HOW-TO block; solve one task with ordered actions; include branches, cleanup or recovery only when relevant. -->

## {{task; Verb phrase describing the task}}

1. {{action; One action with supplied exact commands or UI labels.}}

<!-- @: REFERENCE block; organize facts like the documented system; include applicable fields, options, defaults, limits and errors; link procedures separately. -->

## {{referenceSubject; Component, option group or interface}}

{{referenceFacts; Verified technical facts.}}

<!-- @: EXPLANATION block; answer one why question with context and reasoning; include supported history, decisions, alternatives and tradeoffs when relevant. -->

## {{concept; Concept or design question}}

{{reasoning; Context, constraints and rationale.}}

<!-- @: README entry page: within the selected mode, include purpose and paths to getting started and detailed docs; support, contribution and maintenance links are optional. -->

<!-- @: REQUIRED verification content for tutorial/how-to; omit this heading when checks are already in steps; omit for reference/explanation unless requested. -->

## Verify the result

{{successCheck; Action, observable result and interpretation.}}

<!-- @: OPTIONAL Examples; include concrete examples that clarify facts or use; tutorial examples belong in the walkthrough. -->

## Examples

{{examples; Realistic examples; tag code fences per the destination's supported languages.}}

<!-- @: OPTIONAL Limitations; include verified boundaries or unsupported cases affecting use. -->

## Limitations

- {{limitation; Relevant bound or unsupported case.}}

<!-- @: OPTIONAL Troubleshooting; include known failure symptoms with supported diagnostic and recovery actions; omit when no useful cases are supplied. -->

## Troubleshooting

<!-- @: Repeat per supported case; use the recognizable symptom or exact error as the heading; preserve commands and log strings exactly in code formatting. -->

### {{symptom; Recognizable symptom or exact error message}}

{{observation; What the reader observes and when it occurs.}}

1. {{diagnosticCheck; Check and what its result establishes; identify cause as confirmed only when evidence confirms it.}}
2. {{resolution; Supported corrective action and the condition under which it applies.}}
3. {{verification; Observable confirmation that the problem is resolved.}}

<!-- @: OPTIONAL Related documentation; include relevant background, tasks, reference or next pages only. -->

## Related documentation

- [{{linkText; Specific destination title}}]({{target; Relative path or external URL}})
