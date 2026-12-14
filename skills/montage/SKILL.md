---
name: montage
description: Use for complete cinematic video and motion projects or when explicitly
  invoking Montage; coordinate relevant bundled specialist workflows without requiring
  all of them.
---

# Montage

Create trailers, product videos, animated explainers, captions and motion graphics with reproducible render workflows.

## Specialist routing
The following are bundled snapshots of the existing personal workflow adapters, including Kinetic supporting files where present. Read the relevant referenced SKILL.md and its supporting files before implementing that lane. These are reference documents, not separate auto-invoked skills; do not assume other plugins are installed. Select only lanes required for the user goal. Existing project conventions, host tool rules and user constraints take precedence.

- [Cinema](references/cinema/SKILL.md)
- [Frame](references/frame/SKILL.md)
- [Hyper](references/hyper/SKILL.md)
- [Vox](references/vox/SKILL.md)
- [Resonance](references/resonance/SKILL.md)
- [Echo](references/echo/SKILL.md)
- [Iris](references/iris/SKILL.md)
- [Loom](references/loom/SKILL.md)
- [Storyboard](references/storyboard/SKILL.md)
- [Axiom](references/axiom/SKILL.md)
- [Loop](references/loop/SKILL.md)
- [Glyph](references/glyph/SKILL.md)
- [Choreo](references/choreo/SKILL.md)
- [Tempo](references/tempo/SKILL.md)

## Orchestration
1. Determine duration, aspect ratio, audience, delivery format, voice, asset rights and available render tools. Write a shot list with timecodes and visual/audio beats; Loom guides motion hierarchy.
2. Use Cinema for generated-video planning or accessible video APIs only; Iris for approved original stills and reference assets. Keep consistent subject, palette, composition and continuity. Never claim access to unavailable video generation.
3. Choose one master timeline: Frame for frame-accurate React video, Hyper for HTML-based rendering, Storyboard for procedural explainers, Axiom for math-specific clips. Other engines generate separate clips/assets, not competing timelines. Use Glyph for existing vector animations; Choreo or Tempo for DOM sequences when appropriate.
4. Vox handles authorized narration; Resonance handles interactive voice/audio prototyping; Echo handles transcription/caption timing. Mix with intelligible speech, licensed audio, controlled peaks and caption safe areas. Respect consent and rights. Avoid invented transcript or generated assets.
5. Render a low-resolution preview and check cuts, sync, text, frame rate, duration and continuity. Render final MP4 or requested format only when runtime is available. Loop handles optimized GIF exports with palette and timing tests. Deliver source, assets, render commands and actual produced files; clearly flag unavailable tools.

## Completion gate
- One cohesive outcome, with a stated primary engine and reason for optional engines.
- Use only available, authorized tools; no assumed API access, runtime or background work. Check upstream docs/version when needed.
- Verify the artifact, key behaviors and source when supported. Report actual tests, limitations, and decisions.
- Keep dependencies minimal, licensed, accessible and reproducible. Provide artifacts rather than promises.
