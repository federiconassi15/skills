# Omnis for Claude Code

Install one [personal skill](https://code.claude.com/docs/en/skills) for local Claude Code sessions across projects. The installer combines the Claude [entry template](claude-code-entry.md) with the shared module map and policies. All 11 modules, 10 recipes, 30 legacy references and both catalogs remain available. No plugins, API keys, hooks or additional permissions are needed.

## Paste into Claude Code

> Install only Omnis from https://github.com/federiconassi15/skills as my personal Claude Code skill. Clone main into a fresh temporary directory. Report the checked-out commit. Review skills/omnis/scripts and adapters/claude-code-entry.md inside that skill before running anything. From skills/omnis, run `python3 -B scripts/validate.py`, then `python3 -B scripts/install.py --host claude-code --dry-run`. If validation passes and the destination is ~/.claude/skills/omnis, run the same installer without --dry-run. If an Omnis installation already exists, preserve it and report any differences first. Leave my settings and other skills alone. Skip the repository root installer. Validate the installed copy from a different directory and run its route.py --plan "Build a dashboard for AI agents". Report the path, validation result, route and modules. Tell me how to verify /omnis after restarting Claude Code.

## Terminal setup

These commands assume Git, Python 3 and a POSIX shell. Review the [installer](../scripts/install.py) before running it.

```sh
(
  set -eu
  work=$(mktemp -d)
  git clone --quiet --single-branch --branch main https://github.com/federiconassi15/skills.git "$work/skills"
  cd "$work/skills/skills/omnis"
  git rev-parse HEAD
  python3 -B scripts/validate.py
  python3 -B scripts/install.py --host claude-code --dry-run
  python3 -B scripts/install.py --host claude-code
  cd "$HOME"
  python3 -B "$HOME/.claude/skills/omnis/scripts/validate.py"
  python3 -B "$HOME/.claude/skills/omnis/scripts/route.py" --plan "Build a dashboard for AI agents"
)
```

The expected result is `PASS` and route `atelier` with frontend, motion and quality. This verifies the files and router. Open a new local Claude Code session and try the following checks for command discovery and module loading.

```text
/omnis --list
/omnis --inspect engineering
/omnis --plan Build a dashboard for AI agents
/omnis --run Build and test a standalone HTML countdown timer with keyboard controls.
```

The first three are read-only. The last creates a file in your project. For a project-only install, pass `--target /absolute/path/to/project/.claude/skills` to both installer commands and adjust the verification paths. Install at one scope to avoid shadowing.

For a reviewed upgrade, add `--replace` to both installer commands. The installer moves the previous Omnis folder outside skill discovery to a timestamped backup. Keep the printed path for rollback. To uninstall, move the installed `omnis` directory outside the skills directory and reopen Claude Code.

Run `python3 -B tests/test_claude.py` from the source skill directory for an offline installation test. It uses a temporary home and never calls Claude.
