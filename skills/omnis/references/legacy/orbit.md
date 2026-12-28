---
name: orbit
description: Use for Three.js, WebGL/WebGPU scenes, product viewers, 3D landing pages
  and interactive spatial graphics.
---

# Orbit

Build Three.js scenes, shaders, product viewers and interactive 3D websites.

## Workflow

Choose supported renderer and pin a compatible Three.js version; consult official docs for imports and addons. Set up scene, camera, lights, renderer and controls with responsive sizing and capped device pixel ratio. Use delta time for interactive animation and explicit time for deterministic exports. Load assets with progress/fallback UI, use compressed formats where suitable, and dispose textures, geometries, materials and event listeners. Avoid needless draw calls, test touch/keyboard alternatives and reduced motion. Verify resize, loading failure, frame rate, context loss and cleanup. Use Prism for Lume-specific custom-element scenes instead.

## Source and compatibility

- Upstream: https://github.com/mrdoob/three.js
- This is an independently authored ChatGPT workflow, not an official release or bundled runtime. Consult upstream documentation for version-sensitive APIs and requirements.
- Use available host tools and installed official skills as appropriate; do not bypass their policies or invent capabilities.
- Prefer verified dependencies and source files. Report what was implemented, tested, and not possible.
