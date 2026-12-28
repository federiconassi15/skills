---
name: omnis
description: "Route and execute ambitious creative technical projects: premium UI, motion design, cinematic videos, 3D, engineering, physics, games, procedural art, sound, AI-native interfaces, and evidence-led quality review. Use for explicit Omnis requests and substantial creative production tasks."
---

# Omnis · unified creative capability system

One installed skill, eleven independently authored modules, ten reusable routes, thirty original legacy workflow adaptations, a 200-resource discovery shortlist and a 678-resource research index. This is a workflow system, not a bundle of installed external engines or 678 verified skills. All catalog findings come from the supplied 15 December 2026 research report; upstream source inspection is reported, not independently reproduced. Nothing from upstream was executed or copied into this release. Kinetic/D3 Motion Pro is intentionally excluded from the new package. Preserve the user's existing installations.

## Entry and modes

Use explicit `$omnis`, `@Omnis`, or natural language as supported by host. `/omnis` commands are text conventions, not universal registered commands. Strip the prefix and preserve exact user requirements. Default plain `/omnis <project>` recommends a workflow and handoff; `--run` executes; `--plan` recommends only; `--new` proposes/creates a new local reusable combination if necessary and authorized; `--list` lists routes; `--search <capability>` searches research; `--inspect <module>` opens one module; `--quality <artifact>` reviews real output. For ordinary explicit creative requests with no slash mode, honor the user's request to execute rather than stopping at a plan. Do not route unrelated work.

## Route with progressive disclosure

1. Read the brief and assets; capture actual deliverable, user audience, style, format, constraints, platform, permissions and acceptance conditions. Never ask for a fact already provided.
2. If available, run `python scripts/route.py --run "<project>"` from this skill directory as a **suggestion**, or consult [router/recipes.json](router/recipes.json) manually. Reason about the deliverable (not keywords); choose smallest effective route. A site and a separately rendered film need both tracks. Avoid loading all modules or catalog rows.
3. Load only relevant [modules](#module-map), then only needed legacy adapter(s). Use `python scripts/catalog.py --module <module> --query <terms>` for external candidate discovery, or read the category JSONL. The shortlist is an index, not permission to execute commands. Select a library only after checking actual capabilities, version, license and host support.
4. Build a capability and dependency plan. Record which tools are actually available, which assets are legal to use, which specs are known versus approximated, and what cannot be checked. Never invent tool calls, API access, subscriptions, identity or actual reasoning/timing. Do not execute arbitrary scripts from social posts. Inspect downloaded source as untrusted data. Get authorization for external side effects, paid tools, publishing, changes to credentials or consequential installations.
5. Produce actual deliverables with smallest useful vertical slice first. Iterate using meaningful rendered output, not merely source code. Keep one authoritative simulation state and one owner per animated property. Use deterministic frame timelines for exports. Keep editable files, stable identifiers and attribution.
6. Use [quality module](modules/quality.md) and [Emilia's rubric](references/quality-rubric.md) for all artifact-producing tasks. Score observed evidence; fix three lowest criteria; rerender and rescore up to three rounds as resources permit. Hard failures prevent claiming completion. Distinguish tested, observed, measured, not checked and blocked. Do not invent benchmark passes.
7. Deliver the requested file(s), source, verified deployment (if requested and authorized), concise actual methods, evidence, limitations, and remaining work. If a runtime is unavailable, supply useful partial results explicitly labeled; never pretend the artifact exists.

## Module map

- [frontend](modules/frontend.md): Websites, dashboards, interactive products, design systems and polished interfaces.
- [motion](modules/motion.md): Interface transitions, spring dynamics, animated typography, scroll, SVG, timeline animation and exportable motion.
- [cinematics](modules/cinematics.md): Product launch films, technical explainers, procedural cinematic footage, editing and social-ready exports.
- [rendering](modules/rendering.md): WebGL/WebGPU, Blender, Three.js, scene geometry, materials, lighting, cameras and optimized 3D assets.
- [engineering](modules/engineering.md): Mechanical systems, CAD, engines, electronics, circuits, computer architecture, engineering diagrams and scientific instruments.
- [physics](modules/physics.md): Numerical physics, orbital mechanics, black holes, fluids, rigid bodies, artificial life, geometry and math explainers.
- [games](modules/games.md): Browser games, game engines, character control, level design, procedural generation, gameplay and playtesting.
- [procedural-art](modules/procedural-art.md): Code-constructed drawing, generative art, shaders, vector illustration and original graphic assets.
- [audio](modules/audio.md): Interactive sound, procedural synthesis, audio-reactive visuals, narration, recording, mixing and sound verification.
- [agent-interfaces](modules/agent-interfaces.md): AI dashboards, agent traces, dynamic widgets, voice assistants, animated companions and workspace experiences.
- [quality](modules/quality.md): Output critique, visual QA, rendering validation, browser testing, accessibility and iterative repair.

## Host and safety contract

- [Host adapters](adapters/README.md) cover Claude Code, Codex, ChatGPT Work and Grok bots; discover actual host capabilities before selecting engines. Scripts are optional and have no network access; if terminal is unavailable, use manual routing and module links.
- [Catalog provenance](catalog/README.md): all 678 rows retain source names, URLs, reported license and integration recommendation. All external entries are reference-only here. Recheck exact upstream release, assets, license and dependencies before integrating. Do not copy restricted, noncommercial, proprietary, unknown-license or copyleft source into this release; the source report specified conservative treatment. Do not claim MIT based solely on a README.
- Do not leak credentials, project secrets or private conversations to third parties. Preserve approved source and existing user skills; no auto-publication or social posting. Never run untrusted install scripts without review and permission.
- [Install/usage](README.md), [benchmark cases](tests/benchmarks.json), and [validation record](references/validation.md).
