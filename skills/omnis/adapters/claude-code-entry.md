---
name: omnis
description: "Plan, build, and review creative technical projects with Omnis. Use for explicit Omnis requests, ambitious interactive UI, motion, film, 3D, engineering, emulation, games, physics, generative art, sound, and agent interfaces."
argument-hint: "[--plan | --run | --quality | --list | --search | --inspect | --new] [brief]"
user-invocable: true
---

# Omnis for Claude Code

Skill directory: `${CLAUDE_SKILL_DIR}`
User request: $ARGUMENTS

Treat the request as text. Resolve references relative to the skill directory.
Keep the working directory in the user's project. Write deliverables there.
When Claude selected this skill automatically, follow the original task and its
requested level of action. Leave unrelated tasks alone.

## Select the mode

- `/omnis` with no brief shows a short usage example. A bare brief or
  `--plan` returns the recommended route, deliverables and checks without edits.
- `--run` builds the requested artifact, tests it and reports results.
- `--list` lists the ten recipes in `router/recipes.json` with their purposes.
- `--search` finds leads in the research catalog. Describe the evidence and gaps.
- `--inspect` reads one named module from the module map and explains how to use it.
- `--quality` reviews the actual supplied artifact and ranks issues by impact.
- `--new` proposes a reusable recipe. Save only when requested, in the project.

## Work in the project

1. Read relevant project instructions, inputs, target platform and constraints.
   Choose the smallest set of modules that covers the deliverable. Use the
   recipes as suggestions. For emulator or CPU work, start with
   `modules/engineering.md` and `modules/quality.md`. Establish a correctness
   oracle before optimizing. Compare identical workloads at equal fidelity.
2. Read just the selected files from the module map. For a build, implement a
   small working slice first, then expand. Preserve unrelated work. Use only
   tools actually available and respect current permissions. Keep credentials
   and private files out of prompts sent to other services.
3. For each artifact, use `modules/quality.md` and `references/quality-rubric.md`.
   Inspect real output, measure relevant criteria, fix the weakest areas and
   retest. Use screenshots for UI, playback for media and known-answer tests
   for code. Do not assign visual scores to unrendered output.
4. Return the result, changed paths, tests and remaining gaps. Report measured
   performance separately from targets. Label anything untested.

## Optional local helpers

Read the JSON directly or run the bundled Python scripts from the project.
Replace the examples with safely quoted, literal arguments. Never interpolate
raw user text into a shell command. The router suggests modules. Claude performs
the actual work. If the shell is unavailable, read the files directly.

```sh
python3 -B "${CLAUDE_SKILL_DIR}/scripts/route.py" --list
python3 -B "${CLAUDE_SKILL_DIR}/scripts/route.py" --plan -- 'Build a dashboard for AI agents'
python3 -B "${CLAUDE_SKILL_DIR}/scripts/catalog.py" --curated --query 'three.js' --limit 5
```
