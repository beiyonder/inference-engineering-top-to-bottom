# Protocol: one-GPU capacity curve

**Status:** Proposed example. No run is attached. No result or optimal setting is claimed.

## Question and mechanism

For a pinned model and a fixed request mix on one MI300X, how does client-visible service change as the number of simultaneous clients rises? We want the point where more simultaneous work stops improving *useful* completions under a declared latency and correctness target, not only the highest tokens per second.

**Hypothesis:** More requests in flight can improve GPU occupancy at low concurrency. After scheduling and KV-cache pressure grow, queueing and first-token delay may rise faster than completed goodput. This is a mechanism to test, not an observed MI300X behavior. If goodput and latency remain stable across the chosen range, or a client bottleneck explains the change, the hypothesis is not supported by this test.

## Pre-run choices

Fill [the blank manifest](manifest.template.yml) **before** running. Choose a publishable model and immutable revision, tokenizer, exact engine and container revision, quantization, launch flags, one-GPU hardware and ROCm stack, client code revision, and safe input set. Decide prompt and requested output lengths or distributions, sampling and stopping rules, a correctness check, a latency service target, a warm-up rule, concurrency levels, timed duration, repeats, and maximum cost. Record these choices without looking at their outcomes. No example numbers in this file stand in for a measured run.

Use a **closed-loop** client for this curve: each client sends its next request only when its previous request completes. This controls concurrent in-flight work, but its offered request rate changes with latency. Do not use this curve to claim open-loop overload tolerance. Check that the client has spare CPU/network capacity and that input and output behavior are comparable across levels.

## Procedure

1. Confirm the exact manifest, budget, input rights, and a safe host without contributor code running on credentialed infrastructure. Preserve the model and workload across concurrency levels. If a change is unavoidable, start a new comparison.
2. Warm the system under a declared rule; exclude warm-up from timed results. Run the preselected levels, repeat them in a recorded order, and separate repeats. Record attempted, admitted, completed, failed, cancelled, and timed-out requests.
3. Capture client arrival, first output, and completion timestamps. Capture emitted token counts, tokenizer, and time-window boundaries. Sample GPU memory and utilization with the declared tool and interval; record client and host resource pressure. Keep raw records private until they pass the publication review.
4. Aggregate per level and repeat. Derive completed requests/s and emitted tokens/s from the same timed window; derive end-to-end latency, TTFT, and the defined inter-token-gap distribution from client timestamps. Compute goodput as completed, correctness-passing requests within the declared latency target per second. Report exclusions and failure counts.
5. Compare levels with sample counts, p50/p95/p99 where supported, variability across repeats, and a plot of goodput against concurrency. Explain whether queueing, prefill/decode balance, KV use, client load, or another measured factor is consistent with a change. Say when the data cannot distinguish causes.

## Decision rule and limits

A useful operating region must meet the predeclared latency and correctness targets with acceptable failure and cost rates. Select no setting from throughput alone. If the client saturates, token lengths drift, samples are too sparse for a tail estimate, or the manifest is incomplete, mark the comparison inconclusive and repair the test before claiming a capacity limit. A closed-loop curve does not locate the open-loop overload knee; that needs a separate arrival-rate experiment. One GPU also does not predict multi-GPU scaling.

For publication, provide a completed manifest, approved safe-to-share observations or a verifiable aggregate, analysis steps, limitations, and a linked correction path. Until then, this remains a protocol.
