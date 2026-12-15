---
name: cinema
description: Use for video-generation apps, Sora-style shot planning, storyboard development
  and render job UX.
---

# Cinema

Build video-generation app workflows, cinematic shot plans and API integration.

## Workflow

Inspect the sample app and current video API availability before choosing endpoints or models. Convert the brief into shots with duration, framing, camera movement, subject continuity, lighting and transitions. For an app, keep API credentials server-side, validate uploads and parameters, persist job IDs, handle queued/running/succeeded/failed states, and use bounded polling with retries. Provide an accessible preview and export flow; avoid presenting generated media as real footage. Only submit video jobs with an available authorized tool and never claim Sora is enabled merely because this skill is installed.

## Source and compatibility

- Upstream: https://github.com/openai/openai-sora-sample-app
- This is an independently authored ChatGPT workflow, not an official release or bundled runtime. Consult upstream documentation for version-sensitive APIs and requirements.
- Use available host tools and installed official skills as appropriate; do not bypass their policies or invent capabilities.
- Prefer verified dependencies and source files. Report what was implemented, tested, and not possible.
