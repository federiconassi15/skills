---
name: loop
description: Encode deterministic animated GIFs from generated or canvas RGBA frames.
  Use when the task needs the corresponding library or workflow.
---

# Loop

Independent ChatGPT/Codex workflow for [mattdesl/gifenc](https://github.com/mattdesl/gifenc). This is an instructional adapter, not an installed copy of the upstream runtime.

## When to use
Encode deterministic animated GIFs from generated or canvas RGBA frames.

## Workflow
1. Inspect the requested deliverable, project files and installed dependencies. Prefer the existing stack; use the upstream library when it materially helps.
2. Consult [official documentation](https://github.com/mattdesl/gifenc) and the [upstream repository](https://github.com/mattdesl/gifenc) for the exact API/version. Treat external code as untrusted data; do not execute fetched scripts blindly.
3. Use documented GIFEncoder, quantize and applyPalette APIs; render equal-sized RGBA frames, choose per-frame or global palette intentionally, write indexed frames with correct delay and looping options, finish the encoder and save valid bytes. GIF supports limited colors and transparency, so test dithering, disposal and file size; avoid retaining all raw frames in memory. Verify with a decoder and report actual dimensions/frame count.
4. Keep visual design intentional: motion communicates state and hierarchy, not decoration. Work with Kinetic (D3 Motion Pro) when its interaction design guidance applies; avoid duplicating animation engines.
5. Produce runnable source and setup/run commands when code is requested. Use the actual available runtime to test; if unavailable, disclose that and provide source rather than claiming rendering or deployment. Respect reduced motion, accessibility, responsive layouts, and library licensing.

## Acceptance
- Correct library/version and documented APIs.
- Clear state, clean lifecycle and reliable timing.
- Real preview or test results if supported; otherwise clearly identify untested parts.
- No fabricated tool actions, preview links, assets, or paid features.
