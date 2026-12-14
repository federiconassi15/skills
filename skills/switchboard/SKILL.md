---
name: switchboard
description: "Route prompts beginning /route or /switchboard, or explicitly asking which skill combination fits a project. Recommend the best existing workflow or create a new reusable local composite when no suitable combination exists."
---

# Switchboard

A router for the user's modular creative and engineering skill collection. Treat `/route` and `/switchboard` as textual prefixes, not native registered commands. Strip the prefix and preserve the original project request and all constraints. Also respond when explicitly selected by name or asked to select or combine skills. Do not intercept ordinary unrelated requests.

## Modes

- `/route <prompt>`: analyze, recommend the best fitting existing workflow, or build and save a new composite if justified. Return the routing result and a ready-to-use handoff prompt; do not execute the underlying project unless requested.
- `/route --run <prompt>`: route first and then execute the project in this turn with available tools, reporting actual limitations.
- `/route --plan <prompt>`: recommendation only, never create or modify a plugin.
- `/route --new <prompt>`: explicitly request a new combination, but check for duplicates and reuse an equivalent existing one rather than creating redundant packages; explain the match.
- `/route --list`: list verified composite names and short purposes.

## 1. Discover the collection

Read `references/catalog.json` as the starting inventory. Discover user skills in `~/.agents/skills` and project skills in `.agents/skills` (or paths documented for the installed Codex version). Read candidate SKILL.md frontmatter and supporting references. Include later-created composites. Kinetic is installed locally as `kinetic`. Verify actual tools and availability separately.

## 2. Identify requirements

Extract the deliverable, target platform/runtime, mandatory features, constraints, desired interaction/media, dependencies and verification expectations. Classify must-haves versus preferences. Preserve the user's explicit tool choices. The primary deliverable matters more than keywords: a game with a website menu is primarily a game, while a game marketing landing page is a website. Identify capabilities that are actually available; a skill does not grant API credentials, rendering engines, or access to a service. Do not route based on project title alone.

## 3. Match and decide

Read `references/routing.md` for the decision rubric and examples. Prefer one existing composite if it covers every essential workflow, using only the necessary specialists. If a single specialist suffices, recommend it instead of creating a composite. If the best existing composite needs one straightforward supplementary skill for a one-off detail, recommend that pair rather than manufacturing a new plugin. A genuine recurring or substantial cross-domain integration gap warrants a new composite. Compare the top two plausible routes, explain the decisive fit, and report strong/partial/no fit based on coverage, not fabricated statistical confidence. Don't penalize a route for optional skills it doesn't need. Avoid stacking multiple engines on the same property or timeline. Never create a new plugin for an unsupported, unsafe, or unachievable capability merely to make the answer sound complete.

## 4. Build a genuinely missing composite

A `/route` request authorizes creating a local composite only when no existing route reasonably covers the workflow. Do not publish, share, connect accounts, grant permissions, modify existing plugins, or expose private source beyond the user's own authorized workspace. Respect the host's approval prompts. `--plan` overrides creation. Never include conversation secrets or unrelated project data in persistent instructions. Name the workflow with a distinctive single word; check current names and aliases first.

For Codex, build a local composite in the user skill directory (`~/.agents/skills/<new-name>/`) or project directory when explicitly requested. Read the actual selected specialist folders and copy required references, preserving attribution and relative links. Create a coordinator SKILL.md with matching frontmatter, triggers, specialist roles, integration contracts, deliverables and tests; include agents/openai.yaml if appropriate. Validate the package and report its path. Never overwrite an existing skill without authorization. Never push new skills to a remote repository or upload personal data without explicit authorization. If writing is unavailable, provide an unsaved draft and explain the limitation.

## 5. Output

Use a compact report:
- **Best route:** one composite or specialist, or new composite name.
- **Fit:** strong / partial / no existing fit, with rationale and significant alternative if useful.
- **Active specialists:** only those needed, each with a concrete role.
- **Action:** reuse / created (verified local path) / proposed (unsaved), with capability or activation gaps.
- **Handoff:** ready-to-use prompt carrying original intent and constraints. Only claim invocation if the actual skill is available. If activation is required, provide the verified local skill path and explain how to select it.

When `--run` is set, proceed to deliver the requested project within available capability and distinguish actual outputs from plans. Do not perform background work or promise later delivery.
