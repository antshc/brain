# Lenses

Select probes that settle the question. Combine results in one How explanation.

## Behavior — contribution of one deployable

- Frame actor, action, object, capability/slice and observable outcome. For API behavior begin with OpenAPI then executing endpoint, DTO and validation.
- Map triggers and convergence: route, GUI, CLI, scheduled job, event/queue, webhook; identify differences in authentication, validation, defaults and serialization before convergence.
- Prove selected executing path. Trace side effects, response, writes, events, calls, notifications and consumer-visible logs/metrics; identify conditions, timing and transaction boundaries. Internal calculations are mechanism, not independent outcomes.
- Provider choice: registry, selector and value/default, evaluation timing, fallback order and demotion criteria (including invalid success), terminal failure, caching, environment-specific doubles. Prove selection, not first candidate.
- Stop at observable effects leaving the deployable; record operation/schema, parameters and errors. Continue with Flow if receiver affects answer.

## Flow — cross-deployable chain

- Identify system entry (external action, schedule or event), not an internal handoff. Trace each in-scope deployable from inbound contract through boundary-relevant work to outbound contract. Use Behavior probes where internal decisions affect outcome.
- For each handoff establish emitter, receiver, route/topic/schema/version, transport and serialization, sync/async behavior, SDK/package/member, caller identity/permissions/TLS, failures/timeouts/retry/idempotency/DLQ, and actual endpoint/resource/account/region binding where relevant.
- Continue while executing source is available and downstream behavior affects question. External managed service/API/database/OS → terminal with contract and binding; out-of-scope sibling → named scope stop. Missing sibling or unverified crossing → gap and verification step, not a proven terminal. Cycle → link back to existing deployable.
- Cite both ends and binding of internal crossings; external semantics from authoritative provider/protocol sources. Distinguish configured resource from documented guarantees. If runtime matters, correlate observed handoffs under one trace ID.
- Diagram lanes represent independently executing deployables, not libraries or deployment artifacts. Label each crossing with contract; show unresolved crossings.

## Data — governed item and store

- Schema: actual engine, store binding (resource/account/region), keys, cardinality, indexes/projections, partition and sort encoding, discriminator, persisted attributes/types/optionality and serializer output; consider legacy and external writers.
- Access: enumerate relevant callers, read/write filters, sorts, counts and pagination; map each pattern to serving key/index and each index to usage. Record scans, post-fetch filters and unused keys.
- Ownership: authoritative writer, all readers and writers across checkouts, grants and actual execution. Permission proves capability, not actual writes. Identify coordination and readers coupled to writer-owned attributes.
- Consistency: engine/config/read option, index/cache/replica lag and stale-read handling; actual atomic transaction scope and half-failure state. Check read-after-write guarantees against selected access path.
- Migration: old/new shape compatibility, expand/backfill/switch/drop order, backfill mechanism and completion signal, rollback, cold items and DDL locks where applicable.
- Concurrency: racing writes, conditional predicate or version guard, conflict handling and retry re-read, atomic update vs read-modify-write, idempotency key and dedupe lifetime vs retry window. Find unguarded writers.
- Retention: expiry attribute/unit, setting and refresh path, logical vs physical removal latency, filtering, archive confirmation, soft/hard deletion, compliance minima and privacy maxima.
- If source cannot settle persisted shape, query plan, actual consistency or race, request an authorized safe runtime check. State the consequence of unknowns.
