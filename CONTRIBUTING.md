# Contributing

You do not need a GPU to help. This is a public lab for questions, reproducible methods, and corrections—not a place to deposit a private benchmark dump. GitHub issues and pull requests are the discussion and review path; there is no separate community platform.

## Four useful contributions

1. **Propose a scoped experiment.** Open an [experiment proposal](.github/ISSUE_TEMPLATE/experiment-proposal.yml). Name one decision, one controlled workload, a mechanism-based prediction, a falsifying observation, a quality or correctness check, a cost estimate, and the minimal evidence needed. A candidate scenario is not a commitment to deploy it.
2. **Challenge a claim.** Open an [evidence correction](.github/ISSUE_TEMPLATE/evidence-correction.yml) with a page or artifact link, the exact statement, your reason, and a way to check it. Prefer a narrow counterexample to a general objection. Do not put private inputs or credentials in an issue.
3. **Reproduce analysis without a GPU.** Use only published, approved data and the documented aggregation method. Compare units, denominators, exclusions, missing requests, and percentile definitions. Share the command or method, software versions, and a small diff or table of your derived values. If data are not available, say what cannot be reproduced rather than inventing them.
4. **Replicate a GPU run.** Start from its protocol and a fresh manifest. Record your own model revision, image digest, driver/ROCm, hardware, engine, settings, workload, timestamps and failures, analysis method, and cost. Mark differences from the original environment. Publish only reviewed, rights-cleared evidence; results from another machine are a replication, not the same run.

For a pull request, identify which question it answers, what changed, how you checked it, and what remains uncertain. A protocol-only change needs no fabricated output. Keep one experiment or correction per pull request when practical. Link the issue and affected claim. Explain altered statistical definitions or sampling choices before comparing numbers.

## Safety and publication boundary

Never execute an unreviewed contributor script, model loader, container, dependency install, or network fetch on a machine that holds cloud credentials, SSH keys, tokens, private documents, or production access. Inspect source and pinned dependencies first; prefer an isolated, least-privilege, non-credentialed environment with bounded network and spend. A manifest is evidence of configuration, not permission to run arbitrary code. Do not ask another contributor to expose a token or run a remote command on trust.

Do not submit raw private runs, logs, chat or terminal exports, prompts with private text, internal endpoints, model weights without redistribution rights, copied book content, PDFs, or credentials. Ignore rules reduce accidents but are not a privacy control. Before publication, check provenance, license, rights, secret scans, personally identifying data, and the smallest publishable evidence. If an unsafe artifact is discovered, stop sharing it and alert maintainers without quoting sensitive contents in a public issue.

## Claim and correction status

Use **assumption**, **hypothesis**, **observation**, **inference**, and **conclusion** as defined in [the methods](docs/methods.md). Include workload and units with any observed metric. Claims may be marked **proposed**, **under measurement**, **supported within stated limits**, or **revised**; a protocol alone remains proposed. Correction issues use **open**, **investigating**, **corrected**, or **not substantiated**, with a reason and a link from the affected public claim. The issue history should show what changed, not erase a disagreement. See [editorial standards](docs/editorial.md).
