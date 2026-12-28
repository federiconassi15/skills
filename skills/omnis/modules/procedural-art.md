# Procedural artwork and creative coding

**Use for:** Code-constructed drawing, generative art, shaders, vector illustration and original graphic assets.

**Prerequisites:** Canvas/SVG, p5.js or compatible renderer, seeded random and vector/raster export.

## Choose a workflow

### 1. Establish composition

Define subject, medium, reference constraints, negative space, color and light. For autonomous drawing, forbid image-model output if requested; use authored geometry and stroke operations.

**Acceptance evidence:** Thumbnail studies and actual chosen composition.

### 2. Authored drawing pipeline

Build gesture/construction, silhouettes, line art, base colors, shadows and highlights as distinct operations. Record ordered path coordinates, curves, brush parameters and layer IDs.

**Acceptance evidence:** Replayable log, editable drawing and final export; no fake tracing/reveal.

### 3. Seeded generative art

Design parameter ranges, seeded randomness and composition constraints. Render multiple seeds and compare craft. Preserve deterministic reproduction.

**Acceptance evidence:** At least six seed previews where useful, four good outputs as report rubric suggests.

### 4. Procedural textures and shader art

Define coordinate transforms, frequency, palette, materials and edge handling. Avoid unstable frame-dependent randomness; make tunable controls.

**Acceptance evidence:** Parameter extremes tested, crisp output and documented seed/parameters.

### 5. Generative typography and vector craft

Respect text readability, proper glyph geometry and path continuity. Use licensed fonts and original vector shapes.

**Acceptance evidence:** SVG/raster output verified at target scale; font attribution.

### 6. Export and document method

Inspect at full resolution and deliver editable source and artwork. Label distinction between code-built, procedural, generated-image and composited content.

**Acceptance evidence:** Final PNG/SVG, source, preview sheet and honest process evidence.

## Tool selection

Use Canvas/SVG/p5/appropriate shader renderer. The report highlights Anthropic algorithmic-art, canvas-sketch and deterministic genart-skill. Image-generation can supply assets only when the brief permits it.

Read only useful legacy adapters (paths relative to this module): [`vector`](../references/legacy/vector.md), [`sketch`](../references/legacy/sketch.md), [`glyph`](../references/legacy/glyph.md), [`iris`](../references/legacy/iris.md). These are first-party adaptations from the existing collection; follow the master safety and evidence rules.

## Research shortlist

These entries were selected from the supplied report, not independently tested. Review the exact release, licensing and capabilities before use. No upstream instructions are bundled.

| ID | Candidate | Type | Reported license |
|---|---|---|---|
| R0515 | [anthropics/skills: algorithmic-art](https://github.com/anthropics/skills/tree/main/skills/algorithmic-art) | native-skill | Apache-2.0 (LICENSE.txt inside each skill folder, e.g. skill |
| R0516 | [anthropics/skills: canvas-design](https://github.com/anthropics/skills/tree/main/skills/canvas-design) | native-skill | Apache-2.0 (LICENSE.txt inside each skill folder, e.g. skill |
| R0530 | [mattdesl/canvas-sketch](https://github.com/mattdesl/canvas-sketch) | creative-framework | MIT |
| R0519 | [camilleroux/genart-skill](https://github.com/camilleroux/genart-skill) | native-skill | MIT |
| R0540 | [processing/p5.js](https://github.com/processing/p5.js) | library | LGPL-2.1 |
| R0535 | [paperjs/paper.js](https://github.com/paperjs/paper.js) | library | MIT |
| R0533 | [opentypejs/opentype.js](https://github.com/opentypejs/opentype.js) | library | MIT |
| R0518 | [byrishi/punchcutter](https://github.com/byrishi/punchcutter) | native-skill | MIT |
| R0537 | [patriciogonzalezvivo/lygia](https://github.com/patriciogonzalezvivo/lygia) | library | Prosperity Public License 3.0.0 (LICENSE.md; dual-licensed w |
| R0541 | [regl-project/regl](https://github.com/regl-project/regl) | library | MIT |
| R0524 | [hydra-synth/hydra](https://github.com/hydra-synth/hydra) | library | AGPL-3.0 |
| R0545 | [upbrew-tech/svg-creator-skill](https://github.com/upbrew-tech/svg-creator-skill) | native-skill | Apache-2.0 |

Full category: [`../catalog/procedural-art.jsonl`](../catalog/procedural-art.jsonl). For search or details, use `scripts/catalog.py` from the master skill.
