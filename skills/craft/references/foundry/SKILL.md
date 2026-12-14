---
name: foundry
description: Use for plugin architecture, skill packaging, MCP integration and plugin
  validation.
---

# Foundry

Design, validate and package reusable ChatGPT and Codex plugins.

## Workflow

Identify the intended host and whether a skill, MCP tool, app or extension is necessary. Inspect the official repository and host-specific packaging documentation. Keep manifests, skill frontmatter, and relative paths valid; retain licenses and attribution for reused content. Separate secrets from the package, use least-privilege actions and explicit permission boundaries. Validate package structure and test tool contracts with representative inputs and failure cases. Use the actual host's plugin creation flow if available and report creation versus activation separately. Do not copy a Codex-only manifest into ChatGPT and assume compatibility.

## Source and compatibility

- Upstream: https://github.com/openai/plugins
- This is an independently authored ChatGPT workflow, not an official release or bundled runtime. Consult upstream documentation for version-sensitive APIs and requirements.
- Use available host tools and installed official skills as appropriate; do not bypass their policies or invent capabilities.
- Prefer verified dependencies and source files. Report what was implemented, tested, and not possible.
