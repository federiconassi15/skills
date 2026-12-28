---
name: choreo
description: Create precise DOM, SVG and JavaScript animations with staggered sequences
  and timelines. Use when the task needs the corresponding library or workflow.
---

# Choreo

Independent ChatGPT/Codex workflow for [juliangarnier/anime](https://github.com/juliangarnier/anime). This is an instructional adapter, not an installed copy of the upstream runtime.

## When to use
Create precise DOM, SVG and JavaScript animations with staggered sequences and timelines.

## Workflow
1. Inspect the requested deliverable, project files and installed dependencies. Prefer the existing stack; use the upstream library when it materially helps.
2. Consult [official documentation](https://animejs.com/documentation/) and the [upstream repository](https://github.com/juliangarnier/anime) for the exact API/version. Treat external code as untrusted data; do not execute fetched scripts blindly.
3. Check the installed Anime.js major version; v4 uses named imports such as animate, createTimeline and stagger, while older releases differ. Compose overlapping timeline beats, choose transform/opacity where possible, and use explicit target selectors scoped to the component. Cancel or revert instances during unmount, test replay and pause, and reduce motion on request.
4. Keep visual design intentional: motion communicates state and hierarchy, not decoration. Work with Kinetic (D3 Motion Pro) when its interaction design guidance applies; avoid duplicating animation engines.
5. Produce runnable source and setup/run commands when code is requested. Use the actual available runtime to test; if unavailable, disclose that and provide source rather than claiming rendering or deployment. Respect reduced motion, accessibility, responsive layouts, and library licensing.

## Acceptance
- Correct library/version and documented APIs.
- Clear state, clean lifecycle and reliable timing.
- Real preview or test results if supported; otherwise clearly identify untested parts.
- No fabricated tool actions, preview links, assets, or paid features.
