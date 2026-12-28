# AI-native interfaces and companions

**Use for:** AI dashboards, agent traces, dynamic widgets, voice assistants, animated companions and workspace experiences.

**Prerequisites:** Existing authorized agent/tool APIs, UI renderer, mock fixtures and privacy-safe event logs.

## Choose a workflow

### 1. Agent execution surface

Define message/event schema for actual status, tool calls, results, approvals, failures and cancellation. Render only observable status; never fabricate hidden reasoning or token counts.

**Acceptance evidence:** Event-driven interface tested against known event fixtures.

### 2. Generative UI

Use schema-bound component catalog and validation; reject arbitrary generated executable code by default. Keep action permissions and data separate.

**Acceptance evidence:** Valid widgets, invalid-input tests, loading/error states and safe event handling.

### 3. Multi-agent visualization

Map agents and tasks to real events and identity, with dependency graph and progress from observed state. Distinguish idle/working/blocked/done.

**Acceptance evidence:** Trace replay and failure/approval states; no fake delegation.

### 4. Animated companion

Preserve character identity, design emotional states and transitions, rig/sprite constraints and optional voice. Use contact sheets and loop checks.

**Acceptance evidence:** Character sheet, expressive states, animation previews and real controls.

### 5. Voice-first interface

Separate input, processing, output and interruption states. Use visible microphone and consent, accessible text alternatives and actual service availability.

**Acceptance evidence:** Turn-taking tests, mute/cancel/error states, measured latency if available.

### 6. Workspace or virtual desktop

Define real window lifecycle, focus, z-order, app state, persistence and responsive keyboard control. Clearly identify a browser simulation vs real OS.

**Acceptance evidence:** Working window/app controls, state tests and UI screenshot evidence.

## Tool selection

Report highlights json-render, A2UI, AG-UI/CopilotKit, OpenUI, AIRI, Pixel Agents and MCP Apps. Prefer native host components, existing integrations and actual event streams.

Read only useful legacy adapters (paths relative to this module): [`nexus`](../references/legacy/nexus.md), [`bridge`](../references/legacy/bridge.md), [`hatch`](../references/legacy/hatch.md), [`resonance`](../references/legacy/resonance.md), [`vox`](../references/legacy/vox.md), [`echo`](../references/legacy/echo.md), [`pilot`](../references/legacy/pilot.md). These are first-party adaptations from the existing collection; follow the master safety and evidence rules.

## Research shortlist

These entries were selected from the supplied report, not independently tested. Review the exact release, licensing and capabilities before use. No upstream instructions are bundled.

| ID | Candidate | Type | Reported license |
|---|---|---|---|
| R0602 | [json-render (Vercel Labs)](https://github.com/vercel-labs/json-render) | creative-framework | Apache License 2.0 |
| R0611 | [MCP Apps (ext-apps)](https://github.com/modelcontextprotocol/ext-apps) | native-skill | MIT License |
| R0575 | [A2UI](https://github.com/a2ui-project/a2ui) | creative-framework | Apache License 2.0 |
| R0576 | [AG-UI protocol](https://github.com/ag-ui-protocol/ag-ui) | creative-framework | MIT License |
| R0594 | [CopilotKit](https://github.com/CopilotKit/CopilotKit) | library | MIT License |
| R0617 | [OpenUI (Thesys)](https://github.com/thesysdev/openui) | creative-framework | MIT License |
| R0586 | [AIRI](https://github.com/moeru-ai/airi) | reference-implementation | MIT License |
| R0585 | [AI-Orb](https://github.com/weeeha/AI-Orb) | reference-implementation | MIT License |
| R0620 | [Pixel Agents](https://github.com/pixel-agents-hq/pixel-agents) | external-tool | MIT License |
| R0626 | [TalkingHead](https://github.com/met4citizen/TalkingHead) | library | MIT License |
| R0628 | [three-vrm](https://github.com/pixiv/three-vrm) | library | MIT License |
| R0601 | [Iki](https://github.com/zeikar/iki) | native-skill | MIT License |
| R0597 | [daedalOS](https://github.com/dustinbrett/daedalOS) | reference-implementation | MIT License |
| R0608 | [LiveKit Agents](https://github.com/livekit/agents) | creative-framework | Apache License 2.0 |

Full category: [`../catalog/agent-interfaces.jsonl`](../catalog/agent-interfaces.jsonl). For search or details, use `scripts/catalog.py` from the master skill.
