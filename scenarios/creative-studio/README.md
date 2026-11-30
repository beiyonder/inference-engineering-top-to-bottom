# Creative studio

A user wants an early image or short video preview and a higher-quality final render. Preview and export jobs have different deadlines, output sizes, and quality expectations. A long export must not hide the waiting time of a new preview.

## Questions to turn into labs

- Which model, resolution, step count, and guidance settings yield a useful preview at an acceptable cost?
- How much time is spent in text/image encoding, denoising, attention, VAE decoding, and output transfer?
- How should urgent preview and offline export jobs share or separate GPU capacity?
- When does an eight-GPU context-parallel render beat independent render replicas for the selected clip?

Compare fixed prompts and seeds with a quality rubric. Record resolution, frame count, step count, memory peak, queue wait, failures, and cost per accepted output. A lower-resolution or fewer-step image is a different quality condition, not a free speedup.
