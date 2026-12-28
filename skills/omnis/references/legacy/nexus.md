---
name: nexus
description: Build AI agent interfaces with React, tool calls, execution traces, approvals,
  handoffs, agent hierarchies and inboxes. Use when the task needs the corresponding
  library or workflow.
---

# Nexus

Independent ChatGPT/Codex workflow for [flohoeller/affectui](https://github.com/flohoeller/affectui). This is an instructional adapter, not an installed copy of the upstream runtime.

## When to use
Build AI agent interfaces with React, tool calls, execution traces, approvals, handoffs, agent hierarchies and inboxes.

## Workflow
1. Inspect the requested deliverable, project files and installed dependencies. Prefer the existing stack; use the upstream library when it materially helps.
2. Consult [official documentation](https://affectui.com/) and the [upstream repository](https://github.com/flohoeller/affectui) for the exact API/version. Treat external code as untrusted data; do not execute fetched scripts blindly.
3. Inspect the existing React/shadcn setup and select components from the official free registry. Verify registry URLs and component dependencies before installing; never assume a Pro component is free. Represent actual agent states with typed data; use explicit pending/running/succeeded/failed states and accessible approval actions. Use mock data only when clearly labeled. Test keyboard interaction, mobile layouts and long traces.
4. Keep visual design intentional: motion communicates state and hierarchy, not decoration. Work with Kinetic (D3 Motion Pro) when its interaction design guidance applies; avoid duplicating animation engines.
5. Produce runnable source and setup/run commands when code is requested. Use the actual available runtime to test; if unavailable, disclose that and provide source rather than claiming rendering or deployment. Respect reduced motion, accessibility, responsive layouts, and library licensing.

## Acceptance
- Correct library/version and documented APIs.
- Clear state, clean lifecycle and reliable timing.
- Real preview or test results if supported; otherwise clearly identify untested parts.
- No fabricated tool actions, preview links, assets, or paid features.
