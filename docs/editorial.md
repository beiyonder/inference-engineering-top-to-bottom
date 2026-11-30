# Editorial standard

We aim for roughly **80% ASD-STE100-inspired clarity** and **20% human voice**. This is a writing preference, **not a claim of formal ASD-STE100 compliance or certification**. We do not reproduce or distribute the controlled specification. We use short active sentences, one main idea at a time, stable technical terms, and concrete units. A human detail can help a reader care; it must not replace evidence.

## Write for a careful stranger

Start with the question, the setup, and the result status. Use the same word for the same thing: *offered load* is not *completed throughput*; a *token* is not a *request*; *first-token latency* is not *total latency*. Expand a term when first used. State whose clock or boundary defines a time. Prefer “The client sent 20 requests per second” to “The system was stressed.” Avoid triumphal titles and vendor rivalry. Say “We do not know” when a missing measurement matters.

Use these labels when making technical claims:

| Label | Meaning | Example without a claimed result |
| --- | --- | --- |
| **Assumption** | A premise used to design the test. | “The request mix represents the target use case.” |
| **Hypothesis** | A mechanism and a falsifiable prediction. | “If the KV cache fills, waiting time will rise before compute utilization does.” |
| **Observation** | A recorded value with instrument, workload, and unit. | “The client log records request arrival and completion timestamps.” |
| **Inference** | A possible mechanism derived from observations, with alternatives. | “Queueing may explain a larger tail; host delay remains possible.” |
| **Conclusion** | A bounded answer supported by the stated test. | “Under this workload and configuration, A met the declared criterion.” |

The examples illustrate wording; they are **not lab findings**. A graph needs readable axes, units, sample sizes, the benchmark boundary, and a caption that does not overclaim. Show negative and ambiguous outcomes. Separate measured values from estimates and theoretical limits. Link every public conclusion to its protocol, manifest, safe evidence, and analysis method.

## Corrections

A reader can use the [evidence correction issue](../.github/ISSUE_TEMPLATE/evidence-correction.yml) to flag a definition, computation, provenance, privacy concern, or unsupported claim. Triage the issue as **open**, **investigating**, **corrected**, or **not substantiated** with a reason. A correction should update the affected page or artifact, identify the old and new statement, explain the effect on conclusions, and link to the issue. Do not silently rewrite a claim as if the earlier version never existed. If a privacy or credential leak is possible, report it without posting the secret or personal data in a public issue; remove public exposure through the appropriate repository channels before discussing details.
