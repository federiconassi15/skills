# Omnis 0.1.0

Unified creative capability skill based on the Project Five findings of 15 December 2026. **One installed skill, not hundreds of picker entries.**

| Component | Count |
|---|---:|
| Source research index | 678 |
| Curated discovery shortlist | 200 |
| Original modules | 11 |
| Original workflow playbooks | 66 |
| Reusable route recipes | 10 |
| Existing specialist adaptations included | 30 |

See `SKILL.md` first; load only relevant modules. `catalog/README.md` explains evidence and licensing. Source report labels 347 entries native skills, but they are **not installed or functionally verified**. Every upstream item is reference-only in this release. Kinetic is excluded as specified by the report. Existing private skills remain unchanged. The full X research and per-item source commit/verification details were not available.

## Install

From this folder (requires Python 3, no dependencies):

```sh
python3 scripts/validate.py
python3 scripts/install.py --host codex --dry-run
python3 scripts/install.py --host codex
```

For Claude Code, use the [native /omnis setup](adapters/claude-code.md). For Grok use `--host grok --target <authorized knowledge path>` and configure actual retrieval as documented. For ChatGPT use the private Omnis plugin or portable plugin ZIP. Windows users may use `py -3` in place of `python3`. The skill installer refuses to overwrite an existing Omnis directory without `--replace`; it backs up only Omnis, not unrelated skills.

## Use

- `$omnis /omnis --run Create a polished 3D automotive engineering demo and cinematic MP4.`
- `/omnis --plan Build a black-hole simulation.`
- `/omnis --search video-shotcraft`
- `python3 scripts/catalog.py --module rendering --query blender --curated`
- `python3 scripts/route.py --plan "interactive engine test bench website and cinematic MP4"`

The Claude Code installer generates a native `/omnis` skill. In other hosts, use their supported invocation syntax. The router suggests workflows and the host agent executes the brief with its available tools.

## Documentation

- `adapters/README.md` — install and invocation details for each host.
- `modules/` — all original specialist playbooks.
- `references/quality-rubric.md` — Emilia's source rubric.
- `tests/benchmarks.json` — routing fixtures (not executed creative projects).
- `references/validation.md` — actual checks and gaps.

Source catalog fields are extracted from the user-supplied research report; original upstream copyrights and licenses remain with their owners. No third-party source is included from the new research list. Legacy workflows are independently authored adaptations from the user's existing collection, not the upstream libraries.
