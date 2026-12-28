# Interactive engineering and technical demonstrations

**Use for:** Mechanical systems, CAD, engines, electronics, circuits, computer architecture, engineering diagrams and scientific instruments.

**Prerequisites:** Reliable technical references, renderer, numerical code, simulation tests; CAD/circuit tools only if installed and appropriate.

## Choose a workflow

### 1. Establish technical ground truth

Identify exact object/version, primary technical references, dimensions, units and operating constraints. Record measured values and sources separately from approximations. Never imply official CAD or validated engineering fidelity without evidence.

**Acceptance evidence:** Source register with verified, estimated and unknown fields.

### 2. Mechanical exploded views

Create named assemblies, physical pivots and meaningful disassembly vectors. Use a continuous explode parameter and reversible transforms. Link annotations to parts.

**Acceptance evidence:** Selectable part metadata, 0/50/100% inspection and reassembly test.

### 3. Moving mechanism

Define joint constraints and one source of truth for phase/state. Use correct kinematic relationships, including gear ratios and crank/cam ratio where relevant. Derive visual poses from state rather than arbitrary loops.

**Acceptance evidence:** Unit tests at known angles, bounds and continuity; slow-motion visualization.

### 4. Engine and drivetrain demo

Model throttle, inertia, torque curve, limiter, boost/load response and transmission separately; distinguish bench RPM from simulated vehicle speed. For 4-stroke visuals tie cam to half crank speed. Release throttle on blur/cancel.

**Acceptance evidence:** Simulation test cases, instrumentation driven by same state, sample acceleration and limit behavior. Authentic audio only if verified and cleared.

### 5. Electrical and digital systems

Record power/signal domains and component values. Use netlist or logic-state model; demonstrate inputs/outputs and propagation. Verify test vectors; label schematic-only approximations.

**Acceptance evidence:** Schematic, simulation trace and known input/output tests; no false hardware safety claims.

### 6. Engineering data exploration

Use explicit coordinate systems, units, legends and uncertainty. Connect selection and filters to actual data. Explain the model limits in documentation.

**Acceptance evidence:** Inspectable visualization, dimensional sanity checks, source attribution.

## Tool selection

Select verified CAD, circuit or simulation tool by requirement. Report calls out anatomy, factory-skill, three.js-visual-skills, kicad-happy and aeolus; they remain candidates, not validated implementations.

Read only useful legacy adapters (paths relative to this module): [`axiom`](../references/legacy/axiom.md), [`orbit`](../references/legacy/orbit.md), [`pilot`](../references/legacy/pilot.md), [`vector`](../references/legacy/vector.md). These are first-party adaptations from the existing collection; follow the master safety and evidence rules.

## Research shortlist

These entries were selected from the supplied report, not independently tested. Review the exact release, licensing and capabilities before use. No upstream instructions are bundled.

| ID | Candidate | Type | Reported license |
|---|---|---|---|
| R0354 | [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | native-skill | MIT License |
| R0305 | [chenwolfking/three.js-visual-skills](https://github.com/chenwolfking/three.js-visual-skills) | native-skill | MIT License |
| R0299 | [AirsupHQ/factory-skill](https://github.com/AirsupHQ/factory-skill) | native-skill | MIT License (LICENSE) |
| R0300 | [aklofas/kicad-happy](https://github.com/aklofas/kicad-happy) | native-skill | MIT License |
| R0358 | [ylfeid/aeolus](https://github.com/ylfeid/aeolus) | reference-implementation | MIT License |
| R0301 | [CadQuery/cadquery](https://github.com/CadQuery/cadquery) | library | Apache Public License, v 2.0 (LICENSE) |
| R0312 | [gumyr/build123d](https://github.com/gumyr/build123d) | library | Apache License 2.0 |
| R0310 | [FreeCAD/FreeCAD](https://github.com/FreeCAD/FreeCAD) | external-tool | GNU Lesser General Public License v2.1 |
| R0325 | [Kitware/vtk-js](https://github.com/Kitware/vtk-js) | library | BSD 3-Clause |
| R0342 | [SampleSize1/Engine-Atlas](https://github.com/SampleSize1/Engine-Atlas) | reference-implementation | MIT License |
| R0344 | [shuen-05/Engine_Architecture](https://github.com/shuen-05/Engine_Architecture) | reference-implementation | MIT License |
| R0326 | [logisim-evolution/logisim-evolution](https://github.com/logisim-evolution/logisim-evolution) | external-tool | GNU General Public License v3.0 |
| R0335 | [pfalstad/circuitjs1](https://github.com/pfalstad/circuitjs1) | reference-implementation | GNU General Public License v2.0 |
| R0355 | [wokwi/avr8js](https://github.com/wokwi/avr8js) | library | MIT License |
| R0328 | [mortbopet/Ripes](https://github.com/mortbopet/Ripes) | external-tool | MIT License |
| R0338 | [pyvista/pyvista](https://github.com/pyvista/pyvista) | library | MIT License |
| R0345 | [skyfielders/python-skyfield](https://github.com/skyfielders/python-skyfield) | library | MIT License |
| R0346 | [su2code/SU2](https://github.com/su2code/SU2) | external-tool | GNU Lesser General Public License Version 2.1 (COPYING) |

Full category: [`../catalog/engineering.jsonl`](../catalog/engineering.jsonl). For search or details, use `scripts/catalog.py` from the master skill.
