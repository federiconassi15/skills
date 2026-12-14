# ChatGPT Work and public plugin distribution

**Status: public directory publication pending.** The 38 original ChatGPT plugins are private account plugins. The public GitHub source and Codex installer are available now; they do not themselves make the plugins public in ChatGPT.

## Use in ChatGPT Work

Once a plugin is available to your account, open the ChatGPT Plugins directory, install it, and start a Work task. Select the plugin by name using the available plugin picker or explicitly name its skill. Picker availability varies by client. The private originals can be used by their owner where available.

Examples:
- `@Switchboard /route --plan Create a cinematic identity film`
- `@Montage Create a cinematic product trailer and deliver an MP4.`
- `@Atelier Build a responsive dashboard with polished motion.`

The slash syntax is a textual convention interpreted by Switchboard. `--run` requests execution; `--plan` requests routing only. The skills supply workflows and supporting references, not guaranteed access to any particular model, external runtime or API. In Work, Switchboard can propose or package a new skill when tools permit; installing or publishing it requires the appropriate host actions and permissions.

## Public submission preparation

OpenAI's shared ChatGPT/Codex directory supports skills-only plugins. These packages do not need an MCP server, an MCP demo or MCP review cases. They still require the applicable metadata, skill scans, verified publisher identity, rights to redistribute the materials, and policy review.

The repository includes a draft ZIP generator for all 38 separate plugins:

```bash
python3 build-chatgpt-plugins.py --publisher "YOUR VERIFIED PUBLISHER NAME"
```

With approved PNG icons (one square icon named after each skill, minimum 256 × 256):
```bash
python3 build-chatgpt-plugins.py --publisher "YOUR VERIFIED PUBLISHER NAME" --icons ./approved-icons
```

Optionally supply `--listing listing.json` with verified public HTTPS listing URLs (websiteURL, supportURL, privacyPolicyURL, termsOfServiceURL) if applicable. Do not invent policy URLs or publisher commitments. Public metadata requirements vary by submission type; follow the current portal checks.

The output directory is `dist/chatgpt/`, with one ZIP per skill and a submission-report.json. These are **drafts**, not approved submissions. No new public release is created by the script. It does not install plugins or upload anything. The builder adapts the Codex version of Switchboard for Work and leaves existing private plugins unchanged.

## Submit and publish

1. Confirm the publisher identity and organization in the OpenAI Developer Portal, and confirm rights to redistribute all bundled material (including D3 Motion Pro and any embedded references).
2. Approve listing icons and review descriptions, supported countries, data practices and commerce declarations. Do not make unverified legal attestations.
3. Build the separate ZIPs. Review each package and resolve missing items in the report.
4. Follow [OpenAI's submission guide](https://developers.openai.com/plugins/deploy/submission) to upload each ZIP, inspect the imported skill and listing metadata, and resolve automated findings.
5. The authorized developer completes required attestations and submits each eligible package for review.
6. After approval, publish each approved version. Only then add its verified public directory link to this repository.

See the [plugin guidelines](https://developers.openai.com/plugins/plugin-guidelines) and [package guide](https://developers.openai.com/plugins/build/plugins). The builder is a draft packaging aid; final portal validation has not been performed.

## Alternative available now

The GitHub collection can be installed into Codex using [INSTALL-CODEX.md](INSTALL-CODEX.md). The owner can continue using their existing private ChatGPT plugins. Public users cannot install those private plugins merely from a GitHub link.
