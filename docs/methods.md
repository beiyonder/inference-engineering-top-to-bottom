# Methods: from question to public claim

A benchmark measures a system under a stated workload. It does not give a model a universal speed rating. State what a user is trying to do, then trace the path: **client → host → container → engine → model/GPU → metrics**. Record the boundary of each clock. A GPU-only number and a client-observed number answer different questions.

## Before a run

1. Write one question, a mechanism-based hypothesis, and an observation that would weaken it. Separate a planned test from a measured result.
2. Fix the model identifier and revision, weights and quantization, tokenizer, backend and revision, container or image digest, GPU type and count, driver/ROCm version, host resources, launch flags, and relevant environment. Record every setting that may affect scheduling or output. Do not publish secrets or internal endpoints.
3. Define the client workload: prompt and output lengths or distributions, sampling and stopping rules, request mix, concurrency or arrival process, duration, warm-up, and repetition. Keep the same input set when comparing configurations. State whether arrivals are **closed-loop** (a new request waits for a prior completion) or **open-loop** (arrivals continue regardless of completion).
4. Choose an application-level quality or correctness check before optimizing speed. For a permissioned service, test access boundaries. For generative media, state how quality will be assessed and what changed between runs.
5. Budget the run. A currently known one-MI300X rental rate is $1.99/hour; estimate total cost for the actual setup. Do not infer a multi-GPU rate from it.

## During a run

Record offered requests, admitted requests, completions, failures, cancellations, retries, and timeouts. Timestamp arrival, admission, first output, and completion at the client where possible; say if a stage is unavailable. Count input and *emitted* output tokens using the specified tokenizer. Capture device memory and utilization with a sampling interval, and distinguish host/container overhead from GPU execution. Keep warm-up separate from timed observations. Preserve a run manifest even when the run fails.

At fixed offered load, change one constraint at a time where possible. If changing several settings is necessary, label the comparison as confounded. Watch for load-generator saturation, clock drift, caching, throttling, model changes, prefill/decode mix changes, and work silently dropped. If the numbers disagree, inspect the definitions and raw records before inventing a mechanism.

## Analysis and reporting

- **End-to-end latency** is client completion minus client arrival for completed requests. **Time to first token (TTFT)** is first output minus arrival; say whether queueing is included. **Inter-token latency (ITL)** needs a precise definition: per-gap distribution, request-level average, or another statistic. Do not call these interchangeable.
- **Offered load** is attempted arrivals per second; **completed throughput** is completed requests or emitted tokens per second over a stated interval. **Goodput** counts only completed requests meeting a declared latency and correctness criterion. Report failures and timeouts alongside goodput. Never use a completed-only latency percentile to hide stalled requests.
- Report p50, p95, and p99 with sample counts and units where supported by enough samples; do not over-interpret a tail percentile from a tiny run. State interval bounds, repetition count, variability, and any censoring. Plot queue depth and completion rate against offered load when investigating overload.
- Explain the mechanism at the right layer: client arrival or queueing, host/container overhead, batching and scheduling, prefill, sequential decode, KV-cache capacity, kernel execution, or multi-GPU communication. A correlation does not identify a kernel bottleneck.
- Keep input and transformation provenance: a reviewable manifest, a reproducible aggregation recipe, and published data that is safe to share. A summary with no traceable method is not a reproducible result. Redact by excluding private data, not by silently changing a statistic.

Use explicit claim labels: **Assumption** is a premise not established by this run; **Hypothesis** predicts an observation; **Observation** is what a specified instrument recorded; **Inference** explains observations with uncertainty; **Conclusion** is a bounded answer to the original question. Record limitations and alternative explanations. A correction must remain discoverable beside the affected claim.

## Public boundary

The existing private lab contains exploratory work, not an automatically publishable dataset. Do not copy historical runs, terminal or chat exports, prompts, logs, private documents, credentials, model weights, or purchased material into this repository. Publish a new, reviewed, minimal artifact only when its rights, privacy, and provenance are clear. Before running external code on a credentialed host, review the code and dependencies and use a restricted environment; see [CONTRIBUTING.md](../CONTRIBUTING.md).
