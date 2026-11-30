---
title: Where does waiting time go?
description: A Day 0 question about separating client, host, queue, prefill, and decode time before claiming an inference bottleneck.
summary: Before tuning the GPU, can we separate time spent waiting from time spent computing?
phase: Day 0
status: Open question
order: 1
---
<article class="question-page" aria-labelledby="question-title">
  <div class="question-back"><a href="{{ '/' | relative_url }}#questions">← All questions</a></div>
  <header class="question-header">
    <p class="edition"><span class="edition-dot" aria-hidden="true"></span> Day 0 / Open question</p>
    <h1 id="question-title">Where does waiting time go?</h1>
    <p class="question-deck">Before tuning the GPU, can we separate time spent waiting from time spent computing?</p>
  </header>
  <div class="question-content">
    <aside class="question-margin"><span>Why this comes first</span><p>One end-to-end number can hide several different mechanisms.</p></aside>
    <div class="question-prose">
      <h2>The question</h2>
      <p>When a request feels slow, which part of the path accounts for the delay? The client sees one interval. Inside it, the request crosses a host and container, enters an engine, waits for scheduling, runs prefill and decode on a model, then returns to the client.</p>
      <p>Those intervals are not interchangeable. A faster kernel may leave queue time untouched. A shorter queue may improve the user’s wait without changing how quickly one token is computed.</p>

      <h2>Working hypothesis</h2>
      <p>As concurrent demand grows, waiting inside the engine may grow before the device’s per-token work changes much. This is a prediction to test, not an observation about this system.</p>

      <h2>What would count as evidence?</h2>
      <ul>
        <li>Record the client’s request start, first response, and final response at a stated measurement boundary.</li>
        <li>Use engine-side timing to distinguish queueing, prefill, and decode where the engine exposes them.</li>
        <li>Keep model, input and output lengths, concurrency, and sampling settings explicit while changing one variable.</li>
        <li>Compare client and engine views. Mark unmeasured gaps instead of assigning them to the GPU.</li>
      </ul>
      <p>A useful result could challenge the hypothesis. If queue time stays small but prefill expands, the next question changes. If clocks or instrumentation do not align, the gap stays unknown.</p>

      <div class="question-state"><span>Current evidence</span><p>No vetted public run answers this question yet. Earlier private exploratory work is not used here as evidence.</p></div>
      <p class="question-next">Have a measurement boundary we should not miss? <a href="https://github.com/beiyonder/inference-engineering-top-to-bottom/issues/new/choose">Open an issue.</a></p>
    </div>
  </div>
</article>
