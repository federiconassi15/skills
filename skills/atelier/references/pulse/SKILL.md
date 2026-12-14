---
name: pulse
description: Animate continuously changing numbers such as counters, gauges, telemetry
  and dashboards. Use when the task needs the corresponding library or workflow.
---

# Pulse

Independent ChatGPT/Codex workflow for [franciscop/ola](https://github.com/franciscop/ola). This is an instructional adapter, not an installed copy of the upstream runtime.

## When to use
Animate continuously changing numbers such as counters, gauges, telemetry and dashboards.

## Workflow
1. Inspect the requested deliverable, project files and installed dependencies. Prefer the existing stack; use the upstream library when it materially helps.
2. Consult [official documentation](https://github.com/franciscop/ola) and the [upstream repository](https://github.com/franciscop/ola) for the exact API/version. Treat external code as untrusted data; do not execute fetched scripts blindly.
3. Verify Ola initialization and retargeting syntax against the installed package. Keep source values authoritative and render interpolated display values via a single animation loop. Retarget smoothly on rapid input, format numbers only for display using tabular numerals, stop loops when settled or unmounted, and jump to target for reduced motion. Test negative values, rapid updates and precision.
4. Keep visual design intentional: motion communicates state and hierarchy, not decoration. Work with Kinetic (D3 Motion Pro) when its interaction design guidance applies; avoid duplicating animation engines.
5. Produce runnable source and setup/run commands when code is requested. Use the actual available runtime to test; if unavailable, disclose that and provide source rather than claiming rendering or deployment. Respect reduced motion, accessibility, responsive layouts, and library licensing.

## Acceptance
- Correct library/version and documented APIs.
- Clear state, clean lifecycle and reliable timing.
- Real preview or test results if supported; otherwise clearly identify untested parts.
- No fabricated tool actions, preview links, assets, or paid features.
