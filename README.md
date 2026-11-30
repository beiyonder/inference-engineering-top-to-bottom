# Inference Engineering, Top to Bottom

*A 30-day open lab in inference engineering.* The working lab is the **MI300X Inference Lab**.

**[Open the atlas](https://beiyonder.github.io/inference-engineering-top-to-bottom/)** · [Propose an experiment or challenge a claim](https://github.com/beiyonder/inference-engineering-top-to-bottom/issues/new/choose)

If you have ever seen a throughput number and wondered what it means for a person waiting on a response, start here. We will follow a request from client to host, container, engine, model and GPU, then back to the user. We will measure the whole path before we credit a kernel, a scheduler, or a larger machine for a change.

This is Day 0. There are **no vetted public measurements or findings** in this repository yet. Earlier private exploratory runs exist, but they are not evidence for any claim here. A result becomes public only after its workload, environment, raw-to-summary method, limitations, and permission to publish have been checked. Do not treat a proposed experiment as a result.

The series is an ambitious 30-day learning plan, not a promise of seven deployments. The current one-GPU AMD MI300X rental rate is **$1.99/hour**; the working budget is **up to $1,000**, not a commitment to spend it. That rate does not establish an eight-GPU price or cover other costs. Hardware availability, costs, and evidence will decide which branches we pursue.

## The questions

Our first aim is to learn how decisions connect across the stack. We will begin with a small plumbing run and a pinned, single-GPU language-model workload. We will also deliberately practice kernel implementation, model-quality evaluation, and multi-GPU design rather than wait for one benchmark to lead us there. Production scenarios give that practice a purpose: we will work backward from a user's task, traffic, latency and quality needs, and a finite bill. The sequence can change as we learn.

A throughput gain without latency, quality, cost, and workload context is incomplete. A fast answer that violates a permission boundary is not a success. We will distinguish the client queue, host and container overhead, engine scheduling, prefill, decode, KV memory, GPU kernels, and the application-level outcome.

### Seven candidate scenarios

These are **questions to choose from**, not seven promised builds:

1. **Coding agent:** Can a code-editing session keep its first response and subsequent tokens responsive as prompts and tool context grow? Measure task success as well as latency.
2. **Permissioned document assistant:** Can retrieval and generation stay useful without leaking documents across access boundaries? Test authorization and answer quality before speed.
3. **Interruptible voice agent:** Can an agent hear a new turn, stop stale speech, and respond within a conversational delay? Account for speech stages and cancellation, not only model tokens.
4. **Interactive image previews:** Which preview strategy gives a useful first image sooner without changing the final-quality target? Measure user-visible progress and image quality.
5. **Queued video exports:** How should jobs wait, batch, fail, and resume under a finite GPU budget? Measure completion time and output quality, not just frames per second.
6. **Shared hosted API:** What admission, isolation, and fairness policy protects tenants when requests have different sizes? Track per-tenant tails and errors.
7. **Burst and rollout serving:** How does a service handle a sudden load change or a new model revision without losing requests or masking regressions? Track queue growth, recovery, version, and rollback behavior.

We use AMD ROCm and MI300X as a concrete lens, **not a vendor contest**. Kernel and distributed work are deliberate parts of the learning plan. We will implement and profile a bounded kernel with correctness checks, then ask whether its behavior matters in a service. We will study communication and placement, and run multi-GPU experiments if access and terms allow. A diagram, isolated speedup, or theoretical peak is not an end-to-end performance claim.

## Evidence before narrative

Each published claim should name its status: **assumption, hypothesis, observation, inference, or conclusion**. A protocol states a question and expected mechanism before a run. A run records the exact model and revision, software and hardware, launch settings, client workload, request and token distributions, timing definitions, failures, and analysis code or derivation. Report repeated measurements and uncertainty where appropriate. Show both useful work completed and the cost of producing it. If an observation conflicts with a story, change the story.

We do not upload private prompts or documents, credentials, raw private runs, or unreviewed logs and dumps. A result can be public only if its inputs are publishable and its method can be inspected. Curated, sanitized per-request data and logs may be published after review. See [methods](docs/methods.md) and [editorial standards](docs/editorial.md).

## Start here on Day 0

1. Read [the methods](docs/methods.md), then [the sample one-GPU capacity protocol](experiments/one-gpu-capacity/protocol.md). Its manifest is blank by design; it contains no measurement.
2. Pick one prediction: if concurrency rises while the model and prompt/output lengths stay fixed, which metric will change first, and why? Write your mechanism and the condition that would disprove it.
3. Use an [experiment proposal](.github/ISSUE_TEMPLATE/experiment-proposal.yml) to narrow a question, or [challenge a claim](.github/ISSUE_TEMPLATE/evidence-correction.yml) with a traceable citation. You do not need a GPU to inspect an analysis or measurement definition. Read [CONTRIBUTING.md](CONTRIBUTING.md) before running contributed code on a machine with credentials.

There is no leaderboard and no need to buy hardware to participate. A careful counterexample, an analysis reproduced on public data, and a documented GPU replication all improve the lab.

## Repository map

| Path | Purpose |
| --- | --- |
| [`index.html`](index.html), [`_questions/`](_questions/), [`assets/`](assets/) | Public site and evolving questions. |
| [`docs/methods.md`](docs/methods.md) | Measurement and publication method. |
| [`docs/editorial.md`](docs/editorial.md) | Language, claim status, and corrections. |
| [`experiments/one-gpu-capacity/`](experiments/one-gpu-capacity/) | Sample protocol and blank run manifest. |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Ways to participate and safety boundaries. |
| [`.github/ISSUE_TEMPLATE/`](.github/ISSUE_TEMPLATE/) | Propose an experiment or request an evidence correction. |

## Publishing from the repository

The repository is the source. A new question in `_questions/` needs a short front matter block (`title`, `summary`, `phase`, `status`, `order`) and a page body. The home page lists it automatically. Future experiment and concept pages use the `_experiments/` and `_concepts/` collections. The GitHub Pages workflow builds the site on each push to `main` and checks the public-file boundary first. It also builds pull requests without deploying them. Review links, rights, and claims before merging; the automated check cannot prove a file is safe to publish.

Original code and documentation in this repository use the [MIT License](LICENSE). Model weights, datasets, third-party material, and any later contributed results retain their own terms; do not assume this license grants rights to redistribute them.

Future experiments and site chapters will be added only when there is material to publish. The public repository starts clean; the older private lab and its history remain private.
