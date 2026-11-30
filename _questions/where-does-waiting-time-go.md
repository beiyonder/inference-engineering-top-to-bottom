---
title: Where does waiting time go?
description: A measurement plan for client wait, engine queueing, prefill, and decode.
summary: Measure client and engine time separately to locate a slow request.
phase: Day 0
status: Open question
order: 1
---
<article class="question-page" aria-labelledby="question-title">
  <div class="question-back"><a href="{{ '/' | relative_url }}#questions">← All questions</a></div>
  <header class="question-header">
    <p class="edition"><span class="edition-dot" aria-hidden="true"></span> Day 0 / Open question</p>
    <h1 id="question-title">Where does waiting time go?</h1>
    <p class="question-deck">A plan to measure client wait, engine queueing, prefill, and decode separately.</p>
  </header>
  <div class="question-content">
    <nav class="question-index" aria-label="On this page">
      <span>On this page</span>
      <ol>
        <li><a href="#question">Question</a></li>
        <li><a href="#hypothesis">Prediction</a></li>
        <li><a href="#evidence">Measurement plan</a></li>
        <li><a href="#state">Status</a></li>
      </ol>
    </nav>
    <div class="question-prose">
      <h2 id="question">Question</h2>
      <p>Where does a slow request spend time? The client records the interval from sending a request to receiving the first and final output. The server can measure admission, scheduling, prefill, and decode at different boundaries.<sup><a href="#note-clock" aria-label="Read note 1">1</a></sup></p>
      <p>We need both views to distinguish a queue delay from longer model execution. A GPU trace can then locate time spent in kernels.</p>

      <h2 id="hypothesis">Prediction</h2>
      <p>As concurrent demand rises, engine waiting time may increase before per-token execution time changes much.<sup><a href="#note-engine" aria-label="Read note 2">2</a></sup></p>

      <h2 id="evidence">Measurement plan</h2>
      <ul>
        <li>Record the client's request start, first response, and final response at a stated measurement boundary.</li>
        <li>Use engine-side timing to distinguish queueing, prefill, and decode where the engine exposes them.</li>
        <li>Keep model, input and output lengths, concurrency, and sampling settings explicit while changing one variable.</li>
        <li>Compare client and engine views. Mark unmeasured gaps instead of assigning them to the GPU.</li>
      </ul>
      <p>Compare the timing distributions at each load level. If engine waiting stays small, inspect prefill duration, input lengths, and CPU work before changing the scheduler.</p>

      <div class="question-state" id="state"><span>Status</span><p>Protocol in preparation. No public run yet.</p></div>
      <p class="question-next"><a href="https://github.com/beiyonder/inference-engineering-top-to-bottom/issues/new/choose">Suggest a missing measurement.</a></p>
    </div>
    <aside class="question-notes" aria-label="Notes and sources">
      <h2>Notes</h2>
      <p id="note-clock"><span>1</span> A client clock and an engine clock do not start at the same boundary. See <a href="https://www.baseten.co/inference-engineering/book/01-prerequisites/1.4-measuring-latency-and-throughput.md">measuring latency and throughput</a>.</p>
      <p id="note-engine"><span>2</span> vLLM exposes waiting and running request counts and timing metrics. See <a href="https://docs.vllm.ai/en/stable/design/metrics/">engine metrics</a>.</p>
    </aside>
  </div>
</article>
