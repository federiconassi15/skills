# Sound design, synthesis and synchronization

**Use for:** Interactive sound, procedural synthesis, audio-reactive visuals, narration, recording, mixing and sound verification.

**Prerequisites:** Available audio renderer, Web Audio or equivalent, media probes, actual rights-cleared recordings and listening capability if available.

## Choose a workflow

### 1. Source and cue plan

Inventory recordings, ownership, usage rights and expected events. Separate authentic samples from approximations. Set sample rate/channel requirements.

**Acceptance evidence:** Cue sheet and asset attribution, missing rights flagged.

### 2. Interactive audio engine

Use a common simulation clock, smooth parameter ramps and crossfades. Tie pitch, filtering, gain and transients to actual state. Respect autoplay and mute controls.

**Acceptance evidence:** Control/state synchronization and no stuck voices after stop/blur.

### 3. Mechanical sound

Prefer actual licensed recordings of the specified machine. If unavailable, create labeled physical synthesis using speed/load-dependent pulses and layers. No generic recording misrepresented as original.

**Acceptance evidence:** Startup/idle/load/release/shutdown samples, documented authenticity.

### 4. Procedural SFX and soundscape

Use envelopes, frequency/noise sources, filters and stereo placement guided by intended material. Avoid clipping and repetitive loops.

**Acceptance evidence:** Auditioned or measured effects, onset/tail and loop tests.

### 5. Voice and transcription

Use authorized speech tools and available voices. Avoid fabricated recordings or unapproved identity impersonation. Align captions with actual speech.

**Acceptance evidence:** Transcript/caption timings and audio output, limitations if voice unavailable.

### 6. Mix and quality checks

Balance cue layers; measure peaks, integrated loudness and clipping, then listen if possible. Use appropriate target, not a single universal loudness value.

**Acceptance evidence:** Audio report and media file, verified sync, clear distinction between heard and measured.

## Tool selection

Tone.js, Web Audio, Howler and Wavesurfer are candidates for different jobs; use actual runtime and licensing checks. Source report says sound synthesis is underrepresented; treat specific sound authenticity as a separate task.

Read only useful legacy adapters (paths relative to this module): [`vox`](../references/legacy/vox.md), [`echo`](../references/legacy/echo.md), [`resonance`](../references/legacy/resonance.md). These are first-party adaptations from the existing collection; follow the master safety and evidence rules.

## Research shortlist

These entries were selected from the supplied report, not independently tested. Review the exact release, licensing and capabilities before use. No upstream instructions are bundled.

| ID | Candidate | Type | Reported license |
|---|---|---|---|
| R0573 | [Tonejs/Tone.js](https://github.com/Tonejs/Tone.js) | creative-framework | MIT |
| R0553 | [dannyjpwilliams/ui-sound-design-skill](https://github.com/dannyjpwilliams/ui-sound-design-skill) | native-skill | MIT |
| R0552 | [Chefy3x/sound-design-skill](https://github.com/Chefy3x/sound-design-skill) | native-skill | none found |
| R0549 | [AnkitPandit120/video-sfx-designer](https://github.com/AnkitPandit120/video-sfx-designer) | native-skill | MIT |
| R0556 | [goldfire/howler.js](https://github.com/goldfire/howler.js) | library | MIT |
| R0560 | [katspaugh/wavesurfer.js](https://github.com/katspaugh/wavesurfer.js) | library | BSD-3-Clause |
| R0565 | [mido/mido](https://github.com/mido/mido) | library | MIT |
| R0569 | [spotify/pedalboard](https://github.com/spotify/pedalboard) | library | GPL-3.0 |
| R0555 | [facebookresearch/demucs](https://github.com/facebookresearch/demucs) | external-tool | MIT |
| R0570 | [supercollider/supercollider](https://github.com/supercollider/supercollider) | creative-framework | GPL-3.0 |
| R0571 | [tidalcycles/strudel](https://github.com/tidalcycles/strudel) | creative-framework | AGPL-3.0 |
| R0562 | [LuminaBench/lumina-sfx](https://github.com/LuminaBench/lumina-sfx) | native-skill | MIT |

Full category: [`../catalog/audio.jsonl`](../catalog/audio.jsonl). For search or details, use `scripts/catalog.py` from the master skill.
