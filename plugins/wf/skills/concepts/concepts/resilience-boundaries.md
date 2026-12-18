# Resilience boundaries

Isolate failures at dependency and workload boundaries. Use circuit breakers to stop repeated failing calls, bulkheads to contain resource exhaustion, timeouts to bound waiting and retry policies to recover from transient failures. Bound retries and respect operation idempotency and end-to-end deadlines. Keep failure handling local to the boundary where possible.
