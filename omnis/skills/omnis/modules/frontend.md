# Premium frontend and product experiences

**Use for:** Websites, dashboards, interactive products, design systems and polished interfaces.

**Prerequisites:** Browser, frontend build tool, screenshot capture, existing app stack. Choose framework by project, not trend.

## Choose a workflow

### 1. Design a visual system

Identify product, audience, primary action and reference direction. Build a small token system: typography scale, spacing, surfaces, focus rings, borders, semantic colors and depth. Use a single strong compositional idea and restrained accent.

**Acceptance evidence:** Design tokens and representative high-fidelity desktop/mobile frames; proof of actual text and contrast.

### 2. Build a premium landing page

Start with the product or demonstration itself, not a generic heading. Compose hero, proof and action, then progressively reveal detail. Make media serve the hierarchy; use custom assets only when rights allow.

**Acceptance evidence:** Real page; screenshot at 1440, 768 and 390 widths. Verify hero, CTA, overflow and keyboard navigation.

### 3. Build a dashboard

Model real domain data and actions before charts. Use semantic units, stable scales and empty/loading/error states. Avoid decorative metrics, fake counters or unrelated controls.

**Acceptance evidence:** Data-driven UI and interaction tests for success, failure and empty state.

### 4. Create a scroll-driven product story

Use a single continuous camera/object or aligned sections. Make pinned sections release naturally. Separate semantic reading order from animated presentation; disable excessive parallax for reduced motion.

**Acceptance evidence:** Scroll progress tests, mobile touch tests and readable screenshots at key positions.

### 5. Reconstruct an existing design

Measure the supplied reference: grid, type, color, component dimensions and state changes. Render side-by-side; compare before editing. Preserve locked behavior and user-supplied assets.

**Acceptance evidence:** Reference and actual screenshots with changes marked; fix P0/P1 mismatches.

### 6. Develop a usable component system

Define component APIs, variant matrix, keyboard and screen-reader labels. Keep visual state synchronized with application state. Use actual content rather than placeholders.

**Acceptance evidence:** Component examples, focus/error/loading/disabled states and functional interaction evidence.

## Tool selection

Consider an existing stack first. Use native CSS and DOM for simple effects, an animation module for complex choreography, rendering for real 3D. The source report highlights Taste Skill, Anthropic frontend-design, UI/UX Pro Max and Impeccable; inspect the exact upstream file before importing guidance.

Read only useful legacy adapters (paths relative to this module): [`forma`](../references/legacy/forma.md), [`sketch`](../references/legacy/sketch.md), [`pulse`](../references/legacy/pulse.md), [`nexus`](../references/legacy/nexus.md). These are first-party adaptations from the existing collection; follow the master safety and evidence rules.

## Research shortlist

These entries were selected from the supplied report, not independently tested. Review the exact release, licensing and capabilities before use. No upstream instructions are bundled.

| ID | Candidate | Type | Reported license |
|---|---|---|---|
| R0047 | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | native-skill | MIT |
| R0009 | [anthropics/skills: frontend-design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | native-skill | Apache-2.0 (LICENSE.txt inside each skill folder, e.g. skill |
| R0057 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | native-skill | MIT |
| R0008 | [anthropics/skills: brand-guidelines](https://github.com/anthropics/skills/tree/main/skills/brand-guidelines) | native-skill | Apache-2.0 (LICENSE.txt inside each skill folder, e.g. skill |
| R0010 | [anthropics/skills: theme-factory](https://github.com/anthropics/skills/tree/main/skills/theme-factory) | native-skill | Apache-2.0 (LICENSE.txt inside each skill folder, e.g. skill |
| R0011 | [anthropics/skills: web-artifacts-builder](https://github.com/anthropics/skills/tree/main/skills/web-artifacts-builder) | native-skill | Apache-2.0 (LICENSE.txt inside each skill folder, e.g. skill |
| R0014 | [arvindrk/extract-design-system](https://github.com/arvindrk/extract-design-system) | native-skill | MIT |
| R0013 | [arumwu/design-md-skill](https://github.com/arumwu/design-md-skill) | native-skill | MIT |
| R0025 | [dembrandt/dembrandt-skills](https://github.com/dembrandt/dembrandt-skills) | native-skill | MIT |
| R0031 | [fatihaydost/brand-identity-skill](https://github.com/fatihaydost/brand-identity-skill) | native-skill | MIT |
| R0024 | [darkroomengineering/lenis](https://github.com/darkroomengineering/lenis) | library | MIT |
| R0039 | [harshavarma02/zero-jank-scroll-agent-skill](https://github.com/harshavarma02/zero-jank-scroll-agent-skill) | native-skill | MIT |
| R0071 | [v2space-labs/shader-for-interfaces](https://github.com/v2space-labs/shader-for-interfaces) | native-skill | MIT |
| R0050 | [magicuidesign/magicui](https://github.com/magicuidesign/magicui) | library | MIT |
| R0065 | [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | library | MIT |
| R0034 | [fontsource/fontsource](https://github.com/fontsource/fontsource) | library | MIT |
| R0003 | [adobe-fonts/source-sans](https://github.com/adobe-fonts/source-sans) | library | OFL-1.1 |
| R0016 | [axiaoge2/Apple-Hig-Designer](https://github.com/axiaoge2/Apple-Hig-Designer) | native-skill | MIT |
| R0058 | [openai/plugins: build-web-data-visualization](https://github.com/openai/plugins/tree/main/plugins/build-web-data-visualization) | native-skill | MIT (plugin.json license field) |
| R0072 | [vercel-labs/agent-skills: web-design-guidelines](https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines) | native-skill | MIT (stated in repo README 'License' section; no LICENSE fil |
| R0069 | [superdesigndev/superdesign-skill](https://github.com/superdesigndev/superdesign-skill) | native-skill | MIT |
| R0063 | [SandroHub013/awwwards-skill](https://github.com/SandroHub013/awwwards-skill) | native-skill | MIT |
| R0036 | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | native-skill | Apache-2.0 |
| R0054 | [mistyhx/frontend-design-audit](https://github.com/mistyhx/frontend-design-audit) | native-skill | MIT |

Full category: [`../catalog/frontend.jsonl`](../catalog/frontend.jsonl). For search or details, use `scripts/catalog.py` from the master skill.
