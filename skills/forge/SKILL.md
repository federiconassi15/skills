---
name: forge
description: Use for complete games and interactive worlds projects or when explicitly
  invoking Forge; coordinate relevant bundled specialist workflows without requiring
  all of them.
---

# Forge

Prototype playable games, interactive worlds, 2D/3D assets, game HUDs and level editors.

## Specialist routing
The following are bundled snapshots of the existing personal workflow adapters, including Kinetic supporting files where present. Read the relevant referenced SKILL.md and its supporting files before implementing that lane. These are reference documents, not separate auto-invoked skills; do not assume other plugins are installed. Select only lanes required for the user goal. Existing project conventions, host tool rules and user constraints take precedence.

- [Arcade](references/arcade/SKILL.md)
- [Orbit](references/orbit/SKILL.md)
- [Sculpt](references/sculpt/SKILL.md)
- [Prism](references/prism/SKILL.md)
- [Sketch](references/sketch/SKILL.md)
- [Vector](references/vector/SKILL.md)
- [Tween](references/tween/SKILL.md)
- [Glide](references/glide/SKILL.md)
- [Choreo](references/choreo/SKILL.md)
- [Iris](references/iris/SKILL.md)
- [Pulse](references/pulse/SKILL.md)
- [Kinetic](references/kinetic/SKILL.md)
- [Flux](references/flux/SKILL.md)
- [Forma](references/forma/SKILL.md)
- [Loop](references/loop/SKILL.md)

## Orchestration
1. Define player fantasy, one core loop, target platform, controls, win/fail conditions and scope. Arcade leads a small playable vertical slice. Choose engine based on existing project; do not force web libraries into native engines.
2. Use Orbit for three.js worlds or Prism for declarative 3D UI, choosing one renderer for a scene. Sculpt guides 3D asset creation only if available, Iris guides requested visual assets. Check mesh scale, topology, texture sizes, collisions, lighting and licensing. Use Vector for 2D graphics and Sketch for map/level editors when requested.
3. Separate input, simulation, rendering and game state. Use fixed-step simulation where needed; Tween or Glide handles non-physics interpolation, Choreo for scripted UI sequences, never competing with authoritative physics. Kinetic and Forma guide HUD, Flux handles React overlay transitions, Pulse handles live counters.
4. Implement restart, pause, touch/controller/keyboard controls as appropriate, onboarding, accessible options and performance budget. Avoid coercive monetization; keep purchases transparent and optional. Never use real paid transactions for tests.
5. Playtest core loop, collision edge cases, game-over/restart and mobile layout; profile rendering and asset loading. Loop can export demonstration GIFs. Deliver playable build if supported, source, reproducible launch instructions and test evidence.

## Completion gate
- One cohesive outcome, with a stated primary engine and reason for optional engines.
- Use only available, authorized tools; no assumed API access, runtime or background work. Check upstream docs/version when needed.
- Verify the artifact, key behaviors and source when supported. Report actual tests, limitations, and decisions.
- Keep dependencies minimal, licensed, accessible and reproducible. Provide artifacts rather than promises.
