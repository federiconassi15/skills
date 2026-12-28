# Physics, mathematics and scientific simulation

**Use for:** Numerical physics, orbital mechanics, black holes, fluids, rigid bodies, artificial life, geometry and math explainers.

**Prerequisites:** Numerical environment or suitable physics engine; renderer; analytic/reference test cases.

## Choose a workflow

### 1. Define equations and constraints

Specify state variables, units, boundary/initial conditions, time step, integrator and approximation regime. Identify expected invariants and singularities.

**Acceptance evidence:** Equation sheet and tests for simple known solutions.

### 2. Rigid/soft body or cloth simulation

Use fixed time steps and rendering interpolation. Establish collisions, constraints, masses and damping. Choose suitable solver, monitor penetration and energy drift.

**Acceptance evidence:** Deterministic replay, collisions and edge cases; note solver limitations.

### 3. Fluids and fields

Pick appropriate grid/particle method, boundary conditions and stable stepping. Use meaningful velocity/density color encoding; avoid calling stylized noise physically accurate.

**Acceptance evidence:** Conservation/stability checks, controls and parameter ranges.

### 4. Space and gravity

Choose correct scales and approximation (Newtonian or relativistic). For black-hole imagery distinguish physically inspired visual from actual ray-traced spacetime model. Use appropriate integrator and unit tests.

**Acceptance evidence:** Orbit tests, documented assumptions and actual rendered imagery.

### 5. Artificial life

Define seeded initial state, agents, resources, fitness/reproduction and environmental rules. Track real emergence metrics rather than claiming consciousness.

**Acceptance evidence:** Deterministic seed/replay, population/resource charts and independent observations.

### 6. Mathematical explainer

Choose a single learning objective and reveal definitions through actual interactive examples or synchronized visual proof. Use readable notation and test edge cases.

**Acceptance evidence:** Correct labels/formulas, exported frames or interactive demo, cited assumptions.

## Tool selection

Match a numerical method to the system before choosing a visual renderer. Report highlights Manim skill, intuition-engine, mobius, Rapier and WebGL Fluid Simulation. These are references, not verified runtime availability.

Read only useful legacy adapters (paths relative to this module): [`axiom`](../references/legacy/axiom.md), [`storyboard`](../references/legacy/storyboard.md), [`orbit`](../references/legacy/orbit.md), [`pilot`](../references/legacy/pilot.md). These are first-party adaptations from the existing collection; follow the master safety and evidence rules.

## Research shortlist

These entries were selected from the supplied report, not independently tested. Review the exact release, licensing and capabilities before use. No upstream instructions are bundled.

| ID | Candidate | Type | Reported license |
|---|---|---|---|
| R0360 | [adithya-s-k/manim_skill](https://github.com/adithya-s-k/manim_skill) | native-skill | MIT License |
| R0403 | [mahdi13830510/intuition-engine](https://github.com/mahdi13830510/intuition-engine) | native-skill | MIT License |
| R0399 | [leventilo/mobius](https://github.com/leventilo/mobius) | native-skill | MIT License |
| R0408 | [MbappeWU/explorable](https://github.com/MbappeWU/explorable) | native-skill | MIT License |
| R0371 | [dimforge/rapier](https://github.com/dimforge/rapier) | library | Apache License 2.0 |
| R0415 | [PavelDoGreat/WebGL-Fluid-Simulation](https://github.com/PavelDoGreat/WebGL-Fluid-Simulation) | reference-implementation | MIT License |
| R0404 | [ManimCommunity/manim](https://github.com/ManimCommunity/manim) | creative-framework | MIT License |
| R0378 | [google-deepmind/mujoco](https://github.com/google-deepmind/mujoco) | library | Apache License 2.0 |
| R0419 | [projectchrono/chrono](https://github.com/projectchrono/chrono) | library | BSD 3-Clause |
| R0392 | [jrouwe/JoltPhysics](https://github.com/jrouwe/JoltPhysics) | library | MIT License |
| R0373 | [erincatto/box2d](https://github.com/erincatto/box2d) | library | MIT License |
| R0400 | [liabru/matter-js](https://github.com/liabru/matter-js) | library | MIT License |
| R0385 | [holtsetio/softbodies](https://github.com/holtsetio/softbodies) | reference-implementation | MIT License |
| R0414 | [patrick-kidger/diffrax](https://github.com/patrick-kidger/diffrax) | library | Apache License 2.0 |
| R0426 | [taichi-dev/taichi](https://github.com/taichi-dev/taichi) | library | Apache License 2.0 |
| R0420 | [projectmesa/mesa](https://github.com/projectmesa/mesa) | library | Apache License 2.0 |
| R0394 | [JuliaDynamics/Agents.jl](https://github.com/JuliaDynamics/Agents.jl) | library | MIT License |
| R0397 | [kyleyhw/black_hole](https://github.com/kyleyhw/black_hole) | reference-implementation | none found |
| R0370 | [dgreenheck/threejs-procedural-planets](https://github.com/dgreenheck/threejs-procedural-planets) | reference-implementation | MIT License |
| R0427 | [Tiberiu02/mandelbrot-js](https://github.com/Tiberiu02/mandelbrot-js) | reference-implementation | none found |
| R0411 | [ncase/loopy](https://github.com/ncase/loopy) | external-tool | Creative Commons Zero v1.0 Universal |

Full category: [`../catalog/physics.jsonl`](../catalog/physics.jsonl). For search or details, use `scripts/catalog.py` from the master skill.
