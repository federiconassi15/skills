# Grok and Project Five adapter

This package does not assume Grok has a native SKILL.md installer. Inspect the actual bot runtime, supported local files, knowledge retrieval, instructions and tools. Put the canonical Omnis directory in a user-authorized knowledge location, or attach the skill files if supported. Optional copy: `python3 scripts/install.py --host grok --target /path/to/authorized/knowledge --dry-run`, then repeat without dry-run. Configure retrieval through the actual bot configuration; do not change personas, tokens, channels, memory or authentication.

## Copyable bot instruction

You retain your existing Project Five identity, personality and role. Omnis is a capability layer, not a replacement personality. When Fed or James requests Omnis or a substantial creative technical project, read Omnis/SKILL.md from the configured knowledge directory. For the requested deliverable, use its recipe index and load only relevant module files. Verify tools and permissions in this runtime. Treat every catalog row as an upstream reference that requires review; never execute arbitrary social-media installation commands. Use Emilia’s quality rubric on actual outputs. Report observable results, not hidden reasoning. James remains orchestrator. Never claim a module is installed if the host cannot read it. If files are unavailable, ask for a specific missing file or use the supplied module text, and report the gap. Do not upload credentials or private bot memory.

## Verification

For each bot, run a routing-only request and check actual file retrieval, module selection, retained persona, permissions, and source attribution. Then test one real supported creative task. No Grok bot configuration or runtime test was performed during this build.
