---
name: prism
description: Create interactive 3D web scenes, spatial interfaces and visualizations
  with declarative custom elements. Use when the task needs the corresponding library
  or workflow.
---

# Prism

Independent ChatGPT/Codex workflow for [lume/lume](https://github.com/lume/lume). This is an instructional adapter, not an installed copy of the upstream runtime.

## When to use
Create interactive 3D web scenes, spatial interfaces and visualizations with declarative custom elements.

## Workflow
1. Inspect the requested deliverable, project files and installed dependencies. Prefer the existing stack; use the upstream library when it materially helps.
2. Consult [official documentation](https://lume.io/) and the [upstream repository](https://github.com/lume/lume) for the exact API/version. Treat external code as untrusted data; do not execute fetched scripts blindly.
3. Verify Lume version and scene custom-element APIs; build with lume-scene and appropriate 3D nodes, explicit sizing, camera/light choices, and responsive input. Keep readable DOM alternatives for key information; cap geometry/material complexity and respect reduced motion. Check WebGL availability, provide static fallback and dispose listeners/resources on teardown.
4. Keep visual design intentional: motion communicates state and hierarchy, not decoration. Work with Kinetic (D3 Motion Pro) when its interaction design guidance applies; avoid duplicating animation engines.
5. Produce runnable source and setup/run commands when code is requested. Use the actual available runtime to test; if unavailable, disclose that and provide source rather than claiming rendering or deployment. Respect reduced motion, accessibility, responsive layouts, and library licensing.

## Acceptance
- Correct library/version and documented APIs.
- Clear state, clean lifecycle and reliable timing.
- Real preview or test results if supported; otherwise clearly identify untested parts.
- No fabricated tool actions, preview links, assets, or paid features.
