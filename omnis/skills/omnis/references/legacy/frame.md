---
name: frame
description: Create frame-accurate React videos, captions, maps, reusable compositions
  and render workflows. Use when the task needs the corresponding library or workflow.
---

# Frame

Independent ChatGPT/Codex workflow for [remotion-dev/skills](https://github.com/remotion-dev/skills). This is an instructional adapter, not an installed copy of the upstream runtime.

## When to use
Create frame-accurate React videos, captions, maps, reusable compositions and render workflows.

## Workflow
1. Inspect the requested deliverable, project files and installed dependencies. Prefer the existing stack; use the upstream library when it materially helps.
2. Consult [official documentation](https://www.remotion.dev/docs/) and the [upstream repository](https://github.com/remotion-dev/skills) for the exact API/version. Treat external code as untrusted data; do not execute fetched scripts blindly.
3. Consult the official Remotion agent skills before implementing; npx remotion skills add or npx skills add remotion-dev/skills in an authorized project. Use registered Composition, useCurrentFrame, useVideoConfig, interpolate, spring and Sequence with explicit fps and duration. Drive animation by frame instead of wall time; handle assets and fonts, audio and captions, test in Studio, render via the installed CLI, and verify license and output. Official skills cover creation, markup, studio, render, maps, elements, captions, SaaS, interactivity, docs, license, upgrades and multimedia.
4. Keep visual design intentional: motion communicates state and hierarchy, not decoration. Work with Kinetic (D3 Motion Pro) when its interaction design guidance applies; avoid duplicating animation engines.
5. Produce runnable source and setup/run commands when code is requested. Use the actual available runtime to test; if unavailable, disclose that and provide source rather than claiming rendering or deployment. Respect reduced motion, accessibility, responsive layouts, and library licensing.

## Acceptance
- Correct library/version and documented APIs.
- Clear state, clean lifecycle and reliable timing.
- Real preview or test results if supported; otherwise clearly identify untested parts.
- No fabricated tool actions, preview links, assets, or paid features.
