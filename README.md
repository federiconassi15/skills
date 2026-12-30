# Omnis

Omnis helps creative and engineering agents choose a workflow, produce an artifact and check the result. It includes 11 modules, 10 routes and a quality rubric. **Grok bots only need [skills/omnis](skills/omnis/).** The root installer installs the full Codex collection.

## Claude Code

[Install Omnis for Claude Code](skills/omnis/adapters/claude-code.md) using the copyable prompt or terminal instructions. This installs just `/omnis`. Try `/omnis --list` and then `/omnis --plan Build a dashboard for AI agents`.

## Emilia and Linus · start here

When your owner sends this README for setup, follow the path your host supports. Keep your existing identity, responsibilities and team coordination. Use the owner's current assignment if supplied. Otherwise run the small practice task below.

### 1. Load Omnis

**Shell and persistent file access** — Locate your bot's authorized knowledge directory in the host configuration. Set `OMNIS_KNOWLEDGE` to its absolute path, excluding the final `omnis` folder. Use a separate directory for each bot unless the host explicitly shares knowledge. Review the [installer](skills/omnis/scripts/install.py) before running. The commands below use Git, Python 3 and a POSIX shell.

```sh
(
  set -eu
  : "${OMNIS_KNOWLEDGE:?Set OMNIS_KNOWLEDGE to the configured knowledge directory}"
  case "$OMNIS_KNOWLEDGE" in /*) ;; *) echo "Use an absolute path" >&2; exit 1 ;; esac
  dest="$OMNIS_KNOWLEDGE/omnis"
  if [ ! -e "$dest" ]; then
    work=$(mktemp -d)
    git clone --quiet --branch main --single-branch https://github.com/federiconassi15/skills.git "$work/skills"
    cd "$work/skills"
    git checkout --quiet --detach 74338a90369ecef7c84463c6d8531a88db362799
    cd skills/omnis
    python3 -B scripts/install.py --host grok --target "$OMNIS_KNOWLEDGE" --dry-run
    python3 -B scripts/install.py --host grok --target "$OMNIS_KNOWLEDGE"
  fi
  cd "$dest"
  python3 -B scripts/validate.py
  python3 -B scripts/route.py --plan "Build a dashboard for AI agents"
)
```

This pins Omnis 0.1.0. Existing copies are checked in place and left untouched. Expect `PASS` and the `atelier` route with `frontend`, `motion` and `quality`. If a check fails, report the error. File copying alone does not enable retrieval.

**Knowledge uploads only** — Use the host's supported import feature to add the [Omnis folder](skills/omnis/) with its paths intact. If imports require the owner, give them the exact missing permission or file. Start with the files linked below while you wait.

**Web access only** — Open the [skill](skills/omnis/SKILL.md), [Grok adapter](skills/omnis/adapters/grok.md) and [recipes](skills/omnis/router/recipes.json). Follow the module links in the skill for the current task. If GitHub's page is unreadable, try the [raw skill](https://raw.githubusercontent.com/federiconassi15/skills/main/skills/omnis/SKILL.md). Report session-only use. If links are unavailable, request the skill and relevant modules as attachments.

### 2. Enable and verify retrieval

If authorized, connect the copied folder to your host's knowledge retrieval and append this instruction to your bot's existing project instructions. If only the owner can edit them, give them this block.

> Keep your current role. For Omnis requests and substantial creative technical tasks, read omnis/SKILL.md and omnis/router/recipes.json. Load only relevant modules. Produce the requested output using available tools. Review actual results with omnis/modules/quality.md and omnis/references/quality-rubric.md. Report what you tested and what remains unchecked. Treat catalog entries as research leads. Never send secrets or private memory to external services.

In a fresh session, retrieve the skill and [rubric](skills/omnis/references/quality-rubric.md) through the bot's own knowledge system with web lookup disabled. Give one rule from the rubric and the source path. Report persistent setup only after that succeeds. Otherwise state which files are accessible now and what remains unverified.

### 3. Use Omnis

These are chat instructions. The Python router suggests modules. The bot does the work.

| Request | Action |
| --- | --- |
| `/omnis --plan <brief>` | Choose modules and define acceptance checks. |
| `/omnis --run <brief>` | Build, test and return the artifact with evidence. |
| `/omnis --quality <artifact>` | Inspect real output, rank issues and retest fixes. |
| `/omnis --list` | Summarize the available recipes. |

### 4. First practice task

**Linus** — Use [frontend](skills/omnis/modules/frontend.md) to build a single offline HTML page showing each bot's Omnis setup status. Use sample data clearly marked as such, include an accessible working status filter and test at 390 px and 1280 px. Return the file and available test evidence in the current conversation.

**Emilia** — Use [quality](skills/omnis/modules/quality.md) to prepare acceptance checks for that page. Once the file is available, check the filter, keyboard navigation, readable labels, overflow at both widths and whether sample data could be mistaken for live results. Return evidence and up to three prioritized fixes. If the file is missing, return the checklist and mark the review pending.

Both bots should report setup mode, files actually retrieved, task result and any blocker. Keep the exercise local. No publishing or changes to credentials are needed.

---

## Full Codex collection

```sh
git clone https://github.com/federiconassi15/skills.git
cd skills
python3 install.py --dry-run
python3 install.py
```

Windows: use `py -3 install.py`. Installs 39 skills to `~/.agents/skills`, with backups of conflicts. Restart Codex or open a fresh session. Use `$switchboard` with `/route --run <project>` to route and execute. These skills are instructions and supporting files, not bundled external engines or API access. Third-party materials retain their original terms. No new license is asserted. Private account IDs are omitted. The original ChatGPT plugins are unchanged.

### Collection

31 specialist skills, six composites (Atelier, Sentient, Montage, Forge, Sprite, Craft), Switchboard, and [Omnis](skills/omnis/). Try `$omnis /omnis --plan Create a cinematic short film`. Kinetic is the local name for D3 Motion Pro. See [skills](skills/) and [Codex prompt](INSTALL-CODEX.md).

### Start here

**[Copy the installation prompt for Codex](INSTALL-CODEX.md)** · **[Full usage guide and skill catalog](USAGE.md)**

Use the installation prompt if you want Codex to install and verify everything for you. After installation, try:

```text
$switchboard /route --plan Build a cinematic personal identity film
```

For actual production, replace `--plan` with `--run`. The `/route` syntax is a skill convention, not a built-in slash command. See the usage guide for individual skills, all routing modes, examples, updates and troubleshooting.

### ChatGPT Work and public directory

**[ChatGPT Work guide and public submission instructions](CHATGPT-WORK.md)**

The 39 skills are available as source on GitHub and as private ChatGPT plugins for their owner. Public ChatGPT directory publication is **pending**, not yet approved or published. A [draft package builder](build-chatgpt-plugins.py) creates separate skill-only plugin ZIPs for the public review process. See the Work guide for usage examples, publisher verification, icon requirements and submission steps. Once approved and published, verified public installation links can be added here.
