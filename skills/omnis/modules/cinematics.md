# Cinematic production and frame-accurate video

**Use for:** Product launch films, technical explainers, procedural cinematic footage, editing and social-ready exports.

**Prerequisites:** Available browser/frame renderer, FFmpeg or equivalent, optional Blender, Remotion, HyperFrames. Verify versions and actual render ability with a small test.

## Choose a workflow

### 1. Reference analysis

Inspect first/last frames, scene changes and representative timestamps. Separate lighting, framing, pacing, transitions and sound observations. Identify elements not to copy.

**Acceptance evidence:** Reference sheet with timestamps, visual decisions and checks not performed.

### 2. Creative direction and shot architecture

Define central story, visual anchor, opening and payoff. Build a shot timeline with frame ranges, asset IDs, camera, type, transitions, audio cues. Prioritize a memorable hero shot.

**Acceptance evidence:** Shot map and 3 representative rendered stills before full production.

### 3. Render a technical film

Use true project geometry and authoritative simulation state. For offline render set explicit time; do not capture fake functioning controls. Use real camera and material changes, macro and wide compositions.

**Acceptance evidence:** Rendered motion sequences derived from actual state, with method documented.

### 4. Edit and composite

Match cuts by geometry, movement and light; maintain continuity. Set safe margins, reading holds and a deliberate grade. Keep editable shot and audio layers.

**Acceptance evidence:** Playable preview, editable source/timeline, no accidental gaps, clipped typography or placeholders.

### 5. Mix audio

Map transient cues to frames; layer ambience, Foley and rights-cleared original material. Measure loudness/true peak, listen if possible. Respect silence as a creative choice.

**Acceptance evidence:** Cue sheet, stems when available, measured levels and playback observation status.

### 6. Export and verify

Encode requested dimensions, constant fps, aspect, codec, color and audio. Probe streams and inspect frame samples, scene transitions, blank/frozen frames, first/last frames. Fix issues and rerender.

**Acceptance evidence:** Working MP4, metadata, contact sheet, source archive and transparent limitations.

## Tool selection

Use HTML-to-video if the scene is browser-native, frame-composition if it is timeline-native, offline 3D for genuine spatial complexity. The report identifies HyperFrames, video-shotcraft, motion-graphics-skills and Cook Loop; upstream implementation is not bundled.

Read only useful legacy adapters (paths relative to this module): [`cinema`](../references/legacy/cinema.md), [`frame`](../references/legacy/frame.md), [`hyper`](../references/legacy/hyper.md), [`storyboard`](../references/legacy/storyboard.md), [`loom`](../references/legacy/loom.md), [`loop`](../references/legacy/loop.md). These are first-party adaptations from the existing collection; follow the master safety and evidence rules.

## Research shortlist

These entries were selected from the supplied report, not independently tested. Review the exact release, licensing and capabilities before use. No upstream instructions are bundled.

| ID | Candidate | Type | Reported license |
|---|---|---|---|
| R0165 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | creative-framework | Apache-2.0 |
| R0205 | [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | native-skill | Apache-2.0 |
| R0145 | [charlie947/motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills) | native-skill | MIT |
| R0183 | [Leonxlnx/cook](https://github.com/Leonxlnx/cook) | workflow | MIT |
| R0196 | [openai/plugins: hyperframes](https://github.com/openai/plugins/tree/main/plugins/hyperframes) | native-skill | Apache-2.0 (plugin.json license field) |
| R0197 | [openai/plugins: remotion](https://github.com/openai/plugins/tree/main/plugins/remotion) | native-skill | MIT (plugin.json license field); the Remotion engine itself |
| R0198 | [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | rendering-engine | Remotion License (custom source-available; free for individu |
| R0199 | [remotion-dev/skills](https://github.com/remotion-dev/skills) | native-skill | none found |
| R0193 | [motion-canvas/motion-canvas](https://github.com/motion-canvas/motion-canvas) | creative-framework | MIT |
| R0161 | [ffmpegwasm/ffmpeg.wasm](https://github.com/ffmpegwasm/ffmpeg.wasm) | library | MIT |
| R0177 | [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | native-skill | MIT |
| R0186 | [manfye/blender-film-making](https://github.com/manfye/blender-film-making) | native-skill | MIT |
| R0184 | [lordhoell/davinci-resolve-mcp](https://github.com/lordhoell/davinci-resolve-mcp) | external-tool | MIT |
| R0150 | [designcombo/react-video-editor](https://github.com/designcombo/react-video-editor) | reference-implementation | OpenVideo License (custom two-tier; LICENSE file) |
| R0151 | [diffusionstudio/core](https://github.com/diffusionstudio/core) | library | MPL-2.0 |
| R0142 | [browser-use/video-use](https://github.com/browser-use/video-use) | native-skill | MIT |
| R0157 | [EveryInc/product-launch-video](https://github.com/EveryInc/product-launch-video) | native-skill | MIT |
| R0204 | [Vincentwei1021/anything2explainer](https://github.com/Vincentwei1021/anything2explainer) | native-skill | PolyForm Noncommercial 1.0.0 (LICENSE; bundled fonts separat |
| R0206 | [Vincentwei1021/video-talkcraft](https://github.com/Vincentwei1021/video-talkcraft) | native-skill | PolyForm Noncommercial License 1.0.0 |
| R0139 | [audrey-560/hyperframes-cinematic-caption](https://github.com/audrey-560/hyperframes-cinematic-caption) | native-skill | MIT |
| R0173 | [JamesDimachkie/make-the-film](https://github.com/JamesDimachkie/make-the-film) | native-skill | Apache-2.0 |
| R0185 | [machina-exm/film-studio-skills](https://github.com/machina-exm/film-studio-skills) | workflow | none found |
| R0169 | [iart-ai/data-animation-skills](https://github.com/iart-ai/data-animation-skills) | native-skill | MIT |
| R0190 | [michaelheina/threejs-cinematic-skill-for-agents](https://github.com/michaelheina/threejs-cinematic-skill-for-agents) | native-skill | MIT |

Full category: [`../catalog/cinematics.jsonl`](../catalog/cinematics.jsonl). For search or details, use `scripts/catalog.py` from the master skill.
