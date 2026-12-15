# Playable games and procedural worlds

**Use for:** Browser games, game engines, character control, level design, procedural generation, gameplay and playtesting.

**Prerequisites:** Available browser engine or game editor, asset pipeline, test runner and actual input capture.

## Choose a workflow

### 1. Core loop

Define player goal, input, feedback, failure, success and repeat loop. Build a tiny vertical slice before content expansion.

**Acceptance evidence:** Playable build with start, play, win/loss and restart.

### 2. Controls and mechanics

Implement delta-time/fixed-step behavior, collisions, camera and intentional feel. Map keyboard, mouse, touch or gamepad as appropriate.

**Acceptance evidence:** Movement, jump/interaction, collision and input-loss tests.

### 3. World generation

Use deterministic seeds, constraints for spawn/exit/resource accessibility and predictable chunk budgets. Verify multiple seeds.

**Acceptance evidence:** World map/preview, unreachable-area checks and seed regression.

### 4. Enemy AI and progression

Design explicit states, perception rules, pathfinding and readable telegraphs. Balance reward and challenge, avoid manipulative purchasing design.

**Acceptance evidence:** Behavior traces, playthrough tests and understandable progression.

### 5. Assets and audio

Use licensed or original models/sprites, consistent scale and cohesive palette. Tie SFX to actual events, support mute and reduce motion.

**Acceptance evidence:** Asset register, animation checks and gameplay video.

### 6. Playtest and package

Run real playthroughs, reproduce input/physics/save failures, inspect target device and build logs. Optimize only measured bottlenecks.

**Acceptance evidence:** Playable distribution, controls, test results and known limitations.

## Tool selection

Select Phaser, Godot, PlayCanvas, Three.js or another actual available engine based on target. Report identifies game-development skill packs and official engine skills; verify editor integration rather than assuming it.

Read only useful legacy adapters (paths relative to this module): [`arcade`](../references/legacy/arcade.md), [`orbit`](../references/legacy/orbit.md), [`sculpt`](../references/legacy/sculpt.md), [`pilot`](../references/legacy/pilot.md). These are first-party adaptations from the existing collection; follow the master safety and evidence rules.

## Research shortlist

These entries were selected from the supplied report, not independently tested. Review the exact release, licensing and capabilities before use. No upstream instructions are bundled.

| ID | Candidate | Type | Reported license |
|---|---|---|---|
| R0464 | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | native-skill | Apache License 2.0 |
| R0498 | [phaserjs/skills](https://github.com/phaserjs/skills) | native-skill | MIT License |
| R0276 | [playcanvas/skills](https://github.com/playcanvas/skills) | native-skill | MIT License |
| R0478 | [jame581/GodotPrompter](https://github.com/jame581/GodotPrompter) | native-skill | MIT License |
| R0488 | [majidmanzarpour/threejs-game-skills](https://github.com/majidmanzarpour/threejs-game-skills) | native-skill | MIT License |
| R0458 | [EpicGames/unreal-engine-skills-for-claude-code-plugin](https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin) | native-skill | MIT License |
| R0477 | [IvanMurzak/Unity-MCP](https://github.com/IvanMurzak/Unity-MCP) | external-tool | Apache License 2.0 |
| R0476 | [IvanMurzak/Godot-MCP](https://github.com/IvanMurzak/Godot-MCP) | external-tool | Apache License 2.0 |
| R0467 | [godotengine/godot](https://github.com/godotengine/godot) | creative-framework | MIT License |
| R0497 | [phaserjs/phaser](https://github.com/phaserjs/phaser) | creative-framework | MIT License |
| R0440 | [bevyengine/bevy](https://github.com/bevyengine/bevy) | creative-framework | Apache License 2.0 |
| R0503 | [raysan5/raylib](https://github.com/raysan5/raylib) | library | zlib License |
| R0449 | [colyseus/colyseus](https://github.com/colyseus/colyseus) | library | MIT License |
| R0453 | [donmccurdy/three-pathfinding](https://github.com/donmccurdy/three-pathfinding) | library | MIT License |
| R0504 | [recastnavigation/recastnavigation](https://github.com/recastnavigation/recastnavigation) | library | zlib License |
| R0492 | [mugen87/yuka](https://github.com/mugen87/yuka) | library | MIT License |
| R0501 | [PROROBLOX43/roblox-devkit-ai](https://github.com/PROROBLOX43/roblox-devkit-ai) | native-skill | MIT License |
| R0493 | [mulosbron/worldgen-skills](https://github.com/mulosbron/worldgen-skills) | native-skill | none found |
| R0473 | [HoangLong256/spritefx](https://github.com/HoangLong256/spritefx) | native-skill | MIT License |
| R0434 | [abagames/headless-godot-skill-kit](https://github.com/abagames/headless-godot-skill-kit) | native-skill | MIT License |
| R0471 | [Hanjo92/roguelike-game-designer-skill](https://github.com/Hanjo92/roguelike-game-designer-skill) | native-skill | none found |

Full category: [`../catalog/games.jsonl`](../catalog/games.jsonl). For search or details, use `scripts/catalog.py` from the master skill.
