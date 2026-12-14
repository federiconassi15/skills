---
name: craft
description: Use for complete chatgpt apps and plugins projects or when explicitly
  invoking Craft; coordinate relevant bundled specialist workflows without requiring
  all of them.
---

# Craft

Design, implement, package and verify ChatGPT plugins, MCP apps, reusable skills and interactive tools.

## Specialist routing
The following are bundled snapshots of the existing personal workflow adapters, including Kinetic supporting files where present. Read the relevant referenced SKILL.md and its supporting files before implementing that lane. These are reference documents, not separate auto-invoked skills; do not assume other plugins are installed. Select only lanes required for the user goal. Existing project conventions, host tool rules and user constraints take precedence.

- [Foundry](references/foundry/SKILL.md)
- [Bridge](references/bridge/SKILL.md)
- [Pilot](references/pilot/SKILL.md)
- [Nexus](references/nexus/SKILL.md)
- [Forma](references/forma/SKILL.md)
- [Kinetic](references/kinetic/SKILL.md)
- [Sketch](references/sketch/SKILL.md)
- [Flux](references/flux/SKILL.md)
- [Pulse](references/pulse/SKILL.md)
- [Iris](references/iris/SKILL.md)
- [Tempo](references/tempo/SKILL.md)
- [Echo](references/echo/SKILL.md)
- [Vox](references/vox/SKILL.md)

## Orchestration
1. Establish requested artifact: skills-only plugin, remote MCP, MCP App, or local runtime. Foundry coordinates packaging; Bridge guides supported Apps SDK integration; Pilot implements and tests. Read the actual installed official plugin-creator and app-specific skills before taking relevant actions; these take precedence over this adapter.
2. Discover actual tools, schemas, authentication, user intent and permissions. Use explicit data contracts, least privilege, validated arguments, stable IDs, bounded results and clear errors. Never invent endpoints, tool names, deployment or installation state; do not put credentials in bundles or client JS.
3. Nexus maps agent/task state where relevant. Forma and Kinetic establish UI and interaction design. Flux or Tempo controls motion (one owner per property), Pulse handles actual changing values, Sketch supports genuine canvas editors, Iris supplies original imagery if requested. Echo/Vox are optional for explicitly requested audio features with consent.
4. Build a minimal useful tool loop first. Validate inputs, errors, empty results, authorization denial, accessibility, responsive views and side-effect confirmation. Keep host-managed actions and status grounded in real responses.
5. Package valid manifests, skill frontmatter, referenced assets and runtime configuration; keep private unless explicitly requested otherwise. Inspect archive and run available validation. Save/create/update through actual supported tools, preserve identities on edits, verify saved files and distinguish activation, deployment and runtime testing. Deliver links only from verified outputs.

## Completion gate
- One cohesive outcome, with a stated primary engine and reason for optional engines.
- Use only available, authorized tools; no assumed API access, runtime or background work. Check upstream docs/version when needed.
- Verify the artifact, key behaviors and source when supported. Report actual tests, limitations, and decisions.
- Keep dependencies minimal, licensed, accessible and reproducible. Provide artifacts rather than promises.
