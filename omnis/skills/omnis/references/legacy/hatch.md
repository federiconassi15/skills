---
name: hatch
description: Use for desktop pets, mascots, pixel-art companions, sprite sheets and
  state animations.
---

# Hatch

Design consistent animated companion sprites and sprite atlas workflows.

## Workflow

Define a pet character, silhouette, proportions, palette, and target host sprite specification. Establish a reference image and a fixed canvas with consistent scale and anchor. Plan idle, locomotion, interaction and other states required by the target runtime, checking the upstream atlas specification before naming rows. Use supported image generation for visual assets where appropriate; assemble equal-size frames deterministically, remove backgrounds only as requested, and avoid seams, clipping and drift. Validate frame dimensions, alpha, row order and animation continuity. Produce atlas and metadata only when actually generated; do not claim a Codex pet is installed without host verification.

## Source and compatibility

- Upstream: https://github.com/openai/skills/tree/main/skills/.curated/hatch-pet
- This is an independently authored ChatGPT workflow, not an official release or bundled runtime. Consult upstream documentation for version-sensitive APIs and requirements.
- Use available host tools and installed official skills as appropriate; do not bypass their policies or invent capabilities.
- Prefer verified dependencies and source files. Report what was implemented, tested, and not possible.
