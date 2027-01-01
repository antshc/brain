# Rationale template

The prose that ships alongside the type sketch, as `synthesis/rationale.md`. One page. Sentence-case headings, no boilerplate. Replace the italic notes with actual content.

## Problem

*One paragraph. What we're trying to do, and what about the existing system or constraints makes the shape non-obvious. If Phase A surfaced constraints the design must honor (existing types to interop with, callers we can't break, invariants that crossed our boundary), name them here so the reader sees the same constraints you saw.*

## Docs basis

*One line per repo doc the shape builds on, as `path:line` plus title and how: architecture, Concepts, ADRs, services, deployables. Under each applied Concept with a `Forks` section, record the answer to each question and its evidence; list unanswered ones in Open questions and risks. Then each undocumented placement as an explicit decision, and each docs vs code drift with the side the design follows. Write "No repository docs found" when none exist.*

## Usage (caller's view)

*Write this first, before the type sketch. Show the README or quickstart the consumer reads, plus two or three realistic call sites in their own code. What they import, what they call, what comes back. The type sketch in [Shape](#shape) is derived from this. The two must agree. When they diverge, reconcile the sketch to the usage, not the reverse. The caller's experience is the spec. The types serve it.*

## Shape

*The recommended architecture. Data structures first. Then how data flows through the signatures. Name the load-bearing decisions. State which invariants are encoded in types, where validation lives, and what the system deliberately does not do. Judge interface depth explicitly. State what complexity the public surface hides, what remains exposed to callers, and why the interface is no larger than needed. Cite the principle behind each decision (e.g., `per Boundary discipline`). Don't restate it.*

## Synthesis decision

*Why this whole-shape option best fits the usage and documented constraints. Then principles applied: each principle and where the design follows it or why it deviates.*

## Tradeoffs accepted

*One bullet per tradeoff the chosen shape makes. Form: "we accept X in exchange for Y." Name anything a future reader might mistake for an oversight, including things that look like premature optimization or premature simplification.*

## Open questions and risks

*List unresolved design gaps, risks and decisions that need human input. Phrase them as questions so the answer can resolve them.*

## Next implementation step

*The first thing to build against the sketch. One sentence. What you'd start writing immediately after the sketch (or after Phase C sign-off, if a checkpoint was requested).*
