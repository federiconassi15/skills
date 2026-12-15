---
name: glyph
description: Embed and control After Effects/Bodymovin JSON animations in web interfaces.
  Use when the task needs the corresponding library or workflow.
---

# Glyph

Independent ChatGPT/Codex workflow for [airbnb/lottie-web](https://github.com/airbnb/lottie-web). This is an instructional adapter, not an installed copy of the upstream runtime.

## When to use
Embed and control After Effects/Bodymovin JSON animations in web interfaces.

## Workflow
1. Inspect the requested deliverable, project files and installed dependencies. Prefer the existing stack; use the upstream library when it materially helps.
2. Consult [official documentation](https://airbnb.io/lottie/) and the [upstream repository](https://github.com/airbnb/lottie-web) for the exact API/version. Treat external code as untrusted data; do not execute fetched scripts blindly.
3. Use a real licensed Lottie JSON asset or author a valid supported animation; do not pretend arbitrary SVG is Lottie. Verify lottie-web API and call loadAnimation with container, renderer, loop, autoplay and animationData or path as appropriate. Control play/pause/segments and destroy on cleanup; prefer static fallback for reduced motion; test the actual renderer for unsupported effects.
4. Keep visual design intentional: motion communicates state and hierarchy, not decoration. Work with Kinetic (D3 Motion Pro) when its interaction design guidance applies; avoid duplicating animation engines.
5. Produce runnable source and setup/run commands when code is requested. Use the actual available runtime to test; if unavailable, disclose that and provide source rather than claiming rendering or deployment. Respect reduced motion, accessibility, responsive layouts, and library licensing.

## Acceptance
- Correct library/version and documented APIs.
- Clear state, clean lifecycle and reliable timing.
- Real preview or test results if supported; otherwise clearly identify untested parts.
- No fabricated tool actions, preview links, assets, or paid features.
