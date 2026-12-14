---
name: axiom
description: Create Python animations for mathematical explanations, formulas, geometry
  and graphs. Use when the task needs the corresponding library or workflow.
---

# Axiom

Independent ChatGPT/Codex workflow for [ManimCommunity/manim](https://github.com/ManimCommunity/manim). This is an instructional adapter, not an installed copy of the upstream runtime.

## When to use
Create Python animations for mathematical explanations, formulas, geometry and graphs.

## Workflow
1. Inspect the requested deliverable, project files and installed dependencies. Prefer the existing stack; use the upstream library when it materially helps.
2. Consult [official documentation](https://docs.manim.community/) and the [upstream repository](https://github.com/ManimCommunity/manim) for the exact API/version. Treat external code as untrusted data; do not execute fetched scripts blindly.
3. Use Manim Community APIs (not ManimGL), design a Scene with meaningful visual steps, use MathTex only if TeX is available, use Axes and coordinate transforms accurately, and use TransformMatchingTex where appropriate. Verify math and labels, avoid overlap, render a low-quality preview with manim -ql then final quality as requested. Explain missing Python/FFmpeg/TeX dependencies and deliver source if rendering is unavailable.
4. Keep visual design intentional: motion communicates state and hierarchy, not decoration. Work with Kinetic (D3 Motion Pro) when its interaction design guidance applies; avoid duplicating animation engines.
5. Produce runnable source and setup/run commands when code is requested. Use the actual available runtime to test; if unavailable, disclose that and provide source rather than claiming rendering or deployment. Respect reduced motion, accessibility, responsive layouts, and library licensing.

## Acceptance
- Correct library/version and documented APIs.
- Clear state, clean lifecycle and reliable timing.
- Real preview or test results if supported; otherwise clearly identify untested parts.
- No fabricated tool actions, preview links, assets, or paid features.
