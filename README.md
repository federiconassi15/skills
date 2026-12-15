# Creative Skills

My personal skills on ChatGPT codex and how to use them. To be ideally used with GPT 6.3 Astra on Max reasoning for best outputs.

## Install

```sh
git clone https://github.com/federiconassi15/skills.git
cd skills
python3 install.py --dry-run
python3 install.py
```

Windows: use `py -3 install.py`. Installs 38 skills to `~/.agents/skills`, with backups of conflicts. Restart Codex or open a fresh session. Use `$switchboard` with `/route --run <project>` to route and execute. These skills are instructions and supporting files, not bundled external engines or API access. Third-party materials retain their original terms. No new license is asserted. Private account IDs are omitted. The original ChatGPT plugins are unchanged.

## Collection

31 specialist skills, six composites (Atelier, Sentient, Montage, Forge, Sprite, Craft), and Switchboard. Kinetic is the local name for D3 Motion Pro. See [skills](skills/) and [Codex prompt](INSTALL-CODEX.md).

## Start here

**[Copy the installation prompt for Codex](INSTALL-CODEX.md)** · **[Full usage guide and skill catalog](USAGE.md)**

Use the installation prompt if you want Codex to install and verify everything for you. After installation, try:

```text
$switchboard /route --plan Build a cinematic personal identity film
```

For actual production, replace `--plan` with `--run`. The `/route` syntax is a skill convention, not a built-in slash command. See the usage guide for individual skills, all routing modes, examples, updates and troubleshooting.

## ChatGPT Work and public directory

**[ChatGPT Work guide and public submission instructions](CHATGPT-WORK.md)**

The 38 skills are available as source on GitHub and as private ChatGPT plugins for their owner. Public ChatGPT directory publication is **pending**, not yet approved or published. A [draft package builder](build-chatgpt-plugins.py) creates separate skill-only plugin ZIPs for the public review process. See the Work guide for usage examples, publisher verification, icon requirements and submission steps. Once approved and published, verified public installation links can be added here.

## Omnis (0.1.0) — unified creative master skill

**[Omnis source and installation instructions](omnis/skills/omnis/README.md)** · **[Platform adapters](omnis/skills/omnis/adapters/README.md)** · **[Research provenance](omnis/skills/omnis/catalog/README.md)**

Omnis contains 11 original specialist modules, 66 production workflows, 10 route recipes, 30 recovered first-party adaptations, a 200-item curated shortlist and a complete 678-entry reference index from the December 15 Project Five research report. The external resources are indexed references, not bundled or runtime-verified integrations. One master skill supports Claude Code, Codex, ChatGPT Work and a configurable Grok knowledge adapter. The original 38-skill installer and collection remain unchanged. Kinetic is excluded from the new package. Private plugin availability is separate from public directory approval.

```sh
cd omnis/skills/omnis
python3 scripts/validate.py
python3 scripts/install.py --host codex --dry-run
python3 scripts/install.py --host codex
```

Use `--host claude-code` for Claude Code. See the adapters for Grok and ChatGPT Work. Route validation and isolated installer tests passed; the creative benchmark projects and external runtimes have not been tested.
