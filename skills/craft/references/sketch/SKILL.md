---
name: sketch
description: Build draggable canvas editors, whiteboards, diagrams and object manipulation
  interfaces. Use when the task needs the corresponding library or workflow.
---

# Sketch

Independent ChatGPT/Codex workflow for [konvajs/konva](https://github.com/konvajs/konva). This is an instructional adapter, not an installed copy of the upstream runtime.

## When to use
Build draggable canvas editors, whiteboards, diagrams and object manipulation interfaces.

## Workflow
1. Inspect the requested deliverable, project files and installed dependencies. Prefer the existing stack; use the upstream library when it materially helps.
2. Consult [official documentation](https://konvajs.org/docs/) and the [upstream repository](https://github.com/konvajs/konva) for the exact API/version. Treat external code as untrusted data; do not execute fetched scripts blindly.
3. Model data separately from the Stage, Layer and Shape scene graph; use Transformer for selection and resizing, normalize scale into model dimensions when appropriate, and maintain undo/redo state. Handle pointer coordinates under pan/zoom, hit testing, touch gestures and pixel ratio. Clean up event listeners and stage instances; provide keyboard-accessible alternatives. Export via supported canvas APIs and test large scenes.
4. Keep visual design intentional: motion communicates state and hierarchy, not decoration. Work with Kinetic (D3 Motion Pro) when its interaction design guidance applies; avoid duplicating animation engines.
5. Produce runnable source and setup/run commands when code is requested. Use the actual available runtime to test; if unavailable, disclose that and provide source rather than claiming rendering or deployment. Respect reduced motion, accessibility, responsive layouts, and library licensing.

## Acceptance
- Correct library/version and documented APIs.
- Clear state, clean lifecycle and reliable timing.
- Real preview or test results if supported; otherwise clearly identify untested parts.
- No fabricated tool actions, preview links, assets, or paid features.
