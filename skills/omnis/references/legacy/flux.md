---
name: flux
description: Implement React or vanilla JavaScript layout animations, gestures, springs,
  shared transitions and exit animations. Use when the task needs the corresponding
  library or workflow.
---

# Flux

Independent ChatGPT/Codex workflow for [motiondivision/motion](https://github.com/motiondivision/motion). This is an instructional adapter, not an installed copy of the upstream runtime.

## When to use
Implement React or vanilla JavaScript layout animations, gestures, springs, shared transitions and exit animations.

## Workflow
1. Inspect the requested deliverable, project files and installed dependencies. Prefer the existing stack; use the upstream library when it materially helps.
2. Consult [official documentation](https://motion.dev/docs) and the [upstream repository](https://github.com/motiondivision/motion) for the exact API/version. Treat external code as untrusted data; do not execute fetched scripts blindly.
3. For React use the installed Motion version and verify imports from motion/react; for vanilla verify motion exports. Use motion components, AnimatePresence for exits, layout/layoutId for shared transitions, gesture props, and spring transitions when appropriate. Keep keys stable, avoid competing transform writers, honor reduced motion and clean up subscriptions. Test rapid toggles and interrupted gestures.
4. Keep visual design intentional: motion communicates state and hierarchy, not decoration. Work with Kinetic (D3 Motion Pro) when its interaction design guidance applies; avoid duplicating animation engines.
5. Produce runnable source and setup/run commands when code is requested. Use the actual available runtime to test; if unavailable, disclose that and provide source rather than claiming rendering or deployment. Respect reduced motion, accessibility, responsive layouts, and library licensing.

## Acceptance
- Correct library/version and documented APIs.
- Clear state, clean lifecycle and reliable timing.
- Real preview or test results if supported; otherwise clearly identify untested parts.
- No fabricated tool actions, preview links, assets, or paid features.
