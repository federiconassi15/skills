---
name: sprite
description: Use for complete desktop pets and companions projects or when explicitly
  invoking Sprite; coordinate relevant bundled specialist workflows without requiring
  all of them.
---

# Sprite

Create animated desktop companions, original mascots, voice interactions and expressive character states.

## Specialist routing
The following are bundled snapshots of the existing personal workflow adapters, including Kinetic supporting files where present. Read the relevant referenced SKILL.md and its supporting files before implementing that lane. These are reference documents, not separate auto-invoked skills; do not assume other plugins are installed. Select only lanes required for the user goal. Existing project conventions, host tool rules and user constraints take precedence.

- [Hatch](references/hatch/SKILL.md)
- [Iris](references/iris/SKILL.md)
- [Resonance](references/resonance/SKILL.md)
- [Kinetic](references/kinetic/SKILL.md)
- [Flux](references/flux/SKILL.md)
- [Glyph](references/glyph/SKILL.md)
- [Loop](references/loop/SKILL.md)
- [Vox](references/vox/SKILL.md)
- [Echo](references/echo/SKILL.md)
- [Tween](references/tween/SKILL.md)
- [Choreo](references/choreo/SKILL.md)
- [Pulse](references/pulse/SKILL.md)
- [Pilot](references/pilot/SKILL.md)
- [Orbit](references/orbit/SKILL.md)

## Orchestration
1. Define character silhouette, personality, intended host, scale, supported actions and whether voice is necessary. Hatch leads the mascot and animation-state design. Iris creates original visual assets when requested; maintain a coherent sprite sheet or asset set.
2. Specify state machine (idle, hover, listening, thinking, speaking, sleeping, error, drag), event priorities, interruptions and deterministic transitions. Use Glyph for existing Lottie files or Tween/Choreo for 2D animation. Orbit is optional for true 3D characters. Do not mix multiple pose controllers.
3. Kinetic guides spring motion, drag/settle, reduced motion and keyboard interaction; Flux handles React UI surfaces. Pulse may smoothly reflect actual levels/energy; never invent live device telemetry. Loop exports sprite previews/GIFs where useful.
4. Resonance coordinates interactive audio; Echo transcribes only with actual access and consent; Vox generates authorized speech. Include mute, push-to-talk, obvious recording indicators, stop/cancel and settings. No covert recording, forced always-on microphone or voice cloning without authorization.
5. Pilot implements the target runtime, packaging, event lifecycle and resource cleanup. Use actual native capabilities for transparent overlays, tray or autostart, only when requested. Test focus, multi-monitor/DPI if available, drag, rapid state changes, mute, suspend/resume and fallback. Deliver source, install/run instructions and verified results.

## Completion gate
- One cohesive outcome, with a stated primary engine and reason for optional engines.
- Use only available, authorized tools; no assumed API access, runtime or background work. Check upstream docs/version when needed.
- Verify the artifact, key behaviors and source when supported. Report actual tests, limitations, and decisions.
- Keep dependencies minimal, licensed, accessible and reproducible. Provide artifacts rather than promises.
