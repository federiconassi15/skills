---
name: atelier
description: Use for complete premium websites and ui projects or when explicitly
  invoking Atelier; coordinate relevant bundled specialist workflows without requiring
  all of them.
---

# Atelier

Build polished websites, dashboards, landing pages and responsive applications with cohesive motion and design systems.

## Specialist routing
The following are bundled snapshots of the existing personal workflow adapters, including Kinetic supporting files where present. Read the relevant referenced SKILL.md and its supporting files before implementing that lane. These are reference documents, not separate auto-invoked skills; do not assume other plugins are installed. Select only lanes required for the user goal. Existing project conventions, host tool rules and user constraints take precedence.

- [Kinetic](references/kinetic/SKILL.md)
- [Forma](references/forma/SKILL.md)
- [Flux](references/flux/SKILL.md)
- [Tempo](references/tempo/SKILL.md)
- [Loom](references/loom/SKILL.md)
- [Choreo](references/choreo/SKILL.md)
- [Glyph](references/glyph/SKILL.md)
- [Pulse](references/pulse/SKILL.md)
- [Prism](references/prism/SKILL.md)
- [Orbit](references/orbit/SKILL.md)
- [Glide](references/glide/SKILL.md)
- [Sketch](references/sketch/SKILL.md)
- [Vector](references/vector/SKILL.md)
- [Iris](references/iris/SKILL.md)

## Orchestration
1. Inspect the stack, target audience, primary user journey, brand and constraints. Use Forma for actual Figma files, tokens, variants and handoff; Kinetic sets visual and interaction direction. Use Iris for original assets only when needed and authorized.
2. Define component states, responsive grid, typography, spacing, focus and contrast. Ship a functional accessible static baseline before enhancements.
3. Choose exactly one primary motion controller: Flux for React layout/gestures; Tempo for scroll or editorial sequences; Choreo for precise SVG/DOM timelines. Kinetic supplies physics and recipes; Loom guides timing and choreography. Do not have two engines writing the same transform.
4. Add Glyph for supplied Lottie illustrations; Pulse for rapidly updated numerical targets; Glide for custom interpolation only where the primary engine is insufficient. Use Sketch for editing surfaces, Vector for procedural 2D, and Prism or Orbit for genuinely useful spatial experiences, not decoration. Make 3D progressive and optional.
5. Implement real interactions, keyboard/mobile navigation, empty/loading/error states, reduced-motion alternative and cleanup. Test viewport sizes, rapid state changes, offline behavior where requested, and asset loading. Deliver runnable source or the requested hosted output with actual verification.

## Completion gate
- One cohesive outcome, with a stated primary engine and reason for optional engines.
- Use only available, authorized tools; no assumed API access, runtime or background work. Check upstream docs/version when needed.
- Verify the artifact, key behaviors and source when supported. Report actual tests, limitations, and decisions.
- Keep dependencies minimal, licensed, accessible and reproducible. Provide artifacts rather than promises.
