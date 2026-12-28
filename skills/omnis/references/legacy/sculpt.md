---
name: sculpt
description: Use for 3D asset generation, mesh export, procedural objects and model
  cleanup.
---

# Sculpt

Generate or plan text/image-conditioned 3D meshes and asset pipelines.

## Workflow

Verify installed Python/PyTorch dependencies, hardware, available model weights and license. Use upstream Shap-E examples for text or image conditioning and generation, select reproducible seeds and sample settings, and preview multi-angle results. Export a supported mesh format, inspect topology, normals, scale and orientation, and use appropriate mesh tools for cleanup or conversion. Distinguish generated geometry from a 2D concept image. Optimize for target renderer or game budget; verify exports in the intended viewer. If compute or weights are missing, provide setup and source rather than claiming a generated model.

## Source and compatibility

- Upstream: https://github.com/openai/shap-e
- This is an independently authored ChatGPT workflow, not an official release or bundled runtime. Consult upstream documentation for version-sensitive APIs and requirements.
- Use available host tools and installed official skills as appropriate; do not bypass their policies or invent capabilities.
- Prefer verified dependencies and source files. Report what was implemented, tested, and not possible.
