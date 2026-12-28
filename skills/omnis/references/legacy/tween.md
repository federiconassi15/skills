---
name: tween
description: Animate JavaScript object properties and CreateJS scenes using chained
  tweens. Use when the task needs the corresponding library or workflow.
---

# Tween

Independent ChatGPT/Codex workflow for [CreateJS/TweenJS](https://github.com/CreateJS/TweenJS). This is an instructional adapter, not an installed copy of the upstream runtime.

## When to use
Animate JavaScript object properties and CreateJS scenes using chained tweens.

## Workflow
1. Inspect the requested deliverable, project files and installed dependencies. Prefer the existing stack; use the upstream library when it materially helps.
2. Consult [official documentation](https://createjs.com/tweenjs) and the [upstream repository](https://github.com/CreateJS/TweenJS) for the exact API/version. Treat external code as untrusted data; do not execute fetched scripts blindly.
3. Verify the installed TweenJS version and loading format. Use Tween.get(target).to(...).wait(...).call(...) with documented easing and ticker configuration. Avoid multiple tweens writing the same property, remove/override existing tweens when retargeting, and unregister ticker listeners. Test loops, interruption, timing and integration with EaselJS only if present.
4. Keep visual design intentional: motion communicates state and hierarchy, not decoration. Work with Kinetic (D3 Motion Pro) when its interaction design guidance applies; avoid duplicating animation engines.
5. Produce runnable source and setup/run commands when code is requested. Use the actual available runtime to test; if unavailable, disclose that and provide source rather than claiming rendering or deployment. Respect reduced motion, accessibility, responsive layouts, and library licensing.

## Acceptance
- Correct library/version and documented APIs.
- Clear state, clean lifecycle and reliable timing.
- Real preview or test results if supported; otherwise clearly identify untested parts.
- No fabricated tool actions, preview links, assets, or paid features.
