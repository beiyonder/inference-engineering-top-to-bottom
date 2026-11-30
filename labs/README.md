# Labs

A lab contains a question, a protocol, and the artifacts needed to check its result. The first lab is [one-GPU capacity](one-gpu-capacity/protocol.md). Its manifest is a template; it contains no measurements.

For a new lab, add a named directory with:

1. `protocol.md`: use case, hypothesis, controlled workload, comparison, metrics, quality check, stopping rule, and known limits.
2. `manifest.template.yml` or a run-specific manifest: exact model, hardware, software, settings, and provenance. Complete the manifest before interpreting a result.
3. Analysis code and reviewed, publishable inputs when a run exists. Show how to regenerate each table or figure. Keep private prompts, credentials, raw logs, and unreviewed outputs outside this repository.
4. A report only after measurement. Link its claim to the run manifest and analysis. A site page in `site/_experiments/` may present the same lab for readers without copying its raw evidence.

Do not create a result file to fill a directory. A failed or inconclusive run can be reported when its conditions and output are preserved safely. See [methods](../docs/methods.md) and [contributing](../CONTRIBUTING.md).
