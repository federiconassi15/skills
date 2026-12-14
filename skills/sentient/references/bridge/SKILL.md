---
name: bridge
description: Use for ChatGPT Apps SDK integrations, tool schemas, MCP servers, interactive
  widgets and app testing.
---

# Bridge

Build Apps SDK and MCP-based interactive app workflows.

## Workflow

Inspect relevant official SDK examples and current host integration documentation. Define typed tool inputs and outputs, resource/UI templates, authorization, error handling and interaction contracts. Validate untrusted input on the server, keep secrets server-side, enforce permissions and avoid leaking data in model-visible payloads. Build UI with accessible loading, error, empty and success states; separate read-only and mutating actions. Test tool calls and UI bridge in an actual supported host, verify deployment endpoint and authentication. Use existing plugin creation workflow when available; distinguish sample source, deployed app and connected plugin.

## Source and compatibility

- Upstream: https://github.com/openai/openai-apps-sdk-examples
- This is an independently authored ChatGPT workflow, not an official release or bundled runtime. Consult upstream documentation for version-sensitive APIs and requirements.
- Use available host tools and installed official skills as appropriate; do not bypass their policies or invent capabilities.
- Prefer verified dependencies and source files. Report what was implemented, tested, and not possible.
