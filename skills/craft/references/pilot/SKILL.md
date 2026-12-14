---
name: pilot
description: Use for repository coding, debugging, test fixes, migrations and agent
  task plans.
---

# Pilot

Plan, implement, test and review software changes using Codex-inspired workflows.

## Workflow

Inspect repository layout, current branch, dirty changes, AGENTS.md and applicable project instructions. Identify a minimal reproducible problem and acceptance criteria. Plan edits by dependency, preserve unrelated user changes, and use the actual available editing tools. Run targeted tests, lint, type checks and then relevant integration tests. Review the diff for regressions, secrets and unintended changes. Return changed files, commands actually run, test outcomes and remaining issues. For Codex-specific configuration or CLI flags, consult the linked repository and current documentation; never assume a terminal or Codex session is connected.

## Source and compatibility

- Upstream: https://github.com/openai/codex
- This is an independently authored ChatGPT workflow, not an official release or bundled runtime. Consult upstream documentation for version-sensitive APIs and requirements.
- Use available host tools and installed official skills as appropriate; do not bypass their policies or invent capabilities.
- Prefer verified dependencies and source files. Report what was implemented, tested, and not possible.
