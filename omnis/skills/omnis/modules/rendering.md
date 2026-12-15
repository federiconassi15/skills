# 3D graphics and photorealistic visualization

**Use for:** WebGL/WebGPU, Blender, Three.js, scene geometry, materials, lighting, cameras and optimized 3D assets.

**Prerequisites:** Available renderer, model editor or scripts, GPU capability checks, glTF inspector and browser tests.

## Choose a workflow

### 1. Asset provenance and scale

Find user-provided or legally usable models; record author, source, release and asset license separately from code license. Set unit scale, axes and transforms before animation. Reject ripped or unknown redistribution assets.

**Acceptance evidence:** Asset manifest and render of correct proportions; approximate geometry labeled.

### 2. Build an exhibition scene

Choose real geometry with coherent silhouette. Stage soft area lights, ground contact shadows and environment reflections; tune material roughness and normal detail. Do not equate adding bloom with realism.

**Acceptance evidence:** Hero stills at three viewpoints, material and shadow review.

### 3. Construct a structured assembly

Separate parts into stable named meshes with correct pivots and parent transforms. Define assembled pose, disassembly offsets, collision/occlusion intent and part metadata.

**Acceptance evidence:** Assembly manifest, reversible transformation and selection tests.

### 4. Camera and inspection

Use orbit, pan, dolly, focus and reset with constrained distance. Preserve interaction target through camera transitions. Add touch and keyboard alternatives.

**Acceptance evidence:** Camera path tests, part picking and mobile interaction evidence.

### 5. Render and optimize

Choose browser PBR vs offline path tracing based on actual requirement. Optimize meshes/textures, LODs, shadows and draw calls. Benchmark actual devices when possible.

**Acceptance evidence:** Asset budgets, loading and runtime errors, screenshots on target device; untested hardware flagged.

### 6. Shaders and spatial effects

Build small shader tests with known inputs and correct coordinates/color handling. Use physically motivated material and atmosphere parameters. Maintain fallbacks for unsupported GPU features.

**Acceptance evidence:** Reference captures, performance measurements and shader error checks.

## Tool selection

Use a single scene renderer. Three.js/R3F for web; Blender for offline model/render tasks if accessible. Report prioritizes EL4CTEO, CloudAI-X, Threejs-Awesome-Graphics-Agent-Skills and three-gpu-pathtracer. Respect distinct glTF model licenses.

Read only useful legacy adapters (paths relative to this module): [`orbit`](../references/legacy/orbit.md), [`sculpt`](../references/legacy/sculpt.md), [`prism`](../references/legacy/prism.md). These are first-party adaptations from the existing collection; follow the master safety and evidence rules.

## Research shortlist

These entries were selected from the supplied report, not independently tested. Review the exact release, licensing and capabilities before use. No upstream instructions are bundled.

| ID | Candidate | Type | Reported license |
|---|---|---|---|
| R0232 | [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | native-skill | MIT License |
| R0225 | [CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills) | native-skill | MIT License |
| R0287 | [scottstts/Threejs-Awesome-Graphics-Agent-Skills](https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills) | native-skill | MIT License |
| R0256 | [linegel/threejs-complete-set-of-skill](https://github.com/linegel/threejs-complete-set-of-skill) | native-skill | ISC License |
| R0240 | [gkjohnson/three-gpu-pathtracer](https://github.com/gkjohnson/three-gpu-pathtracer) | rendering-engine | MIT License |
| R0291 | [sparkjsdev/spark](https://github.com/sparkjsdev/spark) | rendering-engine | MIT License |
| R0213 | [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | external-tool | GNU General Public License v3.0 |
| R0264 | [mrdoob/three.js](https://github.com/mrdoob/three.js) | library | MIT License |
| R0282 | [pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber) | library | MIT License |
| R0279 | [pmndrs/drei](https://github.com/pmndrs/drei) | library | MIT License |
| R0218 | [BabylonJS/Babylon.js](https://github.com/BabylonJS/Babylon.js) | rendering-engine | Apache License 2.0 |
| R0275 | [playcanvas/engine](https://github.com/playcanvas/engine) | rendering-engine | MIT License |
| R0230 | [donmccurdy/glTF-Transform](https://github.com/donmccurdy/glTF-Transform) | library | MIT License |
| R0297 | [zeux/meshoptimizer](https://github.com/zeux/meshoptimizer) | library | MIT License |
| R0245 | [google/draco](https://github.com/google/draco) | library | Apache License 2.0 |
| R0219 | [BinomialLLC/basis_universal](https://github.com/BinomialLLC/basis_universal) | library | Apache License 2.0 |
| R0241 | [gkjohnson/three-mesh-bvh](https://github.com/gkjohnson/three-mesh-bvh) | library | MIT License |
| R0296 | [yomotsu/camera-controls](https://github.com/yomotsu/camera-controls) | library | MIT License |
| R0220 | [blender/blender](https://github.com/blender/blender) | external-tool | GNU General Public License (COPYING) |
| R0254 | [KhronosGroup/glTF-Sample-Assets](https://github.com/KhronosGroup/glTF-Sample-Assets) | reference-implementation | none found at repo level (per-model licenses in LICENSES/ an |
| R0261 | [mikedh/trimesh](https://github.com/mikedh/trimesh) | library | MIT License |
| R0286 | [RodZill4/material-maker](https://github.com/RodZill4/material-maker) | external-tool | MIT License |
| R0265 | [NASA-AMMOS/3DTilesRendererJS](https://github.com/NASA-AMMOS/3DTilesRendererJS) | library | Apache License 2.0 |
| R0281 | [pmndrs/react-postprocessing](https://github.com/pmndrs/react-postprocessing) | library | MIT License |

Full category: [`../catalog/rendering.jsonl`](../catalog/rendering.jsonl). For search or details, use `scripts/catalog.py` from the master skill.
