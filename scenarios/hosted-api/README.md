# Hosted inference API

Several tenants send interactive and batch requests to shared model capacity. Requests vary in input length, output length, priority, and cache reuse. A burst can fill queues while a new replica is still loading its model.

## Questions to turn into labs

- Which admission and queue limits protect interactive latency without starving batch work?
- How do tenant quotas, cache-aware routing, and replica placement affect fairness and cost?
- What happens to in-flight requests during cancellation, a cold start, a failed replica, or a model rollout?
- On one eight-GPU node, how do eight replicas compare with tensor-parallel serving under the same workload and cost accounting?

Measure offered, admitted, rejected, completed, failed, and cancelled work by tenant. Record queue depth, TTFT, token gaps, end-to-end time, quality, and cost per SLO-compliant result. Simulated host loss is not a measured multi-host failover test.
