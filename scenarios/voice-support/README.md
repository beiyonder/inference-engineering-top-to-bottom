# Voice support agent

A caller speaks, an endpoint detector and recognizer process audio, a language model forms a response, and speech synthesis streams it back. The caller can interrupt at any time.

## Questions to turn into labs

- Which stage dominates the time from speech endpoint to the first meaningful audible response?
- How do audio chunking and endpoint rules change response time, transcript errors, and playback gaps?
- What model or synthesis work continues after an interruption, and how quickly does playback stop?
- Would separate stage placement improve tail latency enough to justify extra GPU memory and network time?

Timestamp audio input, endpoint decision, partial/final transcript, first model token, first synthesized audio, and actual playback. Evaluate whether the answer is correct. A quick acknowledgement does not count as a completed answer.
