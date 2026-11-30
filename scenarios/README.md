# Production scenarios

These are candidate service settings. Each brief states an application contract and several questions that could lead to a lab. A brief is not a deployed system or a measured result. Select a workload and thresholds before running a comparison.

| Scenario | Main engineering tension |
| --- | --- |
| [Coding agent](coding-agent/README.md) | Reused context, tool waits, cancellation, and session latency. |
| [Document assistant](document-assistant/README.md) | Retrieval quality, permission boundaries, model choice, and cost. |
| [Voice support](voice-support/README.md) | Endpointing, streaming stages, first audible response, and interruption. |
| [Creative studio](creative-studio/README.md) | Preview versus final quality, denoising cost, and queued jobs. |
| [Hosted API](hosted-api/README.md) | Tenant isolation, admission, placement, rollout, and unit economics. |

Each scenario can generate several labs. Conversely, a kernel or distributed-systems lab can compare workloads from more than one scenario. Keep simulation, replay, and physical GPU measurements distinct.
