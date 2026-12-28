---
name: arcade
description: Use for game prototypes, level design, game loops, input, game UI and
  gameplay iteration.
---

# Arcade

Prototype playable games with coherent mechanics, visuals, controls and playtests.

## Workflow

Define genre, audience, platform, core loop, win/loss states and accessibility requirements. Pick the appropriate engine based on the existing project; verify upstream game-studio guidance before using plugin-specific commands. Make a vertical slice with state transitions, input, feedback, collision and reset. Separate gameplay state from rendering; avoid frame-rate-dependent physics. Add mobile and keyboard controls where needed, audio toggles and sensible save handling. Playtest edge cases, resize, performance and failure recovery. Prefer fair progression and transparent purchases; do not ship manipulative monetization or unlicensed assets. Deliver playable build only if tested, otherwise report limitations.

## Source and compatibility

- Upstream: https://github.com/openai/plugins/tree/main/plugins/game-studio
- This is an independently authored ChatGPT workflow, not an official release or bundled runtime. Consult upstream documentation for version-sensitive APIs and requirements.
- Use available host tools and installed official skills as appropriate; do not bypass their policies or invent capabilities.
- Prefer verified dependencies and source files. Report what was implemented, tested, and not possible.
