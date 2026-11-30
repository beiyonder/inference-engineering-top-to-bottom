# Coding agent

A developer asks an agent to inspect code, edit files, use tools, and continue after tool results arrive. A session may reuse a long prefix while appending small amounts of new text. The application must ignore stale tool results after a user cancels or changes a task.

## Questions to turn into labs

- How much of a turn's elapsed time is tool wait, client/server queueing, prefill, decode, or response delivery?
- When do prefix-cache hits help the complete task, and when does session-affine routing make queueing worse?
- Does cancelling a turn release model and KV work promptly? Which tool calls continue after cancellation?
- For an eight-GPU node, when do independent session replicas serve more useful turns than a sharded model?

A lab needs a safe trace or a specified synthetic mix of turns, appends, tool gaps, output lengths, and cancellations. Record task completion and correctness alongside TTFT, token gaps, cache use, and cost. A faster decode step alone does not measure the agent's task latency.
