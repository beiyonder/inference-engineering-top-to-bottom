# Access-controlled document assistant

A user asks a question over documents with access rules. Retrieval selects evidence, a model generates an answer, and the response cites its sources or abstains. Permission changes and document revisions must apply before cached text is reused.

## Questions to turn into labs

- What answer and citation quality does a smaller model provide under the same retrieval and task set?
- How do long retrieved passages change prefill time, cache occupancy, and the latency of other requests?
- Can a cache or router reuse a prefix across authorization scopes without exposing restricted material?
- When does a bounded multi-step retrieval path improve answer quality enough to justify extra calls and cost?

Use a synthetic, permissioned corpus with deliberately similar documents across scopes. Test denied access, stale revisions, incorrect citations, and correct abstention. Do not put private documents or real user prompts into public results.
