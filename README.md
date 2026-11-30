# Inference Engineering, Top to Bottom

A 30-day study of inference engineering using AMD Instinct MI300X and ROCm.

[Website](https://beiyonder.github.io/inference-engineering-top-to-bottom/) · [Experiment proposals and corrections](https://github.com/beiyonder/inference-engineering-top-to-bottom/issues/new/choose)

Philip Kiely's [*Inference Engineering*](https://www.baseten.co/inference-engineering/) provides a starting map. I will work from production scenarios: define the workload and requirements, choose models and infrastructure, build components, run experiments, and explain what the measurements show.

Day 0 contains a [measurement plan](docs/methods.md), an [initial lab protocol](labs/one-gpu-capacity/protocol.md), and an [open question](https://beiyonder.github.io/inference-engineering-top-to-bottom/questions/where-does-waiting-time-go/). There is no public benchmark report yet.

The one-GPU rental rate is **$1.99/hour**. The compute budget is **up to $1,000**. The eight-GPU rate and availability need separate confirmation.

## Areas of work

- **Application and model:** choose a task, evaluate output quality, and define latency and cost requirements.
- **Serving:** run vLLM and other relevant software; inspect batching, scheduling, KV memory, streaming, and queueing.
- **GPU kernels:** implement and profile bounded operations on MI300X; test numerical behavior and memory layout.
- **Distributed inference:** study placement and communication; compare replicas and model parallelism when hardware permits.
- **Operations:** test overload, cancellation, deployment, recovery, observability, and unit cost.

Kernel and multi-GPU work are planned parts of the study. The production scenarios give them concrete workloads. AMD hardware and ROCm are the primary environment; this is not a GPU-vendor comparison.

## Production scenarios

Five candidate systems:

1. **Coding agent:** long context, repeated prefixes, tool calls, and cancellations. Measure task latency and cache behavior.
2. **Access-controlled document assistant:** retrieval over permitted documents. Evaluate answer quality, citations, and tenant isolation.
3. **Voice support agent:** streaming recognition, LLM response, and speech synthesis. Measure first audible response, gaps, and interruption.
4. **Creative studio:** interactive image or video previews with queued final renders. Study quality, denoising time, memory use, and scheduling.
5. **Hosted inference API:** interactive and batch tenants sharing capacity. Test admission, routing, cold starts, failures, and cost.

## Experiment records

Published reports will include the workload, environment, commands, measurements, calculation, and limitations. See [methods](docs/methods.md) for timing definitions and [editorial standards](docs/editorial.md) for how claims and corrections are recorded. Private prompts, credentials, and unreviewed logs stay out of the public repository.

## Participate

Use an [experiment proposal](.github/ISSUE_TEMPLATE/experiment-proposal.yml) to suggest a controlled test. Use an [evidence correction](.github/ISSUE_TEMPLATE/evidence-correction.yml) to point to a specific error. You can inspect calculations or definitions without GPU access. See [CONTRIBUTING.md](CONTRIBUTING.md) before submitting code or data.

## Repository map

| Path | Purpose |
| --- | --- |
| [`site/`](site/) | Jekyll source for the website, questions, experiments, concepts, and assets. |
| [`labs/`](labs/) | Runnable protocols, manifests, analysis, and reviewed results. |
| [`scenarios/`](scenarios/) | Production settings and the engineering questions they introduce. |
| [`docs/methods.md`](docs/methods.md) | Measurement and publication method. |
| [`docs/editorial.md`](docs/editorial.md) | Language, claim status, and corrections. |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Ways to participate and safety boundaries. |
| [`.github/ISSUE_TEMPLATE/`](.github/ISSUE_TEMPLATE/) | Propose an experiment or request an evidence correction. |

## Publishing from the repository

The repository is the source. A new question in `site/_questions/` needs a short front matter block (`title`, `summary`, `phase`, `status`, `order`) and a page body. The home page lists it automatically. Future experiment and concept pages use `site/_experiments/` and `site/_concepts/`. The GitHub Pages workflow builds **only `site/`** on each push to `main` and checks the public-file boundary first. It also builds pull requests without deploying them. Review links, rights, and claims before merging; the automated check cannot prove a file is safe to publish.

Original code and documentation in this repository use the [MIT License](LICENSE). Model weights, datasets, third-party material, and any later contributed results retain their own terms; do not assume this license grants rights to redistribute them.

