# Install with Codex

Copy the entire prompt below into a Codex session with permission to access your local filesystem and GitHub. It works independently of the original ChatGPT private plugins.

```text
Install my entire custom AI skill collection from https://github.com/federiconassi15/skills.

Clone the repository into a fresh directory. Inspect README.md, INSTALL-CODEX.md, install.py and the skill directories before running any code.

Install all 38 skills at user level so they are available across Codex projects, including CLI and Desktop where supported.

Requirements:
- Install all 31 specialists, six composites (Atelier, Sentient, Montage, Forge, Sprite, Craft), and Switchboard.
- Preserve all supporting scripts, references, and agent metadata.
- Detect the current Codex user-level skills path (normally ~/.agents/skills). Use --target if the installed version requires another documented path.
- Run the included installer with --dry-run before actual installation.
- Back up conflicts; leave unrelated skills and authentication settings untouched. Do not use sudo.
- Verify all 38 top-level SKILL.md files and matching names, supporting files, and local routing catalog.
- Ensure explicit skill invocation and automatic selection work wherever supported.
- Test Switchboard with a routing-only cinematic video request; expect Montage as the best route.
- Verify that Switchboard can discover new local skills and generate new composite workflows when needed, without creating an unnecessary test skill.
- Do not install unrelated external libraries or services.

Actually perform the installation. Do not merely print instructions. Report the installed count, location, backups, conflicts, verification results and any limitations. Open a fresh Codex session if necessary to refresh skill discovery.
```

See [README.md](README.md) for manual installation and [USAGE.md](USAGE.md) for commands, examples, troubleshooting and the complete skill catalog.
