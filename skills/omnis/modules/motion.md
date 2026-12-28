# Motion and interaction choreography

**Use for:** Interface transitions, spring dynamics, animated typography, scroll, SVG, timeline animation and exportable motion.

**Prerequisites:** One owner per animated property; existing CSS/DOM or framework, optional verified GSAP/Motion/Lottie/SVG pipeline.

## Choose a workflow

### 1. Motion language

Define an attention hierarchy, entrance/exit rules, timing/easing tokens and reduced-motion alternatives. Tune a small transition demo before scaling.

**Acceptance evidence:** Timeline map, normal/reduced-motion recordings and no infinite distracting motion.

### 2. Shared-element transition

Record stable source and destination geometry. Preserve identity, z-order, clip and corner radius during travel. Interpolate from the interrupted current transform.

**Acceptance evidence:** Forward, reverse, interrupted and resize tests; no flashes or snapping.

### 3. Physics-driven controls

Use normalized state and frame-time-independent integration. Separate target from displayed position; clamp overshoot where needed. Keep keyboard inputs equivalent.

**Acceptance evidence:** Drag/release/rapid reversal tests, focus loss and touch cancellation behavior.

### 4. SVG and vector animation

Construct paths and transforms with consistent viewBox and stable keys. Use stroke length and meaningful stagger. Avoid morphing incompatible shapes without correspondence.

**Acceptance evidence:** Progress frames, clean curves and export at requested dimensions.

### 5. Kinetic typography

Determine reading holds before visual effects. Organize words into phrases, move only what guides the eye, and lock typography grid.

**Acceptance evidence:** Readable frames and timeline synced with dialogue/music if applicable.

### 6. Deterministic animation export

Drive every property from explicit time t or frame index; seed randomness and preload assets. Separate interactive clocks from export clocks.

**Acceptance evidence:** Identical sample frames for repeated renders, correct fps/duration, reduced-motion alternative for interactive version.

## Tool selection

CSS for simple states, Motion or GSAP when the actual app needs complex layout/timeline behavior, Lottie for compatible authored vector assets. Report calls out Emil Kowalski, LottieFiles motion-design-skill and transitions.dev; inspect before use.

Read only useful legacy adapters (paths relative to this module): [`flux`](../references/legacy/flux.md), [`choreo`](../references/legacy/choreo.md), [`glide`](../references/legacy/glide.md), [`glyph`](../references/legacy/glyph.md), [`tween`](../references/legacy/tween.md), [`loom`](../references/legacy/loom.md), [`tempo`](../references/legacy/tempo.md), [`pulse`](../references/legacy/pulse.md). These are first-party adaptations from the existing collection; follow the master safety and evidence rules.

## Research shortlist

These entries were selected from the supplied report, not independently tested. Review the exact release, licensing and capabilities before use. No upstream instructions are bundled.

| ID | Candidate | Type | Reported license |
|---|---|---|---|
| R0089 | [emilkowalski/skills](https://github.com/emilkowalski/skills) | native-skill | MIT |
| R0102 | [LottieFiles/motion-design-skill](https://github.com/LottieFiles/motion-design-skill) | native-skill | MIT |
| R0095 | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | native-skill | MIT |
| R0099 | [Jakubantalik/transitions.dev](https://github.com/Jakubantalik/transitions.dev) | native-skill | MIT |
| R0105 | [motiondivision/motion](https://github.com/motiondivision/motion) | library | MIT |
| R0101 | [juliangarnier/anime](https://github.com/juliangarnier/anime) | library | MIT |
| R0078 | [airbnb/lottie-web](https://github.com/airbnb/lottie-web) | library | MIT |
| R0110 | [pmndrs/react-spring](https://github.com/pmndrs/react-spring) | library | MIT |
| R0115 | [theatre-js/theatre](https://github.com/theatre-js/theatre) | library | Apache-2.0 |
| R0114 | [svgdotjs/svg.js](https://github.com/svgdotjs/svg.js) | library | MIT |
| R0116 | [tsparticles/tsparticles](https://github.com/tsparticles/tsparticles) | library | MIT |
| R0117 | [vercel-labs/agent-skills: react-view-transitions](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-view-transitions) | native-skill | MIT (stated in repo README 'License' section; no LICENSE fil |
| R0088 | [e-fiuza/game-feel-ui](https://github.com/e-fiuza/game-feel-ui) | native-skill | MIT |
| R0091 | [franciscop/ola](https://github.com/franciscop/ola) | library | MIT |
| R0104 | [mojs/mojs](https://github.com/mojs/mojs) | library | MIT |
| R0087 | [dylantarre/animation-principles](https://github.com/dylantarre/animation-principles) | native-skill | MIT |
| R0085 | [BowTiedSwan/rive-skills](https://github.com/BowTiedSwan/rive-skills) | native-skill | MIT (stated in README only; no LICENSE file at repo root) |
| R0111 | [popmotion/popmotion](https://github.com/popmotion/popmotion) | library | MIT (package.json license field; no LICENSE file at root) |

Full category: [`../catalog/motion.jsonl`](../catalog/motion.jsonl). For search or details, use `scripts/catalog.py` from the master skill.
