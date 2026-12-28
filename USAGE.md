# Using the 39 creative skills

## Omnis

Use `$omnis /omnis --plan Create a cinematic short film` to plan a project across 11 modules. Use `--run` to execute. See the [Omnis guide](skills/omnis/README.md).

## Quick start

After installing, open a fresh Codex session. Type `$` to look for skills in the available picker, or use the skill's explicit name in your request. Support for picker autocomplete depends on the client/version. For instance:

```text
$atelier Build a responsive SaaS dashboard with polished motion and accessible controls.
$montage Create an original 45-second cinematic product launch film and deliver an MP4.
$kinetic Make a spring-driven animated dock with keyboard controls.
```

You can also say "Use the Montage skill to create a cinematic trailer." The agent should load its SKILL.md and relevant references. Use the best available model and reasoning level for your project; no specific model is required by these files.

## Switchboard: one router for everything

Explicitly select `$switchboard` and supply a routing request. The slash prefixes are interpreted by the skill, not registered native Codex commands.

| Example | Meaning |
|---|---|
| `$switchboard /route Build an animated website` | Recommend the best existing route; create a local composite if genuinely needed. |
| `$switchboard /route --run Create a cinematic trailer` | Route and execute the project. |
| `$switchboard /route --plan Design a voice assistant` | Recommend only; no new skill or project execution. |
| `$switchboard /route --new Build reusable interactive math lessons` | Request a new composite if no equivalent exists. |
| `$switchboard /route --list` | Discover and list available composites. |

Examples of expected matches:

- Website, landing page, dashboard → Atelier.
- AI assistant, voice agents, orchestration → Sentient.
- Film, animation, product trailer → Montage.
- Game or interactive world → Forge.
- Animated pet or desktop companion → Sprite.
- ChatGPT plugin, MCP app or new skill → Craft.
- A single task, e.g. GIF encoding → the relevant specialist, e.g. Loop.

The router looks for existing skills first and only builds a new coordinator when a substantial integration gap remains. In Codex it creates local skills, not ChatGPT account plugins. It does not publish to GitHub automatically.

## Complete skill catalog

| Skill | Purpose |
|---|---|
| [switchboard](skills/switchboard/SKILL.md) | Intelligent routing and new local composites |
| [atelier](skills/atelier/SKILL.md) | Premium web interfaces |
| [sentient](skills/sentient/SKILL.md) | AI agents and assistants |
| [montage](skills/montage/SKILL.md) | Video production |
| [forge](skills/forge/SKILL.md) | Games and interactive worlds |
| [sprite](skills/sprite/SKILL.md) | Animated companions |
| [craft](skills/craft/SKILL.md) | Plugins and MCP workflows |
| [kinetic](skills/kinetic/SKILL.md) | D3 Motion Pro springs and deterministic UI motion |
| [nexus](skills/nexus/SKILL.md) | Agent interfaces |
| [flux](skills/flux/SKILL.md) | Motion gestures and layout |
| [choreo](skills/choreo/SKILL.md) | DOM/SVG animation |
| [glyph](skills/glyph/SKILL.md) | Lottie animations |
| [glide](skills/glide/SKILL.md) | Numeric interpolation |
| [tween](skills/tween/SKILL.md) | Object-property animation |
| [pulse](skills/pulse/SKILL.md) | Live counters |
| [forma](skills/forma/SKILL.md) | Figma workflows |
| [loom](skills/loom/SKILL.md) | Motion design |
| [tempo](skills/tempo/SKILL.md) | GSAP timelines |
| [frame](skills/frame/SKILL.md) | Remotion video |
| [axiom](skills/axiom/SKILL.md) | Mathematical animation |
| [storyboard](skills/storyboard/SKILL.md) | Motion Canvas explainers |
| [loop](skills/loop/SKILL.md) | GIF encoding |
| [iris](skills/iris/SKILL.md) | Image asset direction |
| [hyper](skills/hyper/SKILL.md) | HTML motion video |
| [cinema](skills/cinema/SKILL.md) | Cinematic video workflows |
| [sketch](skills/sketch/SKILL.md) | Canvas editors |
| [vector](skills/vector/SKILL.md) | 2D graphics |
| [prism](skills/prism/SKILL.md) | Spatial web graphics |
| [hatch](skills/hatch/SKILL.md) | Companion sprites |
| [arcade](skills/arcade/SKILL.md) | Game prototypes |
| [sculpt](skills/sculpt/SKILL.md) | 3D asset generation |
| [orbit](skills/orbit/SKILL.md) | Three.js scenes |
| [vox](skills/vox/SKILL.md) | Speech and narration |
| [resonance](skills/resonance/SKILL.md) | Voice interface workflows |
| [echo](skills/echo/SKILL.md) | Transcription |
| [pilot](skills/pilot/SKILL.md) | Software engineering |
| [foundry](skills/foundry/SKILL.md) | Plugin packaging |
| [bridge](skills/bridge/SKILL.md) | Apps SDK and MCP |

## Reference files and dependencies

Composites bundle specialist instructions in their references directories. They should select only the relevant specialists, not load every animation engine. Skill installation does not install every external library, API, model or renderer; inspect project needs and install only required dependencies with appropriate authorization.

## Updates and troubleshooting

- To update, review changes with Git, then run `python3 install.py --dry-run` and `python3 install.py` from the updated clone. Windows: `py -3 install.py`.
- The installer saves replaced skill folders in `~/.agents/skill-backups/` with a timestamp. Unrelated skills are left intact.
- If a skill is missing, verify its `SKILL.md` exists in the correct user-level directory and restart the client or open a fresh session.
- If the skill picker is unavailable, explicitly name the skill in your prompt. Ask Codex to read the installed file if automatic discovery fails.
- If an external tool is unavailable, use an appropriate supported alternative or report the limitation. Never claim an unavailable tool was used.
- To restore a previous version, review the corresponding backup directory and replace only the intended skill folder. Keep unrelated skills untouched.
