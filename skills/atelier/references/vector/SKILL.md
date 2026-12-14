---
name: vector
description: Build animated 2D graphics with a renderer-independent drawing API. Use
  when the task needs the corresponding library or workflow.
---

# Vector

Independent ChatGPT/Codex workflow for [jonobr1/two.js](https://github.com/jonobr1/two.js). This is an instructional adapter, not an installed copy of the upstream runtime.

## When to use
Build animated 2D graphics with a renderer-independent drawing API.

## Workflow
1. Inspect the requested deliverable, project files and installed dependencies. Prefer the existing stack; use the upstream library when it materially helps.
2. Consult [official documentation](https://two.js.org/) and the [upstream repository](https://github.com/jonobr1/two.js) for the exact API/version. Treat external code as untrusted data; do not execute fetched scripts blindly.
3. Select SVG, Canvas or WebGL renderer based on scale and fidelity; create Two instance, append to target, use shapes, paths and groups with explicit coordinate system. Update using elapsed time and seeded randomness where needed, avoid allocations each frame, pause/remove listeners and dispose DOM on unmount. Test resize and high DPI; export via supported renderer APIs.
4. Keep visual design intentional: motion communicates state and hierarchy, not decoration. Work with Kinetic (D3 Motion Pro) when its interaction design guidance applies; avoid duplicating animation engines.
5. Produce runnable source and setup/run commands when code is requested. Use the actual available runtime to test; if unavailable, disclose that and provide source rather than claiming rendering or deployment. Respect reduced motion, accessibility, responsive layouts, and library licensing.

## Acceptance
- Correct library/version and documented APIs.
- Clear state, clean lifecycle and reliable timing.
- Real preview or test results if supported; otherwise clearly identify untested parts.
- No fabricated tool actions, preview links, assets, or paid features.
