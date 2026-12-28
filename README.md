# Creative Skills

My personal skills on ChatGPT codex and how to use them. To be ideally used with GPT 6.3 Astra on Max reasoning for best outputs.

## Install

```sh
git clone https://github.com/federiconassi15/skills.git
cd skills
python3 install.py --dry-run
python3 install.py
```

Windows: use `py -3 install.py`. Installs 39 skills to `~/.agents/skills`, with backups of conflicts. Restart Codex or open a fresh session. Use `$switchboard` with `/route --run <project>` to route and execute. These skills are instructions and supporting files, not bundled external engines or API access. Third-party materials retain their original terms. No new license is asserted. Private account IDs are omitted. The original ChatGPT plugins are unchanged.

## Collection

31 specialist skills, six composites (Atelier, Sentient, Montage, Forge, Sprite, Craft), Switchboard, and [Omnis](skills/omnis/). Try `$omnis /omnis --plan Create a cinematic short film`. Kinetic is the local name for D3 Motion Pro. See [skills](skills/) and [Codex prompt](INSTALL-CODEX.md).

## Start here

**[Copy the installation prompt for Codex](INSTALL-CODEX.md)** · **[Full usage guide and skill catalog](USAGE.md)**

Use the installation prompt if you want Codex to install and verify everything for you. After installation, try:

```text
$switchboard /route --plan Build a cinematic personal identity film
```

For actual production, replace `--plan` with `--run`. The `/route` syntax is a skill convention, not a built-in slash command. See the usage guide for individual skills, all routing modes, examples, updates and troubleshooting.

## ChatGPT Work and public directory

**[ChatGPT Work guide and public submission instructions](CHATGPT-WORK.md)**

The 39 skills are available as source on GitHub and as private ChatGPT plugins for their owner. Public ChatGPT directory publication is **pending**, not yet approved or published. A [draft package builder](build-chatgpt-plugins.py) creates separate skill-only plugin ZIPs for the public review process. See the Work guide for usage examples, publisher verification, icon requirements and submission steps. Once approved and published, verified public installation links can be added here.
