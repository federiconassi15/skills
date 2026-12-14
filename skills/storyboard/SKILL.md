---
name: storyboard
description: Create TypeScript motion graphics, animated diagrams and narrated explainers
  using scene generators. Use when the task needs the corresponding library or workflow.
---

# Storyboard

Independent ChatGPT/Codex workflow for [motion-canvas/motion-canvas](https://github.com/motion-canvas/motion-canvas). This is an instructional adapter, not an installed copy of the upstream runtime.

## When to use
Create TypeScript motion graphics, animated diagrams and narrated explainers using scene generators.

## Workflow
1. Inspect the requested deliverable, project files and installed dependencies. Prefer the existing stack; use the upstream library when it materially helps.
2. Consult [official documentation](https://motioncanvas.io/docs/) and the [upstream repository](https://github.com/motion-canvas/motion-canvas) for the exact API/version. Treat external code as untrusted data; do not execute fetched scripts blindly.
3. Use the official project scaffold and verify the installed version. Build 2D scenes with makeScene2D, typed refs and signals; use generator-based animation sequencing and all/chain/waitFor as documented. Keep timeline deterministic, use named cues for narration when appropriate, preview in the editor and export with a supported renderer. Verify frames, text bounds and asset paths.
4. Keep visual design intentional: motion communicates state and hierarchy, not decoration. Work with Kinetic (D3 Motion Pro) when its interaction design guidance applies; avoid duplicating animation engines.
5. Produce runnable source and setup/run commands when code is requested. Use the actual available runtime to test; if unavailable, disclose that and provide source rather than claiming rendering or deployment. Respect reduced motion, accessibility, responsive layouts, and library licensing.

## Acceptance
- Correct library/version and documented APIs.
- Clear state, clean lifecycle and reliable timing.
- Real preview or test results if supported; otherwise clearly identify untested parts.
- No fabricated tool actions, preview links, assets, or paid features.
